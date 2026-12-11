# Hermes Agent Server: An Operations-First Primer

## What You Are Operating

Hermes Agent is easy to misclassify. It is described as a personal AI assistant, a coding agent, a messaging bot, a desktop application, an OpenAI-compatible server, and a self-improving agent runtime. Those descriptions point at real parts of the project, but they do not describe the same process. The most expensive operational mistakes come from treating the commands as interchangeable.

This primer resolves that ambiguity first. `hermes gateway` is the long-running messaging gateway. The OpenAI-compatible API server is an HTTP interface that normally listens on `127.0.0.1:8642` when enabled and is normally started alongside the gateway. `hermes serve` is the headless JSON-RPC/WebSocket backend used by Hermes Desktop and remote desktop-style clients; it is commonly reached on port `9119`. These are related Hermes surfaces, but starting one does not automatically start the others.

The official project is [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent), documented at [hermes-agent.nousresearch.com](https://hermes-agent.nousresearch.com/docs/). Hermes changes quickly, so treat command help and the linked upstream pages as the authority when a local installation disagrees with an example here.

### What This Primer Covers

You will learn how its processes fit together, how to install and configure one safe profile, where it keeps state, how providers, models, memory, skills, profiles, and terminal backends work, and how to operate it safely. You will also get runnable examples for the three server surfaces, container deployment patterns, backup and recovery runbooks, and a comparison with OpenClaw.

The emphasis is on the operational boundary: what receives input, what chooses a model, what can execute commands, what persists, and what must be protected.

### What This Primer Is Not

This is not a model benchmark, a complete catalogue of every messaging adapter, or a replacement for provider documentation. Hermes Agent is not the same thing as the [Nous Hermes model family](https://huggingface.co/NousResearch); here, “Hermes” means the agent runtime and its server surfaces. The examples assume a technically literate operator who can read shell commands, YAML, and HTTP requests. They do not assume that a model can safely execute any action it proposes: tool policy, filesystem permissions, network exposure, and human approval remain your responsibility.

*Verified against primary sources for all sections; unverified claims are flagged inline.*

### What Hermes Agent Is Used for

Hermes Agent is an open-source, tool-using agent runtime from Nous Research. It puts a model in a loop with tools, persistent instructions, session history, skills, and optional memory providers. You can use it interactively in a terminal, expose it through a desktop application, connect it to messaging platforms, or embed it behind an OpenAI-shaped HTTP client.

The important mental model is not “a chatbot with many frontends.” It is “one agent runtime with several ingress and control surfaces.” A Telegram message, a CLI prompt, an OpenAI-compatible request, and a Desktop chat can all reach an agent configured with the same profile, but each surface has a different protocol, lifecycle, authentication story, and set of assumptions about the caller.

### Common Tasks

Hermes can draft and revise documents, inspect repositories, run development commands, search the web, use browser or computer-use tools, remember compact user preferences, follow procedural skills, and send results back through a messaging channel. A profile can be shaped into a coding assistant, research assistant, homelab operator, customer-support bot, or narrowly scoped internal worker.

The value increases when the task has continuity. A one-shot completion does not need session storage, a profile, or a gateway. A coding assistant that should remember repository conventions, use the same terminal workspace, and answer from Telegram does.

### The Boundaries That Matter

Hermes is not a model server in the sense of Ollama, vLLM, or llama.cpp. It consumes providers and model endpoints; it does not replace the inference engine behind them. It can expose an OpenAI-compatible API, but that does not mean it serves model weights or becomes a general-purpose inference router.

Hermes is not only a desktop UI. Desktop launches or connects to a headless `hermes serve` backend. The Electron/React surface is a client of that backend, not the agent runtime itself.

Hermes is not the messaging gateway. The gateway is one long-running process within the larger system. Running `hermes serve` will not connect Telegram or Discord; running `hermes gateway` will not make the Desktop JSON-RPC backend appear on port 9119.

Hermes is not a security boundary by itself. Model output is untrusted input. The terminal backend, OS account, container permissions, API bind address, messaging allowlists, and review gates determine the blast radius.

### Choose a Surface and Starting Setup

Use this table when someone says “the Hermes server” to distinguish which process and protocol a client needs. Each surface exposes a different part of the runtime.

| Surface | Process | Transport | Typical client | Distinct from |
|---|---|---|---|---|
| Messaging gateway | `hermes gateway` | Messaging adapters | Telegram, Discord, Slack, WhatsApp | Desktop backend |
| OpenAI-compatible API | Gateway with API enabled | HTTP, usually `:8642` | Open WebUI, SDKs, automation | Model inference; Desktop WebSocket |
| Headless backend | `hermes serve` | JSON-RPC/WebSocket, usually `:9119` | Hermes Desktop | Messaging adapters |

The [official API Server guide](https://hermes-agent.nousresearch.com/docs/user-guide/features/api-server/) documents the HTTP surface. The [Desktop guide](https://github.com/NousResearch/hermes-agent/blob/main/website/docs/user-guide/desktop.md) describes the headless `hermes serve` process and its `tui_gateway` JSON-RPC/WebSocket API. The [gateway internals guide](https://github.com/NousResearch/hermes-agent/blob/main/website/docs/developer-guide/gateway-internals.md) describes the messaging process.

#### A Common Failure Sequence

Suppose Desktop says it cannot connect, but Telegram works. Do not restart the Telegram gateway repeatedly: inspect the `hermes serve` process, its port, its authentication, and the Desktop connection target. Conversely, if Desktop works but Telegram is silent, inspect `hermes gateway status`, platform credentials, pairing, and adapter logs. If Open WebUI reports connection refused on `8642`, check that the API server is enabled and that you did not start only `hermes serve`.

The port numbers are defaults and conventions, not a substitute for observing the process startup line. Profiles and container deployments can require distinct API ports. A Desktop backend may choose an available port when launched by the app. Always use the printed readiness line or the configured bind address as the final answer.

### Choose a Starting Setup

#### Start Small

Start with the CLI or terminal UI on one machine, one profile, one provider, and the local terminal backend. This gives you a small failure surface while you learn how the agent uses tools, writes memory, and edits skills. It is the right place to establish a safe working directory and decide whether local execution is acceptable.

#### Add a Client or Channel Deliberately

Hermes Desktop provides a richer chat surface while `hermes serve` owns the agent runtime. The backend can be local or remote. A remote setup commonly runs `hermes serve` on a server reachable over a private network or VPN, while the desktop client connects to its JSON-RPC/WebSocket endpoint. Messaging remains separate: start a gateway independently if you also want Telegram or Discord.

#### Select the Right Expansion

The API server lets an existing OpenAI-shaped client use Hermes as an agent backend. The gateway connects messaging adapters and scheduled jobs. A profile separates credentials, identity, skills, memory, sessions, cron jobs, and gateway state. Add each deliberately: a bot that can run shell commands is not safe merely because its chat channel is private.

### Hermes Architecture in One Mental Model

Think in layers: client surface, transport, agent loop, provider, tools, and state.

The client surface is the command-line/terminal user interface (CLI/TUI), Desktop, dashboard, messaging adapter, or API client. The transport layer turns that interaction into a local call, HTTP request, platform event, or JSON-RPC/WebSocket message. JSON-RPC is a request/response protocol; WebSocket is the persistent connection that carries it for Desktop clients. The agent loop assembles instructions and history, chooses a provider/model, asks for the next step, validates tool calls, executes approved tools, and repeats until it can answer. The provider layer handles model authentication and protocol differences. The tool layer includes terminal execution, web and browser capabilities, file operations, skills, memory, MCP integrations, and platform-specific actions. The state layer persists configuration, credentials, sessions, memory, skills, logs, and profile metadata.

This model prevents category errors. A malformed tool call is usually a provider/model or tool-schema issue, not a gateway-port issue. A message from an unknown Telegram user is an authorisation issue, not a memory issue. A Desktop connection refusal is a backend lifecycle or network issue, not proof that the model provider is down.

\newpage

#### The Process Relationships

The normal relationships between clients, Hermes surfaces, and the agent runtime are:

```{.mermaid caption="Hermes client surfaces connect to distinct server processes and a shared agent runtime"}
flowchart LR
    cli["CLI / TUI"] --> runtime["Agent runtime"]
    apiClient["OpenAI client"] -->|HTTP| api["API server"]
    message["Messaging platform"] --> gateway["hermes gateway"]
    desktop["Hermes Desktop"] -->|JSON-RPC over WebSocket| serve["hermes serve"]
    api --> runtime
    gateway --> runtime
    serve --> runtime
    runtime --> model["Provider / model"]
    runtime --> tools["Tools and terminal backend"]
    runtime --> state["Profile-scoped state"]
```

The gateway and `serve` share runtime concepts and state conventions, but they are separate long-running surfaces. A server may run both, but do not infer that one command supervises the other unless your service manager or container definition explicitly does so.

## Install and Prove One Local Run

The supported installation path is documented in [Installation](https://hermes-agent.nousresearch.com/docs/getting-started/installation). On non-Windows systems the installer expects Git; Linux installs may also need `curl` and `xz-utils`. The installer provisions its managed Python and Node-related dependencies rather than asking you to build a hand-maintained system environment.

Run the official installer from a shell you trust. If you prefer to inspect downloaded scripts before execution, fetch the script to a temporary file, read it, and then run it according to the upstream instructions.

```bash
curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash
```

For a headless host that does not need browser automation, the official installer supports skipping the browser setup:

```bash
curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash -s -- --skip-browser
```

Verify the launcher before configuring a provider:

```bash
hermes --version
hermes doctor
```

<!-- PDF page breaks keep command introductions with their examples. -->

\newpage

The interactive setup wizard covers model, terminal, gateway, tool, and agent configuration. The Portal path is the shortest way to configure a provider plus the Nous tool gateway when you have a Portal account:

```bash
hermes setup --portal
```

For a deliberately constrained first run, choose the Blank Slate setup when the wizard offers it. It starts with the minimum provider/model, file-operations, and terminal toolsets; web, browser, code execution, memory, delegation, cron, skills, plugins, and MCP remain disabled until you opt in. Hermes requires a model context window of at least 64K tokens.

For a more targeted setup, use the surface-specific commands:

```bash
hermes model
hermes config set terminal.backend docker
hermes gateway setup
hermes tools
```

The TUI is the recommended interactive surface. Establish four facts before enabling a gateway or remote client: which profile is active, which provider/model answers a simple prompt, where terminal commands execute, and whether sessions resume.

```bash
hermes --tui
```

Use a harmless, observable prompt such as “Reply with the active profile and configured model; do not run a command.” If tools are enabled, perform a read-only check and inspect the configured backend and working directory yourself. Then close the session and verify persistence:

```bash
hermes --continue
hermes sessions list
```

If this acceptance test fails, fix the provider, profile, or session configuration before adding messaging, API, Desktop, or automation surfaces.

### Source Checkout for Development

If you are modifying Hermes itself, use the [repository's development instructions](https://github.com/NousResearch/hermes-agent) and its managed environment. A source checkout is not the same as a production installation: the installed launcher must use the project virtual environment, and updates may alter both Python and Node dependencies. Run `hermes doctor` after changes and pin the commit or image tag for reproducible deployments.

## Configure Providers and Durable State

The default Hermes home is `~/.hermes`. A profile changes the effective home through `HERMES_HOME`; the same layout then appears under `~/.hermes/profiles/<name>/`. The [Configuration guide](https://hermes-agent.nousresearch.com/docs/user-guide/configuration/) gives the current directory map.

```text
~/.hermes/
|-- config.yaml       # non-secret behavior and model/tool settings
|-- .env              # API keys, bot tokens, and other secrets
|-- auth.json         # OAuth/provider credentials when used
|-- SOUL.md           # primary identity and operating instructions
|-- memories/         # MEMORY.md and USER.md
|-- skills/           # bundled, installed, and agent-created skills
|-- sessions/         # session data and transcripts
|-- state.db          # canonical SQLite session/state store where present
|-- cron/             # scheduled job definitions and state
|-- logs/             # agent, gateway, and error logs
`-- profiles/         # named profile homes
```

The exact tree grows with enabled features. Desktop themes, desktop plugins, TUI widgets, browser caches, checkpoints, knowledge stores, and tool-specific state can also live below the Hermes home. Back up the actual home rather than relying on a hand-written list.

Keep the separation simple: secrets belong in `.env` or the platform's secret mechanism; ordinary behaviour belongs in `config.yaml`. On Linux, restrict the active Hermes home and any credential files that exist, then inspect their modes and owners:

```bash
(
  set -e
  hermes_home="${HERMES_HOME:-$HOME/.hermes}"
  chmod 700 "$hermes_home"
  stat -c '%a %U:%G %n' -- "$hermes_home"
  for file in "$hermes_home/.env" "$hermes_home/auth.json"; do
    if [ -L "$file" ]; then
      printf 'Inspect credential symlink before changing it: %s\n' "$file" >&2
      exit 1
    fi
    if [ -e "$file" ]; then
      chmod 600 "$file"
      stat -c '%a %U:%G %n' -- "$file"
    fi
  done
)
```

Absent optional files are skipped. A failed `chmod` or `stat` stops this subshell visibly; it does not undo earlier changes. Confirm that the home shows mode `700`, each present credential file shows `600`, and their owners are the intended service account. Resolve ownership or access errors before continuing; do not suppress them. The example uses GNU `stat`; check the equivalent command on other systems.

Do not confuse `HERMES_HOME` with the operating-system `HOME`. `HERMES_HOME` selects the Hermes profile and therefore its config, memory, sessions, skills, logs, and gateway state. Host terminal subprocesses normally retain the real OS user's `HOME` so `git`, `ssh`, `gh`, npm, cloud CLIs, Claude Code, and Codex can find existing credentials. Set `terminal.home_mode: profile` only when you intentionally want a separate subprocess home, and then initialise those credentials inside the profile home.

### Providers and Models

Hermes separates the agent runtime from the provider that supplies model inference. Providers can be hosted APIs, Nous Portal, OpenAI-compatible endpoints, local model servers, or provider-specific integrations. The exact provider list changes; use the [current model configuration guide](https://hermes-agent.nousresearch.com/docs/user-guide/configuring-models/) and `hermes model` for the live inventory.

\newpage

The setup wizard is safer than guessing provider-specific YAML keys. For a generic environment-based setup, use a trusted editor to add `OPENAI_API_KEY` and `OPENAI_BASE_URL` to the active profile’s private `.env`; do not paste a real key into a shell command. Set the base URL there to `https://api.example.test/v1` for the illustrative endpoint below, substituting your actual provider endpoint in both places. Then configure the non-secret settings:

```bash
hermes config set model.provider custom
hermes config set model.base_url https://api.example.test/v1
hermes config set model.default model-name
hermes doctor
```

The provider, endpoint and model are separate settings. `custom` is the upstream provider for an arbitrary OpenAI-compatible endpoint; `OPENAI_BASE_URL` alone does not select that endpoint for the bare custom route in the checked upstream revision. The example sets `model.base_url` explicitly and pairs `OPENAI_API_KEY` with the same origin in `OPENAI_BASE_URL`. Existing `model.api_key`, named-provider credentials, a `CUSTOM_BASE_URL` override, or a credential pool can change what is used; inspect the active configuration and use `hermes model` when changing an existing profile. Do not print a real key in logs or commit `.env`. See the [provider runtime guide at revision `8931931`](https://github.com/NousResearch/hermes-agent/blob/8931931c8740d7acf71c207f2803eedd361c23af/website/docs/developer-guide/provider-runtime.md) and check the installed version before relying on precedence.

For local OpenAI-compatible servers, keep the endpoint on loopback until you have deliberately designed authentication and network access. LM Studio commonly uses `http://127.0.0.1:1234/v1`; vLLM and SGLang often expose an OpenAI-shaped endpoint; configure its URL in `model.base_url` or through the provider wizard. A placeholder API key may still be required by the client library even when the local server ignores it.

Model selection affects more than prose quality. Tool-call formatting, context length, reasoning behaviour, latency, cost, vision support, and provider rate limits all affect the agent loop. A model that looks good on a chat benchmark can still fail because it emits invalid tool arguments or loses the current working directory after a long tool trace.

### Provider Fallback and Model Overrides

Configure a default model for normal work, then add a deliberate fallback policy if unattended operation matters. Test fallbacks by disabling the primary provider; do not assume a configured fallback is healthy just because its name parses.

OpenAI-compatible clients often send a hard-coded model such as `gpt-4o`. Hermes intentionally treats a bare model value conservatively on `/v1/chat/completions` and `/v1/responses`: unless direct model requests are enabled, the gateway can ignore that generic name and use its configured default. A request with an explicit Hermes provider, or Hermes-native run/session APIs, follows the documented routing rules. This avoids accidental provider bypass by clients that hard-code a model field.

The API server's `GET /v1/models` is intentionally minimal. It advertises the Hermes-facing model name that a frontend needs; it is not the complete provider/model picker. Hermes-aware clients can use `/api/model/options` for richer provider-aware metadata.

### Memory, Skills, and Durable State

Configuration, sessions, credentials, memory, skills, and logs all live under the active Hermes home. Treat that home as application state: back it up, restrict its permissions, and do not let independent writers share it casually.

#### Memory: Curated Continuity, Not an Infinite Transcript

Hermes has bounded built-in memory. The default memory files are `~/.hermes/memories/MEMORY.md` for durable agent notes and `USER.md` for user preferences. They are compact and injected as a snapshot at session start, not treated as an unlimited conversation transcript. The [Persistent Memory guide](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory/) documents the current limits and controls.

```yaml
memory:
  memory_enabled: true
  user_profile_enabled: true
  memory_char_limit: 2200
  user_char_limit: 1375
  write_approval: true
```

With `write_approval: true`, writes through the dedicated `memory` tool can prompt in an interactive session or be staged for review in messaging and background flows. This is a review gate for that tool, not a filesystem lock: generic file tools or terminal commands are not covered by this setting. Whether a different write actually succeeds depends on the enabled tools, their own guards, the backend and OS permissions. The [upstream configuration reference](https://github.com/NousResearch/hermes-agent/blob/7fdbad6db5c2a4ccc44018cbf3f5e23b018213c8/website/docs/user-guide/configuration.md) documents this distinction; verify the installed revision before relying on it.

Hermes also supports external memory provider plugins. The [Memory Providers guide](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory-providers/) describes providers such as Honcho, Mem0, Hindsight, OpenViking, Holographic, RetainDB, ByteRover, and Supermemory. Only one external provider is active at a time, while built-in memory remains active alongside it. External memory creates another availability, privacy, and backup dependency; document where the data lives before enabling it.

Do not run two agent processes against one Hermes home. Both can write memory, and each can load the other's writes into its next system prompt. Use profiles for independent agents and an external memory provider when deliberate sharing is required.

#### Skills: Procedural Knowledge With a Write Boundary

Skills are on-demand knowledge documents, normally `SKILL.md` files under `~/.hermes/skills/`. Hermes reads short descriptions cheaply and loads a skill's full procedure when the task needs it. This progressive disclosure pattern lets you add detailed workflows without injecting every instruction into every request.

The [Skills System guide](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills/) describes bundled, installed, external, and agent-created skills. External directories can be configured when a team maintains a shared skill tree:

```yaml
skills:
  external_dirs:
    - ~/.agents/skills
    - /home/shared/team-skills
```

External directories are not automatically read-only. If the Hermes process can write them, an agent-managed skill update can change them. For a higher-control profile, enable the skill write gate:

```yaml
skills:
  write_approval: true
```

This gate applies to writes through `skill_manage`; it does not itself gate generic file or terminal writes to the same paths. Other policy and filesystem controls can still block a particular write. Review pending changes with the documented `/skills pending`, `/skills diff`, `/skills approve`, and `/skills reject` commands. Treat skill content as executable policy: a malicious or careless skill can tell the model to exfiltrate secrets, weaken a terminal boundary, or approve a dangerous workflow.

## Set the Execution Boundary

The terminal backend determines where commands execute. Hermes currently supports local, Docker, SSH, Modal, Daytona, Vercel Sandbox, and Singularity/Apptainer backends. The [Terminal Backend section of Configuration](https://hermes-agent.nousresearch.com/docs/user-guide/configuration/) is the reference for options and optional dependencies.

This table contrasts where each backend runs commands and the isolation it provides.

| Backend | Execution location | Isolation posture | Good default use |
|---|---|---|---|
| `local` | The Hermes host | None beyond the OS account | Personal development with trusted prompts |
| `docker` | A persistent container | Namespaces, caps, resource controls | Unattended or untrusted tool loops |
| `ssh` | A remote host | Network and account boundary | Keep the gateway away from the work machine |
| `modal` / `daytona` / `vercel_sandbox` | Managed cloud workspace | Provider-managed sandbox | Ephemeral or scalable execution |
| `singularity` | High-performance computing (HPC) container | Cluster-compatible containment | Shared research/HPC environments |

The local backend is convenient and dangerous because a successful tool call is a real host command. Current upstream distinguishes a new CLI session, which starts from its launch directory, from gateway and cron sessions, which use `terminal.cwd` as configured. Resumed sessions and explicit workspace or worktree options can change the directory; inspect the effective session rather than assuming it. Backend and version affect the path actually seen by a tool. A working directory is a starting point, not an access-control boundary: run Hermes as a non-root account, restrict filesystem permissions, avoid broad mounts and do not place broad cloud credentials in the process environment.

For a container backend, start with a deliberately limited configuration:

```yaml
terminal:
  backend: docker
  cwd: /workspace
  timeout: 180
  docker_image: python:3.12-slim
  docker_mount_cwd_to_workspace: false
  docker_run_as_host_user: true
  docker_network: false
  container_persistent: false
  container_cpu: 2
  container_memory: 2048
```

The exact resource key names can evolve; check `hermes config` and the current guide before applying a large policy file. The [upstream security guide](https://github.com/NousResearch/hermes-agent/blob/7fdbad6db5c2a4ccc44018cbf3f5e23b018213c8/website/docs/user-guide/security.md) says dangerous-command checks are skipped for container backends at this revision. Do not treat those checks as an approval gate inside the container. A writable host mount can still change host files, and a forwarded credential or reachable service can still grant external access; isolation depends on the actual runtime configuration. Mounting the current working directory into `/workspace` is an explicit access grant. Only forward variables the terminal workload actually needs.

Before unattended use, inspect the enabled tools and effective config for the exact profile and backend. In a disposable workspace without secrets, ask the terminal tool to run read-only `pwd`, `id` and `test -w .` and compare the results with the intended runtime identity and mounts; inspect mount configuration and credential *names*, not secret values. These checks are a preflight, not a complete permission or approval test. Separately exercise the dedicated memory and skill review flows with disposable content, then verify the resulting pending, approve and reject behaviour in that version.

SSH can provide a cleaner boundary than local execution:

```yaml
terminal:
  backend: ssh
  cwd: /srv/hermes-work
```

```dotenv
TERMINAL_SSH_HOST=agent-worker.example.internal
TERMINAL_SSH_USER=hermes
TERMINAL_SSH_KEY=~/.ssh/hermes_agent_key
```

The gateway host then holds messaging and provider credentials while the worker host holds the project files. This does not make the model trusted; it limits where a bad command can run.

### Security Baseline

Use platform allowlists and pairing rather than `GATEWAY_ALLOW_ALL_USERS=true`. Keep API and dashboard listeners on loopback unless you have an authenticated reverse proxy or private network. Give every externally reachable API server a strong bearer key. Use dashboard authentication for a non-loopback bind; the current Docker documentation explicitly fails closed for an unauthenticated public dashboard, and the old insecure bypass is not a safe deployment mechanism.

Keep `.env`, `auth.json`, and backups private. Review skills and `SOUL.md` like code. Enable memory and skill write approval for unattended or multi-user deployments. Turn on tool-loop hard stops for gateways that cannot be watched interactively:

```yaml
tool_loop_guardrails:
  hard_stop_enabled: true
  hard_stop_after:
    exact_failure: 5
    idempotent_no_progress: 5
```

The model should never be the only approval layer for sending messages, deleting files, changing credentials, or modifying a deployment.

### Profiles: Separate Agents Without Separate Installs

A profile is an independent Hermes home. It gives a coding agent and a research agent different configuration, credentials, personality, skills, memory, sessions, cron jobs, and gateway state while sharing the installed runtime.

```bash
hermes profile create coder
hermes profile create researcher --description "Reads source and external docs, writes findings."

hermes -p coder setup model
hermes -p coder config set terminal.cwd /home/me/src
cd /home/me/src
hermes -p coder chat

hermes -p researcher config set terminal.cwd /home/me/research
cd /home/me/research
hermes -p researcher chat
```

Here the `terminal.cwd` values configure the gateway/cron starting directory; the explicit `cd` selects each CLI launch directory. Check the effective directory inside the actual backend, especially when using containers or remote hosts. The profile guide explains that profile commands use `HERMES_HOME` internally. The default profile is the root `~/.hermes`; named profiles live below `~/.hermes/profiles/`. `HOME` remains the OS account home by default, which is why two profiles can intentionally share normal CLI credentials unless you opt into `terminal.home_mode: profile`.

Profile gateways need deliberate lifecycle and port planning. A deployment may run separate gateway processes, each with its own port, or use the multiplexed multi-profile gateway and route named profiles through `/p/<profile>/` on one listener. In multiplexed mode, each named profile needs its own `API_SERVER_KEY`; the default profile's key is not accepted on a named-profile route. Do not assign one port per profile unless you are actually running separate listeners. The headless `serve` backend can also serve several profiles; do not assume that it gives every client a separate `8642` listener.

## Add One Ingress Surface

### Messaging Gateway: `hermes gateway`

The [Messaging Gateway guide](https://hermes-agent.nousresearch.com/docs/user-guide/messaging) describes a single background gateway that can connect configured adapters such as Telegram, Discord, Slack, WhatsApp, Signal, Matrix, email, Home Assistant, Microsoft Teams, and many others. The gateway owns platform connections, per-chat sessions, typing/streaming behaviour where supported, scheduled jobs, and outbound delivery.

Configure adapters through the wizard:

```bash
hermes gateway setup
hermes gateway start
hermes gateway status
```

For debugging, run it in the foreground:

```bash
hermes gateway
```

For a user-level service on a long-lived host, use the documented install path and enable lingering if the service account must run after logout:

```bash
hermes gateway install
loginctl enable-linger "$USER"
hermes gateway restart
```

The exact environment variable depends on the platform. Keep tokens in `${HERMES_HOME:-~/.hermes}/.env`, and use platform-specific allowlists or pairing. These controls decide who can reach the gateway; they do not replace the profile's tool and terminal policy. Ordinary chat from an allowed user can still reach every enabled tool. `hermes send` is a useful distinction: for many bot-token platforms it can call the platform REST endpoint directly and exit, so an inbound gateway process is not always required for an outbound one-shot message.

Do not expose the gateway's platform credentials to a second container that shares the same home. Do not run two gateways against one profile. Session files, memory, and gateway state are designed for one active writer.

### OpenAI-Compatible API

The API server is an HTTP adapter for applications that already speak the OpenAI format. It is not `hermes serve`, and it is not a replacement for `hermes gateway`. The current [API Server documentation](https://hermes-agent.nousresearch.com/docs/user-guide/features/api-server/) describes Chat Completions, Responses, run lifecycle endpoints, health checks, approvals, steering, and model discovery.

Use a trusted editor to set `API_SERVER_KEY` to a long, unique random hexadecimal key in the active profile’s private `.env`. Update any existing entry instead of adding a duplicate. Enable the API and start the gateway process that hosts it:

```bash
hermes config set API_SERVER_ENABLED true
hermes gateway
```

Test the endpoint from the same trusted host in Bash. Run the prompt first, enter the same hexadecimal key, then run the separate curl block. The shell sends the header to curl on standard input, not in its argument list:

```bash
read -r -s -p "API key: " API_SERVER_KEY; printf "\n"
```

After entering the key, run:

```bash
printf 'header = "Authorization: Bearer %s"\n' "$API_SERVER_KEY" | \
  curl --config - http://127.0.0.1:8642/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "hermes-agent",
    "messages": [{"role": "user", "content": "Reply with one short health check."}],
    "stream": false
  }'
unset API_SERVER_KEY
```

The main compatibility routes include:

```text
POST /v1/chat/completions     OpenAI Chat Completions, including server-sent event (SSE) streaming
POST /v1/responses            OpenAI Responses-style stateful requests
POST /v1/runs                 Start a Hermes-native run
GET  /v1/runs/{id}             Inspect a run
GET  /v1/runs/{id}/events      Stream run events
POST /v1/runs/{id}/approval    Resolve an approval pause
POST /v1/runs/{id}/steer       Inject guidance at a tool boundary
POST /v1/runs/{id}/stop        Stop a run
GET  /v1/models                Minimal advertised model list
GET  /health                   Cheap liveness check
GET  /health/detailed          Authenticated readiness information
```

Treat caller identity and session identity as separate design decisions. A Chat Completions client normally sends the conversation history on each request; a Responses or Hermes-native run can retain server-side state. A shared frontend should map each user or workspace to an explicit session or run scope rather than letting every caller inherit one profile's unexamined history and memory. The [API Server documentation](https://hermes-agent.nousresearch.com/docs/user-guide/features/api-server/#long-term-memory-scoping-x-hermes-session-key) describes `X-Hermes-Session-Key` as a stable, client-supplied memory scope, separate from the transcript-scoped `X-Hermes-Session-Id`; the Honcho provider uses it to derive its scope. Other memory providers and installed versions may behave differently, so verify the active provider and its configuration.

A stable key is a **namespace, not proof of identity or authorisation**. A profile's `API_SERVER_KEY` authenticates access to that profile's API; if several users share it, the session key alone does not establish which user may select a scope. Have a trusted frontend authenticate the caller, authorise access to the requested user or workspace, and assign a stable, collision-resistant key from that verified identity. Reject or replace caller-supplied scope headers and validate session or run identifiers against the same ownership mapping. Protect the backend and its bearer key from direct untrusted access that could bypass the frontend. Avoid putting secrets in the session key: upstream says it can be echoed in responses.

For example, if Alice and Bob are separate users, the frontend should map each verified account to a distinct stable scope and reject Alice's attempt to select Bob's scope or resume Bob's session. Test both an allowed continuation and denied cross-user requests against the installed Hermes version and memory provider before relying on this boundary. A matching key could cause a scope collision depending on provider and routing behaviour; this example is a risk to test, not evidence that a cross-user leak has occurred.

For a tool-using client, test the approval path before enabling unattended traffic. Start with a harmless request that triggers a configured approval, confirm that the run pauses, resolve it through the documented approval endpoint, and then verify that the run resumes. A successful HTTP response proves only that the listener and key work; it does not prove that tool policy or approvals are effective.

The HTTP API can invoke terminal, file, web, memory, and skill tools. That makes an API key equivalent to permission to drive an agent, subject to the profile's tool and terminal policy. Keep the default bind at `127.0.0.1`, tunnel it over SSH when practical, and use a narrow cross-origin resource sharing (CORS) allowlist only for browser clients. If you bind `0.0.0.0`, require `API_SERVER_KEY`, put the service behind a private network or authenticated reverse proxy, and do not rely on CORS as authentication.

Port conflicts are especially common with profiles and containers. For separate gateway processes, give each API-enabled profile its own port. For a multiplexed gateway, keep one listener and use the documented profile paths and per-profile keys. Keep per-profile environment variables in the profile's own `.env` rather than setting one container-wide value for every profile.

### Desktop and `hermes serve`

`hermes serve` launches the headless backend used by Hermes Desktop and remote desktop-style clients. It serves the `tui_gateway` JSON-RPC/WebSocket protocol and related HTTP endpoints. Desktop launches this process locally by default or connects to a remote one when configured. It does not open the browser dashboard and does not configure messaging adapters.

Run it directly when you need a backend for a remote Desktop client or want to debug the backend independently of Electron:

```bash
hermes serve --host 127.0.0.1 --port 9119
```

On current installations the common listener is `127.0.0.1:9119`, but the process startup output is authoritative. A Desktop-managed backend may choose another available port and announces readiness in a line such as `HERMES_BACKEND_READY port=...`. Use `hermes serve --help` for the runtime flags supported by the installed version.

The web dashboard is a related but different client surface. `hermes dashboard` starts the browser dashboard backend and UI; `hermes serve` shares the server foundation but selects the headless path. A dashboard or `serve` backend does not start `hermes gateway`, and the messaging gateway does not make a Desktop WebSocket client available.

Treat a remote `serve` endpoint as an administrative agent backend. The safest remote pattern keeps it on loopback and uses an SSH tunnel or private VPN path. If you bind it to a private interface, configure the supported dashboard authentication provider and signing secret before starting it; a non-loopback bind without an authentication gate should fail closed. Do not publish `9119` directly to the public internet. If a reverse proxy terminates TLS, preserve WebSocket upgrades and forward the authentication mechanism expected by the installed Hermes version. Verify the exact readiness line and complete one authenticated Desktop connection before adding a gateway or API client.

## Deploy and Supervise

There are two different container questions:

1. **Run Hermes inside a container.** The official image stores the agent's mutable data under `/opt/data`, normally backed by a host `~/.hermes` mount.
2. **Use a container as the terminal backend.** Hermes itself runs on the host, while tool commands execute in a persistent sandbox container.

Confusing these leads to missing state or an accidentally unsandboxed terminal. The [official Docker guide](https://hermes-agent.nousresearch.com/docs/user-guide/docker/) covers both patterns.

### Run Hermes in a Container

The official Docker image uses `nousresearch/hermes-agent`. Configure the mounted home first:

```bash
mkdir -p ~/.hermes
docker run --rm -it \
  -v ~/.hermes:/opt/data \
  nousresearch/hermes-agent setup
```

\newpage

Create a private, untracked `~/.hermes/container-api.env` using a trusted editor and set `API_SERVER_KEY` to the same kind of long, unique random hexadecimal key. Give the file mode `600` before entering the key. Run a supervised gateway with the API server enabled and bound to the container interface. The host-side publication remains loopback-only:

```bash
docker run -d \
  --name hermes \
  --restart unless-stopped \
  -v ~/.hermes:/opt/data \
  -p 127.0.0.1:8642:8642 \
  -e API_SERVER_ENABLED=true \
  -e API_SERVER_HOST=0.0.0.0 \
  --env-file "$HOME/.hermes/container-api.env" \
  nousresearch/hermes-agent gateway run
```

The dashboard is a separate, authenticated service. Do not add `HERMES_DASHBOARD=1` to a public or remotely reachable container until you have configured one of the supported dashboard authentication providers and its signing secret; current Hermes fails closed for an unauthenticated non-loopback bind. Follow the [Docker dashboard instructions](https://hermes-agent.nousresearch.com/docs/user-guide/docker/) and verify the login gate before exposing `9119`.

The image is intended to be upgraded independently of `/opt/data`. Keep the image tag pinned for production rather than accepting an unreviewed `latest` update. The official image now supervises gateway services with s6; inspect `docker logs` and the mounted profile logs when debugging, and remember that two containers must never write the same Hermes home concurrently.

#### Podman

Rootless Podman is a reasonable Docker-compatible runtime for the official image, but validate the exact image, networking, user namespace, and volume behaviour in your environment. Use `podman` in place of `docker`, publish loopback addresses explicitly, and add `:Z` on SELinux systems when the host policy requires relabeling:

```bash
podman run -d \
  --name hermes \
  --replace \
  -v "$HOME/.hermes:/opt/data:Z" \
  -p 127.0.0.1:8642:8642 \
  -e API_SERVER_ENABLED=true \
  -e API_SERVER_HOST=0.0.0.0 \
  --env-file "$HOME/.hermes/container-api.env" \
  nousresearch/hermes-agent gateway run
```

Rootless UID mapping can make a mounted directory appear owned by an unexpected host UID. Check `podman unshare`, the directory permissions, and the runtime user before blaming Hermes. If Hermes uses a container terminal backend, the configuration can select the runtime binary with the documented `HERMES_DOCKER_BINARY` override; test whether the installed Hermes version accepts Podman for every Docker-specific option you enable.

Do not assume a rootless container has access to the host Docker socket, GPU, audio devices, or browser sandbox. Grant those resources explicitly, and document the resulting security tradeoff. For a remote Desktop backend, publish or proxy the `serve` port separately from the API port; publishing `8642` does not make the JSON-RPC/WebSocket backend available.

#### Compose Shape

The minimal Compose shape below exposes only the authenticated API. Add the dashboard only after configuring its authentication gate from the official guide.

```yaml
services:
  hermes:
    image: nousresearch/hermes-agent:REPLACE_WITH_TESTED_TAG
    container_name: hermes
    restart: unless-stopped
    command: gateway run
    ports:
      - "127.0.0.1:8642:8642"
    volumes:
      - "${HOME}/.hermes:/opt/data"
    environment:
      API_SERVER_ENABLED: "true"
      API_SERVER_HOST: "0.0.0.0"
      API_SERVER_KEY: "${API_SERVER_KEY:?set API_SERVER_KEY in the environment}"
```

Do not copy `API_SERVER_KEY` into a committed Compose file; provide it from an untracked environment file or secret manager. The host account, editor, container runtime and service remain trusted: environment variables can be visible through runtime inspection and to privileged host users. An environment file avoids placing the value directly in the launch command but is not a boundary against those users. Test the exact image tag before rollout, and never run two containers against the same Hermes home concurrently.

## Operate and Diagnose

Use the smallest diagnostic surface that answers the question:

```bash
hermes --version
hermes doctor
hermes config
hermes profile list
hermes gateway status
hermes logs --follow
```

\newpage

For API clients, test liveness before testing a model. Run this prompt in Bash and enter the key before running the separate authenticated request:

```bash
curl -fsS http://127.0.0.1:8642/health
read -r -s -p "API key: " API_SERVER_KEY; printf "\n"
```

After entering the key, run:

```bash
printf 'header = "Authorization: Bearer %s"\n' "$API_SERVER_KEY" | \
  curl --config - -fsS http://127.0.0.1:8642/v1/models
unset API_SERVER_KEY
```

For Desktop, verify the `hermes serve` process and the exact readiness port before inspecting model credentials. Check the desktop log and the backend log for authentication failures, WebSocket upgrade failures, stale process IDs, or a port already in use.

For a messaging incident, check in this order: platform token and adapter enablement, gateway process status, pairing/allowlist, session routing, provider health, then tool execution. For an API incident, check in this order: listener and bind address, bearer key, request path, concurrency cap, provider/model, then tool policy. For a tool incident, identify the terminal backend first; the same agent can be safe in Docker and dangerous on `local`.

Keep logs on persistent storage but treat them as sensitive. They can contain prompts, paths, provider errors, and operational metadata even when secrets are redacted. Rotate or retain them according to the privacy needs of your deployment.

Updates change both the runtime and bundled skills. Review the [CLI reference](https://hermesagent.com/docs/reference/cli-commands), take a backup before a major update, then run `hermes doctor` and a small tool-free prompt before re-enabling unattended gateways.

## Backup, Restore, and Recover

The v1.0.2 backup and import behaviour in this section was checked on 11 December 2026; this is a scoped review, not a current verification of every other feature in this primer.

Hermes has two useful backup scopes. `hermes backup` captures selected Hermes-home state, including profiles and credentials, while `hermes profile export` creates a portable single-profile archive with `.env` and `auth.json` excluded. The official [profile command reference](https://hermes-agent.nousresearch.com/docs/reference/profile-commands/) and [CLI reference](https://hermesagent.com/docs/reference/cli-commands) describe the current behaviour.

### Full Machine Backup

The full backup is appropriate for disaster recovery or moving the installation. It contains secrets, so protect the archive like a password vault:

```bash
umask 077
hermes backup --keep 0 --output "$HOME/hermes-backup-$(date +%Y%m%d-%H%M%S).zip"
chmod 600 "$HOME"/hermes-backup-*.zip
```

The backup command uses SQLite's backup API for a consistent database snapshot. `--keep 0` disables the current default pruning of older `hermes-backup-*.zip` files in the output directory. Without it, a successful full backup keeps only the newest three matching archives by default; a successful archive has not necessarily passed a restore test. Incomplete backups currently skip pruning. Choose retention deliberately and verify the installed version's `hermes backup --help`.

This is not a byte-for-byte copy of the whole home. The [upstream backup reference at revision `8931931`](https://github.com/NousResearch/hermes-agent/blob/8931931c8740d7acf71c207f2803eedd361c23af/website/docs/reference/cli-commands.md#hermes-backup) lists exclusions including the source checkout, SQLite sidecars, previous backups, checkpoints, browser profiles, and selected regenerable runtime trees. In [v1.0.2](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/apps/docs/content/en/reference/cli-commands.md#hermes-import), a backup can also contain home-relative files declared by an active memory provider; this does not establish that every external dependency was captured. Inventory external providers and other data outside the home separately, inspect the archive and test that each required part can be recovered. Do not assume the archive contains every browser login or locally downloaded model. For a planned migration, stop every writer first: gateway, dashboard, `hermes serve`, cron workers, and any container or service using the same home. Confirm that no Hermes process still has the home open before the cutover.

```bash
hermes gateway stop
# Also stop dashboard/serve, cron, and any container or service using ~/.hermes.
hermes backup --keep 0 --output /secure/location/hermes-full.zip
```

Check the backup command's exit status and output. A partial archive can be left on disk when files could not be added; do not treat the presence of a `.zip` file as proof of a complete backup. Inspect the archive, record any skipped files, and keep the previous known-good backup until a restore test succeeds.

Restore only after installing a compatible runtime, stopping all writers, inspecting the archive and checking its destination. The following Linux/Bash script targets the default home, preserves an existing directory without moving the installed runtime, and stops before any import. Save it as a script and run it only after setting `archive` to the archive you plan to inspect. It refuses a symlinked home so you can plan that layout separately.

```bash
#!/usr/bin/env bash
set -eu
archive=/secure/location/hermes-full.zip
source_home="$HOME/.hermes"

if [ ! -f "$archive" ]; then
  printf '%s\n' "Archive not found: $archive" >&2
  exit 1
fi
if [ -L "$source_home" ]; then
  printf '%s\n' "Hermes home is a symlink; stop and plan its backup separately." >&2
  exit 1
fi
if [ -e "$source_home" ]; then
  if [ ! -d "$source_home" ]; then
    printf '%s\n' "Hermes home exists but is not a directory." >&2
    exit 1
  fi
  saved_parent=$(mktemp -d "$HOME/hermes-before-restore.XXXXXXXX")
  if ! cp -a -- "$source_home" "$saved_parent/home"; then
    printf '%s\n' "Copy failed; do not import. Inspect $saved_parent." >&2
    exit 1
  fi
  if [ ! -d "$saved_parent/home" ]; then
    printf '%s\n' "Preserved home is missing; do not import." >&2
    exit 1
  fi
  printf 'Preserved home: %s\n' "$saved_parent/home"
else
  printf '%s\n' "No existing default Hermes home to preserve."
fi
python3 - "$archive" <<'PYCODE'
import sys
from zipfile import ZipFile

with ZipFile(sys.argv[1]) as archive:
    external = [name for name in archive.namelist() if name.startswith("_external/")]
    print(f"Archive entries: {len(archive.namelist())}")
    print("External home-relative entries:")
    for name in external:
        print(f"  {name}")
PYCODE
printf '%s\n' "Preparation only: no import or gateway was started."
```

The fresh `mktemp` directory prevents collision with an earlier preservation copy. A successful `cp` is not a substitute for a separately tested backup: check the printed path and retain it until recovery is verified. The copy contains secrets and preserves internal symlinks rather than copying their external targets; protect it and back up those targets separately. If there was no existing home, there is no prior destination state to preserve. The standard import overlays archive files onto its destination; files absent from the archive can remain. In v1.0.2, `_external/` members can restore under the operating-system home, outside `HERMES_HOME`, only where an installed memory provider declares an allowed path. Discovering those paths can load installed provider code before the first import writes anything, so review providers and isolate the environment before the first attempt as well as any retry. Undeclared paths are skipped and reported as an incomplete import. If the archive installs a provider whose files were skipped, the command may ask for a second import after the provider can be loaded; a plain first import in that case leaves the gateway stopped, while `--keep-host` under the container supervisor can restart it after each run. Other import paths may also restart an installed gateway, so stopping it first does not guarantee it stays stopped. These details are version-specific; inspect the installed version and its help. The preparation script deliberately does not import.

Rehearse the restore in a disposable VM or separate OS account with its own home, no access to production data or service manager, and no outbound network. Supply only the inspected archive and a compatible Hermes runtime to that environment. Check the listed external destinations as well as the Hermes home and inspect the import status and resulting state before designing a controlled cutover. Do not point an import at the production account merely by changing `HERMES_HOME`. The exact isolation and transfer steps depend on your host and are not implemented by this script. For named profiles and external provider data, inventory and protect each destination separately.

\newpage

Inside that isolated environment, after confirming the account, home, network isolation, archive path and runtime version, a manual rehearsal can use:

```bash
hermes import --help
if hermes import /path/to/inspected-hermes-backup.zip; then
  hermes doctor
  hermes profile list
else
  printf '%s\n' "Import failed; inspect errors before continuing." >&2
  false
fi
```

Check the import exit status before running the diagnostic commands, then compare expected config, profiles, sessions and listed external files with the archive. Treat any extraction warning or nonzero status as an incomplete restore. A gateway that the importer starts in the isolated environment must not have access to production services; stop it before inspecting state. These commands are a rehearsal, not an automated production cutover; the diagnostic and activation steps have not been exercised here.

A limited offline drill used [Hermes source at commit `8931931c8740`](https://github.com/NousResearch/hermes-agent/tree/8931931c8740d7acf71c207f2803eedd361c23af) in a disposable container with separate operating-system homes and synthetic data. A full `hermes backup` followed by `hermes import --force` returned success. The restored config, `.env`, memory file and synthetic provider credential matched the fixture; a synthetic SQLite session row and database integrity check also passed. This used a lean, separately assembled Python environment, not the supported full runtime. It did not test profiles, external provider data, live credentials, the diagnostics above, gateway activation or a channel. Repeat the drill with your actual backup and compatible runtime before relying on recovery.

A separate v1.0.2 module-level probe in a network-disabled disposable container backed up and restored two synthetic files, then refused an undeclared `_external/` member with an incomplete result. Gateway service checks were mocked; it did not run the CLI, load a real provider, retry an installed plugin, restore SQLite, or test a supported full runtime. It does not replace a rehearsal of the actual archive.

The exact import confirmation and path behaviour can change; read `hermes import --help` before an overwrite. Re-authenticate providers or messaging platforms if tokens were intentionally excluded or invalidated. Before any controlled activation, inspect restored credentials, gateway settings and scheduled jobs; keep networking and production service managers isolated until that review is complete. Run `hermes doctor`, a tool-free prompt, an authenticated API health check, and a controlled channel smoke test before reconnecting unattended traffic. Keep the printed preservation directory until those checks pass.

#### Profile Handoff

For sharing a profile with another machine or person, prefer the credential-stripping export:

```bash
hermes profile export researcher \
  --output ./researcher-2026-08-22.tar.gz

hermes profile import ./researcher-2026-08-22.tar.gz \
  --name researcher-restored
```

Inspect archives before sharing them. Memory, sessions, user preferences, skills, and `SOUL.md` can contain private material even when API keys are removed. A profile distribution in a Git repository is a different mechanism: it versions a reviewed agent bundle while keeping each install's credentials and user data local.

#### Recovery Checklist

When Hermes fails after an update, preserve logs and the backup before deleting state. Check the installed version, run `hermes doctor`, validate YAML, confirm that the launcher points at the managed virtual environment, and test the provider with a minimal prompt. If the problem is profile-specific, create a temporary profile to separate runtime failure from corrupted state. Restore the original profile only after confirming which artefact is damaged.

## Reference and Alternatives

OpenClaw and Hermes appear in the same local-first assistant discussions because they can both sit between people, models, tools, and messaging channels. They are not identical products, and “Hermes” in this document is not a model family.

At a high level, [OpenClaw](https://github.com/openclaw/openclaw) is an assistant orchestration/control-plane platform organised around its gateway, channels, sessions, routing, tool policy, and provider integrations. Hermes Agent is an agent runtime from Nous Research that combines interactive clients, tools, skills, memory, profiles, messaging adapters, an OpenAI-compatible API server, and a Desktop/headless backend. Both can be deployed as a long-running personal or team assistant, but their command names, configuration layouts, protocols, and operational assumptions differ.

| Dimension | Hermes Agent | OpenClaw |
|---|---|---|
| Primary identity | Tool-using agent runtime with CLI/TUI, profiles, skills, memory, messaging, API, and Desktop backend | Assistant orchestration platform and gateway |
| Messaging process | `hermes gateway` | OpenClaw gateway and channel adapters |
| OpenAI-shaped integration | Optional API server, normally `8642` | Provider/API integrations according to OpenClaw configuration |
| Desktop/headless backend | `hermes serve`, JSON-RPC/WebSocket, commonly `9119` | OpenClaw's own control/UI surfaces and APIs |
| Durable state | `~/.hermes`, `HERMES_HOME`, profile directories, SQLite/session files, skills and memory | OpenClaw state/workspace/config layout |
| Terminal isolation | Local, Docker, SSH, Modal, Daytona, Vercel Sandbox, Singularity | OpenClaw execution and sandbox policy |
| Model role | Hermes routes to configured providers; it is not the Nous Hermes model | OpenClaw also routes to configured providers; it is not a model server |
| Main operational question | Which Hermes surface and profile is running, and where do tools execute? | Which gateway, channel, provider, session, and sandbox policy is active? |

### When Hermes Is the Better Fit

Choose Hermes when you want the Nous Research agent runtime, its skill and memory model, profile isolation, terminal-backend choices, a native Desktop client, or a direct OpenAI-compatible agent endpoint. It is particularly attractive when the distinction between a model response and a tool-using, stateful agent is central to your application.

### When OpenClaw Is the Better Fit

Choose OpenClaw when its gateway/channel orchestration, ecosystem integrations, routing model, sandbox controls, or existing deployment conventions match your needs. If your team already operates OpenClaw, replacing it with Hermes solely because both can receive chat messages is not a technical comparison; compare the control-plane features and recovery model you actually use.

### When They Can Be Combined

They can occupy different layers: OpenClaw can be the outward channel/control plane while Hermes or another backend supplies agent behaviour, or Hermes can expose an API that a separate application consumes. A combined deployment adds network, authentication, session, and duplicate-tool risks. Define which system owns identity, model selection, memory, terminal execution, and outbound messaging before connecting them. Do not let both systems independently answer the same channel or write the same state directory.

### Operational Reference

#### Surface-Selection Checklist

```text
Need Telegram/Discord/Slack inbound messages?  Start and configure hermes gateway.
Need Open WebUI or curl over HTTP?             Enable the API server on 8642.
Need Hermes Desktop or remote JSON-RPC?        Run/connect to hermes serve, often 9119.
Need browser dashboard administration?         Use hermes dashboard with authentication.
Need command isolation?                         Configure terminal.backend, separately.
Need independent identity and memory?          Create a profile, not another process on one home.
```

#### Hardening Checklist

1. Keep `8642` and `9119` on loopback or a private network by default.
2. Require a strong API bearer key and use a narrow CORS allowlist for browser clients.
3. Configure dashboard authentication before any non-loopback bind.
4. Use gateway allowlists and pairing; do not enable all users casually.
5. Run as a non-root OS account.
6. Prefer Docker or SSH terminal execution for unattended agents.
7. Verify the CLI launch directory or gateway/cron `terminal.cwd`, then restrict actual filesystem access and host mounts.
8. Keep secrets in `.env` or a secret manager, never in Git or Compose files.
9. Enable dedicated skill and memory write approval when needed, and separately restrict generic file and terminal access.
10. Back up before updates and verify restored profiles on a test path.

#### Troubleshooting Map

Use this symptom map to choose the first diagnostic area.

| Symptom | First place to look |
|---|---|
| Telegram/Discord does nothing | `hermes gateway status`, adapter token, pairing, allowlist |
| Open WebUI says connection refused | `API_SERVER_ENABLED`, bind/port, gateway process, container publish |
| API returns unauthorised | `API_SERVER_KEY`, profile `.env`, proxy headers, wrong port/profile |
| Desktop cannot connect | `hermes serve`, readiness port, WS upgrade, backend auth, VPN/reverse proxy |
| Tools run on the wrong machine | `terminal.backend`, `terminal.cwd`, `HERMES_HOME` vs `HOME` |
| Agent remembers too much or too little | memory limits, profile selection, external provider status |
| Skill change appears unexpectedly | bundled sync, external directory writability, skill write gate |
| Two profiles collide | duplicate API port, shared home, duplicate gateway process |
| Container loses everything after restart | missing `/opt/data` mount or wrong host path/permissions |

### Further Reading

- [Hermes Agent documentation](https://hermes-agent.nousresearch.com/docs/)
- [NousResearch/hermes-agent repository](https://github.com/NousResearch/hermes-agent)
- [Installation](https://hermes-agent.nousresearch.com/docs/getting-started/installation)
- [Quickstart](https://hermes-agent.nousresearch.com/docs/getting-started/quickstart)
- [Configuration](https://hermes-agent.nousresearch.com/docs/user-guide/configuration/)
- [Providers and models](https://hermes-agent.nousresearch.com/docs/user-guide/configuring-models/)
- [Messaging Gateway](https://hermes-agent.nousresearch.com/docs/user-guide/messaging)
- [OpenAI-compatible API Server](https://hermes-agent.nousresearch.com/docs/user-guide/features/api-server/)
- [Desktop and remote backends](https://github.com/NousResearch/hermes-agent/blob/main/website/docs/user-guide/desktop.md)
- [Docker](https://hermes-agent.nousresearch.com/docs/user-guide/docker/)
- [Security](https://hermes-agent.nousresearch.com/docs/user-guide/security)
- [Persistent Memory](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory/)
- [Memory Providers](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory-providers/)
- [Skills System](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills/)
- [Profiles](https://hermes-agent.nousresearch.com/docs/user-guide/profiles/)
- [Profile command reference](https://hermes-agent.nousresearch.com/docs/reference/profile-commands/)
- [CLI command reference](https://hermesagent.com/docs/reference/cli-commands)
- [Gateway internals](https://github.com/NousResearch/hermes-agent/blob/main/website/docs/developer-guide/gateway-internals.md)
- [OpenClaw repository](https://github.com/openclaw/openclaw)

### Closing Perspective

Hermes becomes easier to operate once you stop treating “the server” as one thing. The messaging gateway is for platform connections. The API server on `8642` is for OpenAI-shaped HTTP clients. `hermes serve`, commonly on `9119`, is for Desktop and headless JSON-RPC/WebSocket clients. Profiles and `~/.hermes` provide continuity, while terminal backends define where the agent's actions land.

The safest deployment is therefore explicit: one profile per independent agent, one clear owner for each channel, one documented terminal boundary, loopback-first network exposure, authenticated remote access, and a tested backup. The model can be capable, but the surrounding system must still make unsafe actions difficult and recoverable.
