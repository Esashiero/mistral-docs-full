# Sessions

Source: /studio/agents/learn/sessions

> Start a session, find it again by its id, set its standing instructions, and set it up with inputs, overrides and an idempotency key.

A **session** is an agent's work over one or more messages, and the SDK keeps it for you. It holds every message, tool call and result, grouped in turns. Start a session to send an agent more than one message, or to come back to its work by its id, live or later: see [Find a session again](#find-a-session-again).

Where a session runs depends on how you get the agent (see [Run modes](/studio/agents/learn/where-it-runs)):

- **An agent you build with `agents.Agent(...)`** runs its sessions in your process, until the event loop that started them shuts down. Only that event loop can find a session again.
- **An agent you load with `agents.Agent.load_from(agent_name=...)`** is one you deployed with Studio (self-hosted or Mistral-managed), and its sessions run there. Mistral stores each session, and any of your processes can find it again by its id.

### Start a session

The examples use the payment reviewer of [What an agent is](/studio/agents/learn/agent), saved as `reviewer.py`. The transaction monitoring system calls `on_alert` for each alert it raises. It starts a session for the alert, and asks the payment reviewer to review it:

```python title="alerts.py"
import asyncio

from mistralai import agents

from reviewer import payment_reviewer

async def on_alert(alert_id: str) -> agents.TurnState:
    session = await payment_reviewer.start_session(idempotency_key=f"alert:{alert_id}")
    state = await session.run(
        f"Review transaction monitoring alert {alert_id}.",
        idempotency_key=f"alert:{alert_id}:review",
    )
    if isinstance(state, agents.Busy):  # another turn runs in this session: wait for it
        state = await state.turn.result()
    return state

async def main() -> None:
    first = await on_alert("4711")
    again = await on_alert("4711")  # the monitoring system sent the alert twice
    print(again.session_id == first.session_id, again.turn_id == first.turn_id)

asyncio.run(main())
```

Output:

```txt
True True
```

`start_session()` returns a **session handle**. `session.run()` sends a message and returns the turn's [record](/studio/agents/learn/sessions/turns#the-turn-record). The alert came twice, but the idempotency keys made the second call return the first session and the first turn, so the review ran once. Use a key from the request, such as the alert id. A key names one request: reuse it only on that request's retries, since a reused key with other options gets an unspecified result. See [`Agent.start_session`](/studio/agents/reference/agent#agent-start_session).

Dropping the handle does not end the session, or its sandbox if it has one. `await session.cancel()` ends them.

### Find a session again

A handle names a session by its id, and getting one sends no request. Store the id, and bind a handle to it when you need the session again. In `main()` of `alerts.py`:

```python
session = payment_reviewer.session(first.session_id)  # sends no request
state = await session.run("Which case did you open? Reply with the case id only.")
if isinstance(state, agents.Completed):
    print(state.text)
await session.cancel()  # ends the session
```

Output:

```txt
CASE-4711
```

`session.cancel()` ends the session for good: it stops the running turn, and a later message raises `agents.SessionTerminatedError`. See [`Session`](/studio/agents/reference/session-and-turn#session).

### Per-session overrides

Pass `agent=` to add instructions, or to change the model or the reasoning effort, for one session. In `main()` of `alerts.py`:

```python
session = await payment_reviewer.start_session(
    agent={"additional_instructions": "Answer in French."},
)
state = await session.run("Review transaction monitoring alert 4711.")  # the reply is in French
await session.cancel()
```

The Agent is unchanged: the next session starts from its own settings. See [`Agent.start_session`](/studio/agents/reference/agent#agent-start_session).

`agent=`, a dict or an `agents.SessionAgentCustomization`, also takes the agent's other settings, with the names of the `Agent` arguments. Your own deployed agent takes these settings:

- `instructions`, `temperature`, `max_iterations`, `first_output_timeout_seconds`, `bash_timeout`, `auto_compact_threshold` and `builtins`.
- `connectors`.
- In `environment`: `header_bindings`, `ttl_seconds`, `idle_timeout_seconds`, `default_exec_timeout_seconds`, `enable_light_sleep`, `setup_script_timeout_seconds`, `wait_ready_timeout_seconds` and the `readiness_*` settings.

It takes them when both are true:

- It runs Agents SDK 1.2.0 or later. Redeploy or restart it with a `uv.lock` that pins it.
- You have the right to update the workspace's agents.

For any other setting, `start_session` raises `SdkError`, whose message names the settings. The agent's code can still refuse a setting after the session starts, and the session then fails: an `environment` setting on an agent without a `MistralSandbox`, or a connector or a Git binding on an agent that does not run on behalf of its user. See [`SessionAgentCustomization`](/studio/agents/reference/agent#sessionagentcustomization).

On a deployed agent, a session that changes a setting runs a **patched agent**: the agent's configuration with that session's settings, under its own ID. Additional instructions are not part of it: they stay with the session. The SDK does not return that ID: read it as `patched_agent_id` in the response of `GET /v2/agents/sessions/{session_id}`, with the session's `id`. Pass it to `agents.Agent.load_from(agent_id=...)` to start each new session with the same settings; the settings you pass to `start_session(agent=...)` go over them. After you deploy the agent again, these sessions start on the new deployment. Only its author loads it: the user who started that session, or the workspace's API keys when an API key started it.

### Standing instructions

**Instructions** are standing text the model follows until you replace or delete them, such as the repository a session works on. Each is held under a key. Give the ones every session starts with as `keyed_instructions`, and change them in a running session:

```python
from mistralai import agents

agent = agents.Agent(
    model="mistral-large-4",
    instructions="Review pull requests.",
    keyed_instructions={"repository": "Repository: acme/web."},
)

async def review_in(repository: str) -> None:
    session = await agent.start_session()
    await session.upsert_instructions("repository", f"Repository: {repository}.")
    await session.run("Review the open pull requests.")
    await session.delete_instructions("repository")
    await session.cancel()
```

The model reads each instruction as a note of its own, with its key, before the next model call. When a key already held text, the note says the earlier text no longer applies. When the harness summarizes a long session, the model keeps each key once, with its newest text, and a deleted key leaves nothing. A key is 1 to 128 letters, digits, `.`, `_`, `:` or `-`, not starting with `core.` or `core:` in any letter case, and the model sees it.

Neither call starts a turn. Instructions that do not fit the room the session gives them raise `agents.SessionInstructionsRejectedError`, and nothing is applied. A subagent's session starts with none and takes none. See [`Session.upsert_instructions`](/studio/agents/reference/session-and-turn#session-upsert_instructions).

### Session inputs

Pass the values your tools and hooks declare with `start_session(session_inputs=...)`: see [Give a tool a value per session](/studio/agents/learn/agent/tools#give-a-tool-a-value-per-session).

### Next

- [Turns and the turn record](/studio/agents/learn/sessions/turns): start a turn, and read how it ended.
- [Events](/studio/agents/learn/sessions/events): follow a session while it works.
- [History entries](/studio/agents/learn/sessions/history-entries): read a turn's entries: messages, tool calls and their results.
- [Approvals](/studio/agents/learn/agent/approvals): let a person decide which tool calls run.
- [Session lifecycle and listing](/studio/agents/learn/where-it-runs/session-lifecycle): how a session ends, its limits, and how to list sessions.
- [SDK reference: Session and Turn](/studio/agents/reference/session-and-turn) and [Errors](/studio/agents/reference/errors).
