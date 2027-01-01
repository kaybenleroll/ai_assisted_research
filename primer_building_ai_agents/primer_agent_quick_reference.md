# Agent Architecture Quick Reference & Decision Frameworks

<!-- Preserve fragments for the former redundant title and its TOC entry. -->
<span id="agent-architecture-quick-reference-decision-frameworks"></span>
<span id="toc-agent-architecture-quick-reference-decision-frameworks"></span>

## Scope and Relationship to the Comprehensive Primer

This is a companion reference for someone implementing or reviewing the
default production path in the comprehensive primer. Use it for pattern
selection, tool contracts, memory and error-handling snippets, evaluation,
monitoring, deployment, and checklists after reading the narrative sections
that explain why those controls matter.

It is intentionally a compressed lookup document, not a replacement for the
comprehensive primer. It does not contain the full conceptual explanations,
framework/runtime discussion, challenges, or either customer-support
walkthrough. When a choice is high-risk or the quick rule conflicts with a
domain policy, follow the detailed treatment and the application's
authorisation layer.

This reference assumes basic familiarity with software systems, APIs, and
large language models. It is not a framework benchmark, a security approval,
or a substitute for testing a design against its actual data and failure
modes.

*Verified against the comprehensive primer and linked primary sources; version-sensitive claims are flagged inline.*

## Pattern Selection Guide

### ReAct (Reasoning + Acting)
**When to use:**

- Knowledge-intensive tasks (Q&A, fact verification)
- Need interpretable decision traces
- User-facing applications requiring transparency

**Execution Model:**
```text
Decision summary → Action → Observation → (loop)
```

**Pros:** Observable action trace, self-correcting, reduces hallucination when tools ground claims
**Cons:** Sequential by default, can be verbose, requires a clean action space

Do not depend on exposing hidden chain-of-thought. Log tool calls, arguments,
observations, outcomes, and concise decision summaries.

**Python-style pseudocode.** The application stops when there is no further action or the step budget runs out. Its handler validates and authorises each request before execution.

```python
for step in range(step_limit):
    action = llm.select_action(context)
    if action is None:
        break
    observation = execute_tool_sync(action)
    context.append(observation)
```

---

### Tool-Use Loop (Agentic Loop)
**When to use:**

- Complex tasks with multiple tool dependencies
- Open-ended environments
- When success criteria clear but path uncertain

**Execution Model:**
```text
LLM → Tool Requests → Execution by the configured component → Results → Continue
```

