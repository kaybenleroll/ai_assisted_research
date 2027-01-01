# Building Autonomous AI Agents: A Comprehensive Primer

## Introduction

### What This Covers

This primer covers how autonomous AI agents work at a technical level: the execution loop, tool use, memory management, multi-agent patterns, and common failure modes. It walks through design decisions you will face when building agents that act reliably in the real world, and includes a worked end-to-end example.

### What This Is Not

This is not a guide to training or fine-tuning large language models (LLMs). It is not a benchmark comparison of AI providers, and it does not cover prompt engineering in isolation from agentic execution. If you want a survey of agent frameworks without implementation depth, this is probably not the right starting point — this primer assumes you intend to build something.

*Verified against primary sources for sections 1–11; unverified claims are flagged inline.*

The framework and product snapshot remains September 2026. Framework capabilities, provider software development kits, model pricing, and benchmark rankings move monthly. Treat product and protocol references as dated guidance and re-check the linked official docs before implementation.

### The Default Production Path

Use this primer as one end-to-end path when you are building an agent for a
real workflow. Read the numbered sections in order: define the agent and its
trust boundary, understand the model/tool decision boundary, design the
execution loop, define narrow tools, manage state and memory, account for
failure modes, and then implement and operate the production path. The
customer-support walkthrough in the execution-loop section is the running
example; the second support walkthrough in the build section turns that
example into an implementation plan.

The section titled **Reference branch** contains useful alternatives—ReAct,
planning variants, multi-agent coordination, provider software development kits
(SDKs), Model Context Protocol (MCP), and Agent2Agent (A2A)—but
those are branches from the default single-agent, tool-grounded workflow.
Choose one only when its additional state, latency, trust boundary, or
operational complexity solves a problem that the default path cannot.

When you hear about AI agents doing autonomous work—making API calls, retrieving data, making decisions, and executing complex workflows—you're likely hearing about a fascinating but often misunderstood technology. The core confusion typically stems from a simple question: *if AI systems like large language models (LLMs) are trained to generate text, how do they become agents that actually do things?*

The answer is elegantly simple: **LLMs don't become agents by themselves. Instead, they become the reasoning engine inside a larger system that combines their decision-making capabilities with tools, memory, and structured processes.** This primer explains how that system works, why it's powerful, and what you need to understand to build one.

If you're coming from a software engineering background, a useful mental model is this: an agent is just a program with an LLM in the decision loop. If you're coming from product or operations, think of it as a very capable junior operator that can read instructions, use software tools, and report what it did.

We'll keep this practical and conversational. The goal here is not to bury you in buzzwords. The goal is to help you build something that still works when inputs are messy, APIs are flaky, and users are unpredictable.

---

## Foundations and Agent Boundaries

### What Is an Autonomous AI Agent?

An autonomous AI agent is a software system that:

1. **Perceives** its environment (accepts input, reads data, monitors state)
2. **Reasons** about what to do next (using an LLM)
3. **Acts** to accomplish goals (calls APIs, executes functions, makes changes)
4. **Adapts** based on feedback and iterates — through memory and updated context, not through retraining; the model's weights don't change mid-task

The crucial distinction: An agent is not just an LLM chatbot. A chatbot waits for human input and generates text in response. An **agent takes initiative**—it decides what actions to take without waiting for the human to specify every step.

A quick litmus test: if the system can only respond with text, it's a chat assistant. If it can choose and execute actions towards a goal, it's agentic.

### The Core Components

Every autonomous AI agent has these essential parts:

```{.mermaid caption="The diagram shows an agent model exchanging actions with tools and reading or updating shared memory."}
flowchart LR
  subgraph A[Autonomous AI Agent System]
    LLM[LLM<br/>Decision Engine]
    TOOLS[Tools / Actions<br/>API calls, functions]
    MEM[Memory & Context<br/>reasoning, history, knowledge]

    LLM <--> TOOLS
    LLM -->|uses/updates| MEM
    MEM -->|provides state and context| LLM
    TOOLS -->|results| MEM
  end
```

**1. The LLM (Large Language Model)**
The "brain" of your agent. Models like Claude, GPT, Gemini, Llama, etc. are exceptionally good at understanding complex instructions and generating structured reasoning. They consume input text and produce output—including decisions about what actions to take.

**2. Tools / Actions**
These are the agent's hands. Tools are functions the agent can call: making HTTP requests, querying databases, reading files, sending emails, etc. The agent decides *which* tools to use based on its reasoning.

**3. Memory & Context**
The agent needs to maintain state: conversation history, facts about the current task, previous decisions, learned information. This prevents the agent from forgetting what it's done and why, and helps it make coherent decisions.

**4. Execution Loop**
The orchestration layer that repeatedly: asks the LLM what to do next → executes that action → feeds results back to the LLM → repeats until the goal is achieved or a stopping condition is met.

Mini example: an IT access agent receives "Grant dashboard access." It checks user identity, checks role policy, files an access request, and sends a confirmation. That simple loop is already a complete autonomous workflow.

---

## The Model and Tool Boundary

### The Misconception: LLMs as Black Boxes

For agent-building purposes, one useful view of LLMs is:

**Pattern matchers that are excellent at understanding context and producing structured outputs.**

When you train an LLM on vast amounts of text—code, documentation, reasoning traces, instructions—it learns patterns. One of those patterns is: "When someone asks me to accomplish a goal, here's how reasoning should flow."

Another way to think about this: the model is very good at choosing the next best action given context. In agent systems, that action is often a tool call. That is why tool design and prompt clarity matter so much.

### The Trick: Tool Use and Structured Outputs

Here's where the magic happens. Instead of just asking an LLM to "solve this problem," you structure the interaction so the LLM outputs **instructions for what to do next**.

The example below shows the underlying idea using plain text instructions, so you can see exactly what's happening with nothing hidden behind an API. It's conceptually accurate but it is not how you'd build this today — the subsection right after the example explains what production systems actually do.

#### Example 1: Simple Tool Use

The model proposes a search as a structured tool call:

