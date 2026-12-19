# Session and Turn

Source: /studio/agents/reference/session-and-turn

> The handles of a session and of its turns, and what a turn takes as input.

The handles of a session and of its turns, and what a turn takes as input.

Guides: [Sessions](/studio/agents/learn/sessions) and [Turns and the turn record](/studio/agents/learn/sessions/turns).

| Name | What it is |
| --- | --- |
| [`Session`](#session) | A session, named by its ID. |
| [`Turn`](#turn) | A turn of a session, named by its ID. |
| [`SessionInput`](#sessioninput) | A value you pass when you start a session, which tools and hooks can read. |
| [`Depends`](#depends) | Mark an `Annotated` parameter as a session input: `Annotated[T, agents.Depends()]`. |
| [`HistoryImportEntry`](#historyimportentry) | An entry of a history that seeds a new session, as `history=` takes it: a message, the model's reasoning, a tool call, a tool result or a snapshot. |
| [`HistoryImportMessage`](#historyimportmessage) | A message of the history: what the user, the model or the system said. |
| [`HistoryImportReasoning`](#historyimportreasoning) | The model's reasoning, as a history entry. |
| [`HistoryImportToolCall`](#historyimporttoolcall) | A tool call the model made, as a history entry. |
| [`HistoryImportToolResult`](#historyimporttoolresult) | The result of a tool call, as a history entry: `result` or `error`, not both. |
| [`HistoryImportSnapshot`](#historyimportsnapshot) | Data saved in the history that the model does not see. |
| [`TextContentBlock`](#textcontentblock) | A block of text. |
| [`ImageContentBlock`](#imagecontentblock) | An image, by URI. |
| [`AudioContentBlock`](#audiocontentblock) | An audio clip, by URI. |
| [`ResourceLinkContentBlock`](#resourcelinkcontentblock) | A link to a resource, such as a file, that the block does not hold. |
| [`EmbeddedResourceContentBlock`](#embeddedresourcecontentblock) | A resource, such as a file, held in the block as text or as base64 data. |
| [`UnknownContentBlock`](#unknowncontentblock) | A content block of a type added after your SDK version. |
| [`ContentAnnotations`](#contentannotations) | MCP block annotations: who a block is for and how much it matters. |

### `Session`

```python
class Session
```

A session, named by its ID. Binding one with `agent.session(session_id)` sends no request.

Get one with `await agent.start_session()`, or bind a stored ID with
`agent.session(session_id)`. Both keep the agent's `output_type` for `run`, and for the
`get` and `result` of the session's turns.

`on_approval` answers the approvals of the session and its subagents while `session.run` or
`turn.result` waits, with [`AllowApproval`](/studio/agents/reference/approvals#allowapproval), [`DenyApproval`](/studio/agents/reference/approvals#denyapproval) or [`agents.KeepCallbackOpen()`](/studio/agents/reference/approvals#keepcallbackopen).
`on_sign_in` answers their sign-ins with a [`SignInAnswer`](/studio/agents/reference/approvals#signinanswer) or [`agents.KeepCallbackOpen()`](/studio/agents/reference/approvals#keepcallbackopen).
`on_client_tool` answers their client tool calls, so the wait does not return [`Blocked`](/studio/agents/reference/turn-records#blocked) on
them. An approval or sign-in handler that raises, or returns anything else, leaves its callback
open, and the waiting call raises while the turn keeps running. A client tool answer or
`on_client_tool` handler that raises follows the agent's `tool_errors`, as on `agent.run`:
by default the model reads that the call failed and the wait continues. Two waits at once in one
event loop share the answers: the answer runs once per client tool call.

Two handles are equal when they name the same session in the same place: the same Mistral API
for a deployed agent, however you loaded it, or the same local runtime. Keep them in a set or
as dictionary keys.

| Attribute | Type | Description |
| --- | --- | --- |
| `id` | `str` | The session's ID. |

#### `Session.turn`

```python
def turn(turn_id: str) -> Turn
```

Return the handle of a turn of this session. Sends no request.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Session.turn.turn_id"></a>`turn_id` | `str` | required | The ID of the turn. |

#### `Session.send_message`

```python
async def send_message(
    content: str | Sequence[TextContentBlock | ImageContentBlock | AudioContentBlock | ResourceLinkContentBlock | EmbeddedResourceContentBlock | Mapping[str, Any]],
    *,
    idempotency_key: str | None = None,
) -> Turn
```

Send a message: the session starts a turn, or adds the message to the running one.

`turn.started` says which: `True` for a new turn, `False` for the running one.

Raises [`agents.SessionBusyError`](/studio/agents/reference/errors#sessionbusyerror) when the session still cannot take the message after its retries;
nothing was applied. On a deployed agent, raises [`agents.RateLimitError`](/studio/agents/reference/errors#ratelimiterror) when the message would start a
turn while too many of your sessions run a turn at once; nothing was applied. A message the session refuses,
such as one with an image URI it does not take, one too large for a deployed agent, or one that links a file
upload that expired or is unknown, raises [`agents.SessionMessageRejectedError`](/studio/agents/reference/errors#sessionmessagerejectederror); nothing was applied. Audio or an inline SVG image raises [`agents.UnsupportedAgentFeatureError`](/studio/agents/reference/errors#unsupportedagentfeatureerror) before any request.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Session.send_message.content"></a>`content` | `str \| Sequence[TextContentBlock \| ImageContentBlock \| AudioContentBlock \| ResourceLinkContentBlock \| EmbeddedResourceContentBlock \| Mapping[str, Any]]` | required | The message: a string or content blocks. |
| <a id="Session.send_message.idempotency_key"></a>`idempotency_key` | `str \| None` | `None` | Makes the send safe to retry: the same key returns the same turn, whatever the message. Use a new key for each message. |

#### `Session.upsert_instructions`

```python
async def upsert_instructions(key: str, content: str, *, idempotency_key: str | None = None) -> None
```

Set the instructions held under `key`, replacing any text the key held.

Instructions are standing text the model follows until you replace or delete them, such as
`"Repository: acme/web."`. The change starts no turn: the running turn's model reads it at its next
call, or the next turn's first call reads it. When `key` held text, the model reads that the earlier
text no longer applies. After a compaction the model keeps each key once, with its newest text.

Raises [`agents.SessionInstructionsRejectedError`](/studio/agents/reference/errors#sessioninstructionsrejectederror) when the instructions do not fit the room the
session gives them; nothing was applied. A subagent's session takes no instructions, and an agent
deployed with an SDK older than this method refuses them, both with
[`agents.UnsupportedSessionProcedureError`](/studio/agents/reference/errors#unsupportedsessionprocedureerror). A `key`, `content` or `idempotency_key` that breaks the
rules below raises [`agents.SdkError`](/studio/agents/reference/errors#sdkerror) before any request.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Session.upsert_instructions.key"></a>`key` | `str` | required | 1 to 128 letters, digits, `.`, `_`, `:` or `-`, not starting with `core.` or `core:` in any letter case. The model sees it, so do not put an identifier there that the model must not read. |
| <a id="Session.upsert_instructions.content"></a>`content` | `str` | required | The text, which must not be blank. |
| <a id="Session.upsert_instructions.idempotency_key"></a>`idempotency_key` | `str \| None` | `None` | 1 to 256 characters that make the call safe to retry: the same key returns the first answer without applying the change again. Defaults to a new key per call. |

#### `Session.delete_instructions`

```python
async def delete_instructions(key: str, *, idempotency_key: str | None = None) -> None
```

Delete the instructions held under `key`: the model reads that they no longer apply.

After a compaction nothing of them is left. A key that holds no instructions changes nothing. It
raises what `upsert_instructions` raises, including [`agents.SdkError`](/studio/agents/reference/errors#sdkerror) for a `key` or
`idempotency_key` that breaks its rules.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Session.delete_instructions.key"></a>`key` | `str` | required | The key the instructions are held under. |
| <a id="Session.delete_instructions.idempotency_key"></a>`idempotency_key` | `str \| None` | `None` | Makes the call safe to retry, as for `upsert_instructions`. |

#### `Session.start_turn`

```python
async def start_turn(
    content: str | Sequence[TextContentBlock | ImageContentBlock | AudioContentBlock | ResourceLinkContentBlock | EmbeddedResourceContentBlock | Mapping[str, Any]],
    *,
    idempotency_key: str | None = None,
) -> Turn | Busy
```

Start a new turn. Returns [`Busy`](/studio/agents/reference/turn-records#busy), with the running turn in `busy.turn`, when one is active.

The same `idempotency_key` returns the turn that key started, whatever the message. A retry
with a key refused with [`Busy`](/studio/agents/reference/turn-records#busy) starts a turn once the running one ends. A start never
joins a running turn, so `turn.started` is `True`.

Raises [`SessionBusyError`](/studio/agents/reference/errors#sessionbusyerror) when the session cannot take a start for another reason, such
as a limit on running subagents; nothing was applied. On a deployed agent, raises
[`agents.RateLimitError`](/studio/agents/reference/errors#ratelimiterror) when too many of your sessions run a turn at once; nothing was applied.
A message the session refuses, such as one with an image URI that a deployed agent does not take, one too large
for a deployed agent, or one that links a file upload that expired or is unknown, raises
[`agents.SessionMessageRejectedError`](/studio/agents/reference/errors#sessionmessagerejectederror); nothing was applied. Audio or an inline SVG image raises [`agents.UnsupportedAgentFeatureError`](/studio/agents/reference/errors#unsupportedagentfeatureerror) before any request.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Session.start_turn.content"></a>`content` | `str \| Sequence[TextContentBlock \| ImageContentBlock \| AudioContentBlock \| ResourceLinkContentBlock \| EmbeddedResourceContentBlock \| Mapping[str, Any]]` | required | The message that starts the turn: a string or content blocks. |
| <a id="Session.start_turn.idempotency_key"></a>`idempotency_key` | `str \| None` | `None` | Names the start, so a retry with it returns the turn it started. |

#### `Session.run`

```python
async def run(
    content: str | Sequence[TextContentBlock | ImageContentBlock | AudioContentBlock | ResourceLinkContentBlock | EmbeddedResourceContentBlock | Mapping[str, Any]],
    *,
    output_type: type[BaseModel] | None = None,
    idempotency_key: str | None = None,
    timeout: float | None = None,
    on_event: Callable[[Event], Awaitable[None] | None] | None = None,
) -> TurnState[Any] | Busy
```

Start a turn and wait for it to end, or to wait on a callback; return its record.

Returns [`Busy`](/studio/agents/reference/turn-records#busy) when another turn is active. It is `start_turn`, then
`turn.result(timeout=, on_event=)`: leaving the wait does not stop the turn. With the
handle's `on_client_tool`, it raises what [`Turn.result`](#turn-result) raises for a client tool answer.
A message the session refuses, such as one with an image URI that a deployed agent does not take, one too large
for a deployed agent, or one that links a file upload that expired or is unknown, raises
[`agents.SessionMessageRejectedError`](/studio/agents/reference/errors#sessionmessagerejectederror); nothing was applied. Audio or an inline SVG image raises [`agents.UnsupportedAgentFeatureError`](/studio/agents/reference/errors#unsupportedagentfeatureerror) before any request.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Session.run.content"></a>`content` | `str \| Sequence[TextContentBlock \| ImageContentBlock \| AudioContentBlock \| ResourceLinkContentBlock \| EmbeddedResourceContentBlock \| Mapping[str, Any]]` | required | The message that starts the turn: a string or content blocks. |
| <a id="Session.run.output_type"></a>`output_type` | `type[BaseModel] \| None` | `None` | A Pydantic model that this turn's answer must match, instead of the handle's agent's own `output_type`: the model answers in its format, and it validates the output of a [`Completed`](/studio/agents/reference/turn-records#completed) record (see [`Turn.result`](#turn-result)). Without it, the agent's `output_type` does both, if it has one. Anything other than a model class, such as `list[str]`, raises [`SdkError`](/studio/agents/reference/errors#sdkerror) before the start. |
| <a id="Session.run.idempotency_key"></a>`idempotency_key` | `str \| None` | `None` | Names the start, so a retry with it returns the turn it started. |
| <a id="Session.run.timeout"></a>`timeout` | `float \| None` | `None` | The most seconds to wait for the turn, not counting the start. An `on_approval` or `on_sign_in` handler's time counts; your client-tool code does not. `None` waits with no limit. |
| <a id="Session.run.on_event"></a>`on_event` | `Callable[[Event], Awaitable[None] \| None] \| None` | `None` | A plain or async function called with each of the turn's events while the call waits. When the turn has ended, the last event is [`TurnEnded`](/studio/agents/reference/events-and-entries#turnended). |

#### `Session.iter_events`

```python
def iter_events(*, after: TurnState[object] | str | None = None) -> AsyncIterator[Event]
```

Yield the session's events after `after`, a record or a cursor, or from its start.

It follows the session until the session ends, and never changes anything. It reads each
ended turn, so each [`TurnEnded`](/studio/agents/reference/events-and-entries#turnended) carries its record, as `turn.get()` reads it: with the
handle's agent's `output_type`, its [`Completed.output`](/studio/agents/reference/turn-records#completed) is parsed.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Session.iter_events.after"></a>`after` | `TurnState[object] \| str \| None` | `None` | A record or a cursor to continue after. `None` starts at the session's start. |

| Raises | |
| --- | --- |
| [`ObservationLost`](/studio/agents/reference/errors#observationlost) | The session's events could not be read again; continue after its cursor. |
| [`InvalidCursorError`](/studio/agents/reference/errors#invalidcursorerror) | At the first iteration, `after` is a record or a cursor of another session, or a cursor that is not valid. |

#### `Session.cancel`

```python
async def cancel() -> None
```

End the session and its subagents. A session that already ended is left as it is.

Running turns are interrupted, and the session takes no new command: a later send raises
[`SessionTerminatedError`](/studio/agents/reference/errors#sessionterminatederror). Its history stays readable. A deployed cancel returns once the
deployment accepts it; a local one returns once the session has ended and released its
sandbox. A subagent cannot be cancelled on its own. Cancel its root session instead.

#### `Session.subagents`

```python
async def subagents() -> list[Session]
```

Return the handles of this session's direct subagents, newest first.

A subagent's handle reads, and its turns take `interrupt`: `send_message`, `start_turn`,
`run`, `upsert_instructions`, `delete_instructions` and `cancel` on the handle, and `steer` on its turns, raise
[`UnsupportedSessionProcedureError`](/studio/agents/reference/errors#unsupportedsessionprocedureerror). To redirect a subagent, message or steer its parent;
to stop it, cancel its root session. It has this handle's `on_approval`, `on_sign_in` and
`on_client_tool`.

### `Turn`

```python
class Turn
```

A turn of a session, named by its ID. Binding one with `session.turn(turn_id)` sends no request.

Get one with `session.turn(turn_id)`, or from a send. Two handles of the same turn of the
same session are equal.

| Attribute | Type | Description |
| --- | --- | --- |
| `id` | `str` | The turn's ID. |
| `started` | `bool \| None` | `True` for a turn a send started, `False` for a running turn a send joined. `None` for a handle that did not come from a send, such as one bound by ID. |

#### `Turn.get`

```python
async def get() -> TurnState[Any]
```

Read this turn's state now. Never waits and never changes the turn.

Returns [`Running`](/studio/agents/reference/turn-records#running), [`Blocked`](/studio/agents/reference/turn-records#blocked) (the turn waits on a callback), or the record of how the
turn ended: [`Completed`](/studio/agents/reference/turn-records#completed), [`Interrupted`](/studio/agents/reference/turn-records#interrupted), [`Failed`](/studio/agents/reference/turn-records#failed) or [`UnknownOutcome`](/studio/agents/reference/turn-records#unknownoutcome). [`Completed.output`](/studio/agents/reference/turn-records#completed)
is the turn's text, or, when the handle's agent has an `output_type`, that text parsed as on
`result(output_type=...)`. A
[`Running`](/studio/agents/reference/turn-records#running) or [`Blocked`](/studio/agents/reference/turn-records#blocked) record's `cursor` is the session's last event ID when the record
was read; the record of an ended turn is at its [`TurnEnded`](/studio/agents/reference/events-and-entries#turnended)'s `id`. The session's
active turn is [`Blocked`](/studio/agents/reference/turn-records#blocked) also while one of its subagents, at any depth, waits on a
callback, such as an approval: [`Blocked.callbacks`](/studio/agents/reference/turn-records#blocked) lists it with the subagent's IDs.
A turn of a session that ended is never [`Running`](/studio/agents/reference/turn-records#running). When the session did not report how the
turn ended, the turn reads as the session ended: for a cancelled session, [`Interrupted`](/studio/agents/reference/turn-records#interrupted) with
`cause="cancelled"`.
A turn a send returned is [`Running`](/studio/agents/reference/turn-records#running) until the session lists it: a deployed agent answers the
send before it does.

| Raises | |
| --- | --- |
| [`TurnNotFoundError`](/studio/agents/reference/errors#turnnotfounderror) | The session has no turn with this ID. Never for a turn a send returned, nor for `busy.turn`. |

#### `Turn.result`

```python
async def result(
    *,
    output_type: type[BaseModel] | None = None,
    after: TurnState[object] | str | None = None,
    timeout: float | None = None,
    on_event: Callable[[Event], Awaitable[None] | None] | None = None,
) -> TurnState[Any]
```

Wait for the turn to end, or to wait on a callback, and return its record.

Returns [`Completed`](/studio/agents/reference/turn-records#completed), [`Interrupted`](/studio/agents/reference/turn-records#interrupted), [`Failed`](/studio/agents/reference/turn-records#failed) or [`UnknownOutcome`](/studio/agents/reference/turn-records#unknownoutcome) when the turn ends,
and [`Blocked`](/studio/agents/reference/turn-records#blocked) when it waits on a callback opened after `after` that is still open. At the
deadline, it returns the turn's record at that moment, [`Running`](/studio/agents/reference/turn-records#running) or [`Blocked`](/studio/agents/reference/turn-records#blocked), and raises
nothing.

Leaving the wait sends nothing, and the turn keeps running. A cancel, such as
`asyncio.wait_for` or Ctrl-C, gets a note with the IDs and how to stop the turn.

Without `after`, a turn that waits on any callback returns at once. Pass this turn's last
record as `after` to wait past the callbacks you already handled.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Turn.result.output_type"></a>`output_type` | `type[BaseModel] \| None` | `None` | A Pydantic model that the turn's text is parsed into, as [`Completed.output`](/studio/agents/reference/turn-records#completed). Defaults to the handle's agent's `output_type`. Anything else, such as `list[str]`, raises [`SdkError`](/studio/agents/reference/errors#sdkerror) before any read. |
| <a id="Turn.result.after"></a>`after` | `TurnState[object] \| str \| None` | `None` | A record of this session, or its `cursor`, to read the turn's events after. Defaults to this turn's start: callbacks of earlier turns don't count. Pass this turn's record, or one read before this turn started. Another turn's record, read while this turn ran, can miss some of this turn's events. |
| <a id="Turn.result.timeout"></a>`timeout` | `float \| None` | `None` | The most seconds to wait for the turn. An `on_approval` or `on_sign_in` handler's time counts; your client-tool code does not. `None` waits as long as the turn does. |
| <a id="Turn.result.on_event"></a>`on_event` | `Callable[[Event], Awaitable[None] \| None] \| None` | `None` | A plain or async function called with each of the turn's events, in order, while the call waits. When the turn has ended, the last event is [`TurnEnded`](/studio/agents/reference/events-and-entries#turnended). |

| Raises | |
| --- | --- |
| [`SdkError`](/studio/agents/reference/errors#sdkerror) | `output_type` is not a Pydantic model class, raised before any read. |
| [`ObservationLost`](/studio/agents/reference/errors#observationlost) | The session's events, or its subagents' callbacks, could not be read; the turn keeps running. |
| [`TurnNotFoundError`](/studio/agents/reference/errors#turnnotfounderror) | The session has no turn with this ID. Never for a turn a send returned, nor for `busy.turn`: until the session lists it, the wait follows its events. |
| [`InvalidCursorError`](/studio/agents/reference/errors#invalidcursorerror) | `after` is a record or a cursor of another session, raised before any read, or a cursor the session never had, raised only when the wait reads the events. |
| [`ClientToolAnswerError`](/studio/agents/reference/errors#clienttoolanswererror) | The handle's `on_client_tool` answered a call, and the answer could not be sent; the call stays open. |
| `Exception` | With `tool_errors="raise"`, the exception a client tool answer or `on_client_tool` handler raised; its call stays open. |

#### `Turn.iter_events`

```python
def iter_events(*, after: TurnState[object] | str | None = None) -> AsyncIterator[Event]
```

Yield this turn's events after `after`, or from its start, up to its [`TurnEnded`](/studio/agents/reference/events-and-entries#turnended).

It yields the events the session has, then the live ones, with no time limit: a turn that
waits on an approval can send no event for hours. When the turn ended, the last is
[`TurnEnded`](/studio/agents/reference/events-and-entries#turnended), with its record as `get()` reads it, and a position at or after its end yields
nothing, at once.
It changes nothing.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Turn.iter_events.after"></a>`after` | `TurnState[object] \| str \| None` | `None` | This turn's record, a record read before this turn started (such as the previous turn's result), or a cursor inside this turn. `None` starts after the previous turn's end. |

| Raises | |
| --- | --- |
| [`ObservationLost`](/studio/agents/reference/errors#observationlost) | The session's events could not be read again; continue after its cursor. |
| [`TurnNotFoundError`](/studio/agents/reference/errors#turnnotfounderror) | At the first iteration, the session has no turn with this ID. Never for a turn a send returned, nor for `busy.turn`. |
| [`InvalidCursorError`](/studio/agents/reference/errors#invalidcursorerror) | At the first iteration, `after` is a record or a cursor of another session, or a cursor that is not valid. |

#### `Turn.steer`

```python
async def steer(
    content: str | Sequence[TextContentBlock | ImageContentBlock | AudioContentBlock | ResourceLinkContentBlock | EmbeddedResourceContentBlock | Mapping[str, Any]],
) -> Turn | TurnConflict
```

Add a message to this turn while it runs.

Returns [`TurnConflict`](/studio/agents/reference/turn-records#turnconflict) when this turn is no longer the active one: the message is not added.
A message the session refuses, such as one with an image URI that a deployed agent does not take, one too large
for a deployed agent, or one that links a file upload that expired or is unknown, raises
[`agents.SessionMessageRejectedError`](/studio/agents/reference/errors#sessionmessagerejectederror); nothing was applied. Audio or an inline SVG image raises [`agents.UnsupportedAgentFeatureError`](/studio/agents/reference/errors#unsupportedagentfeatureerror) before any request.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Turn.steer.content"></a>`content` | `str \| Sequence[TextContentBlock \| ImageContentBlock \| AudioContentBlock \| ResourceLinkContentBlock \| EmbeddedResourceContentBlock \| Mapping[str, Any]]` | required | The message to add: a string or content blocks. |

#### `Turn.answer`

```python
async def answer(callback_id: str, answer: object) -> Answered | AlreadySettled | NotFound
```

Answer any open callback of this turn's session or of its subagents, from any turn, by
its callback ID. The turn's ID is not used: a callback's ID names it in its session.

An approval ([`OpenApproval`](/studio/agents/reference/turn-records#openapproval)) takes [`AllowApproval`](/studio/agents/reference/approvals#allowapproval) or [`DenyApproval`](/studio/agents/reference/approvals#denyapproval). A sign-in
([`OpenSignIn`](/studio/agents/reference/turn-records#opensignin)) takes a [`SignInAnswer`](/studio/agents/reference/approvals#signinanswer) that names each source it asks for, and only
those. A client tool call ([`OpenClientToolCall`](/studio/agents/reference/turn-records#openclienttoolcall)) takes the tool's result: what an answer
function would return, such as a model, a dict or a [`ToolResult`](/studio/agents/reference/tools#toolresult). When the stub is in the
`tools=` of the agent or of its subagents, the result is checked against the stub's return
type and sent as its answer is. Otherwise it is sent as JSON, unchecked: a tool built with
`output_schema=`, a hook's tool, a tool ID that two different stubs share, or a handle
from [`Agent.load_from()`](/studio/agents/reference/agent#agent-load_from).

Reads the session once, then answers. Returns [`Answered`](/studio/agents/reference/approvals#answered) when the callback was open,
[`AlreadySettled`](/studio/agents/reference/approvals#alreadysettled) when it is no longer open (another client answered it first, or it
closed), and [`NotFound`](/studio/agents/reference/approvals#notfound) when the session never opened it. A subagent's open callback,
listed in the root's [`Blocked.callbacks`](/studio/agents/reference/turn-records#blocked), is answered on the subagent's session, and the
record names that session; once it is no longer open, the root says [`NotFound`](/studio/agents/reference/approvals#notfound) and the
subagent's own session, `agent.session(callback.session_id)`, says [`AlreadySettled`](/studio/agents/reference/approvals#alreadysettled).

For an approval, [`Answered.answer`](/studio/agents/reference/approvals#answered) is the answer that counted: two clients that answer
at the same time both get [`Answered`](/studio/agents/reference/approvals#answered), with the answer of the one that came first, so
compare it with yours. It is `None` when the answer that counted could not be read in time;
read the turn to see the outcome. For a client tool call and a sign-in it is `None`: the
first result sent counts. Local and deployed sessions do the same.

An approval's `answer` is [`AllowApproval`](/studio/agents/reference/approvals#allowapproval) or [`DenyApproval`](/studio/agents/reference/approvals#denyapproval), never a bool, a dict or
`None`. [`KeepCallbackOpen()`](/studio/agents/reference/approvals#keepcallbackopen) is a handler's return, never an answer: to leave a
callback open, do not answer it.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Turn.answer.callback_id"></a>`callback_id` | `str` | required | The ID of the open callback, as in [`Blocked.callbacks`](/studio/agents/reference/turn-records#blocked). |
| <a id="Turn.answer.answer"></a>`answer` | `object` | required | The answer of the callback's kind: [`AllowApproval`](/studio/agents/reference/approvals#allowapproval) or [`DenyApproval`](/studio/agents/reference/approvals#denyapproval), a [`SignInAnswer`](/studio/agents/reference/approvals#signinanswer), or a client tool's result. |

| Raises | |
| --- | --- |
| `ValueError` | `callback_id` is not a UUID (nothing is sent). |
| [`SdkError`](/studio/agents/reference/errors#sdkerror) | `answer` is [`KeepCallbackOpen()`](/studio/agents/reference/approvals#keepcallbackopen) or does not fit the callback, or two subagents have a callback open with that ID. Also when `answer` allows a hook's approval for the whole session ([`AllowApproval(scope="session")`](/studio/agents/reference/approvals#allowapproval)), or the callback is a client tool call of a tool the platform provides, such as one in the `connectors` namespace. Nothing is sent. A sign-in arrives as [`OpenSignIn`](/studio/agents/reference/turn-records#opensignin) and takes a [`SignInAnswer`](/studio/agents/reference/approvals#signinanswer). |
| [`ObservationLost`](/studio/agents/reference/errors#observationlost) | The callback is open nowhere, and the session's events could not be read. |

#### `Turn.interrupt`

```python
async def interrupt() -> Turn | TurnConflict
```

Stop this turn; the session stays open for new turns.

Returns [`TurnConflict`](/studio/agents/reference/turn-records#turnconflict) when this turn is no longer the active one.

### Input

#### `SessionInput`

```python
class SessionInput(pydantic.BaseModel)
```

A value you pass when you start a session, which tools and hooks can read.

Subclass it with the fields you need, such as a repository or an organization, and set
`input_id`. A tool, a hook or a sandbox hook reads it with a parameter annotated
`Annotated[YourInput, agents.Depends()]`; the model never sees it. Never put a credential in
it: the session keeps it for its whole lifetime.

A rule that only a validator expresses is checked where the value is used, and a rejected value
fails that use. Never put the value in a validator's message, since the message reaches turn
results and the model.

A session keeps its inputs for its whole lifetime, across new deployments of the agent, so a
change to a class must keep accepting the values its previous version accepted.

| Attribute | Type | Description |
| --- | --- | --- |
| `input_id` | `str` | The input's stable name, which a session uses to find it. It is not part of the value. |

#### `Depends`

```python
class Depends()
```

Mark an `Annotated` parameter as a session input: `Annotated[T, agents.Depends()]`.

The annotated type `T` is the input class, declared once.

#### `HistoryImportEntry`

```python
type HistoryImportEntry = (
    HistoryImportMessage
    | HistoryImportReasoning
    | HistoryImportToolCall
    | HistoryImportToolResult
    | HistoryImportSnapshot
)
```

An entry of a history that seeds a new session, as `history=` takes it: a message, the model's reasoning, a tool call, a tool result or a snapshot. Give each entry as one of the classes below, or as a dict of the same fields, in snake case or camelCase, with its `type`: `"message"`, `"reasoning"`, `"tool_call"`, `"tool_result"` or `"snapshot"`.

#### `HistoryImportMessage`

```python
class HistoryImportMessage(
    *,
    role: Literal['system', 'user', 'assistant'],
    content: list[ContentBlock] = [],
)
```

A message of the history: what the user, the model or the system said.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="HistoryImportMessage.role"></a>`role` | `Literal['system', 'user', 'assistant']` | required | `"system"`, `"user"` or `"assistant"`. |
| <a id="HistoryImportMessage.content"></a>`content` | `list[ContentBlock]` | `[]` | The message's content blocks. A system message takes text blocks only, and an assistant message takes no embedded resource. |

| Attribute | Type | Description |
| --- | --- | --- |
| `type` | `Literal['message']` | Always `"message"`. |

#### `HistoryImportReasoning`

```python
class HistoryImportReasoning(*, text: str)
```

The model's reasoning, as a history entry.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="HistoryImportReasoning.text"></a>`text` | `str` | required | The model's reasoning. |

| Attribute | Type | Description |
| --- | --- | --- |
| `type` | `Literal['reasoning']` | Always `"reasoning"`. |

#### `HistoryImportToolCall`

```python
class HistoryImportToolCall(
    *,
    tool_call_id: str,
    tool_kind: Literal['builtin', 'local', 'mcp', 'client', 'plugin', 'connector'] = 'local',
    name: str,
    arguments: JsonValue = None,
)
```

A tool call the model made, as a history entry.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="HistoryImportToolCall.tool_call_id"></a>`tool_call_id` | `str` | required | The ID of the call: its result carries the same ID. |
| <a id="HistoryImportToolCall.tool_kind"></a>`tool_kind` | `Literal['builtin', 'local', 'mcp', 'client', 'plugin', 'connector']` | `'local'` | Where the tool comes from, such as `"local"` or `"mcp"`. |
| <a id="HistoryImportToolCall.name"></a>`name` | `str` | required | The name of the tool the model called. |
| <a id="HistoryImportToolCall.arguments"></a>`arguments` | `JsonValue` | `None` | The call's arguments, as the history shows them: the model's, or the ones a `pre_tool_call` hook set. |

| Attribute | Type | Description |
| --- | --- | --- |
| `type` | `Literal['tool_call']` | Always `"tool_call"`. |

#### `HistoryImportToolResult`

```python
class HistoryImportToolResult(
    *,
    tool_call_id: str,
    name: str | None = None,
    result: JsonValue = None,
    error: ProtocolError | None = None,
    annotations: dict[str, JsonValue] = {},
)
```

The result of a tool call, as a history entry: `result` or `error`, not both.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="HistoryImportToolResult.tool_call_id"></a>`tool_call_id` | `str` | required | The ID of the call this is the result of. |
| <a id="HistoryImportToolResult.name"></a>`name` | `str \| None` | `None` | The name of the tool, or `None`. |
| <a id="HistoryImportToolResult.result"></a>`result` | `JsonValue` | `None` | The tool's result, for a call that succeeded. |
| <a id="HistoryImportToolResult.error"></a>`error` | `ProtocolError \| None` | `None` | For a failed call, its error, such as `{"message": "..."}`, in place of `result`: an entry with both is refused. |
| <a id="HistoryImportToolResult.annotations"></a>`annotations` | `dict[str, JsonValue]` | `{}` | Metadata kept with the result. |

| Attribute | Type | Description |
| --- | --- | --- |
| `type` | `Literal['tool_result']` | Always `"tool_result"`. |

#### `HistoryImportSnapshot`

```python
class HistoryImportSnapshot(*, task_name: str, snapshot_type: str, value: JsonValue = None)
```

Data saved in the history that the model does not see. The session's history shows it as an [`agents.UnknownEntry`](/studio/agents/reference/events-and-entries#unknownentry) of type `"checkpoint"`: `raw["message"]` is `task_name:snapshot_type`, and `raw["details"]` is `value`.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="HistoryImportSnapshot.task_name"></a>`task_name` | `str` | required | The task the snapshot is of. The checkpoint's message is `task_name:snapshot_type`. |
| <a id="HistoryImportSnapshot.snapshot_type"></a>`snapshot_type` | `str` | required | The kind of snapshot. |
| <a id="HistoryImportSnapshot.value"></a>`value` | `JsonValue` | `None` | The snapshot's data, kept as the checkpoint's details. The model does not read it. |

| Attribute | Type | Description |
| --- | --- | --- |
| `type` | `Literal['snapshot']` | Always `"snapshot"`. |

#### `TextContentBlock`

```python
class TextContentBlock(
    *,
    annotations: ContentAnnotations | None = None,
    meta: dict[str, JsonValue] | None = None,
    text: str = '',
)
```

A block of text.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="TextContentBlock.annotations"></a>`annotations` | `ContentAnnotations \| None` | `None` | Who the block is for and how much it matters, as MCP annotations. |
| <a id="TextContentBlock.meta"></a>`meta` | `dict[str, JsonValue] \| None` | `None` | Metadata for your client, as MCP `_meta`. The model never sees it. Must be a JSON object. |
| <a id="TextContentBlock.text"></a>`text` | `str` | `''` | The text. |

| Attribute | Type | Description |
| --- | --- | --- |
| `type` | `Literal['text']` | Always `"text"`. |

#### `ImageContentBlock`

```python
class ImageContentBlock(
    *,
    annotations: ContentAnnotations | None = None,
    meta: dict[str, JsonValue] | None = None,
    uri: str,
    media_type: str | None = None,
    alt_text: str | None = None,
)
```

An image, by URI.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="ImageContentBlock.annotations"></a>`annotations` | `ContentAnnotations \| None` | `None` | Who the block is for and how much it matters, as MCP annotations. |
| <a id="ImageContentBlock.meta"></a>`meta` | `dict[str, JsonValue] \| None` | `None` | Metadata for your client, as MCP `_meta`. The model never sees it. Must be a JSON object. |
| <a id="ImageContentBlock.uri"></a>`uri` | `str` | required | A base64 `data:` URI of an image, as `from_bytes` and `from_path` build it, or an HTTP(S) URL. The model reads an HTTP(S) URL as a link in the text, not as an image: to show it the image, build the block with `from_bytes` or `from_path`. A message with an inline SVG image is refused, as is any other URI, such as an `upload://` link. |
| <a id="ImageContentBlock.media_type"></a>`media_type` | `str \| None` | `None` | The image's media type, such as `"image/png"`. |
| <a id="ImageContentBlock.alt_text"></a>`alt_text` | `str \| None` | `None` | A text description of the image. |

| Attribute | Type | Description |
| --- | --- | --- |
| `type` | `Literal['image']` | Always `"image"`. |

##### `ImageContentBlock.from_bytes`

```python
@classmethod
def from_bytes(
    data: bytes,
    media_type: str | None = None,
    *,
    alt_text: str | None = None,
    annotations: ContentAnnotations | None = None,
) -> ImageContentBlock
```

An inline image; the media type is read from PNG, JPEG, GIF or WebP bytes.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="ImageContentBlock.from_bytes.data"></a>`data` | `bytes` | required | The image's bytes. |
| <a id="ImageContentBlock.from_bytes.media_type"></a>`media_type` | `str \| None` | `None` | The image's media type. Defaults to the one read from the bytes. |
| <a id="ImageContentBlock.from_bytes.alt_text"></a>`alt_text` | `str \| None` | `None` | A text description of the image. |
| <a id="ImageContentBlock.from_bytes.annotations"></a>`annotations` | `ContentAnnotations \| None` | `None` | Who the block is for and how much it matters. |

##### `ImageContentBlock.from_path`

```python
@classmethod
def from_path(
    path: str | PathLike[str],
    media_type: str | None = None,
    *,
    alt_text: str | None = None,
    annotations: ContentAnnotations | None = None,
) -> ImageContentBlock
```

An inline image read from a local file. Its base64 is at most 10,000,000 characters, a file of about 7.5 MB; a larger file raises `ValueError`. A deployed agent takes smaller messages: see [Message size](/studio/agents/learn/sessions/turns#message-size).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="ImageContentBlock.from_path.path"></a>`path` | `str \| PathLike[str]` | required | The image file. |
| <a id="ImageContentBlock.from_path.media_type"></a>`media_type` | `str \| None` | `None` | The image's media type. Defaults to the one read from the file's bytes. |
| <a id="ImageContentBlock.from_path.alt_text"></a>`alt_text` | `str \| None` | `None` | A text description of the image. |
| <a id="ImageContentBlock.from_path.annotations"></a>`annotations` | `ContentAnnotations \| None` | `None` | Who the block is for and how much it matters. |

#### `AudioContentBlock`

```python
class AudioContentBlock(
    *,
    annotations: ContentAnnotations | None = None,
    meta: dict[str, JsonValue] | None = None,
    uri: str,
    media_type: str | None = None,
)
```

An audio clip, by URI. No turn takes audio yet: a message that holds one raises [`agents.UnsupportedAgentFeatureError`](/studio/agents/reference/errors#unsupportedagentfeatureerror) before any request.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="AudioContentBlock.annotations"></a>`annotations` | `ContentAnnotations \| None` | `None` | Who the block is for and how much it matters, as MCP annotations. |
| <a id="AudioContentBlock.meta"></a>`meta` | `dict[str, JsonValue] \| None` | `None` | Metadata for your client, as MCP `_meta`. The model never sees it. Must be a JSON object. |
| <a id="AudioContentBlock.uri"></a>`uri` | `str` | required | The clip's URI, such as a `data:` URI that holds the clip in base64. |
| <a id="AudioContentBlock.media_type"></a>`media_type` | `str \| None` | `None` | The clip's media type, such as `"audio/wav"`. |

| Attribute | Type | Description |
| --- | --- | --- |
| `type` | `Literal['audio']` | Always `"audio"`. |

#### `ResourceLinkContentBlock`

```python
class ResourceLinkContentBlock(
    *,
    annotations: ContentAnnotations | None = None,
    meta: dict[str, JsonValue] | None = None,
    uri: str,
    name: str | None = None,
    title: str | None = None,
    description: str | None = None,
    media_type: str | None = None,
    size: int | None = None,
)
```

A link to a resource, such as a file, that the block does not hold.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="ResourceLinkContentBlock.annotations"></a>`annotations` | `ContentAnnotations \| None` | `None` | Who the block is for and how much it matters, as MCP annotations. |
| <a id="ResourceLinkContentBlock.meta"></a>`meta` | `dict[str, JsonValue] \| None` | `None` | Metadata for your client, as MCP `_meta`. The model never sees it. Must be a JSON object. |
| <a id="ResourceLinkContentBlock.uri"></a>`uri` | `str` | required | The resource's URI. |
| <a id="ResourceLinkContentBlock.name"></a>`name` | `str \| None` | `None` | The resource's name. |
| <a id="ResourceLinkContentBlock.title"></a>`title` | `str \| None` | `None` | A name for people. |
| <a id="ResourceLinkContentBlock.description"></a>`description` | `str \| None` | `None` | What the resource is. |
| <a id="ResourceLinkContentBlock.media_type"></a>`media_type` | `str \| None` | `None` | The resource's media type. |
| <a id="ResourceLinkContentBlock.size"></a>`size` | `int \| None` | `None` | The resource's size, in bytes. |

| Attribute | Type | Description |
| --- | --- | --- |
| `type` | `Literal['resource_link']` | Always `"resource_link"`. |

#### `EmbeddedResourceContentBlock`

```python
class EmbeddedResourceContentBlock(
    *,
    annotations: ContentAnnotations | None = None,
    meta: dict[str, JsonValue] | None = None,
    uri: str,
    media_type: str | None = None,
    text: str | None = None,
    blob: str | None = None,
)
```

A resource, such as a file, held in the block as text or as base64 data.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="EmbeddedResourceContentBlock.annotations"></a>`annotations` | `ContentAnnotations \| None` | `None` | Who the block is for and how much it matters, as MCP annotations. |
| <a id="EmbeddedResourceContentBlock.meta"></a>`meta` | `dict[str, JsonValue] \| None` | `None` | Metadata for your client, as MCP `_meta`. The model never sees it. Must be a JSON object. |
| <a id="EmbeddedResourceContentBlock.uri"></a>`uri` | `str` | required | The resource's URI. |
| <a id="EmbeddedResourceContentBlock.media_type"></a>`media_type` | `str \| None` | `None` | The resource's media type. |
| <a id="EmbeddedResourceContentBlock.text"></a>`text` | `str \| None` | `None` | The resource's text. Set exactly one of `text` and `blob`. |
| <a id="EmbeddedResourceContentBlock.blob"></a>`blob` | `str \| None` | `None` | The resource's data, in base64. Set exactly one of `text` and `blob`. |

| Attribute | Type | Description |
| --- | --- | --- |
| `type` | `Literal['embedded_resource']` | Always `"embedded_resource"`. |

#### `UnknownContentBlock`

```python
class UnknownContentBlock(*, original_type: str)
```

A content block of a type added after your SDK version. Its `type` is `unknown`, so a `match` on `type` still works for the known blocks; `original_type` names its type, and its other fields are kept as they came. A turn's input cannot hold one.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="UnknownContentBlock.original_type"></a>`original_type` | `str` | required | The block's type as it came. |

| Attribute | Type | Description |
| --- | --- | --- |
| `type` | `Literal['unknown']` | Always `"unknown"`. |

#### `ContentAnnotations`

```python
class ContentAnnotations(
    *,
    audience: list[Literal['user', 'assistant'] | str] | None = None,
    priority: float | None = None,
    last_modified: str | None = None,
)
```

MCP block annotations: who a block is for and how much it matters.

A tool result block whose audience excludes `"assistant"` is never sent to the model; a client may hide a block whose audience excludes `"user"`. `priority` must be between 0 and 1.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="ContentAnnotations.audience"></a>`audience` | `list[Literal['user', 'assistant'] \| str] \| None` | `None` | Who the block is for: `"user"`, `"assistant"` or both. `None` for both. |
| <a id="ContentAnnotations.priority"></a>`priority` | `float \| None` | `None` | How much the block matters. Must be between 0 and 1. |
| <a id="ContentAnnotations.last_modified"></a>`last_modified` | `str \| None` | `None` | When the block's content last changed, as an ISO 8601 timestamp. |
