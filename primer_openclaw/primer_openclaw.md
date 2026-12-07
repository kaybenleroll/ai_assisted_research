# OpenClaw: A Comprehensive, Podman-First Guide

---

*Verified against primary sources for all sections; unverified claims are flagged inline.*

---

## Why This Primer Exists

OpenClaw is easy to describe badly. Calling it a chatbot hides the important part; calling it an autonomous agent makes it sound like a single model. OpenClaw is a self-hosted Gateway: one long-lived service that connects chat channels, control-plane clients, agent sessions, model providers, tools, and device nodes.

The first successful conversation is not the difficult milestone. The difficult work starts when you need to decide which channels may reach the agent, where tool calls execute, how model failures are handled, what state survives a restart, and how to recover without guessing. Short installation guides rarely explain those boundaries.

This primer gives you an operational mental model and a Podman-first deployment path. It also separates OpenClaw from Hermes Agent Server, a neighbouring project with different server processes and state semantics. The comparison matters because both projects are now used as self-hosted assistants, but they are not interchangeable components.

### What This Primer Covers

You will learn:

1. What the OpenClaw Gateway owns and how messages move through it.
2. How to install and operate OpenClaw on a host or in a rootless Podman container.
3. How channels, sessions, model selection, fallbacks, memory, and tool sandboxes fit together.
4. How to run local models through Ollama or another OpenAI-compatible service.
5. How OpenClaw compares with Hermes Agent Server and when the two can be combined.

### What This Primer Is Not

This is not a catalogue of every channel plugin, a model benchmark, or a security certification. Provider names, model names, CLI flags, and plugin behaviour change quickly; use the linked official documentation to verify a command before applying it to a production host. The examples are patterns you can adapt, not a claim that one configuration is safe for every environment.

## What OpenClaw Is Used For

OpenClaw is a self-hosted assistant Gateway for developers and power users who want one agent reachable through several surfaces. The current project describes a single Gateway serving messaging surfaces such as Discord, Google Chat, iMessage, Matrix, Microsoft Teams, Signal, Slack, Telegram, WhatsApp, and WebChat, along with control UI, CLI, and mobile or desktop nodes. Some surfaces ship in core; others are installed as official channel plugins.

The Gateway is the source of truth for sessions, routing, and channel connections. It maintains provider connections, exposes a typed WebSocket control protocol, validates inbound frames, emits lifecycle events, and runs the agent loop that turns model output into tool calls and replies.

That makes OpenClaw a control plane for agent work rather than a model server. It can talk to hosted providers, local model servers, or both. It can route different agents or sessions to different models. It can put tool execution in a separate sandbox. It does not itself provide the model weights or guarantee that a model's output is safe.

### What Jobs OpenClaw Performs in Practice

OpenClaw handles channel ingress and egress, identity and pairing, session construction, media handling, model selection, authentication-profile rotation, model fallback, tool policy, sandbox dispatch, workspace access, cron jobs, webhooks, and operational diagnostics.

The distinction between those jobs is useful when troubleshooting. A Telegram pairing failure is a channel problem. A provider authentication failure is a model-provider problem. A command that ran in the wrong filesystem is an execution-policy problem. A session that disappeared after a rebuild is a state-persistence problem.

### What OpenClaw Is Not

OpenClaw is not:

- a large language model or model-weight distribution;
- a replacement for Ollama, vLLM, LM Studio, or another inference server;
- a security boundary merely because the Gateway is running in a container;
- a magic memory system that makes every conversation permanently available;
- the same project as Hermes Agent, Hermes Server, or the Hermes model family.

Containerising the Gateway can protect the Gateway process and its files, but OpenClaw's own tool sandbox is a separate setting. If you enable no sandbox, tool execution may still occur on the host or in the Gateway container, depending on your configuration.

## How People Actually Use OpenClaw

### Pattern A: Single-User Daily Assistant

Start with one Gateway, one agent, one model provider, and the Control UI. This gives you a small system whose failures are easy to inspect. Use it for drafting, summarisation, research notes, coding assistance, and low-risk local automation.

The useful discipline is to establish a working session before adding channels or specialist agents. If the basic chat cannot complete a normal request, adding messaging integrations only multiplies the places where the failure can appear.

### Pattern B: Multi-Channel Command Centre

Once the local path is stable, connect the channels you actually use. One Gateway can serve multiple channel plugins, but each channel introduces a new trust boundary: sender identity, pairing, group mentions, attachments, rate limits, and outbound delivery.

Keep the initial policy narrow. Allow only known senders, require mentions in group chats, and keep the Gateway's published ports on loopback unless you have an explicit remote-access design such as a tailnet or authenticated proxy.

### Pattern C: Local-First With Hosted Fallback

A local model can be the default for privacy and cost while a hosted provider remains available for difficult requests or local-service outages. OpenClaw's fallback behaviour has two stages: it rotates usable authentication profiles within the current provider, then tries the configured model fallbacks.

Fallbacks are not always applied to explicit user selections. A configured default can use `agents.defaults.model.fallbacks`; an explicit session model is strict unless that selection has its own fallback policy. When OpenClaw automatically moves to a fallback, that automatic state can persist across subsequent turns while the original primary is periodically reprobed; it is cleared when the primary recovers. Treat this as a reliability feature, not as permission to hide provider errors.

