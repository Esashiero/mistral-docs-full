# Events and history entries

Source: /studio/agents/reference/events-and-entries

> The events that `iter_events` and `on_event` give, and the entries of a session's history.

The events that `iter_events` and `on_event` give, and the entries of a session's history.

Guides: [Events](/studio/agents/learn/sessions/events) and [History entries](/studio/agents/learn/sessions/history-entries).

| Name | What it is |
| --- | --- |
| [`Event`](#event) | One event of a session. |
| [`TurnStarted`](#turnstarted) | A turn started. |
| [`TurnUpdated`](#turnupdated) | A turn's status changed: `"blocked"` when it waits on a callback, such as an approval, `"running"` when it runs again, `"terminated"` once it has ended, and an [`UnknownValue`](/studio/agents/reference/listing-and-client#unknownvalue) for a status added after your SDK version, with which the turn still runs. |
| [`TurnEnded`](#turnended) | A turn ended. |
| [`CallbackOpened`](#callbackopened) | The turn waits on a callback, such as an approval. |
| [`CallbackResolved`](#callbackresolved) | A callback was answered or closed. |
| [`SessionUpdated`](#sessionupdated) | The session changed: its status, or its title, or it was archived. |
| [`Notice`](#notice) | A notice for the developer or the user, which the model does not get. |
| [`EntryAdded`](#entryadded) | An entry was added to the session's history: a message, a tool call, a tool's result, or another entry. |
| [`EntryCompleted`](#entrycompleted) | An entry of the session's history is complete: `entry` is the whole entry, final. |
| [`TextDelta`](#textdelta) | Text the model just wrote, while it writes a message. |
| [`ToolCallArgumentsDelta`](#toolcallargumentsdelta) | Arguments the model just wrote, while it writes a tool call. |
| [`UnknownEvent`](#unknownevent) | An event type added after your SDK version. |
| [`MessageEntry`](#messageentry) | A message in a session's history: the user's, the model's, a system message or a context message. |
| [`ContextMessage`](#contextmessage) | A context message in a session's history: text the model got with a turn's input, which is not the user's own message. |
| [`ToolCallEntry`](#toolcallentry) | A tool call in a session's history: the model called a tool. |
| [`ToolResultEntry`](#toolresultentry) | A tool's result in a session's history: the pair of a [`ToolCallEntry`](#toolcallentry). |
| [`UnknownEntry`](#unknownentry) | An entry of a type added after your SDK version, or one this version reads only as raw data, such as a checkpoint. |

### Events

#### `Event`

```python
class Event(*, id: str, session_id: str, turn_id: str | None)
```

One event of a session.

`id` is its position in the session's log. `turn_id` is the turn it happened in, or
`None` between turns or when the event does not name its turn.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Event.id"></a>`id` | `str` | required | The event's position in the session's log. |
| <a id="Event.session_id"></a>`session_id` | `str` | required | The ID of the session. |
| <a id="Event.turn_id"></a>`turn_id` | `str \| None` | required | The ID of the turn the event happened in, or `None` when it happened between turns or the turn is not known. |

#### `TurnStarted`

```python
class TurnStarted(*, id: str, session_id: str, turn_id: str | None)
```

A turn started.

Inherits `id`, `session_id` and `turn_id` from [`Event`](#event).

#### `TurnUpdated`

```python
class TurnUpdated(
    *,
    id: str,
    session_id: str,
    turn_id: str,
    status: Literal['running', 'blocked', 'terminated'] | UnknownValue,
)
```

A turn's status changed: `"blocked"` when it waits on a callback, such as an approval,
`"running"` when it runs again, `"terminated"` once it has ended, and an [`UnknownValue`](/studio/agents/reference/listing-and-client#unknownvalue)
for a status added after your SDK version, with which the turn still runs. `turn_id` is always that turn's ID.

An open callback comes as [`CallbackOpened`](#callbackopened), and the turn's end as [`TurnEnded`](#turnended), which has
its record.

Inherits `id` and `session_id` from [`Event`](#event).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="TurnUpdated.turn_id"></a>`turn_id` | `str` | required | The ID of the turn, always set. |
| <a id="TurnUpdated.status"></a>`status` | `Literal['running', 'blocked', 'terminated'] \| UnknownValue` | required | `"blocked"` when the turn waits on a callback, such as an approval, `"running"` when it runs again, `"terminated"` once it has ended ([`TurnEnded`](#turnended) has its record), or an [`UnknownValue`](/studio/agents/reference/listing-and-client#unknownvalue) for a status added after your SDK version, such as `"paused"`, with which the turn still runs. |

#### `TurnEnded`

```python
class TurnEnded(
    *,
    id: str,
    session_id: str,
    turn_id: str | None,
    state: Completed[Any] | Interrupted | Failed | UnknownOutcome,
)
```

A turn ended. `state` is the turn's final record, the same one that the call delivering this event
returns. With an output type, its [`Completed.output`](/studio/agents/reference/turn-records#completed) is parsed, as on `agent.run`.

To read the events after it, pass `after=` its `id`. `state.cursor` is the same ID, also for
a turn that ended with its session.

Inherits `id`, `session_id` and `turn_id` from [`Event`](#event).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="TurnEnded.state"></a>`state` | `Completed[Any] \| Interrupted \| Failed \| UnknownOutcome` | required | The turn's record. |

#### `CallbackOpened`

```python
class CallbackOpened(*, id: str, session_id: str, turn_id: str | None, callback: OpenCallback)
```

The turn waits on a callback, such as an approval.

Inherits `id`, `session_id` and `turn_id` from [`Event`](#event).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="CallbackOpened.callback"></a>`callback` | `OpenCallback` | required | The callback that the turn waits on. |

#### `CallbackResolved`

```python
class CallbackResolved(*, id: str, session_id: str, turn_id: str | None, callback_id: str)
```

A callback was answered or closed.

`turn_id` is the turn that opened the callback, or `None` when the resolution does not name
its turn.

Inherits `id`, `session_id` and `turn_id` from [`Event`](#event).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="CallbackResolved.callback_id"></a>`callback_id` | `str` | required | The ID of the callback. |

#### `SessionUpdated`

```python
class SessionUpdated(
    *,
    id: str,
    session_id: str,
    turn_id: str | None,
    status: Literal['running', 'waiting', 'terminated'] | UnknownValue,
    title: str | None,
    archived: bool,
)
```

The session changed: its status, or its title, or it was archived.

`status` is `"running"` while a turn is active, `"waiting"` when no turn is, and
`"terminated"` once the session has ended, and an [`UnknownValue`](/studio/agents/reference/listing-and-client#unknownvalue) for a status added
after your SDK version. `title` is the session's title, or `None` when it has none yet. `archived` is
whether the session is archived. `turn_id` is always `None`: a change of the session belongs
to no turn, even one made while a turn runs.

Inherits `id`, `session_id` and `turn_id` from [`Event`](#event).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="SessionUpdated.status"></a>`status` | `Literal['running', 'waiting', 'terminated'] \| UnknownValue` | required | `"running"` while a turn is active, `"waiting"` when no turn is, `"terminated"` once the session has ended, or an [`UnknownValue`](/studio/agents/reference/listing-and-client#unknownvalue) for a status added after your SDK version, such as `"paused"`. |
| <a id="SessionUpdated.title"></a>`title` | `str \| None` | required | The session's title, or `None` when it has none yet. |
| <a id="SessionUpdated.archived"></a>`archived` | `bool` | required | Whether the session is archived. |

#### `Notice`

```python
class Notice(
    *,
    id: str,
    session_id: str,
    turn_id: str | None,
    message: str,
    level: Literal['info', 'warning', 'error'] | UnknownValue,
    source: str | None,
    details: JsonValue = None,
)
```

A notice for the developer or the user, which the model does not get.

For example, a connector or an MCP server whose tools cannot be used now, a guessed context
window, or a notice a hook shows the user in a deployed or served agent (a local session shows
none), which has no `source` and no `details`. `level` is `"info"`, `"warning"` or `"error"`, or an
[`UnknownValue`](/studio/agents/reference/listing-and-client#unknownvalue) for a level added after your SDK version. `source` names what the notice is about,
such as `"mistral_connectors:notion"` for one connector, or is `None`.
`details` is its data, such as `{"source_id": "mistral_connectors:notion",
"connector": "notion", "status": "unavailable", "reason": "..."}` for a connector; do not
change it, copy it first. For an MCP server that cannot be used, `source` is the server's ID
and `details["reason"]` says why: `"credential_rejected"` (HTTP 401 or 403),
`"oauth_required"` (HTTP 401 with an OAuth challenge to a request without a credential),
`"credential_unavailable"`, `"unreachable"`, `"timeout"`, `"invalid_catalog"` or
`"request_failed"`. A failure of another kind has no `reason`.

For an MCP server that lists tools whose input schema type is not `"object"`, the session
continues without those tools. One notice names them all; its `source` is the server's ID and
`details["reason"]` is `"tool_schema_not_object"`. `turn_id` is the turn this notice belongs to,
or `None`: the same in every read.

Inherits `id`, `session_id` and `turn_id` from [`Event`](#event).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Notice.message"></a>`message` | `str` | required | The notice's text. |
| <a id="Notice.level"></a>`level` | `Literal['info', 'warning', 'error'] \| UnknownValue` | required | How serious the notice is: `"info"`, `"warning"` or `"error"`, or an [`UnknownValue`](/studio/agents/reference/listing-and-client#unknownvalue) for a level added after your SDK version. |
| <a id="Notice.source"></a>`source` | `str \| None` | required | What the notice is about, such as `"mistral_connectors:notion"` for one connector, or `None`. |
| <a id="Notice.details"></a>`details` | `JsonValue` | `None` | The notice's data, such as `{"source_id": "mistral_connectors:notion", "connector": "notion", "status": "unavailable", "reason": "..."}` for a connector. Do not change it, copy it first. |

#### `EntryAdded`

```python
class EntryAdded(
    *,
    id: str,
    session_id: str,
    turn_id: str | None,
    entry: MessageEntry | ToolCallEntry | ToolResultEntry | UnknownEntry,
)
```

An entry was added to the session's history: a message, a tool call, a tool's result, or
another entry.

`entry` is the entry as it was first added: a [`MessageEntry`](#messageentry) (the user's input,
the model's text, a [`ContextMessage`](#contextmessage) the model got with the input), a
[`ToolCallEntry`](#toolcallentry), a [`ToolResultEntry`](#toolresultentry) (its `tool_call_id` is the call's, a
client tool's too), or an [`UnknownEntry`](#unknownentry) for an entry of a type added after your SDK
version, or one this version reads only as raw data, such as a checkpoint. It can be
incomplete: a message the model is writing has its first text, a tool call the model is writing
has `arguments` `None`, a tool's result added while the tool runs has no content yet. The
whole entry comes as [`EntryCompleted`](#entrycompleted), after it.
`turn_id` is the entry's, the same in every read.

Inherits `id`, `session_id` and `turn_id` from [`Event`](#event).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="EntryAdded.entry"></a>`entry` | `MessageEntry \| ToolCallEntry \| ToolResultEntry \| UnknownEntry` | required | The entry as it was first added, possibly incomplete. |

#### `EntryCompleted`

```python
class EntryCompleted(
    *,
    id: str,
    session_id: str,
    turn_id: str | None,
    entry: MessageEntry | ToolCallEntry | ToolResultEntry | UnknownEntry,
)
```

An entry of the session's history is complete: `entry` is the whole entry, final.

Every entry comes as [`EntryAdded`](#entryadded) first, then once as `EntryCompleted`, also one
added complete, such as the user's message. `entry` and `turn_id` are as in
[`EntryAdded`](#entryadded). A reader that starts after an entry's [`EntryAdded`](#entryadded) gets only its
`EntryCompleted`.

Inherits `id`, `session_id` and `turn_id` from [`Event`](#event).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="EntryCompleted.entry"></a>`entry` | `MessageEntry \| ToolCallEntry \| ToolResultEntry \| UnknownEntry` | required | The whole entry, final. |

#### `TextDelta`

```python
class TextDelta(*, id: str, session_id: str, turn_id: str | None, entry_id: str, text: str)
```

Text the model just wrote, while it writes a message.

`entry_id` is the ID of the message's entry: the deltas come after its [`EntryAdded`](#entryadded)
and before its [`EntryCompleted`](#entrycompleted), which has all the text. The text the message was
added with comes right after its [`EntryAdded`](#entryadded), with the same `entry_id`. `text` is the new text:
the deltas of one entry, joined, are its text so far, when none was missed. Keep the completed
entry's text: when the model's call is retried, the message can be written again from its
start, under the same ID. Deltas are live only: a reader that joins late or reads again after
a cursor can miss some, or all, of a message's deltas, never its entry events. Once the turn
ends, read the message's entry, not its deltas.

Inherits `id`, `session_id` and `turn_id` from [`Event`](#event).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="TextDelta.entry_id"></a>`entry_id` | `str` | required | The ID of the message's entry. |
| <a id="TextDelta.text"></a>`text` | `str` | required | The new text. |

#### `ToolCallArgumentsDelta`

```python
class ToolCallArgumentsDelta(
    *,
    id: str,
    session_id: str,
    turn_id: str | None,
    entry_id: str,
    json: str,
)
```

Arguments the model just wrote, while it writes a tool call.

`entry_id` is the ID of the tool call's entry: the deltas come after its [`EntryAdded`](#entryadded),
whose `arguments` is `None`, and before its [`EntryCompleted`](#entrycompleted), which has the final
arguments. `json` is the new raw JSON text: the deltas of one entry, joined, are the
arguments written so far, which may not parse until the call is complete. Keep the completed
entry's arguments: a call whose stream is cut can complete with `arguments` `None`. Deltas are live only,
like [`TextDelta`](#textdelta): a reader can miss some, or all, of a call's deltas, never its entry
events. A session on a Mistral model streams its tool calls, so it sends these deltas.

Inherits `id`, `session_id` and `turn_id` from [`Event`](#event).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="ToolCallArgumentsDelta.entry_id"></a>`entry_id` | `str` | required | The ID of the tool call's entry. |
| <a id="ToolCallArgumentsDelta.json"></a>`json` | `str` | required | The new raw JSON text of the arguments. |

#### `UnknownEvent`

```python
class UnknownEvent(
    *,
    id: str,
    session_id: str,
    turn_id: str | None,
    type: str,
    raw: dict[str, JsonValue] = {},
)
```

An event type added after your SDK version. `type` names it, and `raw` holds its data.

New event types are added in minor versions. Ignore the event types that you do not know.
`turn_id` is always `None`; read `raw` for the event's data.

Inherits `id`, `session_id` and `turn_id` from [`Event`](#event).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="UnknownEvent.type"></a>`type` | `str` | required | The event's type. |
| <a id="UnknownEvent.raw"></a>`raw` | `dict[str, JsonValue]` | `{}` | The event's data, unparsed. |

### History entries

#### `MessageEntry`

```python
class MessageEntry(
    *,
    id: str,
    turn_id: str | None,
    role: Literal['user', 'assistant', 'system', 'context'],
    content: tuple[ContentBlock, ...],
)
```

A message in a session's history: the user's, the model's, a system message or a context message.

`id` and `turn_id` are as in [`ToolCallEntry`](#toolcallentry). `role` is `"user"` for a turn's
input or a steer, `"assistant"` for the model's text, `"system"` for a system message
given in a session's starting history, and `"context"` for a [`ContextMessage`](#contextmessage).
`content` is the message's content blocks, the block classes of a turn's input; `text` is
their text, joined. A message another agent sent this session's model is an
[`UnknownEntry`](#unknownentry) of type `"message"`, with its sender in `raw`.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="MessageEntry.id"></a>`id` | `str` | required | The entry's ID in the history. |
| <a id="MessageEntry.turn_id"></a>`turn_id` | `str \| None` | required | The turn this entry belongs to, or `None` when it is not part of a turn, for example in a history given at the session's start. |
| <a id="MessageEntry.role"></a>`role` | `Literal['user', 'assistant', 'system', 'context']` | required | `"user"` for a turn's input or a steer, `"assistant"` for the model's text, `"system"` for a system message given in a session's starting history, `"context"` for a [`ContextMessage`](#contextmessage). |
| <a id="MessageEntry.content"></a>`content` | `tuple[ContentBlock, ...]` | required | The message's content blocks, the block classes of a turn's input. |

| Attribute | Type | Description |
| --- | --- | --- |
| `text` | `str` | The text of the message's text blocks, joined; `""` when it has none. |

#### `ContextMessage`

```python
class ContextMessage(
    *,
    id: str,
    turn_id: str | None,
    content: tuple[ContentBlock, ...],
    kind: Literal['input', 'capability_source'],
    source: str | None,
)
```

A context message in a session's history: text the model got with a turn's input, which is
not the user's own message.

It is a [`MessageEntry`](#messageentry) whose `role` is `"context"`; `id`, `turn_id`,
`content` and `text` are as there. `kind` says who added it: `"input"` for a context
message sent with a message, `"capability_source"` for one the session added about a tool
source, such as a connector whose tools cannot be used now, or are back. `source` names
that tool source, such as `"mistral_connectors:notion"`, as in [`Notice`](#notice); it is
`None` for a context message sent with a message. The model gets it just before the input
of the turn start or the steer that carried it; the history has it after that input.

Inherits `id`, `turn_id` and `content` from [`MessageEntry`](#messageentry).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="ContextMessage.kind"></a>`kind` | `Literal['input', 'capability_source']` | required | Who added it: `"input"` for a context message sent with a message, `"capability_source"` for one the session added about a tool source. |
| <a id="ContextMessage.source"></a>`source` | `str \| None` | required | The tool source it is about, such as `"mistral_connectors:notion"`, or `None` for a context message sent with a message. |

| Attribute | Type | Description |
| --- | --- | --- |
| `role` | `Literal['context']` | Always `"context"`. |

#### `ToolCallEntry`

```python
class ToolCallEntry(
    *,
    id: str,
    turn_id: str | None,
    tool_call_id: str,
    name: str,
    arguments: JsonValue,
)
```

A tool call in a session's history: the model called a tool.

`id` is the entry's ID in the history. `turn_id` is the turn the call was made in, or
`None` when the entry is not part of a turn, for example in a history given at the session's
start. `tool_call_id` names the call: the tool's result carries the same ID.
`name` is the tool's full ID, such as `client.get_weather`, as in [`ToolCall`](/studio/agents/reference/turn-records#toolcall).
`arguments` is the call's arguments: the model's, or the ones a `pre_tool_call` hook set (a
skipped call keeps the model's). Do not change it, copy it first. A call can be added as soon as
the model starts it, with `arguments` `None`; its [`EntryCompleted`](#entrycompleted) has the arguments.
Its `name` is already the tool's full ID when it is added. If it never runs, as when the model
call fails or the turn ends first, it completes with `arguments` `None` and its
[`ToolResultEntry`](#toolresultentry) has `is_error` `True`. One left open by a model
call that was stopped, or by a session that ended mid-turn, completes with `arguments` `None`
and no result.

This is a history entry. [`ToolCall`](/studio/agents/reference/turn-records#toolcall) stays the item of [`Completed.tool_calls`](/studio/agents/reference/turn-records#completed).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="ToolCallEntry.id"></a>`id` | `str` | required | The entry's ID in the history. |
| <a id="ToolCallEntry.turn_id"></a>`turn_id` | `str \| None` | required | The turn this entry belongs to, or `None` when it is not part of a turn, for example in a history given at the session's start. |
| <a id="ToolCallEntry.tool_call_id"></a>`tool_call_id` | `str` | required | The ID of the call: the tool's result carries the same ID. |
| <a id="ToolCallEntry.name"></a>`name` | `str` | required | The tool's full ID, such as `client.get_weather`, as in [`ToolCall`](/studio/agents/reference/turn-records#toolcall). |
| <a id="ToolCallEntry.arguments"></a>`arguments` | `JsonValue` | required | The call's arguments: the model's, or the ones a `pre_tool_call` hook set (a skipped call keeps the model's), or `None` while the model writes the call, or when it never ran. Do not change it, copy it first. |

#### `ToolResultEntry`

```python
class ToolResultEntry(
    *,
    id: str,
    turn_id: str | None,
    tool_call_id: str,
    name: str | None,
    content: tuple[ContentBlock, ...],
    structured_content: JsonValue,
    is_error: bool,
    meta: dict[str, JsonValue] = {},
)
```

A tool's result in a session's history: the pair of a [`ToolCallEntry`](#toolcallentry).

`id` and `turn_id` are as in [`ToolCallEntry`](#toolcallentry). `tool_call_id` is the ID of the call
this result answers. `name` is the tool's full ID, such as `client.get_weather`, or `None`
when it is not known.
`content` is the content blocks the tool returned, the block classes of a turn's input; a
tool that returned a string has one text block. `structured_content` is the tool's structured
output, such as a dict, or `None` when it returned none. `is_error` is `True` when the
call failed: `content` then holds the error's content blocks, or its message as one text
block. `structured_content` then holds the failed call's output, if any, such as a failed
command's stdout and stderr. `meta` is the result's metadata for the client, as MCP's
`_meta` and as in [`ToolResult`](/studio/agents/reference/tools#toolresult); it is empty when there is none. Do not change
`structured_content` or `meta`, copy them first.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="ToolResultEntry.id"></a>`id` | `str` | required | The entry's ID in the history. |
| <a id="ToolResultEntry.turn_id"></a>`turn_id` | `str \| None` | required | The turn this entry belongs to, or `None` when it is not part of a turn. |
| <a id="ToolResultEntry.tool_call_id"></a>`tool_call_id` | `str` | required | The ID of the call this result answers. |
| <a id="ToolResultEntry.name"></a>`name` | `str \| None` | required | The tool's full ID, such as `client.get_weather`, or `None` when it is not known. |
| <a id="ToolResultEntry.content"></a>`content` | `tuple[ContentBlock, ...]` | required | The content blocks the tool returned, the block classes of a turn's input; a tool that returned a string has one text block. For a failed call, the error's content blocks, or its message as one text block. |
| <a id="ToolResultEntry.structured_content"></a>`structured_content` | `JsonValue` | required | The tool's structured output, such as a dict, or `None` when it returned none. For a failed call, its output, if any, such as a failed command's stdout and stderr. |
| <a id="ToolResultEntry.is_error"></a>`is_error` | `bool` | required | `True` when the call failed. |
| <a id="ToolResultEntry.meta"></a>`meta` | `dict[str, JsonValue]` | `{}` | The result's metadata for the client, as MCP's `_meta` and as in [`ToolResult`](/studio/agents/reference/tools#toolresult); empty when there is none. |

#### `UnknownEntry`

```python
class UnknownEntry(*, id: str, turn_id: str | None, type: str, raw: dict[str, JsonValue])
```

An entry of a type added after your SDK version, or one this version reads only as raw data, such
as a checkpoint. `type` names it, and `raw` holds its data.

The entry keeps its place in the history instead of failing the read. `id` and `turn_id` are
as in [`ToolCallEntry`](#toolcallentry). A later SDK version can give a typed entry instead.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="UnknownEntry.id"></a>`id` | `str` | required | The entry's ID in the history. |
| <a id="UnknownEntry.turn_id"></a>`turn_id` | `str \| None` | required | The turn this entry belongs to, or `None` when it is not part of a turn. |
| <a id="UnknownEntry.type"></a>`type` | `str` | required | The entry's type, such as `"checkpoint"`. |
| <a id="UnknownEntry.raw"></a>`raw` | `dict[str, JsonValue]` | required | The whole entry as a JSON object, unparsed, with its camelCase field names and its `type`. Do not change it, copy it first. |
