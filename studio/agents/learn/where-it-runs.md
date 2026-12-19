# Run modes

Source: /studio/agents/learn/where-it-runs

> Run an agent in your process, on your own machines with mistral agents serve, or on Mistral with mistral agents deploy.

The run mode decides which machine runs your agent's sessions: the agent loop, your tool code and
your hooks. You have three options:

- **Local: in your process.** The agent runs inside your program. Each session lives in your process and
  ends with it.
- **Self-hosted: `mistral agents serve`.** You run a **worker**, a long-running process that runs
  sessions, on your own machine or cluster, and your tool code runs there. Mistral's
  **control plane** still stores the sessions and routes each one to a worker, and Mistral serves the
  model calls.
- **Mistral-managed: `mistral agents deploy`.** Mistral builds your project from git and runs the worker for
  you. The sessions behave as when self-hosted, with nothing for you to host.

The agent definition and the session calls are the same in every mode:
[`start_session()`](/studio/agents/reference/agent#agent-start_session), [`session.run()`](/studio/agents/reference/session-and-turn#session-run),
[`turn.result()`](/studio/agents/reference/session-and-turn#turn-result), [`turn.steer()`](/studio/agents/reference/session-and-turn#turn-steer),
[`turn.interrupt()`](/studio/agents/reference/session-and-turn#turn-interrupt) and
[`session.cancel()`](/studio/agents/reference/session-and-turn#session-cancel).

If you are new to the SDK, or still building the agent, run it locally: there is nothing to set up,
and you see each change at once. Deploy it with Studio when a session has to outlive the program that
started it: a task that runs for hours, an approval a person answers the next morning, an app that
leaves and comes back.

Pick `mistral agents serve` when your tools must run inside your network, next to your data, or under your own
deployment process. Pick `mistral agents deploy` for everything else in production: the same sessions, with
nothing to keep running, at the cost of deploying from a git repository.

### Compare the modes

| | Local: in your process | Self-hosted: `mistral agents serve` | Mistral-managed: `mistral agents deploy` |
| --- | --- | --- | --- |
| Start it with | [`agents.Agent(...)`](/studio/agents/reference/agent#agent) in your code, or [`mistral agents chat`](/studio/agents/reference/cli#agents-chat) | [`mistral agents serve`](/studio/agents/reference/cli#agents-serve) | [`mistral agents deploy`](/studio/agents/reference/cli#agents-deploy) |
| Your app gets the agent with | the `Agent` it builds | [`Agent.load_from(agent_name=...)`](/studio/agents/reference/agent#agent-load_from) | [`Agent.load_from(agent_name=...)`](/studio/agents/reference/agent#agent-load_from) |
| What you operate | your program | your program and the `mistral agents serve` process | your program |
| Your tools run in | your process | your `mistral agents serve` process | Mistral's infrastructure |
| Where the session is kept | in your process's memory | stored by Mistral | stored by Mistral |
| Tracing in Mistral Studio | off | on by default, with prompt and completion content | on by default, with prompt and completion content |
| When the process stops or crashes | the session is gone | the turn usually resumes: see [below](#durability) | the turn usually resumes: see [below](#durability) |
| Best for | development, tests, scripts | production on infrastructure you control | production with nothing to host |

### Durability

Deployed, the session is **durable**: each finished model call and tool call is recorded, and the
session outlives the worker. When the worker stops during a turn, the turn usually resumes from its
last finished step once a worker is back. It can also fail, or stay `Running` until its time limit.

Work that was running when the worker stopped has an **unknown outcome**. A model call is made again. A
tool call is not: about a minute later the model gets an error for it, and it may call the tool again.
So a tool with side effects can run twice, and must be **idempotent**: a repeated call with the same
input has the same effect as one call.
A hook can run again too, so keep hooks idempotent.

To make a tool idempotent, send the service it calls an **idempotency key** derived from the request,
such as the order id for a refund. The service recognises a repeated key and returns the first
result instead of acting again. Where the service takes no key, first record the key in a store that
refuses a second record for it, such as a table with a unique constraint, and act only when your
record is new. A plain "was this done?" check is not enough: two calls running at once can both pass
it. Anything a tool keeps in the worker's memory, such as a module global or a cache, is lost with
the worker.

In your process there is no worker to come back: when the process stops, the session is gone.

**Human-in-the-loop.** Because the session is durable, it can pause for human input, such as an approval or
an answer, and resume when that input arrives, without keeping a process running. Each wait has a time
limit, 1 hour by default. See [Approval timeout](/studio/agents/learn/agent/approvals#approval-timeout).

### Next
