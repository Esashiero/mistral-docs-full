# Hooks and contexts

Hooks that change the agent loop, the contexts your code gets, and the helpers that give the same values when a deployed agent runs the loop again.

Give a hook result's content as content blocks, such as [`agents.TextContentBlock(text="...")`](/studio/agents/reference/session-and-turn#TextContentBlock), or use [`agents.skip(reason)`](#agents.skip), [`agents.retry(feedback)`](#agents.retry) and [`agents.reject(reason)`](#agents.reject) with a string.

Guide: [Guardrails](/studio/agents/learn/agent/guardrails).

| Name | What it is |
| --- | --- |
| [`Hook`](#Hook) | Code that runs at points of the agent loop: before and after each turn, model call and tool call. |
| [`HookDecision`](#HookDecision) | A hook's decision, turned into the result of the point that returns it. |
| [`agents.skip`](#agents.skip) | Stop the turn, model call or tool call. |
| [`agents.retry`](#agents.retry) | Discard the model's response and call the model again with `feedback`. |
| [`agents.reject`](#agents.reject) | Reject the model's response and end the turn with `reason`. |
| [`agents.hook`](#agents.hook) | What a hook gets at each point and returns: continue, or replace the input or output. |
| [`State`](#State) | The saved form of a hook or sandbox: its type, and the JSON data it keeps across turns. |
| [`hook.PreAgentTurn`](#hook.PreAgentTurn) | The turn a `pre_agent_turn` hook receives. |
| [`hook.PreLlmCall`](#hook.PreLlmCall) | The model call a `pre_llm_call` hook receives. |
| [`hook.PostLlmCall`](#hook.PostLlmCall) | The model reply a `post_llm_call` hook receives. |
| [`hook.PostAgentTurn`](#hook.PostAgentTurn) | The final answer of the turn a `post_agent_turn` hook receives. |
| [`hook.PreToolCall`](#hook.PreToolCall) | The tool call a `pre_tool_call` hook receives. |
| [`hook.PostToolCall`](#hook.PostToolCall) | The tool call and result a `post_tool_call` hook receives. |
| [`hook.PreAgentTurnHookContinue`](#hook.PreAgentTurnHookContinue) | What `pre_agent_turn` returns to start the turn with other user content. |
| [`hook.PreAgentTurnHookSkip`](#hook.PreAgentTurnHookSkip) | What `pre_agent_turn` returns to end the turn before the model runs, as [`agents.skip`](#agents.skip) does. |
| [`hook.PreLlmCallHookContinue`](#hook.PreLlmCallHookContinue) | What `pre_llm_call` returns to let the model call run, as `None` does. |
| [`hook.PreLlmCallHookSkip`](#hook.PreLlmCallHookSkip) | What `pre_llm_call` returns to end the turn instead of calling the model, as [`agents.skip`](#agents.skip) does. |
| [`hook.PostLlmCallHookAccept`](#hook.PostLlmCallHookAccept) | What `post_llm_call` returns to keep the model's response, or to replace its content. |
| [`hook.PostLlmCallHookRetry`](#hook.PostLlmCallHookRetry) | What `post_llm_call` returns to drop the response and call the model again, as [`agents.retry`](#agents.retry) does. |
| [`hook.PostLlmCallHookReject`](#hook.PostLlmCallHookReject) | What `post_llm_call` returns to reject the response and end the turn, as [`agents.reject`](#agents.reject) does. |
| [`hook.PreToolCallHookContinue`](#hook.PreToolCallHookContinue) | What `pre_tool_call` returns to run the tool with other arguments. |
| [`hook.PreToolCallHookSkip`](#hook.PreToolCallHookSkip) | What `pre_tool_call` returns to skip the call, as [`agents.skip`](#agents.skip) does. |
| [`hook.PostToolCallHookContinue`](#hook.PostToolCallHookContinue) | What `post_tool_call` returns to give the model another tool result. |
| [`hook.PostAgentTurnHookAccept`](#hook.PostAgentTurnHookAccept) | What `post_agent_turn` returns to keep the final answer, or to replace its content. |
| [`hook.ReplaceAssistantContent`](#hook.ReplaceAssistantContent) | Replace the model's reply with `content`, from `post_llm_call` or `post_agent_turn`. |
| [`pattern.hook.StructuredOutputHook`](#pattern.hook.StructuredOutputHook) | Validate the final answer of each turn with a Pydantic model, and ask the model to correct it. |
| [`CallbackContext`](#CallbackContext) | What a callback gets as `ctx`: the session it runs in and the session's sandbox. |
| [`CallbackSession`](#CallbackSession) | The session a callback runs in: its ID and the turn's. |
| [`HookCallbackContext`](#HookCallbackContext) | What a hook method gets as `ctx`: the session it runs in and the session's sandbox. |
| [`ToolCallbackContext`](#ToolCallbackContext) | What a tool gets as its first, positional-only parameter: the session, its sandbox and the call. |
| [`ApprovalCallbackContext`](#ApprovalCallbackContext) | What an approval handler gets as `ctx`: the session that asked, and the approval's ID. |
| [`SandboxCallbackContext`](#SandboxCallbackContext) | Context a sandbox hook receives in `on_create` and `on_destroy`. |
| [`agents.now`](#agents.now) | The current time in UTC, as a timezone-aware datetime. |
| [`agents.sleep`](#agents.sleep) | Wait for `duration`, in the agent loop, a tool, a [`Hook`](#Hook) or a local run. |
| [`agents.uuid4`](#agents.uuid4) | A random UUID that stays the same when a deployed agent runs the agent loop again. |
| [`agents.random`](#agents.random) | A random number generator that gives the same numbers when a deployed agent runs the loop again. |

## Hooks

### `Hook`

```python
class Hook(*, tools: Sequence[PythonTool[..., Any] | ClientTool[..., Any]] = (), **data: Any)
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
[`SdkError`](/studio/agents/reference/errors#SdkError).

A field with an alias, such as `max_calls: int = Field(0, alias="maxCalls")`, takes its name
when you build the hook, `Budget(max_calls=5)`, and its alias in the saved value. To build the
hook by alias too, set `validate_by_alias=True` in `model_config`. Pydantic's own
`model_validate` reads a hook by field name, so it does not load the saved value of a hook
with an aliased field.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Hook.tools"></a>`tools` | `Sequence[PythonTool[..., Any] \| ClientTool[..., Any]]` | `()` | The tools that the hook adds to the agent's tools. |
| <a id="Hook.data"></a>`**data` | `Any` | `{}` | The values of the hook's fields. |

| Attribute | Type | Description |
| --- | --- | --- |
| `tools` | `Sequence[PythonTool[..., Any]]` | The tools that the hook adds to the agent's tools. |

#### `Hook.pre_agent_turn`

```python
async def pre_agent_turn(
    ctx: HookCallbackContext,
    request: hook.PreAgentTurn,
) -> hook.PreAgentTurnHookContinue | hook.PreAgentTurnHookSkip | HookDecision | None
```

Runs before each turn, with its user content in `request.user_content`.

Return [`hook.PreAgentTurnHookContinue`](#hook.PreAgentTurnHookContinue) to send other content, such as
`[*request.user_content, agents.TextContentBlock(text="...")]`, or [`agents.skip`](#agents.skip) or
[`hook.PreAgentTurnHookSkip`](#hook.PreAgentTurnHookSkip) to skip the turn.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Hook.pre_agent_turn.ctx"></a>`ctx` | `HookCallbackContext` | required | The session the hook runs in and its sandbox. |
| <a id="Hook.pre_agent_turn.request"></a>`request` | `hook.PreAgentTurn` | required | The turn about to run. |

#### `Hook.post_agent_turn`

```python
async def post_agent_turn(
    ctx: HookCallbackContext,
    result: hook.PostAgentTurn,
) -> hook.PostAgentTurnHookAccept | None
```

Runs after each turn, with the model's final answer in `result`: `result.text`, `result.content`.

Return [`hook.PostAgentTurnHookAccept()`](#hook.PostAgentTurnHookAccept) to keep the answer, or replace its content with
`acceptance=hook.ReplaceAssistantContent(content=[agents.TextContentBlock(text="...")])`.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Hook.post_agent_turn.ctx"></a>`ctx` | `HookCallbackContext` | required | The session the hook runs in and its sandbox. |
| <a id="Hook.post_agent_turn.result"></a>`result` | `hook.PostAgentTurn` | required | The turn that ran, with the model's final answer. |

#### `Hook.pre_llm_call`

```python
async def pre_llm_call(
    ctx: HookCallbackContext,
    invocation: hook.PreLlmCall,
) -> hook.PreLlmCallHookContinue | hook.PreLlmCallHookSkip | HookDecision | None
```

Runs before each model call. Return [`agents.skip`](#agents.skip) or [`hook.PreLlmCallHookSkip`](#hook.PreLlmCallHookSkip) to end the turn
without calling the model (`stop_reason="skipped"`).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Hook.pre_llm_call.ctx"></a>`ctx` | `HookCallbackContext` | required | The session the hook runs in and its sandbox. |
| <a id="Hook.pre_llm_call.invocation"></a>`invocation` | `hook.PreLlmCall` | required | The model call about to run. |

#### `Hook.post_llm_call`

```python
async def post_llm_call(
    ctx: HookCallbackContext,
    invocation: hook.PostLlmCall,
) -> hook.PostLlmCallHookAccept | hook.PostLlmCallHookRetry | hook.PostLlmCallHookReject | HookDecision | None
```

Runs after each model call, with its response in `invocation`: `invocation.text`,
`invocation.tool_calls`, `invocation.content`.

Return [`hook.PostLlmCallHookAccept`](#hook.PostLlmCallHookAccept) to keep the response or replace its content, as
[`hook.PostAgentTurnHookAccept`](#hook.PostAgentTurnHookAccept) does, [`agents.retry`](#agents.retry) to call the model again with feedback, or
[`agents.reject`](#agents.reject) to end the turn.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Hook.post_llm_call.ctx"></a>`ctx` | `HookCallbackContext` | required | The session the hook runs in and its sandbox. |
| <a id="Hook.post_llm_call.invocation"></a>`invocation` | `hook.PostLlmCall` | required | The model call that ran, with its response. |

#### `Hook.pre_tool_call`

```python
async def pre_tool_call(
    ctx: HookCallbackContext,
    call: hook.PreToolCall,
) -> hook.PreToolCallHookContinue | hook.PreToolCallHookSkip | HookDecision | None
```

Runs before each tool call, with the call in `call`.

Return [`hook.PreToolCallHookContinue`](#hook.PreToolCallHookContinue) to run the tool with other `effective_arguments`, or
[`agents.skip`](#agents.skip) or [`hook.PreToolCallHookSkip`](#hook.PreToolCallHookSkip) to skip the call: the model sees the reason instead.
The history's tool call entry shows the arguments the hook set; a skipped call keeps the model's.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Hook.pre_tool_call.ctx"></a>`ctx` | `HookCallbackContext` | required | The session the hook runs in and its sandbox. |
| <a id="Hook.pre_tool_call.call"></a>`call` | `hook.PreToolCall` | required | The tool call about to run. |

#### `Hook.post_tool_call`

```python
async def post_tool_call(
    ctx: HookCallbackContext,
    result: hook.PostToolCall,
) -> hook.PostToolCallHookContinue | None
```

Runs after each tool call, with the call and its result, an [`agents.ToolResult`](/studio/agents/reference/tools#ToolResult), in `result`.

Return [`hook.PostToolCallHookContinue`](#hook.PostToolCallHookContinue) with another `tool_result` to change what the model gets,
such as [`agents.ToolResult(content=[agents.TextContentBlock(text="...")])`](/studio/agents/reference/tools#ToolResult).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Hook.post_tool_call.ctx"></a>`ctx` | `HookCallbackContext` | required | The session the hook runs in and its sandbox. |
| <a id="Hook.post_tool_call.result"></a>`result` | `hook.PostToolCall` | required | The tool call that ran, with its result. |

### `HookDecision`

```python
class HookDecision
```

A hook's decision, turned into the result of the point that returns it.

Build it with [`agents.skip`](#agents.skip), [`agents.retry`](#agents.retry) or [`agents.reject`](#agents.reject).

| Attribute | Type | Description |
| --- | --- | --- |
| `kind` | `Literal['skip', 'retry', 'reject']` | `"skip"`, `"retry"` or `"reject"`: the function that built it. |
| `message` | `str` | The reason or feedback the function took. |

### `agents.skip`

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

### `agents.retry`

```python
def agents.retry(feedback: str) -> HookDecision
```

Discard the model's response and call the model again with `feedback`.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="agents.retry.feedback"></a>`feedback` | `str` | required | What the model reads before it answers again. |

### `agents.reject`

```python
def agents.reject(reason: str) -> HookDecision
```

Reject the model's response and end the turn with `reason`.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="agents.reject.reason"></a>`reason` | `str` | required | The text the turn ends with. |

### `agents.hook`

What a hook gets at each point and returns: continue, or replace the input or output.

A hook that continues unchanged returns `None`; one that stops returns [`agents.skip`](#agents.skip),
[`agents.retry`](#agents.retry) or [`agents.reject`](#agents.reject).

Its classes are under [Classes of agents.hook](#classes-of-agents-hook).

### `State`

```python
class State(*, type: str, state: dict[str, JsonValue])
```

The saved form of a hook or sandbox: its type, and the JSON data it keeps across turns.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="State.type"></a>`type` | `str` | required | The type that rebuilds the value, as `module:QualifiedName`. |
| <a id="State.state"></a>`state` | `dict[str, JsonValue]` | required | The value's saved data: a hook's fields, or what a sandbox hook's [`SandboxHook.to_unified_state()`](/studio/agents/reference/sandboxes#SandboxHook.to_unified_state) returns. |

## Classes of agents.hook

### `hook.PreAgentTurn`

```python
class PreAgentTurn(*, turn_id: str, user_content: list[ContentBlock])
```

The turn a `pre_agent_turn` hook receives.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="hook.PreAgentTurn.turn_id"></a>`turn_id` | `str` | required | The turn's ID. |
| <a id="hook.PreAgentTurn.user_content"></a>`user_content` | `list[ContentBlock]` | required | The user's content for the turn. Blocks handed back unchanged reach the model as they came. |

### `hook.PreLlmCall`

```python
class PreLlmCall(*, turn_id: str)
```

The model call a `pre_llm_call` hook receives.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="hook.PreLlmCall.turn_id"></a>`turn_id` | `str` | required | The turn's ID. |

### `hook.PostLlmCall`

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

### `hook.PostAgentTurn`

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

### `hook.PreToolCall`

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
| <a id="hook.PreToolCall.tool_call_id"></a>`tool_call_id` | `str` | required | The call's ID, as [`ToolCallEntry.tool_call_id`](/studio/agents/reference/events-and-entries#ToolCallEntry) and [`ToolCallbackContext.tool_call_id`](#ToolCallbackContext) give it. |
| <a id="hook.PreToolCall.arguments"></a>`arguments` | `dict[str, JsonValue]` | required | The arguments the model produced. |

### `hook.PostToolCall`

```python
class PostToolCall(
    *,
    turn_id: str,
    tool_name: str,
    tool_id: str,
    tool_call_id: str,
    arguments: dict[str, JsonValue],
    tool_result: ToolResult,
)
```

The tool call and result a `post_tool_call` hook receives.

Inherits `turn_id`, `tool_name`, `tool_id` and `tool_call_id` from [`hook.PreToolCall`](#hook.PreToolCall).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="hook.PostToolCall.arguments"></a>`arguments` | `dict[str, JsonValue]` | required | The arguments the tool ran with, after any `pre_tool_call` hook changed them. |
| <a id="hook.PostToolCall.tool_result"></a>`tool_result` | `ToolResult` | required | The call's result. Return it, or a copy, in [`hook.PostToolCallHookContinue`](#hook.PostToolCallHookContinue): blocks handed back unchanged reach the model as they came, and a failed call kept `is_error=True` keeps its error. |

### `hook.PreAgentTurnHookContinue`

```python
class PreAgentTurnHookContinue(*, user_content: Sequence[ContentBlock])
```

What `pre_agent_turn` returns to start the turn with other user content.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="hook.PreAgentTurnHookContinue.user_content"></a>`user_content` | `Sequence[ContentBlock]` | required | The content the model sees in place of the user's message. |

### `hook.PreAgentTurnHookSkip`

```python
class PreAgentTurnHookSkip(*, reason: Sequence[ContentBlock] = [])
```

What `pre_agent_turn` returns to end the turn before the model runs, as [`agents.skip`](#agents.skip) does.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="hook.PreAgentTurnHookSkip.reason"></a>`reason` | `Sequence[ContentBlock]` | `[]` | The text the turn ends with. |

### `hook.PreLlmCallHookContinue`

```python
class PreLlmCallHookContinue()
```

What `pre_llm_call` returns to let the model call run, as `None` does.

### `hook.PreLlmCallHookSkip`

```python
class PreLlmCallHookSkip(*, reason: Sequence[ContentBlock] = [])
```

What `pre_llm_call` returns to end the turn instead of calling the model, as [`agents.skip`](#agents.skip) does.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="hook.PreLlmCallHookSkip.reason"></a>`reason` | `Sequence[ContentBlock]` | `[]` | The text the turn ends with. |

### `hook.PostLlmCallHookAccept`

```python
class PostLlmCallHookAccept(*, acceptance: ReplaceAssistantContent = ...)
```

What `post_llm_call` returns to keep the model's response, or to replace its content.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="hook.PostLlmCallHookAccept.acceptance"></a>`acceptance` | `ReplaceAssistantContent` | `...` | The default keeps the response as the model gave it. [`hook.ReplaceAssistantContent(content=[...])`](#hook.ReplaceAssistantContent) replaces its content. |

### `hook.PostLlmCallHookRetry`

```python
class PostLlmCallHookRetry(*, feedback: Sequence[ContentBlock])
```

What `post_llm_call` returns to drop the response and call the model again, as [`agents.retry`](#agents.retry) does.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="hook.PostLlmCallHookRetry.feedback"></a>`feedback` | `Sequence[ContentBlock]` | required | What the model reads before it answers again. |

### `hook.PostLlmCallHookReject`

```python
class PostLlmCallHookReject(*, reason: Sequence[ContentBlock])
```

What `post_llm_call` returns to reject the response and end the turn, as [`agents.reject`](#agents.reject) does.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="hook.PostLlmCallHookReject.reason"></a>`reason` | `Sequence[ContentBlock]` | required | The text the turn ends with. |

### `hook.PreToolCallHookContinue`

```python
class PreToolCallHookContinue(*, effective_arguments: dict[str, JsonValue] = {})
```

What `pre_tool_call` returns to run the tool with other arguments. Pass `effective_arguments=`; with none, the tool runs with no arguments.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="hook.PreToolCallHookContinue.effective_arguments"></a>`effective_arguments` | `dict[str, JsonValue]` | `{}` | The arguments the tool runs with, in place of the model's. The default, `{}`, runs it with no arguments. |

### `hook.PreToolCallHookSkip`

```python
class PreToolCallHookSkip(*, reason: Sequence[ContentBlock] = [])
```

What `pre_tool_call` returns to skip the call, as [`agents.skip`](#agents.skip) does.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="hook.PreToolCallHookSkip.reason"></a>`reason` | `Sequence[ContentBlock]` | `[]` | What the model sees in place of the tool result. |

### `hook.PostToolCallHookContinue`

```python
class PostToolCallHookContinue(*, tool_result: ToolResult)
```

What `post_tool_call` returns to give the model another tool result.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="hook.PostToolCallHookContinue.tool_result"></a>`tool_result` | `ToolResult` | required | The result the model gets for the call. |

### `hook.PostAgentTurnHookAccept`

```python
class PostAgentTurnHookAccept(*, acceptance: ReplaceAssistantContent = ...)
```

What `post_agent_turn` returns to keep the final answer, or to replace its content.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="hook.PostAgentTurnHookAccept.acceptance"></a>`acceptance` | `ReplaceAssistantContent` | `...` | The default keeps the answer as the model gave it. [`hook.ReplaceAssistantContent(content=[...])`](#hook.ReplaceAssistantContent) replaces its content. |

### `hook.ReplaceAssistantContent`

```python
class ReplaceAssistantContent(*, content: Sequence[ContentBlock])
```

Replace the model's reply with `content`, from `post_llm_call` or `post_agent_turn`.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="hook.ReplaceAssistantContent.content"></a>`content` | `Sequence[ContentBlock]` | required | The content in place of the model's reply, such as `[agents.TextContentBlock(text="...")]`; at least one block. |

## Ready-made hooks

### `pattern.hook.StructuredOutputHook`

```python
class StructuredOutputHook[T](
    *,
    tools: Sequence[PythonTool[..., Any] | ClientTool[..., Any]] = (),
    **data: Any,
)
```

Validate the final answer of each turn with a Pydantic model, and ask the model to correct it.

Name the Pydantic model in brackets, as in `StructuredOutputHook[City](max_retries=2)`, or subclass
`StructuredOutputHook[City]` and set new defaults for its fields.

The hook asks for a correction only while `max_retries` allows it and the turn has an
iteration left under the agent's `max_iterations`. At that limit it accepts the last answer,
or, when `on_limit` is `"reject"`, raises `ValueError`, which fails the turn. Set
`schema_in_prompt` to `False` to leave the JSON Schema out of the user message, for example
when `output_type` already gives it to the model; corrections still include it. Set
`enabled` to `False` to let answers through unchecked.

The hook counts each model call before it is made, so a call that a guardrail or an earlier
hook retries still counts toward `max_iterations`.

Based on [`Hook`](#Hook).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="pattern.hook.StructuredOutputHook.tools"></a>`tools` | `Sequence[PythonTool[..., Any] \| ClientTool[..., Any]]` | `()` | The tools that the hook adds to the agent's tools. |
| <a id="pattern.hook.StructuredOutputHook.data"></a>`**data` | `Any` | `{}` | The values of the hook's fields. |

| Attribute | Type | Description |
| --- | --- | --- |
| `max_retries` | `int` | How many corrections the hook asks for in one turn. Default: `2`. |
| `on_limit` | `Literal['accept', 'reject']` | What the hook does at the limit: `"accept"`, the default, keeps the last answer; `"reject"` raises `ValueError`, which fails the turn. |
| `schema_in_prompt` | `bool` | Whether the user message includes the JSON Schema. Default: `True`. Corrections always include it. |
| `enabled` | `bool` | Whether the hook checks answers. Default: `True`. `False` lets them through unchecked. |

## Contexts

### `CallbackContext`

```python
class CallbackContext
```

What a callback gets as `ctx`: the session it runs in and the session's sandbox.

The shared base: a hook method gets a [`HookCallbackContext`](#HookCallbackContext), and a tool a [`ToolCallbackContext`](#ToolCallbackContext).

| Attribute | Type | Description |
| --- | --- | --- |
| `session` | `CallbackSession` | The session the callback runs in. |
| `sandbox` | `HookSandbox` | The session's sandbox, to run commands and read and write files. `await ctx.sandbox.execute(command, cwd=None, timeout_seconds=None, env=None)` runs a command once and returns a [`SandboxExecutionResult`](/studio/agents/reference/sandboxes#SandboxExecutionResult). `await ctx.sandbox.read_file(path, max_bytes=1048576)` returns a file's bytes. A relative `path` is under the workspace. A file larger than `max_bytes` raises an error, and a missing one raises `FileNotFoundError`. `await ctx.sandbox.write_file(name, content)` writes bytes to a file in a folder the sandbox keeps for hook files, outside the workspace, and returns its path. An absolute `name`, or one that leaves that folder, raises `ValueError`. In a sandbox hook of an agent that `agents serve` or `agents deploy` runs, `content` must be UTF-8 text and the request, path included, must fit in 1 MiB of JSON. Each method raises `RuntimeError` when the session has no sandbox that runs commands. |

### `CallbackSession`

```python
class CallbackSession
```

The session a callback runs in: its ID and the turn's.

| Attribute | Type | Description |
| --- | --- | --- |
| `id` | `str` | The session's ID. |
| `turn_id` | `str` | The ID of the turn the callback runs in. |

### `HookCallbackContext`

```python
class HookCallbackContext(CallbackContext)
```

What a hook method gets as `ctx`: the session it runs in and the session's sandbox.

### `ToolCallbackContext`

```python
class ToolCallbackContext(CallbackContext)
```

What a tool gets as its first, positional-only parameter: the session, its sandbox and the call.

A tool takes it by type, under any name: `def search(ctx: agents.ToolCallbackContext, /, query: str)`.
The model never sees it. A direct call can pass [`ToolCallbackContext.local()`](#ToolCallbackContext.local), or leave it out to
get that local context. A client tool's answer gets it too, with no sandbox, so the methods of
`ctx.sandbox` raise `RuntimeError`.

| Attribute | Type | Description |
| --- | --- | --- |
| `tool_call_id` | `str` | The ID of the model's call to the tool, as in the session's tool call entry. |

#### `ToolCallbackContext.local`

```python
@classmethod
def local() -> ToolCallbackContext
```

A context for a call outside any session: every ID is `"local"` and the sandbox is unbound.

### `ApprovalCallbackContext`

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

### `SandboxCallbackContext`

```python
class SandboxCallbackContext
```

Context a sandbox hook receives in `on_create` and `on_destroy`.

| Attribute | Type | Description |
| --- | --- | --- |
| `sandbox` | `HookSandbox` | The sandbox, to run commands and read and write files in it. |

## Same values when the loop runs again

### `agents.now`

```python
def agents.now() -> datetime
```

The current time in UTC, as a timezone-aware datetime.

Use it instead of `datetime.now()`. In the agent loop of a deployed agent, such as in a custom
sandbox's methods or a [`SandboxHook`](/studio/agents/reference/sandboxes#SandboxHook), it gets the same time when the agent runs the loop again
to resume a session, so a deadline holds. In a tool, a [`Hook`](#Hook) or a local run, it is the clock's
time: tools and [`Hook`](#Hook) methods run as recorded steps, outside the part of the loop a deployed
agent replays.

### `agents.sleep`

```python
async def agents.sleep(duration: timedelta | float, *, summary: str | None = None) -> None
```

Wait for `duration`, in the agent loop, a tool, a [`Hook`](#Hook) or a local run.

Use it instead of `asyncio.sleep()`. In the agent loop of a deployed agent, such as in a custom
sandbox's methods or a [`SandboxHook`](/studio/agents/reference/sandboxes#SandboxHook), the wait is a timer on the server: it survives a restart
of the agent, and nothing of the agent runs while it waits. Tools and [`Hook`](#Hook) methods run as
recorded steps, outside the part of the loop a deployed agent replays: there the wait must end
within the step's time limit. In a local run, it is `asyncio.sleep()`.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="agents.sleep.duration"></a>`duration` | `timedelta \| float` | required | How long to wait, as a `timedelta` or in seconds. |
| <a id="agents.sleep.summary"></a>`summary` | `str \| None` | `None` | A label for the wait in the agent loop of a deployed agent. Ignored elsewhere. |

| Raises | |
| --- | --- |
| [`SdkError`](/studio/agents/reference/errors#SdkError) | When the wait of a tool or a [`Hook`](#Hook) would outlast the step's time limit. |

### `agents.uuid4`

```python
def agents.uuid4() -> UUID
```

A random UUID that stays the same when a deployed agent runs the agent loop again.

Use it instead of `uuid.uuid4()`. In a tool, a [`Hook`](#Hook) or a local run, it is `uuid.uuid4()`.

### `agents.random`

```python
def agents.random() -> Random
```

A random number generator that gives the same numbers when a deployed agent runs the loop again.

Use it instead of the `random` module. It has methods such as `random`, `uniform`,
`choice` and `shuffle`. In a tool, a [`Hook`](#Hook) or a local run, it is a new
`random.Random`.
