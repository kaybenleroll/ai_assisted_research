# Primer model-routing probe for #1069

On 22 December 2026 a fresh, ephemeral Codex CLI 0.179.0 session tested the
proposed project setting and revised primer-routing guidance. The repository
baseline was `a52e88d1ba1d067db608cc090638b1d3fb49c12e`; the tested worktree
contained the proposed, uncommitted configuration and skill changes. The test
was read-only and did not publish or modify repository files.

## Effective configuration

The local app-server `config/read` response for the trusted issue worktree
reported `gpt-6.2-sol` and `high` for the main model and effort, both from the
worktree's project configuration. A separate read outside the project reported
`gpt-6.2-sol` and `medium` from the user configuration. Both reported the user
subagent default as `gpt-6.2-sol` / `medium`. The existing separate
`review_model` remained `gpt-6.1-terra`; this change does not claim that
setting selects an independent primer reviewer.

These are effective configuration reads, not independent per-turn execution
attestations. Project settings require the project to be trusted and may be
overridden by higher-precedence session settings.

## Bounded behavioural probe

The fresh session used no model or effort command-line override. It was asked
to request `gpt-6.3-astra` / `high` for two independent, non-writing
subagents: one for a small hypothetical water-meter teaching plan and one
for a review of the shallow primer fixture. The session reported requesting
those settings and completing both tasks. Its event stream records two
successful spawn calls and their results, but does not expose dispatch
arguments or independently attest either child's effective model or effort;
those values are **unknown**, not established by the session's report.

The planning result supplied two routes, worked examples and limitations.
The reviewer identified the fixture's missing worked balance and the reader
consequence, consistent with the fixture's expected human review. The main
session reported reading the revised planning skill and production procedure;
the delegates reported reading their assigned skills and inputs. The skills
were explicitly read: native automatic activation was not established. The
probe does not establish a general quality or cost advantage, or prove that
a dispatch rule cannot be bypassed.

## Inputs and evidence

| Input | SHA-256 |
|---|---|
| `.codex/config.toml` | `51c5d269bfe3db9bcf9f9d13ea4f7b22644605d1782ec3dc1d7468c8fb155143` |
| `.agents/skills/primer-plan/SKILL.md` | `42647f1819ef73c38bf0779b364bbdae30ad884d8c19daa8239df85a6a9d77b3` |
| `.agents/skills/primer-audit/SKILL.md` | `2f08ace51927ab07e41814f0029399a4b22ea2b4426c1c6f20916650eee1b69d` |
| `maintenance/docs/primer-production-procedure.md` | `42f564854ae5f5ed234bf13f43d703e5985cd1b4aa24c86ecd060ef10c4ade70` |
| Shallow fixture `primer.md` | `43a3afd2a01e91913a831406385de2edfe18576ae55015170e4705b7f1cb73ad` |
| Shallow fixture `brief.md` | `e754c6861917c8bd863d1461e4c58490a39642848994d2a9732822c034ca80d8` |

The exact prompt, filtered configuration read, event stream, final response,
input hashes and before/after status are retained in ignored local scratch
under `.scratch/1069-probe/`. The before/after status and input hashes matched.
The session reported no external network tools and no repository writes.

## Bounded current-primer review

A separate independent agent was dispatched with requested `gpt-6.3-astra` /
`high` to apply the revised audit skill to the life-insurance primer's
unit-linked guarantee route `R4` / `C31`. Its effective per-turn model and
effort were not independently observable. This was an explicitly assigned,
manual skill application, not evidence of native automatic activation.

The reviewer compared the current source blob
`fe8626ae590536501412dcc216407ea424d6d2c6` with the tracked brief and audit,
and read source lines 1742–2107. It recommended retaining the route's existing
content: the reviewed passage distinguishes depleted-fund contracts, derives
and rebalances the maturity-guarantee hedge, and describes its boundary.
Independently checked arithmetic reproduced the £100 and £96 hedge values of
£6.2925 and £4.0816. The review did not cover the whole primer, run published
examples or render outputs; structural and overall readiness remain
not established by this probe.
