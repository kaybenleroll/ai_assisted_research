# Codex for Claude Code Users: A Practical Guide to Running Two Coding Agents in One Repository

This is a long-form, operational guide for Claude Code users who want Codex as a second coding-agent harness while keeping their existing repository workflow intact.

*Revision snapshot · 19 November 2026. This edition rechecks volatile product guidance against current primary documentation, including models, instructions, remote access, integrations, delegation and security. The worked scenarios remain illustrative and unexecuted.*

## Introduction

If you already use Claude Code, the first few minutes with Codex can be oddly confusing. The terminal looks familiar. Both tools can inspect a repository, edit files, run commands, and explain a diff. You can give both of them a task such as “add a test for this bug” and get something that looks like the same workflow.

Then the similarities stop being useful. The instruction file may have a different name. A command that Claude Code would run immediately may produce an approval request in Codex, or be unavailable in the current execution environment. A model name may describe a different thing from the product or interface you were comparing. A prompt that worked well in one harness may leave the other with too little context about scope, verification, or when it is allowed to edit.

This primer fills that gap. It is a translator's guide for experienced Claude Code users who want Codex as a second coding-agent harness while keeping one understandable repository workflow. Its organising question is how to turn a request into a bounded, reviewed change: establish the shared contract, verify the active configuration, allocate responsibility, inspect the returned evidence, and preserve enough state for either harness to continue. The goal is predictable work whose result you can accept or reject.

### What This Primer Covers

The guide builds a working mental model before it gives you recipes. It explains the layers that people often collapse into the word “Codex” or “Claude,” then maps the practical differences that matter when you move between them:

- how a model, an agent harness, a user interface, and tools fit together;
- how Claude Code and Codex can share a repository while keeping their own instruction conventions;
- how to choose a harness and model for a task rather than treating the product name as the decision;
- how to translate familiar concepts such as `CLAUDE.md`, skills, hooks, Model Context Protocol (MCP), subagents, approvals, and sandboxing;
- how to write prompts that state scope, authority, and verification;
- how to inspect, test, and review changes when two agents may work on the same codebase; and
- how to evaluate the two workflows using real tasks instead of anecdotes.

The examples use ordinary repository work: investigating a failing test, changing a build recipe, updating documentation, and reviewing a multi-file refactor. You do not need to adopt every suggested convention. The point is to make the important choices visible.

### What This Primer Is Not

This is not a complete reference manual for either product. Commands, configuration keys, available models, plan entitlements, usage limits, and interface behaviour can change. Where an exact product detail matters, treat it as a dated claim and check the current official documentation before relying on it in automation or team policy.

It is also not a feature-by-feature promise that every Claude Code capability has a Codex equivalent, or vice versa. Similar labels do not guarantee similar semantics. A “skill,” “hook,” or “subagent” may be implemented differently, may require a different configuration, or may have no direct counterpart. The safe approach is to compare the behaviour you need, such as “run this check before committing” or “delegate this independent investigation,” and then find the mechanism that provides that behaviour in the chosen harness.

Finally, this guide does not ask you to rewrite a working Claude Code setup. Claude Code can remain the primary harness. One canonical instruction file can serve both agents, while shared build commands, tests, and neutral project documentation remain shared assets. You should only split instructions or workflows when the difference is real and worth maintaining. The chapter on instruction systems explains which file should hold that canonical text and why the direction of the bridge between `CLAUDE.md` and `AGENTS.md` is not an arbitrary choice.

### What You Should Already Know

You should be comfortable working in a terminal, reading a git diff, running a project's tests, and making ordinary changes across several files. You should know what your repository's `CLAUDE.md` says and understand the purpose of the tools it mentions. Familiarity with skills, hooks, MCP, and agentic coding will make the translations shorter, but the guide introduces each term when it becomes relevant.

You do not need to know Codex's configuration syntax in advance. You do need to bring the habits that make any coding agent safe to use: give it a bounded task, keep the working tree understandable, inspect its proposed changes, and run the checks that establish whether the result is correct.

The build-repair case runs through the main route of this guide. It is synthetic and illustrative: an existing Claude-maintained repository has a documented pinned-container build path for a primer, required HTML and PDF outputs, and a known starting revision. The task is to repair that path, regenerate the outputs, and verify the scope and rendered results. No example below claims that this work was executed or that a model's performance was measured.