### Pattern D: Specialist Agents and Nodes

Separate agents can have distinct workspaces, models, and routing bindings. Nodes can expose device capabilities such as camera, screen, voice, or location to the Gateway. This is powerful because the assistant can move from text to action, but it also increases the number of capabilities that need pairing and review.

### Pattern E: Container-First Operations

Rootless Podman is a good fit when you want a narrow host contract, explicit bind mounts, and user-level service management. The official Podman path runs the Gateway in a container while the host `openclaw` CLI remains the management surface. It is different from running every tool call in a sandbox; you can choose that separately.

## Ideas for How You Could Use OpenClaw

For documentation work, OpenClaw can summarise a repository, draft release notes, and enforce a project style guide while leaving final changes under review. For engineering triage, it can classify incoming issues and prepare a response without granting permission to merge or deploy.

For personal research, it can act as a persistent synthesis layer across channels and sessions. For homelab operations, it can turn health checks and logs into a digestible daily report. For mobile workflows, a paired node can supply a camera capture or voice interaction while the Gateway retains the session and policy.

The safe design pattern is consistent: let the model propose work, let OpenClaw validate the request and route it, and let an explicit execution boundary decide what the tool can actually touch.

## OpenClaw Architecture in One Mental Model

Think in five layers:

1. **Channel and node adapters** receive messages, media, or device events.
2. **The Gateway** owns routing, sessions, provider connections, WebSocket remote procedure call (RPC), and lifecycle events.
3. **The agent runtime** builds context, calls the selected model, interprets tool requests, and produces replies.
4. **Providers and model services** generate model output through hosted APIs or local endpoints.
5. **Tool execution and state** perform actions and persist configuration, credentials, sessions, workspaces, memory, and logs.

The Gateway is a long-lived process. Control-plane clients such as the CLI, web UI, and desktop app connect to it over WebSocket, normally on `127.0.0.1:18789`. Nodes connect over the same general transport with an explicit node role and declared capabilities. A single Gateway should own a host's messaging sessions; starting multiple competing Gateways against the same state creates confusing locks and duplicate channel connections.

### The Message Path

A useful trace for a request is:

```text
channel or UI
  -> Gateway ingress and authorization
  -> session resolution and routing
  -> provider/model request
  -> validated tool call, if any
  -> sandbox or configured execution target
  -> tool result added to context
  -> model response
  -> Gateway delivery to the originating surface
```

The model is only one stage in this path. When a task fails, identify the last successful stage before changing prompts or models.

### State Locations That Matter

The default state directory is `~/.openclaw`. It contains the main configuration, agent-specific state, auth routing and credential material, channel state, sessions, SQLite databases, and the default workspace under `~/.openclaw/workspace`. Those databases are authoritative state, not disposable caches. A container image is disposable; the mounted state directory is the durable system.

Do not treat the workspace as a backup of the entire installation. Back up configuration, auth material, session data, memory, and workspace together, and protect the archive as you would protect API credentials.

## Comprehensive Local Setup (Podman-First)

This section follows the current official rootless Podman workflow. The commands below assume a Linux host with Podman and an OpenClaw checkout. For a quick non-container install, use the official installer and `openclaw onboard` instead.

### Deployment Goals

The target posture is a rootless Gateway container, host-controlled state, loopback-only published ports, user-level restart management when needed, and a separate tool sandbox policy for all sessions until routing is verified.

### Prerequisites

