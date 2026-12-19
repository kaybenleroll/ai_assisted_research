# Agent routing capability inventory, 18 December 2026

This inventory supports issue #1022. It distinguishes the collaboration
interface exposed in this session from the separately tested Codex CLI. It is
not a claim about other harnesses or later versions.

## Active collaboration interface

The available `spawn_agent` interface accepts optional model and reasoning-effort
overrides. Its documented default is to inherit the parent model and effort.
The active harness instructions limit explicit model selection to cases in which
the user explicitly requests a different model; selecting an override remains
subject to those instructions and to the tool's actual availability. A requested
model or effort is a dispatch input, not evidence that a particular setting was
used for every turn.

The exposed spawn result identifies the agent and task. The described status
and message interfaces do not provide an independently attested per-turn model
or reasoning effort. This inventory establishes no execution-identity claim;
when such evidence is unavailable, record the observed setting as unknown.
It also does not establish that no provider telemetry exists outside the
interfaces visible here.

No dispatch-intercepting hook is documented in the collaboration interface
available to this session. A standalone policy checker can be invoked before a
dispatch, but direct use of `spawn_agent` bypasses it. A proposed self-reported
preflight was therefore not integrated: it would add an optional check without
binding the decision to dispatch, and its initial design did not handle inherited
routes correctly. This is a limitation of that proposal, not a demonstration that
all possible integrations are ineffective.

## Separate historical CLI observations

The [bounded probe record](primer-enforcement-probes-2026-12-18.md) describes
isolated Codex CLI 0.178.0 tests. A `PreToolUse` hook blocked specific synthetic
calls and an experimental task-keyed policy exercised allow and reject paths.
A configured nonexistent hook command nevertheless allowed the child to run.
That failure to start was fail-open in the tested CLI configuration. The tests
neither establish that this collaboration interface uses that hook nor attest a
child's actual per-turn model and effort. The experimental hook is not installed
as a mandatory control.

## Operational boundary

Record the task, reason, requested settings or inheritance, and any independently
observable execution evidence separately. Mark unavailable observations unknown;
do not infer execution from a requested value. Do not silently substitute a
more expensive model or change global defaults. The current documented
collaboration interface does not establish a mandatory dispatch gate or expose
attested per-turn execution settings. A future implementation needs a supported,
version-matched interception or dispatch API, a failure-closed mechanism, and
independently observable execution fields before those stronger claims can be
made. Test allowed, rejected, unavailable and unknown paths, including direct
dispatch and hook-start failure, before describing such a mechanism as enforced.