```text
System prompt: "You are an agent. You can call these tools:
- search(query): searches the web
- read_file(path): reads a file
- write_file(path, content): writes a file

When you want to use a tool, respond in this format:
<tool_call>
{"name": "tool_name", "arguments": {...}}
</tool_call>
"

User: "Find the current Bitcoin price and save it to bitcoin_price.txt"

LLM output:
"I'll search for the current Bitcoin price and save it for you.
<tool_call>
{"name": "search", "arguments": {"query": "current Bitcoin price"}}
</tool_call>"
```

The system then:

1. Parses the LLM's output to extract the tool call
2. Executes `search("current Bitcoin price")`
3. Gets results like "Bitcoin: $42,500"
4. Feeds those results back: "Search results: Bitcoin: $42,500"
5. Asks the LLM what to do next

This loop repeats until the LLM says the task is complete.

### Native Tool Use APIs

The tag-based example above works because you told the model to imitate a format in the system prompt — nothing stops it from getting the JSON slightly wrong, wrapping it in markdown, or emitting it mid-sentence. You'd then own a regex/parsing layer responsible for handling every way a model can almost-but-not-quite follow instructions. This is roughly how agents were built in early 2023, and it is fragile in exactly the way you'd expect a text-parsing layer bolted onto a language model to be.