You need rootless Podman and the OpenClaw CLI on the host. As checked on 20 November 2026, the [Node guide](https://docs.openclaw.ai/install/node) accepts Node 24.16+ on the 24.x line and 26.1+ on the 26.x line, with a write-ahead logging (WAL)-reset-safe linked SQLite library; it also accepts Node 27. Node 22, 23, and 25 are unsupported. The accepted minimum is not the security recommendation: upstream recommends Node 26.12.1+ by default or 24.22.1+ on the 24.x LTS line because these patched versions reject keys compromised in the October 2026 eMudhra incident. Earlier compatible versions remain accepted but produce a security warning. The [compatibility guide](https://docs.openclaw.ai/install/node-compatibility) explains the SQLite safety checks: a version number alone is insufficient for a distro build linked to a different SQLite library. Upgrade the runtime before updating OpenClaw. The installer can provision a compatible runtime. `systemd --user` is optional for Quadlet-managed startup.

### Install and Verify the Host CLI

The installer is the shortest path for a normal host install:

```bash
curl -fsSL https://openclaw.ai/install.sh | bash
openclaw --version
openclaw doctor
```

Also check `node --version` for a manually managed install. Keep the host CLI's
runtime and the Gateway image's runtime compatible with the selected release;
upgrading host Node does not upgrade a running container. The [Podman guide](https://docs.openclaw.ai/install/podman)
documents rebuilding or pulling the image and restarting the Gateway.

If you want a checkout-based installation, follow the repository's current install instructions. Do not assume that an old `pnpm` or Node version from an earlier guide remains supported.

### Bootstrap the Podman Gateway

From the OpenClaw repository root:

```bash
./scripts/podman/setup.sh
./scripts/run-openclaw-podman.sh launch
./scripts/run-openclaw-podman.sh launch setup
```

The setup helper builds or selects the Gateway image, creates `~/.openclaw/openclaw.json` if needed, and creates `~/.openclaw/.env` with a Gateway token if one is not present. The launcher uses the current user namespace and mounts OpenClaw state into the container.

Open the Control UI at `http://127.0.0.1:18789/`. For a container install, complete provider authentication through OpenClaw's own setup so credentials are stored in the mounted OpenClaw state. Do not assume that a host login in `~/.claude` or `~/.codex` is visible inside the container.

### Manage the Container From the Host CLI

Use the container-aware CLI explicitly while you learn the setup:

```bash
openclaw --container openclaw gateway status --deep
openclaw --container openclaw doctor
openclaw --container openclaw dashboard --no-open
openclaw --container openclaw channels login
```

If you operate one named container repeatedly, `OPENCLAW_CONTAINER=openclaw` can be used as the documented shortcut. Verify the target before making configuration changes; a healthy CLI command against the wrong Gateway is still the wrong result.

### Persistence and Ports

The official launcher persists the configuration directory and workspace from the host. The normal published Gateway port is `18789`; the bridge port is `18790`. Keep both published on `127.0.0.1` unless your remote-access plan explicitly protects them.

The token in `~/.openclaw/.env` is a secret. Do not put it in a checked-in compose file, shell history, screenshot, or support ticket. If you change the host config or workspace paths, pass the same values to both setup and launch; otherwise the two commands can operate on different state.

### Optional Quadlet Mode

On a Linux host with `systemd --user`, run setup with Quadlet enabled:

```bash
./scripts/podman/setup.sh --quadlet
systemctl --user start openclaw.service
systemctl --user status openclaw.service
journalctl --user -u openclaw.service -f
```

For a headless host that must start the service after reboot, user lingering may be required:

```bash
sudo loginctl enable-linger "$(whoami)"
```

After editing the generated unit, reload and restart it:

```bash
systemctl --user daemon-reload
systemctl --user restart openclaw.service
```

### Upgrades and Recovery

When you rebuild or pull a newer image, restart the container or Quadlet service. If the updated Gateway exits while applying state changes, run a one-off `podman run` with the same image, user mapping, and mounted state, ending with `openclaw doctor --fix`, then start the Gateway normally. The official Podman guide contains the complete command because the exact image and mount paths must match your deployment. Afterwards, run a linting preflight:

```bash
openclaw --container openclaw doctor --lint --json
openclaw --container openclaw gateway status --deep
```

Do not “fix” an upgrade by deleting `~/.openclaw`. That directory is the system's durable state, not a cache.

### Day-Two Operations

Inspect the logs and container status before stopping the gateway. Exit the
log follow with Ctrl+C; after relaunching, check gateway status again:

```{=latex}
\vspace{0.5\baselineskip}
```

```bash
podman logs -f openclaw
podman ps --filter name=openclaw
podman stop openclaw
./scripts/run-openclaw-podman.sh launch
openclaw --container openclaw gateway status --deep
```

## Channels, Sessions, and Access Control

Channels are not just output formats. They are authenticated ingress paths into an agent with tools. Start with one channel and configure the narrowest useful policy: known-user allowlists, pairing where supported, mention requirements in groups, and no public port exposure.

The Control UI is useful for local administration because it gives you a direct view of sessions and configuration. Remote access should use an explicit access layer such as Tailscale or an authenticated proxy. A port that is reachable from a local-area network (LAN) is not “local” merely because the agent is personal.

Sessions are the unit of conversational state. Main, group, channel, and agent-specific sessions can have different routing and sandbox behaviour. Do not infer that two messages share context because they reached the same Gateway; inspect the session key and routing policy.

### Bring Up One Telegram DM Channel

This route targets OpenClaw **2026.12.4** (`ba32dcf`) and the named Podman
Gateway `openclaw`. It assumes a fresh, isolated Gateway state with no existing
Telegram allowlist, pairing approvals or sender-specific exceptions, a model
configured, and two **dedicated test identities**, A (the intended
operator) and B (an unapproved sender). Do not use a production bot or a
personal conversation for the trial. The local mock test described below ran
on this version; the real Telegram steps are an illustrated procedure, not a
completed live test. Verify the [current Telegram setup](https://docs.openclaw.ai/channels/telegram/setup)
and [pairing CLI](https://docs.openclaw.ai/cli/pairing) for your version.

**1.** In Telegram, create a dedicated bot with the verified `@BotFather` account
using `/newbot`. Treat its token as a secret. Put it in a regular,
owner-readable file in the Gateway's mounted state directory, for example
`~/.openclaw/telegram-bot-token` on the default host setup. Do not paste it
into a shell command, repository, log, screenshot or shared report. Check
that the Gateway user can read the file and that it is not a symlink; restrict
access to that user, for example with `chmod 600` on the host file.
The default Podman mount exposes that host state at `/home/node/.openclaw`
inside the container; custom state paths must use the corresponding mounted
location. Consult the [Podman guide](https://docs.openclaw.ai/install/podman).

**2.** Merge the following channel fields into the existing Gateway configuration;
do not replace the rest of the configuration. The `tokenFile` path is the
**container** path. This example disables group access for the DM trial.

```json5
{
  channels: {
    telegram: {
      enabled: true,
      tokenFile: "/home/node/.openclaw/telegram-bot-token",
      dmPolicy: "pairing",
      groupPolicy: "disabled",
    },
  },
}
```

For the default account and path above, the container-aware CLI can merge
the same fields without putting the token itself in the command:

```bash
openclaw --container openclaw config set channels.telegram \
  '{
    "enabled": true,
    "tokenFile": "/home/node/.openclaw/telegram-bot-token",
    "dmPolicy": "pairing",
    "groupPolicy": "disabled"
  }' \
  --merge --strict-json
openclaw --container openclaw channels status --probe
```

Apply changes through the running Gateway's supported configuration path;
do not overwrite state from a competing process. Ensure only the intended
bot account is configured. A healthy
probe does not establish that a sender is authorised. For multiple accounts,
select the intended account explicitly in the commands below.

**3.** From A, send the bot a harmless `/status` DM. It should receive a pairing
challenge, not be admitted as an ordinary user. On the Gateway host, list
the pending requests and compare the sender ID with A through an independent
trusted channel before approving the matching code:

```bash
openclaw --container openclaw pairing list telegram --json
openclaw --container openclaw pairing approve telegram 'A_CODE'
```

Pairing codes expire after one hour. Approval through this version's CLI has
a consequential side effect: if `commands.ownerAllowFrom` is empty, the first
approved sender becomes the command owner. That grants owner-only command and
approval authority, beyond permission to send a DM. Review the intended owner
configuration first; do not approve an untrusted sender. A Control UI approval
presents owner elevation separately. Pairing grants DM access; group access
has separate rules.

**4.** Have A send `/status` again and verify the reply and the expected sender and
session in the Gateway's channel diagnostics. Have B send the same harmless
DM: in pairing mode expect a pairing challenge and an unapproved pending
request, not normal agent access. Verify B's ID remains pending and that its
request was not processed as an authorised session; do not approve it. A
lack of a reply alone is inconclusive, since transport, routing or provider
failures can also suppress replies. If the Gateway cannot confirm approval,
inspect pending requests and the allowlist before retrying. Do not infer
success from a transport-level HTTP 200: it can mean only that a message was
delivered to the bot endpoint, not that OpenClaw authorised its sender.

For this version, `openclaw pairing list telegram --json` exposes pending IDs;
inspect the authorised sender store using the supported status/Control UI for
that installation. Before moving beyond a harmless status check, validate the
model provider, workspace, tool policy and any real-world side effects. Other
channels use different credentials and policies; start from the official
[channel documentation](https://docs.openclaw.ai/channels) rather than copying
Telegram settings to them.

**What was actually tested:** in a network-isolated container, OpenClaw
2026.12.4 and the official Crabline 0.2.3 Telegram mock used synthetic IDs and
credentials. Sender A first received a pairing challenge; after CLI approval,
its `/status` request was logged as completed and the mock recorded a status
reply. Sender B was delivered to the mock with HTTP 200, but received a pairing
challenge and remained pending; no completed B dispatch was observed. The
first approval also populated the empty command-owner list. No model was
configured, so the accepted reply was the built-in status command, not a
model-generated answer. This test did not use real Telegram or test group
messages, live provider credential handling, or end-to-end production delivery.
Real A/B verification above remains unperformed until dedicated credentials and
identities are available. See [Crabline's Telegram mock](https://github.com/openclaw/crabline/blob/v0.2.3/README.md).

## Models, Providers, and Failover

A model reference has the form `provider/model`. It chooses a provider and model; it does not by itself decide the low-level agent runtime. The primary model normally comes from `agents.defaults.model.primary`, and configured fallbacks are tried in order. Authentication-profile rotation happens inside a provider before OpenClaw advances to the next model.

Fallback execution is initiated for the current turn, but an automatically selected fallback can remain the active automatic session state across later turns while the original primary is reprobed. Explicit user model choices are intentionally strict, so a visible provider error can be preferable to an unexpected answer from a different model.

### Ollama: Use the Native API

OpenClaw's Ollama provider uses Ollama's native API, not the OpenAI-compatible `/v1` endpoint. In a Podman Gateway container, `127.0.0.1` means the Gateway container itself, not the host running Ollama. Point the provider at a host or LAN address reachable from the container. For runtimes that provide it, `host.containers.internal` is a useful starting point:

```json5
{
  models: {
    providers: {
      ollama: {
        baseUrl: "http://host.containers.internal:11434",
        api: "ollama",
        apiKey: "ollama-local"
      }
    }
  },
  agents: {
    defaults: {
      model: {
        primary: "ollama/gemma4",
        fallbacks: ["ollama/qwen3.5"]
      }
    }
  }
}
```

Do not append `/v1` to that URL. OpenClaw documents that the compatibility endpoint can break tool calling and cause raw tool-call JSON to appear as plain text. Ensure Ollama listens on an interface the container can reach without exposing it more broadly than intended; test connectivity from the Gateway container. A non-loopback custom URL may also require explicit model configuration because automatic discovery is not guaranteed. Local or private Ollama hosts use the `ollama-local` marker; public Ollama Cloud endpoints require a real credential and should use the dedicated cloud provider path where appropriate.

The alias is a starting point, not a guarantee of an accepted provider route. [Podman](https://docs.podman.io/en/stable/markdown/podman-create.1.html) determines the host-gateway address from the network configuration and may omit the alias if it cannot determine one. With rootless Podman's default pasta networking, [OpenClaw's Podman guide](https://docs.openclaw.ai/install/podman#reaching-model-servers-on-the-host) says the alias normally resolves to `169.254.1.2`, a link-local address that its model-request SSRF guard can reject. If the provider reports a blocked private/internal address, inspect the alias from the actual Gateway container, for example with `podman exec <gateway-container> getent hosts host.containers.internal` when `getent` is available. Compare the result and Gateway logs with the installed OpenClaw and network configuration. A successful direct connectivity check alone does not establish that the guarded provider request is allowed.

For a trusted Ollama service, the documented first alternative is its reachable host LAN or tailnet address as the native `baseUrl`, keeping port `11434` and omitting `/v1`. Restrict Ollama's listening interface and firewall to intended clients; a LAN bind changes exposure. If the alias must be retained, OpenClaw documents the per-provider `models.providers.ollama.request.allowPrivateNetwork: true` opt-in. This relaxes private-network protection for that provider's requests, so use it only for a trusted endpoint and review reachable destinations and redirects; do not enable a broad browser or web-fetch bypass as a substitute. Its [Ollama advanced guide](https://docs.openclaw.ai/providers/ollama/advanced) also describes exact-origin restrictions for rootless Podman requests, so behaviour can depend on the provider path and version. After choosing a route, verify an actual model request and a tool call from the Gateway; the configuration and mitigations here have not been deployment-tested for this primer.

Onboarding can discover installed models and check tool support and context metadata. It does not automatically solve a model that is too small, lacks reliable tool calling, or cannot hold the working context of your task.

### Generic OpenAI-Compatible Providers

LM Studio, vLLM, LiteLLM, and many hosted gateways expose OpenAI-compatible endpoints. The provider configuration is not interchangeable with Ollama's native configuration: use the endpoint and API mode documented by the service, then verify one real tool call before trusting the integration.

### Choosing a Local Model

For an agentic workload, evaluate more than tokens per second:

- tool-call schema reliability;
- context window under accumulated tool results;
- first-token latency and long-context prefill;
- memory and video random-access memory (VRAM) pressure during key-value-cache growth;
- recovery behaviour when the model service restarts.

Do not promise a fixed VRAM number for a model family. Quantisation, context length, vision support, batching, and backend version all change the footprint. Measure the exact model and settings on the hardware you intend to operate.

### Constrained Hardware

Partial GPU offload can make a local model usable on a laptop that cannot hold the full model in VRAM. The trade-off is lower throughput and a more complicated memory budget. The key-value cache can still consume significant VRAM as context grows even when model weights are split between GPU and central processing unit (CPU) random-access memory (RAM).

Start with a modest context window, measure memory during a long tool loop, and increase it only when the workload requires it. A nominal “64K context” setting is not free: it changes both latency and memory behaviour.

## OpenClaw and Hermes Agent Server

OpenClaw and Hermes are frequently compared because both can power a self-hosted assistant. The precise comparison is OpenClaw Gateway versus the server surfaces of Hermes Agent. Hermes is not merely a model backend, and “Hermes Server” is not one single process in the official terminology.

Hermes has at least three relevant long-running modes:

1. `hermes gateway` connects messaging platforms, runs sessions, and handles scheduled jobs.
2. The API server, enabled through `API_SERVER_ENABLED=true` and protected with `API_SERVER_KEY`, exposes an OpenAI-compatible HTTP API on port `8642` by default.
3. `hermes serve` is a headless backend for the desktop application's JSON-RPC/WebSocket interface, commonly listening on port `9119`.

The table compares OpenClaw Gateway and Hermes Agent across control, state, execution, messaging, and model-routing responsibilities.

| Dimension | OpenClaw Gateway | Hermes Agent server surfaces |
|---|---|---|
| Primary role | Multi-channel Gateway and agent control plane | Agent runtime exposed through messaging, HTTP API, or desktop backend |
| Main control transport | Typed WebSocket API, Control UI, CLI, nodes | OpenAI-compatible HTTP API; `hermes serve` JSON-RPC/WebSocket; messaging adapters |
| Default local web surface | Control UI on `127.0.0.1:18789` | API server on `127.0.0.1:8642`; desktop backend commonly on `9119` |
| Durable state | `~/.openclaw` configuration, SQLite databases, sessions, auth, workspaces, and agent state | `~/.hermes` config, secrets, profiles, memories, skills, cron, sessions, logs, and `state.db` |
| Execution boundary | Sandbox is off by default; Docker, Podman, Secure Shell (SSH), or OpenShell can be selected for tools | Local, Docker, SSH, Singularity, Modal, Daytona, Vercel Sandbox, or other configured backends |
| Messaging | Channel plugins owned by the Gateway | A separate `hermes gateway` process connects many messaging platforms |
| Model routing | Provider/model refs, auth-profile rotation, configured fallbacks | Provider configuration and model profiles; routing is configured in Hermes |

Neither product becomes safe merely because its HTTP port is bound to localhost. Both can run commands, read files, use credentials, and access external services. Choose the system whose session, plugin, memory, and execution model matches your workflow, then secure its actual trust boundaries.

### When to Use OpenClaw

Choose OpenClaw when one Gateway serving many channels, device nodes, WebChat, and a typed control-plane protocol are central requirements. Its Podman workflow is also attractive when you want the Gateway container and host CLI to have distinct roles.

### When to Use Hermes Server

Choose Hermes when you want the Hermes Agent runtime's built-in memory, skills, toolsets, profiles, and messaging gateway, or when you want to attach Open WebUI or another OpenAI-compatible frontend directly to a tool-using Hermes backend.

### Combining Them

An OpenAI-compatible Hermes API can look like a model endpoint to another system, but that does not mean the two systems share sessions or tool policy. This is an experimental generic OpenAI-compatible integration pattern, not a documented supported OpenClaw-plus-Hermes pairing. Hermes returns a tool-using agent's final response; it is not a plain inference server. If OpenClaw sends a request to Hermes, decide explicitly which system owns tool execution, memory, authorisation, and the user-visible session. Avoid building two independent agents that both believe they own the same terminal or credentials.

## Tool Sandboxing and Containment

OpenClaw separates Gateway placement from tool placement. The Gateway can run in a Podman container while tool execution uses a distinct Podman sandbox, or the Gateway can run on the host while tools use a container. Sandboxing is off by default; the relevant settings are `mode`, `scope`, and `backend`.

The useful starting point for a multi-channel assistant is to sandbox all sessions unless you have deliberately trusted the main-session routing:

```json5
{
  agents: {
    defaults: {
      sandbox: {
        mode: "all",
        scope: "session",
        backend: "podman",
        workspaceAccess: "none"
      }
    }
  }
}
```

`non-main` protects group and channel sessions only when those messages do not converge on the main session; direct messages commonly do converge there. Use `all` when channel input is not fully trusted. `scope: "session"` gives each sandboxed session its own runtime; `scope: "agent"` shares one sandbox across that agent's sandboxed sessions. A Podman sandbox also requires the sandbox image, a compatible host-Podman connection, and consistent host-path mounts; browser sandboxing remains Docker-only. Remember that elevated tools can bypass the sandbox, and that the Gateway itself remains outside the tool sandbox.

The Gateway bootstrap above does not by itself set up this separate sandbox. From the OpenClaw checkout, build the default image in the Podman store used by the sandbox engine with `podman build -t openclaw-sandbox:trixie-slim -f scripts/docker/sandbox/Dockerfile .`.

For a containerised Gateway, follow the [Podman backend instructions](https://docs.openclaw.ai/gateway/sandboxing/podman-backend), including their Podman-outside-of-Podman constraints, before enabling the example. The Gateway needs a compatible Podman client and a supported connection to the engine; the state root and workspace must be mounted at consistent host paths, with the workspace configured using its host absolute path. Build the image in that engine's store. The engine host also needs the Podman init helper, normally `catatonit`. Alternatively, run the Gateway on the host and use its local Podman engine for the tool sandbox.

Engine access gives the Gateway authority over containers and their mounts; it is not a boundary against a compromised Gateway. Keep the engine socket, connection material and any SSH identity out of agent sandboxes. The example explicitly selects `workspaceAccess: "none"`: the agent workspace is not exposed, and the sandbox gets a separate writable workspace. See the [workspace access reference](https://docs.openclaw.ai/gateway/sandboxing/workspace-access) before selecting `ro` or `rw` instead.

Test the policy in a disposable conversation routed to the intended agent. After its first tool call, identify its full session key from the session view or `openclaw --container openclaw sessions --all-agents --json`; correlate the agent and conversation, rather than assuming a direct message has a separate session. Use that key in the following commands, replacing the example key with the actual value:

```bash
openclaw --container openclaw sandbox explain --session 'agent:main:example'
openclaw --container openclaw sandbox list
```

For a host Gateway, omit `--container openclaw`. Check the explanation's effective backend, workspace access, host workspace, runtime workdir, mounts, tool policy and elevated-tool gates. In the list, locate the runtime associated with the test session and check its config match. The explanation describes current policy; an existing runtime can retain older settings. A missing runtime, mismatch, unexpected mount or failed tool call needs investigation before untrusted use.

If the runtime is stale, preserve any needed workspace data first. Stop the Gateway through its service owner and wait for it to release state ownership: recreation requires exclusive offline ownership. The `--container openclaw` wrapper executes inside the running Gateway container, so it cannot run after that container has stopped. Use an offline maintenance environment with the same OpenClaw release, state directory and paths, engine connection and permissions; a host CLI is suitable only when it actually shares those settings. Follow the [sandbox CLI reference](https://docs.openclaw.ai/cli/sandbox) and your deployment's owner instructions to establish that environment. With `scope: "session"`, select the exact scope key shown by `sandbox list`, review the preview and confirm only that runtime. Do not guess a key or use `--all` as a shortcut. If the maintenance environment cannot be established, stop and resolve that mismatch before recreating anything. Restart the Gateway, use the same test session, then repeat the explanation and list checks. The next use creates a runtime with current configuration; other backends and scopes can have different data consequences.

Once the checks agree, ask the agent in that session to create a uniquely named test file using exclusive creation, rather than overwriting an existing file. For example, a shell command `mktemp ./sandbox-test.XXXXXXXX` creates a new file and reports its path; write and read a marker using that returned path. Check the name and contents before removing only that file. For this `none` example, expect it in the private sandbox workspace, not the agent workspace. The explanation reports the effective host workspace and runtime workdir; inspect the returned filename there, or use that session's Files view. Default private workspaces are under `~/.openclaw/sandboxes`, but use the reported path rather than guessing it. A disposable conversation may still resolve to an existing session; a successful response alone does not prove isolation. With `rw`, `/workspace` maps to the agent workspace, so an equivalent write changes that workspace; `ro` exposes the agent workspace at `/agent` read-only.

For higher assurance, remove unnecessary workspace mounts, keep network access constrained, use deny-by-default tool policy for exposed channels, and test the exact operations the assistant is allowed to perform. A sandbox reduces blast radius; it does not turn unreviewed prompts into a formal security proof.

## Operational Reference

### Security Checklist

1. Keep Gateway and bridge ports on loopback by default.
2. Use pairing or explicit allowlists for every messaging surface.
3. Require mentions in group chats unless the group is fully trusted.
4. Keep tokens in the OpenClaw state environment file or a supported secret store, never in committed configuration.
5. Enable all-session sandboxing before exposing channels. Use non-main mode only after verifying that every conversation requiring isolation routes outside the main session.
6. Review workspace mounts and elevated-tool permissions as a single policy.
7. Run `openclaw doctor` after upgrades or configuration migrations.
8. Back up `~/.openclaw` before changing provider, channel, or agent state.
9. Test recovery from a provider outage and a container replacement.

### Troubleshooting Order

Start at the outside and move inward:

1. **Reachability:** Is the Gateway process running, and is the expected port bound?
2. **Authorisation:** Does the caller have a valid token, pairing, or allowlist entry?
3. **Session:** Did the message route to the expected agent and session key?
4. **Provider:** Can the selected model authenticate and answer a minimal request?
5. **Tool policy:** Is the requested tool enabled and permitted in this session?
6. **Execution:** Did the sandbox or host backend run the command in the expected directory?
7. **State:** Did the result persist to the mounted configuration, workspace, and session directories?

When tool calls arrive as plain text, inspect the provider API mode first. When a container restart loses configuration, inspect mounts and paths before re-running onboarding.

### Exposure Profiles

This matrix compares the controls to apply at each exposure level, from local development to public reachability.

| Control | Local development | Trusted home or tailnet | Publicly reachable |
|---|---|---|---|
| Published ports | Loopback | Loopback plus controlled tailnet access | Authenticated proxy or tailnet; no raw Gateway port |
| Channel access | One known user | Pairing plus allowlists | Strict allowlists and monitoring |
| Sandbox | All sessions until routing is verified | All sessions, or non-main only after verifying routing | All sessions, narrow tool policy |
| Workspace | Deliberate read/write | Prefer narrow mounts | None by default |
| Model fallback | Simple | Explicit chain | Explicit chain plus outage monitoring |
| Backups | Manual | Scheduled local | Scheduled encrypted off-host copies |

## Runbooks

### Deterministic Bring-Up

From the OpenClaw repository root, run:

```bash
./scripts/podman/setup.sh
./scripts/run-openclaw-podman.sh launch
./scripts/run-openclaw-podman.sh launch setup
openclaw --container openclaw gateway status --deep
openclaw --container openclaw doctor
openclaw --container openclaw models list
```

Use [Bring Up One Telegram DM Channel](#bring-up-one-telegram-dm-channel) to check one channel and its access boundary. Then send one normal request, perform one deliberately harmless tool call, and confirm the result appears in the expected workspace. Only then add additional channels, nodes, or providers.

### Backup and Isolated Restore {#backup}

The following route uses the [OpenClaw backup documentation](https://docs.openclaw.ai/install/backups) as checked on 7 December 2026. Restore is version-dependent: the upstream 2026.8.1 release introduced staged archive restore. Use the same tested OpenClaw release for creation and recovery, record `openclaw --version`, and check that `openclaw backup restore --help` is available. The example assumes the default state and workspace mount, a SQLite-backed installation and an image containing the CLI. External workspaces, custom agent roots, PostgreSQL and other mounts need the additional source and recovery steps in the official documentation; inspect the backup manifest and its coverage before relying on it.

Stop the Gateway through its service owner before this drill and keep it stopped until the original deployment is deliberately restarted. On the **host**, set `STATE` to the actual host state directory and `IMAGE` to the exact Gateway image. `BACKUP_DIR` must be a private host directory outside the state and agent directories, on a filesystem with room for both the archive and the uncompressed restore. Use the same user mapping and mount destinations as the Gateway; add SELinux `:Z` labels if required. The commands below run the CLI **inside** a disposable container; `/backup` is the explicit host bind mount, so the resulting archive survives container removal. Do not mount the Podman socket or publish ports.

```{=latex}
\newpage
```

```bash
STATE="$HOME/.openclaw"
IMAGE="openclaw:local"  # replace with the exact deployed image
umask 077
BACKUP_DIR="$(mktemp -d "${HOME}/openclaw-drill.XXXXXXXX")"
podman run --rm --network=none --userns=keep-id \
  --user "$(id -u):$(id -g)" -e HOME=/home/node \
  -v "$STATE:/home/node/.openclaw:rw" \
  -v "$BACKUP_DIR:/backup:rw" "$IMAGE" openclaw --version
podman run --rm --network=none --userns=keep-id \
  --user "$(id -u):$(id -g)" -e HOME=/home/node \
  -v "$STATE:/home/node/.openclaw:rw" \
  -v "$BACKUP_DIR:/backup:rw" "$IMAGE" \
  openclaw backup create --output /backup/state.tar.gz --verify
```

Confirm that `"$BACKUP_DIR/state.tar.gz"` exists on the host and that verification passed; record its checksum with `sha256sum "$BACKUP_DIR/state.tar.gz"`. This checksum supports later comparison but does not authenticate the archive. Keep the archive and restored files access-controlled: they can contain credentials and private conversations. Do not copy live SQLite files with raw `tar`, since committed data may still be in the WAL.

Restore only an archive you trust. The target below does not exist yet; OpenClaw refuses a non-empty target and verifies the archive before extraction. It retains a manifest and payload under an archive root, rather than producing a ready-to-start state directory:

```bash
podman run --rm --network=none --userns=keep-id \
  --user "$(id -u):$(id -g)" -e HOME=/home/node \
  -v "$STATE:/home/node/.openclaw:rw" \
  -v "$BACKUP_DIR:/backup:rw" "$IMAGE" \
  openclaw backup restore /backup/state.tar.gz --target /backup/restored
```

Inspect the restored `manifest.json` under `"$BACKUP_DIR/restored"` to locate the state, configuration, workspace and agent assets; do not infer their paths from the archive filename. Check the expected files and ownership using the same container user mapping, and compare a known harmless workspace marker with its original. A successful extraction is a staging test, not proof that the deployment can start or that the archive is authentic. The staging tree contains secrets and must be protected like the archive.

Activation is a separate offline recovery operation: stop every writer, retain the original state, and use the manifest to place the restored state and any separately configured assets at their intended paths, or point `OPENCLAW_STATE_DIR` to the recovered state asset. Adjust custom paths and mount settings consistently, check ownership, and run `openclaw doctor` against the recovered state before starting its Gateway. Never run the original and restored Gateways concurrently against the same identity or channels. Restoring rolls approvals and delivery state back; review them before reconnecting channels, and expect some credentials to need relinking. Plugin dependencies and generated plugin-skill links require the upstream recovery steps. For a drill, leave the original deployment intact and restart it only after the staging checks; do not activate the recovered copy against live channels.

A synthetic drill on 7 December 2026 used OpenClaw 2026.12.4 to create and verify an archive, restore its state to staging, and start a copied recovered state in a network-disabled container. A workspace marker survived and Gateway health succeeded. `doctor --non-interactive` completed with warnings about the missing model and a plaintext synthetic token; the Gateway also warned about unavailable systemd delegation and a failed remote model refresh. The archive contained no SQLite snapshots or provider credentials, no real channels were connected, and the test used an npm installation in a Node container rather than the deployed Gateway image. It therefore does not establish that a particular production backup or deployment can be recovered.

### Validate After Restore

After an actual recovery has been activated and its Gateway started, run these checks against that deployment:

```{=latex}
\vspace{0.5\baselineskip}
```

```bash
openclaw --container openclaw doctor --lint --json
openclaw --container openclaw gateway status --deep
openclaw --container openclaw models list
```

Send a test message through the Control UI before reconnecting every external channel. This isolates a state or provider problem from a channel-authentication problem.

## Further Reading

- [OpenClaw documentation](https://docs.openclaw.ai/)
- [OpenClaw installation](https://docs.openclaw.ai/install)
- [OpenClaw Podman deployment](https://docs.openclaw.ai/install/podman)
- [Gateway architecture](https://docs.openclaw.ai/concepts/architecture)
- [Models and model selection](https://docs.openclaw.ai/concepts/models)
- [Model failover](https://docs.openclaw.ai/concepts/model-failover)
- [Ollama provider](https://docs.openclaw.ai/providers/ollama)
- [Sandboxing](https://docs.openclaw.ai/gateway/sandboxing)
- [OpenClaw repository](https://github.com/openclaw/openclaw)
- [Hermes Agent documentation](https://hermes-agent.nousresearch.com/docs/)
- [Hermes API server](https://hermes-agent.nousresearch.com/docs/user-guide/features/api-server/)
- [Hermes desktop and `hermes serve`](https://hermes-agent.nousresearch.com/docs/user-guide/desktop)

## Closing Perspective

OpenClaw becomes dependable when you stop treating it as a chat window and start treating it as a small distributed system. The Gateway owns connectivity and state; the model proposes reasoning and actions; the tool boundary decides what can happen; the operator owns secrets, access, and recovery.

Rootless Podman is useful because it makes those boundaries visible. It does not remove the need for channel authorisation, sandbox policy, backups, or upgrade testing. If you can name the process, state directory, port, credential, and execution target for every part of your setup, you are operating OpenClaw rather than merely hoping it works.
