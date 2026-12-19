# Turn records

Source: /studio/agents/reference/turn-records

> What a read or a wait of a turn returns.

What a read or a wait of a turn returns: a [`TurnState`](#turnstate), one of six records, and the values that the calls which start, steer or interrupt a turn return.

Guides: [Turns and the turn record](/studio/agents/learn/sessions/turns) and [Session statuses](/studio/agents/learn/where-it-runs/session-lifecycle#session-statuses).

| Name | What it is |
| --- | --- |
| [`TurnState`](#turnstate) | A turn's state as of `cursor`: one of the six records [`Running`](#running), [`Blocked`](#blocked), [`Completed`](#completed), [`Interrupted`](#interrupted), [`Failed`](#failed) and [`UnknownOutcome`](#unknownoutcome). |
| [`Running`](#running) | The turn is working. |
| [`Blocked`](#blocked) | The turn waits for an answer to one or more callbacks. |
| [`Completed`](#completed) | The turn completed, possibly early: `stop_reason` says why. |
| [`Interrupted`](#interrupted) | The turn stopped before it completed. |
| [`Failed`](#failed) | The turn ended with an error, for example a refusal from the model provider. |
| [`UnknownOutcome`](#unknownoutcome) | The turn ended with an outcome added after your SDK version, such as `"future_outcome"`. |
| [`ProtocolError`](#protocolerror) | An error from where the session runs, such as the one a turn failed with. |
| [`InvalidOutput`](#invalidoutput) | The turn completed, but its output did not validate against the requested type. |
| [`ToolCall`](#toolcall) | One tool call the model made during the turn. |
| [`TokenUsage`](#tokenusage) | The tokens one model call used, as the provider reports them. |
| [`OpenCallback`](#opencallback) | A callback that the turn, or one of its subagents, waits on: an [`OpenApproval`](#openapproval), an [`OpenSignIn`](#opensignin), an [`OpenClientToolCall`](#openclienttoolcall) or an [`UnknownOpenCallback`](#unknownopencallback). |
| [`OpenApproval`](#openapproval) | An approval the turn waits on. |
| [`OpenClientToolCall`](#openclienttoolcall) | A client tool call the turn waits on. |
| [`OpenSignIn`](#opensignin) | A sign-in the turn waits on: the agent asks the user to connect one or more sources, such as connectors, before it uses their tools. |
| [`UnknownOpenCallback`](#unknownopencallback) | A callback of a kind with no type of its own in your SDK version. |
| [`Busy`](#busy) | A new turn was not started, because another turn of the session is active. |
| [`TurnConflict`](#turnconflict) | A request named a turn that is no longer the session's active turn. |

### `TurnState`

```python
type TurnState[T] = Running | Blocked | Completed[T] | Interrupted | Failed | UnknownOutcome
```

A turn's state as of `cursor`: one of the six records [`Running`](#running), [`Blocked`](#blocked), [`Completed`](#completed),
[`Interrupted`](#interrupted), [`Failed`](#failed) and [`UnknownOutcome`](#unknownoutcome).

### `Running`

```python
class Running(*, session_id: str, turn_id: str, cursor: str, text: str | None)
```

The turn is working. Nothing waits on you.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Running.session_id"></a>`session_id` | `str` | required | The ID of the turn's session. |
| <a id="Running.turn_id"></a>`turn_id` | `str` | required | The ID of the turn. |
| <a id="Running.cursor"></a>`cursor` | `str` | required | The ID of the position in the session's log that the record describes: `after=` it gives the events that come after the record. A `Running` or [`Blocked`](#blocked) record is at the session's last event when it was read, or, when a wait with `on_event` returns it, at the position the handler's events reached. A [`Completed`](#completed), [`Interrupted`](#interrupted), [`Failed`](#failed) or [`UnknownOutcome`](#unknownoutcome) record is at its [`TurnEnded`](/studio/agents/reference/events-and-entries#turnended)'s `id`. |
| <a id="Running.text"></a>`text` | `str \| None` | required | The turn's latest assistant text at that position, or `None` before the first one. |

### `Blocked`

```python
class Blocked(
    *,
    session_id: str,
    turn_id: str,
    cursor: str,
    text: str | None,
    callbacks: tuple[OpenCallback, ...],
)
```

The turn waits for an answer to one or more callbacks.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Blocked.session_id"></a>`session_id` | `str` | required | The ID of the turn's session. |
| <a id="Blocked.turn_id"></a>`turn_id` | `str` | required | The ID of the turn. |
| <a id="Blocked.cursor"></a>`cursor` | `str` | required | The ID of the position in the session's log that the record describes: `after=` it gives the events that come after the record. A [`Running`](#running) or `Blocked` record is at the session's last event when it was read, or, when a wait with `on_event` returns it, at the position the handler's events reached. A [`Completed`](#completed), [`Interrupted`](#interrupted), [`Failed`](#failed) or [`UnknownOutcome`](#unknownoutcome) record is at its [`TurnEnded`](/studio/agents/reference/events-and-entries#turnended)'s `id`. |
| <a id="Blocked.text"></a>`text` | `str \| None` | required | The turn's latest assistant text at that position, or `None` before the first one. |
| <a id="Blocked.callbacks"></a>`callbacks` | `tuple[OpenCallback, ...]` | required | The callbacks the turn waits on. |

### `Completed`

```python
class Completed[T](
    *,
    session_id: str,
    turn_id: str,
    cursor: str,
    text: str | None,
    output: T | InvalidOutput | None,
    stop_reason: Literal['iteration_limit', 'skipped', 'rejected', 'output_limit', 'repeated_tool_failure'] | UnknownValue | None = None,
    tool_calls: tuple[ToolCall, ...] = (),
)
```

The turn completed, possibly early: `stop_reason` says why.

| `stop_reason` | When |
| --- | --- |
| `None` | The turn ended normally. |
| `"iteration_limit"` | The turn reached its iteration limit. |
| `"skipped"` | A hook skipped the turn. |
| `"rejected"` | A hook rejected the reply. |
| `"output_limit"` | The model's last reply hit the output token limit, after up to 6 asks for a shorter one. |
| `"repeated_tool_failure"` | **Experimental**: the agent's `max_identical_tool_failures` was reached. |
| an [`UnknownValue`](/studio/agents/reference/listing-and-client#unknownvalue) | A stop reason added after your SDK version. |

With `output_type`, `output` is `None` when the turn ended early, so there is no answer to
parse. Without `output_type`, it is the turn's text, also when the turn ended early (a skipped
turn's text is the hook's reason, a cut-off turn's text is the cut-off reply), or `""` when there
is none.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Completed.session_id"></a>`session_id` | `str` | required | The ID of the turn's session. |
| <a id="Completed.turn_id"></a>`turn_id` | `str` | required | The ID of the turn. |
| <a id="Completed.cursor"></a>`cursor` | `str` | required | The ID of the position in the session's log that the record describes: `after=` it gives the events that come after the record. A [`Running`](#running) or [`Blocked`](#blocked) record is at the session's last event when it was read, or, when a wait with `on_event` returns it, at the position the handler's events reached. A `Completed`, [`Interrupted`](#interrupted), [`Failed`](#failed) or [`UnknownOutcome`](#unknownoutcome) record is at its [`TurnEnded`](/studio/agents/reference/events-and-entries#turnended)'s `id`. |
| <a id="Completed.text"></a>`text` | `str \| None` | required | The turn's latest assistant text at that position, or `None` before the first one. |
| <a id="Completed.output"></a>`output` | `T \| InvalidOutput \| None` | required | The turn's text; with `output_type`, that text parsed, [`InvalidOutput`](#invalidoutput) when it does not validate, or `None` when the turn ended early. |
| <a id="Completed.stop_reason"></a>`stop_reason` | `Literal['iteration_limit', 'skipped', 'rejected', 'output_limit', 'repeated_tool_failure'] \| UnknownValue \| None` | `None` | Why the turn ended early, or `None` when it ended normally: see the table of stop reasons above. |
| <a id="Completed.tool_calls"></a>`tool_calls` | `tuple[ToolCall, ...]` | `()` | The turn's own tool calls, in the order the session history records them; a subagent's calls are not included. |

### `Interrupted`

```python
class Interrupted(*, session_id: str, turn_id: str, cursor: str, text: str | None, cause: str)
```

The turn stopped before it completed.

When no cause is given, the SDK reads `"cancelled"` if the turn ended with its cancelled session, else
`"interrupted"`.
`text` is what the turn said before it stopped.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Interrupted.session_id"></a>`session_id` | `str` | required | The ID of the turn's session. |
| <a id="Interrupted.turn_id"></a>`turn_id` | `str` | required | The ID of the turn. |
| <a id="Interrupted.cursor"></a>`cursor` | `str` | required | The ID of the position in the session's log that the record describes: `after=` it gives the events that come after the record. A [`Running`](#running) or [`Blocked`](#blocked) record is at the session's last event when it was read, or, when a wait with `on_event` returns it, at the position the handler's events reached. A [`Completed`](#completed), `Interrupted`, [`Failed`](#failed) or [`UnknownOutcome`](#unknownoutcome) record is at its [`TurnEnded`](/studio/agents/reference/events-and-entries#turnended)'s `id`. |
| <a id="Interrupted.text"></a>`text` | `str \| None` | required | The turn's latest assistant text at that position, or `None` before the first one. |
| <a id="Interrupted.cause"></a>`cause` | `str` | required | Why the turn stopped: `"interrupted"` (a client interrupted the turn), `"cancelled"` (a client cancelled or closed the turn's session), `"lifetime_limit"` or `"idle_limit"` (the session reached one of its limits), `"budget_limit"` (the session spent the model budget its host set), or a cause added after your SDK version. |

### `Failed`

```python
class Failed(*, session_id: str, turn_id: str, cursor: str, text: str | None, error: ProtocolError)
```

The turn ended with an error, for example a refusal from the model provider.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Failed.session_id"></a>`session_id` | `str` | required | The ID of the turn's session. |
| <a id="Failed.turn_id"></a>`turn_id` | `str` | required | The ID of the turn. |
| <a id="Failed.cursor"></a>`cursor` | `str` | required | The ID of the position in the session's log that the record describes: `after=` it gives the events that come after the record. A [`Running`](#running) or [`Blocked`](#blocked) record is at the session's last event when it was read, or, when a wait with `on_event` returns it, at the position the handler's events reached. A [`Completed`](#completed), [`Interrupted`](#interrupted), `Failed` or [`UnknownOutcome`](#unknownoutcome) record is at its [`TurnEnded`](/studio/agents/reference/events-and-entries#turnended)'s `id`. |
| <a id="Failed.text"></a>`text` | `str \| None` | required | The turn's latest assistant text at that position, or `None` before the first one. |
| <a id="Failed.error"></a>`error` | `ProtocolError` | required | Why the turn failed, a [`ProtocolError`](#protocolerror). |

### `UnknownOutcome`

```python
class UnknownOutcome(
    *,
    session_id: str,
    turn_id: str,
    cursor: str,
    text: str | None,
    outcome: str,
    raw: dict[str, JsonValue] = {},
)
```

The turn ended with an outcome added after your SDK version, such as `"future_outcome"`.

Leave a `case` for this record, so your code still runs when outcomes are added.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="UnknownOutcome.session_id"></a>`session_id` | `str` | required | The ID of the turn's session. |
| <a id="UnknownOutcome.turn_id"></a>`turn_id` | `str` | required | The ID of the turn. |
| <a id="UnknownOutcome.cursor"></a>`cursor` | `str` | required | The ID of the position in the session's log that the record describes: `after=` it gives the events that come after the record. A [`Running`](#running) or [`Blocked`](#blocked) record is at the session's last event when it was read, or, when a wait with `on_event` returns it, at the position the handler's events reached. A [`Completed`](#completed), [`Interrupted`](#interrupted), [`Failed`](#failed) or `UnknownOutcome` record is at its [`TurnEnded`](/studio/agents/reference/events-and-entries#turnended)'s `id`. |
| <a id="UnknownOutcome.text"></a>`text` | `str \| None` | required | The turn's latest assistant text at that position, or `None` before the first one. |
| <a id="UnknownOutcome.outcome"></a>`outcome` | `str` | required | The outcome, such as `"future_outcome"`. |
| <a id="UnknownOutcome.raw"></a>`raw` | `dict[str, JsonValue]` | `{}` | The turn's termination, unparsed. |

### `ProtocolError`

```python
class ProtocolError(
    *,
    message: str,
    code: str | None = None,
    retryable: bool = False,
    details: dict[str, JsonValue] | None = None,
)
```

An error from where the session runs, such as the one a turn failed with.

The `code` of a failed turn's error says what failed, so you can match on it:

- `"completion_rejected"`: the model provider refused the request with an HTTP 4xx status other than 401,
  403, 408, 409 and 429, for example an unknown model, an invalid parameter or an image it cannot read: fix
  the request. After a final HTTP 400, later turns send a short note in place of that turn's message,
  unless the model had already answered or called a tool in the turn, or a context compaction during it
  had to shorten one of its messages.
- `"completion_unauthorized"`: the model provider refused the credentials (HTTP 401 or 403). Not retryable.
- `"completion_rate_limited"`: more requests than your rate limit allows (HTTP 429 with reason
  `rate_limited`). Retryable.
- `"completion_unavailable"`: the model provider could not serve the request: no model capacity (HTTP 409,
  or any other 429), an outage or a server error. Retryable for a transient cause, such as HTTP 502, 503 or
  504.
- `"completion_timed_out"`: the provider answered HTTP 408, the model stopped producing output, or the
  call ran past its time limit. Retryable, except for a call past its time limit.
- `"completion_context_too_large"`: the request is larger than the model's context window. Not
  retryable, except when the provider refuses it again right after a context compaction, or refuses even
  the smallest compaction request (`details.reason` is `"after_compaction"` or
  `"minimal_summary_request"`).
- `"completion_billing_denied"`: billing refused the request, for example because the budget is spent.
  With a Mistral model, `details.reason` names the refusal, for example `"billing_spend_limit_user"`, and
  `details.message` explains it for the user, for example when a spending limit resets. Not retryable.
- `"completion_output_type_unsupported"`: the model cannot answer in the turn's output type. Either the model
  takes no structured outputs, and no model call was made (`details.reason` is
  `"model_takes_no_structured_outputs"`), or the model provider refused the type's schema, for example
  Anthropic and a recursive model, and the message ends with the provider's reason (`details.reason` is
  `"provider_refused_schema"`). `details.output_type` names the type. Not retryable.
- `"completion_failed"`: the model call failed without an HTTP status, for example a lost connection,
  a stream that ended early, or a reply with no text and no tool call that was filtered or lost its tool call,
  even after retries (`details.reason` is `"empty_reply"`). Retryable. A reply with no text and no tool
  call that stops normally is not a failure: it completes the turn with no text.
- `"completion_failed_permanently"`: the model call failed without an HTTP status and a retry will not
  help, for example a reply that reports no token usage: an OpenAI-compatible server must support
  `stream_options.include_usage`. Not retryable.
- `"session_failed"`: the session failed while the turn ran, for example because a deployed agent, or one
  `agents serve` runs, could not save it, or the execution of a self-hosted or Mistral-managed session timed out.
  The message gives the cause, or is `"Session failed"` when none is known. The session has ended: start a new
  one.
- `"internal_error"`: an unexpected exception (a bug) failed the turn. The message is always
  `"Internal error"`: the exception's text is never sent, and the agent's logs keep only its type and stack
  trace. The session stays open: send the next message. Not retryable.
- `"capability_execution_failed"`: a hook other than `pre_tool_call` or `post_tool_call` raised an
  exception, or its saved state was too large. For an exception, the message names the hook and the
  exception's type and ends with its text, such as
  `Hook 'agents-sdk:0:LoadPolicy:pre_agent_turn' raised KeyError: 'us'`, and `details` has `hook` and
  `error_type`. Not retryable.
- `"tool_raised"`: a tool raised an exception other than [`agents.ToolError`](/studio/agents/reference/tools#toolerror) on an agent with
  `tool_errors="raise"`. The message names the tool and the exception's type. Not retryable.
- `"tool_output_schema_mismatch"`: a tool's result did not match its `output_schema=` on an agent with
  `tool_errors="raise"`. Not retryable.
- `"invalid_compaction_summary"`: a context compaction failed because the model gave no usable summary.
  `details.reason` names the cause: `"empty_reply"` (no text), `"malformed_delimiters"` (a partial
  `<summary>` delimiter pair or an empty block), `"tool_calls"` (the model called tools), or `"cut_off"`
  (the summary reached the output token limit). Errors from an older harness have no `details`.
  Other values may be added: treat an unknown or missing one as no reason. Not retryable.
- `"compaction_request_too_large"`: a context compaction could not start, because the context it must
  send does not fit under the compaction threshold. Not retryable.
- `"compaction_replacement_too_large"`: the summary and the context the turn needs do not fit under the
  compaction threshold. Not retryable.
- `"turn_failed"`: a served agent's error that has no code of its own.

The `code` of a failed tool call's error, as a `post_tool_call` hook reads it in `result.error`:

- `"tool_returned_error"`: a tool returned an error, raised [`agents.ToolError`](/studio/agents/reference/tools#toolerror), or raised another
  exception on an agent with `tool_errors="hide"` or `"show"`. The message is the text the model reads:
  the [`ToolError`](/studio/agents/reference/tools#toolerror)'s message, or for another exception, `"The tool failed with an unexpected error."`
  with `"hide"`, the default, and the exception's type and message with `"show"`.
- `"tool_output_schema_mismatch"`: a tool's result did not match its `output_schema=` on an agent with
  `tool_errors="hide"` or `"show"`.
- `"mcp_tool_execution_failed"`: an MCP or connector tool failed: it returned an error, timed out, or its
  server could not be reached or refused the credentials.
- `"command_failed"`: a `file_system.bash` command exited with a non-zero code.
- `"tool_timeout"`: a `file_system.bash` command ran past its timeout, a tool of a deployed agent
  ran past its time limit, or a tool called from code ran past the program's time budget (no
  `details`). For a deployed agent's tool, `details.outcome` is `"unknown"`: the call may have
  taken effect.
- `"tool_execution_interrupted"`: the call stopped before its result was recorded, for example because
  the process running the session stopped. It may have taken effect: `details.outcome` is `"unknown"`.
- `"tool_execution_unavailable"`: a sandbox tool call that is safe to run again, such as a file read,
  could not run after its retries. Retryable.
- `"sandbox_lost"`: the sandbox was lost while the tool ran, or before the call reached it. A deployed
  agent's [`LocalDockerSandbox`](/studio/agents/reference/sandboxes#localdockersandbox), [`BashkitSandbox`](/studio/agents/reference/sandboxes#bashkitsandbox) or [`DangerousLocalSandbox`](/studio/agents/reference/sandboxes#dangerouslocalsandbox) is lost before the call
  reaches it when the worker that holds it stops; when other workers serve the agent, it may also be lost
  when that worker is too busy to take the call within 2 minutes by default. A call that never reached the
  sandbox did not run: `details` has no `outcome`. `retryable` says whether running the call again is
  safe.
- `"capability_execution_failed"`: a deployed agent's tool failed in a way the tool did not report
  itself. The message gives the cause.
- `"capability_unavailable"`: no handler for the tool was installed in the session when the call ran.
- `"capability_contract_error"`: a tool's handler or its MCP server answered with a result the runtime
  cannot read.
- `"invalid_callback_result"`: a client tool answered with content that is not valid.

This list is not complete: any tool can fail with another code, and built-in tools and subagents have codes
of their own, such as `"missing_file"` for a file that does not exist. Treat a code you do not match as a
failed call. A call that never reached its tool, such as one a
`pre_tool_call` hook skipped or an approval denied, does not reach `post_tool_call`. With
`tool_errors="raise"`, neither does a tool that raises or fails its `output_schema=`: the turn fails
with `"tool_raised"` or `"tool_output_schema_mismatch"`.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="ProtocolError.message"></a>`message` | `str` | required | What went wrong. |
| <a id="ProtocolError.code"></a>`code` | `str \| None` | `None` | The error's code, such as `"completion_rate_limited"`, or `None` when it has none. |
| <a id="ProtocolError.retryable"></a>`retryable` | `bool` | `False` | `True` when sending the same request again may succeed, for example after a model stream timeout. |
| <a id="ProtocolError.details"></a>`details` | `dict[str, JsonValue] \| None` | `None` | The structured data that came with the error, such as `{"reason": "invalid_request_error", "status_code": 422}` from the model provider, or `None` when none came (data that is not a JSON object is left out). |

### `InvalidOutput`

```python
class InvalidOutput(*, raw: JsonValue, error: str)
```

The turn completed, but its output did not validate against the requested type.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="InvalidOutput.raw"></a>`raw` | `JsonValue` | required | The turn's text. |
| <a id="InvalidOutput.error"></a>`error` | `str` | required | Why it did not validate. |

### `ToolCall`

```python
class ToolCall(name: str, arguments: JsonValue)
```

One tool call the model made during the turn.

`name` is the tool's full ID, such as `client.get_weather`, not the name the model calls.
A call to a tool that does not exist keeps the model's name.
In the `tool_calls` of a `post_llm_call` or `post_agent_turn` hook, the call is not
resolved yet, so `name` is the name the model called, such as `get_weather`.
A call that did not run is listed too: a permission rule denied it, a user rejected it at
approval, its approval timed out, a hook skipped it or failed on it, the agent refused it
(`invalid_tool_call`: arguments that are not valid JSON or that the schema rejects, an unknown
tool, `wait` beside other calls), or, inside `run_typescript`, its arguments did not match the
tool's input schema or the program's time budget stopped it before it started.
A call shown while the model wrote it that never ran is not listed: a session that shows tool calls
while the model writes them adds one, then gives it a [`ToolResultEntry`](/studio/agents/reference/events-and-entries#toolresultentry) with `is_error` `True`
when the model call fails or is retried, or the turn ends, first.
`arguments` is the call's arguments: in [`Completed.tool_calls`](#completed), the ones a `pre_tool_call` hook
set, else the model's; in a hook's `tool_calls`, the model's. Arguments that are not valid JSON are
the raw string, and a session of a deployed agent may report any JSON value.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="ToolCall.name"></a>`name` | `str` | required | The tool's full ID, such as `client.get_weather`, not the name the model calls. A call to a tool that does not exist keeps the model's name. |
| <a id="ToolCall.arguments"></a>`arguments` | `JsonValue` | required | The call's arguments: in [`Completed.tool_calls`](#completed), the ones a `pre_tool_call` hook set, else the model's; in a hook's `tool_calls`, the model's. Arguments that are not valid JSON are the raw string, and a session of a deployed agent may report any JSON value. |

### `TokenUsage`

```python
class TokenUsage(
    *,
    input_tokens: int,
    output_tokens: int,
    total_tokens: int,
    cached_input_tokens: int = 0,
    cache_write_tokens: int = 0,
    reasoning_tokens: int = 0,
)
```

The tokens one model call used, as the provider reports them.

`total_tokens` is `input_tokens` plus `output_tokens`. `cached_input_tokens` counts the input
tokens read from the provider's cache, and is part of `input_tokens`.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="TokenUsage.input_tokens"></a>`input_tokens` | `int` | required | The tokens the model read, cached ones included. |
| <a id="TokenUsage.output_tokens"></a>`output_tokens` | `int` | required | The tokens the model wrote. |
| <a id="TokenUsage.total_tokens"></a>`total_tokens` | `int` | required | `input_tokens` plus `output_tokens`. |
| <a id="TokenUsage.cached_input_tokens"></a>`cached_input_tokens` | `int` | `0` | The input tokens read from the provider's cache, part of `input_tokens`. |
| <a id="TokenUsage.cache_write_tokens"></a>`cache_write_tokens` | `int` | `0` | The input tokens the provider wrote to its cache, as it reports them. |
| <a id="TokenUsage.reasoning_tokens"></a>`reasoning_tokens` | `int` | `0` | The output tokens the model spent reasoning, as the provider reports them. |

### Open callbacks

#### `OpenCallback`

```python
class OpenCallback(*, id: str, session_id: str, turn_id: str, kind: str, title: str | None)
```

A callback that the turn, or one of its subagents, waits on: an [`OpenApproval`](#openapproval), an
[`OpenSignIn`](#opensignin), an [`OpenClientToolCall`](#openclienttoolcall) or an [`UnknownOpenCallback`](#unknownopencallback).

`turn.answer` takes its `id` on any turn of its session or of a session above it in the tree.
A subagent's callback has the subagent's IDs, its own turn included.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="OpenCallback.id"></a>`id` | `str` | required | The callback's ID, the one `turn.answer` takes. |
| <a id="OpenCallback.session_id"></a>`session_id` | `str` | required | The ID of the session that opened the callback: a subagent's, for a subagent's callback. |
| <a id="OpenCallback.turn_id"></a>`turn_id` | `str` | required | The ID of the turn that opened the callback. |
| <a id="OpenCallback.kind"></a>`kind` | `str` | required | `"approval"`, `"sign_in"` or `"client_tool"`; other kinds are for Mistral's own use. |
| <a id="OpenCallback.title"></a>`title` | `str \| None` | required | An approval's title, `None` for the other kinds. |

#### `OpenApproval`

```python
class OpenApproval(
    *,
    id: str,
    session_id: str,
    turn_id: str,
    kind: str,
    title: str | None,
    request: ApprovalRequest,
)
```

An approval the turn waits on.

Inherits `id`, `session_id`, `turn_id`, `kind` and `title` from [`OpenCallback`](#opencallback).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="OpenApproval.request"></a>`request` | `ApprovalRequest` | required | The tool call that the approval is for: the same [`ApprovalRequest`](/studio/agents/reference/approvals#approvalrequest) an `on_approval` handler gets. |

#### `OpenClientToolCall`

```python
class OpenClientToolCall[P, R](
    *,
    id: str,
    session_id: str,
    turn_id: str,
    kind: str,
    title: str | None,
    call: ClientToolCall,
)
```

A client tool call the turn waits on.

Check which tool it calls with `<stub>.called(callback)`, then answer it with
`turn.answer(callback.id, await callback.run(fn))`.

Inherits `id`, `session_id`, `turn_id`, `kind` and `title` from [`OpenCallback`](#opencallback).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="OpenClientToolCall.call"></a>`call` | `ClientToolCall` | required | The call to answer: the same [`ClientToolCall`](/studio/agents/reference/tools#clienttoolcall) an `on_client_tool` handler gets. |

##### `OpenClientToolCall.run`

```python
async def run(
    fn: Callable[P, R | ToolResult[Any] | Awaitable[R | ToolResult[Any]]],
    /,
) -> R | ToolResult[Any]
```

Call `fn` with the call's arguments, validated by the tool's stub, and return its result:
what `turn.answer(callback.id, ...)` takes for this call.

`fn` takes the stub's parameters, without a context, and returns the stub's return type
or an [`agents.ToolResult`](/studio/agents/reference/tools#toolresult), synchronously or not. A synchronous `fn` runs in a tool
thread. An exception `fn` raises propagates: `tool_errors` does not apply.

When the model's arguments do not match the stub, `fn` is not called: the result is an
error [`agents.ToolResult`](/studio/agents/reference/tools#toolresult) saying why, so that answering it lets the model correct the call.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="OpenClientToolCall.run.fn"></a>`fn` | `Callable[P, R \| ToolResult[Any] \| Awaitable[R \| ToolResult[Any]]]` | required | The function that runs the tool on this side, with the stub's parameters. |

| Raises | |
| --- | --- |
| [`SdkError`](/studio/agents/reference/errors#sdkerror) | No stub for this tool in the agent's tools, guardrails, hooks or subagents (as on a handle from [`Agent.load_from()`](/studio/agents/reference/agent#agent-load_from)), or two stubs share its ID. Read `call.arguments` instead. |

#### `OpenSignIn`

```python
class OpenSignIn(
    *,
    id: str,
    session_id: str,
    turn_id: str,
    kind: str,
    title: str | None,
    requests: tuple[SignInRequest, ...],
)
```

A sign-in the turn waits on: the agent asks the user to connect one or more sources, such
as connectors, before it uses their tools.

Answer it with `turn.answer(callback.id, agents.SignInAnswer(connected=..., denied=...))`,
naming each source by its `id`, or with an `on_sign_in=` handler, which gets this record.
`kind` is `"sign_in"`. `on_client_tool` never gets a sign-in.

Inherits `id`, `session_id`, `turn_id`, `kind` and `title` from [`OpenCallback`](#opencallback).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="OpenSignIn.requests"></a>`requests` | `tuple[SignInRequest, ...]` | required | The sources to connect, one [`SignInRequest`](/studio/agents/reference/approvals#signinrequest) each. |

#### `UnknownOpenCallback`

```python
class UnknownOpenCallback(
    *,
    id: str,
    session_id: str,
    turn_id: str,
    kind: str,
    title: str | None,
    raw: dict[str, JsonValue] = {},
)
```

A callback of a kind with no type of its own in your SDK version.

A later SDK version can give a kind a type of its own. Match on `kind`, and leave open the kinds
that you do not know.

Inherits `id`, `session_id`, `turn_id`, `kind` and `title` from [`OpenCallback`](#opencallback).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="UnknownOpenCallback.raw"></a>`raw` | `dict[str, JsonValue]` | `{}` | The callback's data, unparsed. |

### Refusals

#### `Busy`

```python
class Busy(*, session_id: str, active_turn_id: str, turn: Turn)
```

A new turn was not started, because another turn of the session is active.

This is not a turn state: no turn was started.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Busy.session_id"></a>`session_id` | `str` | required | The ID of the session. |
| <a id="Busy.active_turn_id"></a>`active_turn_id` | `str` | required | The ID of the turn that is active. |
| <a id="Busy.turn"></a>`turn` | `Turn` | required | The active turn's handle, to steer, interrupt or wait for. |

#### `TurnConflict`

```python
class TurnConflict(*, session_id: str, expected_turn_id: str, active_turn_id: str | None)
```

A request named a turn that is no longer the session's active turn. Nothing was applied: the session
refused the request.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="TurnConflict.session_id"></a>`session_id` | `str` | required | The ID of the session. |
| <a id="TurnConflict.expected_turn_id"></a>`expected_turn_id` | `str` | required | The ID of the turn that the request named. |
| <a id="TurnConflict.active_turn_id"></a>`active_turn_id` | `str \| None` | required | The ID of the turn that is active now, or `None` when no turn is. |
