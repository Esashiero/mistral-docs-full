# Approvals and sign-ins

Source: /studio/agents/reference/approvals

> How a program answers the approvals and the connector sign-ins of a turn.

How a program answers the approvals and the connector sign-ins of a turn: the handler, the request it gets, the answers, and what `turn.answer` returns.

Guide: [Approvals](/studio/agents/learn/agent/approvals).

| Name | What it is |
| --- | --- |
| [`ApprovalHandler`](#approvalhandler) | A plain or async function of `(ctx, request)` that answers an approval: [`AllowApproval`](#allowapproval), [`DenyApproval`](#denyapproval), or [`KeepCallbackOpen()`](#keepcallbackopen) to keep it open. |
| [`ApprovalRequest`](#approvalrequest) | A tool call that waits for an approval. |
| [`ApprovalTool`](#approvaltool) | The tool that an approval is for. |
| [`AllowApproval`](#allowapproval) | Allow this call once, or matching calls for the rest of the session. |
| [`DenyApproval`](#denyapproval) | Deny this call. |
| [`KeepCallbackOpen`](#keepcallbackopen) | What a callback handler returns to keep the callback open, for someone to answer later. |
| [`SignInRequest`](#signinrequest) | One source that a sign-in asks the user to connect. |
| [`SignInAnswer`](#signinanswer) | The answer to an [`OpenSignIn`](/studio/agents/reference/turn-records#opensignin): the IDs of the sources the user connected, and of those they refused to connect. |
| [`Answered`](#answered) | The callback was open when read, and it was answered. |
| [`AlreadySettled`](#alreadysettled) | An answer named a callback that is no longer open: it was answered, or it closed. |
| [`NotFound`](#notfound) | An answer named a callback that the session never opened, and that none of its subagents has open. |

### `ApprovalHandler`

```python
class ApprovalHandler(Protocol):
    def __call__(
        ctx: ApprovalCallbackContext,
        request: ApprovalRequest,
        /,
    ) -> AllowApproval | DenyApproval | KeepCallbackOpen | Awaitable[AllowApproval | DenyApproval | KeepCallbackOpen]
```

A plain or async function of `(ctx, request)` that answers an approval: [`AllowApproval`](#allowapproval),
[`DenyApproval`](#denyapproval), or [`KeepCallbackOpen()`](#keepcallbackopen) to keep it open. Any other return, `None`
included, raises [`SdkError`](/studio/agents/reference/errors#sdkerror). Its parameters may have any names.

- It runs in your program, and only while `agent.run()`, `session.run()` or
  `turn.result()` waits. Between those calls, an approval stays open. `iter_events()` never
  runs it.
- A plain function runs on the event loop: do not block in it. An `async def` function can
  await.
- If it raises, or returns something else, the waiting call raises that error and the approval
  stays open. The turn keeps running.
- It also answers the approvals of the session's subagents, with `ctx.session` set to the
  subagent's session.
- Decide on `request.tool.id`, the tool's stable ID, never on the name the model called.
- [`AllowApproval(scope="session")`](#allowapproval) also allows the same call with the same input for the rest
  of the session.

### `ApprovalRequest`

```python
class ApprovalRequest(
    *,
    tool: ApprovalTool,
    hook: str | None = None,
    title: str,
    input: JsonValue = None,
)
```

A tool call that waits for an approval. The IDs are in the handler's `ctx`.

A hook's approval cannot be allowed for the session. Answer it with [`AllowApproval()`](#allowapproval), once.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="ApprovalRequest.tool"></a>`tool` | `ApprovalTool` | required | The tool the call is for. |
| <a id="ApprovalRequest.hook"></a>`hook` | `str \| None` | `None` | The name of the `pre_tool_call` hook that asked for the approval, or `None` when the agent's permission policy asked. |
| <a id="ApprovalRequest.title"></a>`title` | `str` | required | The question to show a person, such as `"Allow bash?"`. |
| <a id="ApprovalRequest.input"></a>`input` | `JsonValue` | `None` | The arguments of the call: the model's, or the ones a `pre_tool_call` hook set. |

### `ApprovalTool`

```python
class ApprovalTool(
    *,
    id: str,
    name: str,
    kind: Literal['builtin', 'client', 'mcp', 'connector', 'plugin'] | UnknownValue,
    description: str | None = None,
    input_schema: dict[str, JsonValue] | None = None,
    output_schema: dict[str, JsonValue] | None = None,
    definition: PythonTool[..., Any] | ClientTool[..., Any] | ToolDefinition | None = None,
    annotations: ToolAnnotations = ToolAnnotations(),
)
```

The tool that an approval is for.

Decide on `id`, never on `name`: `name` changes with how the model called the tool. A hint
the tool does not declare in `annotations` takes MCP's default, which assumes the worst.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="ApprovalTool.id"></a>`id` | `str` | required | The tool's stable ID, the one permission rules use, such as `"file_system.bash"`, `"client.open_case"`, `"billing.charge"` or `"github.create_issue"`. |
| <a id="ApprovalTool.name"></a>`name` | `str` | required | The name the model called, which changes with how it called the tool: `deploy_service` directly, `tools.client.deploy_service` from `run_typescript`. |
| <a id="ApprovalTool.kind"></a>`kind` | `Literal['builtin', 'client', 'mcp', 'connector', 'plugin'] \| UnknownValue` | required | Where the tool comes from: `"builtin"` for the agent's built-in tools, `"client"` for the agent's `@agents.tool` and client tools, `"mcp"` for an MCP server's, `"connector"` for a Mistral connector's, `"plugin"` for any other, or an [`UnknownValue`](/studio/agents/reference/listing-and-client#unknownvalue) for a kind added after your SDK version. |
| <a id="ApprovalTool.description"></a>`description` | `str \| None` | `None` | The tool's description, as the model reads it; `None` for builtins. |
| <a id="ApprovalTool.input_schema"></a>`input_schema` | `dict[str, JsonValue] \| None` | `None` | The JSON Schema of the tool's input, as the model reads it; `None` for builtins. |
| <a id="ApprovalTool.output_schema"></a>`output_schema` | `dict[str, JsonValue] \| None` | `None` | The JSON Schema of the tool's output; `None` for builtins and for a tool that declares none. |
| <a id="ApprovalTool.definition"></a>`definition` | `PythonTool[..., Any] \| ClientTool[..., Any] \| ToolDefinition \| None` | `None` | The tool's definition. For a tool of the agent or of one of its subagents, the tool object the agent was given, such as the one `@agents.tool` returned; `None` on a session handle that does not hold the agent's tools. For an MCP server's or a connector's tool, an [`agents.ToolDefinition`](/studio/agents/reference/tools#tooldefinition) of the whole tool as the server listed it, such as its `title`, `annotations`, `output_schema` and `meta`, with the server's name as `source`, with or without the agent. `None` for the other tools. Every definition has `display_title`, the tool's name to show people. |
| <a id="ApprovalTool.annotations"></a>`annotations` | `ToolAnnotations` | `ToolAnnotations()` | The hints the tool declares, such as `read_only_hint`: those of `annotations=` on `@agents.tool`, [`agents.PythonTool`](/studio/agents/reference/tools#pythontool) and [`agents.client_tool`](/studio/agents/reference/tools#agents-client_tool), and those an MCP server or a connector declares for its tool. The approval carries them, so every approver reads the same ones, with or without the agent. A hint the tool does not declare takes MCP's default, which assumes the worst: a policy that allows only read-only tools allows a tool only if it declares `read_only_hint=True`. |

### `AllowApproval`

```python
class AllowApproval(*, scope: Literal['once', 'session'] = 'once')
```

Allow this call once, or matching calls for the rest of the session.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="AllowApproval.scope"></a>`scope` | `Literal['once', 'session']` | `'once'` | `"once"` allows this call. `"session"` also allows each later call of the same tool with the same input, for the rest of the session. An approval that a hook asked for takes `"once"` only. |

| Attribute | Type | Description |
| --- | --- | --- |
| `decision` | `Literal['allow']` | Always `"allow"`. |

### `DenyApproval`

```python
class DenyApproval(*, reason: str | None = None)
```

Deny this call.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="DenyApproval.reason"></a>`reason` | `str \| None` | `None` | Plain text the model reads as the denied call's result and error message. Without it, the model reads "Tool call was rejected during approval." For an approval a `pre_tool_call` hook asked for, it is the reason the hook skips the call. A blank reason is refused: leave it out to deny without one. An agent deployed with an older SDK refuses an answer that sets it, and the approval stays open. |

| Attribute | Type | Description |
| --- | --- | --- |
| `decision` | `Literal['deny']` | Always `"deny"`. |

### `KeepCallbackOpen`

```python
class KeepCallbackOpen()
```

What a callback handler returns to keep the callback open, for someone to answer later.

Return `agents.KeepCallbackOpen()` from `on_approval`, `on_sign_in`, `on_client_tool` or a
client tool's answer: nothing is sent, the callback stays open, and the waiting call returns
[`Blocked`](/studio/agents/reference/turn-records#blocked) on it, unless it was given `after=` a [`Blocked`](/studio/agents/reference/turn-records#blocked) that already lists the callback:
that wait returns only on a later change. Answer it later with `turn.answer`, an approval with
[`AllowApproval`](#allowapproval) or [`DenyApproval`](#denyapproval), a sign-in with [`SignInAnswer`](#signinanswer) and a client tool call with
the tool's result, or answer it from another client.

It is a handler's return only, never an answer: `turn.answer` refuses it. `None` is not
this either: an approval or sign-in handler that returns `None` raises [`agents.SdkError`](/studio/agents/reference/errors#sdkerror), and
a client tool that returns `None` sends the `null` result.

### Sign-ins

#### `SignInRequest`

```python
class SignInRequest(
    *,
    source: Literal['connector', 'mcp'] | UnknownValue,
    id: str,
    name: str,
    mode: Literal['connect', 'reconnect'] | UnknownValue = 'connect',
)
```

One source that a sign-in asks the user to connect.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="SignInRequest.source"></a>`source` | `Literal['connector', 'mcp'] \| UnknownValue` | required | `"connector"` for a Mistral connector, `"mcp"` for an MCP server, or an [`UnknownValue`](/studio/agents/reference/listing-and-client#unknownvalue) for a source added after your SDK version. |
| <a id="SignInRequest.id"></a>`id` | `str` | required | The source's ID, the one [`SignInAnswer`](#signinanswer) takes: a connector's is the name the agent gives it, as in [`agents.connector("linear")`](/studio/agents/reference/connectors-and-mcp#agents-connector). |
| <a id="SignInRequest.name"></a>`name` | `str` | required | The name to show the user: its display name when Mistral has one, else the ID. |
| <a id="SignInRequest.mode"></a>`mode` | `Literal['connect', 'reconnect'] \| UnknownValue` | `'connect'` | `"connect"` for a first sign-in, `"reconnect"` when the source was connected and its access has to be renewed, or an [`UnknownValue`](/studio/agents/reference/listing-and-client#unknownvalue) for a mode added after your SDK version. |

#### `SignInAnswer`

```python
class SignInAnswer(*, connected: Iterable[str] = (), denied: Iterable[str] = ())
```

The answer to an [`OpenSignIn`](/studio/agents/reference/turn-records#opensignin): the IDs of the sources the user connected, and of those they
refused to connect.

Name each source the sign-in asks for in one list: an answer that leaves one out raises
[`SdkError`](/studio/agents/reference/errors#sdkerror) and sends nothing, and the sign-in stays open. The agent checks each source said
to be connected, and is told when one is still not connected.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="SignInAnswer.connected"></a>`connected` | `Iterable[str]` | `()` | The IDs of the sources the user connected. |
| <a id="SignInAnswer.denied"></a>`denied` | `Iterable[str]` | `()` | The IDs of the sources the user refused to connect. |

### Answer results

#### `Answered`

```python
class Answered(
    *,
    session_id: str,
    callback_id: str,
    answer: AllowApproval | DenyApproval | None = None,
)
```

The callback was open when read, and it was answered.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Answered.session_id"></a>`session_id` | `str` | required | The ID of the session. |
| <a id="Answered.callback_id"></a>`callback_id` | `str` | required | The ID of the callback. |
| <a id="Answered.answer"></a>`answer` | `AllowApproval \| DenyApproval \| None` | `None` | The approval answer that counted. It is another client's when that client answered first, so compare it with yours to tell. It is `None` for a client tool call or a sign-in, or when the answer that counted could not be read in time or is of a kind added after your SDK version; read the turn to see the outcome. |

#### `AlreadySettled`

```python
class AlreadySettled(*, session_id: str, callback_id: str)
```

An answer named a callback that is no longer open: it was answered, or it closed. Nothing changed.

Another client may have answered first, the callback's turn ended, or the session ended.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="AlreadySettled.session_id"></a>`session_id` | `str` | required | The ID of the session. |
| <a id="AlreadySettled.callback_id"></a>`callback_id` | `str` | required | The ID of the callback. |

#### `NotFound`

```python
class NotFound(*, session_id: str, callback_id: str)
```

An answer named a callback that the session never opened, and that none of its subagents
has open. Nothing changed.

Once a subagent's callback is no longer open, its root says `NotFound`. The subagent's own
session says [`AlreadySettled`](#alreadysettled).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="NotFound.session_id"></a>`session_id` | `str` | required | The ID of the session. |
| <a id="NotFound.callback_id"></a>`callback_id` | `str` | required | The ID of the callback. |
