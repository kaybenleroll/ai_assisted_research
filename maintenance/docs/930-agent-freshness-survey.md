# OpenClaw and Hermes freshness survey

Survey date: 7 December 2026. Issue: #930. This is a risk-selected
comparison, not a whole-primer audit or a deployment test.

## Baselines and method

The repository comparison base is `544b013`. OpenClaw source last changed at
`c70758a4f0fdbb4f6d8442fa945155f1997cf6ba` (#919); Hermes source last changed
at `097038234c6a0dd2b63cd9500fa0c708ab41821b` (#917). The completed reviews of Hermes (#714) and OpenClaw (#715), scoped fixes #797–#807 and #903, and later
restore and pairing work #916, #917 and #919 are baselines, not reopened
findings. The survey samples installation, boundaries, operations and recovery
in the source at those revisions and compares them with primary documentation.

GitHub's latest-release endpoints on 7 December returned
[OpenClaw v2026.12.4](https://github.com/openclaw/openclaw/releases/tag/v2026.12.4)
(published 7 December 2026, 00:27 UTC) and
[Hermes Agent v0.23.6](https://github.com/NousResearch/hermes-agent/releases/tag/v0.23.6)
(published 2 December 2026, 05:35 UTC; target `a6d60eda2aa6d0bf59189a79647ca8e35600a141`).
These are release observations, not the versions installed by a reader.
OpenClaw's pairing and restore examples explicitly use 2026.12.4; the Hermes
restore drill used source `8931931c8740`, not a claimed v0.23.6 deployment.
OpenClaw documentation below was read live on the survey date and may change;
Hermes documentation is linked to the release tag. Documentation is evidence
of intended behaviour, not independent proof of runtime behaviour.

## Sampled results

| Primer location and topic | Comparison and result | Scope and reader consequence |
| --- | --- | --- |
| `primer_openclaw/primer_openclaw.md:139–154`, Node and installation | [Node guide](https://docs.openclaw.ai/install/node) retains the stated 24.16/26.1 compatibility floors, SQLite caveat, 24.22.1/26.12.1 security recommendations and Node 27 acceptance. No discrepancy found. | Does not establish compatibility of a particular distro build or container image. |
| `primer_openclaw/primer_openclaw.md:51–55, 442`, tool isolation | [Sandbox guide](https://docs.openclaw.ai/gateway/sandboxing) says sandboxing is off by default and controls tool execution separately from the Gateway. No discrepancy found. | It does not test the effective policy or mounts of a reader's installation. |
| `primer_openclaw/primer_openclaw.md:396–398`, Podman model access | [Podman guide](https://docs.openclaw.ai/install/podman#reaching-model-servers-on-the-host) describes the pasta link-local alias rejection and the LAN/tailnet or per-provider opt-in routes. No discrepancy found. | No real provider or network was exercised; the primer explicitly asks operators to verify the actual request. |
| `primer_openclaw/primer_openclaw.md:564–604`, recovery | [Backup guide](https://docs.openclaw.ai/install/backups) documents verification, staging, stopped writers and separate activation. No discrepancy found in the sampled route. | The recorded 2026.12.4 drill used synthetic state, no SQLite snapshots or real credentials, and a Node container rather than the deployed image; it does not demonstrate production recovery. |
| `primer_openclaw/primer_openclaw.md:253–360`, pairing | The example is bound to 2026.12.4 and records its assumptions and results. Its synthetic Crabline mock is not a real Telegram deployment. | Current live channel delivery and identity behaviour were not independently tested here; unknown. |
| `primer_hermes_server/primer_hermes_server.md:107–120`, installation | [v0.23.6 installation guide](https://github.com/NousResearch/hermes-agent/blob/v0.23.6/website/docs/getting-started/installation.md) retains the POSIX installer and `--skip-browser`, and describes managed dependencies. No discrepancy found. | No installation or platform-specific prerequisites were exercised. |
| `primer_hermes_server/primer_hermes_server.md:322`, execution boundary | [v0.23.6 security guide](https://github.com/NousResearch/hermes-agent/blob/v0.23.6/website/docs/user-guide/security.md#terminal-backend-security-comparison) still says dangerous-command checking is skipped for Docker and other listed sandbox backends, and warns about forwarded credentials. No discrepancy found. | Actual isolation depends on mounts, credentials and backend; no bypass test was performed. |
| `primer_hermes_server/primer_hermes_server.md:606–624`, update and backup | [v0.23.6 CLI reference](https://github.com/NousResearch/hermes-agent/blob/v0.23.6/website/docs/reference/cli-commands.md#hermes-backup) documents SQLite backup, default retention of three matching files and `--keep 0`. No discrepancy found. | Archive coverage and successful restore remain separate questions. |
| `primer_hermes_server/primer_hermes_server.md:634–703`, restore | [v0.23.6 CLI reference](https://github.com/NousResearch/hermes-agent/blob/v0.23.6/website/docs/reference/cli-commands.md#hermes-import) still instructs stopping the gateway before import and documents import failures. The primer's more conservative stopped-writer and staging warnings remain appropriate. | The recorded offline drill used synthetic files and a lean environment at `8931931`; it did not test live channels, external providers, profiles or a supported full runtime. Current `_external/` and service-restart implementation paths were not independently re-executed; unknown. |

## Disposition

No demonstrated discrepancy requiring a new follow-up was found in these
samples. This is not a claim that either primer is fully current, secure, or
ready for release. Version-sensitive commands, every channel and provider,
complete backup and import behaviour, real deployments, and the published
outputs were not comprehensively reviewed. Recheck the installed version and
run a deployment-specific recovery test before depending on these procedures.