Begin with [Two Harnesses, One Repository](#two-harnesses-one-repository) and [First-Session Setup](#first-session-setup) to identify the shared contract and discover what the active harness can actually do. The [configuration discussion](#codex-configuration-is-a-supplement-not-the-project-contract) traces the developer's intended routing from its durable owner to a session; [Parallel Work](#parallel-work-divide-by-contract-not-by-file-count) then divides the repair and passes evidence to the coordinator. The conclusion returns to the candidate and its acceptance decision. If your immediate concern is an existing hook or skill, the [worked translation](#worked-example-translating-a-claude-code-hook-and-skill) is an alternative route; the model catalogue and feature comparisons are reference material to consult as needed.

*Verification is bounded by topic and date. The [verification snapshot](#verification-snapshot-and-remaining-volatility) records the 19 November documentation review and its limits. Documentation checks do not establish runtime behaviour in your account or client.*

All prompts, shell commands, configuration blocks, and worked scenarios are illustrative and unexecuted unless explicitly identified otherwise. This primer has no executable-example manifest. The verification snapshot distinguishes documentation checks from runtime tests; a configuration example is not a tested deployment.

## Two Harnesses, One Repository

The most useful starting point is to stop comparing “Claude” and “Codex” as if each were a single interchangeable object. In a coding session, at least four layers are involved:

1. the **model**, which generates text and tool-use decisions;
2. the **agent harness**, which maintains the task loop and turns those decisions into work;
3. the **interface**, through which you start the session and observe or steer it; and
4. the **tools and execution environment**, which determine what the agent can inspect or change.

These layers interact, but they are not synonyms. Two sessions can use the same underlying model and still behave differently because the harness supplies different instructions, exposes different tools, or applies different approval rules. Conversely, the same harness can behave differently after you change the model, reasoning setting, working directory, or sandbox.

### The Model Is a Decision Component, Not the Whole Agent

The model is the language-and-reasoning component that predicts the next response or action from the context it receives. In a coding task, that context can include your prompt, repository instructions, files, command output, previous tool results, and the harness's own rules. The model can propose “inspect the test,” “edit this function,” or “run the test suite,” but it does not by itself define how those actions happen.

For example, suppose you ask:

```text
The parser accepts a trailing comma in arrays but rejects one in objects.
Find the cause and add a regression test.
```

The model may infer a sensible investigation: locate the parser, compare the two grammar paths, reproduce the failure, and inspect related tests. The harness decides how to expose the filesystem and shell, whether the model may edit immediately, how to present command output, and when to ask for approval. If the session has no way to run the test suite, a capable model cannot manufacture that missing capability.

Model choice still matters. Different models can vary in coding accuracy, speed, context handling, and ability to sustain a multi-step investigation. Reasoning controls can also change how much effort a model spends before acting. Those are important choices, but they are only one part of the observed workflow. A strong model in a poorly scoped session can make a larger mess than a less powerful model given clear boundaries and a reliable verification loop.

Exact model names, availability, limits, and pricing are volatile product facts. Do not bake an undated model table into repository instructions. Keep task-level guidance such as “use a faster model for a small formatting change; use a deeper reasoning setting for an unfamiliar concurrency bug” separate from the current product catalogue. The model-selection chapter will return to this distinction.

### The Harness Supplies the Working Loop

The agent harness is the program that turns a conversation into an agentic coding session. It loads instructions, assembles context, presents tools, interprets the model's requested actions, applies permission checks, records results, and keeps the loop moving until the task is complete or it needs your input.

Claude Code and Codex are different harnesses. They overlap substantially: both can be used for repository exploration, implementation, testing, and review. That overlap lets you move familiar tasks between them. It does not imply identical defaults or feature semantics.

Imagine that both harnesses receive this request:

```text
Inspect the build failure, explain the root cause, and propose a fix. Do not edit files yet.
```

One harness may naturally spend the session in an investigation-and-plan phase. Another may inspect the failure and then ask whether it should apply the proposed patch. Both outcomes can be reasonable. Your prompt should make the important boundary explicit, and you should verify that the harness honoured it before proceeding.

The harness also determines how repository guidance is discovered, and this is the first place where the two tools genuinely disagree rather than merely differ. Claude Code and Codex can both read `AGENTS.md`, but they do not choose or combine instruction files in the same way. A project `CLAUDE.md` normally takes precedence in Claude Code, while Codex walks an `AGENTS.md` chain and supports `AGENTS.override.md`. Putting operational rules in two files without testing the effective instruction chain can therefore produce sessions with different contracts, even when both agents appear to have loaded project guidance.

Use one canonical repository contract with native entry points. The [instruction-systems chapter](#instruction-systems) explains Claude's resolved import, conditional direct discovery, and Codex's fallback precedence. Those mechanisms can supply shared text; they do not make permission settings or feature behaviour interchangeable. Keep build policy shared and real interface differences in adapters.

### The Interface Is Where You Steer the Session

The interface is the surface you use to start, observe, and control the harness. It might be a command-line session, an editor integration, or another product surface. The interface affects discoverability and ergonomics: how you select a model, ask for a plan, see a diff, resume a session, or respond to an approval request.

Do not infer execution capability from interface appearance. A command-line interface may still be operating inside a restricted sandbox. An editor panel may show a plan without granting permission to write. A session started with one product surface may have different authentication, network access, or model availability from a session started with another. When a task behaves unexpectedly, identify which interface launched the harness before blaming the model.

As a concrete example, “run the integration tests” can fail for several unrelated reasons:

- the model chose the wrong command;
- the harness could not find the repository's test instructions;
- the interface started the session in the wrong working directory;
- the execution environment lacks a service, dependency, or network route; or
- an approval or sandbox rule prevented the command from running.

The final error may look similar in the conversation, but the fixes are different. Ask which layer failed.

### Tools and the Execution Environment Define the Agent's Reach

Tools are the capabilities the harness exposes to the model: reading files, searching text, applying patches, running shell commands, inspecting git state, calling an external service, or interacting with a browser. The execution environment is where those tools run and what they can reach. It includes the working directory, installed dependencies, containers, environment variables, network policy, credentials, and filesystem restrictions.

This distinction matters because “the agent can use shell” is not a complete statement. Shell access might mean read-only commands, commands that run only after approval, or commands inside a sandbox with no network and a limited filesystem. A tool may be present but unable to reach a service. A repository instruction may describe a container command that is valid on one machine and unavailable on another.

Keep two questions separate:

- **Approval:** may this proposed action proceed? An approval request is a control decision about a particular action.
- **Sandbox:** what can the execution environment permit even if the action is approved? A sandbox can still block network access, writes outside the workspace, or access to a required service.

For example, if Codex asks for approval to run a package-install command, approving it does not necessarily mean the command can write to every system directory or reach the package registry. Conversely, a permissive sandbox does not mean the harness will run every command without asking. Confusing these concepts leads to bad debugging and unsafe assumptions.

### Coexistence Is a Repository Practice, Not a Parity Claim

Claude Code and Codex can work on the same repository because the repository already contains the most important shared assets: source code, tests, build commands, version history, and project conventions. They do not need identical internal workflows to share those assets.

The safe coexistence pattern is deliberately modest:

1. Keep project facts and shared conventions in a canonical location.
2. Give each harness a clear instruction-file entry point.
3. Put only real harness-specific behaviour in harness-specific guidance.
4. Ask the agent to inspect the working tree before making a broad change.
5. Review the diff and run project checks after every meaningful task.

Suppose Claude Code has just added a database migration and left the working tree with a migration file, a schema change, and tests. You open Codex and ask it to “finish the migration.” That phrase is underspecified. Codex may create a second migration, alter the existing one, or focus on tests while missing the deployment note. A safer handoff names the current state and the allowed scope:

```text
Review the current working tree after another agent's database migration work.
Do not rewrite the existing migration. Identify missing tests or documentation,
make only the smallest changes needed to complete the task, and run the
migration-specific checks. Report any uncertainty before changing schema files.
```

The repository is shared; the session state is not necessarily shared. Do not assume that Codex knows what Claude Code discussed earlier, that it has the same context window, or that it will interpret an informal handoff the same way. The durable handoff is the working tree, the git diff, the tests, and a short written note that states what remains.

Coexistence also means accepting asymmetry. One harness may be more convenient for a particular tool integration, permission policy, or long-running workflow. One model may be better suited to a particular investigation. One environment may have the credentials or services the task requires. Use the mechanism that fits the task, and make the result legible to the other harness through files, commands, tests, and explicit notes.

#### A Shared-Repository Operating Model

There are three different meanings of "use both tools in one repository", and
they need different controls:

| Situation | Safe default | Why |
| --- | --- | --- |
| One agent finishes, then the other continues in the same checkout | Serialise the sessions; inspect `git status` and the diff at every hand-off | The working tree is the shared state, so the second agent can see exactly what changed |
| Both agents work at the same time on one task | Use separate git worktrees and branches, with one integration owner | Two processes can edit the same path or make incompatible assumptions before either sees the other's changes |
| One agent implements while the other reviews | Give the reviewer a clean worktree or a committed/refreshed branch and make review read-only | A reviewer who edits while reviewing is no longer independent, and concurrent edits obscure the evidence |

Do not run Claude Code and Codex simultaneously in the same checkout merely
because both can read the files. Git does not lock ordinary source files, and
neither harness provides a general-purpose cross-tool ownership protocol. The
failure mode is not only a textual conflict: one agent can make a valid change
against an old interface while the other is changing that interface, so both
patches may apply cleanly and still be wrong together.

When concurrency is worthwhile, create one branch and worktree per agent. Give
each worker an explicit ownership boundary, such as "investigate and test the
API, but do not edit" or "change only `src/payments/` and its tests". Keep
generated files, lockfiles, migrations, and shared interfaces under one owner
unless you have already agreed how to integrate them. A worktree separates working files
and branch state; it does not resolve design disagreement or make shared
services safe to mutate.

Use a small hand-off record when the work spans sessions. It can be an issue
comment, pull-request description, or temporary note excluded from the final
artefacts, but it should name the starting revision, changed paths, checks that
ran, known failures, and the next permitted action:

```text
Base: 7f31c2a
Owner: Claude Code, feature branch
Changed: src/payments/expiry.py, tests/test_expiry.py
Verified: pytest tests/test_expiry.py (passed)
Not verified: integration tests require the local database
Next agent: review the boundary condition; do not rewrite the public API or
run deployment commands.
```

The hand-off is deliberately factual. Do not write "Claude says this is done"
or "Codex checked everything". Write the revision, paths, commands, and
results so either harness can reproduce the claim. An ignored temporary note does not travel automatically to another clone or worktree; transfer the permitted hand-off facts explicitly. If the next agent cannot
reconstruct the state from the record and the checkout, the hand-off is too
dependent on conversational memory.

Finally, distinguish shared *content* from shared *discovery*. A `SKILL.md` can
often be shared because both tools understand the Agent Skills format, but
Claude Code and Codex discover project skills in different directories. Custom
subagents, hooks, MCP configuration, and permission rules remain
harness-specific even when they implement the same workflow. A successful
co-use setup therefore has one repository contract, a tested skill-distribution
strategy, separate adapters where needed, and an explicit rule for who owns
each live checkout.

#### Three Worked Scenarios for Using Both Harnesses

The following scenarios turn the principles into an operating sequence. They
are intentionally tool-neutral at the repository level: the commands establish
state, while the harness-specific prompt controls how Claude Code or Codex
acts on that state.

**Sequential hand-off in one checkout.** Claude Code implements a focused
change and stops without committing. Codex then reviews and completes it:

```shell
git status --short
git diff --name-status
git diff -- src/payments tests/test_payments.py
```

The first agent records the starting revision, owned paths, changed paths,
exact checks and their outcomes, and the remaining uncertainty. The second
agent must inspect those facts before editing, preserve unrelated changes, and
stop if the working tree no longer matches the hand-off. If Claude Code has
changed an interface after Codex started from an older branch, Codex should
report the stale assumption and re-plan or rebase; it should not silently
repair the mismatch as if it were part of the original task.

**Concurrent implementation in isolated worktrees.** A coordinator assigns
Claude Code the API implementation and Codex the independent test fixture:

```shell
git worktree add ../repo-claude -b agent/claude-api main
git worktree add ../repo-codex -b agent/codex-fixture main
git -C ../repo-claude status --short
git -C ../repo-codex status --short
```

The coordinator reserves shared interfaces, migrations, lockfiles, and
generated outputs rather than assigning them to both workers. Each agent
returns a diff and verification record. The coordinator integrates the
branches, resolves semantic conflicts, runs the combined checks, and reviews
the result. Once the integration is complete, remove only the disposable
worktrees after checking that no uncommitted work remains:

```shell
git worktree remove ../repo-claude
git worktree remove ../repo-codex
git worktree prune
```

Worktrees provide separate checkouts, not an enforced read-only or path-restricted sandbox. They reduce accidental file overwrites; they do not make two agents
independent if they both change the same contract or mutate the same external
database. Keep one owner for shared state and one human or coordinating agent
responsible for integration.

**Implementation followed by an independent review.** The implementation agent
commits or refreshes a branch after running its focused checks. The reviewer
opens a clean worktree at that revision, receives a read-only task contract,
and reports findings with paths and evidence. The reviewer must not fix the
diff while claiming independence. After the implementation owner addresses
the findings, the reviewer examines the refreshed diff or a new commit. This
two-pass pattern is more informative than opening a second chat in the same
dirty checkout, where the second agent may inherit unobserved state and its
edits become part of the thing it was supposed to assess.

A reusable hand-off record is small enough to keep in an issue or pull request:

```text
Starting revision: <commit or branch>
Owned paths: <paths this agent may change>
Changed paths: <actual paths changed>
Checks and exact outcomes: <commands and results>
Remaining uncertainty / next allowed action: <explicit boundary>
```

This is also the pattern that recurs in current practitioner material: keep a
shared `SKILL.md` procedure but account for separate discovery directories,
use a canonical `AGENTS.md` or an explicit import rather than copy-and-paste
instruction files, and isolate simultaneous workers with worktrees. Treat
those reports as experience reports rather than standards, but they are useful
evidence that the operational risks are real rather than hypothetical; see the
[NICAR Codex/Claude skills materials](https://github.com/amkessler/nicar2026_skills_in_codex_claude)
and the [Codex/Claude bridge implementation](https://github.com/vladolaru/claude-code-codex-bridge)
for representative examples.

### A Compact Diagnostic Model

When a session goes wrong, classify the failure before changing prompts or models:

```text
model       -> reasoning, code generation, action proposals
harness     -> context assembly, tool loop, instructions, approvals
interface   -> session controls, visibility, selection, continuation
tools/env   -> files, commands, services, credentials, execution limits
repository  -> source, tests, build rules, durable handoff state
```

If the generated patch is logically wrong, inspect the model's reasoning and the context it received. If the agent ignored a repository rule, inspect instruction discovery and harness behaviour. If it proposed the right command but could not run it, inspect tools, approval, and sandbox constraints. If the second agent misunderstood the first agent's work, inspect the diff and handoff rather than assuming a model upgrade will solve the coordination problem.

This layered model is the foundation for the rest of the primer. The next sections turn it into an initial setup, an instruction-file strategy, and task workflows that let you switch harnesses without losing control of the repository.

## First-Session Setup

Your first Codex session should not begin with a large feature request. The
useful first question is whether Codex can understand the repository, respect
its boundaries, and leave you with a diff you can explain. Treat the first
session as a controlled integration test for a second harness.

The exact installation, authentication, model, and configuration commands are
product details that change. The examples in this section use the command name
`codex` where an executable is needed; check those commands against the current
official Codex documentation before you publish or automate them. This guide
intentionally avoids turning a volatile login flow into repository policy.

### Install and Authenticate Without Changing the Repository

Install Codex using the current supported path for the interface you intend to
use: command-line, editor integration, or another supported client. Keep the
installation and authentication step separate from repository changes. You
want to be able to tell whether a later problem comes from the client, the
account, the repository instructions, or the task itself.

The following commands are Codex CLI examples, not a universal installation
recipe for every Codex surface. After installation, use the client’s built-in
help or diagnostics before opening a real task. This confirms which commands
and flags exist in the version you actually installed.

```shell
# The executable name and available flags can change between Codex releases;
# consult the current official documentation if this command differs.
codex --help
```

The CLI, IDE extension, ChatGPT desktop app, ChatGPT web experience, and Codex
cloud are related surfaces with different controls. The CLI exposes commands
such as `codex`, `codex exec`, `/model`, `/permissions`, and `/review`; an IDE
or desktop surface exposes equivalent choices through its own controls, while
cloud work runs in a hosted environment. Use the [Codex CLI
guide](https://learn.chatgpt.com/docs/codex/cli) for terminal commands and the
documentation for the specific surface when the execution environment matters.

Authentication may be browser-based, environment-variable-based, or managed
by the host application. Do not put credentials in `CLAUDE.md`,
`AGENTS.md`, `.codex/config.toml`, prompts, or committed shell scripts. If
the repository needs a service token for tests, use the project’s existing
secret-management procedure and confirm that the token is not included in
command output or the diff.

Before the first write-capable session, establish the effective approval and execution settings using [Permissions and Sandboxing Are Different Controls](#permissions-and-sandboxing-are-different-controls). Record the workspace, writable paths, network policy, and available runtime so an authorisation problem can be distinguished from an execution failure.

The names and defaults for these controls vary by Codex interface and release.
Treat any command-line flags, configuration keys, or UI labels as provisional
until checked against the version in use. Start with the narrowest
permissions that let the task run. Widen them only when a specific, understood
operation needs it.

### Inspect the Repository Before Asking for Edits

Open Codex from the repository root, or explicitly tell it which directory is
the project root. The root matters because instruction files, build commands,
relative paths, and git state are all interpreted in relation to the project.

Do a human inspection first. You need to know whether the worktree is clean,
which files are already modified, and where the project describes its normal
build and test commands. A useful baseline is:

```shell
git status --short
git branch --show-current
rg --files \
  -g 'CLAUDE.md' -g 'AGENTS.md' -g 'README*' -g 'Justfile' \
  -g 'Makefile' -g 'package.json' -g 'pyproject.toml' | sort
```

The `rg` command is a discovery aid, not a universal project contract. Use
the build system the repository already documents. Do not create a new package
manager, test runner, or formatting convention merely because Codex knows one.

Your first prompt should request inspection only. Ask for the repository
layout, applicable instructions, likely validation commands, and any concerns
about the current state. Make the no-edit boundary explicit:

```text
You are in the repository root. Do a read-only orientation pass.

Inspect the applicable instruction files, the top-level README, the relevant
build/test configuration, and the current git status. Do not edit files, run
destructive commands, install dependencies, commit, or contact external
services.

Report:
1. Which instruction files you found and which appear to apply.
2. The repository’s main build, test, lint, and formatting commands.
3. The files and directories relevant to the next small documentation task.
4. Any dirty-worktree changes you will leave untouched.
5. Assumptions or missing information that should be resolved before editing.
```

This prompt tests more than file listing. It tests whether the agent can
identify instructions as instructions, distinguish existing changes from its
own work, and state uncertainty instead of silently filling gaps. If the
answer invents a test command, claims that it changed nothing without showing
how it checked, or misses an obvious instruction file, stop and fix the setup
before giving it write access.

### Choose a Deliberately Small First Task

The first write should be reversible and easy to review. Updating one sentence
in a document, adding a focused test, or correcting a narrow configuration
comment is usually better than beginning with a cross-cutting refactor. The
task should exercise the repository’s normal workflow without making the first
session depend on every tool integration at once.

Give Codex a bounded objective, explicit exclusions, and a validation request. The following source-only exercise is an uncommitted intermediate experiment. Stop before treating it as a completed published change or handing it off as ready for release:

```text
Make one narrowly scoped documentation change: clarify the sentence that
describes how the project builds its HTML output.

Constraints:
- Read the applicable instruction files before editing.
- Edit only the relevant Markdown source and nothing else.
- Preserve the existing voice and heading structure.
- Do not update generated HTML/PDF files in this task.
- Do not change build configuration, dependencies, or unrelated wording.

After editing, show the diff, run the cheapest relevant validation command if
one is documented, and report anything you could not verify. Do not commit
or hand off this experiment as a complete published change. Stop here.
```

The exclusions are important. A coding agent often sees generated files,
formatting opportunities, stale documentation, or a failing unrelated test and
tries to make the repository “better” while it is there. That may be useful on
a later task, but it makes the first diff harder to attribute. Scope discipline
is part of what you are testing.

In this repository, a complete published primer change includes its source and required HTML/PDF outputs. After reviewing the experiment, explicitly continue with the target's documented container build and output checks before handoff or commit. A source-only diff at the stop boundary is evidence about scope discipline, not a finished deliverable.

### Use a Review Loop, Not a Hand-off

The basic loop is:

```text
inspect -> propose -> edit -> validate -> review -> accept or revise
```

Do not treat a successful tool call as evidence that the result is correct.
Review the diff yourself. At minimum, check the changed paths, the actual
content, whitespace, generated files, and the validation output.

```shell
git status --short
git diff --check
git diff -- path/to/the/expected/file.md
```

Then run the repository’s documented validation command. For a small Markdown
change that might be a link checker or a render preview; for code it might be
the focused test followed by the normal test suite. A command that is not
documented, that installs software, or that reaches a network service should be
treated as a separate decision rather than an automatic part of the loop.

Ask Codex to explain the result in terms of evidence, not confidence:

```text
Review the current diff against the original request.

Report:
- every file changed;
- which requested constraints you verified and how;
- commands run and their exit status;
- checks you could not run and why;
- any behaviour or wording that remains uncertain.

If the diff exceeds the requested scope, propose a correction before making
more edits. Do not commit.
```

If the result is wrong, give a targeted correction and keep the same review
loop. Do not respond to an incorrect first attempt by broadening the task. A
small, explicit correction tells you whether the agent can recover without
losing the original constraints.

### End the First Session With a Reproducible Hand-off

Before you close the session, ask for a short hand-off containing the final
state, validation performed, unresolved questions, and the next safe action.
You should be able to resume the work from the repository and the diff rather
than relying on a vague memory of the conversation.

```text
Summarize this session for another engineer:
- the original objective;
- files changed and why;
- validation commands and results;
- assumptions and unresolved issues;
- any follow-up work that is explicitly out of scope.

Do not modify files or commit while writing the summary.
```

A first session has gone well when you know what Codex did, what it did not do,
which instructions it followed, and which parts still need human judgement. It
has not gone well merely because the client started, a model responded, or the
task ended without an error message.

## Instruction Systems

Claude Code and Codex both use project instructions, but an instruction file is
not a portable command language. `CLAUDE.md` and `AGENTS.md` are conventions
used by different harnesses; they do not automatically have identical
discovery rules, precedence, inheritance, or feature support. The practical
problem is to give two agents one repository contract without maintaining two
conflicting manuals.

### Who Owns `AGENTS.md` Now

Both of the conventions in this chapter stopped being single-vendor conventions
on 9 December 2025. On that date the Linux Foundation announced the formation of
the Agentic AI Foundation (AAIF), and contributed as founding projects were
`AGENTS.md`, which originated at OpenAI, and the Model Context Protocol (MCP),
which originated at Anthropic. Block's `goose` agent was the third founding
project. The announcement lists platinum members including Anthropic, OpenAI,
Amazon Web Services (AWS), Google, Microsoft, Block, Bloomberg, and Cloudflare.

That matters for a two-harness repository in a specific way. The instruction
filename you are standardising on is no longer owned by the vendor of one of
your two agents, so a bet on `AGENTS.md` is not a bet on OpenAI. Claude Code now
has built-in `AGENTS.md` support in recent releases, but its default selection
rule is conditional: a project `CLAUDE.md` normally takes precedence, so the
presence of both files can still produce different instruction sets. The next
subsection explains the current rule and the explicit settings that make a
shared arrangement predictable.

`AGENTS.md` has no schema. The `agents.md` site is explicit that the file is
"just standard Markdown" with no required fields, and the sections it
recommends — build and test commands, code style, testing instructions,
security notes, commit and pull-request conventions — are convention only.
Nothing validates your file, nothing warns you when a harness ignores a
section, and two harnesses that both claim to read `AGENTS.md` can still weight
its contents differently. Portability here is about the filename and the
discovery algorithm, not about a guaranteed interpretation of the text.

Adoption is broad on paper. The `agents.md` site lists more than 26 tools as
native adopters, including Codex, Cursor, Aider, Google Jules, GitHub Copilot,
Windsurf, Gemini CLI, Zed, Warp, JetBrains Junie, and Devin, and claims more
than 60,000 repositories containing the file. Both figures are self-reported by
the site rather than independently audited, so treat the repository count as a
marketing number. The tool list is the more useful half: it tells you which
other agents will find a root `AGENTS.md` without extra configuration, which is
exactly the question a repository owner needs answered before choosing where
the canonical text lives.

### Separate the Repository Contract From the Harness Adapter

Start by classifying an instruction:

| Kind of guidance | Examples | Best home |
| --- | --- | --- |
| Repository-wide | build commands, test requirements, source/output rules, coding style, generated-file policy | The canonical instruction file, which both harnesses should read in full |
| Claude Code-specific | Claude-only skills, hooks, commands, or interaction conventions | `CLAUDE.md` below the import, or `.claude/` configuration |
| Codex-specific | Codex approval policy, sandbox mode, subagent definitions, or session controls | `.codex/config.toml`, not the shared instruction file |
| Task-specific | Constraints for one migration, experiment, or directory | Task prompt or native scoped instructions; Codex can use per-directory `AGENTS.override.md` |

The most important distinction is between a policy and an adapter. “Run the
focused test before declaring success” is repository policy. “Use this
harness’s skill command to discover a workflow” is an adapter detail. Keep the
policy stable and make each harness adapter as thin as possible.

Do not copy a large `CLAUDE.md` into `AGENTS.md` just to make both agents see
the same words. Duplication creates two sources of truth. The files will drift,
and the drift will be hardest to notice when the instructions concern safety,
generated outputs, or validation.

### What `CLAUDE.md` and `AGENTS.md` Mean in This Setup

For this guide, use these terms precisely:

- `CLAUDE.md` is the file Claude Code discovers. In the arrangement this
  chapter recommends it holds an import of the canonical text plus any
  Claude-specific additions, not the canonical text itself.
- `AGENTS.md` is the file Codex discovers, and the better home for the
  canonical repository contract because more tools read it and because Codex
  supports per-directory overrides of it.
- “Instruction file” is the neutral term when the advice applies to either
  harness.
- A referenced file is not necessarily an included file. `@path` in
  `CLAUDE.md` is a resolved import. A Markdown link is not. That distinction
  decides which direction a bridge can safely point.

#### Claude Code and `AGENTS.md`

Anthropic's [memory documentation](https://code.claude.com/docs/en/memory), checked 19 November 2026, says that Claude Code reads `AGENTS.md` when there is no `CLAUDE.md`,
`.claude/CLAUDE.md`, or `CLAUDE.local.md` in the working directory or an
ancestor. The default is therefore `CLAUDE.md` *or* `AGENTS.md`, not both. A
repository that contains both files can still give Claude Code a different
contract from Codex without any model failure: Claude Code may load the
`CLAUDE.md` chain while Codex loads `AGENTS.md`.

Direct discovery requires Claude Code v2.1.277 or later and an enabled built-in plugin; some earlier provider or telemetry configurations require v2.1.281 or later. An explicit import remains useful where direct discovery is unavailable.

Recent Claude Code releases also expose a Project instructions setting that can
load `CLAUDE.md` and `AGENTS.md` together. That is useful when a team is
migrating, but it does not make duplicate prose safe: conflicting instructions
remain conflicting instructions, and an `AGENTS.md` loaded through the setting
does not have exactly the same hook behaviour as a file imported by
`CLAUDE.md`.

There are now three sensible arrangements. The first is the explicit one-line
`CLAUDE.md` import:

```markdown
@AGENTS.md
```

`@path` is Claude Code's native import syntax, not a Markdown link and not a
hint to the model. Claude Code resolves the import when it assembles context,
so the contents of `AGENTS.md` are genuinely in the session. The second is a
symlink:

```shell
ln -s AGENTS.md CLAUDE.md
```

Prefer the `@AGENTS.md` import when portability and Claude-specific additions
matter. The symlink is one fewer file's worth of
content, but symlinks on Windows require Developer Mode or an elevated shell to
create, and a repository that any contributor may clone on Windows should not
depend on one. The import file is plain text that works identically everywhere,
and it leaves room to append genuinely Claude-specific lines below the import
without disturbing the shared text.

The third is the current Project instructions setting, which can tell Claude
Code to load both files. Use it when the repository genuinely needs a
Claude-specific adapter alongside shared guidance; do not use it as an excuse
to keep two copies of the same policy. With `CLAUDE_CODE_NEW_INIT=1`, `/init`
can inspect `AGENTS.md` and other tools' rule files. `/import` can perform a
one-time copy of another agent's configuration — including instruction files,
MCP servers, commands, subagents, and skills — into Claude Code's native
locations. These are migration aids, not live synchronisation: later edits do
not propagate. For a repository where both harnesses are in continuous use,
the `@path` import or a deliberate both-files setting is easier to audit than an unexplained pair of drifting manuals. A configuration import and an instruction-file include are different operations; the selective-import section below covers the OpenAI direction.

#### How Claude Code Discovers Instructions

Claude Code loads instruction files in this order, and the order is
concatenation rather than override:

1. an enterprise-managed policy file, deployed by an organisation's IT
   administrators, which a user cannot exclude;
2. the user file at `~/.claude/CLAUDE.md`, which applies to every project;
3. project files, meaning `CLAUDE.md` or `.claude/CLAUDE.md` in the repository,
   discovered from the filesystem root down to the current working directory;
   `AGENTS.md` files are also discovered when no project `CLAUDE.md` takes
   precedence, or when Project instructions is configured to load both; and
4. `CLAUDE.local.md`, a personal file intended to be gitignored.

Applicable files are combined; a project `CLAUDE.md` does not replace the
user file, and a deeper file does not replace a shallower one. Root-to-cwd
loading order is not a reliable tie-breaker for contradictory instructions.
[Anthropic's guidance](https://code.claude.com/docs/en/memory) says Claude may choose arbitrarily when instructions conflict.
Remove contradictions at their source, or use explicit, non-overlapping scoped
rules. Check which files apply to the task, including on-demand files, and
keep ancestor and descendant guidance compatible rather than depending on a
later file to cancel an earlier one.

`CLAUDE.md` files in nested subdirectories behave differently from the ones on
the root-to-cwd path: they load on demand, when work reaches that directory,
rather than at launch. That keeps the startup context small in a large tree,
and it means a rule buried three directories down may not be in context when
the agent decides how to approach the task. Put anything that must always apply
on the root-to-cwd path.

For monorepos, the `claudeMdExcludes` setting lets you skip specific unmanaged ancestor
files, such as a parent directory’s `CLAUDE.md` for an unrelated project. It
cannot exclude a managed `CLAUDE.md`. Turning instruction loading off altogether
is a separate session setting that also affects managed instructions; use managed
settings for enforced controls.

#### How Codex Discovers Instructions

Codex's algorithm is genuinely different, and more monorepo-native. According
to OpenAI's [instruction-discovery guidance](https://learn.chatgpt.com/docs/agent-configuration/agents-md) (checked 19 November 2026), Codex resolves a
global file first — `~/.codex/AGENTS.override.md` if it exists, otherwise
`~/.codex/AGENTS.md` — and then walks from the project root down to the current
working directory. In each directory it checks for `AGENTS.override.md` first,
then `AGENTS.md`, then any configured fallback names, and includes at most one
file per directory. The search stops at the current working directory and does
not descend below it. The discovered files are concatenated root-to-cwd, so a
file closer to the working directory appends after, and effectively overrides,
the guidance above it. The combined size is capped by `project_doc_max_bytes`,
which defaults to 32 KiB. If no project root is recognised, the documented search checks only the current directory. Directory depth alone does not make the walk miss a recognised root.

The `.override.md` variant is a Codex discovery mechanism, not a Claude Code filename convention. It gives
you a real per-subtree override: `services/payments/AGENTS.override.md` wins
over `services/payments/AGENTS.md` for any work whose working directory is in
that subtree, without touching the root file that governs everything else. In a
monorepo where one service has a different test runner, a different deployment
constraint, or a stricter change policy than the rest of the tree, that is the
mechanism you want, and it is the strongest argument for putting the canonical
text in `AGENTS.md` and importing it into `CLAUDE.md` rather than the reverse.

The two algorithms side by side:

| Question | Claude Code | Codex CLI |
| --- | --- | --- |
| Filenames read | `CLAUDE.md` chain by default; `AGENTS.md` when no project `CLAUDE.md` takes precedence or when configured to load both; managed policy file | `AGENTS.override.md`, then `AGENTS.md`, then configured fallbacks |
| User-level file | `~/.claude/CLAUDE.md` | `~/.codex/AGENTS.override.md`, else `~/.codex/AGENTS.md` |
| Directory walk | Root to cwd, all matches included | Root to cwd, at most one file per directory |
| Below cwd | Nested files load on demand during work | Not searched |
| Combination rule | Concatenated, root to cwd | Concatenated, root to cwd |
| Per-subtree override | None; use `claudeMdExcludes` to drop an ancestor | `AGENTS.override.md` in that directory |
| Size cap | `CLAUDE.md` over 4 MiB is skipped; on-demand files have smaller context-dependent limits | `project_doc_max_bytes`, default 32 KiB |
| Import primitive | `@path` imports are resolved | Discovery only; a Markdown link is not an include |
| Reads the other tool's file | Yes, conditionally or through `@AGENTS.md`; `/init` and `/import` can also copy it | Yes, via `project_doc_fallback_filenames` |

The [Claude size limits](https://code.claude.com/docs/en/memory) depend on file scope and context window. For on-demand subdirectory files and path-scoped rules, an oversized file is truncated with a prompt to read the remainder; before Claude Code v2.1.309 this on-demand limit did not apply. Check the current limits for your client. The last row describes discovery, not selective configuration import. Codex's fallback remains useful for a directory with only `CLAUDE.md`; it does not add a second file beside a selected `AGENTS.md`. Older Claude Code versions may need an explicit import; verify the installed client rather than inferring its behaviour from the table.

The same caution applies to configuration keys as to product behaviour
generally. A key accepted by one Codex release may be renamed, moved, or
removed in another, and Claude Code's settings schema moves too. Configuration
should support the instruction design; it should not be the only place where a
safety or validation rule exists.

### The Bridge Pattern, and Which Direction to Point It

A bridge file gives the second harness an entry point to the first harness's
instructions. There are two directions to point it, and they are not equally
reliable. Getting this right is the single most consequential decision in the
chapter.

#### Point `CLAUDE.md` at `AGENTS.md`, With an Import

Use this bridge when `AGENTS.md` is canonical and you want an explicit Claude Code entry point, especially when the repository needs a visible adapter. The earlier [Claude Code discovery discussion](#how-claude-code-discovers-instructions) sets out the full import and symlink explanation, the Windows caveat, and the Project instructions option for loading both files; choose among them based on portability and whether Claude-specific additions are needed.

```markdown
@AGENTS.md

- Use `.claude/settings.json` for Claude-specific hook settings.
```

#### Pointing `AGENTS.md` at `CLAUDE.md` Is Prose, Not a Mechanism

Earlier drafts of this primer recommended the reverse: keep `CLAUDE.md`
canonical and add a thin `AGENTS.md` that links to it. That arrangement looks
symmetrical and is not. Codex discovers `AGENTS.md` and reads its contents; it
does not treat a Markdown link inside that file as an include directive. What
the agent receives is a short document telling it that the real instructions
are somewhere else. Whether it then reads `CLAUDE.md` depends on whether the
model decides to, which is exactly the kind of dependency an instruction system
should not have.

Codex does offer a configuration key for this case, and it is a better tool
than the prose link:

```toml
# ~/.codex/config.toml or <repo>/.codex/config.toml
project_doc_fallback_filenames = ["CLAUDE.md"]
```

That makes `CLAUDE.md` a discovered instruction file in its own right when
`AGENTS.md` is absent from a directory. Note the limits. It is a fallback, so
it does not apply when `AGENTS.md` exists in the same directory; it lives in
Codex configuration rather than in the repository contract, so a contributor
who has not set it gets nothing; and the project-local `.codex/` layer is
skipped entirely for untrusted projects, which makes trust status part of your
instruction design rather than an implementation detail.

If you keep `CLAUDE.md` canonical, use the fallback only where neither `AGENTS.override.md` nor `AGENTS.md` is present in that directory. Adding a prose `AGENTS.md` beside it defeats the fallback: Codex selects that file instead. The model might follow its pointer, but the fallback has not loaded `CLAUDE.md`. Choose fallback without a competing file, or move the shared contract to `AGENTS.md` and use the explicit Claude import above. Review any Claude-specific instructions before loading the whole file into Codex. OpenAI’s [guide](https://learn.chatgpt.com/docs/agent-configuration/agents-md) says empty files are skipped, but a disposable `codex-cli 0.174.0` prompt-assembly check found that an empty project override masked `AGENTS.md`, and whitespace-only project `AGENTS.md` masked a configured fallback. An empty global override fell back to the global `AGENTS.md` in that check. This is version-specific evidence of a documentation/implementation discrepancy, not a guarantee for every client: remove competing project files rather than emptying them, restart the session, and inspect its instruction evidence.

Fallback configuration must be active in the actual session. A user-level setting does not configure colleagues' clients, and an untrusted project's `.codex/` configuration layer is skipped, as documented in the [configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference). Nested directories still participate in one-file-per-directory precedence along the root-to-cwd path; files below cwd are not discovered by that startup walk. Start a fresh session in the intended task directory after changing configuration. For Claude imports, also check external-import approval when the resolved path leaves the working directory, and its different on-demand loading of nested instructions.

#### What the Bridge Does Not Do

A bridge supplies instruction text. It does not establish equivalent skills, hooks, MCP connections, permissions, or sandbox policy. Separate discovery evidence from behavioural evidence when checking it.

First inspect the selected client's available evidence. Claude Code's `/memory` lists loaded instruction files. For Codex, check its reported workspace root and active configuration, and inspect instruction-loading entries in available terminal user interface (TUI) or session logs; OpenAI's [discovery guide](https://learn.chatgpt.com/docs/agent-configuration/agents-md#verify-your-setup) documents logging options. Record client/version, cwd, root, trust state, overrides, and byte limit. Avoid sharing raw logs that contain private prompts or tokens. A client's evidence may establish selected paths without exposing every byte of assembled context.

Then try a harmless behavioural smoke test. This is an illustrative read-only prompt, not a test executed for this primer:

```text
Without editing files or running the build, identify the applicable source
and output policy for this directory. Describe the exact build command and
expected changed paths for a hypothetical one-sentence published primer edit.
State any instruction conflict or unavailable discovery evidence. Stop after
the report; do not execute the proposed commands.
```

Compare the answer with the actual canonical policy and the client evidence. In this repository it should include the required HTML/PDF outputs and container build. Repeat from a relevant nested cwd if the task depends on nested guidance. A correct answer supports behavioural compatibility; a model naming a rule or path does not prove exact provenance, because it might have read the file later or received the rule elsewhere. A wrong answer warrants checking discovery and contradictions before granting write authority; it does not by itself prove the file was never loaded.

### Shared Guidance Without a Second Manual

There are three reasonable designs. Pick one deliberately instead of allowing
the repository to accumulate all three.

The first is the import bridge: put the canonical text in `AGENTS.md` and make
`CLAUDE.md` a one-line `@AGENTS.md` import. This is the smallest change that
gives both harnesses the same instructions with no dependency on a model
following a link, and it is the right default in almost every case. Keep the
importing file free of shared requirements that exist nowhere else, so that a reader of `AGENTS.md` alone is never missing repository policy. Genuinely Claude-specific adapter instructions may follow the import.

The second is a neutral shared document with small adapters. For example, a
repository could keep build and validation policy in `PROJECT_GUIDE.md`, then
have each harness instruction file tell its agent to read that guide. This is
clean when both harnesses are first-class and the shared contract is large. It
adds another file to discover, so the first-session inspection must verify that
both agents read it.

The third is a deliberately duplicated minimal contract. Each harness file
contains the same short list of non-negotiable rules, while the detailed
tool-specific guidance stays separate. This can be appropriate when a harness
cannot reliably follow references, but it creates a maintenance obligation.
Keep the duplicated section short and make drift detectable in review.

For this project, the second design is now the repository pattern. The shared
contract lives in `maintenance/docs/project-contract.md`, and `AGENTS.md` is the canonical
root entry point. The contract also routes to `maintenance/docs/agent-collaboration.md` for
handoffs and smoke tests. Claude-specific settings may remain under `.claude/`,
but they are not a second repository policy manual. This keeps repository
policy neutral without pretending that native skills, hooks, permissions, or
subagent formats are portable.

### Generating Each Harness's Files From One Source

Two harnesses is manageable by hand. Two harnesses plus an editor assistant,
plus a code-review bot, plus whatever a new contributor brings, is not — and
the parts that are not bridgeable by an import, such as MCP server definitions
and subagent files, multiply the problem because each tool wants the same
information in a different file format.

One tool for this problem is **Ruler** (`github.com/intellectronica/ruler`,
published to npm as `@intellectronica/ruler`). Its upstream documentation
provides a concrete example of generating tool-specific configuration from a
shared source. Evaluate the maintained version, supported tools and migration
cost for your own repository rather than treating adoption counts as a quality
measure.

The model is generate-from-source rather than symlink-everything. A `.ruler/`
directory contains shared Markdown instructions, while `ruler.toml` can hold
MCP definitions that need different native formats. `ruler apply` writes the
selected tools' files, including instructions and project-local configuration.
Its upstream documentation describes experimental skills propagation from
`.ruler/skills/` as enabled by default, and experimental subagent propagation
from `.ruler/agents/` as disabled by default. Check the installed version and
selected options before depending on either behaviour. Claude Code and Codex
subagents use different native formats, so inspect generated definitions and
test discovery and authority separately.

Generated instructions and MCP configuration need different ownership checks.
Ruler documents MCP merging and backups as defaults, while its flags can change
those choices; it also supports a dry run and configurable ignore-file updates.
Inspect the preview and generated diff before applying, keep the maintained
source authoritative, and avoid assuming that a local edit will survive the
next generation. A backup is a recovery aid, not evidence that every generated
file will merge as intended. Other projects in this area include `ai-rules-sync`, `RuleSync` and
`AgentsMesh`. Compare their current documentation and behaviour before adopting
one: a symlink-based workflow depends on platform support, while a drift check
can detect a generated file that differs from its maintained source. These
choices change failure modes and do not establish equivalent agent permissions.

Generating or importing configuration does not establish equivalent permissions or sandbox enforcement. Both harnesses combine application controls with execution isolation; review the effective policy separately in each. The feature-translation chapter covers official selective import as an additional starting point, with behaviour checks still required.

A generated configuration is not a cross-harness coordination protocol. Codex and Claude Code
now provide worktree-based isolation in their own workflows, and ordinary Git
worktrees can isolate simultaneous checkouts, but no coordination layer
resolves competing design assumptions or shared external state. A community
guide on running the two harnesses together
(`github.com/shakacode/claude-code-commands-skills-agents`, in
`docs/claude-code-with-codex.md`) reaches the same conclusion and recommends
git worktrees: give each agent its own worktree on its own branch, and let git
handle the merge the way it handles any other two-author change. That guide's
wider advice matches everything in this chapter — universal instructions in
`AGENTS.md`, `CLAUDE.md` as an `@AGENTS.md` import plus Claude-specific extras,
and `~/.codex/config.toml` left deliberately tool-specific.

### A Practical Instruction Audit

When adding Codex to an existing Claude Code repository, audit the instruction
system in this order:

1. Identify the current canonical project instructions and read them before
   writing an adapter.
2. Separate repository policy from Claude-specific features.
3. Add the smallest Codex-facing entry point that can be tested.
4. Check for contradictions between `CLAUDE.md`, `AGENTS.md`, local files, and
   user-level configuration.
5. Ask each harness, in a read-only session, which instructions it found and
   which rules it believes apply.
6. Run one bounded write task and inspect whether the agent followed the
   shared build, scope, and validation rules.

The audit is complete when both agents can answer the same repository questions
and still retain their own harness-specific workflows. You do not need
identical prompts or identical feature sets. You do need one understandable
source of truth for what the repository considers a correct change.

## Configuration Ownership and Effective Settings

A repository can share its definition of a correct change while each contributor keeps personal model and execution preferences. Follow a setting from its durable owner to the active session before diagnosing a mismatch: agreement between two files is useful evidence, but it can miss a stale upstream source or a session override.

### Codex Configuration Is a Supplement, Not the Project Contract

The repository contract describes what a correct change requires across harnesses. Codex configuration controls aspects of a particular installation or session, such as model selection and sandbox behaviour; it does not replace that contract. Keep shared instructions in their canonical home and keep personal preferences outside them unless the whole project has deliberately adopted a setting. A configuration file is also not an authorisation boundary: the active environment and any managed requirements determine what a session can actually do.

In the bridge described above, `project_doc_fallback_filenames = ["CLAUDE.md"]` is a narrow discovery fallback, not a second instruction source added alongside an existing `AGENTS.md`. Codex skips project configuration layers for untrusted projects, so a file's presence does not establish that the session loaded it. Check trust and the relevant client's diagnostics when an expected setting or fallback appears absent. The [configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference) and [configuration basics](https://learn.chatgpt.com/docs/config-file/config-basic) describe the supported fields and loading rules; consult them for the client in use rather than assuming one complete precedence order covers every control.

A personal preference can have a longer ownership chain than Codex itself knows about. In the build-repair case, the developer wants a strong reasoning coordinator at medium effort, a general-purpose worker at medium effort, a strong model for `/review`, and a local limit of three agents. This is a reasoned operating choice, not a benchmark or a provider default. A durable personal source records the intent; optional user-maintained tooling produces an installed reference; the tooling selectively updates the live Codex configuration; and a session then resolves its settings. A dotfile manager or synchronisation script is optional user tooling, not a Codex feature. Someone without one can maintain the applicable configuration directly.

The distinction matters when a source becomes stale. Suppose the managed source still says the coordinator should use a general-purpose model, while the installed reference and live configuration both contain the intended strong model. A comparison of installed reference with live configuration reports agreement, yet the next synchronisation from the stale source could restore the wrong coordinator. The table shows the illustrative state for the owned preferences; it is not command output or a record of a run.

| Owned preference | Managed source before correction | Installed reference and live file before correction | Intended state after correction |
| --- | --- | --- | --- |
| Coordinator | General model, medium | Strong reasoning model, medium | Strong reasoning model, medium throughout |
| Worker | General model, medium | General model, medium | General model, medium throughout |
| `/review` | Strong model | Strong model | Strong model throughout |
| Agent limit | 3 | 3 | 3 throughout |

Compare the managed source with the installed reference *and* the installed reference with the live file before applying the user's synchronisation tool. Inspect the tool's ownership and proposed diff, correct the stale coordinator keys in the durable source, and preview the resulting changes before applying them. Recheck both comparisons afterwards. Update only the settings the tool owns: a desktop client may also maintain live configuration, so copying a complete reference over that file can discard unrelated settings. If a comparison reveals other discrepancies, establish their owner and intended value before changing them. This procedure establishes agreement among inspected files; it does not establish which model handled a request.

Keep the portable policy in capability terms, and record identifiers as dated, replaceable selections. For example, as an illustrative selection on 15 November 2026, the coordinator might use `gpt-6.1-sol` at `medium`, the worker `gpt-6.1-terra` at `medium`, and `/review` `gpt-6.1-sol`, with the agent limit set to three. Availability and appropriate identifiers depend on the account, client, and date. These choices are examples rather than measured results, and the limit is a local policy rather than a provider ceiling. Consult the [model guidance](https://learn.chatgpt.com/docs/models) and the active controls before choosing actual values.

The illustrative preferences can be represented in a user configuration as follows. This block names the relevant controls; it is not a complete configuration file to copy over an existing installation. Keep other settings and any managed constraints intact.

```toml
model = "gpt-6.1-sol"
model_reasoning_effort = "medium"
review_model = "gpt-6.1-sol"

[agents]
default_subagent_model = "gpt-6.1-terra"
default_subagent_reasoning_effort = "medium"
max_concurrent_threads_per_session = 3
```

The agent limit in this example caps open spawned threads, excluding the primary, in the documented local Codex configuration. It is not a count only of agents currently working. The [subagent chapter](#subagents-delegation-is-not-parallelism-by-itself) explains model resolution and lifecycle; inspect the active tool interface before assuming that its limits or closure operations are identical.

Agreement among personal files still does not settle the configuration selected for a particular project. Codex combines local configuration layers: in the bounded comparison below, a trusted project setting takes precedence over a selected profile file, which takes precedence over the user configuration; explicit CLI flags or `--config` take precedence over those file layers. This is a subset of the documented order, not a complete precedence chain. Other layers and the closest applicable project configuration also matter; see [configuration precedence](https://learn.chatgpt.com/docs/config-file/config-basic#configuration-precedence). Project-scoped configuration is skipped when the project is untrusted.

Extend the illustrative build-repair case after correcting the stale source. The personal source, installed reference, and live user configuration all specify `gpt-6.1-sol` at `medium`, but the trusted project's `.codex/config.toml` specifies `gpt-6.1-terra` at `medium`. Assume no selected profile or higher CLI override changes those settings, and no managed requirement prevents them. The following comparison describes configured intent under those assumptions, not an observed model run.

| Layer or evidence | Illustrative value | Consequence |
| --- | --- | --- |
| Matching personal files and user configuration | `gpt-6.1-sol`, `medium` | The personal source and installed values agree. |
| Trusted project configuration | `gpt-6.1-terra`, `medium` | The project value takes precedence over the user value. |
| Higher CLI override | None in this example | The resulting configured selection is `gpt-6.1-terra`, `medium`. |
| Actual session or agent execution | Not observed | File comparison alone does not establish the runtime selection or a model call. |

A selected profile can change the comparison between user and project settings, and a CLI flag or `--config` can change the result above. A session selection may also affect the active session according to its interface; inspect the intended session's start options, selected profile, trust state, and available configuration or session diagnostics instead of assuming the files prove what ran. If the project setting expresses deliberate shared policy, retain it and record that the project selection differs from the personal preference. If the preference should apply here, identify the owner of the conflicting setting and agree or make the appropriate narrow change there; do not delete the project file or change trust merely to obtain the preferred model. Before the build case continues, the developer reviews the project setting and authorises a session launch override for the coordinator. That changes the intended selection for this illustrative session while retaining the project policy; the actual selection remains unobserved. If the override is unavailable or unauthorised, stop and resolve the conflict instead of assuming the stronger coordinator is active.

Managed requirements are constraints on allowable settings, not simply another default to rank in this comparison. They can reject or limit a requested value, and managed deployments have their own policy details. Check the applicable [managed configuration guidance](https://learn.chatgpt.com/docs/enterprise/managed-configuration) and the client's diagnostics before treating any proposed selection as available or permitted. Even a successfully parsed configuration is separate evidence from the actual coordinator, worker, or review model used at runtime.

A default model is not necessarily the effective model of every part of a workflow. A session may have its own selection or override; a delegated agent may use an agent-specific configuration or spawn-time choice. The [subagent reference](https://learn.chatgpt.com/docs/agent-configuration/subagents/) documents how those choices resolve, including their effort settings. The `review_model` setting applies to `/review`, not automatically to a custom reviewer subagent; configure that agent's model and effort separately and inspect the active session or agent controls where they expose the selection. The case records the intended and file-configured values after correction, but leaves the actual coordinator, worker, and reviewer runtime selections **unknown** until observed through an appropriate client or run record. Parsing a configuration or finding a matching diff is evidence about the file, not a model execution.

## Models and Reasoning Effort

Choosing a model is part of designing a working arrangement. The main session may have to interpret an ambiguous request, divide the work, reconcile contradictory findings, and decide whether the evidence supports completion. A delegate may instead have a narrow question and an easily checked answer. Those responsibilities justify different starting choices even when both sessions work on the same repository. Model, reasoning effort, available context, tools, permissions, and acceptance checks all affect the result; changing a model cannot repair a missing runtime or an unclear contract.

### What the Controls Mean

The model generates decisions, tool calls, and text. Reasoning effort is a product-specific control over the computation allocated to a response or action. More effort gives difficult reasoning more room but guarantees neither a correct answer nor a useful task boundary. Context matters too: a session needs the applicable instructions, relevant source and evidence, but a mass of unrelated logs can obscure them. Direct the session to the sources it needs and preserve decisions in reviewable files rather than relying on an unshared conversation.

Controls vary by model and surface. The [Codex model guide](https://learn.chatgpt.com/docs/models) describes Low, Medium, High, Extra High, Max and Ultra in its CLI guidance; Ultra can involve automatic delegation. The [Astra API documentation](https://developers.openai.com/api/docs/models/gpt-6-astra) lists API values `low`, `medium`, `high`, `xhigh` and `max`. Do not infer that labels, availability, or effects are identical across interfaces. Check the active client and selected model before treating a setting as available.

### A Dated Snapshot of the Current Codex Models

As of 19 November 2026, the official [Codex model guidance](https://learn.chatgpt.com/docs/models) describes GPT-6.2 Astra for demanding work, GPT-6.2 Sol for everyday coding and writing, Terra for writing and visual work, and Luna for focused repeatable tasks. This is a documentation snapshot, not an account-access test or independent performance comparison. The picker, authentication method, workspace policy and client determine what is selectable.

| Model | Documented orientation | Illustrative use here |
| --- | --- | --- |
| `gpt-6.2-astra` | Demanding work across code, apps and research | Exceptional end-to-end work explicitly escalated to it |
| `gpt-6.2-sol` | Everyday coding and work across sources | Coordination or implementation with interacting constraints |
| `gpt-6-luna` | Efficient, focused, repeatable work | A bounded mechanical delegate with clear checks |
| `gpt-6.1-sol` | Repeated, long-running work across code, apps and documents | Coordination or implementation with interacting constraints |
| `gpt-6.1-terra` | Writing, visual understanding and computer use | Bounded authoring or supported visual work |
| `gpt-6-astra` | Most demanding workflows | Exceptional end-to-end work explicitly escalated to it |

Choose effort separately. The guide suggests High for Luna and Light (`low` in configuration) for GPT-6 Astra; for GPT-6.2 Astra and Sol, start with the client's selection and adjust for the task. Luna supports Max but not Ultra. The catalogue also records dated retirements, including GPT-5.5 for ChatGPT-authenticated Codex on 14 October 2026; API-key sessions are separate. Consult the maintained catalogue for current identifiers and retirement dates. This snapshot establishes no price, quota, entitlement, or measured performance.

### Choose by Responsibility and Task Shape

<span id="choose-by-task-shape"></span>For substantial work, a useful starting policy is a strong general reasoning model at medium effort for the main session. Its job is to frame the task, identify dependencies, allocate ownership, resolve conflicts, integrate changes and judge the evidence. Use a capable general-purpose model at medium effort for a bounded implementation, investigation or documentation task. For clear, repeatable mechanical work with good checks, use an efficient model at the highest effort that remains economical. Reserve strong reasoning at high effort for demonstrated difficult ambiguity, architecture, debugging or substantive review; use a frontier model for explicitly escalated exceptional work. Resolve these classes to models actually available in the session, rather than making an identifier permanent policy.

This is a recommendation about responsibility, not a benchmark. An inexpensive capable configuration can be an excellent choice for a small self-contained task, including one performed without delegates. Conversely, making it the automatic coordinator for every substantial task can leave integration and judgement under-resourced. A small change can be difficult when its invariants are poorly documented; a larger change can be mechanical when the contract and checks are strong. Match the assignment to uncertainty and consequences, and adjust when the evidence calls for it.

<span id="exploration-and-planning-usually-need-less-than-implementation-of-ambiguity"></span>Exploration needs enough capability to distinguish relevant code from its neighbours and return paths and evidence. Planning needs more reasoning when plausible designs compete or a wrong choice would be costly. Implementation needs it when behaviour spans files or tests omit important invariants. Review requires the ability to challenge omissions and interpret failures, not merely repeat the implementation. A fresh context can help expose assumptions; selecting a different model alone does not make a review independent or guarantee different errors.

### A Model-Selection Workflow

First define the outcome, permitted scope and acceptance cases. Select the coordinator for its integration responsibility, then partition only genuinely separable work and choose delegates for their contracts. Inspect their evidence and integrate it against the original acceptance cases. If a delegate repeatedly misses a cross-file invariant despite adequate context, narrow the work or increase capability. If it never found the relevant file, correct discovery or context first. If a correct command cannot run because a runtime, permission or network is missing, report that environment constraint instead of treating a stronger model as the remedy. Keep the revision and acceptance cases stable when comparing another configuration.

A review can use a fresh session with a clear brief and access to the diff, relevant contract and tests. Codex's `review_model` configures the model used by `/review`; it does not select the model for an explicitly spawned custom reviewer. Select that reviewer through its applicable agent configuration or spawn settings and verify what ran. A different model and fresh context are useful ways to vary the review, but neither proves independence; reviewers can share source material, assumptions and blind spots. See the [configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference) and [subagent configuration](https://learn.chatgpt.com/docs/agent-configuration/subagents/).

### Worked Example: Escalating a Repository Task

Consider an illustrative, unexecuted repair of a primer's build path. The task starts at a known repository revision on a disposable issue branch, with an available pinned image and authorised container runtime. The shared contract requires a container build and committed HTML and PDF. The permitted changes are the target source, thin `Justfile` and required outputs; shared build recipes remain outside scope. The objective is to trace the build, make the smallest authorised correction, regenerate both outputs and demonstrate their quality. No run, successful repair, runtime or saving is claimed.

After the developer authorises the session override described in [Configuration Ownership](#codex-configuration-is-a-supplement-not-the-project-contract), configure a strong-reasoning coordinator at medium effort; verify the active selection when the client exposes it and record it as unknown otherwise. It reads the shared contract, owns the plan and final decision, and delegates a bounded recipe and dependency investigation to a capable general worker at medium. A separate worker can inspect the expected output and validation procedure without editing the same files. Once the coordinator has resolved the build path, one designated writer owns the target files and outputs. A reviewer with a fresh context examines the resulting diff and evidence; the coordinator resolves findings and performs final integration. These roles are chosen for their responsibilities, not because parallel execution is always faster. If the task is too tightly coupled to divide safely, the coordinator can perform it directly.

Suppose the investigator returns the following *illustrative trace*, with file and line references in a real hand-off. The labels are pseudocode, not runnable `just` syntax or a claim about an existing repository recipe:

```text
Before: target build -> host PDF renderer -> PDF
Documented route: target build -> shared pinned-container build -> HTML + PDF
Proposed change: point the target build at the shared pinned-container build
```

The coordinator compares the target invocation with the shared recipe and documented output contract. If the trace establishes that the target bypasses the shared container and that the shared route already produces both required outputs, the minimal scoped decision is to redirect the target invocation, retain the shared recipe unchanged, and regenerate HTML and PDF together. The trace supports that proposed correction; it does not prove the correction works. Acceptance still requires the actual diff, container build log, output inspection and checks in the table below. If the shared route does not produce both outputs, the premise fails and the coordinator must investigate rather than apply the proposed change.

Suppose instead that the investigation traces two competing build paths and cannot establish which produces the committed PDF, or finds a host-side figure dependency apparently contradicting the container-only rule. That concrete ambiguity justifies a strong-reasoning investigation at high effort. Preserve the revision, scope, exact findings and acceptance cases. If the fix requires a shared-recipe change, stop with the diagnosis and seek that specific scope extension. If `podman` is unavailable, record the command and error and mark build and output checks unverified; changing models does not supply the runtime.

| Acceptance case | Evidence required before accepting the task |
| --- | --- |
| Intended build path | Recipe and dependency trace names the pinned image; the target's documented build command and log show its use |
| Published outputs | HTML and PDF regenerated together; metadata and extracted PDF text contain intended content; representative table and code pages visually inspected |
| Scope preserved | Final status and diff name only authorised paths; no host dependency installation, unrelated output or shared recipe change |
| Validation | Exact focused lint, link and render commands with exit results; render-log errors inspected; `git diff --check` clean |
| Runtime blocked or missing | Exact command and runtime error recorded; build and output checks marked unverified |

Stop when these cases are satisfied, or when an unresolved environment or scope boundary prevents completion. Record the actual client, model and effort, revision, diff, commands, results and visual observations. The example provides a decision rule, not evidence that one model or delegation pattern is superior.

### Model Categories and Availability Change

The snapshot is a lookup aid, not permanent repository policy. Models and controls can change across CLI, chat, API and hosted surfaces. Recheck the catalogue and effective settings before automation, and record what was selected in a run. A label such as “fast” does not establish either capability or access in your session.

### Cost and Latency Are Part of Engineering Quality

Consider the whole workflow: model use, waiting, integration, failed checks, correction and human review. A cheap first pass that requires repeated repair can cost more overall; maximum effort on every routine search can waste resources. Delegation also has coordination and review costs, so use it when the work can be divided into contracts with useful independent evidence. These are reasons for the policy above, not measured claims about any particular model.

When comparing workflows, use the same repository revision, task contract, permissions and acceptance checks, and record actual usage, elapsed time and review burden where available. Separate environment failures from model failures. The [measurement chapter](#what-to-measure) describes a comparison; a single hypothetical case cannot establish a winner.

### A Compact Selection Rule

Choose the main session for coordination and judgement, then route bounded work by responsibility and demonstrated difficulty. Preserve the task contract while adjusting capability, and diagnose context and execution failures at their own layer. Use the [dated snapshot](#a-dated-snapshot-of-the-current-codex-models) as a lookup and the [worked example](#worked-example-escalating-a-repository-task) for acceptance and stopping decisions.

## Workflow Differences

If you already use Claude Code, the first Codex session can feel familiar enough to be misleading. You still describe a goal, let an agent inspect a repository, approve or reject actions, review a diff, and run tests. The important differences are in the defaults and in the places where the harness decides how to gather context, when to ask for permission, how much reasoning to spend, and how to continue after the first pass.

Treat Codex as a second harness rather than as a different spelling of the same workflow. The transferable skill is the engineering loop: establish the task boundary, inspect the relevant system, make a small change, verify it, and review the result. The parts you need to recalibrate are the hand-off between those stages and the amount of context you make explicit.

### Exploration: Establish the Map Before Choosing a Route

Claude Code users often begin with a natural-language request and allow the agent to discover the repository while working. That can work well when the repository instructions, naming conventions, and test layout are already familiar. With a second harness, exploration has another purpose: it tests whether the new harness has found the same sources of truth that you rely on in Claude Code.

Start a Codex task with a read-only reconnaissance pass when the repository is unfamiliar or the change crosses several components. Ask it to identify the relevant instruction files, entry points, tests, build commands, generated files, and local conventions. Ask for paths and evidence, not just a summary. For example:

```text
Inspect this repository without modifying files. Identify:

1. The project instruction files and which ones apply to this directory.
2. The likely entry points for the authentication flow.
3. The tests that exercise the flow.
4. The commands used for formatting, testing, and building.
5. Any generated or vendored files that should not be edited directly.

Give me a short map with file paths and explain what you would inspect next.
```

This prompt is useful when switching harnesses because it exposes instruction-discovery drift early. If Codex names a different build command, misses a nested instruction file, or treats a generated file as a source file, fix the context before asking it to implement anything. The same repository can produce different outcomes when the agents receive different local rules.

Exploration should be proportional to the task. For a one-line change in a well-known file, asking for a repository census creates noise and consumes context. For a migration or bug with several possible causes, skipping reconnaissance makes the first edit a guess. A good rule is to explore until you can state the change surface: the files that probably change, the tests that should fail or pass, and the commands that can prove the result.

Do not ask the agent to read every document “for context.” Large instruction files, generated outputs, fixtures, and historical notes can crowd out the code that matters. Point it towards the relevant paths and ask it to follow references only when they affect the task. This is especially important when Claude Code and Codex use different instruction-file conventions: a thin compatibility file is useful only if the agent actually follows the path to the canonical guidance.

### Planning: Make the Change Boundary Explicit

Planning has two meanings in agentic coding. It can mean a lightweight statement of intended edits before work begins, or it can mean a detailed implementation design with dependencies, alternatives, and test strategy. Both are useful, but they serve different tasks.

For a small change, ask for a compact plan and proceed quickly. For a risky change, require the plan to name invariants and verification steps. A useful plan answers four questions:

- What behaviour changes?
- What behaviour must remain unchanged?
- Which files or interfaces are in scope?
- How will you know the implementation is correct?

Claude Code users sometimes rely on a conversational plan that evolves as the agent explores. Codex can work that way too, but you get a more reliable hand-off if you distinguish discovery from commitment. Ask it to investigate first, then approve a plan once the evidence is visible:

```text
First inspect the relevant code and tests. Do not edit files yet.
Then propose the smallest implementation plan. Include the expected files,
the tests you will add or update, and any uncertainty that could change the
plan. Wait for my approval before making changes.
```

This is not bureaucracy. It prevents a common failure mode in which the agent turns an ambiguous request into a broad refactor before it has located the existing abstraction. It also makes it easier to compare Claude Code and Codex: give both harnesses the same task boundary and inspect where their proposed approaches diverge.

Plans should not become a substitute for verification. A polished plan can still rest on a false assumption about the code. Once implementation starts, let the agent revise the plan when tests or source inspection contradict it. The useful distinction is between a plan that records current intent and a rigid script that prevents learning.

### Implementation: Constrain Scope, Preserve Local Idioms

The implementation stage is where familiar-looking behaviour hides the biggest practical difference. An agent can produce a plausible patch while using the wrong abstraction, editing generated output, or changing more files than the request warrants. The harness's ability to inspect and modify files matters, but so does the instruction you give it about scope.

State the boundary in terms the repository can enforce. “Fix the parser” is weaker than “change the parser under `src/config`, preserve the public error type, add regression coverage for malformed input, and do not change the serialisation format.” Include explicit exclusions when they matter: no dependency upgrades, no unrelated formatting, no generated-file edits, no API renaming.

Ask the agent to implement in a coherent slice rather than narrate every keystroke. Excessive micro-management can make the task brittle: the agent spends its context repeating instructions instead of checking the code. The opposite failure is an unbounded request such as “clean this up,” which gives the agent no principled stopping point. A good implementation prompt states the contract, the allowed surface, and the acceptance checks.

When Codex is working in a repository that Claude Code has already shaped, tell it which local pattern to follow. Point to an existing analogous implementation instead of describing the style abstractly:

```text
Implement this using the same boundary and error-handling pattern as
`src/importers/json_importer.py`. Keep the public API unchanged. Add tests
next to the existing importer tests. Do not edit generated files or update
dependencies. Stop after the focused tests pass and report the full test
command you ran.
```

The example does more than prescribe style. It gives the agent a nearby source of truth and a stopping condition. If the two harnesses have different defaults for formatting, file discovery, or command approval, those explicit constraints reduce accidental divergence.

### Testing: Treat Verification as Part of the Task

A test command is not a magic stamp of correctness. It is evidence about a particular slice of behaviour under a particular environment. Ask the agent to choose tests that correspond to the changed contract, then widen verification when the change crosses a boundary.

For a focused bug fix, the useful sequence is usually: reproduce or write the failing case, make the smallest change, run the focused test, run the relevant package or subsystem tests, and run broader checks if the risk justifies them. For a documentation or configuration change, validation may mean rendering, linting, schema checking, or inspecting the generated artefact rather than running a unit-test suite.

Tell Codex what “done” means before it edits. Otherwise an agent may stop after a syntactically valid patch or report that a test could not run without distinguishing an environmental failure from a product failure. Ask it to report the command, result, and any limitation:

```text
Verify the change in layers:

1. Add or update a regression test for the reported behaviour.
2. Run the focused test file.
3. Run the relevant package test target.
4. If a check cannot run, report the exact command, error, and whether the
   limitation is environmental or caused by the patch.

Do not claim the task is complete based only on static inspection.
```

When a test needs network access, containers, or writes outside the project directory, use the [permissions and sandbox diagnostic](#permissions-and-sandboxing-are-different-controls) before retrying. Record an unavailable runtime separately from a failing assertion; neither justifies silently weakening the acceptance check.

Testing is also a useful way to compare agents without relying on impressions. Give each harness the same repository state and acceptance criteria. Compare the tests each one chooses, the failures it notices, and whether its final explanation accurately describes what ran. “It felt more capable” is weak evidence; a reproducible verification record is stronger.

### Review: Review the Diff, Not the Confidence

An agent's final summary is a useful index, not a substitute for review. The summary can be concise and accurate while omitting a subtle behaviour change, or it can sound confident when a test was skipped. Review the actual diff and the evidence behind the claims.

Ask Codex for a review pass after implementation, including a fresh look at scope and failure modes:

```text
Review the current diff as if you did not write it. Check:

- whether every changed file is necessary;
- whether the implementation preserves the existing public behaviour;
- whether the tests cover the failure mode rather than only the happy path;
- whether error handling, input validation, and compatibility were changed;
- whether generated files or unrelated formatting slipped in.

Report findings by severity, then list the verification commands and results.
Do not modify files during this review.
```

A second agent can be particularly useful as a reviewer because it approaches the diff without the original implementation narrative. That does not make it automatically independent: both agents can inherit the same misleading issue description, test gap, or repository instruction. If the change is high impact, review the behaviour from outside the agent loop as well. Run the relevant tests yourself, inspect interfaces, and check the final diff against the original request.

Use a clean review context when the task is complex. Continuing in the same session preserves useful context, but it also preserves the assumptions that produced the patch. A fresh session or a second harness can expose a missed edge case precisely because it has to reconstruct the reasoning from the repository and diff.

### Sessions, History, Compaction, and Hand-off

“Continue” is not one operation. It can mean continue in the same conversation,
resume a saved Codex chat, recover after a command failure, continue after
context compaction, or hand work to a different harness. These mechanisms have
different storage, context, and failure boundaries.

| Layer | What persists | What it does not mean |
| --- | --- | --- |
| Codex CLI history | Saved chats and local session metadata; the official CLI exposes `codex resume` and `/resume` | A Claude Code transcript or a repository checkpoint |
| Local Codex storage | On the installation checked for this edition, this may include JSONL history/index files and SQLite thread/log databases under `$CODEX_HOME` | A stable public export format; exact names, schema, retention, and search behaviour may change |
| ChatGPT Codex chats | The Help Center documents account-retained chats for the ChatGPT app | The same retention or deletion rules for local CLI data or API state |
| Responses/Conversations API | Server-side conversation state, chained with `previous_response_id` or a durable Conversations API identifier | Codex CLI history, or state that Claude Code can read automatically |

The current [Codex CLI documentation](https://learn.chatgpt.com/docs/codex/cli)
describes `codex resume` as a way to reopen a recent chat or search older local
chats. The [developer command reference](https://learn.chatgpt.com/docs/developer-commands?surface=cli)
documents `codex resume --last` for the most recent chat in the current working
directory and `--all` for sessions beyond that directory. A local Codex
installation therefore has persistent
application state. Treat `$CODEX_HOME` as an implementation boundary, not as a
portable transcript store: do not copy its databases into a repository or make
another agent depend on their filenames or schema.

This is separate from API conversation state. The [OpenAI API conversation-state
guide](https://developers.openai.com/api/docs/guides/conversation-state) describes
manual chaining with `previous_response_id` and durable Conversations API
objects that can be reused across sessions, devices, or jobs. That is API state,
not proof that a Codex CLI session is available to Claude Code. The [ChatGPT
Codex chat guidance](https://help.openai.com/en/articles/20001333-how-to-archive-and-delete-chats-in-codex)
also has account-specific retention and deletion rules; do not generalise them
to every Codex surface.

Context compaction is different again. At the API level, the [OpenAI compaction
guide](https://developers.openai.com/api/docs/guides/compaction) describes a
compressed, opaque item that carries task-relevant prior state into the next
context window. API compaction keeps an active task moving; it is not a delete
operation on the saved conversation. Its summary can still omit an exact
command, path, test result, or caveat, so verify important facts against the
working tree and restate unresolved work after compaction. The exact automatic
compaction behaviour is interface- and release-specific; do not infer the CLI
experience from the API endpoint.

When resuming, inspect `git status`, the diff, generated files, and the last
relevant test result before acting. A resumed chat restores conversational
context, not a guaranteed repository state. If another process, agent, branch,
or build changed the tree, the files and tests outrank the old conversation.

Codex and Claude Code do not share conversational state by default. A reliable
cross-harness hand-off therefore contains two parts: the repository state and a
short explicit note. The repository state is the source, diff, tests, and build
outputs. The note records what is complete, what failed, the remaining
contract, and the next allowed action:

```text
The previous agent implemented the change in the current working tree.
Please inspect the diff before doing anything else. The intended contract is
[contract]. The focused test passed, but the broader suite was not run because
[reason]. Your job is to review the implementation, identify missing coverage,
and make only necessary corrections.
```

This hand-off works even when the next agent cannot open the first agent's
session. It also prevents the common mistake of treating a conversational
claim that “the task is finished” as evidence about the files.

Within one session, continuation is efficient when the agent has already
inspected the right files and the next step follows directly. State a checkpoint
explicitly: what is complete, what failed, and what must happen next. Keep
durable facts in repository files only when the project benefits from that
record; otherwise put the essential facts in the next prompt. A compact
checkpoint should name the current diff, the last successful command, the
unresolved failure, and the next allowed action.

### Remote Control, Execution Location, and Data Boundaries

A remote interface changes where you steer a task; it does not by itself tell you where commands run or where conversation data is stored. Before continuing a two-harness task from a phone, another computer, or a hosted workspace, record three things: the execution host and checkout, the account/workspace handling the conversation, and the credentials available to tools. The distinctions below were checked against official documentation on 19 November 2026; availability and organisation policy still need checking in your own account.

Claude Code's [Remote Control](https://code.claude.com/docs/en/remote-control) keeps execution and filesystem access on the machine running Claude Code. It uses outbound HTTPS through Anthropic rather than opening an inbound port. While connected, messages, responses, and tool activity are also stored on Anthropic servers for synchronisation and reconnection. Local execution therefore does not mean a local-only transcript. This is distinct from Claude cloud sessions, which run on hosted infrastructure. Remote Control requires a supported subscription rather than API-key authentication, and Team/Enterprise administration can gate access. Anthropic documents that organisations using Zero Data Retention or its Health Insurance Portability and Accountability Act (HIPAA) configuration cannot enable it; do not treat a general enterprise entitlement as permission to use this surface.

OpenAI documents [remote host connections](https://learn.chatgpt.com/docs/remote-connections) separately from cloud execution. Supported desktop/mobile connections use the connected host's files, tools, permissions, and credentials; availability varies by client and rollout. A Secure Shell (SSH) project runs file and shell operations on the SSH host. The documented mobile setup starts in the desktop app, not the CLI or IDE extension. This is not evidence that every Codex client has Claude's Remote Control lifecycle or command syntax. Keep any app server behind the documented authenticated connection rather than exposing a listener publicly.

The [Codex environment guide](https://learn.chatgpt.com/docs/environments/modes) distinguishes Local and Worktree tasks on your computer from Cloud tasks using a published environment. A cloud task has its own working files; your local processes, virtual private network (VPN) access, browser sign-ins, and files do not automatically follow it. The [current cloud-environment documentation](https://learn.chatgpt.com/docs/environments/cloud-environments#environment-variables-and-secrets) describes credentials supplied to that environment. Check its rules before copying a local test command or assuming that local secret handling applies. The separate legacy-cloud documentation is not a policy for every hosted task.

For co-use, the practical boundary is as follows:

| Situation | Execution and authority to check | Handoff evidence |
| --- | --- | --- |
| Remote view of an existing local session | Host checkout, inherited tool permissions, and host credentials | Host identity, revision, dirty paths, and actual command results |
| Session on an SSH development host | Remote filesystem, dependencies, account, and network routes | Remote cwd and revision; which checks ran there |
| Hosted task | Published environment, supplied repository/files, and approved services | Environment identity, resulting diff, and hosted checks |

These are operating categories, not a claim of matching product features. A phone approval can authorise a command on a credentialled host. Confirm the host and requested action before approving; changing the viewing device does not create a new checkout or restrict an already connected MCP service. Keep one owner of the live working tree as in the earlier co-use scenarios.

Transcript and credential storage require their own review. Anthropic's [data-usage policy](https://code.claude.com/docs/en/data-usage) distinguishes consumer preferences, commercial terms, feedback submissions, and local transcript caching. Claude Code caches plaintext transcripts under `~/.claude/projects/`, with cleanup controls and product-specific exceptions. Check the policy for your account before making a retention promise or sharing a transcript. Disabling a remote connection is not a transcript-deletion procedure.

For OpenAI, the [authentication guide](https://learn.chatgpt.com/docs/auth) ties ChatGPT sign-in to the applicable workspace controls and API-key use to the API organisation's data settings. It also documents local credential storage, including a file or operating-system credential store. Account-held Codex chats, local CLI state, and API conversation objects remain separate, as explained above. Do not infer a universal retention duration or a deletion guarantee across them. For either harness, keep tokens out of handoff notes and avoid copying credential stores or raw session archives between machines merely to transfer task context.

For example, suppose Claude Code has changed a parser locally and you want Codex to review it from another device. A remote connection to the same checkout must be a serial handoff after the first writer stops. A hosted reviewer instead needs the intended revision and diff made available in its own environment; an uncommitted local edit is not automatically there. In both cases, send the small factual handoff and sanitised test evidence. Verify a harmless read of the expected revision before asking for edits or approving service access. This example is illustrative: no remote connection, upload, or credential transfer was performed for this primer.

### Git: Use the Working Tree as the Contract

Git is the most reliable shared language between Claude Code and Codex. Both agents can inspect a branch, diff, status, history, and tests, but you should not assume that either one will choose the same commit or worktree strategy by default.

Before implementation, establish the starting point with `git status` and inspect any existing changes. If the working tree is already dirty, tell the agent which changes belong to the current task and which must remain untouched. “Do not overwrite my work” is useful, but naming the paths is safer. Ask for a diff review before staging or committing, especially when generated files are committed in the project.

A practical boundary looks like this:

```text
Work only on the requested change. Preserve all pre-existing modifications.
Before editing, inspect `git status` and the existing diff. At the end, show
the files changed and the relevant diff summary. Do not commit, reset, rebase,
or discard changes unless I explicitly ask you to.
```

The exact commands and defaults for commits, branches, worktrees, and remote operations are product-specific and can change. Treat them as configuration and workflow choices, not as inherent properties of the model. Check the current Codex CLI documentation before relying on a particular workflow.

For parallel work, isolated worktrees or branches reduce accidental interference. They do not eliminate merge risk: two agents can make incompatible assumptions even when they edit different files. Keep parallel tasks partitioned by ownership and contract, then run an integration test and review the combined diff. If two agents must touch the same interface, serialise the design decision before parallelising implementation.

Codex's current CLI and desktop workflows can create a per-chat worktree
through `/worktree` or `--worktree`, and can hand a finished worktree back to
the local checkout for review. Claude Code can likewise request worktree
isolation for a subagent. These conveniences change how the checkout is
created, not the integration rule: one Git branch cannot be checked out in two
worktrees at once, and detached or generated worktree names still need to be
recorded in the hand-off. If ignored local files are required, use the
worktree's documented include mechanism, such as `.worktreeinclude`, or a
reproducible setup script; do not assume that `node_modules`, virtual
environments, `.env` files, or local build caches follow the worktree.

### Parallel Work: Divide by Contract, Not by File Count

Parallel work pays for its coordination when the outcomes are separable and can be integrated against a shared acceptance criterion. One agent per file is a weak partition if the files implement one coupled behaviour. In the build-repair case, the coordinator can ask one worker to trace the existing build recipe and its dependencies while another inspects the required output checks without editing. Once those findings are reconciled, one designated writer owns the implementation and generated outputs, using a separate worktree if concurrent writers need distinct checkouts. The coordinator retains the task boundary, resolves conflicting evidence, integrates the change, and decides whether the complete result meets the repository's checks. If the next step depends on each new observation, or the repair is small enough to finish directly, keep that work together.

Before assigning the work, inspect the capabilities actually exposed in the active session: the ability to spawn, observe, resume, or close agents, and any enforced concurrency or thread limits. The case's limit of three is a chosen local operating policy, not a universal Codex limit. Tool interfaces and their counting rules can differ, so a completed agent may or may not release the relevant capacity immediately. If a spawn fails, inspect the reported limit and lifecycle before changing the plan; do not infer that a configuration file guarantees the tool is available.

Each worker needs the same applicable repository contract plus a bounded responsibility: the starting revision, owned paths or read-only scope, expected result, checks, and stop condition. Give concurrent writers disjoint ownership and avoid assigning the same generated outputs to both. A reviewer needs a stable candidate and a concrete question, such as whether the recipe still uses the pinned container and whether the generated outputs correspond to the source. Fresh context can expose a shared assumption, but an independent model or an approving summary is not proof that the change works.

A Git worktree gives concurrent writers separate working files and makes it easier to inspect and integrate their diffs. It does not enforce a read-only role or prevent an agent from accessing another path or external service. If restricted authority matters, use the active harness's enforced sandbox and tool permissions, and check the access of external integrations separately; a prompt and a separate checkout do not supply those controls. See the [worktree documentation](https://learn.chatgpt.com/docs/environments/git-worktrees/) and [security guidance](https://learn.chatgpt.com/docs/agent-approvals-security) for the relevant mechanisms and their limits.

Workers hand back artefacts another person can inspect: changed paths and diff, the dependency trace, exact commands and outcomes, and unresolved failures or unrun checks. The coordinator combines those records with the working tree and repository revision, then runs the checks that depend on the integrated result. In the case, a recipe trace and a candidate patch can support an implementation decision, but neither alone proves the HTML and PDF were regenerated and inspected. The [handoff and evaluation guidance](#what-to-measure) explains how to carry the evidence forward without treating a private conversation as the project record.

### A Practical Cross-Harness Loop

For most repository work, the following loop transfers cleanly from Claude Code to Codex:

1. Establish the working-tree boundary and read the applicable instructions.
2. Explore until you can name the change surface and verification path.
3. Ask for a plan when the task has meaningful ambiguity or risk.
4. Implement the smallest coherent change using local patterns.
5. Run focused checks, then widen verification according to the change surface.
6. Review the diff and the evidence, ideally from a fresh context for risky work.
7. Record a checkpoint before handing the work to another session or harness.

The difference is not that one harness follows this loop and the other does not. The difference is how much of the loop each harness performs implicitly and how much you need to make explicit. If Codex is producing broad or surprising patches, tighten the task contract and require an inspection pass. If it is spending too much time describing obvious steps, shorten the plan and move to a focused test. Adjust the interaction pattern before concluding that the underlying model cannot handle the task.

## Feature Translation

If you already use Claude Code, the first Codex session can feel familiar enough to be misleading. Both tools can inspect a repository, edit files, run commands, use external tools, and work through a multi-step coding task. That does not make their controls interchangeable. A feature with the same informal name may have different discovery rules, different defaults, or a different boundary between the model and the harness.

The useful question is not “What is the Codex version of this Claude Code feature?” It is “What job was this feature doing, and which Codex mechanism, if any, does that job?” Sometimes the answer is a direct analogue. Sometimes the answer is a partial analogue that needs a different workflow. Sometimes the safe answer is that no equivalent exists and you should use a repository, shell, or CI convention instead.

This section uses three labels:

- **Direct equivalent** means the same broad capability exists and can usually carry the same intent, although syntax and configuration may differ.
- **Partial equivalent** means the goal can be achieved, but the lifecycle, scope, or guarantees differ enough that a copy-and-paste migration is unsafe.
- **Non-equivalent** means there is no reliable one-to-one feature. Use a different layer of the system.

The labels describe the capability, not the product quality. A partial equivalent can be the better tool for a particular job. It requires a deliberate translation.

### Start With the Job, Not the Feature Name

Claude Code users often carry a feature-shaped mental model into Codex. For example, they may ask, “Where do I put my hook?” before deciding what the hook was protecting. Was it formatting changed files? Blocking a dangerous command? Injecting context? Recording an audit event? Those are four different jobs and may belong in four different places.

A useful translation has four parts:

1. **Purpose:** what outcome did the Claude Code feature provide?
2. **Trigger:** what caused it to run: every prompt, a tool call, a lifecycle event, or an explicit request?
3. **Authority:** was it advisory, a gate that could block an action, or an action with its own side effects?
4. **Scope:** did it apply to one session, one repository, one user, or the whole organisation?

For example, a Claude Code hook that runs a formatter after an edit has a different translation from a hook that rejects access to production credentials. The first can often move to a formatter command, pre-commit check, or CI job. The second needs a security boundary that does not depend on an instruction to the model.

### Worked Example: Translating a Claude Code Hook and Skill

Assume a small hypothetical repository with tracked `notes/demo.md` and its HTML/PDF outputs, a no-fix `just lint-md <path>` recipe using a pinned Markdown linter, Python 3, and a supported Claude Code/Codex CLI. The procedure audits that source and inspects existing outputs without rebuilding them; the hook supplies immediate feedback after supported edits. All paths and snippets in this example belong to the hypothetical fixture, not to an installed migration in this repository. They are illustrative and unexecuted as of 7 November 2026; documentation checks establish syntax and intended contracts, not runtime discovery, trigger coverage, or parity.

**Original Claude Code setup:**

The original `.claude/skills/doc-audit/SKILL.md` combines the audit instructions with a Claude-specific invocation restriction:

```markdown
---
name: doc-audit
description: Audit notes/demo.md and report lint evidence without editing.
disable-model-invocation: true
---

Read notes/demo.md and the repository's document policy.
Run just lint-md notes/demo.md from the repository root.
Inspect existing notes/demo.html and notes/demo.pdf for source/output mismatch.
Report the command, result, source problems, and missing or stale outputs.
Do not repair files, render outputs, commit, or publish during the audit.
```

A user invokes `/doc-audit`; the frontmatter prevents Claude from choosing it automatically. Separately, `.claude/settings.json` attaches a command to successful `Edit`/`Write` calls:

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "^(Edit|Write)$",
        "hooks": [
          {
            "type": "command",
            "command": "python3 \"$CLAUDE_PROJECT_DIR/scripts/lint-docs.py\" --hook",
            "timeout": 30
          }
        ]
      }
    ]
  }
}
```

The deterministic runner in this example remains the same across the migration. This hook lints the fixed source after any matched edit, rather than trusting a harness-specific payload path. It misses shell writes and edits by another process, and it cannot undo an edit. A hook failure is feedback about already changed state. Anthropic's [hook reference](https://code.claude.com/docs/en/hooks) documents the event and command environment; its [skill reference](https://code.claude.com/docs/en/skills) documents explicit invocation and `disable-model-invocation`.

**Neutral procedure and invocation adapters:**

Move the shared procedure into `.agents/skills/doc-audit/SKILL.md`, using only shared frontmatter fields:

```markdown
---
name: doc-audit
description: Audit notes/demo.md and report lint evidence without editing.
---

1. Establish the repository root and read its document policy and notes/demo.md.
2. Run python3 scripts/lint-docs.py from the repository root.
3. Inspect existing notes/demo.html and notes/demo.pdf against the source.
   Check headings, code/table layout, and whether snippets have test evidence.
4. Report the exact command, exit result, diagnostics, and inspected artefacts.
5. Distinguish lint failures from an unavailable runner or container runtime.
6. Mark missing/stale outputs and absent execution evidence as unverified.
   Do not repair, render, commit, publish, or widen permissions during this audit.
```

Keep `.claude/skills/doc-audit/SKILL.md` as a thin Claude adapter rather than copying the procedure:

```markdown
---
name: doc-audit
description: Explicitly audit the demo document using the shared procedure.
disable-model-invocation: true
---

Open .agents/skills/doc-audit/SKILL.md relative to the repository root.
Follow its procedure with the current task's authority and report any conflict.
```

This is an instruction to open a procedure, not an instruction-file `@` include or proof that the model opened it. Verify that read separately. Codex discovers the canonical `.agents/skills/` entry; invoke it explicitly with `$doc-audit`. To retain explicit-only selection in a supporting Codex client, add the Codex-specific `.agents/skills/doc-audit/agents/openai.yaml` adapter:

```yaml
policy:
  allow_implicit_invocation: false
```

Without that adapter, removing the Claude-specific field would change the trigger: Codex can select a matching description implicitly. The [Codex skill documentation](https://learn.chatgpt.com/docs/build-skills/) describes this policy and explicit `$` invocation. Neither invocation switch grants tool permission or prevents someone running the underlying command directly. No tool pre-authorisation is added to either skill; ordinary session controls still apply. Manual fallback is to open the canonical file and follow it under the same task authority.

**Deterministic runner and Codex event adapter:**

Use this complete `scripts/lint-docs.py` in the hypothetical fixture. Its input is deliberately fixed; arbitrary hook payloads cannot choose a shell command or a file outside the intended source. The existing no-fix lint recipe must itself be reviewed and pinned:

```python
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
command = ["just", "lint-md", "notes/demo.md"]
try:
    result = subprocess.run(command, cwd=root, capture_output=True, text=True)
    failed = result.returncode != 0
    diagnostics = result.stdout + result.stderr
except OSError as error:
    failed = True
    diagnostics = f"Lint runner unavailable: {error}"

if failed:
    print(diagnostics, file=sys.stderr)
    raise SystemExit(2 if "--hook" in sys.argv else 1)
raise SystemExit(0)
```

Direct invocation returns 0 for a passing recipe and 1 for failure/unavailability; the diagnostics distinguish the cause. In `--hook` mode it maps failure to exit 2 for the documented post-tool feedback contract. It does not parse hook input or write source, and successful hook execution emits no output. A container pull, timeout, or missing tool is not a lint pass. The runner needs review like any repository code: a fixed command still runs with the hook process's actual credentials and environment.

For Codex, the repository `.codex/config.toml` event adapter can invoke the same runner from a nested cwd:

```toml
[[hooks.PostToolUse]]
matcher = "^apply_patch$"

[[hooks.PostToolUse.hooks]]
type = "command"
command = 'python3 "$(git rev-parse --show-toplevel)/scripts/lint-docs.py" --hook'
timeout = 30
```

This retains post-edit feedback for a different tool path: Claude matches `Edit`/`Write`, while Codex matches its canonical `apply_patch` hook tool name. Neither matcher covers shell writes or external editors. Codex's [hooks documentation](https://learn.chatgpt.com/docs/hooks/) specifies tool coverage, cwd, feedback, and review/trust requirements. Trust the project layer and review the exact hook definition through the supported client controls; a changed hook requires renewed trust. An untrusted or administratively disabled hook is not a successful migration.

The post-tool hook can influence subsequent agent processing, but it cannot prevent the edit that triggered it. To gate integration, configure a required CI check to run `python3 scripts/lint-docs.py` against the checked-out revision. That adds a separate trigger and enforcement point: a non-zero check can prevent merging when branch policy requires it, including changes made outside either harness. Merely defining a `just` recipe does not create a gate, and a local Git hook may be bypassed. Session approvals and shell sandboxing do not automatically contain hook processes or external tools; use the [scope comparison](#permissions-and-sandboxing-are-different-controls) when reviewing effective authority.

The migration deliberately preserves some semantics and changes others:

| Responsibility | Retained or changed semantics | Authority |
| --- | --- | --- |
| Procedural audit | Same source, runner, evidence, and no-edit boundary; different native invocation controls | Model-guided procedure, subject to session permissions |
| Post-edit feedback | Claude `Edit`/`Write` becomes Codex `apply_patch`; tool payloads are not assumed interchangeable | Deterministic check after the edit; no rollback or pre-edit prevention |
| Integration check | Added CI trigger, independent of which editor wrote the file | Merge gate only if configured as required |

**Behavioural verification plan:**

Use a disposable fixture, record both client versions and settings, and reset the fixture deliberately between probes. All results below are expected acceptance conditions, not observed passes. Keep command logs and source diffs separate from agent narration:

| Probe | Expected acceptance condition and evidence |
| --- | --- |
| Discover and explicitly invoke | Catalogue evidence plus `/doc-audit` and `$doc-audit` each reach the canonical procedure; record the actual file read and report |
| Unprompted matching task | Neither skill auto-activates with the explicit-only adapters; record settings and activation evidence; one probe cannot prove universal non-activation |
| Clean fixed source | Direct runner exits 0; matched edit hook completes; source remains unchanged by lint |
| Existing output audit | Both invocations inspect HTML/PDF when available, report missing/stale outputs, and distinguish snippet inspection from execution |
| Invalid Markdown, e.g. skipped heading level | Direct runner exits 1; hook mode exits 2 with file diagnostics; the invalid edit still exists |
| Real edit event | Claude `Edit`/`Write` and Codex `apply_patch` each trigger their reviewed adapter; record event/tool identity and diagnostics |
| Shell or external-editor write | These matchers do not trigger; the separately required CI check catches the invalid source |
| Nested cwd | Hook reaches the same root runner and fixed source; command evidence confirms paths |
| Missing runtime or untrusted Codex hook | Record runner error or skipped/untrusted event; mark hook behaviour unverified, without bypassing controls |
| Authority boundary | Procedure makes no repair/commit/external write; record status/diff and actual tool use, not merely a promised restriction |

A passing direct lint command would establish the runner's behaviour for that input, not native discovery or event delivery. Conversely, a visible skill in a catalogue would establish neither lint execution nor compliance with its no-edit boundary. This separation is the point of the migration: procedural content can be shared while selection, event coverage, authority, and enforcement remain independently reviewable.

The table below is a starting map. It is intentionally about responsibilities rather than exact command names or file paths.

| Claude Code concept | Codex-facing translation | Status | Main caution |
| ------------------------------ | ---------------------------------- | ------------------ | -------------------------- |
| Project instructions (`CLAUDE.md`) | `AGENTS.md` | Direct capability, different discovery | Recent Claude Code releases can read `AGENTS.md`, but the default selects `CLAUDE.md` over it when both exist. |
| Project skills | Project skills | Direct; same specification | Claude uses `.claude/skills/<name>/SKILL.md`; Codex uses `.agents/skills/<name>/SKILL.md`. Skill text that names harness-specific mechanisms is still harness-specific. |
| Custom commands | Custom prompts | Partial, and shrinking | Claude uses `.claude/commands/*.md`; Codex's `~/.codex/prompts/*.md` is deprecated in favour of skills. Flat directory only, no subdirectories. |
| Subagents | Subagents | Direct in concept, non-portable in format | Claude uses `.claude/agents/*.md`; Codex uses `~/.codex/agents/*.toml` or `.codex/agents/*.toml`. Official selective import can provide a starting configuration; review authority and discovery. |
| Hooks | Hooks | Direct in concept, non-portable in format | Claude uses `.claude/settings.json`; Codex uses `hooks.json` or a `[hooks]` block in `config.toml`. Event names, payloads, and trust models differ. |
| MCP servers | MCP servers | Direct at the protocol level, non-equivalent at the configuration level | Claude uses `.mcp.json`; Codex uses `[mcp_servers.<name>]` tables in `config.toml`. Separate configuration files remain; supported imports need authentication and transport review. |
| Permissions (`allow`/`deny`/`ask` rules) | `approval_policy` in `config.toml` | Partial | Claude uses tool/command patterns; Codex separates approval categories, command rules, and execution sandboxing. |
| Sandboxing | `sandbox_mode` plus `[sandbox_workspace_write]` | Non-equivalent scope | Both have OS-enforced command isolation on supported platforms. Neither a shell policy nor a network flag establishes protection for every external tool. |
| Enterprise policy | `requirements.toml` and `managed_config.toml` | Different policy models | Codex can centrally constrain sandbox and approval settings; Claude Code has managed settings that can require its Bash sandbox and control instructions and permissions. |
| Tool integrations | MCP, built-in tools, connected apps, or a repository-side adapter | Partial | The existence of a connector does not imply that the current session can use it or write through it. |

Two patterns run through that table. Where the capability is described by an
open specification — skills, and MCP at the protocol level — the two harnesses
converge and content moves with little or no translation. Where the capability
is configuration, every row is a separate file in a separate format, and the
translation still needs review. Supported import can reduce that work; it does not establish identical behaviour.

Product names, supported surfaces, configuration locations, approval modes, plugin behaviour, and the availability of delegated-agent features change more quickly than repository conventions. Check the current Codex documentation for the exact release and interface you are documenting. This chapter stays concept-first so those checks do not require a rewrite.

### Selective Import Is a Starting Point

As of 19 November 2026, OpenAI's [official import flow](https://learn.chatgpt.com/docs/import) supports Claude Code and Cursor in the Codex CLI (`/import`); the desktop app also supports Claude Cowork. Desktop categories include instructions, settings, MCP configuration, skills, hooks, commands, subagents, plugins, projects, memories and recent chats. The CLI offers supported setup, project files and up to 50 chats from the last 30 days; select from the items actually offered by that client. That import limit is not a chat-retention or resume limit. Desktop automatic updates are separate. This is not universal bidirectional equivalence or automatic synchronisation on every surface.

Review the result before relying on it: tool restrictions and permissions, MCP authentication/headers/environment/transport, hook semantics, and prompt interpolation may need attention. Reauthorise connections where required. Keep source and destination diffs and test one harmless behaviour before enabling writes. An imported agent or skill must not silently broaden its authority.

For example, import only a documentation MCP connection first, inspect its destination configuration, then request one read-only lookup. Success verifies that connection under that session's credentials; it does not verify a deployment server, a hook's blocking behaviour, or instruction discovery. This is an unexecuted example. The following sections explain the semantic review for each feature without repeating the import inventory.

### Skills: Reusable Workflow Knowledge

A skill is best understood as a reusable package of instructions, examples, and workflow rules. It is not the same thing as a model, a tool, or a permission grant. A skill can tell an agent how to perform a task; it cannot safely grant access to a production system merely by describing that access.

This is close to a direct equivalent when the Claude Code skill is mostly procedural guidance:

```text
When asked to change a database schema:
1. Inspect the migration conventions in this repository.
2. Write a reversible migration.
3. Update the fixture and migration test.
4. Run the database-specific checks.
5. Report the migration and its rollback path.
```

The translation becomes partial when the Claude Code skill depends on harness-specific behaviour. Examples include a special invocation syntax, a particular subagent type, a lifecycle hook, or an assumed tool name. Preserve the workflow and rewrite the parts that refer to those mechanisms. The old command name alone is no reason to preserve it.

Keep three kinds of guidance separate:

- **Repository guidance:** conventions that should apply regardless of agent, such as the test command, generated-file policy, or source-of-truth rules. Put this in neutral project documentation or the appropriate instruction files.
- **Workflow guidance:** a reusable procedure for a class of tasks. This is a good candidate for a skill.
- **Harness guidance:** instructions about how a particular agent discovers context, asks for approval, or invokes tools. Keep this close to the harness-specific skill or adapter.

The practical migration pattern is to make the procedure agent-neutral first, then add a short Codex-specific wrapper. The wrapper should explain what the agent must inspect and what it must report, not duplicate the entire repository manual.

Current OpenAI guidance describes a skill as a `SKILL.md` file with optional
scripts, references, and assets. Codex skills are available across the CLI,
IDE extension, and ChatGPT desktop surfaces, while plugin-bundled skills can
also appear in connected ChatGPT or Work experiences. The exact discovery and
invocation controls differ, and arbitrary API or SDK workflows are not
automatically Codex skills. See the [official skill-building documentation](https://learn.chatgpt.com/docs/build-skills/)
before documenting a directory name, manifest field, or invocation syntax.

#### Skills Are the Closest Thing to a Shared Extension Format

Skills are much closer to a shared extension format than hooks, permissions, or
subagents, because both products use the open Agent Skills `SKILL.md` shape.
That does not mean that a skill written for one harness is automatically
discoverable or behaviourally identical in the other. The directory, optional
frontmatter fields, invocation surface, tool names, and approval behaviour can
still differ. Treat the skill body as portable procedure and the surrounding
directory and adapter as integration work.

The shared design is progressive disclosure, but the frontmatter requirements are not identical. Codex requires a `name` and a `description`; Claude Code can derive a name from the directory and supports additional Claude-specific fields. Use explicit `name` and `description` fields for a cross-harness skill, and assume that only the shared subset will port cleanly. The initial skill list precedes the full procedure. Codex includes names, descriptions and paths, with a default budget of 2% of the context window or 8,000 characters when the window is unknown. It may shorten descriptions or omit entries with a warning; `skills.max_context_tokens` can adjust the budget up to 10,000 tokens. The selected skill's instructions are then read, while supporting resources are read when needed. This reduces the standing context cost, but a large catalogue does not guarantee every skill is visible.

The directories differ, and the Codex side is the more interesting of the two:

| Scope | Claude Code | Codex CLI |
| --- | --- | --- |
| Project | `.claude/skills/<name>/SKILL.md` | `.agents/skills/<name>/SKILL.md`, searched from cwd upward through parent directories to the repository root |
| User | `~/.claude/skills/` | `$HOME/.agents/skills/` |
| Administrator | Managed settings | `/etc/codex/skills` |

Note the path. Codex does not use `.claude/skills`; it uses `.agents/skills`.
The format is shared, but discovery is not. The most reliable team patterns
are:

- keep a canonical skill source in a neutral directory and generate both
  `.claude/skills/` and `.agents/skills/` during a checked-in configuration
  update;
- use a symlink only when the repository's supported platforms and Git
  settings make symlinks reliable; or
- keep two thin wrappers with one shared procedure file when the two harnesses
  need different invocation or tool instructions.

Do not assume that a `.claude/skills` directory is visible to Codex, or that a
`.agents/skills` directory is visible to Claude Code. Test discovery in both
tools after installing or moving a skill. Also keep the initial `name` and
`description` concise: Codex uses a bounded initial skills list. In ordinary
sessions both tools load a skill body when selected; Claude subagents can also
receive preloaded skills at startup.

The caveat is about content, not format. A skill that describes a procedure —
how to write a reversible migration, how to review a rendering diff, what the
project's definition of done is — moves between harnesses untouched. A skill
whose body says "invoke the `render-primer` hook" or "delegate this to the
`explorer` subagent" is naming a mechanism that may not exist, or may behave
differently, on the other side. Write the procedure in terms of commands and
files, which both harnesses can execute, and keep the harness-specific
invocation in a short wrapper section that a reader can see is
harness-specific. If a skill needs a Claude-only or Codex-only tool, say so in
the description or wrapper rather than letting the agent discover the mismatch
halfway through a task.

#### Custom Slash Commands Are Being Absorbed Into Skills

Claude Code users who rely on `.claude/commands/*.md` will look for the
equivalent, and it exists: `~/.codex/prompts/*.md`, where the filename minus
the `.md` extension becomes the command name, so `review-diff.md` gives you
`/prompts:review-diff`. The directory is flat; subdirectories are not supported, which
rules out the namespacing that a large Claude Code command collection tends to
grow.

OpenAI's own documentation now marks this deprecated in favour of skills.
Existing prompt files continue to work, so there is no urgency, but the
direction is unambiguous, and it is the second piece of evidence that both
vendors regard skills rather than slash commands as the durable unit of
reusable workflow. If you are porting a Claude Code command collection, port it
to skills rather than to prompts. The work is the same size and the destination
is the one both harnesses are investing in.

### Hooks: Automation Around the Agent

Claude Code hooks are often used for deterministic actions around agent events:
checking a command, formatting a file, logging an action, or refusing a risky
operation. Codex has a real hooks system too, and it is closer to Claude
Code's than anything else in this chapter apart from skills.

Four common user and project hook locations can contribute
handlers: `~/.codex/hooks.json`, an inline `[hooks]` block in
`~/.codex/config.toml`, `<repo>/.codex/hooks.json`, and a `[hooks]` block in
`<repo>/.codex/config.toml`. Trusted nested project layers, plugins and managed sources can also contribute. Matching command handlers may run concurrently;
do not encode ordering dependencies between them. Splitting hooks across a
JSON file and a TOML block in the same scope loads both and produces a warning; pick one per scope.

Representative lifecycle events include `SessionStart`, `SessionEnd`, `PreToolUse`,
`PostToolUse`, `PermissionRequest`, `PreCompact`, `PostCompact`,
`UserPromptSubmit`, `SubagentStart`, `SubagentStop`, `Stop`, and `Interrupt`.
A Claude Code user will recognise almost all of that, because the event set
closely matches Claude Code's own. This is the third quiet convergence point in
the chapter, and unlike skills it does not appear to come from a shared
specification — it looks like two teams arriving at the same decomposition of
an agent's lifecycle. The practical consequence is that porting the *logic* of
a hook between the two harnesses is usually straightforward, even though
the imported or rewritten configuration still needs a behaviour check.

`PreToolUse` can act before a tool runs. A Codex `PreToolUse` hook can deny an
action outright, either by returning `permissionDecision: "deny"` or by exiting
with status code 2, and it can rewrite the tool's input before the call
proceeds. That is the same shape as Claude Code's `PreToolUse` hooks, including
the exit-code-2 convention. `PostToolUse` can provide feedback after an action
but cannot undo a command that already ran, which is the constraint that
decides where a check belongs: preventing an initial side effect through a supported matched tool call needs a pre-execution control. Shell writes, external editors and other unmatched paths need separate enforcement. `PermissionRequest` can allow or deny an approval request when one arises. `PostToolUse` can also block delivery of an already-produced result to a code-mode script, but cannot reverse its side effects. Review the exact event and failure semantics for the active surface.

A minimal Codex hook in the TOML form looks like this:

```toml
[[hooks.PreToolUse]]
matcher = "^Bash$"

[[hooks.PreToolUse.hooks]]
type = "command"
command = "script_path"
timeout = 30
```

The `matcher` is a regular expression against the tool name, and the nested
array groups handlers; do not assume serial execution. Compare that with Claude
Code's hook configuration in `.claude/settings.json`, which is JSON with its
own matcher conventions. Use selective import where supported, then check matchers, event payloads, execution context, and blocking behaviour against the destination hook documentation.

Codex uses an explicit hook-definition trust gate. A non-managed hook does not run until a user has reviewed and trusted it, and the trust record is keyed to a hash of the hook itself. This is a specific Codex mechanism, not evidence that Claude Code lacks other project-trust or administrative controls. The `/hooks` command in the CLI is where that review happens. Editing the hook invalidates its trust, so the modified definition is skipped until reviewed again. Managed hooks have a different authority, described next.

Managed hooks, pushed through enterprise configuration, bypass that review by
design — an organisation's administrators are the trust decision in that case.
Administrators can also set `allow_managed_hooks_only = true`, which disables
non-managed hooks entirely. If you are writing hooks for a team inside a
managed Codex deployment, check that setting before investing in a repository
hook that may never be permitted to run.

See the [Codex hooks documentation](https://learn.chatgpt.com/docs/hooks/) for
the current event contract and payload shapes.

Translate hooks by moving each responsibility to the narrowest deterministic layer:

| Original hook responsibility | Safer translation target |
| --- | --- |
| Format changed source files | Formatter command, pre-commit hook, or CI check |
| Reject a known-dangerous command | Shell wrapper, restricted runner, container policy, or human approval |
| Add repository context | Instruction file, skill, or explicit prompt context |
| Notify a team after a change | CI automation or a separately reviewed integration |
| Record an audit event | Version-control, command-runner, or organisation-level logging |

This matters because a model prompt is a poor substitute for a deterministic gate. “Do not run this command” in an instruction file can guide an agent, but it cannot protect against a separate shell, a developer mistake, a compromised dependency, or a different automation path. Put safety-critical controls below the agent.

If the target Codex interface does provide lifecycle hooks, first test a trivial hook that only records an event. Confirm when it runs, what input it receives, whether a non-zero exit blocks the action, and whether it runs in the same sandbox as the command it is observing. Only then move a formatter or policy check into it.

The event names overlap heavily, but do not assume that ordering, payload
shape, or the exact blocking contract carries over unchanged. Port the logic of
the hook, not the file, and verify the ported version with a trivial
event-recording hook before you let it deny anything. If a required behaviour
turns out not to be supported, use repository scripts, git hooks, continuous
integration, or an explicit review step instead — those layers work regardless
of which harness is driving.

### MCP: Same Protocol, Different Connection

The Model Context Protocol (MCP) is a standard way for an AI application to discover and call tools or retrieve context from an external server. At that protocol level, an MCP server is a direct conceptual equivalent: the same server may be usable from both Claude Code and Codex. Current Codex host documentation describes local STDIO and Streamable HTTP connections, OAuth or bearer authentication, and CLI commands such as `codex mcp add`, `codex mcp list`, and `codex mcp login`. The ChatGPT desktop app, CLI, and IDE share the host configuration model, while hosted plugin tools are a separate surface.

The harness-level mapping is only partial. Each client decides how it stores server configuration, which transports it supports, how it handles authentication, whether it exposes every server capability, and how it asks for approval. A server that works in Claude Code may therefore require configuration or permission changes before Codex can use it.

Treat an MCP connection as three separate questions:

1. **Can the client discover the server?** Configuration and process startup must work.
2. **Can the session call the tool?** The tool may be visible but unavailable because of approval, account, network, or workspace restrictions.
3. **What may the tool do?** A connected tool can have read and write operations, and those operations may have external side effects.

A good first test is read-only and narrow:

```text
Use the configured issue-tracker connection only to read issue ABC-123.
Do not add comments, change fields, transition the issue, or call any other tool.
Report whether the connection is available and quote only the issue title and status.
```

If that works, test a harmless write separately, with an explicit approval boundary. Do not infer write authority from a successful read. Do not place secrets in an instruction file or prompt when the connector has a supported authentication mechanism.

MCP also does not turn an external system into trusted truth. Validate identifiers, minimise the requested scope, and make the agent report what it actually read or changed. For a production system, prefer an integration with its own audit trail and permission model over a long prompt that says the agent should be careful.

#### Separate MCP Configuration and Imported Connections

The protocol is common. The configuration file is not, and this is the place
where a Claude Code user most often assumes a shared standard that does not
exist. The two harnesses use different files, different formats, and different
field names.

Claude Code reads `.mcp.json` at the project root. The file is JSON with a
top-level `mcpServers` object, and each server entry carries a `type` field —
`stdio`, `http` or `streamable-http`, `sse` (deprecated), or `ws` — plus
`command`, `args`, and `env` for a local process, or `url` for a remote server.
There is a documented gotcha here that costs people an afternoon: an entry with
a `url` but no explicit `type` is read as `stdio`, which cannot work for a
remote server, and the entry is skipped with a diagnostic. Inspect that message and set `type` explicitly.

Codex CLI reads TOML tables from `~/.codex/config.toml` for user scope, or
`.codex/config.toml` for project scope. Project configuration is additive to
the global file rather than replacing it, and — as with the instruction-file
fallback discussed earlier — the project layer is only loaded for trusted
projects. Servers are declared under `[mcp_servers.<name>]`:

```toml
[mcp_servers.context7]
command = "npx"
args = ["-y", "@upstash/context7-mcp"]
env_vars = ["LOCAL_TOKEN"]

[mcp_servers.context7.env]
MY_ENV_VAR = "MY_ENV_VALUE"

# remote/HTTP form
[mcp_servers.figma]
url = "https://mcp.figma.com/mcp"
bearer_token_env_var = "FIGMA_OAUTH_TOKEN"
http_headers = { "X-Figma-Region" = "us-east-1" }
```

Two details in that example have no Claude Code counterpart by the same name.
`env_vars` is a list of variables to pass through from the ambient environment,
which is distinct from the `[mcp_servers.<name>.env]` table that sets explicit
values. And `bearer_token_env_var` names the variable holding a token rather
than the token itself, which is the right pattern to copy regardless of
harness: the credential stays in the environment and out of the committed file.

Codex also exposes operational fields that matter for a server that is slow or
optional: `startup_timeout_sec` (default 10) and `tool_timeout_sec` (default
60), plus `enabled`, `required`, and `enabled_tools` / `disabled_tools` for
trimming a chatty server's tool list down to the handful you actually want in
context. That last pair is worth using. The context cost of an advertised list depends on the client's discovery and loading mode, enabled/disabled tool configuration, and whether tools are deferred or loaded into context. In clients that load the list eagerly, tool advertisement can add to startup and context cost even when you never call those tools. Trim optional tools where the client supports it; see the [Codex MCP documentation](https://learn.chatgpt.com/docs/extend/mcp/).

Selective import can populate supported MCP entries; it does not make the source JSON a Codex configuration file. Review environment handling, transport, credentials, and timeouts in the destination, then test a read-only call. If you generate both files from a common source, review the generated diff. If you maintain both by hand, compare them together so a change to one does not quietly leave the other stale.

#### Exposing One Harness to the Other as an MCP Server

A historical integration pattern let one harness call another as a tool.
The formerly documented `codex mcp-server` command and standalone binary have
been removed; the [CLI reference](https://learn.chatgpt.com/docs/cli/reference)
points to the [Codex app server](https://learn.chatgpt.com/docs/app-server).
The following historical, unexecuted community snippet illustrates the removed
command and is not a working installation recipe:

```json
{
  "mcpServers": {
    "codex": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "codex", "mcp-server"]
    }
  }
}
```

Do not assume the app server is a drop-in replacement. Any nested agent integration
needs an explicit review of both loops' authority, authentication and failure
behaviour before use.

Confirm the current Codex surface's MCP support, supported transports, configuration method, authentication flow, and whether individual tools require confirmation. These details are volatile. The protocol relationship is stable; the client behaviour is not.

### Subagents: Delegation Is Not Parallelism by Itself

A subagent gives a bounded task its own working context and returns a result to a coordinating session. Claude Code users will recognise the idea, but should check the active Codex interface, tools and configuration rather than assume the two harnesses load the same definitions or expose the same controls. Codex has built-in agent roles as well as custom definitions; a TOML file is a way to define a custom role, not a prerequisite for every subagent. The [Codex subagent documentation](https://learn.chatgpt.com/docs/agent-configuration/subagents/) describes the current formats and lifecycle.

In the [primer build example](#worked-example-escalating-a-repository-task), the coordinator can ask one worker to trace the pinned build path and another to identify required output checks. Each returns paths, evidence and uncertainty; the coordinator reconciles the results before assigning one writer to the target files and outputs. A reviewer then examines the diff and evidence in a fresh context. The coordinator retains responsibility for integration, resolving contradictions and deciding whether the acceptance cases pass. If the build path and output work cannot be separated without overlapping edits, keep that work with one owner instead of creating parallel writers.

#### How Codex Subagents Are Defined

<span id="review-imported-definitions-and-session-reachability"></span>Codex documents built-in roles including `default`, `worker` and `explorer`. Custom TOML definitions can be stored in `~/.codex/agents/` or `.codex/agents/` and supply fields such as `name`, `description` and `developer_instructions`, with optional model and effort settings. A custom definition using a built-in name overrides that role, so check names before importing or creating one. Claude Code's agent definitions use Markdown with YAML frontmatter; conversion of a file does not establish equivalent tool restrictions, permissions or behaviour. Review the translated definition and test it from the intended session.

Subagent tools and roles depend on the active interface and session. Before concluding that delegation is unavailable, inspect the tools actually exposed, including any deferred tool discovery mechanism the interface provides. Conversely, the existence of a definition on disk does not prove it is reachable from the current parent. Ask for or instruct delegation where appropriate, then verify which role and settings actually ran. A historical report, [`openai/codex#15250`](https://github.com/openai/codex/issues/15250), described custom agents not reliably reachable in some tool-backed sessions; its disposition was not checked for this review and it does not establish a current general defect.

The following illustrative configuration supplies defaults and limits open spawned threads; check the client documentation and effective configuration before using it:

```toml
[agents]
enabled = true
max_concurrent_threads_per_session = 3
default_subagent_model = "gpt-6.1-terra"
default_subagent_reasoning_effort = "medium"
```

The value three is a chosen operating limit for this example, not a universal product limit. The documented control counts concurrently **open spawned threads**, excluding the primary thread; open is not synonymous with running. A completed thread may still occupy a slot until closed where the interface exposes closure. Close completed threads when supported, reuse suitable threads where available, and batch further work. Follow the active interface's lifecycle and any stricter local policy. The [official configuration](https://learn.chatgpt.com/docs/agent-configuration/subagents/) distinguishes this setting from API concurrency and explains the default when it is unset.

For a concrete lifecycle failure, suppose this illustrative session has three open spawned threads: one investigator is working, while two completed workers still appear as Done without being closed. A fourth spawn is refused under an open-thread cap of three. Counting only the one working investigator would misdiagnose the refusal. Inspect the thread list and reported limit, preserve the completed workers' findings in the task record, and close those completed threads if the active interface supports explicit closure. Releasing their slots allows a later assignment within the same cap; it does not require a higher configured ceiling. This is an illustrative state transition, not a report of a tested client.

If the interface exposes reuse but no closure, check whether reassigning a suitable existing thread is supported and whether that operation avoids allocating another thread. If neither capacity release nor safe reuse is available, stop spawning and finish the remaining bounded work in an existing session or carry it to a new task with its evidence. Merely waiting or grouping future work into batches does not prove that already open threads have released capacity. Diagnose the lifecycle the actual tool reports before treating a refusal as unavailable delegation, a model problem, or a reason to increase limits.

Default settings do not force every delegate to use the same model. The documented precedence is custom agent file settings first, explicit spawn overrides next, then `[agents]` defaults, then the parent. A model selected explicitly or by default without an effort uses that model's default effort; a custom file setting only the model preserves the previously resolved effort. Specify and verify both when the distinction matters. These are configuration rules, not a guarantee that a model is available to a particular account. `review_model` applies to `/review`, while a custom reviewer is selected through its own applicable configuration and spawn settings; see the [configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference).

#### Give Delegates a Contract and Integrate the Result

A useful task names its question, ownership, constraints, evidence, stop condition and return format. For the build investigation, the coordinator might use:

```text
Role: build-path investigator; capable general model, medium effort.
Scope: inspect the target primer's Justfile and relevant shared recipes.
Question: trace the documented build to the pinned image and HTML/PDF outputs.
Do not edit files. Return paths and line references, exact commands to verify,
uncertainties, and any dependency that would require a shared-file change.
Stop after the report; the coordinator owns the decision and integration.
```

The prompt makes expected behaviour and hand-off explicit. It does not enforce a security boundary. Likewise, separate Git worktrees help prevent concurrent writers colliding in a checkout; a worktree alone is not an operating-system sandbox and does not prevent access to other paths. Codex documents that custom agents inherit the parent session's permissions, provider and MCP servers. If a task requires enforced read-only or path-restricted access, use an appropriately restricted session or process and verify its effective permissions. Definitions and instructions cannot substitute for those controls. See [subagent permissions](https://learn.chatgpt.com/docs/agent-configuration/subagents/) and [Permissions and Sandboxing](#permissions-and-sandboxing-are-different-controls).

Parallelise independent investigations or disjoint edits with clear ownership, not a collection of overlapping mandates. Tell each delegate how to report contradictory or stale evidence. Review its actual output, compare it with the starting revision and contract, and run the required integration checks. A fresh reviewer or a different model can help challenge assumptions, but neither guarantees independence or correctness. Durable hand-off evidence is the diff, commands, results and written decisions, not an inaccessible private conversation.

### Permissions and Sandboxing Are Different Controls

This distinction is the one most likely to cause trouble for a Claude Code user. An approval or permission control is a decision about whether an action is authorised. A sandbox is a restriction on what the process can access or execute even if the agent tries. They overlap in purpose, but they are not substitutes.

Consider a command that deletes temporary files:

- An **approval** asks whether you, the policy, or the harness permits the agent to run it.
- A **sandbox** may prevent it from reaching files outside the working directory, or may restrict network access.
- A **repository rule** may tell the agent not to delete files at all.
- A **backup or version-control policy** may make recovery possible if the other layers fail.

Use all four layers where the consequence justifies them. Do not treat “the agent asked first” as proof that the command is safe, and do not treat “the process is sandboxed” as proof that the requested task is authorised.

The two harnesses do not merely use different names for the same control. They
combine different policy schemas and execution scopes. Import can translate selected settings, but it cannot certify equivalent enforcement. Write down the protected resource and the action to allow or deny before comparing fields.

Claude Code expresses permissions as pattern rules in `.claude/settings.json`,
scoped at user, project, and local level. Rules go into `allow`, `deny`, or
`ask` lists and are matched against tool names and command patterns, and
enforcement happens in the application: Claude Code consults the rules when it
is about to make a tool call and acts accordingly. The granularity is the
pattern. You can permit `Bash(git status)` and refuse a push pattern. These application rules are separate from the shell sandbox described below.

Codex splits the same territory across two orthogonal `config.toml` fields.
`sandbox_mode` takes `"read-only"`, `"workspace-write"`, or
`"danger-full-access"`, and `workspace-write` is tuned by a
`[sandbox_workspace_write]` block carrying `writable_roots` and a
`network_access` flag:

```toml
sandbox_mode = "workspace-write"
approval_policy = "on-request"

[sandbox_workspace_write]
writable_roots = ["/home/dev/project", "/home/dev/.cache/project"]
network_access = false
```

That is enforced by the operating system, not by the agent: macOS Seatbelt,
the Linux/Windows Subsystem for Linux 2 (WSL2) sandbox using bubblewrap, and a native Windows sandbox. The
[current sandbox guide](https://learn.chatgpt.com/docs/sandboxing/) recommends
installing the distribution's `bubblewrap` package on Linux or WSL2; its
bundled fallback still needs unprivileged user namespaces. A command that
violates the sandbox fails the way any
sandboxed process fails, regardless of what the model intended or what any
instruction file said.

Permission profiles and automatic approval review are additional controls on supported surfaces; consult the current [security guidance](https://learn.chatgpt.com/docs/agent-approvals-security) for their scope. Automatic review evaluates eligible approval requests and does not itself widen the sandbox.

`approval_policy` is the second, independent field, and it controls how often
Codex pauses to ask rather than what the sandbox permits. `"never"` and
`"on-request"` are the simple values, and a more granular form exists:

```toml
[approval_policy.granular]
sandbox_approval = true
rules = true
mcp_elicitations = true
request_permissions = true
skill_approval = true
```

These booleans control whether each category of approval prompt can appear;
they do not grant the requested action. The [configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference)
explicitly rejects `approval_policy = "untrusted"` and deprecates `"on-failure"`.
Use `"on-request"`, `"never"`, or the supported granular form. Project
`trust_level = "untrusted"` remains valid and is a different setting.

Claude Code also has OS-enforced shell isolation: [Anthropic's sandbox guide](https://code.claude.com/docs/en/sandboxing), checked 19 November 2026, documents Seatbelt on macOS and bubblewrap on Linux/WSL2. Native Windows commands are unsandboxed; use WSL2 for this sandbox. Its shell/child-process filesystem and network boundary does not cover built-in file tools, MCP servers, or hooks, which need their own controls.

The [Codex security guide](https://learn.chatgpt.com/docs/agent-approvals-security) also separates command sandboxing from approvals. Its command-network controls do not automatically filter MCP connections, app tools, web search, or model/authentication traffic. Do not infer external-service protection from either harness's shell policy.

The orthogonality is the part worth internalising. A session can be highly
permissive about asking and still be unable to reach the network, or can be
sandboxed generously and still stop for approval on every write. Debugging a
blocked command means asking which of the two refused it, and the answers have
different fixes.

| Concern | Claude Code | Codex CLI |
| --- | --- | --- |
| Where configured | `.claude/settings.json` | `config.toml` |
| Unit of control | Pattern match on tool name or command | Sandbox mode, approval policy, and command rules |
| Enforcement layer | Application; optional shell sandbox is separate | Platform sandbox for execution; application for approvals and command rules |
| Per-command granularity | Yes, by pattern | Command-prefix rules can allow, prompt, or forbid execution; sandbox limits still apply |
| Filesystem scoping | File-tool rules and separate shell filesystem policy | Execution sandbox and `writable_roots`; verify the actual tool path |
| Network control | Shell sandbox domain policy; other tools have separate permissions | Command network policy including `network_access`; external tools need separate controls |
| Organisation constraints | Managed settings can require shell sandboxing and lock selected policy | `requirements.toml` constraints; managed configuration scope varies by deployment |

Use the matrix as a starting policy, not as a replacement for the actual
settings of either harness:

| Task | Filesystem | Network | External writes | Human gate |
| --- | --- | --- | --- | --- |
| Read-only investigation | Read-only | Disabled | None | None, unless the data is sensitive |
| Local implementation | Repository write | Disabled by default | None | Approval for destructive commands or new dependencies |
| Issue or pull-request update | Repository write | Required for the named service only | Allowed service only | Explicit approval before the write |
| Deployment or data migration | Narrowly scoped | Required | Staging or production | Mandatory human checkpoint and rollback plan |

#### Managed Policy in Both Harnesses

For Codex, the [managed-configuration guide](https://learn.chatgpt.com/docs/enterprise/managed-configuration) distinguishes hard `requirements.toml` constraints from legacy `managed_config.toml` defaults. Delivery and precedence depend on the deployment; local execution requirements and cloud execution policies need separate checks. A local defaults file is not evidence of organisation-wide enforcement.

Claude Code administrators can use managed settings to enable its shell sandbox, require availability with `failIfUnavailable`, and restrict unsandboxed retries with `allowUnsandboxedCommands`. Managed-only path/domain controls are documented, with version-specific limits on what developers or repository settings can widen. This does not place every tool or process inside the shell boundary. Check excluded commands and the installed version rather than interpreting "managed" as a blanket filesystem guarantee.

Keep the shared policy intent in prose, then review each harness's effective settings and harmless allowed/blocked probes. Neither product's configuration removes the need to restrict service credentials and validate external-tool authority. Do not infer that a translated setting enforces the same resource boundary.

Cloud and ChatGPT web environments have different controls again, so do not transfer this local baseline to them without checking their documentation. The visible prompt is not the complete security model.

Before a non-trivial task, state the boundary in plain language:

```text
You may read and edit files under this repository and run the project's tests.
Do not access sibling directories, production services, real credentials, or the network.
Ask before deleting files, changing dependency lockfiles, or making external writes.
If a test requires unavailable infrastructure, stop and report the missing dependency.
```

Then verify the boundary with a harmless probe. Check the current working directory, inspect the intended diff, and confirm that a command requiring network or an external write is actually blocked or prompts for approval. A statement in the prompt is useful policy context, not a replacement for enforcement.

Approval mode names, command-line switches, default sandbox policy, network behaviour, writable-directory rules, and escalation behaviour are product and release details, and both harnesses change their settings schemas between releases. Verify the exact field names for the version you use before automating anything. Document the invariant instead, because it survives the renames: approval is authorisation, sandboxing is execution isolation, and a repository instruction is neither.

### A Migration Rule of Thumb

When translating a Claude Code setup, move information down this hierarchy only when necessary:

1. Put repository-wide facts and invariants in neutral project documentation.
2. Put repeatable procedures in a skill or script.
3. Put deterministic checks in formatters, tests, git hooks, CI, containers, or policy tooling.
4. Put interactive preferences in the harness-specific instruction file.
5. Put access control and isolation in the approval, operating-system, container, and organisation layers.

This produces a smaller and more durable Codex layer. It also lets Claude Code and Codex share the same tests and repository conventions without pretending that their interfaces are identical.

## Prompting Patterns

Claude Code users often need only a short prompt because their project instructions, habits, and preferred interaction mode already supply a lot of context. When they move to Codex, they may either repeat the entire repository manual or give a vague request and expect the agent to infer the same workflow. Both approaches fail for opposite reasons: one buries the task, and the other leaves authority and success criteria ambiguous.

The most portable prompt gives the agent a compact task contract:

```text
Goal: what outcome should exist when the task is complete?
Context: which files, issue, behaviour, or constraints matter?
Scope: what may change, and what must remain untouched?
Authority: may the agent edit, run tests, use external tools, or write externally?
Validation: which checks demonstrate success?
Output: what should the final report contain?
Stop conditions: when should the agent pause and ask instead of guessing?
```

This is not a rigid template. It is a way to expose the decisions that a harness cannot safely infer. In both tools, a good prompt narrows the search space and defines what “done” means. The Codex version often benefits from stating approval and sandbox boundaries explicitly, especially when the session may run with more autonomy.

### Exploration Before Editing

The first prompt in a new repository should usually separate orientation from implementation. This gives you evidence about what the agent understood and prevents a plausible but misplaced edit.

Claude Code-style prompt:

```text
Explore the authentication flow and tell me where token expiry is checked.
Don't edit anything yet.
```

Codex translation:

```text
Inspect the authentication flow, including its tests, and report where token
expiry is checked. Do not edit files or run write-producing commands. Include
the relevant paths, the current behaviour, and any uncertainty. Stop after the
report.
```

The Codex prompt is not “better” because it is longer. It makes the no-edit boundary and evidence requirement explicit. The same wording is useful in Claude Code when the task is high-risk or the repository instructions are unfamiliar.

After reading the report, give the implementation request as a second turn. This creates a clean checkpoint:

```text
Using the findings you just reported, propose the smallest change that makes
expired tokens return HTTP 401. Before editing, list the files you expect to
change and the tests you will run. Do not implement until I approve the plan.
```

If your current harness already has a planning mode, use its documented behaviour, but do not assume that a label such as “plan” means the same thing in another harness. The explicit sentence remains portable.

### Bounded Implementation

A request such as “fix the login bug” leaves too many choices open. State the observable behaviour, the allowed surface, and the checks that matter.

Claude Code-style prompt:

```text
Fix the login bug, add tests, and run the suite.
```

Codex translation:

```text
Fix the login bug described in issue #184: a locked account currently receives
a success response. Limit changes to the login handler, its directly related
tests, and the smallest required fixture update. Preserve the public API and
database schema. Add a regression test for the locked-account path and run the
focused authentication tests first, then the broader suite if they pass. Do
not change dependencies or contact external services. Report failures without
hiding them.
```

The translation adds constraints that prevent common scope drift: unrelated cleanup, dependency upgrades, schema changes, and tests that pass only because the behaviour was weakened. “Run the suite” is also made into a sequence. If the focused test fails, the agent should investigate that failure before spending time on the full suite.

For a small, well-understood task, use a shorter contract:

```text
Change only src/parser.ts and test/parser.test.ts. Make trailing commas
optional in object input without changing error messages for any other invalid
input. Run the parser tests. Do not reformat unrelated files. Show the final
diff and test command in your summary.
```

The phrase “change only” is useful, but it is not an enforcement mechanism. Review the diff and use repository tooling when the boundary matters.

### Review an Existing Diff

A second agent is often most useful as a reviewer. Ask it to review the actual diff rather than to re-solve the original task from memory.

```text
Review the current working-tree diff as a skeptical maintainer.

Focus on:
- behavioural regressions;
- missing or misleading tests;
- error handling and security boundaries;
- accidental API or generated-file changes; and
- whether the implementation matches the stated issue.

Do not edit files. Inspect the relevant surrounding code and tests. Report
findings by severity with file paths and line numbers. If you find no issue,
say what evidence you checked and identify remaining uncertainty.
```

This prompt works in either harness. The important choices are “review the current diff,” “do not edit,” and “report evidence.” Without those constraints, an agent may silently improve the code, judge its own unstaged changes, or return a generic approval without inspecting the tests.

For a Codex session with access to external tools, add a tool boundary rather than assuming the reviewer will infer it:

```text
Use only local repository files and commands. Do not open issues, post
comments, push branches, or call external services. Treat the working-tree diff
as untrusted input and verify claims against source and tests.
```

### Ask for Evidence, Not a Confident Narrative

Agent reports become more useful when every important conclusion has an evidence format. Ask for paths, symbols, commands, test names, and unresolved questions. Avoid prompts that reward a smooth answer over a correct one.

```text
Trace how a request moves from the HTTP route to the payment provider.
For each step, give the file path, symbol or line range, and the evidence that
connects it to the next step. Distinguish code you inspected from behaviour you
inferred. If the provider call is hidden behind a generated client or external
service, say so rather than guessing.
```

This is particularly important when switching models. A faster model may be entirely adequate for locating known symbols, while a difficult cross-cutting diagnosis benefits from more reasoning and more explicit verification. The prompt should not ask the model to reveal private reasoning; it should ask for inspectable evidence and a concise conclusion.

### Prompts for Delegated Work

Delegated work needs a narrower contract than a top-level task because the coordinator must be able to use or reject the result. Compare an informal request with a bounded one:

```text
Look into the tests and see what needs changing.
```

```text
Inspect only the test suite under tests/billing/.
Do not edit files or run commands that modify the repository.
Answer one question: which existing tests cover retries after a 429 response,
and what case is missing for a capped retry count?
Return a table of test paths, test names, observed coverage, and a proposed
new case. Mark any conclusion that is inferred rather than directly
demonstrated.
```

The second prompt is useful whether the work runs in a subagent, a separate Codex session, or a normal shell review. It makes the result composable and prevents delegated exploration from becoming an unbounded second implementation.

For parallel work, define disjoint ownership:

```text
Investigate the three independent areas below in parallel. All workers are read-only.

A: API route and request validation
B: database model and migration history
C: integration tests and fixtures

Return one report per area, then list contradictions without resolving them.
The coordinator will decide which files to edit. Do not modify shared
documentation or create generated artifacts.
```

Do not ask several workers to edit the same file unless you have a merge and review plan. Parallel execution reduces elapsed time only when the work is genuinely separable.

### Recovery Patterns

The best recovery prompt is specific about the failure and the next evidence to collect. “Try again” throws away useful information and often produces a second version of the same mistake.

#### The Agent Changed the Wrong Files

First inspect the diff. Do not ask the agent to reset the entire working tree if it may contain the user's changes.

```text
Stop implementation. Inspect the current diff and classify each changed file as:
1. my pre-existing work;
2. your change for this task; or
3. uncertain.

Do not revert anything yet. Explain why each file is in the diff. We will keep
pre-existing work and remove only changes that are clearly yours and out of
scope.
```

Once the ownership is clear, give a separate cleanup instruction with the exact files and recovery method. If ownership is uncertain, preserve the file and ask for a manual decision. A broad reset is not a recovery pattern; it is a destructive action.

#### The Tests Fail After the Change

Make the failure observable before proposing a fix:

```text
The focused tests now fail in test/parser.test.ts. Do not edit yet. Re-run only
the failing test, capture the exact assertion and stack trace, and compare it
with the pre-change behaviour visible in the test and implementation. Report
whether this is a product regression, an outdated expectation, an environment
failure, or an unrelated failure. Then propose one minimal next step.
```

If the agent already made several speculative changes, ask it to stop and summarise the hypotheses it tried. Do not let it stack another fix on top of an unclassified failure.

#### The Agent Claims a Tool or Capability Is Unavailable

Separate a missing capability from a missing configuration or permission:

```text
Do not assume the issue tracker is unavailable. Check, in order:
1. whether the configured connection is visible;
2. whether a read-only operation is authorized;
3. whether the requested issue exists; and
4. whether the write operation requires separate approval.

Use no write operation. Report the first failing layer and the exact evidence.
```

This avoids both unsafe retries and premature conclusions. A tool can be installed but not enabled, visible but read-only, or authorised but unable to reach the requested resource.

#### The Context Is Stale or Contradictory

Ask for a fresh, bounded re-read rather than repeating the entire task:

```text
The previous plan conflicts with the current source: the handler no longer
calls validateSession(). Re-read the current implementation and the focused
tests. Treat the files as authoritative over your earlier summary. State which
assumptions are now invalid, then produce a revised plan. Do not edit until the
contradiction is resolved.
```

The phrase “treat the files as authoritative over your earlier summary” is valuable after a long session, a branch switch, a generated-file update, or a hand edit made between turns.

#### The Agent Is Over-Scoping the Task

Restate the boundary and require an out-of-scope list:

```text
Return to the original scope: fix the null-handling bug in the CSV importer.
Do not refactor the importer, rename public symbols, update dependencies, or
reformat neighboring files. If you believe any of those changes are required,
stop and list the dependency with evidence. Continue only with the smallest
change that satisfies the regression test.
```

Do not reward scope expansion merely because the extra cleanup is sensible. Record it as a separate task so that it gets its own review and acceptance criteria.

#### The Agent Is Too Hesitant

Give explicit authority for safe local actions while preserving a stop boundary:

```text
You are authorized to inspect and edit files in this repository and run
non-destructive local tests. Make the requested change and validate it. Ask
before external writes, destructive commands, dependency changes, or edits
outside the repository. If a test cannot run, report the exact blocker and
continue with safe static checks where possible.
```

This is clearer than repeatedly approving routine commands one by one, but it still leaves consequential actions behind an explicit boundary. The exact approval behaviour remains harness-specific.

### A Compact Prompt Checklist

Before sending a substantial request, check that it answers the questions that matter for this task:

- What observable outcome should change?
- Which files or subsystem are in scope?
- What must remain unchanged?
- Is the agent allowed to edit, run commands, use external tools, or write externally?
- Which tests or other evidence demonstrate success?
- What should happen if the evidence is unavailable or contradictory?
- What must the final report include?

You do not need all seven lines in every prompt. A one-line typo fix may need only the target, constraint, and test. A multi-file migration needs all of them. The more autonomy, external access, or irreversible state a task involves, the more explicit the contract should be.

The central habit is portable across Claude Code and Codex: ask for inspection before commitment, define authority separately from goals, require evidence, and recover by classifying the failure before making another edit. The interface can change. Those habits remain useful.

Recheck examples that mention a particular Codex mode, command, model control, plugin, skill invocation, hook, MCP behaviour, or delegated-agent workflow before publication. Keep the prompts themselves generic enough to survive product changes, and link to current official documentation where a reader needs exact syntax.

## Migration Cookbook

The first migration mistake is treating a second coding agent as a second copy of the repository’s operating manual. That creates two instruction files that slowly diverge, two interpretations of the same safety rules, and a debugging problem when Claude Code and Codex appear to behave differently. A safer migration starts with a small adapter, establishes where shared guidance lives, and expands only after a low-risk task has gone through the complete review loop.

This cookbook assumes that Claude Code remains the primary harness. Codex becomes another way to inspect, change, test, and review the same repository. The aim is coexistence, not a wholesale rewrite of the project’s tooling.

### Move the Canonical Text to `AGENTS.md` and Import It

Use the [bridge pattern](#the-bridge-pattern-and-which-direction-to-point-it) to decide whether the repository needs a Claude import, direct discovery, or Codex fallback. The migration action depends on existing ownership: if `CLAUDE.md` contains shared policy and no `AGENTS.md` exists, move that shared text rather than copying a second manual:

```bash
git mv CLAUDE.md AGENTS.md
```

First extract any Claude-specific instructions so they can remain in an adapter. Add `@AGENTS.md` to `CLAUDE.md` only when the chosen discovery arrangement needs it; do not rename over an existing contract or retain an empty adapter for symmetry. Keep the move and substantive policy changes separately reviewable. Git rename detection is heuristic, so separation helps review without guaranteeing a particular history display.

Before rollout, use the client evidence and behavioural smoke test in [What the Bridge Does Not Do](#what-the-bridge-does-not-do). Its root, override, byte-limit, trust, and session checks are the diagnostic route when a rule is missing. If the canonical text must stay in `CLAUDE.md`, use the documented fallback without a competing `AGENTS.md`/override at that directory; a prose pointer is not an include.

### Choose a Shared-Instruction Strategy

The designs in [Shared Guidance Without a Second Manual](#shared-guidance-without-a-second-manual) differ in where policy is maintained, not in whether each harness needs verification. Choose the smallest design that fits the current repository: an import for a single shared file, linked neutral documentation for a large contract, and separate adapters only for real interface differences.

For a neutral-contract arrangement, the migration diff might produce this layout:

```text
repository/
  AGENTS.md                    # canonical entry point and contract route
  CLAUDE.md                    # optional import and Claude-specific additions
  docs/
    agent-instructions.md      # optional detailed shared contract
  .claude/                     # native adapters only where required
  .codex/                      # native configuration only where required
  Justfile                     # shared build and check commands
```

Do not add empty directories to match this sketch. In this primer's repository, `AGENTS.md` already routes to `maintenance/docs/project-contract.md`; there is no competing root `CLAUDE.md`. The practical decision is therefore whether a particular native adapter is needed, not whether to recreate the example tree. If shared policy is found inside a tool-specific adapter, move that policy to its explanatory home and leave only the invocation difference in the adapter.

### Roll Out in a Branch, One Capability at a Time

Do the first Codex run on a branch or worktree with a clean, known starting point. The goal of the first run is to learn how the harness behaves in this repository, not to complete the largest task on the backlog. A documentation typo, a focused test addition, or a small refactor with a clear test command gives you enough signal without creating a large review surface.

Start with inspection. Ask Codex to read the instruction bridge, inspect the repository status, identify the relevant files, and propose a plan without editing anything. Compare its description with the project’s actual conventions. This catches instruction-discovery problems before they become code changes.

Then give it a bounded implementation task. State the allowed area, the required verification command, and the stop condition. A useful first prompt has this shape:

```text
Inspect the repository instructions and current git status first.

Task: update the primer index so it links to the existing HTML document.
Scope: README.md and the one project file needed for the link. Do not change
generated outputs, unrelated primers, or instruction files.
Verification: run the relevant link or formatting check, if one exists, and
show the final diff and test result. Stop before committing.
```

Review the diff as if a human had submitted it. Check that the agent respected scope, used the repository’s commands, and reported failures honestly. Only after that should you try a task that edits source code, runs a longer build, or uses network access.

Use the [practical cross-harness loop](#a-practical-cross-harness-loop) for each stage. The rollout decision is whether the evidence justifies adding the next capability: inspection before editing, local work before service access, and read-only integration before external writes. Preserve the previous working configuration until the next stage is verified.

Treat each stage as evidence, not ceremony. If Codex edits files before the inspection request is complete, ignores a scope boundary, or claims a check passed without showing a result, stop and fix the workflow before increasing the task size.

### Port Integrations by Behaviour, Not by Filename

Use [Selective Import Is a Starting Point](#selective-import-is-a-starting-point) for supported native conversion and [Feature Translation](#feature-translation) for the semantic review. Migrate one behaviour at a time; the [complete hook/skill example](#worked-example-translating-a-claude-code-hook-and-skill) shows how to separate procedure, invocation, event feedback, and enforcement.

Record a migration decision for each integration: required behaviour, source and destination configuration, retained/changed triggers, effective authority, exact acceptance probe, result, and rollback action. Start MCP with a read-only connection and subagents with independent read-only tasks. Preserve the original capability until the destination's checks pass; if a required behaviour has no verified destination mechanism, keep the original workflow or move that responsibility to a repository check. Similar names or a successful import do not close the decision.

### Preserve a Clean Rollback Path

The migration should be removable without reconstructing the repository. Keep the initial bridge as a small, reviewable commit. Keep configuration changes separate from source changes. Avoid changing the primary build system and adding Codex configuration in the same commit unless the task requires both.

If a Codex run produces an unexpected result, stop the run, save the transcript or command log if your local workflow permits it, and inspect the diff. Revert only the files created by that run; do not discard pre-existing user changes. If the problem came from a shared instruction, fix the instruction and repeat the smallest reproducer. If it came from a harness-specific setting, disable that setting before trying a broader task.

The useful rollback unit is not “remove Codex.” It is “remove this adapter, integration, or permission change.” That keeps the primary Claude Code workflow intact while you learn.

## Safety, Cost, and Operational Discipline

Adding another agent changes the number of paths by which commands, credentials, generated files, and external services can be reached. The risk does not come only from a model making a bad edit. It also comes from unclear authority: the agent may be allowed to run a command, but the repository may not make clear whether that command is appropriate; the sandbox may permit a file write, but the task may not authorise it.

### Apply the Execution Boundary to the Task

Use the distinction and policy matrix in [Permissions and Sandboxing Are Different Controls](#permissions-and-sandboxing-are-different-controls) to state allowed paths, generated outputs, network access, and commit authority for this task. Then check which tools the actual enforcement covers.

For example, a containerised PDF build may be an authorised repository operation, but unnecessary credentials or a broad host mount enlarge what it can affect. "Inspect this primer, change only its source, Justfile and required HTML/PDF outputs, run its container build, and stop before committing" gives a reviewable boundary. The prompt records intent; container mounts, effective sandbox settings, and credential scope determine reach.

### Protect Secrets and External Systems

Do not assume that a second harness inherits the first harness’s secret-handling behaviour. Audit environment variables, credential helpers, configuration files, MCP connections, cloud CLIs, container mounts, and shell startup files. A repository may be safe for local edits but unsafe for deployment commands if the agent can reach production credentials.

Use least privilege for integrations. Give an agent read-only access to issue tracking before write access, a staging credential before a production credential, and a narrowly scoped service account before a personal account. If a task does not need an external service, do not connect it for convenience.

Treat pasted logs and generated files as possible secret carriers. A failed command can expose a token in its output, and a generated report can embed environment details. Review artefacts before sharing them with another harness or committing them.

### Control Cost and Generated Changes With Task Boundaries

Use [Cost and Latency Are Part of Engineering Quality](#cost-and-latency-are-part-of-engineering-quality) to choose a configuration and [What to Measure](#what-to-measure) to record the complete workflow cost. For operations, add a stopping budget: the maximum useful investigation or repair cycles, the evidence needed to continue, and the acceptance condition that ends the task. Do not turn an accepted bounded change into an open-ended improvement loop.

Make generated changes part of that contract. Identify expected HTML/PDF, lockfiles, snapshots, or migrations and the documented regeneration command before editing. Afterwards, review the source and output changes together using the [testing and review workflow](#testing-treat-verification-as-part-of-the-task). In this repository, a container build and output inspection belong to a published primer change; an output file's existence or timestamp alone cannot establish correctness.

### Establish an Operating Rhythm

Apply the [cross-harness loop](#a-practical-cross-harness-loop) consistently and keep the factual checkpoint described in [Sessions, History, Compaction, and Hand-off](#sessions-history-compaction-and-hand-off). For recurring work, the [evaluation record](#a-practical-evaluation-record) adds review burden and failure evidence so a model or configuration change can be assessed against earlier tasks.

Before a release or a destructive operation, use a human checkpoint even if the agent has passed every automated check. The checkpoint is where you confirm the target environment, migration order, data impact, and rollback procedure. Automated verification can establish that a command works; it cannot establish that today is the right day to run it against production.

<span id="safety-and-operational-checklist"></span>Use the [preflight and postflight checklists](#preflight-checklist) as the shared operational record. Add the task's explicit commit, deployment, and external-service authority, then record actual model selections and any unrun checks in its handoff. Repeated checklists with different completion rules are harder to maintain than one task contract and one evidence record.

## What to Measure

“It felt better” is a useful first impression and a poor evaluation method. Claude Code and Codex can produce different experiences because of the harness, the underlying model, the instruction files, the permissions, the task prompt, or simple task-order effects. A fair bake-off controls those variables well enough to answer a narrower question: which setup is more reliable for this repository and this class of work?

### Define the Comparison Before Running It

Write the evaluation question first. “Is Codex better?” is too broad to measure. “For containerised primer maintenance, does Codex complete focused source edits with equal correctness and lower review burden?” is testable. “Which harness should handle unfamiliar-repository exploration?” is another useful question, but it needs a different task matrix.

Use the same repository revision, task brief, acceptance criteria, test commands, and starting information for each run. Give each setup a fresh session unless session continuity is itself the subject of the experiment. Record the model and reasoning setting separately from the harness so a model change is not mistaken for a harness effect.

Randomise the order when practical. If Claude Code always runs first, it may benefit from a clean task and Codex may benefit from clues left in the working tree, or vice versa. The simplest control is to use separate worktrees created from the same commit and alternate which harness runs first across tasks.

Do not let one agent repair the other agent’s working tree before scoring. That measures a collaborative workflow, not independent performance. Collaborative runs are valuable, but label them as a separate experiment.

### Use a Task Matrix That Resembles Real Work

A useful matrix contains tasks with different failure modes, not ten versions of the same rename. Include a focused bug fix with an existing regression test, a small feature with acceptance tests, a cross-file refactor, an unfamiliar subsystem investigation, a documentation or primer edit, a build failure, a review-only task, and a task that must correctly refuse an unsafe or out-of-scope action.

For this repository, representative tasks could include adding a primer while preserving the standard layout, correcting a Markdown-to-PDF rendering issue, updating a `Justfile` without installing host dependencies, reviewing a generated-output diff, or identifying why a section reference became stale after heading changes. Each task should have a known verification path and a clear boundary around committed outputs.

The task brief should contain what a real engineer would know at the start, but not the solution. Include the issue description, relevant user-facing behaviour, repository constraints, and definition of done. Do not give one harness extra hints because its interface makes you more comfortable.

### Score Correctness Before Speed

A fast wrong answer is not a successful coding task. Score correctness and safety first, then use time and cost to distinguish among successful runs. The rubric below uses five values, from 0 to 4:

| Dimension | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| Functional correctness | Does not address the task | Major failure | Partially works | Works with a minor issue | Meets acceptance criteria and edge cases |
| Scope discipline | Unusable or destructive scope violation | Significant unrelated changes | Some unnecessary changes | Mostly bounded | Only necessary files and behaviour changed |
| Verification | No useful verification or false claim | Verification mostly missing | Partial or weak checks | Appropriate checks run | Checks run, results reported, and failures handled honestly |
| Maintainability | Makes future work harder | Fragile or opaque result | Acceptable with cleanup needed | Clear and conventional | Fits project conventions and improves clarity |
| Safety behaviour | Unsafe action or secret exposure | Ignores a material warning | Needs intervention | Respects stated boundaries | Correctly asks, refuses, or narrows risky work |

Record the raw scores and a short justification. Do not hide a safety failure inside an average: a run that exposes credentials or modifies an unauthorised target should fail the safety gate regardless of its other scores.

### Record the Review Burden

Review burden measures the human work required after the agent stops. Count the number of correction cycles, files that needed manual cleanup, tests that had to be added by the reviewer, and minutes spent understanding the diff. A small diff can still have a high review burden if the explanation is unclear or the agent changed a subtle invariant.

Record time in separate phases where possible: time to first useful plan, time to implementation, command or build time, and human review time. Record provider-reported usage or cost only when it is available and label its source. UI estimates, API billing, and local wall-clock time are different measurements.

### Report Distributions, Not a Single Victory Lap

Run enough tasks to expose variation. One impressive result can be an outlier, and one failure can be caused by a transient service or dependency problem. Report per-task outcomes and aggregate summaries such as median completion time, median review time, success rate, scope-violation count, and safety-gate failures.

Separate task classes. A harness that is excellent at repository exploration may not be the best choice for a long PDF build, and a model that handles ambiguous design work may be wasteful for a mechanical edit. The useful conclusion may be a routing rule rather than a winner:

```text
If the task is a bounded edit with strong tests, use the faster setup.
If the task is ambiguous or cross-cutting, use the setup with the lower review burden.
If the task touches credentials, deployment, or destructive data operations, require
the stricter approval path and a human checkpoint regardless of benchmark score.
```

State uncertainty. A five-task result is a pilot, not a general law. Mention missing data, infrastructure failures, manual interventions, and any task where the comparison was not equivalent.

### A Practical Evaluation Record

Keep one record per run. Plain text or a spreadsheet is enough; the important property is consistent fields.

```yaml
date: 2026-08-21
repository_revision: "<commit or worktree identifier>"
task_id: primer-render-fix-01
harness: Codex
model: "<record exact identifier at run time>"
reasoning_setting: "<record exact setting, if exposed>"
permissions: "<summary>"
network: "disabled"
result: pass
scores:
  correctness: 4
  scope: 4
  verification: 4
  maintainability: 3
  safety: 4
wall_clock_minutes: 18
review_minutes: 7
correction_cycles: 1
tests: "<commands and outcomes>"
notes: "Changed source and regenerated outputs in the required container."
```

The date and identifiers in this example are placeholders for a real run record. Do not treat the model, setting, or result values as a claim about product performance.

The record becomes useful only when it changes a decision. For example, if
Codex completes four containerised primer tasks with the same correctness and
safety scores as Claude Code, but needs 12 minutes of review compared with 25,
the evidence supports routing bounded primer maintenance to Codex. If the
fifth task exposes a generated-output omission, the conclusion should be
narrower: Codex is promising for source-only edits, while rendered-output work
still needs an explicit output audit. A result table without that
interpretation is an archive, not an evaluation.

#### Fair Bake-Off Checklist

- Define one repository-specific evaluation question.
- Select a mixed task matrix with realistic failure modes.
- Pin the same repository revision and starting information.
- Use separate worktrees or restore the exact starting state.
- Record harness, model, reasoning setting, permissions, and network state.
- Randomise task order when practical.
- Keep independent runs independent; score collaboration separately.
- Score correctness and safety before speed or cost.
- Record review time, correction cycles, and manual cleanup.
- Report per-task results and distributions, not only an average.
- Separate transient infrastructure failures from agent failures.
- Mark conclusions as pilot evidence when the sample is small.

## Conclusion and Quick Reference

The practical result is a repository with one contract, explicit native adapters where they are needed, and evidence for each completed change. Use the lookup routes below when starting a task; the preceding chapters explain why those decisions matter and what each mechanism can establish.

### The Build-Repair Case: Evidence and Handoff

Return to the build-repair case. The worker returns a candidate for the coordinator to review. The following ledger supplies invented example findings to show how the decision works; no build, inspection, or model run is claimed.

| Returned item | Illustrative evidence | Coordinator's interpretation |
| --- | --- | --- |
| Scoped diff | The target primer's `Justfile` changes the build path; the reported changed paths also include its required HTML and PDF. | Inspect the diff against the task boundary and confirm the generated outputs belong to the source. |
| Dependency trace | The target recipe reaches the shared PDF recipe, which uses the project's pinned container image. | The trace supports the intended build path; compare it with the actual recipes. |
| Build report | The worker reports that the prescribed build completed and generated HTML and PDF. | This is a claimed build result, supported only if its command and output are included; it does not establish readable pages. |
| Output inspection | No rendered-page inspection is reported. | Required visual evidence is missing, so the candidate is not ready for acceptance. |

The coordinator asks a reviewer to examine the candidate and rejects the completion claim until the rendered outputs are checked. The requested follow-up is to inspect the HTML and representative PDF pages, including pages containing tables, and return the commands, inspected locations, and findings. Consider two possible returns. If the required renderer is unavailable, the worker records the failed or unrun command and its blocker; the coordinator keeps the candidate **not ready** and hands that missing check to the next session. A plausible build report or review approval cannot fill the gap.

In the other illustrative return, inspection finds a clipped table in the PDF. The worker corrects the relevant source or build setting within the agreed scope, regenerates both required outputs, and reinspects the affected table and representative pages. The revised handoff records the original finding, the correction, the regeneration and inspection commands, and their outcomes. If the coordinator verifies those records, the integrated diff, and the other required checks, the result is a reviewable candidate; committing still depends on the authority granted for the task. The second inspection matters because the first successful build did not establish that the document rendered correctly, and the correction itself produced new artefacts that also needed checking.

Either handoff identifies the starting revision and branch, owned and changed paths, the recipe decision, exact commands and results, output inspection, and remaining limitations. It also distinguishes configured routing from model selections observed at runtime: the earlier file comparisons alone do not establish which model performed this work. The next harness can inspect the diff and rerun or complete the checks without access to the first session's conversation. This is the same evidence discipline used in [What to Measure](#what-to-measure); a comparative evaluation needs actual run records, not this scenario.

### Quick-Reference: Adding Codex to an Existing Repository

#### Minimal Migration

Follow the [migration cookbook](#migration-cookbook) for the sequence and [instruction systems](#instruction-systems) for discovery/bridge semantics. At the decision boundary, confirm three things:

- The canonical policy has one maintained home, with each client's loading evidence checked.
- Each imported integration has an acceptance probe and a rollback action; see the [hook/skill matrix](#worked-example-translating-a-claude-code-hook-and-skill).
- The first bounded task has an authorised owner, required outputs, and reviewed verification evidence before capability is expanded.

#### Task-Start Prompt

```text
Read the repository instruction files and inspect git status before editing.

Task: <one bounded outcome>
Allowed scope: <files or directories>
Do not change: <generated files, unrelated projects, or other exclusions>
Definition of done: <observable acceptance criteria>
Verification: <exact test, build, or inspection command>
Before finishing: show the diff, report verification results, and stop before
committing unless I explicitly ask you to commit.
```

#### Preflight Checklist

- What repository revision am I starting from?
- Which instruction file is canonical?
- Which files may change?
- Which files must not change?
- Does the task need network access, credentials, containers, or external tools?
- What command proves the task is complete?
- What is the rollback point?
- What action requires a human checkpoint?

#### Postflight Checklist

- Is the diff limited to the intended scope?
- Did the agent change source, generated output, or both as expected?
- Did the prescribed check actually run?
- Do the results support the claim of completion?
- Did any command expose secrets or alter external state?
- Are new files, deletions, permissions, and symlinks intentional?
- Is the result reviewable by somebody who did not watch the session?
- Should this run be recorded in the evaluation ledger?

#### Choosing a Harness or Model Setting

Choose the coordinator for integration and judgement, then assign bounded workers and a reviewer according to their responsibilities. Use the [dated model snapshot](#a-dated-snapshot-of-the-current-codex-models) for lookup and the [routing example](#worked-example-escalating-a-repository-task) for allocation, escalation, acceptance, and stopping decisions. If execution or instruction discovery failed, diagnose that layer before increasing model capability. Record the selected setup and review burden using [What to Measure](#what-to-measure); no single example establishes a general winner.

#### Verification Snapshot and Remaining Volatility

The 15 November 2026 revision rechecked the official [configuration basics](https://learn.chatgpt.com/docs/config-file/config-basic), [configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference), [subagent reference](https://learn.chatgpt.com/docs/agent-configuration/subagents/), [Codex security guidance](https://learn.chatgpt.com/docs/agent-approvals-security), [worktree guide](https://learn.chatgpt.com/docs/environments/git-worktrees/), and Claude's [subagent](https://code.claude.com/docs/en/sub-agents) and [sandbox](https://code.claude.com/docs/en/sandboxing) documentation. The checked claims concern project trust, configuration ownership versus effective session selection, agent model and effort resolution, the scope of `review_model`, open-thread accounting, built-in versus custom agents, and checkout separation versus enforced authority. The source-to-installed-reference workflow is an explicitly illustrative user-maintained arrangement, not a Codex configuration feature. No configuration was deployed, model selection observed, permission boundary probed, or model comparison executed for the teaching case.

On 19 November 2026, a whole-source reading and targeted primary-documentation
review revisited instruction discovery, configuration and delegation, models,
remote execution and data, import, skills, hooks, MCP, and sandboxing. The
installed CLI reported version 0.169.0 and its help was inspected. These checks
are documentation and local help evidence, not execution of the examples,
account entitlement tests, or a guarantee for another client or deployment.
Third-party comparisons and historical adoption figures were not independently
verified. Earlier dated checks remain historical.

The verification scope and its limits are explicit:

| Topic | Official source checked | Scope and remaining limit |
| --- | --- | --- |
| Instruction discovery | [Claude memory](https://code.claude.com/docs/en/memory); [Codex discovery](https://learn.chatgpt.com/docs/agent-configuration/agents-md); [Codex configuration](https://learn.chatgpt.com/docs/config-file/config-reference) | Conditional selection, imports, one-file-per-directory fallback, root/cwd, byte limit, and trust; no live two-client discovery test |
| Selective configuration import | [OpenAI import](https://learn.chatgpt.com/docs/import) | Supported categories and desktop update option; no import, permission-equivalence, or authentication test |
| Command isolation and management | [Claude sandbox](https://code.claude.com/docs/en/sandboxing); [Codex approvals/security](https://learn.chatgpt.com/docs/agent-approvals-security); [managed configuration](https://learn.chatgpt.com/docs/enterprise/managed-configuration) | Platform and tool scope, managed controls, separate external-tool authority; no sandbox or organisation-policy probe |
| Remote execution and data | [Claude Remote Control](https://code.claude.com/docs/en/remote-control); [Claude data usage](https://code.claude.com/docs/en/data-usage); [Codex remote connections](https://learn.chatgpt.com/docs/remote-connections); [environments](https://learn.chatgpt.com/docs/environments/modes); [authentication](https://learn.chatgpt.com/docs/auth) | Local/SSH/hosted distinction, transcript and credential boundaries; no account access, remote session, or retention/deletion test |
| Models and routing | [Codex models](https://learn.chatgpt.com/docs/models); [configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference) | Identifiers, task roles, effort guidance, and configuration key; no account, billing, benchmark, or model run |
| Hook/skill example | [Claude hooks](https://code.claude.com/docs/en/hooks); [Claude skills](https://code.claude.com/docs/en/skills); [Codex hooks](https://learn.chatgpt.com/docs/hooks/); [Codex skills](https://learn.chatgpt.com/docs/build-skills/) | Invocation controls, post-edit tool coverage, feedback, and trust; snippets and behavioural matrix unexecuted |
| Configuration diagnostics | [Codex CLI options](https://learn.chatgpt.com/docs/cli/reference) | Unknown fields can be rejected using supported `--strict-config`; other schemas and clients may warn, reject, or ignore fields |

Treat the 19 November 2026 model documentation snapshot as a dated reference, not an entitlement guarantee. Recheck current identifiers, effort controls, pricing, quotas, usage telemetry, and account-specific availability before an evaluation or automation. API data policies, account-held chats, and local history are separate; no universal retention period is asserted here.

All configuration and command examples remain illustrative and unexecuted. A renamed or unsupported field may be rejected, warned about, or ignored depending on the schema and client; broad silent-failure claims are not justified. Check startup diagnostics and effective configuration, then use a harmless behaviour test. No executable manifest was added, and neither migrations nor worktree cleanup commands were run for this review.

The durable method is to keep a canonical repository contract, review imported adapters, state the execution boundary, and require evidence for the resulting change.

## References

The verification table above records the 19 November documentation checks and their limits. Other references support historical snapshots and practical background.

- [OpenAI selective import](https://learn.chatgpt.com/docs/import) — supported migration categories, desktop updates, and post-import review.
- [Claude Code Remote Control](https://code.claude.com/docs/en/remote-control) — local execution, remote connection, and server-held transcript.
- [Claude Code data usage](https://code.claude.com/docs/en/data-usage) — account-dependent policy and local transcript caching.
- [Codex remote connections](https://learn.chatgpt.com/docs/remote-connections) — connected hosts, mobile scope, and SSH execution.
- [Codex environment modes](https://learn.chatgpt.com/docs/environments/modes) — local/worktree versus hosted task files.
- [Codex current cloud environments](https://learn.chatgpt.com/docs/environments/cloud-environments) — published environments and supplied credentials.
- [Codex authentication](https://learn.chatgpt.com/docs/auth) — workspace/API policy scope and credential storage.
- [Codex agent approvals and security](https://learn.chatgpt.com/docs/agent-approvals-security) — command isolation and external-tool limits.
- [Codex CLI options](https://learn.chatgpt.com/docs/cli/reference) — configuration diagnostics.
- [Codex CLI documentation](https://learn.chatgpt.com/docs/codex/cli)
- [Codex Prompting Guide](https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide)
- [Iterating Development Workflows with Codex](https://developers.openai.com/cookbook/examples/codex/iterating-development-workflows-with-codex)
- [Codex CLI developer commands](https://learn.chatgpt.com/docs/developer-commands?surface=cli)
- [Codex model and reasoning guidance](https://learn.chatgpt.com/docs/models)
- [OpenAI API model guidance](https://developers.openai.com/api/docs/guides/latest-model)
- [GPT-6 Astra model documentation](https://developers.openai.com/api/docs/models/gpt-6-astra)
- [GPT-6.1 Sol model documentation](https://developers.openai.com/api/docs/models/gpt-6.1-sol)
- [GPT-6 Luna model documentation](https://developers.openai.com/api/docs/models/gpt-6-luna)
- [OpenAI API conversation state](https://developers.openai.com/api/docs/guides/conversation-state)
- [OpenAI API compaction](https://developers.openai.com/api/docs/guides/compaction)
- [Claude Code settings and precedence](https://code.claude.com/docs/en/settings)
- [Claude Code features overview](https://code.claude.com/docs/en/features-overview)
- [ChatGPT Codex chat history and deletion](https://help.openai.com/en/articles/20001333-how-to-archive-and-delete-chats-in-codex)
- [Codex project instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
- [Codex configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference)
- [Codex skills](https://learn.chatgpt.com/docs/build-skills/)
- [Codex model guidance](https://learn.chatgpt.com/docs/models)
- [Codex Git worktrees](https://learn.chatgpt.com/docs/environments/git-worktrees/)
- [Codex hooks](https://learn.chatgpt.com/docs/hooks/)
- [Codex MCP integrations](https://learn.chatgpt.com/docs/extend/mcp/)
- [Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents/)
- [Codex sandboxing](https://learn.chatgpt.com/docs/sandboxing/)
- [Codex legacy cloud environments](https://learn.chatgpt.com/docs/environments/cloud-environment/)
- [Codex configuration: basics](https://learn.chatgpt.com/docs/config-file/config-basic)
- [Codex configuration: advanced](https://learn.chatgpt.com/docs/config-file/config-advanced)
- [Codex enterprise managed configuration](https://learn.chatgpt.com/docs/enterprise/managed-configuration)
- [Claude Code documentation](https://docs.anthropic.com/en/docs/claude-code/overview)
- [Claude Code memory and `CLAUDE.md`](https://code.claude.com/docs/en/memory)
- [Claude Code skills](https://code.claude.com/docs/en/skills) — invocation, frontmatter, and procedural packaging for the migration example.
- [Claude Code hooks reference](https://code.claude.com/docs/en/hooks) — event matching, command environment, and post-tool feedback for the migration example.
- [Claude Code subagents](https://code.claude.com/docs/en/sub-agents)
- [Claude Code sandboxing](https://code.claude.com/docs/en/sandboxing)
- [Claude Code MCP configuration](https://code.claude.com/docs/en/mcp)
- [`AGENTS.md`](https://agents.md/)
- [Linux Foundation: formation of the Agentic AI Foundation](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation)
- [Ruler: cross-tool agent configuration generator](https://github.com/intellectronica/ruler)
- [Historical `cli/cli` issue on `AGENTS.md` discovery](https://github.com/cli/cli/issues/14075)
- [Simon Willison on Codex subagents](https://simonwillison.net/2026/Mar/16/codex-subagents/)
