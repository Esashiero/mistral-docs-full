# Events

Source: /studio/agents/learn/sessions/events

> Follow a turn step by step while it runs, replay a session's events, and continue from a stored cursor.

While a turn runs, the session sends **events**: the turn started, the user's message, each tool call and its result, the model's reply as it writes it, a question the turn waits on, the turn ended. The SDK reads them for you and gives each one as a typed value. Follow them while you wait to show the agent's progress in a chat or a dashboard, or replay them later.

### Event types

| Event | When | Your app should |
| --- | --- | --- |
| [`agents.TurnStarted`](/studio/agents/reference/events-and-entries#turnstarted) | A turn started. | Show that the agent is working. |
| [`agents.TurnUpdated`](/studio/agents/reference/events-and-entries#turnupdated) | The turn's status changed, such as `"blocked"` while it waits on an answer. | Show its `status`, which can be an [`agents.UnknownValue`](/studio/agents/reference/listing-and-client#unknownvalue): a status added after your SDK version. |
| [`agents.CallbackOpened`](/studio/agents/reference/events-and-entries#callbackopened) | The turn waits for an answer, such as a tool approval. | Show the question, `callback.title`, and answer it: see [Approvals](/studio/agents/learn/agent/approvals). |
| [`agents.CallbackResolved`](/studio/agents/reference/events-and-entries#callbackresolved) | The question got its answer. | Hide the question whose id is `callback_id`. |
| [`agents.TurnEnded`](/studio/agents/reference/events-and-entries#turnended) | The turn ended. | Read `state`, the turn's [record](/studio/agents/learn/sessions/turns#the-turn-record). |
| [`agents.SessionUpdated`](/studio/agents/reference/events-and-entries#sessionupdated) | The session's status or title changed, or it was archived. | Update the session in your list of sessions. |
| [`agents.Notice`](/studio/agents/reference/events-and-entries#notice) | A notice for you, not the model, such as a connector whose tools cannot be used now. | Log its `message`. |
| [`agents.EntryAdded`](/studio/agents/reference/events-and-entries#entryadded) | An entry was added to the session's [history](/studio/agents/learn/sessions/history-entries): a message, a tool call, a tool's result or another entry. It can still be incomplete. | Show the entry, such as a new message the model starts to write. |
| [`agents.TextDelta`](/studio/agents/reference/events-and-entries#textdelta) | The model wrote more of a message. | Append `text` to the message whose id is `entry_id`. |
| [`agents.ToolCallArgumentsDelta`](/studio/agents/reference/events-and-entries#toolcallargumentsdelta) | The model wrote more of a tool call's arguments. | Append `json` to the arguments shown for the tool call whose id is `entry_id`. It may not parse until the call's `EntryCompleted`. |
| [`agents.EntryCompleted`](/studio/agents/reference/events-and-entries#entrycompleted) | An entry of the history is complete. | Replace the entry with this one: only this one is final. |
| [`agents.UnknownEvent`](/studio/agents/reference/events-and-entries#unknownevent) | An event of a type added after your SDK version. | Ignore it. |

Every event has an `id`, its position in the session's events, and a `turn_id`, the turn it happened in, or `None` for a session event between turns. A reply's first `TextDelta` has the `id` of its `EntryAdded`, as at `:110` below. Each history entry comes once as `EntryAdded`, then once as `EntryCompleted`, live and on replay.

To show each finished tool call while the turn runs, such as a progress bar, follow the `EntryCompleted` events whose entry is an [`agents.ToolResultEntry`](/studio/agents/reference/events-and-entries#toolresultentry). To push progress to an app that does not follow the session, use a hook: see [Live progress](/studio/agents/examples/cookbooks/live-progress).

### Follow a turn while you wait

Pass `on_event=`, a plain or async function, to `session.run()`, `turn.result()` or `agent.run()`. It gets the turn's events in order. When the turn ends, the last one is `TurnEnded`, whose `state` is the record the call returns:

```python title="events.py"
import asyncio

from mistralai import agents

from reviewer import payment_reviewer

def show(event: agents.Event) -> None:
    match event:
        case agents.TurnStarted():
            print(event.id, "turn started")
        case agents.CallbackOpened(callback):
            print(event.id, "waits for:", callback.title)
        case agents.CallbackResolved(callback_id):
            print(event.id, "answered:", callback_id)
        case agents.EntryAdded(entry=entry):
            print(event.id, "entry added:", type(entry).__name__)
        case agents.TextDelta(text=text):
            print(event.id, "text:", repr(text))
        case agents.EntryCompleted(entry=entry):
            print(event.id, "entry completed:", type(entry).__name__)
        case agents.TurnEnded(state):
            print(event.id, "turn ended:", type(state).__name__)
        case agents.SessionUpdated(status):
            print(event.id, "session:", status)
        case agents.UnknownEvent(type=event_type):
            print(event.id, "other event:", event_type)

async def main() -> None:
    session = await payment_reviewer.start_session()
    state = await session.run("Review transaction monitoring alert 4711.", on_event=show)

asyncio.run(main())
```

Output:

```txt
local:3f9c2e71-...:1 entry added: MessageEntry
local:3f9c2e71-...:2 entry completed: MessageEntry
local:3f9c2e71-...:3 turn started
local:3f9c2e71-...:4 session: running
local:3f9c2e71-...:5 entry added: UnknownEntry
local:3f9c2e71-...:18 entry completed: UnknownEntry
...
local:3f9c2e71-...:43 entry added: ToolCallEntry
local:3f9c2e71-...:44 entry completed: ToolCallEntry
local:3f9c2e71-...:45 entry added: ToolResultEntry
local:3f9c2e71-...:46 entry completed: ToolResultEntry
...
local:3f9c2e71-...:110 entry added: MessageEntry
local:3f9c2e71-...:110 text: 'Alert '
local:3f9c2e71-...:111 text: '4711 flags'
...
local:3f9c2e71-...:130 text: '** on it.'
local:3f9c2e71-...:131 entry completed: UnknownEntry
local:3f9c2e71-...:132 entry completed: MessageEntry
local:3f9c2e71-...:133 turn ended: Completed
```

The user's message comes first, as an entry, then the turn starts. Each entry of the turn comes as an `EntryAdded`, then an `EntryCompleted`: here the model's reasoning, as `UnknownEntry`, then a tool call and its result. The reply's text comes as `TextDelta` events between its two. A turn with [`permission_mode="ask"`](/studio/agents/learn/agent/approvals#one-decision-for-every-call-permission_mode) also sends a `CallbackOpened` for each approval it waits for, and a `CallbackResolved` once it has its answer.

Wait with `on_event=` to show a turn's events while an `on_approval=` function answers its approvals. Iterating events and waiting in one task blocks on an approval: run them in two tasks. To steer the turn and answer its approvals while you show it, see [Steer a turn while you follow it](/studio/agents/learn/runs/channel#steer-a-turn-while-you-follow-it).

### Show messages and tool calls as they come

Match [`EntryCompleted`](/studio/agents/reference/events-and-entries#entrycompleted) to show the turn's messages and tool calls: the user's message, each tool call and its result, and the agent's reply. To show the reply while the model writes it, print its [`TextDelta`](/studio/agents/reference/events-and-entries#textdelta) texts as they come. `TextDelta` comes only live: a replay, or a read that starts late, misses some or all of them. When the deltas you printed do not add up to the reply, its `EntryCompleted` gives what is missing: the rest of the text, or the whole text when the first deltas were missed:

```python
shown: dict[str, str] = {}  # the reply text printed so far, by entry id

def show_chat(event: agents.Event) -> None:
    match event:
        case agents.EntryCompleted(entry=agents.MessageEntry(role="user") as message):
            print("user:", message.text)
        case agents.EntryCompleted(entry=agents.ToolCallEntry(name, arguments)):
            print("calling", name, arguments)
        case agents.EntryCompleted(entry=agents.ToolResultEntry(name)):
            print(name, "returned")
        case agents.TextDelta(entry_id=entry_id, text=text):
            if entry_id not in shown:
                print("agent: ", end="")
            shown[entry_id] = shown.get(entry_id, "") + text
            print(text, end="", flush=True)  # the reply, while the model writes it
        case agents.EntryCompleted(entry=agents.MessageEntry(role="assistant") as reply):
            so_far = shown.pop(reply.id, "")
            if so_far and reply.text.startswith(so_far):
                print(reply.text[len(so_far) :])  # the rest, if the last deltas were missed
            else:  # no deltas, or the first ones missed
                print(("\n" if so_far else "") + "agent: " + reply.text)

async def chat() -> None:
    session = await payment_reviewer.start_session()
    await session.run("Review transaction monitoring alert 4711.", on_event=show_chat)
    await session.cancel()

asyncio.run(chat())
```

Output:

```txt
user: Review transaction monitoring alert 4711.
calling client.get_alert {'alert_id': '4711'}
client.get_alert returned
calling client.open_case {'alert_id': '4711', 'summary': 'Suspicious 9,800 EUR payment from FR76-3000-4471 ...', 'evidence': [...]}
client.open_case returned
agent: Alert 4711 flags a suspicious 9,800 EUR payment from account FR76-3000-4471 to a beneficiary added just 3
minutes earlier immediately after a password reset, with the amount sitting just under the 10,000 EUR reporting ...
```

### Replay and watch events

`turn.iter_events()` and `session.iter_events()` give events without driving the turn: they never return a record and never answer anything. Use them to show a session that another process drives.

`turn.iter_events()` gives one turn's events, from the previous turn's end, then stops at its end. For a turn that has ended, it replays them. Here `session` and `state` are the ones of `main()` above:

```python
async for event in session.turn(state.turn_id).iter_events():
    show(event)
```

Output:

```txt
local:3f9c2e71-...:1 entry added: MessageEntry
local:3f9c2e71-...:2 entry completed: MessageEntry
local:3f9c2e71-...:3 turn started
...
local:3f9c2e71-...:110 entry added: MessageEntry
local:3f9c2e71-...:110 text: 'Alert '
local:3f9c2e71-...:131 entry completed: UnknownEntry
local:3f9c2e71-...:132 entry completed: MessageEntry
local:3f9c2e71-...:133 turn ended: Completed
```

The replay has every entry's `EntryAdded` and `EntryCompleted`, as the live read did. A replay gives at most a reply's first `TextDelta`: read the reply's text from its `EntryCompleted`.

`session.iter_events(after=)` gives every turn's events, the ones the session has, then the live ones. It does not stop at a turn's end:

```python
await session.start_turn("Which case did you open? Reply with the case id only.")
async for event in session.iter_events(after=state):
    show(event)
    if isinstance(event, agents.TurnEnded):
        print(event.state.text)
        break
await session.cancel()
```

Output:

```txt
local:3f9c2e71-...:135 entry added: MessageEntry
local:3f9c2e71-...:136 entry completed: MessageEntry
local:3f9c2e71-...:137 turn started
local:3f9c2e71-...:138 session: running
...
local:3f9c2e71-...:149 text: 'CASE-'
local:3f9c2e71-...:150 text: '4711'
local:3f9c2e71-...:151 entry completed: UnknownEntry
local:3f9c2e71-...:152 entry completed: MessageEntry
local:3f9c2e71-...:153 turn ended: Completed
CASE-4711
```

### Continue from a cursor

A **cursor** is a position in the session's events: an event's `id`, or a record's `cursor`. Treat it as an opaque string: its format differs between a session in your process and one of an agent you deployed with Studio (self-hosted or Mistral-managed). `after=` takes a cursor or a record, in every call, and the events start right after that position, none repeated and none missed except `TextDelta` and `ToolCallArgumentsDelta`, which come only live (see [Show messages and tool calls as they come](#show-messages-and-tool-calls-as-they-come)):

- `after=state` reads from where the record `state` was taken. The second turn above starts after the first turn's record.
- `after=event.id` reads after that event. Store the `id` of the last event you showed, with the session id. For a deployed agent, a restarted process continues from there with `agent.session(session_id).iter_events(after=stored_id)`. A session in your process stops when the event loop that started it closes: see [Local: in your process](/studio/agents/learn/where-it-runs/local-runtime). After a `TurnEnded`, store its `id`. Its `state.cursor` is the same ID.

Without `after=`, `session.iter_events()` starts at the session's start, and `turn.iter_events()` after the previous turn's end.

`on_event=` gets the events up to the record the call returns, so a next call with `after=` that record misses no event except `TextDelta` and `ToolCallArgumentsDelta`, and repeats none.

### Next