**Execution boundary:** Application functions run in your handler; provider-hosted tools can run before the response returns; remote MCP operations run at the connected server. Configure permissions and supported approvals before enabling hosted or remote actions, and treat returned content as untrusted. See the [provider tool-use guide](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works) and [MCP integration guide](https://developers.openai.com/api/docs/guides/tools-connectors-mcp).

**Pros:** Flexible, general-purpose, handles complex scenarios
**Cons:** Can hit maximum iterations, hard to reason about long-term outcomes,
requires explicit authorisation around side effects

**Pydantic AI example.** Assume a configured agent and an asynchronous search client. The [plain tool decorator](https://pydantic.dev/docs/ai/tools-toolsets/tools/) fits a function that takes no agent context. Calling `search_async(query)` returns a coroutine. Await it to obtain a string.

```python
@agent.tool_plain
async def search_async(query: str) -> str:
    """Search for information."""
    return await api.search(query)


async def research():
    return await agent.run("Find info about X")
```

---

### Hierarchical Planning (LLM+P)
**When to use:**

- Well-defined action spaces with preconditions
- Robotics/structured domains
- When long-horizon planning critical

**Execution Model:**
```text
LLM → Translate to Planning Domain Definition Language (PDDL) → Symbolic Planner → LLM → Execute
```

**Pros:** Better long-horizon planning, less hallucination on action sequencing
**Cons:** Requires domain knowledge (PDDL), inflexible for novel domains

---

### Reflexion (Self-Correcting)
**When to use:**

- Iterative problem-solving tasks
- When failure patterns predictable
- Learning from mistakes important

**Execution Model:**
```text
Execute → Evaluate → Reflect → Retry with Reflection
```

**Pros:** Improves over multiple attempts, automatic failure detection
**Cons:** Slower (multiple attempts), requires reliable evaluator

---

### Multi-Agent Orchestration (CrewAI Crews)
**When to use:**

- Need specialised agent roles
- Complex workflows with delegation
- Team-like collaboration required

**Execution Model:**
```text
Task → Agent Selection → Execution → Next Task
```

**Pros:** Natural role assignment, clear responsibilities, easy to extend
**Cons:** Coordination overhead, harder to debug, more trust boundaries

---

## Tool Integration Patterns

### Approval Boundary for Side Effects

Classify tools before wiring them into an agent:

| Risk tier | Examples | Default execution |
|---|---|---|
| Read-only | Search, retrieve order, inspect logs | Automatic, with least-privilege credentials |
| Reversible write | Draft email, create ticket, stage file change | Automatic only if the user can undo it; otherwise review |
| Irreversible or high-impact | Send email, delete data, issue refund, change access | Pause and require explicit approval |

Authorisation belongs in the tool/service layer, not only in the prompt. Validate
the user, tenant, target, policy, and idempotency key immediately before the
side effect. Approval is a separate workflow decision and cannot authorise an
action outside the agent's permitted scope. Reject and escalate such requests
to a separately authorised process.

### Synchronous Tool Execution

These two Python patterns assume application handlers that validate the arguments and enforce the caller’s permissions and tenant boundary. A provider-hosted tool may already have run. The synchronous handler returns a result directly, so the loop finishes each call before starting the next.

```python
def run_in_order(response):
    results = []
    for tool_call in response.tool_calls:
        result = execute_tool_sync(tool_call)
        results.append(result)
    return results
```

**Pros:** Simple, deterministic order
**Cons:** Slow for independent tools

---

### Parallel Tool Execution

Use a separate asynchronous handler for independent reads. Each call to `execute_tool_async` returns an awaitable. Passing the synchronous results above to [`asyncio.gather`](https://docs.python.org/3.12/library/asyncio-task.html#asyncio.gather) would run the handlers while building the list and leave no awaitables to schedule.

```python
import asyncio


async def run_independent_reads(response):
    pending = [execute_tool_async(call) for call in response.tool_calls]
    return await asyncio.gather(*pending)
```

**Pros:** Independent reads can overlap. Successful results retain input order.

**Cons:** Completion order can vary. Keep dependent calls sequential, including those that share mutable state.

---

### Tool Validation & Retry

`max_retries` counts argument corrections after the first attempt. Zero permits one attempt and two permit at most three. In this sketch the model can revise only the arguments. The application selects the schema for the original tool and checks every revision. Before any side effect the asynchronous handler must recheck the authenticated tenant, authority, and any required approval of the exact action.

```python
async def execute_tool_with_retry(tool_call, max_retries=2):
    if max_retries < 0:
        raise ValueError("max_retries must be non-negative")

    tool_name = tool_call.name
    args = tool_call.args
    for attempt in range(max_retries + 1):
        try:
            validated_args = validate_schema(tool_name, args)
        except ValidationError as error:
            if attempt == max_retries:
                return {"success": False, "error": str(error)}
            args = await llm.correct_tool_args(tool_name, args, error)
            continue

        # A tool failure must not trigger another argument correction.
        try:
            result = await execute_validated_async(tool_name, validated_args)
        except ToolError as error:
            return {"success": False, "error": str(error)}
        return {"success": True, "result": result}
```

A tool error ends this loop. A write that times out may already have succeeded. Reconcile its outcome or retry only with effective deduplication.

---

## Memory Architecture Patterns

### Short-Term: Context Window
**What to keep:**

- Latest 8-12 interactions (full detail)
- Current task description
- Active dependencies

**When to compress:**

- Conversation exceeds ~20 messages (roughly every 10 actions)
- Approaching 80% of context limit

```python
if len(conversation) > 20:
    # Summarise older interactions
    summary = await llm.summarize(conversation[:-10])
    conversation = [summary] + conversation[-10:]
```

---

### Long-Term: Vector Store
**What to store:**

- Task execution summaries
- Successful action sequences
- Common failure modes + solutions

**Retrieval pattern:**

Resolve tenant identity from the authenticated server-side session, not from
model arguments. The retrieval service must enforce the tenant partition before
returning results; an agent ID alone is not a tenant boundary. Reject missing
identity and test isolation with the same agent ID in two tenants. For a truly
single-tenant store, the deployment must enforce that assumption for every
record and caller; adding tenants requires an enforced partition.
```python
# On new task:
tenant_id = authenticated_session.tenant_id
if not tenant_id:
    raise PermissionError("Tenant identity required")
relevant_memories = vector_store.search(
    query=new_task_embedding,
    top_k=3,
    filters={"tenant_id": tenant_id, "agent_id": current_agent}
)

# Include in context:
context += "\n\nSimilar past tasks:\n"
for memory in relevant_memories:
    context += f"- {memory.summary}\n"
```

A disposable isolation fixture should exercise the actual retrieval service
and its credentials. This minimal in-memory fixture illustrates the expected
negative cases; passing it alone does not establish service isolation.

```python
records = [
    {"tenant_id": "A", "agent_id": "shared", "summary": "A only"},
    {"tenant_id": "B", "agent_id": "shared", "summary": "B only"},
]

def retrieve(tenant_id, agent_id):
    if not tenant_id:
        raise PermissionError("Tenant identity required")
    return [r for r in records
            if r["tenant_id"] == tenant_id and r["agent_id"] == agent_id]

assert [r["summary"] for r in retrieve("A", "shared")] == ["A only"]
assert [r["summary"] for r in retrieve("B", "shared")] == ["B only"]
try:
    retrieve(None, "shared")
except PermissionError:
    pass
else:
    raise AssertionError("Missing identity must fail closed")
```

**Scoring function** (illustrative — the equal-weighted 1/3-1/3-1/3 version is
what Generative Agents used; the weights below are just a starting point, tune
per your data):
```text
score = 0.4 * recency + 0.4 * relevance + 0.2 * importance
```

---

## Error Handling & Recovery

### Failure Detection Strategies

The table maps common agent failures to ways to detect and recover from them.

| Failure Type | Detection | Recovery |
|---|---|---|
| Invalid tool args | Schema validation | Ask LLM to retry with error message |
| Tool timeout | Execution exceeds its timeout | For reads, consider fallback or skip; for writes, treat the outcome as unknown and reconcile or retry only with effective deduplication |
| Hallucinated facts | Check claims against reliable evidence | Correct or reject unsupported or contradicted claims |
| Infinite loop | Same action 3x | Insert reflection, suggest alternatives |
| Context exhaustion | Token count > limit | Summarise, move to long-term memory |
| API rate limit | 429 response | Exponential backoff, queue |

### Reflection Template
```text
If max_iterations reached without success:
  1. Show agent failed trajectory
  2. Ask: "Why did this approach fail?"
  3. Generate reflection instruction
  4. Inject into next attempt
  
Example reflection:
  "Previous approach used only surface-level searches. This domain 
   requires cross-referencing multiple sources. Try combining results 
   from at least 3 different sources before synthesizing answer."
```

---

## Framework and Runtime Selection Matrix

Use this matrix to choose a starting framework or runtime based on the capability you need.

| Need | Start with | Why |
|---|---|---|
| Typed Python tools and fast implementation | Pydantic AI | Strong schemas and a small abstraction surface |
| Explicit state, pause/resume, and durable execution | LangGraph | Checkpointing, interrupts, persistence, and workflow control |
| Role-based multi-agent collaboration | CrewAI | Convenient delegation model; accept coordination overhead |
| Provider-native tools and controls | Provider SDK | OpenAI Agents SDK, Claude Agent SDK, or Google Agent Development Kit (ADK); check model integrations, tool/state semantics and tracing before switching providers |
| Interoperable tool connections | Model Context Protocol (MCP) | Standard tool/resource boundary; still apply local authorisation |
| Independent agent-to-agent delegation | Agent-to-Agent (A2A) | Useful when agents have separate endpoints and lifecycles |

A provider SDK can support other model providers through integrations; that
does not guarantee equivalent tools, state, or observability. An adapter with
explicit application state can ease replacement but leaves more orchestration
to your application. Check the [OpenAI Agents SDK model guide](https://openai.github.io/openai-agents-python/models/)
and [Google ADK model guidance](https://adk.dev/agents/models/) for the route
you intend to use.

Choose the smallest layer that provides the failure semantics you need. Do not
add multi-agent orchestration when ordinary functions or a durable workflow
would make the path clearer.

---

## Evaluation Metrics Definitions

### Task Success Rate
```text
= (completed_successfully / total_attempted) * 100%

Threshold (illustrative starting points, not industry benchmarks — set your
own bar from baseline data and business risk tolerance):
  - MVP: >70%
  - Production: >90%
  - Enterprise: >95%
```

### Average Steps to Success
```text
= sum(steps_for_successful_tasks) / count(successful)

Benchmark: 5-10 steps typical for complex tasks
Optimization: Reduce redundant tool calls
```

<span id="hallucination-rate"></span>
<span id="toc-hallucination-rate"></span>

### Claims Without Tool Backing

For a defined set of factual claims in evaluated outputs, divide the number
without supporting tool evidence by the total number of factual claims, then
multiply by 100. Exclude outputs with no factual claims from this denominator
and report their count. A reviewer must decide what counts as a claim and
whether the tool evidence supports it.

For example, of four claims, two lack tool backing: one is true but uncited,
and one is false. The other two have tool backing, although one is false
because the tool returned incorrect information. The rate is 2/4 = 50%; it is
not a hallucination rate or a measure of truth. Assess factual accuracy
separately against reliable independent evidence and report uncertainty and
sampling limitations. Choose any target from domain risk and baseline data.

### Tool Use Accuracy
```text
= (correct_argument_calls / total_tool_calls) * 100%

Target: >95%
Improvement: Better instruction + schema validation
```

### Cost per Task
```text
= (input_tokens * input_price_per_1k + output_tokens * output_price_per_1k) / 1000

Note: input and output tokens are priced separately, and output is typically
priced several times higher than input (e.g. 5x for Claude-class models) — a
single blended multiplier understates cost.

Optimization:
  - Cache system prompts
  - Compress conversation history
  - Use smaller models for simple tasks
```

---

## Monitoring Dashboard Queries

### Success Rate Trend
```sql
SELECT
  DATE(created_at) as date,
  COUNT(*) as total,
  SUM(CASE WHEN success=true THEN 1 ELSE 0 END) as successful,
  (SUM(CASE WHEN success=true THEN 1 ELSE 0 END)::float / COUNT(*)) * 100 as success_rate
FROM agent_executions
WHERE created_at > NOW() - INTERVAL '30 days'
GROUP BY DATE(created_at)
ORDER BY date DESC
```

### Cost Anomalies
```sql
SELECT
  agent_id,
  AVG(cost_usd) as avg_cost,
  STDDEV(cost_usd) as stddev_cost,
  MAX(cost_usd) as max_cost
FROM agent_executions
WHERE created_at > NOW() - INTERVAL '7 days'
GROUP BY agent_id
HAVING STDDEV(cost_usd) > AVG(cost_usd) * 0.5
ORDER BY max_cost DESC
```

### Tool Health
```sql
SELECT
  tool_name,
  COUNT(*) as calls,
  SUM(CASE WHEN success=true THEN 1 ELSE 0 END)::float / COUNT(*) as success_rate,
  AVG(latency_ms) as avg_latency_ms,
  MAX(latency_ms) as max_latency_ms
FROM tool_executions
WHERE created_at > NOW() - INTERVAL '7 days'
GROUP BY tool_name
ORDER BY success_rate ASC, max_latency_ms DESC
```

---

## Common Pitfalls & Solutions

The table pairs frequent production symptoms with practical mitigations.

| Pitfall | Symptom | Solution |
|---------|---------|----------|
| **Token explosion** | Costs triple unexpectedly | Implement conversation compression; use vector store |
| **Tool argument errors** | Many tool calls fail validation | Add schema validation before execution; better error messages |
| **Infinite loops** | Agent gets stuck repeating | Detect repeated actions; inject reflection |
| **Hallucination** | False claims in output | Require tool backing; audit claims against tools |
| **Slow execution** | Task takes >1 minute | Parallelize independent tool calls; use smaller model |
| **Drift over time** | Quality degrades after a model, prompt, tool, or data change | Version every dependency; run regression evals and review sampled traces before rollout |
| **Model version mismatch** | Unexpected behaviour changes | Pin model versions; maintain compatibility layer |

---

## Quick Implementation Checklist

### MVP Agent (Week 1)
```text
☐ Choose model and record its exact model identifier, provider, and limits
☐ Define 3-5 core tools
☐ Write system prompt
☐ Implement basic agentic loop
☐ Test with 10 sample tasks
☐ Manual success rate measurement
```

### Enhanced Agent (Week 2-3)
```text
☐ Add tool error handling & retries
☐ Implement reflection on failures
☐ Add conversation history management
☐ Integrate vector store for memory
☐ Set up structured logging
☐ Create basic dashboard
☐ Add prompt-injection and malformed-tool-output tests
```

### Production Ready (Week 4+)
```text
☐ Implement rate limiting & quotas
☐ Add human-in-the-loop for critical actions
☐ Persist state and make side effects idempotent
☐ Set up comprehensive monitoring
☐ Create incident response runbooks
☐ Establish SLA metrics
☐ User feedback loop
☐ A/B test improvements
```

---

## Cost Estimation Framework

### Per-Task Cost Calculation
```text
Base cost = (input_tokens * input_price_per_1k + output_tokens * output_price_per_1k) / 1000

Example (illustrative pricing for a mid-tier frontier model — check current
provider rate cards for actual numbers):
  Input: 2000 tokens ($0.003 per 1k) = $0.006
  Output: 500 tokens ($0.015 per 1k) = $0.0075
  Total: $0.0135 per task
```

### Monthly Budget Projection
```text
Monthly = tasks_per_day * avg_cost_per_task * 30 * growth_factor

Example:
  1000 tasks/day * $0.015 * 30 = $450/month base
  With 20% monthly growth compounding, year-one total is the sum of
  $450 * 1.2^k for k=0..11, not $450 * 1.2^12 (that's just month 12's cost,
  ~$4,013). The correct twelve-month sum is ~$18k/year.
```

### Optimisation ROI
```text
Compression savings = (original_tokens - compressed_tokens) * price_per_token * tasks_per_month

If saving 500 tokens per task:
  500 * $0.000003 * 30,000 tasks/month = $45/month = $540/year
```

---

## Testing Strategy

### Unit Tests

The synchronous stub returns a list of records with a fixed score. This checks the fixture’s shape only. To test the earlier asynchronous tool, await `search_async(query)` with a fake client and check the returned text. The separate timeout example assumes `asyncio`, pytest, an asynchronous test runner, and a `slow_tool` coroutine that exceeds one second.

```python
def search_stub(query):
    return [{"title": query, "relevance_score": 0.9}]


def test_search_stub():
    records = search_stub("Python agents")
    assert records[0]["relevance_score"] == 0.9


# Exercise timeout handling independently of the search stub.
async def test_tool_timeout():
    with pytest.raises(TimeoutError):
        await asyncio.wait_for(slow_tool(), timeout=1)
```

`asyncio.wait_for` raises `TimeoutError` here; it does not return an error
result. Cancellation of the local task does not prove that a remote write was
cancelled. Test reconciliation and deduplication separately for side effects.

### Integration Tests
```python
# Test agent with tool suite
async def test_agent_research_task():
    agent = ResearchAgent()
    result = await agent.run(
        "Find latest AI research from 2026"
    )
    assert result.success == True
    assert len(result.sources) >= 3
```

### Complete Workflow Tests

This deterministic fixture demonstrates the test structure without calling an
agent or an external service. Replace `run_trials` with an isolated real test
runner before using the results as evidence of agent quality.

```python
def run_trials(task, n):
    # Fixed outcomes make the example reproducible, not a performance estimate.
    successes = {"simple query": 20, "complex task": 17, "ambiguous request": 15}
    assert n == 20
    return [True] * successes[task] + [False] * (n - successes[task])


cases = [
    ("simple query", 0.95),
    ("complex task", 0.80),
    ("ambiguous request", 0.70),
]
for task, threshold in cases:
    outcomes = run_trials(task, n=20)
    success_rate = sum(outcomes) / len(outcomes)
    print(f"{task}: {success_rate:.0%} (minimum {threshold:.0%})")
    assert success_rate >= threshold
```

The fixture prints 100%, 85% and 75%, so each case passes its stated minimum.
Twenty trials give increments of five percentage points; passing a small sample
does not establish a population success rate or a production threshold. Use a
representative, labelled evaluation set and report uncertainty and failure
severity before setting rollout criteria.

### Human Evaluation
```text
Sample 5-10% of production runs weekly
Rate on: Correctness, Completeness, Efficiency, Clarity
Pass/fail: Average rating >= 4/5
```

---

## Deployment Checklist

### Pre-Deployment

- [ ] All tests passing
- [ ] Manual QA on 20+ test cases
- [ ] Human review of edge cases
- [ ] Security audit (no data leaks)
- [ ] Rate limiting configured
- [ ] Error monitoring set up

### Deployment

- [ ] Blue-green deployment (new version parallel)
- [ ] Canary rollout (1% → 10% → 100%)
- [ ] Real-time monitoring active
- [ ] Rollback plan ready

### Post-Deployment

- [ ] Success rate > baseline
- [ ] Cost within budget
- [ ] No security incidents
- [ ] User feedback positive
- [ ] Scheduled review in 2 weeks

---

## Further Reading and Resources

- [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629) (Yao et al., 2023), the core reasoning-and-acting pattern.
- [Toolformer: Language Models Can Teach Themselves to Use Tools](https://arxiv.org/abs/2302.04761) (Schick et al., 2023), tool-use training.
- [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366) (Shinn et al., 2023), feedback-driven agent loops.
- [Model Context Protocol specification](https://modelcontextprotocol.io/specification/2025-06-18) and [Agent2Agent protocol](https://a2a-protocol.org/latest/), interoperability references.
- The comprehensive primer's [Further Reading and Resources](primer_ai_agents_comprehensive.html#further-reading-and-resources) section, for framework documentation and additional sources.

## Glossary

**Agent:** Autonomous system with LLM as decision-making core, tools for action, memory for context

**Tool Call:** Agent's request to execute external function (API, code, etc.)

**Trajectory:** Observable sequence of inputs, tool calls, arguments, observations, decision summaries, and outcomes for one task execution; does not require access to hidden chain-of-thought

**Reflection:** Self-analysis of failure mode to improve future attempts

**Hallucination:** An LLM-generated false or misleading claim; tool backing alone does not establish truth

**Context Window:** Maximum tokens available to LLM for input + output

**Vector Store:** Database of semantic embeddings for similarity search

**Episodic Memory:** Storage of past task executions for pattern learning

**ReAct:** Pattern: Decision summary → Action → Observation → Repeat; summaries document decisions without exposing hidden chain-of-thought

**MRKL:** Modular reasoning system routing tasks to specialised expert tools

**A2A:** Agent-to-Agent protocol for communication between independently deployed agents; use it when separate identity, endpoint, and task lifecycle matter

**MCP:** Model Context Protocol for standardised tool and resource interfaces

**Idempotency key:** A stable caller-supplied identifier reused across retries; it prevents duplicate effects only when the receiving service enforces deduplication for that key

**Durable execution:** Persisted workflow execution that can survive failure, pause for input, and resume from saved state

---

*Last updated: 1 January 2027. Companion to the comprehensive primer's September 2026 framework and product snapshot.*
