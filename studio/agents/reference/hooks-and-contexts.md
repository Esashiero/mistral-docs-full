# Hooks and contexts

Source: /studio/agents/reference/hooks-and-contexts

> Hooks that change the agent loop, the contexts your code gets, and the helpers that give the same values when a deployed agent runs the loop again.

Hooks that change the agent loop, the contexts your code gets, and the helpers that give the same values when a deployed agent runs the loop again.

Guide: [Guardrails](/studio/agents/learn/agent/guardrails).

| Name | What it is |
| --- | --- |
| [`Hook`](#hook) | Code that runs at points of the agent loop: before and after each turn, model call and tool call. |
| [`HookDecision`](#hookdecision) | A hook's decision, turned into the result of the point that returns it. |
| [`agents.skip`](#agents-skip) | Stop the turn, model call or tool call. |
| [`agents.retry`](#agents-retry) | Discard the model's response and call the model again with `feedback`. |
| [`agents.reject`](#agents-reject) | Reject the model's response and end the turn with `reason`. |
| [`agents.hook`](#agents-hook) | What a hook gets at each point and returns: continue, or replace the input or output. |
| [`State`](#state) | The saved form of a hook or sandbox: its type, and the JSON data it keeps across turns. |
| [`hook.PreAgentTurn`](#hook-preagentturn) | The turn a `pre_agent_turn` hook receives. |
| [`hook.PreLlmCall`](#hook-prellmcall) | The model call a `pre_llm_call` hook receives. |
| [`hook.PostLlmCall`](#hook-postllmcall) | The model reply a `post_llm_call` hook receives. |
| [`hook.PostAgentTurn`](#hook-postagentturn) | The final answer of the turn a `post_agent_turn` hook receives. |
| [`hook.PreToolCall`](#hook-pretoolcall) | The tool call a `pre_tool_call` hook receives. |
| [`hook.PostToolCall`](#hook-posttoolcall) | The tool call and result a `post_tool_call` hook receives. |
| [`hook.PreAgentTurnHookContinue`](#hook-preagentturnhookcontinue) | What `pre_agent_turn` returns to start the turn with other user content. |
| [`hook.PreAgentTurnHookSkip`](#hook-preagentturnhookskip) | What `pre_agent_turn` returns to end the turn before the model runs, as [`agents.skip`](#agents-skip) does. |
| [`hook.PreLlmCallHookContinue`](#hook-prellmcallhookcontinue) | What `pre_llm_call` returns to let the model call run, as `None` does. |
| [`hook.PreLlmCallHookSkip`](#hook-prellmcallhookskip) | What `pre_llm_call` returns to end the turn instead of calling the model, as [`agents.skip`](#agents-skip) does. |
| [`hook.PostLlmCallHookAccept`](#hook-postllmcallhookaccept) | What `post_llm_call` returns to keep the model's response, or to replace its content. |
| [`hook.PostLlmCallHookRetry`](#hook-postllmcallhookretry) | What `post_llm_call` returns to drop the response and call the model again, as [`agents.retry`](#agents-retry) does. |
| [`hook.PostLlmCallHookReject`](#hook-postllmcallhookreject) | What `post_llm_call` returns to reject the response and end the turn, as [`agents.reject`](#agents-reject) does. |
| [`hook.PreToolCallHookContinue`](#hook-pretoolcallhookcontinue) | What `pre_tool_call` returns to run the tool with other arguments. |
| [`hook.PreToolCallHookSkip`](#hook-pretoolcallhookskip) | What `pre_tool_call` returns to skip the call, as [`agents.skip`](#agents-skip) does. |
| [`hook.PostToolCallHookContinue`](#hook-posttoolcallhookcontinue) | What `post_tool_call` returns to give the model another tool result. |
| [`hook.PostAgentTurnHookAccept`](#hook-postagentturnhookaccept) | What `post_agent_turn` returns to keep the final answer, or to replace its content. |
| [`hook.PostAgentTurnHookRetry`](#hook-postagentturnhookretry) | What `post_agent_turn` returns to drop the final answer and call the model again, as [`agents.retry`](#agents-retry) does. |
| [`hook.PostAgentTurnHookReject`](#hook-postagentturnhookreject) | What `post_agent_turn` returns to reject the final answer and end the turn, as [`agents.reject`](#agents-reject) does. |
| [`hook.ReplaceAssistantContent`](#hook-replaceassistantcontent) | Replace the model's reply with `content`, from `post_llm_call` or `post_agent_turn`. |
| [`pattern.hook.StructuredOutputHook`](#pattern-hook-structuredoutputhook) | Validate the final answer of each turn with a Pydantic model, and ask the model to correct it. |
| [`CallbackContext`](#callbackcontext) | What a callback gets as `ctx`: the session it runs in and the session's sandbox. |
| [`CallbackSession`](#callbacksession) | The session a callback runs in: its ID and the turn's. |
| [`HookCallbackContext`](#hookcallbackcontext) | What a hook method gets as `ctx`: the session it runs in and the session's sandbox. |
| [`ToolCallbackContext`](#toolcallbackcontext) | What a tool gets as its first, positional-only parameter: the session, its sandbox and the call. |
| [`ApprovalCallbackContext`](#approvalcallbackcontext) | What an approval handler gets as `ctx`: the session that asked, and the approval's ID. |
| [`SandboxCallbackContext`](#sandboxcallbackcontext) | Context a sandbox hook receives in `on_create` and `on_destroy`. |
| [`agents.now`](#agents-now) | The current time in UTC, as a timezone-aware datetime. |
| [`agents.sleep`](#agents-sleep) | Wait for `duration`, in the agent loop, a tool, a [`Hook`](#hook) or a local run. |
| [`agents.uuid4`](#agents-uuid4) | A random UUID that stays the same when a deployed agent runs the agent loop again. |
| [`agents.random`](#agents-random) | A random number generator that gives the same numbers when a deployed agent runs the loop again. |

### Hooks

#### `Hook`

```python
class Hook(
    *,
    tools: Sequence[PythonTool[..., Any] | ClientTool[..., Any]] = (),
    match_tools: Sequence[str] | None = None,
    **data: Any,
)
```

Code that runs at points of the agent loop: before and after each turn, model call and tool call.

Override the points you need; returning `None` continues unchanged. A hook is a Pydantic
model. Its fields are its state: the session keeps their values and every call starts from the
values the last successful call left. Anything else the hook holds, such as a client, is a
`PrivateAttr`, which is never saved. `__init__` runs only when you build the hook: each call
starts from a copy.

A saved value records its class, and the SDK finds the class again among the modules already
loaded. Loading a value never imports a module. Define every hook class, and the class of every
hook kept in a field, at module level, in a module your agent's module imports. Otherwise,
creating a session fails. Keep hooks held in a field in a list or a tuple. A set raises
[`SdkError`](/studio/agents/reference/errors#sdkerror).

A field with an alias, such as `max_calls: int = Field(0, alias="maxCalls")`, takes its name
when you build the hook, `Budget(max_calls=5)`, and its alias in the saved value. To build the
hook by alias too, set `validate_by_alias=True` in `model_config`. Pydantic's own
`model_validate` reads a hook by field name, so it does not load the saved value of a hook
with an aliased field.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Hook.tools"></a>`tools` | `Sequence[PythonTool[..., Any] \| ClientTool[..., Any]]` | `()` | The tools that the hook adds to the agent's tools. |
| <a id="Hook.match_tools"></a>`match_tools` | `Sequence[str] \| None` | `None` | **Experimental**. The tool IDs whose calls run `pre_tool_call` and `post_tool_call`, such as `["client.refund"]`, or whole namespaces, such as `["github.*"]`; `None`, the default, runs them for every call. Warns [`ExperimentalWarning`](/studio/agents/reference/errors#experimentalwarning) the first time it is given. |
| <a id="Hook.data"></a>`**data` | `Any` | `{}` | The values of the hook's fields. |

| Attribute | Type | Description |
| --- | --- | --- |
| `tools` | `Sequence[PythonTool[..., Any]]` | The tools that the hook adds to the agent's tools. |
| `match_tools` | `tuple[str, ...] \| None` | Experimental. The tool IDs whose calls run `pre_tool_call` and `post_tool_call`; `None` for every call. Warns [`ExperimentalWarning`](/studio/agents/reference/errors#experimentalwarning) on first use. Set it when you build the hook: `DryRunRefunds(match_tools=["client.refund"])`. Each entry is a tool ID, as [`PreToolCall.tool_id`](#hook-pretoolcall) gives it, such as `"client.refund"` or `"file_system.bash"`, or a whole namespace, such as `"github.*"`. A call to any other tool runs neither point, and on a deployed agent the hook adds no step to the call. The other points run as before. A guardrail runs for every tool call: [`agents.Agent(guardrails=...)`](/studio/agents/reference/agent#agent) raises [`agents.SdkError`](/studio/agents/reference/errors#sdkerror) for a hook that sets it. |

##### `Hook.pre_agent_turn`

```python
async def pre_agent_turn(
    ctx: HookCallbackContext,
    request: hook.PreAgentTurn,
) -> hook.PreAgentTurnHookContinue | hook.PreAgentTurnHookSkip | HookDecision | None
```

Runs before each turn, with the user's message in `request.user_content`.

The context the turn reads first, such as a child's result, is in
`request.context_messages`, which the hook cannot change. A turn that context starts,
such as a subagent's result or context sent alone, also runs this hook: `request.input_kind` is
then `"context"` and `request.user_content` is empty. Content the hook returns for it
joins the turn as context, after the context it started on.

Return [`hook.PreAgentTurnHookContinue`](#hook-preagentturnhookcontinue) to send other content, such as
`[*request.user_content, agents.TextContentBlock(text="...")]`, or [`agents.skip`](#agents-skip) or
[`hook.PreAgentTurnHookSkip`](#hook-preagentturnhookskip) to skip the turn.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Hook.pre_agent_turn.ctx"></a>`ctx` | `HookCallbackContext` | required | The session the hook runs in and its sandbox. |
| <a id="Hook.pre_agent_turn.request"></a>`request` | `hook.PreAgentTurn` | required | The turn about to run. |

##### `Hook.post_agent_turn`

```python
async def post_agent_turn(
    ctx: HookCallbackContext,
    result: hook.PostAgentTurn,
) -> hook.PostAgentTurnHookAccept | hook.PostAgentTurnHookRetry | hook.PostAgentTurnHookReject | HookDecision | None
```

Runs after each turn, with the model's final answer in `result`: `result.text`, `result.content`.

Return [`hook.PostAgentTurnHookAccept()`](#hook-postagentturnhookaccept) to keep the answer, or replace its content with
`acceptance=hook.ReplaceAssistantContent(content=[agents.TextContentBlock(text="...")])`.
Return [`agents.retry`](#agents-retry) to discard the answer and call the model again with feedback, or
[`agents.reject`](#agents-reject) to end the turn. Each retry calls the model again, a step that counts
against the agent's `max_iterations`.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Hook.post_agent_turn.ctx"></a>`ctx` | `HookCallbackContext` | required | The session the hook runs in and its sandbox. |
| <a id="Hook.post_agent_turn.result"></a>`result` | `hook.PostAgentTurn` | required | The turn that ran, with the model's final answer. |

##### `Hook.pre_llm_call`

```python
async def pre_llm_call(
    ctx: HookCallbackContext,
    invocation: hook.PreLlmCall,
) -> hook.PreLlmCallHookContinue | hook.PreLlmCallHookSkip | HookDecision | None
```

Runs before each model call. Return [`agents.skip`](#agents-skip) or [`hook.PreLlmCallHookSkip`](#hook-prellmcallhookskip) to end the turn
without calling the model (`stop_reason="skipped"`).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Hook.pre_llm_call.ctx"></a>`ctx` | `HookCallbackContext` | required | The session the hook runs in and its sandbox. |
| <a id="Hook.pre_llm_call.invocation"></a>`invocation` | `hook.PreLlmCall` | required | The model call about to run. |

##### `Hook.post_llm_call`

```python
async def post_llm_call(
    ctx: HookCallbackContext,
    invocation: hook.PostLlmCall,
) -> hook.PostLlmCallHookAccept | hook.PostLlmCallHookRetry | hook.PostLlmCallHookReject | HookDecision | None
```

Runs after each model call, with its response in `invocation`: `invocation.text`,
`invocation.tool_calls`, `invocation.content`.

Return [`hook.PostLlmCallHookAccept`](#hook-postllmcallhookaccept) to keep the response or replace its content, as
[`hook.PostAgentTurnHookAccept`](#hook-postagentturnhookaccept) does, [`agents.retry`](#agents-retry) to call the model again with feedback, or
[`agents.reject`](#agents-reject) to end the turn.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Hook.post_llm_call.ctx"></a>`ctx` | `HookCallbackContext` | required | The session the hook runs in and its sandbox. |
| <a id="Hook.post_llm_call.invocation"></a>`invocation` | `hook.PostLlmCall` | required | The model call that ran, with its response. |

##### `Hook.pre_tool_call`

```python
async def pre_tool_call(
    ctx: HookCallbackContext,
    call: hook.PreToolCall,
) -> hook.PreToolCallHookContinue | hook.PreToolCallHookSkip | HookDecision | None
```

Runs before each tool call, or only the tools `match_tools` names, with the call in `call`.

Return [`hook.PreToolCallHookContinue`](#hook-pretoolcallhookcontinue) to run the tool with other `effective_arguments`, or
[`agents.skip`](#agents-skip) or [`hook.PreToolCallHookSkip`](#hook-pretoolcallhookskip) to skip the call: the model sees the reason instead.
The history's tool call entry shows the arguments the hook set; a skipped call keeps the model's.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Hook.pre_tool_call.ctx"></a>`ctx` | `HookCallbackContext` | required | The session the hook runs in and its sandbox. |
| <a id="Hook.pre_tool_call.call"></a>`call` | `hook.PreToolCall` | required | The tool call about to run. |

##### `Hook.post_tool_call`

```python
async def post_tool_call(
    ctx: HookCallbackContext,
    result: hook.PostToolCall,
) -> hook.PostToolCallHookContinue | None
```

Runs after each tool call, or only the tools `match_tools` names, with the call and its result, an
[`agents.ToolResult`](/studio/agents/reference/tools#toolresult), in `result`.

Return [`hook.PostToolCallHookContinue`](#hook-posttoolcallhookcontinue) with another `tool_result` to change what the model gets,
such as [`agents.ToolResult(content=[agents.TextContentBlock(text="...")])`](/studio/agents/reference/tools#toolresult).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Hook.post_tool_call.ctx"></a>`ctx` | `HookCallbackContext` | required | The session the hook runs in and its sandbox. |
| <a id="Hook.post_tool_call.result"></a>`result` | `hook.PostToolCall` | required | The tool call that ran, with its result. |

#### `HookDecision`

```python
class HookDecision
```

A hook's decision, turned into the result of the point that returns it.

Build it with [`agents.skip`](#agents-skip), [`agents.retry`](#agents-retry) or [`agents.reject`](#agents-reject).

| Attribute | Type | Description |
| --- | --- | --- |
| `kind` | `Literal['skip', 'retry', 'reject']` | `"skip"`, `"retry"` or `"reject"`: the function that built it. |
| `message` | `str` | The reason or feedback the function took. |

#### `agents.skip`

```python
def agents.skip(reason: str) -> HookDecision
```

Stop the turn, model call or tool call.

From `pre_tool_call`, `reason` is what the model sees in place of the tool
result. From `pre_agent_turn` or `pre_llm_call`, the turn ends with
`stop_reason="skipped"` and `reason` as its text.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="agents.skip.reason"></a>`reason` | `str` | required | What the model sees in place of the tool result, or the text of the ended turn. |

#### `agents.retry`

```python
def agents.retry(feedback: str) -> HookDecision
```

Discard the model's response and call the model again with `feedback`.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="agents.retry.feedback"></a>`feedback` | `str` | required | What the model reads before it answers again. |

#### `agents.reject`

```python
def agents.reject(reason: str) -> HookDecision
```

Reject the model's response and end the turn with `reason`.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="agents.reject.reason"></a>`reason` | `str` | required | The text the turn ends with. |

#### `agents.hook`

What a hook gets at each point and returns: continue, or replace the input or output.

A hook that continues unchanged returns `None`; one that stops returns [`agents.skip(reason)`](#agents-skip),
[`agents.retry(feedback)`](#agents-retry) or [`agents.reject(reason)`](#agents-reject), each with a string. A result that replaces
content takes content blocks, such as [`agents.TextContentBlock(text="...")`](/studio/agents/reference/session-and-turn#textcontentblock).

Its classes are under [Classes of agents.hook](#classes-of-agents-hook).

#### `State`

```python
class State(*, type: str, state: dict[str, JsonValue])
```

The saved form of a hook or sandbox: its type, and the JSON data it keeps across turns.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="State.type"></a>`type` | `str` | required | The type that rebuilds the value, as `module:QualifiedName`. |
| <a id="State.state"></a>`state` | `dict[str, JsonValue]` | required | The value's saved data: a hook's fields, or what a sandbox hook's [`SandboxHook.to_unified_state()`](/studio/agents/reference/sandboxes#sandboxhook-to_unified_state) returns. |

### Classes of agents.hook

#### `hook.PreAgentTurn`

```python
class PreAgentTurn(
    *,
    turn_id: str,
    user_content: list[ContentBlock],
    input_kind: Literal['user', 'context'] | UnknownValue = 'user',
    context_messages: list[agents.ContextMessage] = [],
)
```

The turn a `pre_agent_turn` hook receives.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="hook.PreAgentTurn.turn_id"></a>`turn_id` | `str` | required | The turn's ID. |
| <a id="hook.PreAgentTurn.user_content"></a>`user_content` | `list[ContentBlock]` | required | The user's message for the turn, empty for a turn that context starts. Blocks handed back unchanged reach the model as they came. |
| <a id="hook.PreAgentTurn.input_kind"></a>`input_kind` | `Literal['user', 'context'] \| UnknownValue` | `'user'` | `"user"` for a turn on the user's message; `"context"` for a turn that context starts, such as a subagent's result or context sent alone, where `user_content` is empty; or an [`agents.UnknownValue`](/studio/agents/reference/listing-and-client#unknownvalue) for a kind added after your SDK version. |
| <a id="hook.PreAgentTurn.context_messages"></a>`context_messages` | `list[agents.ContextMessage]` | `[]` | The context the model reads before `user_content`, in the order the model reads it: a subagent's message or result, a background process end, then context sent with or before the message. Each is an [`agents.ContextMessage`](/studio/agents/reference/events-and-entries#contextmessage), with its blocks in `content`. Read-only: the turn reads it whatever the hook returns. |

#### `hook.PreLlmCall`

```python
class PreLlmCall(*, turn_id: str)
```

The model call a `pre_llm_call` hook receives.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="hook.PreLlmCall.turn_id"></a>`turn_id` | `str` | required | The turn's ID. |

#### `hook.PostLlmCall`

```python
class PostLlmCall(
    *,
    turn_id: str,
    content: list[ContentBlock],
    text: str,
    tool_calls: tuple[ToolCall, ...],
    reasoning: str,
    finish_reason: Literal['stop', 'tool_call', 'length', 'content_filter', 'other'],
    usage: TokenUsage | None,
)
```

The model reply a `post_llm_call` hook receives.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="hook.PostLlmCall.turn_id"></a>`turn_id` | `str` | required | The turn's ID. |
| <a id="hook.PostLlmCall.content"></a>`content` | `list[ContentBlock]` | required | The reply's content blocks, in order, without its reasoning and tool calls. |
| <a id="hook.PostLlmCall.text"></a>`text` | `str` | required | The reply's text blocks joined, `""` when it has none. |
| <a id="hook.PostLlmCall.tool_calls"></a>`tool_calls` | `tuple[ToolCall, ...]` | required | The tool calls the reply makes. `name` is the name the model called, such as `get_weather`. |
| <a id="hook.PostLlmCall.reasoning"></a>`reasoning` | `str` | required | The reply's reasoning text joined, `""` when it has none. |
| <a id="hook.PostLlmCall.finish_reason"></a>`finish_reason` | `Literal['stop', 'tool_call', 'length', 'content_filter', 'other']` | required | Why the model stopped. |
| <a id="hook.PostLlmCall.usage"></a>`usage` | `TokenUsage \| None` | required | The tokens the model call used, when the provider reports them. |

#### `hook.PostAgentTurn`

```python
class PostAgentTurn(
    *,
    turn_id: str,
    content: list[ContentBlock],
    text: str,
    tool_calls: tuple[ToolCall, ...],
    reasoning: str,
    finish_reason: Literal['stop', 'tool_call', 'length', 'content_filter', 'other'],
    usage: TokenUsage | None,
)
```

The final answer of the turn a `post_agent_turn` hook receives.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="hook.PostAgentTurn.turn_id"></a>`turn_id` | `str` | required | The turn's ID. |
| <a id="hook.PostAgentTurn.content"></a>`content` | `list[ContentBlock]` | required | The reply's content blocks, in order, without its reasoning and tool calls. |
| <a id="hook.PostAgentTurn.text"></a>`text` | `str` | required | The reply's text blocks joined, `""` when it has none. |
| <a id="hook.PostAgentTurn.tool_calls"></a>`tool_calls` | `tuple[ToolCall, ...]` | required | The tool calls the reply makes. `name` is the name the model called, such as `get_weather`. |
| <a id="hook.PostAgentTurn.reasoning"></a>`reasoning` | `str` | required | The reply's reasoning text joined, `""` when it has none. |
| <a id="hook.PostAgentTurn.finish_reason"></a>`finish_reason` | `Literal['stop', 'tool_call', 'length', 'content_filter', 'other']` | required | Why the model stopped. |
| <a id="hook.PostAgentTurn.usage"></a>`usage` | `TokenUsage \| None` | required | The tokens the model call used, when the provider reports them. |

#### `hook.PreToolCall`

```python
class PreToolCall(
    *,
    turn_id: str,
    tool_name: str,
    tool_id: str,
    tool_call_id: str,
    arguments: dict[str, JsonValue],
)
```

The tool call a `pre_tool_call` hook receives.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="hook.PreToolCall.turn_id"></a>`turn_id` | `str` | required | The turn's ID. |
| <a id="hook.PreToolCall.tool_name"></a>`tool_name` | `str` | required | The authored tool's name, or the built-in's, such as `file_system.bash`. |
| <a id="hook.PreToolCall.tool_id"></a>`tool_id` | `str` | required | The tool's ID: `<namespace>.<name>`, such as `billing.charge`, or the built-in's name. |
| <a id="hook.PreToolCall.tool_call_id"></a>`tool_call_id` | `str` | required | The call's ID, as [`ToolCallEntry.tool_call_id`](/studio/agents/reference/events-and-entries#toolcallentry) and [`ToolCallbackContext.tool_call_id`](#toolcallbackcontext) give it. |
| <a id="hook.PreToolCall.arguments"></a>`arguments` | `dict[str, JsonValue]` | required | The arguments the model produced, or the `effective_arguments` that an earlier `pre_tool_call` hook returned for the call. |

#### `hook.PostToolCall`

```python
class PostToolCall(
    *,
    turn_id: str,
    tool_name: str,
    tool_id: str,
    tool_call_id: str,
    arguments: dict[str, JsonValue],
    tool_result: ToolResult,
    error: ProtocolError | None = None,
)
```

The tool call and result a `post_tool_call` hook receives.

Inherits `turn_id`, `tool_name`, `tool_id` and `tool_call_id` from [`hook.PreToolCall`](#hook-pretoolcall).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="hook.PostToolCall.arguments"></a>`arguments` | `dict[str, JsonValue]` | required | The arguments the tool ran with, after any `pre_tool_call` hook changed them. |
| <a id="hook.PostToolCall.tool_result"></a>`tool_result` | `ToolResult` | required | The call's result. Return it, or a copy, in [`hook.PostToolCallHookContinue`](#hook-posttoolcallhookcontinue): blocks handed back unchanged reach the model as they came, and a failed call kept `is_error=True` keeps its error. A call that failed with no result from the tool, such as one the harness could not run, has `content` `[]`: `error` says why. |
| <a id="hook.PostToolCall.error"></a>`error` | `ProtocolError \| None` | `None` | Why the call failed, or `None` when it succeeded. `code` says what failed, such as `"tool_returned_error"` for a tool that raised or returned an error. `message` is the error's text. The model reads it only when the result has no content, and a hook that rewrites the result does not change it. For a tool that raises an exception other than [`agents.ToolError`](/studio/agents/reference/tools#toolerror) with the default `tool_errors="hide"`, `message` is `"The tool failed with an unexpected error."` and the cause is only in the SDK's log. [`ProtocolError`](/studio/agents/reference/turn-records#protocolerror) lists the codes. A failed call kept `is_error=True` keeps this error. |

#### `hook.PreAgentTurnHookContinue`

```python
class PreAgentTurnHookContinue(*, user_content: Sequence[ContentBlock])
```

What `pre_agent_turn` returns to start the turn with other user content.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="hook.PreAgentTurnHookContinue.user_content"></a>`user_content` | `Sequence[ContentBlock]` | required | The content the model sees in place of the user's message: at least one block for a user turn. A context turn keeps its context whatever the hook answers: content here joins it as context, after it, and empty adds nothing. |

#### `hook.PreAgentTurnHookSkip`

```python
class PreAgentTurnHookSkip(*, reason: Sequence[ContentBlock] = [])
```

What `pre_agent_turn` returns to end the turn before the model runs, as [`agents.skip`](#agents-skip) does.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="hook.PreAgentTurnHookSkip.reason"></a>`reason` | `Sequence[ContentBlock]` | `[]` | The text the turn ends with. |

#### `hook.PreLlmCallHookContinue`

```python
class PreLlmCallHookContinue()
```

What `pre_llm_call` returns to let the model call run, as `None` does.

#### `hook.PreLlmCallHookSkip`

```python
class PreLlmCallHookSkip(*, reason: Sequence[ContentBlock] = [])
```

What `pre_llm_call` returns to end the turn instead of calling the model, as [`agents.skip`](#agents-skip) does.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="hook.PreLlmCallHookSkip.reason"></a>`reason` | `Sequence[ContentBlock]` | `[]` | The text the turn ends with. |

#### `hook.PostLlmCallHookAccept`

```python
class PostLlmCallHookAccept(*, acceptance: ReplaceAssistantContent = ...)
```

What `post_llm_call` returns to keep the model's response, or to replace its content.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="hook.PostLlmCallHookAccept.acceptance"></a>`acceptance` | `ReplaceAssistantContent` | `...` | The default keeps the response as the model gave it. [`hook.ReplaceAssistantContent(content=[...])`](#hook-replaceassistantcontent) replaces its content. |

#### `hook.PostLlmCallHookRetry`

```python
class PostLlmCallHookRetry(*, feedback: Sequence[ContentBlock])
```

What `post_llm_call` returns to drop the response and call the model again, as [`agents.retry`](#agents-retry) does.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="hook.PostLlmCallHookRetry.feedback"></a>`feedback` | `Sequence[ContentBlock]` | required | What the model reads before it answers again. |

#### `hook.PostLlmCallHookReject`

```python
class PostLlmCallHookReject(*, reason: Sequence[ContentBlock])
```

What `post_llm_call` returns to reject the response and end the turn, as [`agents.reject`](#agents-reject) does.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="hook.PostLlmCallHookReject.reason"></a>`reason` | `Sequence[ContentBlock]` | required | The text the turn ends with. |

#### `hook.PreToolCallHookContinue`

```python
class PreToolCallHookContinue(*, effective_arguments: dict[str, JsonValue] = {})
```

What `pre_tool_call` returns to run the tool with other arguments. Pass `effective_arguments=`; with none, the tool runs with no arguments.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="hook.PreToolCallHookContinue.effective_arguments"></a>`effective_arguments` | `dict[str, JsonValue]` | `{}` | The arguments the tool runs with, in place of the model's. The default, `{}`, runs it with no arguments. |

#### `hook.PreToolCallHookSkip`

```python
class PreToolCallHookSkip(*, reason: Sequence[ContentBlock] = [])
```

What `pre_tool_call` returns to skip the call, as [`agents.skip`](#agents-skip) does.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="hook.PreToolCallHookSkip.reason"></a>`reason` | `Sequence[ContentBlock]` | `[]` | What the model sees in place of the tool result. |

#### `hook.PostToolCallHookContinue`

```python
class PostToolCallHookContinue(*, tool_result: ToolResult)
```

What `post_tool_call` returns to give the model another tool result.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="hook.PostToolCallHookContinue.tool_result"></a>`tool_result` | `ToolResult` | required | The result the model gets for the call. |

#### `hook.PostAgentTurnHookAccept`

```python
class PostAgentTurnHookAccept(*, acceptance: ReplaceAssistantContent = ...)
```

What `post_agent_turn` returns to keep the final answer, or to replace its content.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="hook.PostAgentTurnHookAccept.acceptance"></a>`acceptance` | `ReplaceAssistantContent` | `...` | The default keeps the answer as the model gave it. [`hook.ReplaceAssistantContent(content=[...])`](#hook-replaceassistantcontent) replaces its content. |

#### `hook.PostAgentTurnHookRetry`

```python
class PostAgentTurnHookRetry(*, feedback: Sequence[ContentBlock])
```

What `post_agent_turn` returns to drop the final answer and call the model again, as [`agents.retry`](#agents-retry) does.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="hook.PostAgentTurnHookRetry.feedback"></a>`feedback` | `Sequence[ContentBlock]` | required | What the model reads before it answers again. |

#### `hook.PostAgentTurnHookReject`

```python
class PostAgentTurnHookReject(*, reason: Sequence[ContentBlock])
```

What `post_agent_turn` returns to reject the final answer and end the turn, as [`agents.reject`](#agents-reject) does.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="hook.PostAgentTurnHookReject.reason"></a>`reason` | `Sequence[ContentBlock]` | required | The text the turn ends with. |

#### `hook.ReplaceAssistantContent`

```python
class ReplaceAssistantContent(*, content: Sequence[ContentBlock])
```

Replace the model's reply with `content`, from `post_llm_call` or `post_agent_turn`.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="hook.ReplaceAssistantContent.content"></a>`content` | `Sequence[ContentBlock]` | required | The content in place of the model's reply, such as `[agents.TextContentBlock(text="...")]`; at least one block. |

### Ready-made hooks

#### `pattern.hook.StructuredOutputHook`

```python
class StructuredOutputHook[T](
    *,
    max_retries: int = 2,
    on_limit: Literal['accept', 'reject'] = 'accept',
    schema_in_prompt: bool = True,
    enabled: bool = True,
    tools: Sequence[PythonTool[..., Any] | ClientTool[..., Any]] = (),
)
```

Validate the final answer of each turn with a Pydantic model, and ask the model to correct it.

Name the Pydantic model in brackets, as in `StructuredOutputHook[City](max_retries=2)`, or subclass
`StructuredOutputHook[City]` and set new defaults for its fields.

The hook asks for a correction only while `max_retries` allows it and the turn has an
iteration left under the agent's `max_iterations`, and never for an answer cut off at the
output token limit. When it stops asking, it accepts the invalid answer or, when `on_limit` is
`"reject"`, raises `ValueError`, which fails the turn. A valid answer passes, cut off or not.
Set `schema_in_prompt` to `False` to leave the JSON Schema out of the user message, for example
when `output_type` already gives it to the model; corrections still include it. Set
`enabled` to `False` to let answers through unchecked.

The hook counts each model call before it is made, so a call that a guardrail or an earlier
hook retries still counts toward `max_iterations`.

Based on [`Hook`](#hook).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="pattern.hook.StructuredOutputHook.max_retries"></a>`max_retries` | `int` | `2` | How many corrections the hook asks for in one turn. Default: `2`. |
| <a id="pattern.hook.StructuredOutputHook.on_limit"></a>`on_limit` | `Literal['accept', 'reject']` | `'accept'` | What the hook does with an invalid answer it no longer corrects, because it ran out of retries or iterations or the answer was cut off at the output token limit: `"accept"`, the default, keeps it; `"reject"` raises `ValueError`, which fails the turn. |
| <a id="pattern.hook.StructuredOutputHook.schema_in_prompt"></a>`schema_in_prompt` | `bool` | `True` | Whether the user message includes the JSON Schema. Default: `True`. Corrections always include it. |
| <a id="pattern.hook.StructuredOutputHook.enabled"></a>`enabled` | `bool` | `True` | Whether the hook checks answers. Default: `True`. `False` lets them through unchecked. |
| <a id="pattern.hook.StructuredOutputHook.tools"></a>`tools` | `Sequence[PythonTool[..., Any] \| ClientTool[..., Any]]` | `()` | The tools that the hook adds to the agent's tools. |

### Contexts

#### `CallbackContext`

```python
class CallbackContext
```

What a callback gets as `ctx`: the session it runs in and the session's sandbox.

The shared base: a hook method gets a [`HookCallbackContext`](#hookcallbackcontext), and a tool a [`ToolCallbackContext`](#toolcallbackcontext).

| Attribute | Type | Description |
| --- | --- | --- |
| `session` | `CallbackSession` | The session the callback runs in. |
| `sandbox` | `HookSandbox` | The session's sandbox, to run commands and read and write files. `await ctx.sandbox.execute(command, cwd=None, timeout_seconds=None, env=None)` runs a command once and returns a [`SandboxExecutionResult`](/studio/agents/reference/sandboxes#sandboxexecutionresult). `await ctx.sandbox.read_file(path, max_bytes=1048576)` returns a file's bytes. A relative `path` is under the workspace. [`MistralSandbox`](/studio/agents/reference/sandboxes#mistralsandbox) reads any absolute path in its container. [`LocalDockerSandbox`](/studio/agents/reference/sandboxes#localdockersandbox), [`DangerousLocalSandbox`](/studio/agents/reference/sandboxes#dangerouslocalsandbox) and [`BashkitSandbox`](/studio/agents/reference/sandboxes#bashkitsandbox) read only files in the workspace or in the hook files' folder: another path, such as `/tmp/report.txt`, raises `ValueError` (`FileNotFoundError` on [`BashkitSandbox`](/studio/agents/reference/sandboxes#bashkitsandbox)). A file larger than `max_bytes` raises an error, and a missing one raises `FileNotFoundError`. `await ctx.sandbox.write_file(name, content)` writes bytes to a file in a folder the sandbox keeps for hook files, outside the workspace, and returns its path. An absolute `name`, or one that leaves that folder, raises `ValueError`. In a sandbox hook of an agent that `agents serve` or `agents deploy` runs, `content` must be UTF-8 text and the request, path included, must fit in 1 MiB of JSON. Each method raises `RuntimeError` when the session has no sandbox that runs commands, and `ctx.sandbox.is_executable` says whether it has one. `experimental.sandbox_exists(ctx)` says whether that sandbox exists now: while it does not, any use of `ctx.sandbox` creates it. |

#### `CallbackSession`

```python
class CallbackSession
```

The session a callback runs in: its ID and the turn's.

| Attribute | Type | Description |
| --- | --- | --- |
| `id` | `str` | The session's ID. |
| `turn_id` | `str` | The ID of the turn the callback runs in. |
| `channels` | `experimental.channels.SessionChannels` | Experimental. The session's channels: `ctx.session.channels.inbounds` adds, lists and removes the session's own inbounds, and `ctx.session.channels.outbounds` adds, lists, removes and replaces its outbounds, from a tool or a hook of a root session. Warns [`ExperimentalWarning`](/studio/agents/reference/errors#experimentalwarning) on first use. |

#### `HookCallbackContext`

```python
class HookCallbackContext(CallbackContext)
```

What a hook method gets as `ctx`: the session it runs in and the session's sandbox.

#### `ToolCallbackContext`

```python
class ToolCallbackContext(CallbackContext)
```

What a tool gets as its first, positional-only parameter: the session, its sandbox and the call.

A tool takes it by type, under any name: `def search(ctx: agents.ToolCallbackContext, /, query: str)`.
The model never sees it. A direct call can pass [`ToolCallbackContext.local()`](#toolcallbackcontext-local), or leave it out to
get that local context. A client tool's answer gets it too, with no sandbox, so the methods of
`ctx.sandbox` raise `RuntimeError`, as `update_result` does.

| Attribute | Type | Description |
| --- | --- | --- |
| `tool_call_id` | `str` | The ID of the model's call to the tool, as in the session's tool call entry. |

##### `ToolCallbackContext.update_result`

```python
async def update_result(result: object) -> None
```

Show the session's clients this call's result so far, while the tool runs.

`result` is of the kind the tool returns, such as a status line or the output so far for a
tool that returns text. Each update replaces the previous one as the `result` of the call's
tool result entry; the tool's return then gives the final result. The model reads only the
final result, and an update is not checked against the tool's `output_schema`.

Only the context the session gave the running call updates its result: with
[`ToolCallbackContext.local()`](#toolcallbackcontext-local), or in a tool you call directly, it does nothing. Publishing never
fails the tool: an update the session cannot publish, or one made after the call ended, is dropped.
Each update is sent whole, so keep it small.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="ToolCallbackContext.update_result.result"></a>`result` | `object` | required | The result so far, of a type the tool may return. |

| Raises | |
| --- | --- |
| `ValueError` | `result` is not a value a tool may return, or is an error result. |
| `RuntimeError` | The context is a client tool answer's, which has no running call to update. |

##### `ToolCallbackContext.local`

```python
@classmethod
def local() -> ToolCallbackContext
```

A context for a call outside any session: every ID is `"local"` and the sandbox is unbound.

#### `ApprovalCallbackContext`

```python
class ApprovalCallbackContext(CallbackContext)
```

What an approval handler gets as `ctx`: the session that asked, and the approval's ID.

`ctx.session.id` and `ctx.session.turn_id` name the session and turn that asked: a
subagent's approval has the subagent's session and its own turn there. `ctx.callback_id` is the approval's ID, the
one `turn.answer` takes. The handler runs in your program, so the methods of `ctx.sandbox`
raise `RuntimeError`.

| Attribute | Type | Description |
| --- | --- | --- |
| `callback_id` | `str` | The approval's ID, the one `turn.answer` takes. |

#### `SandboxCallbackContext`

```python
class SandboxCallbackContext
```

Context a sandbox hook receives in `on_create` and `on_destroy`.

| Attribute | Type | Description |
| --- | --- | --- |
| `sandbox` | `HookSandbox` | The sandbox, to run commands and read and write files in it. |

### Same values when the loop runs again

#### `agents.now`

```python
def agents.now() -> datetime
```

The current time in UTC, as a timezone-aware datetime.

Use it instead of `datetime.now()`. In the agent loop of a deployed agent, such as in a custom
sandbox's methods or a [`SandboxHook`](/studio/agents/reference/sandboxes#sandboxhook), it gets the same time when the agent runs the loop again
to resume a session, so a deadline holds. In a tool, a [`Hook`](#hook) or a local run, it is the clock's
time: tools and [`Hook`](#hook) methods run as recorded steps, outside the part of the loop a deployed
agent replays.

#### `agents.sleep`

```python
async def agents.sleep(duration: timedelta | float, *, summary: str | None = None) -> None
```

Wait for `duration`, in the agent loop, a tool, a [`Hook`](#hook) or a local run.

Use it instead of `asyncio.sleep()`. In the agent loop of a deployed agent, such as in a custom
sandbox's methods or a [`SandboxHook`](/studio/agents/reference/sandboxes#sandboxhook), the wait is a timer on the server: it survives a restart
of the agent, and nothing of the agent runs while it waits. Tools and [`Hook`](#hook) methods run as
recorded steps, outside the part of the loop a deployed agent replays: there the wait must end
within the step's time limit. In a local run, it is `asyncio.sleep()`.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="agents.sleep.duration"></a>`duration` | `timedelta \| float` | required | How long to wait, as a `timedelta` or in seconds. |
| <a id="agents.sleep.summary"></a>`summary` | `str \| None` | `None` | A label for the wait in the agent loop of a deployed agent. Ignored elsewhere. |

| Raises | |
| --- | --- |
| [`SdkError`](/studio/agents/reference/errors#sdkerror) | When the wait of a tool or a [`Hook`](#hook) would outlast the step's time limit. |

#### `agents.uuid4`

```python
def agents.uuid4() -> UUID
```

A random UUID that stays the same when a deployed agent runs the agent loop again.

Use it instead of `uuid.uuid4()`. In a tool, a [`Hook`](#hook) or a local run, it is `uuid.uuid4()`.

#### `agents.random`

```python
def agents.random() -> Random
```

A random number generator that gives the same numbers when a deployed agent runs the loop again.

Use it instead of the `random` module. It has methods such as `random`, `uniform`,
`choice` and `shuffle`. In a tool, a [`Hook`](#hook) or a local run, it is a new
`random.Random`.
