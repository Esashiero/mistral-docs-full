# CLI reference

Source: /studio/agents/reference/cli

> The agent commands of the Mistral CLI, `mistral agents`: create an agent project, run the agent on your machine, deploy it with Studio (self-hosted or Mistral-managed), and talk to it from the terminal.

These are the agent commands of the [Mistral CLI](/studio/mistral-cli): run each one as `mistral agents <command>`, for example
`mistral agents init my-agent`. Installing `mistralai-agents` also gives the same commands as `agents`, such as
`agents init my-agent`. They create an agent project, run the agent on your machine, deploy it with
Studio (self-hosted or Mistral-managed), and talk to it from the terminal. The guides show each command in use:
[Quickstart](/studio/agents/getting-started/quickstart), [Self-hosted: `mistral agents serve`](/studio/agents/learn/where-it-runs/serve),
[Mistral-managed: `mistral agents deploy`](/studio/agents/learn/where-it-runs/deploy) and [Agent lifecycle](/studio/agents/learn/where-it-runs/agent-lifecycle).

### Commands

| I want to | Command |
|---|---|
| Create a project ready to deploy | [`agents init NAME`](#agents-init) |
| See what the CLI loads from my project | [`agents info [PATH]`](#agents-info) |
| Run the agent on my machine, self-hosted | [`agents serve [PATH]`](#agents-serve) |
| Deploy the agent, Mistral-managed | [`agents deploy [PATH]`](#agents-deploy) |
| See my workspace's agents | [`agents list`](#agents-list) |
| Read a deployed agent's logs | [`agents logs NAME`](#agents-logs) |
| Talk to an agent | [`agents chat [NAME]`](#agents-chat) |
| Shut an agent down for good | [`agents shutdown NAME`](#agents-shutdown), or `agents shutdown --agent-id ID` for one version |
| Run a version next to the default (experimental) | [`agents serve --no-default`](#agents-serve), [`agents deploy --no-default`](#agents-deploy) |
| Install a skill for my coding agent | [`agents skills add NAME`](#agents-skills-add) |

A project goes through four steps:

1. `agents init my-agent` creates it.
2. `agents info` shows what the CLI loads from it.
3. `agents serve` runs it on your machine, and `agents chat my-agent` talks to it.
4. `agents deploy` deploys it with Studio (Mistral-managed).

`agents info`, `agents serve` and `agents deploy` take a project root, `.` by default. In it they
look for `agent` in `main.py`, or the `module:attr` in `pyproject.toml`. Under `mistral agents`, run them from inside the project: it finds the project from the current folder, not from `PATH`, and runs the project's own SDK with its `.env`:

```toml
[tool.mistralai.agents]
entrypoint = "src.service:support_agent"
```

The agent must set `name=`. See [Self-hosted: `mistral agents serve`](/studio/agents/learn/where-it-runs/serve).

### Global options

```txt
agents [OPTIONS] COMMAND [ARGS]...
```

| Option | What it does |
|---|---|
| `--version` | Prints the installed version, such as `mistralai-agents 1.2.0`, and exits. |
| `--install-completion` | Installs completion for the current shell. |
| `--show-completion` | Prints the completion script for the current shell, to copy or customize it. |
| `--help` | Prints the help and exits. Every command takes it too. |

With no command, `agents` prints the help and exits with status 2.

### agents init

```txt
agents init [OPTIONS] [NAME]
```

Creates a new agent project in a folder named `NAME`, ready for `agents deploy`. It locks the
project's dependencies with uv, then asks for your API key and writes it to `.env`. If `uv lock`
fails, it removes what it wrote: fix the cause and run it again.

The project needs a `uv.lock` of its own, so `agents init` refuses a folder that the members of an
enclosing uv workspace cover, as in a monorepo: add the folder to that workspace's `exclude`, then
run it again.

| Argument or option | What it does |
|---|---|
| `NAME` | The agent's name, and the project's folder. |
| `--name NAME` | The same, as an option. Two different names are an error. |
| `--yes`, `-y` | Installs uv if it is missing, asks no API key and writes `.env` with its `MISTRAL_API_KEY` line commented out, and commits the project in a new git repository. It still asks for a name you did not give, when a terminal is there. |
| `--no-git` | Creates no git repository. |
| `--exempt-from-exclude-newer` | In Agents SDK 1.2.1 and later, uv can install the SDK and its Mistral dependencies even if they were released after your `exclude-newer` cutoff. Before Agents SDK 1.2.1, the exemption applies only to `mistralai-agents` and `mistralai-vibe-harness`. |

With no name and no terminal to ask in, it stops with ``No agent name was given. Run `agents init NAME`.``
More in [Quickstart](/studio/agents/getting-started/quickstart).

### agents info

```txt
agents info [PATH]
```

Prints the agent the CLI loads from the project at `PATH`: its model, instructions, tools,
connectors, MCPs, skills, guardrails, hooks, subagents and permissions. For a `main.py` with one
tool:

```txt
pr-reviewer  mistral-large-4

  instructions     You review pull requests.
  sandbox          none

  tools
    client.search

  connectors       (none)
  mcps             (none)
  skills           (none)
  guardrails       (none)
  hooks            (none)
  subagents        (none)
  subagent policy  (none)
  permissions      auto · no policy
```

When its checks find a problem, it lists them under `checks`: `✗` for an error, `⚠` for a
warning. It names the first thing it could not load, and exits with status 1 when it finds no agent
or a check finds an error. More in
[Self-hosted: `mistral agents serve`](/studio/agents/learn/where-it-runs/serve).

### agents serve

```txt
agents serve [OPTIONS] [PATH]
```

Runs the agent on your machine, registers it in your workspace, and prints a link to trigger it.
Ctrl+C or SIGTERM stops it: it takes no new work and gives the calls in progress up to 25 seconds to
finish. A later Ctrl+C exits at once.

| Argument or option | What it does |
|---|---|
| `PATH` | The project root. Default: `.`. |
| `--name NAME` | Registers the agent under this name instead of the one in its code. |
| `--send-config` / `--no-send-config` | Sends the agent's configuration to Mistral, as `agents deploy` does, so it shows with the agent and its sessions in your workspace. A restart with the same configuration and code version stores no new copy of it. Default: `--send-config`; `--no-send-config` registers the agent without it. Environment: `AGENTS_SDK_SERVE_SEND_CONFIG`. |
| `--allow-unsupported-settings SETTING` | Lets the control plane drop this setting if it does not support it, for this run only, instead of refusing the agent. Use the setting that the refusal names. Repeat it for each setting. See [When the control plane is older than the SDK](/studio/agents/learn/where-it-runs/deploy#when-the-control-plane-is-older-than-the-sdk). |
| `--no-default` | Experimental. Publishes a [non-default version](/studio/agents/learn/where-it-runs/agent-lifecycle#run-a-version-next-to-the-default): the name keeps resolving to its current version, and only callers who may update the workspace's agents reach this one, by the agent id it prints. It runs apart from the default. It is refused for an agent that declares inbounds, with `--no-send-config`, with `DEPLOYMENT_NAME` or `AGENTS_SDK_ENCRYPTION_KEY` set, and on a Mistral platform without non-default versions. |

It prints only warnings and the banner. With `LOG_LEVEL` (in capitals, such as `LOG_LEVEL=INFO`) or `LOG_FORMAT` set, in your shell or the project's `.env`, it logs as a deployed agent does, and your workspace receives these lines too. `AGENTS_SDK_DEBUG=1` prints the SDK's full logs. More in
[Self-hosted: `mistral agents serve`](/studio/agents/learn/where-it-runs/serve).

### agents deploy

```txt
agents deploy [OPTIONS] [PATH]
```

Builds the project into an image and deploys it with Studio (Mistral-managed), in your
workspace. Deploying a name again replaces the agent that has it.

| Argument or option | What it does |
|---|---|
| `PATH` | The project root. Default: `.`. |
| `--name NAME` | Deploys the agent under this name instead of the one in its code. |
| `--hardened` / `--no-hardened` | Hardens the deployment, so the agent can use connectors and MCPs on behalf of the user who started the session. Default: hardened when the agent acts on behalf of the session's user. Such an agent needs it: with `--no-hardened`, its deployment does not start. |
| `--dockerfile PATH` | The Dockerfile to build, relative to the project. Default: `Dockerfile`. |
| `--secret-binding ENV_VAR=secret:workspace:NAME` | Binds a workspace secret to an environment variable of the deployed agent. Pass the reference, never the secret's value. Repeat it for each variable. It is the complete set: a deploy without it unbinds the secrets a previous deploy bound. |
| `--allow-unsupported-settings SETTING` | Lets the control plane drop this setting if it does not support it, for this run only, instead of refusing the agent. Use the setting that the refusal names. Repeat it for each setting. See [When the control plane is older than the SDK](/studio/agents/learn/where-it-runs/deploy#when-the-control-plane-is-older-than-the-sdk). |
| `--no-default` | Experimental. Publishes a [non-default version](/studio/agents/learn/where-it-runs/agent-lifecycle#run-a-version-next-to-the-default) on a deployment of its own: the name keeps resolving to its current version, and only callers who may update the workspace's agents reach this one, by its agent id. It is refused for an agent that declares inbounds, and on a Mistral platform without non-default versions. A version with code is deployed from a commit. |
| `--yes`, `-y` | Writes a missing `Dockerfile` and `.python-version` without asking. |

Ctrl+C while it waits for the deployment stops the wait, not the deploy: the agent keeps deploying,
and `agents deploy` exits with status 130. More in
[Mistral-managed: `mistral agents deploy`](/studio/agents/learn/where-it-runs/deploy): your own Dockerfile, secrets and tracing.

### agents list

```txt
agents list
```

Lists your workspace's agents, how each one runs, and whether it is running. It takes no options.

Output:

```txt
NAME          KIND      STATUS
hello-agent   deployed  running
draft-agent   served    not observed
```

`not observed` means Mistral saw nothing running the agent: it is stopped, or its status could not
be read. More in [Agent lifecycle](/studio/agents/learn/where-it-runs/agent-lifecycle).

### agents logs

```txt
agents logs [OPTIONS] NAME
```

Prints the latest lines of a deployed agent's logs. A served agent's logs are in the terminal that
runs `agents serve`.

| Argument or option | What it does |
|---|---|
| `NAME` | The deployed agent. Required. |
| `--follow`, `-f` | Keeps printing new lines as they are written. |
| `--lines N`, `-n N` | How many of the latest lines to print first, from 1 to 1000. Default: 100. |
| `--timestamps`, `-t` | Prefixes each line with its time. |
| `--level LEVEL`, `-l LEVEL` | Prints only lines at this level or above: `debug`, `info`, `warning` or `error`. Indented lines under a kept line, such as a traceback, are kept too. |
| `--json` | Prints one JSON object per line, with `time`, `stream`, `level`, `logger`, `message` and `fields`. |

More in [Agent lifecycle](/studio/agents/learn/where-it-runs/agent-lifecycle).

### agents chat

```txt
agents chat [OPTIONS] [NAME]
```

Talks to an agent from the terminal. With `NAME`, it talks to the agent of that name, self-hosted or
Mistral-managed. Without it, it runs the project's agent in this process, and registers nothing.

| Argument or option | What it does |
|---|---|
| `NAME` | The agent to talk to, self-hosted or Mistral-managed. Omit it to run the project's agent in this process. |
| `--path PATH` | The project root, when you omit `NAME`: with `NAME`, it is refused. Default: `.`. |
| `--message TEXT`, `-m TEXT` | Sends this one message, prints the reply and exits. The exit status is 1 when the turn did not complete. |

While the agent works and prints nothing, a terminal shows "Agent is responding…"; piped output does
not. Without `NAME`, it is hidden while a tool runs, so the tool's own output shows as it is. During a turn, Ctrl+C interrupts it and keeps the chat open. At the prompt, Ctrl+C, Ctrl+D, `/exit`
or `/quit` ends the chat. On macOS and Linux, lines pasted together are sent as one message. Under
`permission_mode="ask"`, the chat asks before each tool call: `y` allows it once, `a` allows it for
the rest of the session when it comes again with the same arguments, `n` denies it. A hook's approval offers only `y` and `n`. `agents chat` refuses a client tool call at once, and the
turn continues. More in
[Agent lifecycle](/studio/agents/learn/where-it-runs/agent-lifecycle).

### agents shutdown

```txt
agents shutdown [OPTIONS] [NAME]
```

Shuts an agent down for good. `NAME` is the agent's deployed name, which `--name` may have changed.

| Argument or option | What it does |
|---|---|
| `NAME` | The agent to shut down: the version its name resolves to. Pass `NAME` or `--agent-id`. |
| `--agent-id ID` | Shuts down this version instead, such as a [non-default version](/studio/agents/learn/where-it-runs/agent-lifecycle#run-a-version-next-to-the-default). The name keeps resolving to its default. |
| `--yes`, `-y` | Skips the confirmation prompt. |

More in [Agent lifecycle](/studio/agents/learn/where-it-runs/agent-lifecycle).

### agents skills add

```txt
agents skills add NAME
```

Installs a skill the SDK ships into `.agents/skills/` in the current folder, for your coding agent:
run it at the root of your project. `migrate-1.1` moves a project from a 1.1.0 release candidate to
1.1.0 or later. Running it again replaces the installed files with the ones of the installed SDK.

| Argument | What it does |
|---|---|
| `NAME` | The skill to install: `migrate-1.1`. |

```bash
uvx --python 3.12 --from "mistralai-agents>=1.2.1,<1.3" agents skills add migrate-1.1
```

Run it with `uvx`: in a project, `mistral agents` runs the project's own SDK, which may predate this skill. `--python 3.12` picks a Python the SDK supports, never the free-threaded 3.14t.

### Exit status

| Status | Meaning |
|---|---|
| 0 | Success, Ctrl+C or SIGTERM on `agents serve`, or Ctrl+C on `agents logs --follow`. |
| 1 | The command failed, and printed why. `agents chat` also exits 1 when it loses the connection to the session. |
| 2 | A usage error: an unknown option, a missing argument, a value out of range. |
| 130 | `agents deploy` stopped waiting on Ctrl+C (the deploy keeps running in the background), or a later Ctrl+C stopped `agents serve` at once. |

### Environment

| Variable | Read by | What it sets |
|---|---|---|
| `MISTRAL_API_KEY` | every command that calls the API | Your API key. `mistral agents` takes it from your shell, else the project's `.env`, else the key `mistral login --api-key` saved. |
| `MISTRAL_API_BASE_URL` | `mistral agents` | The API root for `mistral agents`: it sets `MISTRAL_API_URL` and the agents endpoints below it. Default: `https://api.mistral.ai`. |
| `MISTRAL_API_URL` | every command that calls the API | The API root, without `/v1`. The commands call the agents endpoints below it, at `/v2/agents`. Default: `https://api.mistral.ai`. Under `mistral agents`, set `MISTRAL_API_BASE_URL` instead: `MISTRAL_API_URL` alone does not move the agents endpoints. |
| `AGENTS_SDK_SERVE_SEND_CONFIG` | `agents serve` | The default of `--send-config`. |
| `AGENTS_SDK_CODE_VERSION` | `agents serve` | The code version: a restart with the same value keeps the agent. Default: a hash of the project. See [Agent lifecycle](/studio/agents/learn/where-it-runs/agent-lifecycle). |
| `AGENTS_SDK_DEBUG` | every command, and any program that imports the SDK | `1` prints the full logs. |

Export the variables in your shell, or set them in the project's `.env`, which `mistral agents` reads; a variable your shell exports wins over the file.

### Next

- [The whole API](/studio/agents/reference): every Python call, by what you want to do.
