# History entries

Source: /studio/agents/learn/sessions/history-entries

> Read a turn's entries, the messages, tool calls and results of a turn.

A session's history is a list of **entries**: the messages, the tool calls and their results, in order. Read a turn's entries to show or check what the agent did.

### Read a turn's entries

A turn's events hold its entries: each one comes as an `agents.EntryAdded` when it starts, and as an [`agents.EntryCompleted`](/studio/agents/learn/sessions/events#show-messages-and-tool-calls-as-they-come) once it is whole. Match on them like a record; the table below lists the main ones:

```python
import asyncio

from mistralai import agents

from reviewer import payment_reviewer

Entry = agents.MessageEntry | agents.ToolCallEntry | agents.ToolResultEntry | agents.UnknownEntry

def describe(entry: Entry) -> str:
    match entry:
        case agents.ContextMessage(kind=kind, source=source) as context:
            return f"context ({kind}, {source}): {context.text}"
        case agents.MessageEntry(role=role) as message:
            return f"{role}: {message.text}"
        case agents.ToolCallEntry(name, arguments):
            return f"{name} called with {arguments}"
        case agents.ToolResultEntry(name, content, is_error=True):
            return f"{name} failed: {content}"
        case agents.ToolResultEntry(name, content, structured_content=output):
            return f"{name} returned {content if output is None else output}"
        case agents.UnknownEntry(entry_type):
            return f"an entry of type {entry_type}"
```

| Entry | What it is | What you read |
| --- | --- | --- |
| [`MessageEntry`](/studio/agents/reference/events-and-entries#messageentry) | A message of the user, the model or the system, or a context message | `role`, `text` |
| [`ContextMessage`](/studio/agents/reference/events-and-entries#contextmessage) | A `MessageEntry` with `role="context"`: a context message the model got with a turn's input | `kind`: `"input"` for one sent with a message, `"capability_source"` for one the session added about a tool source. `source`: that tool source, such as `"mistral_connectors:notion"`, or `None` for one sent with a message |
| [`ToolCallEntry`](/studio/agents/reference/events-and-entries#toolcallentry) | A tool call the model made | `name`, the tool's full ID such as `client.get_alert`, and `arguments` |
| [`ToolResultEntry`](/studio/agents/reference/events-and-entries#toolresultentry) | The result of a tool call | `name`, `content` or `structured_content`, and `is_error` |
| [`UnknownEntry`](/studio/agents/reference/events-and-entries#unknownentry) | An entry type your SDK version has no class for, such as the model's reasoning | `type`, and `raw`, the entry unparsed |

Every entry also has an `id` and a `turn_id`. [History entries](/studio/agents/reference/events-and-entries#history-entries) in the SDK reference lists every field.

Replay an ended turn's events and keep the completed entries:

```python
async def entries(session: agents.Session, turn_id: str) -> list[Entry]:
    return [
        event.entry
        async for event in session.turn(turn_id).iter_events()
        if isinstance(event, agents.EntryCompleted)
    ]

async def review() -> None:
    session = await payment_reviewer.start_session()
    state = await session.run("Review transaction monitoring alert 4711.")
    for entry in await entries(session, state.turn_id):
        print(describe(entry))
    await session.cancel()

asyncio.run(review())
```

Output:

```txt
user: Review transaction monitoring alert 4711.
an entry of type reasoning
an entry of type reasoning
an entry of type reasoning
client.get_alert called with {'alert_id': '4711'}
client.get_alert returned Payment of 9,800 EUR from account FR76-3000-4471 to a beneficiary added 3
minutes earlier, right after a password reset. Flagged: new beneficiary, amount just under 10,000 EUR.
an entry of type reasoning
client.open_case called with {'alert_id': '4711', 'summary': 'Suspicious 9,800 EUR payment from account FR76-3000-4471 ...', 'evidence': [...]}
client.open_case returned CASE-4711
an entry of type reasoning
assistant: Alert 4711 is a suspicious 9,800 EUR payment from account FR76-3000-4471 to a beneficiary added just 3
minutes earlier immediately after a password reset ...
```

The reasoning entries are `UnknownEntry` values. To list only the tool calls, read the record: a `Completed` record's [`tool_calls`](/studio/agents/learn/sessions/turns#the-turn-record) holds the turn's own calls. To follow the entries while the turn runs, pass `on_event=`: see [Events](/studio/agents/learn/sessions/events#show-messages-and-tool-calls-as-they-come). To read a session's whole history, read each turn's entries as above, or follow `session.iter_events()` and stop at the last turn's `TurnEnded`: it does not end while the session is open.

### Next
