# Agent lifecycle

Source: /studio/agents/learn/where-it-runs/agent-lifecycle

> Try, list, read the logs of and shut down an agent you serve or deploy, with mistral agents.

`mistral agents serve` and `mistral agents deploy` create an agent on Mistral. `mistral agents chat`, `mistral agents list`
and `mistral agents logs` try and operate it. `mistral agents shutdown` removes it. Mistral also shuts down an agent you serve once its
process [has been stopped for 6 hours](#when-a-served-process-stops).

### Try the agent

`mistral agents chat` talks to an agent from the terminal. Without a name, it runs the agent of the project
you are in, in this process: nothing deployed, nothing registered.

```bash
mistral agents chat              # the project's agent, in this process
mistral agents chat hello-agent  # a deployed agent, by name
```

Output:

```txt
Talking to hello-agent (session 01a1a89e-c09f-7043-85a7-af2170ff112d). Ctrl+D or /exit to quit.
> What is the weather in Paris?
→ get_weather {"city": "Paris"}
← get_weather done
It's currently **18°C and sunny** in Paris! ☀️
```

The reply streams as the agent writes it, and each tool call is shown as it runs. When the agent
sets [`permission_mode="ask"`](/studio/agents/learn/agent/approvals), the chat asks before each call: answer `y`
to allow it once, `a` to allow the same call, with the same arguments, for the rest of the session, or
`n` to deny it. Ctrl+C interrupts
the agent's turn and keeps the session open. At the prompt, Ctrl+C, Ctrl+D, `/exit` or `/quit` ends the chat.

To send one message and exit, for a script or a quick check, pass `-m`:

```bash
mistral agents chat hello-agent -m "What is the weather in Paris?"
```

For an agent with [client tools](/studio/agents/reference/tools#client-tools), use a
[session](/studio/agents/learn/sessions) in your application: `mistral agents chat` refuses a client tool call,
and the turn continues without it.

### List your agents

`mistral agents list` shows your workspace's agents, how each one runs, and whether it is running:

```txt
NAME         KIND      STATUS
hello-agent  deployed  running
draft-agent  served    not observed
```

`not observed` means Mistral saw nothing running the agent: it is stopped, or its status could not be
read. A served agent that stays stopped leaves the list 6 hours or more after it stopped, when
Mistral [shuts it down](#when-a-served-process-stops).

### Read the logs

`mistral agents logs` prints the latest log lines of an agent that `mistral agents deploy` runs. `--follow` keeps
printing new ones:

```bash
mistral agents logs hello-agent --follow
```

Output:

```txt
Instance created. Preparing to start... [platform]
2026/11/04 20:30:00 env: loaded /mnt/runtime-init/env.json (version 1, 22 env keys, 0 config files)
2026/11/04 20:30:00 env: exec ["agents" "run-worker"]
Instance is healthy [platform]
```

Lines that end in `[platform]` come from Mistral's platform as it starts the agent; the others are
what the agent's container prints.

A served agent has no logs here: they are in the terminal that runs `mistral agents serve`. To filter by
level, print JSON or add timestamps, see [`mistral agents logs`](/studio/agents/reference/cli#agents-logs).

### Update a deployed agent

The agent's **name** is the stable handle, and it is unique per workspace. Each new commit or new
configuration that you deploy under that name writes a **new** agent, with a new id, and retires the
one that held the name:

| You run | New agent id? | Open sessions |
| --- | --- | --- |
| `mistral agents deploy` of a new commit or configuration | yes | their next message runs on the new code |
| `mistral agents deploy` of the same commit and configuration, with the same SDK release | no | unchanged |
| `mistral agents serve` again with new code | yes | their next message runs on the new code |
| `mistral agents serve` again, or a replica, with the same code | no | unchanged |

`mistral agents serve` tells code apart by the **code version**: `AGENTS_SDK_CODE_VERSION` when you set it,
for example to the commit your image is built from, else a hash of the project.

A turn that is running when you redeploy can fail, or stay `Running` until a
[session limit](/studio/agents/learn/where-it-runs/session-lifecycle#session-limits) ends it; redeploy when no turn is running.

When the new code moves the agent to Agents SDK 1.2.0 from an earlier release, or back, let open
sessions finish, or end them, before you redeploy it or serve it again: a session still open across
that change stops making progress.

### Run a version next to the default

`--no-default` (experimental) publishes a **non-default version**: a new agent id that runs next to the
agent, while its name keeps resolving to the version it had. Use it to try a variant, for example in an
evaluation, without changing what the other users of the name run:

```bash
mistral agents serve --no-default
```

It prints the version's agent id, and the `agents.Agent.load_from(agent_id=...)` line that starts a
session on it. That session runs this version for its whole life, whichever version the name resolves
to. `mistral agents deploy --no-default` does the same for a deployed agent.

Starting a non-default version needs the right to update the workspace's agents. Without it, the start
is refused with a 403: users start the agent by its name.

A non-default version runs apart from the default, so it never takes the sessions of the default. It
stays open when you deploy or shut down the name, until `mistral agents shutdown --agent-id` closes it.
`--no-default` refuses an agent that declares inbounds, and an agent served with `--no-send-config`,
`AGENTS_SDK_ENCRYPTION_KEY` or `DEPLOYMENT_NAME` set: Mistral chooses each version's queue. It
needs a Mistral platform that supports non-default versions: on an older one, it refuses to start.

### Shut an agent down

Shutdown releases the name and stops new sessions reaching the agent. `--agent-id` shuts down one
[version](#run-a-version-next-to-the-default) instead, and the name keeps resolving to its default. What happens next
depends on who hosts it:

| | `mistral agents deploy` (Mistral-managed) | `mistral agents serve` (self-hosted) |
| --- | --- | --- |
| What runs the agent | deleted by Mistral | **keeps running** |
| Sessions already open | can no longer be driven | keep working |
| Coming back | `mistral agents deploy` again | `mistral agents serve` again |

Mistral deletes what it hosts. Your `mistral agents serve` process is yours: Mistral cannot stop it, and it
keeps waiting for sessions.

```bash
mistral agents shutdown hello-agent
```

For a Mistral-managed agent:

```txt
Agent hello-agent is shut down. Sessions can no longer reach it.
  Its deployment hello-agent was deleted.
  Deploy again to bring the agent back, under a new agent id.
```

For an agent you serve:

```txt
Agent hello-agent is shut down. Sessions can no longer reach it.
  The process that serves it (agents-sdk-hello-agent) is not stopped and may still be running.
  If it is, stop that process yourself. Running `agents serve` again registers the name again.
```

> **Warning:**
>
> **Shutdown cannot be undone**
>
> Coming back means deploying or serving again, which creates a new agent with a new id. The CLI confirms before it acts; pass `--yes` to skip the prompt in a script.

#### Sessions that are already open

On a **self-hosted** agent your `mistral agents serve` process is still up, so an open session keeps
answering until you stop the process.

On a **Mistral-managed** agent nothing would run the open sessions any more, so Mistral may end them
as part of the shutdown: from then on no new session starts on the agent. If one of them cannot be
ended, the shutdown fails and the agent keeps running: `mistral agents list` still shows it
`running`, but no new session starts on it. Running `mistral agents shutdown` again ends the rest. Rather than accept work that can never run,
Mistral refuses further messages on a session it left open, and the SDK raises
`agents.SessionTerminatedError`, for example:

```txt
SessionTerminatedError: Agent session <id> cannot accept commands because agent 'hello-agent' was shut down and its deployment was deleted
```

Don't count on deploying the same name again to bring them back: let open sessions finish before
you shut a Mistral-managed agent down.

#### When a served process stops

When Mistral has seen no `mistral agents serve` process of an agent for 6 hours, it shuts the agent down,
usually within the next two hours, as `mistral agents shutdown` does: the name is free, the agent leaves
`mistral agents list`, and its inbounds stop receiving events. A [non-default version](#run-a-version-next-to-the-default)
is never shut down this way: it stays until `mistral agents shutdown --agent-id`.

A process that comes back sooner, after a restart or a laptop that slept, keeps the agent and its id.
After that, run `mistral agents serve` again, even if the process is still running, as on a laptop that
wakes up: only a new start registers the agent, under a new id. Until then no new session starts on
its name. Sessions that were open stay open: a message sent to one waits, and runs once a process
serves the agent's name again.

#### Freeing a name

Names are unique per workspace, so a `serve` that fails like this is usually blocked by an agent an
earlier `mistral agents deploy` created:

```txt
Cannot serve agent: registration failed at https://api.mistral.ai/v2/agents: Agent 'hello-agent' already exists in this workspace
```

Shut that agent down, or serve under a free name with `--name hello-agent-dev`.

### Next

- [Session lifecycle and listing](/studio/agents/learn/where-it-runs/session-lifecycle): end and list the sessions of an agent.
- [Self-hosted: `mistral agents serve`](/studio/agents/learn/where-it-runs/serve) and [Mistral-managed: `mistral agents deploy`](/studio/agents/learn/where-it-runs/deploy):
  the two ways to deploy an agent.
