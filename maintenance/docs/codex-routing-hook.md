# Experimental Codex routing hook

`maintenance/scripts/check/codex_routing_hook.py --policy POLICY.json` reads a
Codex CLI `PreToolUse` payload on standard input and emits an allow or block
decision. A policy maps each `task_name` to a `model`, `reasoning_effort` and
non-empty `reason` under a `tasks` object. An explicit exception is another
named task with its own decision and reason. Missing or mismatched fields,
unknown tasks and invalid policy or payload block when the hook runs. A task may instead declare `"inherit": true` with a reason; this permits only omitted or null overrides and cannot establish the inherited values. Model IDs are supplied
by the caller, not frozen in the hook.

This is an experimental, opt-in CLI control. It does not install a hook, select
models, prove the actual model or effort used, verify that a task description
matches its name, or intercept a dispatch that bypasses the configured hook.
The active conversation harness may not support the same mechanism. Resolve
model availability and permissions separately, and record observed execution
settings only when an authoritative source exposes them. The hook does not check
whether a requested model or effort is available; availability and actual
execution are unknown without separate evidence. Do not log the
payload: task messages can contain private information. The hook emits only a
fixed decision and reason.

**Do not rely on this as mandatory enforcement.** In an isolated Codex CLI
0.178.0 test on 18 December 2026, configuring a nonexistent hook command still
allowed the synthetic subagent to start. The script blocks an unreadable policy
when it runs, including when the policy argument is missing. It cannot block
a dispatch if the CLI does not start it. A
preflight check alone cannot eliminate that runtime failure mode.

Run `python3 -m unittest maintenance.tests.test_codex_routing_hook` for synthetic CLI payload tests. Live
tests of the earlier prototype (not this revised implementation) on 18 December
2026 using Codex CLI 0.178.0 allowed a matching task,
blocked an unlisted task, and blocked a request when the policy file was
missing. These isolated sessions do not establish coverage in another harness.

For a bounded CLI session, create a policy file such as:

```json
{"tasks":{"review":{"model":"MODEL_ID","reasoning_effort":"medium","reason":"independent review"}}}
```

Configure a `PreToolUse` hook matching `collaborationspawn_agent`, invoking the
script with `--policy` and the absolute policy path. Use the CLI's normal hook
trust mechanism. Match the task name and explicitly requested settings at
dispatch; an omitted model or effort is rejected for explicit decisions; use an inheritance decision only when inheritance is authorised. Choose IDs from the active
catalogue and obey the harness's override rules. The policy is a mutable local
input, not a tamper-proof security boundary; an operator who can alter the
policy or omit the hook can change or bypass its decision.

For example, after replacing both absolute paths, pass this configuration
argument to the CLI:

```text
-c 'hooks.PreToolUse=[{matcher="collaborationspawn_agent",hooks=[{type="command",command="/absolute/path/codex_routing_hook.py --policy /absolute/path/policy.json"}]}]'
```

The script must be executable, or the command must invoke it through the
appropriate Python interpreter. Do not copy the temporary trust-bypass setting
used in the isolated experiments into a normal session.