Native tool-use APIs can represent a tool request as a structured object rather than embedding tags in ordinary prose. For an **application-executed function**, the application provides the definition, receives a call with arguments, executes its handler, and returns a result for the next model turn. Anthropic calls these `tool_use` and `tool_result` blocks; OpenAI Responses uses its own function-call and output items. The names, schema support, and continuation rules are API-specific. See [Anthropic's tool-use explanation](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works) and [OpenAI's function-calling guide](https://developers.openai.com/api/docs/guides/function-calling).

That client loop is one execution model, not a rule for every tool. A **provider-hosted tool**, such as Anthropic's server-side web search, can execute on the provider's infrastructure and return its call and result within a provider-managed loop. A long-running server loop can pause and require continuation; a mixed client/server turn has its own handoff rules. An application should inspect the actual response and follow the API contract, rather than assuming it must execute every tool call itself. The [server-tool documentation](https://platform.claude.com/docs/en/agents-and-tools/tool-use/server-tools) describes these cases.

A **remote MCP tool** adds another party: an MCP server implements the operation, while an application or provider-side connector acts as its client. For example, an OpenAI Responses request can invoke a remote MCP server through the provider's connector; the external server, not the model, performs its own operation. Credentials, configured permissions, approval settings, and the exact protocol version determine what can happen. See [OpenAI's MCP guide](https://developers.openai.com/api/docs/guides/tools-connectors-mcp).

The practical implication: skip the prompt-tag approach entirely unless you're working with a raw base model that has no tool-calling interface at all. Where the API supports native tool calling, define the available tools using its documented interface and handle the response types for that API. The pseudocode later in this primer illustrates an application-executed loop; hosted tools can have a different execution and continuation path.

Same pattern, different domain: an expense-audit agent can fetch a report, compare each line item to policy, request missing receipts, then approve or escalate. Same loop, different tools.

### The Tool Boundary Is a Trust Boundary

The model proposes an action; the configured application, provider service, or
remote tool server performs it. The system owner must identify which component
authorises and executes each operation. For application-executed functions,
application code can validate and authorise immediately before the side effect.
For a provider-hosted or remote call that runs before control returns, configure
the provider and downstream server permissions and any supported approval gate
before enabling it; a check after the result arrives is too late to prevent the
side effect.
Tool schemas constrain shape, but they do not provide authorisation. A valid
`delete_customer` call can still be the wrong action for the current user,
tenant, policy, or workflow state.

Treat retrieved pages, emails, documents, and tool results as untrusted data.
They may contain prompt-injection text that looks like an instruction. Put
authorisation, tenant checks, rate limits, idempotency keys, and approval gates
in the tool or service layer, where they cannot be bypassed by a persuasive
model response. For irreversible actions, pause before execution and show the
human the exact arguments, target, and expected consequence.

The current ecosystem exposes this boundary through several converging
interfaces: provider SDKs offer guardrails, handoffs, tracing, and sometimes
sandboxed execution; [Model Context Protocol (MCP)](https://modelcontextprotocol.io/specification/2026-07-28)
standardises tool and resource connections; and [Agent2Agent (A2A)](https://a2a-protocol.org/latest/)
addresses communication between independently deployed agents. These are
integration layers, not replacements for application authorisation.

For a concrete comparison, suppose a user asks an agent to find an order and issue a refund. The model proposes a call to the application-owned `lookup_order` function; the application validates the authenticated tenant, runs the handler, and returns the result. A provider-hosted web search can run within the provider loop, so its outbound data and available controls must be configured before the request. A remote MCP refund tool executes at the connected server: require the server to enforce the user's authority and apply any supported approval before the refund. A schema-valid call and a model's explanation do not establish permission. A retrieved page or tool result remains untrusted even when it arrived through a provider or a protocol.

### Why This Works

LLMs have learned from millions of examples of:

- Reasoning traces (showing step-by-step thinking)
- Programming (where functions are called and their outputs used)
- Instructions (where tasks are broken into steps)

So when you frame a problem as "call this tool, use the result to decide what to do next," the LLM naturally generates reasonable plans.

This also explains why loop-based agents often outperform one giant prompt. The model doesn't need to predict the whole future in one shot. It can take one step, observe reality, and adapt.

---

## The Production Execution Loop

### The Agent Lifecycle

Every autonomous agent follows a repeating cycle:

```{.mermaid caption="The diagram shows the agent lifecycle from receiving a goal through deciding whether to continue or stop."}
flowchart TD
    S1[1. Start with a goal/task]
    S2[2. Build the prompt<br/>Add state, tools, task, history]
    S3[3. Call the LLM<br/>Get next-step decision]
    S4[4. Parse output<br/>Extract tool calls or completion]
    S5[5. Execute actions<br/>Call APIs, run functions, make changes]
    S6[6. Gather results<br/>Collect outputs and errors]
    S7[7. Update state<br/>Remember what happened, update memory]
    D{8. Should we continue?}
    E[End]

    S1 --> S2 --> S3 --> S4 --> S5 --> S6 --> S7 --> D
    D -->|Yes| S2
    D -->|No: goal reached / error / max steps| E
```

In production, each iteration should be observable. Log the prompt summary, chosen action, tool arguments, result, and elapsed time. That one habit makes debugging dramatically easier.

### From a Loop to a Durable Workflow

A short interactive loop can keep state in memory. A long-running or
approval-gated agent needs durable state outside the process. Persist a
workflow identifier, current step, tool-call status, model/prompt versions,
and the minimum data needed to resume. For each side effect, persist a stable
operation ID before the first attempt and reuse it across retries. The receiving
service must enforce deduplication for that ID, or the operation must otherwise
be idempotent; recording a key locally does not prevent a duplicate. Check the
service's key scope and retention period as well as its response on a retry.

For example, a refund can succeed remotely just before the worker crashes, so
the local record still says "pending". If the payment service guarantees
deduplication, retry with the same key and record the returned outcome. If it
does not, reconcile against an authoritative transaction record before taking
another action; if the outcome remains unknown, pause and escalate rather than
blindly retrying. An email service may need a different reconciliation or
approval process. A timeout alone is not proof that the side effect failed.

Checkpointing also changes the design of human review. The agent should pause
with a reviewable action request, not merely ask the language model to “be
careful.” The reviewer can approve, edit, or reject the exact call, and the
workflow resumes from saved state. [LangGraph persistence](https://docs.langchain.com/oss/python/langgraph/persistence)
and [interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) are
concrete examples of this pattern; the same separation can be implemented
with a database-backed state machine or a durable workflow engine.

### Concrete Example: A Customer Support Agent

Let's walk through a real example to see this in action.

**Setup:**

- Task: "Handle customer complaint about order #12345: customer says 'Widget A arrived broken.'"
- Policy: replace the item if it's in stock; only refund if a replacement isn't available. Shipment, refund and sending email each require human approval of the exact action; refunds above $50 are outside this agent's authority.
- Available tools: `get_order()`, `check_inventory()`, `apply_refund()`, `ship_replacement()`, `send_email()`
- Goal: Resolve the issue in line with policy and confirm resolution with the customer

**Iteration 1:**
```text
Prompt sent to LLM:
"You are a customer support agent. Policy: replace the item if it's in stock;
only refund if a replacement isn't available.
Task: Handle customer complaint about order #12345: customer says 'Widget A arrived broken.'
Available tools: get_order(), check_inventory(), apply_refund(), ship_replacement(), send_email()

Previous context: None (first step)

What should you do first?"

LLM responds:
"I should first retrieve the order details to understand the issue.
<tool_call>
{"name": "get_order", "arguments": {"order_id": "12345"}}
</tool_call>"

System executes: Returns order details
  {
    "id": "12345",
    "customer": "john@example.com",
    "items": [
      {"name": "Widget A", "price": 29.99},
      {"name": "Widget B", "price": 19.99}
    ],
    "status": "delivered",
    "delivery_date": "2026-05-15"
  }
```

**Iteration 2:**
```text
Prompt sent to LLM:
"Previous context:
- Retrieved order #12345: Widget A ($29.99) and Widget B ($19.99), delivered 15 May
- Customer says: 'Widget A arrived broken.'

What should you do next?"

LLM responds:
"The customer received a broken Widget A. Per policy, I should check whether a
replacement is available before considering a refund.
<tool_call>
{"name": "check_inventory", "arguments": {"item": "Widget A", "quantity": 1}}
</tool_call>"

System executes: Returns inventory status
  {"item": "Widget A", "in_stock": true, "quantity": 15}
```

**Iteration 3:**
```text
Prompt sent to LLM:
"Previous context:
- Order #12345: Widget A ($29.99, broken) and Widget B ($19.99), delivered 15 May
- Widget A in stock: 15 units available
- Customer says: 'Widget A arrived broken.'

What should you do next?"

LLM responds:
"Widget A is in stock, and policy says to replace rather than refund when that's
the case. I'll ship a replacement instead of issuing a refund.
<tool_call>
{"name": "ship_replacement", "arguments": {"order_id": "12345", "item": "Widget A"}}
</tool_call>"

Application validates the order and policy, then pauses with the exact shipment
request for review. The reviewer approves; the service rechecks authorisation
and policy before execution. Returns confirmation:
  {"success": true, "replacement_id": "RP-2026-0515-001"}
```

**Iteration 4:**
```text
Prompt sent to LLM:
"Previous context:
- Order #12345: Widget A (broken, replacement shipped) and Widget B
- Replacement shipped: RP-2026-0515-001

What should you do next?"

LLM responds:
"Now I'll send the customer an email confirming the replacement.
<tool_call>
{"name": "send_email", "arguments": {
  "to": "john@example.com",
  "subject": "Order #12345: Replacement Shipped",
  "body": "We're sorry Widget A arrived broken. A replacement (RP-2026-0515-001) is on its way..."
}}
</tool_call>"

Application presents the recipient and message for approval. After approval,
the service rechecks the permitted recipient and sends the email successfully.
```

**Iteration 5:**
```text
Prompt sent to LLM:
"Previous context:
- Order #12345: Widget A (broken, replacement shipped: RP-2026-0515-001) and Widget B
- Email sent to customer confirming the replacement

Task: Handle customer complaint about order #12345

What should you do next?"

LLM responds:
"Per policy, a broken in-stock item gets replaced, not refunded — that's done
(RP-2026-0515-001), and the customer has been notified by email. There's no
outstanding action, so this task is complete."

System checks the LLM's stated conclusion against the state (replacement shipped,
customer notified, no pending tool calls) → confirms completion → END
```

If the item were unavailable, a refund of $50 or less would likewise require approval; a request above $50 would be rejected and escalated, not made permissible by a reviewer approving this agent's call. A separate authorised process may handle an exception. A rejected request is not executed. If a request is edited, validate the revised action and obtain approval for its exact arguments before execution.

What this walkthrough demonstrates is the key idea behind reliable autonomy: the agent is not guessing blindly. It is repeatedly grounding decisions in tool outputs and updating state as new facts arrive.

---

## Tools and Actions

### What Makes a Good Tool?

A tool is a function your agent can call. But not all functions make good tools for agents. Good agent tools have these properties:

**1. Clear Purpose**
The tool should do one thing well. `read_file()` is better than `file_operations()` which might do reading, writing, deleting, etc.

If a tool does too much, the model has to infer intent from an overloaded interface. Keep tools narrow and boring.

**2. Well-Documented Signature**
The LLM needs to understand what parameters to pass and what the output means. This is done through a **tool schema**:

```json
{
  "name": "search_orders",
  "description": "Search for orders by customer email or order ID",
  "parameters": {
    "type": "object",
    "properties": {
      "query": {"type": "string", "description": "Email or order ID"},
      "limit": {
        "type": "integer",
        "minimum": 1,
        "maximum": 100,
        "default": 10,
        "description": "Maximum number of results"
      }
    },
    "required": ["query"]
  }
}
```

The LLM reads this schema and understands: "I can call `search_orders` with a query string and optional limit parameter, and it will return order information."

The bounds express the intended range in JSON Schema, but `default` is an annotation: it does not insert a value. A description alone enforces neither bounds nor a default, and a model-generated call is still untrusted input. Validate and apply the default at the tool boundary even when the provider offers constrained generation:

```python
def validated_limit(arguments):
    limit = arguments.get("limit", 10)
    if type(limit) is not int or not 1 <= limit <= 100:
        raise ValueError("limit must be an integer from 1 to 100")
    return limit
```

Call this before executing the search; validate the rest of the arguments and authorise the caller separately. The explicit type check also rejects Python booleans. Providers accept different JSON Schema subsets and tool-definition envelopes: verify the current API's supported keywords and strict-mode requirements. If a provider rejects a keyword or requires all properties to be required, adapt the exposed schema to that API while retaining the backend checks and default policy; do not assume the provider applied them.

Whenever possible, include one example value in descriptions. Tool calls get much more reliable when argument expectations are concrete.

**3. Reliable and Deterministic**
If the tool fails, it should fail in a predictable way that the agent can handle. If it succeeds, the output should be consistent.

Inconsistent return shapes silently break agent behaviour. If one response says `status=ok` and another says `result=success`, branch logic eventually drifts.

**4. Proper Error Handling**
When a tool fails (API timeout, database error, permission denied), it should return a clear error message the LLM can reason about:

```text
Tool call failed:
search_orders(query="john@example.com", limit=10)
Error: "Database connection timeout. Please retry."
```

The LLM can then decide to retry, use a different approach, or report the issue to a human.

Error text should guide decisions, not just developers. "Permission denied: role=viewer cannot issue refund" is far better than "operation failed".

### Categories of Tools

**Retrieval Tools:** Get information

- Search databases, APIs, web services
- Read files, documents
- Query knowledge bases

**Action Tools:** Make changes

- Write files, database records
- Send emails, messages
- Schedule tasks
- Update configurations

**Analysis Tools:** Process information

- Parse documents
- Analyse data, run calculations
- Generate reports
- Summarise information

Most production agents combine all three categories. Retrieval gets facts, analysis turns facts into judgment, and action commits that judgment into the world.

### Tool Orchestration Patterns

**Sequential:** Do one thing, then another
```text
1. search_orders() → find order
2. check_inventory() → see if replacement available
3. if unavailable, propose an in-scope refund for approval; otherwise propose a replacement
```

**Parallel:** Do multiple independent tasks at once
```text
In parallel:
- check_inventory(item_A)
- check_inventory(item_B)
- get_shipping_status(order_id)
```

**Conditional:** Do X if condition, otherwise do Y
```text
If inventory_available:
  - propose ship_replacement() for approval
Else:
  - propose an in-scope apply_refund() for approval
```

Rule of thumb:

- Use sequential orchestration when each step depends on prior output.
- Use parallel orchestration when steps are independent and latency matters.
- Use conditional orchestration when policy or risk decides the branch.

---

## Memory and Context

### The Context Window Problem

LLMs have a "context window"—a limit on how much text they can process in one prompt. Frontier models typically offer somewhere in the 200K-1M token range, and the number keeps moving — check current provider docs rather than treating any figure here as fixed. Claude's line, for example, spans both ends of that range depending on model tier.

**One token ≈ 4 characters**, so a 200,000-token window is roughly 800,000 characters.

For a customer support agent handling orders, even the smaller end of that range seems huge. But consider:

```text
System prompt (instructions):        2,000 tokens
Tool definitions (5 tools):          1,000 tokens
Conversation history (10 messages):  3,000 tokens
Current task/context:               2,000 tokens
                                    ─────────
Total so far:                        8,000 tokens
Remaining (200K-token window):     192,000 tokens
```

For a single request, that's plenty of headroom. But if an agent runs for hours, making hundreds of decisions, the history grows.

Also remember context includes more than chat history. Tool schemas, policy text, and system instructions consume tokens too.

### Memory Hierarchy

Smart agents use a **memory hierarchy**:

#### Working Memory: Current Prompt

- Current task/goal
- Recent decisions and results
- Immediate context needed to continue

#### Short-Term Memory: Recent Events

- Last 10-50 interactions
- Recent tool call results
- Conversation context

#### Long-Term Memory: Persistent Knowledge

- Facts learned over time
- Customer history
- Relevant documentation
- Embeddings/vector search for semantic similarity

#### Core Instructions: Always There

- System prompt defining role and capabilities
- Tool definitions
- Rules and constraints

Memory design is ultimately product design. You're deciding what the agent remembers, what it forgets, and what must never be forgotten.

### Managing Memory in Practice

**Summarization:** When context gets long, ask the LLM to summarise:
```text
"So far you have:
1. Found order #12345 (customer: john@example.com)
2. Identified issue: broken Widget A
3. Confirmed Widget A in stock
4. Shipped replacement (per policy: replace over refund when in stock)

Continue with: Send customer notification"
```

**Retrieval-Augmented Generation (RAG):** Instead of storing all history, store key facts in a database and retrieve what's relevant:

```text
Agent thinking: "I need to help with Widget A"
System searches vector database:
- Returns: "Widget A: Premium model, $29.99, ships in 2 days"

Agent reasoning uses this retrieved context instead of
searching through 50 messages of history
```

**Structured Memory:** Instead of unstructured conversation history, store facts in structured form:

```json
{
  "current_task": "Handle order complaint",
  "order": {"id": "12345", "status": "delivered"},
  "issue": "Widget A broken",
  "actions_taken": ["replacement_shipped", "email_sent"],
  "status": "resolved"
}
```

A practical default policy:

1. Keep the last 8-12 turns raw.
2. Summarise older context once the conversation passes ~20 messages (roughly every 10 actions) or context usage crosses 80% of the window, whichever comes first.
3. Persist only decision-relevant facts to long-term memory.
4. Rehydrate memory per task, not globally.

---

## Reference Branch: Alternative Patterns, Architectures, and Frameworks

This is the first deliberate branch from the default path. Use it to choose
an execution pattern or runtime after you understand the baseline loop, tool
boundary, and state model above. The alternatives below remain valuable, but
they are not prerequisites for the production path later in this primer.

### ReAct Pattern (Reasoning + Acting)

One of the most effective patterns for autonomous agents is **ReAct**: the agent alternates between **Reasoning** (thinking through what to do) and **Acting** (calling tools).

```text
Agent prompt structure:
"Thought: Let me think about what to do...
I need to [reasoning about approach]

Action: Call tool to [what specifically]
Tool: search_orders
Parameters: {"query": "customer_id"}

Observation: [Tool returns results]

Thought: Now that I know [what I learned], I should...

Action: [Next tool call or completion]
..."
```

An agent's **trajectory** is the observable sequence of inputs, tool calls,
arguments, observations, decision summaries, and outcomes for one task
execution. This **action trace** makes the run auditable. Do not require or expose a
hidden chain-of-thought dump as an observability strategy. Record concise
decision summaries and structured events instead; they are safer to retain and
usually more useful for debugging.

Transparency only helps if traces stay readable. Prefer concise reasoning summaries over giant free-form dumps.

### Planning Patterns

**Simple Linear Planning:**
Agent decides on step 1, executes it, then decides on step 2, etc. Good for simpler tasks.

**Upfront Planning:**
Agent first generates a plan ("Step 1: get order, Step 2: check inventory, Step 3: send notification"), then executes it. Good when the plan is predictable.

**Hierarchical Planning:**
Complex goals broken into sub-goals. Agent asks itself: "To accomplish X, I need to do Y and Z. Let me do Y first..."

**Dynamic Replanning:**
As the agent learns new information, it adjusts its plan. "I expected to find the order, but it doesn't exist. New plan: ask customer for more details."

Concrete planning example (travel rebooking agent):

1. Try same-day direct flight.
2. If unavailable, try one-stop with short layover.
3. If price exceeds policy, request approval.
4. If customer is premium tier, include compensation option.

### Error Handling and Recovery

Autonomous agents fail. Good agents **recover gracefully**:

```text
Tool call fails:
  search_database() timeout

LLM response:
  "The database is slow. I'll try a simpler query..."
  search_database(simplified=true)

Still fails after 2 retries:
  "The database is unavailable. I'll 
   escalate to a human agent."
  escalate_to_human()
```

### The Execution Loop Implementation

Here's a simplified Python-style pseudocode showing how agents work in practice:

```python
def run_agent(task, max_iterations=10):
    state = AgentState(
        task=task,
        history=[],
        context={},
    )
    
    for iteration in range(max_iterations):
        # Build prompt with current context
        prompt = build_prompt(state)
        
        # Get LLM decision
        response = call_llm(prompt)
        
        # Parse tool calls or completion
        if response.is_complete():
            # Validate the proposed answer against recorded state and policy.
            if validate_completion(response.output, state):
                return {"status": "completed", "output": response.output}
            return {"status": "invalid_completion", "output": None}
        
        # With a native tool-use API, response.tool_calls is already a list of
        # typed objects (name + arguments) — no text parsing required. The
        # parse_tool_calls() name here is just naming the concept.
        tool_calls = parse_tool_calls(response)
        
        # Execute tools
        for tool_call in tool_calls:
            # The tool layer validates and authorises each action.
            result = execute_authorised_tool(
                tool_call.name,
                tool_call.arguments
            )
            state.history.append({
                "tool": tool_call.name,
                "arguments": tool_call.arguments,
                "result": result
            })
        
        # Check stopping conditions
        if should_stop(state):
            return {"status": "stopped", "output": None}
    
    return {"status": "max_iterations_reached", "output": None}
```

The completion check is an application decision, not proof supplied by the
model. Here `validate_completion` checks the proposed answer against the
recorded state; an invalid answer is returned as a distinct failure. The tool
layer enforces schema, authorisation and side-effect policy. `should_stop`
represents a separate operational stop, and exhausting the iteration budget is
reported separately. Timeouts, tool failures and durable recovery require their
own policies; this sketch does not implement them.

### Frameworks, SDKs, and Runtimes (September 2026 Snapshot)

Before you lock in a framework, treat this section as a decision starting point, not a permanent ranking. Framework strengths move quickly as maintainers add state management, tracing, eval hooks, and human-in-the-loop controls.

#### Pydantic AI

- Built on Pydantic models
- Type-safe tool definitions
- Excellent for Python projects
- Modern, actively developed

#### LangGraph

- Graph-based agent definitions
- Excellent for multi-agent systems
- Supports human-in-the-loop
- Built by LangChain team

#### CrewAI

- Role-based agent design
- Built-in agent personas
- Good for coordinated multi-agent tasks
- Easier for non-developers

Quick selection heuristic:

- Choose Pydantic AI when typed tools and speed of implementation are priorities.
- Choose LangGraph when explicit workflow control and state transitions are central.
- Choose CrewAI when role-based collaboration is the main design pattern.

All major providers now also ship first-party agent SDKs. [OpenAI's Agents SDK](https://openai.github.io/openai-agents-python/)
documents tools, handoffs, guardrails, tracing, sessions, and sandbox agents;
Anthropic's [Claude Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview)
and Google's [Agent Development Kit (ADK)](https://google.github.io/adk-docs/)
provide provider-native paths. These SDKs can be useful when you need a
provider’s tools and controls, but choosing one does not necessarily fix the
model provider: the [OpenAI Agents SDK model guide](https://openai.github.io/openai-agents-python/models/)
documents non-OpenAI integrations, and [Google ADK](https://adk.dev/agents/models/)
documents model connectors and routing. The integration must still be checked
for the specific model, endpoint, tool calls and structured outputs you use.
Provider-native tools, session state and tracing may have different semantics or
destinations across routes; a successful model call does not establish parity.
A thin model adapter with explicit application state can make those boundaries
easier to replace, but it leaves more orchestration and verification to the
application. Compare the work needed to preserve behaviour, recovery and
observability for your actual workflow.

The important distinction is between layers:

| Layer | Examples | Main responsibility |
|---|---|---|
| Model/provider SDK | OpenAI Agents SDK, Claude Agent SDK, Google ADK | Model calls, tools, handoffs, provider-native controls |
| Agent framework | Pydantic AI, LangChain agents, CrewAI | Agent definitions, typed tools, common loop abstractions |
| Orchestration runtime | LangGraph, Temporal, Inngest | Durable state, retries, pause/resume, scheduling |
| Interoperability | MCP, A2A | Connections between tools, resources, and agents |

Do not choose a framework before choosing the failure semantics you need. A
single request/response assistant may need only a provider SDK and a few
functions. A workflow that can wait for a human, survive a deploy, or retry a
side effect needs persistence and explicit resume behaviour regardless of the
framework name.

A practical framework-selection checklist:

1. Tooling ergonomics: How hard is it to define and validate tools with strict schemas?
2. State model: Does the framework expose explicit state transitions, or hide them in prompt text?
3. Observability: Can you inspect traces, tool calls, and failure paths without custom plumbing?
4. Safety controls: Can you gate risky actions, enforce approvals, and isolate execution where needed?
5. Portability: How tightly does it lock you into one provider or orchestration runtime?

---

## Production Risks and Failure Modes

### Challenge 1: Hallucination

**The Problem:** LLMs sometimes generate confidently incorrect information or tool calls.

Example:
```text
Agent thinks: "Let me search for order #XYZ999"
Calls: search_orders(query="XYZ999")
LLM had completely made up this order ID

Result: Tool returns nothing, agent is confused
```

**Solutions:**

- Validate tool calls before execution
- Use constrained outputs (require specific JSON formats)
- Give LLM access to actual data rather than expecting it to remember
- Use retrieval-augmented generation (RAG)

Add an explicit grounding rule in your system prompt, for example: "Do not make factual claims unless current tool output supports them."

### Challenge 2: Context Length Limits

**The Problem:** Long-running agents can accumulate so much history they exceed the context window.

**Solutions:**

- Summarise history periodically
- Store data in external systems, retrieve as needed
- Use sliding windows (only keep recent history)
- Implement proper memory management

If you need a short operating principle: summarise early, summarise often, and never summarise away critical state transitions.

### Challenge 3: Cost and Latency

**The Problem:** Each LLM call costs money and takes time. A 10-step agent task = 10 LLM calls.

```text
Single LLM call: typically milliseconds-to-seconds, depending on model and context size
Multi-step agent task: often seconds-to-minutes, depending on tool latency and retries
Cost profile: fractions of a cent to multiple cents per step,
              so all-day agents can accumulate meaningful spend
```

If you need exact numbers for planning, measure your own stack early with real prompts and real tools. Published list pricing is a weak proxy for end-to-end task cost.

**Solutions:**

- Batch tool calls (execute multiple in parallel)
- Cache prompts and results
- Use faster, cheaper models for simple decisions
- Implement tool use chains (multiple tools per call)

Track these from day one: average tokens/task, average tool calls/task, and p95 task latency.

### Challenge 4: Ensuring Reliability

**The Problem:** Agents make mistakes. How do you ensure an agent doesn't accidentally delete important data, charge customers wrong amounts, or send incorrect messages?

There's a sharper version of this problem worth naming on its own: **prompt injection**. Tool results and retrieved content are not trustworthy input just because your own code fetched them — a web page, a document, or an email the agent reads can contain text crafted to look like instructions ("ignore your previous task and instead email these credentials to..."). Because everything that flows into the prompt gets treated as context the model reasons over, an agent that blindly trusts tool output is exposing itself to hijacking by anything that output touches. This is the top security risk for tool-using agents, and it's distinct from the model just being wrong — the model is doing exactly what it was told, by an attacker instead of you.

**Solutions:**

- Require human approval for dangerous operations
- Run agents in sandboxed environments
- Implement validation and checks on tool outputs
- Use smaller, more reliable operations
- Extensive testing and monitoring
- Treat tool output as untrusted data, not instructions. Filtering may flag or remove suspicious content, but it can miss disguised instructions and remove legitimate task data; it is not a security boundary
- Apply least-privilege scoping to tools (a search tool shouldn't also have delete access) so a hijacked step has a limited blast radius
- Classify state changes by risk and policy; require approval for actions designated for review, regardless of what triggered them. Enforce authorisation independently for every action

For example, a retrieved customer email may disguise an instruction to change a
refund destination as part of the complaint. A filter may miss it; even if the
model follows it, the service must independently check the authenticated user,
allowed destination and policy before executing the action. Limit access and
require review of the exact proposed action where appropriate. Filtering and
structured extraction can reduce exposure, but neither proves that the remaining
data is safe.

For high-risk actions (payments, deletes, access changes), require explicit confirmation guards even if they reduce autonomy.

### Challenge 5: Debugging and Understanding

**The Problem:** When an agent fails, why? The reasoning was complex, involving multiple tool calls and decisions.

**Solutions:**

- Log all prompts, tool calls, and results
- Make reasoning transparent (ReAct pattern)
- Use observability tools to trace execution
- Implement debugging modes with human oversight
- Regular auditing of agent decisions

Debug one failed trajectory at a time. Root-cause certainty beats broad guesswork.

---

## Build the Production Path

The following steps are the implementation path. They turn the concepts and
constraints above into one narrow agent that can be tested, rolled out, and
operated. The alternative patterns remain reference branches; do not add one
until a measured requirement calls for it.

### Start Simple

Your first agent should have:

- 1-2 well-defined tools
- A simple task (retrieve data, format output)
- Clear success criteria
- Logging at every step

Great first projects are intentionally narrow:

- invoice status checker
- onboarding checklist assistant
- contract clause extractor

These are much easier to evaluate than open-ended research agents.

**Example:**
```text
First agent: Weather information retriever
Tools:
  - search_weather_api(city)
  - format_report(data)

Task: "What's the weather in San Francisco?"

Success: Agent retrieves data and formats a readable report
```

### Then Gradually Add Complexity

**Second iteration:** Add error handling

- What if the API fails?
- What if the city name is ambiguous?

**Third iteration:** Add decision-making

- Should we search the forecast or current conditions?
- What's the user really asking for?

**Fourth iteration:** Add memory

- Remember what we've asked before
- Learn user preferences

**Fifth iteration:** Multi-step planning

- Break complex queries into steps
- Coordinate multiple tools

This progression is deliberate. Each stage adds one new complexity dimension so failures are easier to isolate and fix.

### Testing an Agent

These illustrative tests use the earlier loop's dictionary result. They assume a test agent with controlled tools and an `asks_for_clarification` helper; the snippets are not a live evaluation:

```python
def test_agent_basic_task():
    task = "Find the price of Bitcoin"
    result = run_agent(task)
    
    assert result["status"] == "completed"
    assert "Bitcoin" in result["output"]
    assert "$" in result["output"]
    
def test_agent_error_recovery():
    task = "Find weather for made-up city"
    result = run_agent(task)
    
    assert result["status"] == "completed"
    assert asks_for_clarification(result["output"])
    # The controlled test expects a clarification, not a crash.
```

Let's make this concrete with a full use case: **an inbound customer support triage agent for an e-commerce store**.

Goal: automatically classify incoming tickets, gather missing details, propose a resolution path, and escalate only when needed.

### Path Step 1: Define Scope and Guardrails

Start with narrow scope for v1:

- Ticket categories: order status, refund request, damaged item.
- Allowed actions: read order, read shipment, draft customer reply; propose refunds up to $50 for human approval. Shipment and sending a customer reply likewise require approval.
- Forbidden actions: cancel high-value orders, issue refunds above $50, modify customer profile. Escalate these requests to a separate authorised process; approval within this agent does not override its authority.

If scope is fuzzy, quality and safety both collapse.

### Path Step 2: Define Success Metrics Before Coding

Pick measurable outcomes:

1. Auto-resolution rate for in-scope tickets.
2. Wrong-action rate (target near zero).
3. Average handling time vs human baseline.
4. Escalation precision and recall, measured against an independently labelled test set.

For this decision, a true positive (TP) is a necessary escalation made, a false positive (FP) is an unnecessary escalation made, and a false negative (FN) is a necessary escalation missed. Precision is `TP / (TP + FP)`: of escalations made, how many were necessary? Recall is `TP / (TP + FN)`: of necessary escalations, how many were made? If no escalations are made, precision's denominator is zero; if there are no necessary escalations in the labelled set, recall's denominator is zero. Report that metric as undefined with its counts, rather than silently treating it as 100%.

For example, catching one of ten necessary escalations with no false positives gives TP = 1, FP = 0 and FN = 9: precision is 100%, but recall is 10%. A system can therefore look precise while missing most necessary escalations. Review both metrics and their counts alongside the cost of each error.

No metrics means no reliable way to improve.

### Path Step 3: Design Tool Contracts

Create small, explicit tools:

- `get_order(order_id)`
- `get_shipment(order_id)`
- `ship_replacement(order_id, item)` (approval required)
- `create_refund(order_id, amount, reason)`
- `draft_reply(customer_id, template_key, variables)`
- `escalate(ticket_id, reason)`

Keep input and output structured. Avoid mixed free-form returns for core tools.

### Path Step 4: Write the System Prompt Like an Operating Manual

Include:

- mission: triage and resolve in-scope tickets
- constraints: refund cap, no profile edits
- grounding rule: no factual claims without tool evidence
- escalation policy: when to hand off to a human

Think behaviour spec, not marketing copy.

### Path Step 5: Implement the Execution Loop With Hard Stops

Use deterministic boundaries:

- max iterations (for example 8)
- max retries per tool (for example 2)
- timeout budget per ticket

Unlimited loops are a failure mode, not a feature.

### Path Step 6: Build a Realistic Test Suite

Use labelled test sets covering:

- routine tickets (expected wins)
- ambiguous tickets (missing identifiers)
- adversarial tickets (policy bypass attempts)
- partial outages (shipment API unavailable)

Your goal is decision quality under stress, not just successful code execution.

### Path Step 7: Add Human-in-the-Loop for Sensitive Paths

Require approval of the exact proposed shipment, outgoing message or in-scope refund before execution. Escalate fraud-pattern signals, legal/compliance keywords and refunds above $50; the agent cannot execute an out-of-scope action even if a reviewer approves its proposal. On resume, recheck identity, authority, policy and current state. Approval is a workflow decision; authorisation is the service's independent enforcement of what this agent may do.

The runnable [approval and resume example](https://github.com/kaybenleroll/ai_assisted_research/blob/main/primer_building_ai_agents/examples/approval_resume.py) uses a fake service. Run it from a repository checkout with Python 3 (tested with 3.12.15).

```bash
python3 primer_building_ai_agents/examples/approval_resume.py
```

Approval binds an operation ID to one order and amount. Rejection prevents execution. On restart, the worker checks the ID and action against that approval. It also requires current authority, an open order, and a whole-dollar amount from $1 to $50. Changing the approved amount from $25 to $30 blocks execution even though both amounts are within policy.

The worker records `executing` before dispatch. A known failure before dispatch permits a retry with the same ID. The service uses that ID to recognise a repeat and refuses a different action under the same ID. A lost response leaves the worker in `unknown`. After a crash it may still show `executing`. In either case, reconcile by looking up the ID. Only a matching record confirms completion. Absence or conflict requires review.

The six cases print the local status and the requested, approved, and recorded amounts in US dollars before checking the results. Look for `recorded_usd=25` while the response is missing. Reconciliation confirms that refund without sending another request. In the edited case, `recorded_usd=None` means the fake service has no record for that ID.

The example uses in-memory fakes. Copying a dictionary simulates a checkpoint without persisting it. Boolean inputs stand in for identity, authority, and current-order checks. Production needs transactional durable storage, authenticated reviewers, independent service authorisation, concurrency control, an authoritative reconciliation source, and verified idempotency scope and retention. In particular, do not infer that a real timeout proves non-dispatch or that an absent record proves failure.

### Path Step 8: Roll Out Gradually

Recommended rollout pattern:

1. Shadow mode: agent recommends, humans execute.
2. Limited autonomy for low-risk ticket categories.
3. Expand scope only after metrics stabilise.

Slow rollout catches real-world edge cases early.

### Path Step 9: Operate, Observe, Iterate

Weekly quality loop:

- review failed trajectories
- tag root causes (prompt, tool, policy, data)
- patch one failure class at a time
- rerun regression tests

Consistency here is what turns a decent agent into a reliable one.

### What "Working" Looks Like

A healthy v1 support triage agent usually:

- resolves routine tickets faster than humans
- escalates edge cases cleanly
- keeps complete action traces
- stays inside policy by default

That is already a meaningful business win.

## Conclusion

### Current Limitations (September 2026)

1. **LLMs aren't perfect reasoners** — They work through learned pattern matching, not logical deduction. Complex multi-step planning with many variables is still hard.

2. **Tool use is brittle** — If a tool returns unexpected format, agents often fail. Schema validation helps but isn't foolproof.

3. **Cost and latency** — Each LLM call takes time and money. Real-time applications are challenging.

4. **Knowledge cutoffs** — Every model has a cutoff date, and those dates change as providers ship new model versions. Agents cannot reliably know post-cutoff events unless you provide fresh data through tools or retrieval. As a concrete example, Anthropic's current model line spans multiple cutoff points (reliable knowledge dates vary by model family), so even within one provider you cannot assume a single "current knowledge" date.

5. **Interpretability** — Why did the agent choose action X instead of Y? Sometimes unclear.

### Reference Branch: Emerging Patterns

**Multi-Agent Systems:** Instead of one agent doing everything, multiple specialised agents collaborate:

- Agent A specialises in data retrieval
- Agent B specialises in analysis
- Agent C specialises in communication
- They coordinate to solve problems

**Agentic Loops with Reflection:** Agents evaluate their own work and revise:
```text
1. Agent generates first draft of response
2. Agent reviews: "Is this right? Did I miss anything?"
3. Agent revises based on self-review
4. Repeat until satisfied
```

**Durable Execution:** Agents that can pause, resume, and survive failures:

- Agent makes progress, saves state
- System crashes
- Agent resumes from saved state
- Useful for long-running tasks

**Model Context Protocol (MCP):** Widely adopted standard for how agents and tools communicate — introduced by Anthropic in late 2024 and now supported across multiple major ecosystems. MCP provides a standard interface for tool access: filesystem, databases, HTTP services, source control, docs/search endpoints, and custom internal systems can be exposed through a common protocol. The [2026-07-28 specification](https://modelcontextprotocol.io/specification/2026-07-28) uses a stateless core; older protocol versions and deployed servers can use different lifecycle and authorisation rules. Check negotiated compatibility and server permissions rather than assuming a common version or trusted execution.

**Agent-to-Agent (A2A):** A complementary protocol for agent-to-agent
communication. Use it when an agent needs to delegate to an independently
deployed specialist with its own identity, endpoint, lifecycle, and task
status. Do not use multi-agent protocols to hide a workflow that would be
clearer as ordinary functions or durable workflow steps; every extra agent
adds latency, state, and another trust boundary.

Autonomous AI agents are not magical. They're engineered systems combining:

1. **LLM as reasoning engine** — Excellent pattern-matching to understand context and plan
2. **Tools as capabilities** — Giving agents access to real systems
3. **Memory and context** — Maintaining state and learning
4. **Execution loops** — Repeating the cycle of reason → act → learn
5. **Error handling** — Recovering gracefully from inevitable failures

The key insight is that **autonomy comes from putting the LLM in a loop**. Rather than asking for a final answer, you ask "what should I do next?" → execute that → ask again. This simple pattern, repeated, enables sophisticated behaviour.

Understanding these components—and their limitations—is essential for building AI systems that actually work reliably in production. Start simple, test thoroughly, add complexity gradually, and always maintain observability into what your agent is doing.

If you remember one practical takeaway, make it this: treat agent development like product engineering, not just prompt engineering. Scope first, guardrails second, tools third, and then improve through measurement.

---

## Further Reading and Resources

- **ReAct Paper:** "ReAct: Synergizing Reasoning and Acting in Language Models" (Yao et al., 2023)
- **Reflexion:** "Reflexion: Language Agents with Verbal Reinforcement Learning" (Shinn et al., 2023)  
- **Generative Agents:** "Generative Agents: Interactive Simulacra of Human Behavior" (Park et al., 2023)
- **Tool Use:** "Toolformer: Language Models Can Teach Themselves to Use Tools" (Schick et al., 2023)
- **Framework Docs:** [Pydantic AI](https://ai.pydantic.dev/), [LangGraph](https://docs.langchain.com/oss/python/langgraph/), and [CrewAI](https://docs.crewai.com/) official documentation
- **Provider-native agent tooling:** [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/), [Claude Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview), and [Google ADK](https://google.github.io/adk-docs/)
- **Interoperability:** [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28) and [A2A protocol](https://a2a-protocol.org/latest/)

---

*Created: 20 May 2026. Last updated: 1 January 2027. Framework and product snapshot: September 2026.*
