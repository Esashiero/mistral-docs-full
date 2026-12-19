# Agent

The [`Agent`](#Agent) and what it is built from: its model settings, subagents, permissions, skills, secrets and redaction.

Guides: [What an agent is](/studio/agents/learn/agent/agent), [Configuring the agent](/studio/agents/learn/agent/configuring-the-agent), [Secrets](/studio/agents/learn/agent/secrets), [Guardrails](/studio/agents/learn/agent/guardrails), [Skills](/studio/agents/learn/agent/skills) and [Subagents](/studio/agents/learn/multiagent/subagents).

| Name | What it is |
| --- | --- |
| [`Agent`](#Agent) | An agent: a model and its instructions, with the tools, sandbox, connectors, MCP servers, skills, hooks and subagents it can use. |
| [`Builtins`](#Builtins) | Built-in features of the agent. |
| [`ProgrammaticToolCallingConfig`](#ProgrammaticToolCallingConfig) | Options of programmatic tool calling. |
| [`SessionAgentCustomization`](#SessionAgentCustomization) | Per-session overrides of an agent's settings: the `agent=` of [`Agent.start_session`](#Agent.start_session). |
| [`Subagent`](#Subagent) | A child agent that its parent starts with the `agents.spawn` tool. |
| [`SubagentPolicy`](#SubagentPolicy) | Limits on the subagents of one session tree: the root session and every subagent below it. |
| [`PermissionMode`](#PermissionMode) | Which tool calls need an approval: `"auto"` runs every call that the agent's `permission_policy` allows (every call without one), `"ask"` opens an approval for each call, and `"deny"` refuses them. |
| [`PermissionPolicy`](#PermissionPolicy) | Ordered permission rules and the fallback for calls that match no rule. |
| [`PermissionRule`](#PermissionRule) | Whether calls of the tools that match `tools` run, ask for an approval or are refused. |
| [`RegistrySkill`](#RegistrySkill) | One skill from your workspace's AI Registry, by ID and optional version. |
| [`AllRegistrySkills`](#AllRegistrySkills) | Every skill of your workspace's AI Registry, as of the root session's start. |
| [`agents.all_registry_skills`](#agents.all_registry_skills) | Give the agent every skill of your workspace's AI Registry. |
| [`SandboxWorkspaceSkills`](#SandboxWorkspaceSkills) | Serve the skills already in the sandbox, such as those of a repository a sandbox hook cloned. |
| [`LocalSkillBundle`](#LocalSkillBundle) | A skill that the agent carries with it: the files of a skill folder on your machine. |
| [`LocalSkillFile`](#LocalSkillFile) | One file of a [`LocalSkillBundle`](#LocalSkillBundle). |
| [`MistralSecret`](#MistralSecret) | A secret of the Mistral Secret Manager. |
| [`redaction.Redaction`](#redaction.Redaction) | What [`Agent(redaction=...)`](#Agent) takes: one [`RedactionPolicy`](#redaction.RedactionPolicy) or a list of them, applied in order. |
| [`redaction.RedactionPolicy`](#redaction.RedactionPolicy) | One way the agent's traces mask secrets and personal data: a redaction policy or a `(key, value)` function. |
| [`redaction.RegexRedactionPolicy`](#redaction.RegexRedactionPolicy) | Replaces the matches of patterns, such as API keys, email addresses and card numbers, with `[REDACTED]` in the agent's traces. |
| [`redaction.AttributeRedactionPolicy`](#redaction.AttributeRedactionPolicy) | Redacts the values of sensitive trace fields whole, such as messages and tool arguments, and replaces tokens in the values it keeps. |
| [`redaction.CallbackRedactionPolicy`](#redaction.CallbackRedactionPolicy) | Redacts with your function: it gets each field's key and value and returns the value to keep, or `None` to drop the field. |
| [`redaction.AttributeMaskCallback`](#redaction.AttributeMaskCallback) | A redaction function: it gets a field's key and value and returns the value to keep, or `None` to drop the field. |

## `Agent`

```python
class Agent(
    *,
    model: str,
    instructions: str | None = None,
    provider: str = 'mistral',
    name: str = 'default_agent',
    max_iterations: int | None = None,
    first_output_timeout_seconds: float | None = None,
    builtins: Builtins | None = None,
    permission_mode: PermissionMode = 'auto',
    permission_policy: PermissionPolicy | None = None,
    auto_compact_threshold: int | None = None,
    description: str | None = None,
    reasoning_effort: Literal['off', 'none', 'minimal', 'low', 'medium', 'high', 'xhigh', 'max'] | None = None,
    temperature: float | None = None,
    output_type: type[BaseModel] | None = None,
    subagents: Sequence[Subagent] = (),
    subagent_policy: SubagentPolicy | None = None,
    tool_errors: Literal['hide', 'show', 'raise'] = 'hide',
    tools: Sequence[PythonTool[..., Any] | ClientTool[..., Any] | Callable[..., Any]] | None = None,
    environment: Sandbox | None = None,
    connectors: Sequence[Connector | AllConnectors] | None = None,
    mcps: dict[str, RemoteMCP] | None = None,
    skills: Sequence[LocalSkillBundle | RegistrySkill | SandboxWorkspaceSkills | AllRegistrySkills] | None = None,
    hooks: Sequence[Hook] | None = None,
    guardrails: Sequence[Hook] | None = None,
    secrets: Mapping[str, MistralSecret] | None = None,
    redaction: redaction.Redaction | None = None,
)
```

An agent: a model and its instructions, with the tools, sandbox, connectors, MCP servers, skills,
hooks and subagents it can use.

[`Agent.run()`](#Agent.run) runs one turn in a new session, [`Agent.start_session()`](#Agent.start_session) starts a session for many
turns, and [`Agent.session(session_id)`](#Agent.session) binds a handle to a session that exists. [`Agent.load_from()`](#Agent.load_from)
reaches an agent you deployed.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Agent.model"></a>`model` | `str` | required | The model, such as `"mistral-large-4"`. |
| <a id="Agent.instructions"></a>`instructions` | `str \| None` | `None` | Your instructions to the model, added to the agent loop's default system prompt. |
| <a id="Agent.provider"></a>`provider` | `str` | `'mistral'` | The built-in completion provider: `"mistral"`, the default, `"openai"` or `"anthropic"`. It tries a model call up to 5 times when the call fails with a rate limit, a server error such as a 503, or a network error, and waits as long as a `Retry-After` header asks. |
| <a id="Agent.name"></a>`name` | `str` | `'default_agent'` | The agent's name. `agents serve` and `agents deploy` register the agent under it, and your app loads it by it. A name with a dot is reserved for Mistral's own agents. |
| <a id="Agent.max_iterations"></a>`max_iterations` | `int \| None` | `None` | The most steps of the agent loop in one turn. `None` sets no limit. |
| <a id="Agent.first_output_timeout_seconds"></a>`first_output_timeout_seconds` | `float \| None` | `None` | How long one model call waits for its first output. Defaults to 720 seconds. A call stopped this way, or after 300 seconds without output once it started, is retried once. |
| <a id="Agent.builtins"></a>`builtins` | `Builtins \| None` | `None` | The built-in features to turn off, such as subagents or background processes. |
| <a id="Agent.permission_mode"></a>`permission_mode` | `PermissionMode` | `'auto'` | Which tool calls need an approval: `"auto"` runs every call that `permission_policy` allows (every call without one), `"ask"` opens an approval for each call, and `"deny"` refuses them. |
| <a id="Agent.permission_policy"></a>`permission_policy` | `PermissionPolicy \| None` | `None` | Rules that decide per tool, and per argument, whether a call runs, asks or is refused. It needs `permission_mode="auto"`. |
| <a id="Agent.auto_compact_threshold"></a>`auto_compact_threshold` | `int \| None` | `None` | The number of tokens at which the loop summarizes older turns. Defaults to a value set from the model's context window. |
| <a id="Agent.description"></a>`description` | `str \| None` | `None` | What the agent does, in a sentence. A deployed agent shows it, and its traces record it. |
| <a id="Agent.reasoning_effort"></a>`reasoning_effort` | `Literal['off', 'none', 'minimal', 'low', 'medium', 'high', 'xhigh', 'max'] \| None` | `None` | How much the model reasons, from `"off"` to `"max"`. Defaults to the model's own. |
| <a id="Agent.temperature"></a>`temperature` | `float \| None` | `None` | The sampling temperature, from `0` to `2`. Defaults to the model's own. |
| <a id="Agent.output_type"></a>`output_type` | `type[BaseModel] \| None` | `None` | A Pydantic model that the final answer of every turn must match. |
| <a id="Agent.subagents"></a>`subagents` | `Sequence[Subagent]` | `()` | The child agents that the agent can start, each an [`agents.Subagent`](#Subagent). |
| <a id="Agent.subagent_policy"></a>`subagent_policy` | `SubagentPolicy \| None` | `None` | Limits on the subagents of a session tree: how many turns run at once and how deep the tree goes. |
| <a id="Agent.tool_errors"></a>`tool_errors` | `Literal['hide', 'show', 'raise']` | `'hide'` | What the model reads when a tool raises an unexpected error: `"hide"`, the default, a generic message, `"show"` the exception's type and message, and `"raise"` fails the turn; for a client tool, with `"raise"`, the exception raises in your program instead, and the call stays open. |
| <a id="Agent.tools"></a>`tools` | `Sequence[PythonTool[..., Any] \| ClientTool[..., Any] \| Callable[..., Any]] \| None` | `None` | Your functions, each a plain or `@agents.tool` function, and client tools. |
| <a id="Agent.environment"></a>`environment` | `Sandbox \| None` | `None` | The sandbox where the agent runs shell commands and edits files. Defaults to [`NoSandbox()`](/studio/agents/reference/sandboxes#NoSandbox): no shell and no files. |
| <a id="Agent.connectors"></a>`connectors` | `Sequence[Connector \| AllConnectors] \| None` | `None` | The connectors your workspace set up in Studio, each with [`agents.connector(name)`](/studio/agents/reference/connectors-and-mcp#agents.connector). |
| <a id="Agent.mcps"></a>`mcps` | `dict[str, RemoteMCP] \| None` | `None` | MCP servers that are not Studio connectors, by name. |
| <a id="Agent.skills"></a>`skills` | `Sequence[LocalSkillBundle \| RegistrySkill \| SandboxWorkspaceSkills \| AllRegistrySkills] \| None` | `None` | Instructions that the agent loads only when it needs them. |
| <a id="Agent.hooks"></a>`hooks` | `Sequence[Hook] \| None` | `None` | Code that runs before a turn, around model and tool calls, or after the answer. |
| <a id="Agent.guardrails"></a>`guardrails` | `Sequence[Hook] \| None` | `None` | Hooks for safety checks, which run before `hooks` at every hook point. |
| <a id="Agent.secrets"></a>`secrets` | `Mapping[str, MistralSecret] \| None` | `None` | The credentials that the agent reads, by name, each with where its value comes from. |
| <a id="Agent.redaction"></a>`redaction` | `redaction.Redaction \| None` | `None` | How the agent's traces mask secrets and personal data: a redaction policy, a `(key, value)` function, or a list of them, applied in order. `[]` turns redaction off. |

### `Agent.run`

```python
async def run(
    content: str | Sequence[TextContentBlock | ImageContentBlock | Mapping[str, Any]],
    *,
    output_type: type[BaseModel] | None = None,
    on_approval: ApprovalHandler | None = None,
    on_sign_in: Callable[[OpenSignIn], SignInAnswer | Awaitable[SignInAnswer]] | None = None,
    on_client_tool: Callable[[ClientToolCall], Any] | ClientToolAnswers | None = None,
    on_event: Callable[[Event], Awaitable[None] | None] | None = None,
    idempotency_key: str | None = None,
    timeout: float | None = None,
) -> TurnState[Any] | Busy
```

Start a session, run one turn in it, and return the turn's record.

The record is a value, never raised: [`Completed`](/studio/agents/reference/turn-records#Completed), [`Blocked`](/studio/agents/reference/turn-records#Blocked), [`Interrupted`](/studio/agents/reference/turn-records#Interrupted), [`Failed`](/studio/agents/reference/turn-records#Failed),
[`Running`](/studio/agents/reference/turn-records#Running), or [`UnknownOutcome`](/studio/agents/reference/turn-records#UnknownOutcome) for an outcome added after your SDK version. With `output_type=T`, it is
a `TurnState[T]`. Its `session_id` and `turn_id` reach the session and the turn again, as in
`agent.session(state.session_id)`.

On a deployed agent, `output_type` only parses the answer, and the model gets the deployed
agent's format. `output` is [`InvalidOutput`](/studio/agents/reference/turn-records#InvalidOutput) when the answer does not validate, and `None`
when the turn ended early.

A callback with no handler for it, or one whose handler returns [`KeepCallbackOpen()`](/studio/agents/reference/approvals#KeepCallbackOpen), makes
the run return [`Blocked`](/studio/agents/reference/turn-records#Blocked). Answer it with
`agent.session(state.session_id).turn(state.turn_id).answer(cb.id, ...)`. An approval or
sign-in handler that raises makes the run raise its error. An approval handler that returns
anything else, `None` included, raises [`SdkError`](/studio/agents/reference/errors#SdkError). A sign-in handler that returns `None`,
[`KeepCallbackOpen()`](/studio/agents/reference/approvals#KeepCallbackOpen), or an answer that leaves a source out raises [`SdkError`](/studio/agents/reference/errors#SdkError). A client
tool answer that cannot be sent raises [`ClientToolAnswerError`](/studio/agents/reference/errors#ClientToolAnswerError). In each case the callback
stays open and the turn keeps running. A client tool answer or `on_client_tool` handler
that raises follows the agent's `tool_errors`: by default the model reads that the call
failed and the run goes on. With `"raise"`, the run raises the error and the call stays
open: the turn stays blocked on it, and the session takes no new turn, until the callback
times out (one hour by default).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Agent.run.content"></a>`content` | `str \| Sequence[TextContentBlock \| ImageContentBlock \| Mapping[str, Any]]` | required | The user's message: a string, or a list of content blocks. |
| <a id="Agent.run.output_type"></a>`output_type` | `type[BaseModel] \| None` | `None` | A Pydantic model that this run's answer must match, instead of the agent's own `output_type`; [`Completed.output`](/studio/agents/reference/turn-records#Completed) is validated against it. |
| <a id="Agent.run.on_approval"></a>`on_approval` | `ApprovalHandler \| None` | `None` | A plain or async function that answers each approval of the session and its subagents with [`AllowApproval`](/studio/agents/reference/approvals#AllowApproval) or [`DenyApproval`](/studio/agents/reference/approvals#DenyApproval). |
| <a id="Agent.run.on_sign_in"></a>`on_sign_in` | `Callable[[OpenSignIn], SignInAnswer \| Awaitable[SignInAnswer]] \| None` | `None` | A function that answers each connector sign-in of the session and its subagents with a [`SignInAnswer`](/studio/agents/reference/approvals#SignInAnswer). |
| <a id="Agent.run.on_client_tool"></a>`on_client_tool` | `Callable[[ClientToolCall], Any] \| ClientToolAnswers \| None` | `None` | A function that answers each client tool call of the session and its subagents, or an [`agents.ClientToolAnswers`](/studio/agents/reference/tools#ClientToolAnswers). |
| <a id="Agent.run.on_event"></a>`on_event` | `Callable[[Event], Awaitable[None] \| None] \| None` | `None` | A function that gets each event of the turn as it comes. When the turn has ended, the last event is [`TurnEnded`](/studio/agents/reference/events-and-entries#TurnEnded). |
| <a id="Agent.run.idempotency_key"></a>`idempotency_key` | `str \| None` | `None` | A key of 1 to 256 characters that makes the run safe to retry: a second run with the same key returns the same turn's record, even once the turn has ended. The same key with another message or other agent settings raises [`SessionIdempotencyConflictError`](/studio/agents/reference/errors#SessionIdempotencyConflictError). Generate it once per request, for example as a UUID. A run with a key can return [`Busy`](/studio/agents/reference/turn-records#Busy) while another turn runs. |
| <a id="Agent.run.timeout"></a>`timeout` | `float \| None` | `None` | How long the run waits for the turn, in seconds. An `on_approval` or `on_sign_in` handler's time counts; your client-tool code does not. Then the run returns [`Running`](/studio/agents/reference/turn-records#Running) or [`Blocked`](/studio/agents/reference/turn-records#Blocked), and the turn keeps running. `None` waits until the turn ends or waits on you. |

### `Agent.override`

```python
def override(*, model: testing.ScriptedModel) -> Self
```

Return a copy of this agent that sends its model calls to `model`. This agent is unchanged.

Call it on a local agent: on a deployed agent, it raises [`SdkError`](/studio/agents/reference/errors#SdkError).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Agent.override.model"></a>`model` | `testing.ScriptedModel` | required | The scripted model that answers the copy's model calls, in tests. |

### `Agent.start_session`

```python
async def start_session(
    *,
    history: Sequence[HistoryImportEntry] | None = None,
    session_inputs: Mapping[str, SessionInput] | None = None,
    agent: SessionAgentCustomization | Mapping[str, object] | None = None,
    idempotency_key: str | None = None,
    on_approval: ApprovalHandler | None = None,
    on_sign_in: Callable[[OpenSignIn], SignInAnswer | Awaitable[SignInAnswer]] | None = None,
    on_client_tool: Callable[[ClientToolCall], Any] | ClientToolAnswers | None = None,
) -> Session
```

Start a session and return its handle.

A local session runs in this process until its event loop shuts down, and its handle binds
again only inside that event loop. A session of a deployed agent is kept by Mistral, and its
handle binds again from any process.

A second call with the same `idempotency_key` and the same options returns the same
session, even once it is running a turn or has ended. The same key with other
`session_inputs` or `agent`, or from an agent with other settings such as
`permission_mode`, raises [`agents.SessionIdempotencyConflictError`](/studio/agents/reference/errors#SessionIdempotencyConflictError); another `history` is
not checked, and returns the first session. Generate the key once per request, for example
as a UUID, and reuse it only on that request's retries.

The handlers stay in this process: they are not part of the start, so the same
`idempotency_key` takes other ones. An answer to a stub that is not a tool of this agent, of
its guardrails and hooks, or of its subagents raises [`SdkError`](/studio/agents/reference/errors#SdkError) before the start.

The handle keeps this agent's `output_type`: `session.run()`, `turn.get()` and
`turn.result()` parse a [`Completed`](/studio/agents/reference/turn-records#Completed) output with it when given none.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Agent.start_session.history"></a>`history` | `Sequence[HistoryImportEntry] \| None` | `None` | Existing entries that seed the conversation. Only a local session takes it. |
| <a id="Agent.start_session.session_inputs"></a>`session_inputs` | `Mapping[str, SessionInput] \| None` | `None` | The session inputs, keyed by each value's `input_id`. They are fixed for the session's lifetime and delivered only to the tools, hooks and sandbox hooks that declare them with [`agents.Depends()`](/studio/agents/reference/session-and-turn#Depends). |
| <a id="Agent.start_session.agent"></a>`agent` | `SessionAgentCustomization \| Mapping[str, object] \| None` | `None` | Changes to this agent for this session only, as an [`agents.SessionAgentCustomization`](#SessionAgentCustomization) or the same keys as a dict: `additional_instructions` append to its instructions, and `model` and `reasoning_effort` override its completion defaults. A deployment keeps its saved agent unchanged. Permissions are not customized per session: set `permission_mode=` or `permission_policy=` on the agent. |
| <a id="Agent.start_session.idempotency_key"></a>`idempotency_key` | `str \| None` | `None` | A key of 1 to 256 characters that makes the start safe to retry. |
| <a id="Agent.start_session.on_approval"></a>`on_approval` | `ApprovalHandler \| None` | `None` | Answers approvals while a call waits on the handle (see [`Session`](/studio/agents/reference/session-and-turn#Session)). |
| <a id="Agent.start_session.on_sign_in"></a>`on_sign_in` | `Callable[[OpenSignIn], SignInAnswer \| Awaitable[SignInAnswer]] \| None` | `None` | Answers sign-ins while a call waits on the handle, as on `run`. |
| <a id="Agent.start_session.on_client_tool"></a>`on_client_tool` | `Callable[[ClientToolCall], Any] \| ClientToolAnswers \| None` | `None` | Answers client tool calls while a call waits on the handle, as on `run`. |

### `Agent.session`

```python
def session(
    session_id: str,
    *,
    on_approval: ApprovalHandler | None = None,
    on_sign_in: Callable[[OpenSignIn], SignInAnswer | Awaitable[SignInAnswer]] | None = None,
    on_client_tool: Callable[[ClientToolCall], Any] | ClientToolAnswers | None = None,
) -> Session
```

Return the handle of one of this agent's sessions by its ID. Sends no request.

For a deployed agent, an ID that is not a UUID raises [`SdkError`](/studio/agents/reference/errors#SdkError) at once. An unknown ID
binds too: the first request through the handle raises [`SessionNotFoundError`](/studio/agents/reference/errors#SessionNotFoundError). The handle
keeps this agent's `output_type`, as `start_session()`'s does. An answer to a stub that
is not a tool of this agent, of its guardrails and hooks, or of its subagents raises
[`SdkError`](/studio/agents/reference/errors#SdkError) here.

In an `async with agents.local_runtime(journal_factory=...)` block, a local session that
an earlier process saved there reopens on the handle's first request, and keeps running in
this process until the block exits. It must be a session of this agent: one with other
tools, hooks, MCP servers, connectors or sandbox raises [`SessionConfigMismatchError`](/studio/agents/reference/errors#SessionConfigMismatchError),
and one that another process holds open raises [`SessionInUseError`](/studio/agents/reference/errors#SessionInUseError).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Agent.session.session_id"></a>`session_id` | `str` | required | The ID of the session. |
| <a id="Agent.session.on_approval"></a>`on_approval` | `ApprovalHandler \| None` | `None` | Answers approvals while a call waits on the handle (see [`Session`](/studio/agents/reference/session-and-turn#Session)). |
| <a id="Agent.session.on_sign_in"></a>`on_sign_in` | `Callable[[OpenSignIn], SignInAnswer \| Awaitable[SignInAnswer]] \| None` | `None` | Answers sign-ins while a call waits on the handle, as on `run`. |
| <a id="Agent.session.on_client_tool"></a>`on_client_tool` | `Callable[[ClientToolCall], Any] \| ClientToolAnswers \| None` | `None` | Answers client tool calls while a call waits on the handle, as on `run`. |

### `Agent.load_from`

```python
@classmethod
def load_from(
    *,
    agent_name: str | None = None,
    agent_id: str | None = None,
    server_url: str | None = None,
    api_key: str | None = None,
    client: Client | None = None,
) -> Agent
```

Build a lazy handle to a deployed agent, by its name or its ID.

Pass exactly one of `agent_name` or `agent_id`, of an agent deployed with Studio,
self-hosted or Mistral-managed. To continue a session, bind a handle to it with `.session(session_id)`.

Without `client`, `server_url` and `api_key` build one with no shared connection pool:
each session then opens its own, which closes with the session and serves the event loop
that opened it. Pass either `client` or them, not both.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Agent.load_from.agent_name"></a>`agent_name` | `str \| None` | `None` | The name the agent was deployed under. |
| <a id="Agent.load_from.agent_id"></a>`agent_id` | `str \| None` | `None` | The ID of the deployed agent, a UUID. |
| <a id="Agent.load_from.server_url"></a>`server_url` | `str \| None` | `None` | The Mistral API root, as [`agents.Client`](/studio/agents/reference/listing-and-client#Client) takes it. |
| <a id="Agent.load_from.api_key"></a>`api_key` | `str \| None` | `None` | The API key, as [`agents.Client`](/studio/agents/reference/listing-and-client#Client) takes it. |
| <a id="Agent.load_from.client"></a>`client` | `Client \| None` | `None` | The client that the agent and its sessions send their requests through. |

## `Builtins`

```python
class Builtins(
    *,
    skills: bool = True,
    subagents: bool = True,
    programmatic_tool_calling: bool | ProgrammaticToolCallingConfig = True,
    background_processes: bool | None = None,
)
```

Built-in features of the agent. Everything is on by default; set a field to False to opt out.

File and shell tools are not here: they come from the sandbox `access` level.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Builtins.skills"></a>`skills` | `bool` | `True` | The `skill` tool, offered while the agent has at least one skill. An agent with it off cannot declare skills. |
| <a id="Builtins.subagents"></a>`subagents` | `bool` | `True` | Starting subagents. Needs programmatic tool calling. An agent with it off cannot declare subagents. |
| <a id="Builtins.programmatic_tool_calling"></a>`programmatic_tool_calling` | `bool \| ProgrammaticToolCallingConfig` | `True` | `run_typescript`, `search_tool_functions` and your tools as typed functions. |
| <a id="Builtins.background_processes"></a>`background_processes` | `bool \| None` | `None` | Long-running processes, called from programs. Need `full` sandbox access and programmatic tool calling. `None` turns them on when the sandbox supports them. |

### `Builtins.none`

```python
@classmethod
def none() -> Self
```

No built-in features. With the default [`NoSandbox`](/studio/agents/reference/sandboxes#NoSandbox), the model sees only your tools.

A sandbox still gives the file and shell tools its `access` level allows.

## `ProgrammaticToolCallingConfig`

```python
class ProgrammaticToolCallingConfig(*, sleep: bool = True)
```

Options of programmatic tool calling. Passing them turns the feature on.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="ProgrammaticToolCallingConfig.sleep"></a>`sleep` | `bool` | `True` | Let programs wait with `tools.self.sleep`. |

## Per-session customization

### `SessionAgentCustomization`

```python
class SessionAgentCustomization(
    *,
    additional_instructions: str = '',
    model: str | None = None,
    reasoning_effort: Literal['off', 'none', 'minimal', 'low', 'medium', 'high', 'xhigh', 'max'] | None = None,
)
```

Per-session overrides of an agent's settings: the `agent=` of [`Agent.start_session`](#Agent.start_session).

`additional_instructions` append to the agent's instructions; `model` and `reasoning_effort`
override its completion defaults. A field left out keeps the agent's value; `None` for `model` or
`reasoning_effort` and unknown keys raise a validation error. `agent=` also takes the same keys as a
dict.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="SessionAgentCustomization.additional_instructions"></a>`additional_instructions` | `str` | `''` | Text added after the agent's instructions, separated by a blank line. At most 8,000 characters. The default, `""`, adds nothing. |
| <a id="SessionAgentCustomization.model"></a>`model` | `str \| None` | `None` | A model name for this session. Leave it out to keep the agent's model; `None` raises. |
| <a id="SessionAgentCustomization.reasoning_effort"></a>`reasoning_effort` | `Literal['off', 'none', 'minimal', 'low', 'medium', 'high', 'xhigh', 'max'] \| None` | `None` | How much the model reasons in this session. Leave it out to keep the agent's setting; `None` raises. |

## Subagents

### `Subagent`

```python
class Subagent(
    *,
    name: str,
    description: str,
    instructions: str,
    model: str | None = None,
    provider: str | None = None,
    reasoning_effort: Literal['off', 'none', 'minimal', 'low', 'medium', 'high', 'xhigh', 'max'] | None = None,
    temperature: float | None = None,
    max_iterations: int | None = None,
    first_output_timeout_seconds: float | None = None,
    auto_compact_threshold: int | None = None,
    tools: Sequence[PythonTool[..., Any] | ClientTool[..., Any] | Callable[..., Any]] | None = None,
    hooks: Sequence[Hook] | None = None,
    mcps: Mapping[str, RemoteMCP] | None = None,
    connectors: Sequence[Connector | AllConnectors] | None = None,
    skills: Sequence[LocalSkillBundle | RegistrySkill] | None = None,
    subagents: Sequence[Subagent] | None = None,
    builtins: Builtins | None = None,
    sandbox_access: Literal['none', 'files', 'full'] | None = None,
)
```

A child agent that its parent starts with the `agents.spawn` tool.

A subagent runs in its own session, below its parent's, as the user who started the root
session. It uses the parent's value for every field you leave as `None`. A field you set
replaces the parent's value, and an empty list gives the subagent none: nothing is merged.

`model`, `reasoning_effort` and `temperature` follow the same rules as on
[`agents.Agent`](#Agent). `provider` needs `model` too. The parent's `output_type` never reaches
a subagent: its result is its final answer.

A subagent always runs under the root agent's permission policy and mode. To make it stricter,
give it fewer tools.

A subagent can have tools and hooks that its parent does not have. Their functions run where
the parent's run. Tool names are shared by the whole tree, so two different
functions cannot have the same name anywhere in it.

Connectors: `connectors=[]` gives the subagent none. A list takes the same items as
[`Agent(connectors=...)`](#Agent): [`agents.connector(...)`](/studio/agents/reference/connectors-and-mcp#agents.connector) gives it exactly those connectors, and
[`agents.all_connectors(...)`](/studio/agents/reference/connectors-and-mcp#agents.all_connectors) gives it every connector the user can use.

`builtins` is the one field that merges: each field you set in [`agents.Builtins(...)`](#Builtins)
replaces the parent's value, and each field you leave out keeps it. For example,
[`agents.Builtins(skills=False)`](#Builtins) turns off only skills. Turning off `programmatic_tool_calling`
also needs `subagents=False`. A subagent that sets its own skills or subagents needs that
built-in on. `sandbox_access` sets the subagent's access to the sandbox the whole tree shares;
a tree with no sandbox takes only `"none"`.

`skills` takes local bundles and registry skills. On a sandbox that holds files, a subagent's
own skills are written into it when the subagent starts. [`agents.all_registry_skills()`](#agents.all_registry_skills) is for the
root agent only: a subagent that leaves `skills` unset uses the root's skills.

To add a tool to the parent's, pass the parent's list and the child's extended list:

```python
BASE = [lookup, search]
agent = agents.Agent(
    model="mistral-large-4",
    tools=BASE,
    subagents=[
        agents.Subagent(
            name="deployer",
            description="Deploys a reviewed build.",
            instructions="Deploy only what you are asked to deploy.",
            tools=[*BASE, deploy],
        )
    ],
)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Subagent.name"></a>`name` | `str` | required | The child's name, which the parent passes to `agents.spawn`. |
| <a id="Subagent.description"></a>`description` | `str` | required | What the child does, which the parent reads to choose it. |
| <a id="Subagent.instructions"></a>`instructions` | `str` | required | The child's instructions, added to the agent loop's default system prompt. |
| <a id="Subagent.model"></a>`model` | `str \| None` | `None` | The model. `None` inherits the parent's. |
| <a id="Subagent.provider"></a>`provider` | `str \| None` | `None` | The built-in completion provider, with `model`. `None` inherits the parent's. |
| <a id="Subagent.reasoning_effort"></a>`reasoning_effort` | `Literal['off', 'none', 'minimal', 'low', 'medium', 'high', 'xhigh', 'max'] \| None` | `None` | How much the model reasons. `None` inherits the parent's. |
| <a id="Subagent.temperature"></a>`temperature` | `float \| None` | `None` | The sampling temperature. `None` inherits the parent's. |
| <a id="Subagent.max_iterations"></a>`max_iterations` | `int \| None` | `None` | The most steps of the agent loop in one turn. `None` inherits the parent's. |
| <a id="Subagent.first_output_timeout_seconds"></a>`first_output_timeout_seconds` | `float \| None` | `None` | How long one model call waits for its first output. `None` inherits the parent's. |
| <a id="Subagent.auto_compact_threshold"></a>`auto_compact_threshold` | `int \| None` | `None` | The number of tokens at which the loop summarizes older turns. `None` inherits the parent's. |
| <a id="Subagent.tools"></a>`tools` | `Sequence[PythonTool[..., Any] \| ClientTool[..., Any] \| Callable[..., Any]] \| None` | `None` | The child's tools. `None` inherits the parent's; `[]` gives it none. |
| <a id="Subagent.hooks"></a>`hooks` | `Sequence[Hook] \| None` | `None` | The child's hooks. `None` inherits the parent's; `[]` gives it none. |
| <a id="Subagent.mcps"></a>`mcps` | `Mapping[str, RemoteMCP] \| None` | `None` | The child's MCP servers, by name. `None` inherits the parent's; `{}` gives it none. |
| <a id="Subagent.connectors"></a>`connectors` | `Sequence[Connector \| AllConnectors] \| None` | `None` | The child's connectors. `None` inherits the parent's; `[]` gives it none. |
| <a id="Subagent.skills"></a>`skills` | `Sequence[LocalSkillBundle \| RegistrySkill] \| None` | `None` | The child's skills. `None` inherits the parent's; `[]` gives it none. |
| <a id="Subagent.subagents"></a>`subagents` | `Sequence[Subagent] \| None` | `None` | The child's own subagents. `None` inherits the parent's; `[]` gives it none. |
| <a id="Subagent.builtins"></a>`builtins` | `Builtins \| None` | `None` | The built-in features to change: each field set replaces the parent's. `None` inherits them all. |
| <a id="Subagent.sandbox_access"></a>`sandbox_access` | `Literal['none', 'files', 'full'] \| None` | `None` | The child's access to the tree's sandbox. `None` inherits the parent's. |

### `SubagentPolicy`

```python
class SubagentPolicy(
    *,
    concurrent_child_turn_limit: int = 10,
    max_depth: int = 2,
    idle_message_starts: Literal['direct_children', 'none'] = 'direct_children',
)
```

Limits on the subagents of one session tree: the root session and every subagent below it.

Pass it as [`Agent(subagent_policy=...)`](#Agent). The root agent's policy applies to every subagent
below it, and a subagent cannot raise it. An agent that has subagents and no policy gets the
defaults below.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="SubagentPolicy.concurrent_child_turn_limit"></a>`concurrent_child_turn_limit` | `int` | `10` | How many subagent turns can run at once across the whole tree. |
| <a id="SubagentPolicy.max_depth"></a>`max_depth` | `int` | `2` | How many levels of subagents the tree can have below the root agent. A subagent on the last level cannot start subagents: with `1`, subagents cannot start their own. |
| <a id="SubagentPolicy.idle_message_starts"></a>`idle_message_starts` | `Literal['direct_children', 'none']` | `'direct_children'` | Whether a message from a parent starts a turn in its idle subagent. `"direct_children"`, the default, starts one. With `"none"`, the subagent reads the message only when its next turn starts. |

## Permissions

### `PermissionMode`

```python
PermissionMode = Literal['auto', 'ask', 'deny']
```

Which tool calls need an approval: `"auto"` runs every call that the agent's `permission_policy`
allows (every call without one), `"ask"` opens an approval for each call, and `"deny"` refuses them.

### `PermissionPolicy`

```python
class PermissionPolicy(
    *,
    default: Literal['allow', 'deny', 'ask'],
    rules: tuple[PermissionRule, ...] = (),
)
```

Ordered permission rules and the fallback for calls that match no rule.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="PermissionPolicy.default"></a>`default` | `Literal['allow', 'deny', 'ask']` | required | `"allow"`, `"ask"` or `"deny"`: the decision for a call that matches no rule. |
| <a id="PermissionPolicy.rules"></a>`rules` | `tuple[PermissionRule, ...]` | `()` | The rules, in order: the first whose `tools` match the call applies. |

### `PermissionRule`

```python
class PermissionRule(
    *,
    tools: tuple[str, ...],
    decision: Literal['allow', 'deny', 'ask'],
    allowlist: tuple[str, ...] = (),
    denylist: tuple[str, ...] = (),
    sensitive: tuple[str, ...] = (),
)
```

Whether calls of the tools that match `tools` run, ask for an approval or are refused.

A policy applies the first rule whose `tools` match the call's stable tool ID, such as
`client.deploy_service`, not the name the model sees; a call that matches no rule gets the
policy's `default`. In the rule that applies:

1. A `denylist` pattern matches: deny.
2. A `sensitive` pattern matches: ask.
3. `allowlist` is not empty: allow if a pattern matches, otherwise ask.
4. Otherwise: the rule's `decision`.

Patterns are case-sensitive globs that match the whole text. Argument patterns match the call's
arguments as JSON with sorted keys, with or without a space after `:` and `,`, such as
`'*"environment": "production"*'`. A `tools` pattern with no namespace and no wildcard, such
as `deploy_service`, matches no tool, so it raises `ValueError`.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="PermissionRule.tools"></a>`tools` | `tuple[str, ...]` | required | Glob patterns of the stable tool IDs, such as `client.deploy_service`, that select the rule. |
| <a id="PermissionRule.decision"></a>`decision` | `Literal['allow', 'deny', 'ask']` | required | `"allow"`, `"ask"` or `"deny"`: the decision when no argument pattern decides. |
| <a id="PermissionRule.allowlist"></a>`allowlist` | `tuple[str, ...]` | `()` | Argument patterns that run without approval, unless `denylist` or `sensitive` matches; when not empty, other calls ask. |
| <a id="PermissionRule.denylist"></a>`denylist` | `tuple[str, ...]` | `()` | Argument patterns that cannot run. |
| <a id="PermissionRule.sensitive"></a>`sensitive` | `tuple[str, ...]` | `()` | Argument patterns that ask for approval. |

## Skills

### `RegistrySkill`

```python
class RegistrySkill(*, id: UUID, version: int | None = None)
```

One skill from your workspace's AI Registry, by ID and optional version.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="RegistrySkill.id"></a>`id` | `UUID` | required | The skill's ID in the AI Registry. |
| <a id="RegistrySkill.version"></a>`version` | `int \| None` | `None` | The exact version to use. A skill available to the agent as sandbox files needs it, so every session gets the same files, wherever the agent runs. |

### `AllRegistrySkills`

```python
class AllRegistrySkills()
```

Every skill of your workspace's AI Registry, as of the root session's start.

[`agents.all_registry_skills()`](#agents.all_registry_skills) returns it.

### `agents.all_registry_skills`

```python
def agents.all_registry_skills() -> AllRegistrySkills
```

Give the agent every skill of your workspace's AI Registry.

A deployed agent gets the skills that the user who starts the session can use. A local
session uses your Mistral API key. The versions are fixed when the session starts, and each
skill downloads the first time the agent uses it. A [`RegistrySkill`](#RegistrySkill) in the same list keeps
its own version.

### `SandboxWorkspaceSkills`

```python
class SandboxWorkspaceSkills(
    *,
    root: str | None = None,
    dirs: tuple[str, ...] = ('.agents/skills', '.vibe/skills'),
)
```

Serve the skills already in the sandbox, such as those of a repository a sandbox hook cloned.

The SDK looks for them once, after the sandbox hooks ran and before the first turn. A skill is
a folder with a `SKILL.md` under one of `dirs`, in `root` or in a repository directly
below it.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="SandboxWorkspaceSkills.root"></a>`root` | `str \| None` | `None` | Absolute sandbox path to look in. `None` is the sandbox workspace. |
| <a id="SandboxWorkspaceSkills.dirs"></a>`dirs` | `tuple[str, ...]` | `('.agents/skills', '.vibe/skills')` | Skill folders relative to `root` and to each repository directly below it. |

### `LocalSkillBundle`

```python
class LocalSkillBundle(*, files: list[LocalSkillFile] = [])
```

A skill that the agent carries with it: the files of a skill folder on your machine.

Build one with [`LocalSkillBundle.from_directory(path)`](#LocalSkillBundle.from_directory).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="LocalSkillBundle.files"></a>`files` | `list[LocalSkillFile]` | `[]` | The skill's files, its `SKILL.md` among them. |

#### `LocalSkillBundle.from_directory`

```python
@classmethod
def from_directory(path: str | Path) -> Self
```

Bundle a skill directory: its SKILL.md and every asset beside it.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="LocalSkillBundle.from_directory.path"></a>`path` | `str \| Path` | required | The skill folder, which holds a `SKILL.md`. |

### `LocalSkillFile`

```python
class LocalSkillFile(*, path: str, content_base64: str, executable: bool = False)
```

One file of a [`LocalSkillBundle`](#LocalSkillBundle).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="LocalSkillFile.path"></a>`path` | `str` | required | The file's path in the skill folder, such as `SKILL.md` or `scripts/run.sh`. |
| <a id="LocalSkillFile.content_base64"></a>`content_base64` | `str` | required | The file's bytes, base64-encoded. |
| <a id="LocalSkillFile.executable"></a>`executable` | `bool` | `False` | Whether the file is written executable, as a script is. |

## Secrets

### `MistralSecret`

```python
class MistralSecret(*, ref: str | None = None, worker_env: bool = False)
```

A secret of the Mistral Secret Manager.

Build it with [`MistralSecret.workspace(NAME)`](#MistralSecret.workspace), or leave the reference out with
`MistralSecret()` and bind it at deploy time with
`agents deploy --secret-binding NAME=secret:workspace:...`, which also overrides a reference.
`worker_env=True` also sets the secret as an environment variable where your Python tools
run, so they can read it; without it, the secret reaches only the destinations that name it.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="MistralSecret.ref"></a>`ref` | `str \| None` | `None` | The secret's reference, such as `"secret:workspace:NAME"`. `None` leaves it to `agents deploy --secret-binding`. |
| <a id="MistralSecret.worker_env"></a>`worker_env` | `bool` | `False` | Whether the secret is also an environment variable where your Python tools run. |

| Attribute | Type | Description |
| --- | --- | --- |
| `kind` | `Literal['mistral']` | Always `"mistral"`: the Mistral Secret Manager. |

#### `MistralSecret.workspace`

```python
@classmethod
def workspace(name: str, *, worker_env: bool = False) -> Self
```

The workspace secret `name` of the Secret Manager.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="MistralSecret.workspace.name"></a>`name` | `str` | required | The secret's name in the workspace. |
| <a id="MistralSecret.workspace.worker_env"></a>`worker_env` | `bool` | `False` | Whether the secret is also an environment variable where your Python tools run. |

## Redaction

### `redaction.Redaction`

```python
type Redaction = (
    redaction.RedactionPolicy
    | list[redaction.RedactionPolicy]
    | tuple[redaction.RedactionPolicy, ...]
)
```

What [`Agent(redaction=...)`](#Agent) takes: one [`RedactionPolicy`](#redaction.RedactionPolicy) or a list of them, applied in order.
`[]` turns redaction off.

### `redaction.RedactionPolicy`

```python
type RedactionPolicy = (
    OperationDataTransformer
    | Callable[[str, OperationDataValue], OperationDataValue | None]
)
```

One way the agent's traces mask secrets and personal data: a redaction policy or a
`(key, value)` function.

`OperationDataTransformer` is what a redaction policy is, such as [`RegexRedactionPolicy`](#redaction.RegexRedactionPolicy): an
object whose `transform` method returns the value to record, or `None` to drop it.
`OperationDataValue` is a trace field's value: a string, a number, a boolean, bytes, `None`,
or a list or a mapping of these.

### `redaction.RegexRedactionPolicy`

```python
class RegexRedactionPolicy(
    patterns: Sequence[Pattern[str]] = redaction.DEFAULT_PII_SECRET_PATTERNS,
    *,
    safe_keys: frozenset[str] = redaction.DEFAULT_SAFE_ATTRIBUTE_KEYS,
    safe_key_patterns: Sequence[Pattern[str]] = redaction.DEFAULT_TOKEN_PATTERNS,
    redacted_value: str = '[REDACTED]',
)
```

Replaces the matches of patterns, such as API keys, email addresses and card numbers, with `[REDACTED]` in the agent's traces. The values of safe keys are scanned with `safe_key_patterns` only.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="redaction.RegexRedactionPolicy.patterns"></a>`patterns` | `Sequence[Pattern[str]]` | `redaction.DEFAULT_PII_SECRET_PATTERNS` | The patterns whose matches are redacted. |
| <a id="redaction.RegexRedactionPolicy.safe_keys"></a>`safe_keys` | `frozenset[str]` | `redaction.DEFAULT_SAFE_ATTRIBUTE_KEYS` | Keys whose values are scanned with `safe_key_patterns` instead of `patterns`. |
| <a id="redaction.RegexRedactionPolicy.safe_key_patterns"></a>`safe_key_patterns` | `Sequence[Pattern[str]]` | `redaction.DEFAULT_TOKEN_PATTERNS` | The patterns redacted in the values of safe keys. |
| <a id="redaction.RegexRedactionPolicy.redacted_value"></a>`redacted_value` | `str` | `'[REDACTED]'` | The text that replaces each match. |

### `redaction.AttributeRedactionPolicy`

```python
class AttributeRedactionPolicy(
    *,
    sensitive_keys: frozenset[str] = redaction.DEFAULT_SENSITIVE_ATTRIBUTE_KEYS,
    safe_keys: frozenset[str] = redaction.DEFAULT_SAFE_ATTRIBUTE_KEYS,
    sensitive_fragments: frozenset[str] = redaction.DEFAULT_SENSITIVE_ATTRIBUTE_FRAGMENTS,
    token_patterns: Sequence[Pattern[str]] = redaction.DEFAULT_TOKEN_PATTERNS,
    redact_non_primitive: bool = True,
    redacted_value: str = '[REDACTED]',
)
```

Redacts the values of sensitive trace fields whole, such as messages and tool arguments, and replaces tokens in the values it keeps.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="redaction.AttributeRedactionPolicy.sensitive_keys"></a>`sensitive_keys` | `frozenset[str]` | `redaction.DEFAULT_SENSITIVE_ATTRIBUTE_KEYS` | Keys whose values are redacted whole. |
| <a id="redaction.AttributeRedactionPolicy.safe_keys"></a>`safe_keys` | `frozenset[str]` | `redaction.DEFAULT_SAFE_ATTRIBUTE_KEYS` | Keys whose values are never redacted whole, only scanned with `token_patterns`. |
| <a id="redaction.AttributeRedactionPolicy.sensitive_fragments"></a>`sensitive_fragments` | `frozenset[str]` | `redaction.DEFAULT_SENSITIVE_ATTRIBUTE_FRAGMENTS` | Parts of a key, such as `token`, that make its value redacted whole. |
| <a id="redaction.AttributeRedactionPolicy.token_patterns"></a>`token_patterns` | `Sequence[Pattern[str]]` | `redaction.DEFAULT_TOKEN_PATTERNS` | The patterns redacted inside the values that are kept. |
| <a id="redaction.AttributeRedactionPolicy.redact_non_primitive"></a>`redact_non_primitive` | `bool` | `True` | Whether a value that is not a string, number or boolean is redacted whole, unless its key is a safe key. |
| <a id="redaction.AttributeRedactionPolicy.redacted_value"></a>`redacted_value` | `str` | `'[REDACTED]'` | The text that replaces a redacted value. |

### `redaction.CallbackRedactionPolicy`

```python
class CallbackRedactionPolicy(
    mask_function: redaction.AttributeMaskCallback,
    *,
    recursive: bool = False,
)
```

Redacts with your function: it gets each field's key and value and returns the value to keep, or `None` to drop the field.

With `recursive=True`, the function gets each leaf of a structured value, such as the text of every message, with the field's name as key. Returning `None` then drops that leaf only.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="redaction.CallbackRedactionPolicy.mask_function"></a>`mask_function` | `redaction.AttributeMaskCallback` | required | The function that gets each field's key and value and returns the value to keep, or `None` to drop it. |
| <a id="redaction.CallbackRedactionPolicy.recursive"></a>`recursive` | `bool` | `False` | Whether the function gets each leaf of a structured value, such as the text of each message, rather than the whole field; `None` then drops that leaf only. |

### `redaction.AttributeMaskCallback`

```python
type AttributeMaskCallback = Callable[[str, OperationDataValue], OperationDataValue | None]
```

A redaction function: it gets a field's key and value and returns the value to keep, or `None` to drop the field.

## Redaction defaults

| Name | What it is |
| --- | --- |
| `redaction.CARD_NUMBER_PATTERN` | A pattern for card numbers: 13 to 16 digits, with optional spaces or dashes. |
| `redaction.DEFAULT_PII_SECRET_PATTERNS` | [`DEFAULT_TOKEN_PATTERNS`](#redaction-defaults), plus [`EMAIL_PATTERN`](#redaction-defaults), [`CARD_NUMBER_PATTERN`](#redaction-defaults) and [`IPV4_PATTERN`](#redaction-defaults). |
| `redaction.DEFAULT_REDACTED_VALUE` | The text that replaces a redacted value: `'[REDACTED]'`. |
| `redaction.DEFAULT_SAFE_ATTRIBUTE_KEYS` | Trace keys whose values are IDs, names and settings, such as `gen_ai.request.model` and `gen_ai.tool.name`: they are only scanned for tokens. |
| `redaction.DEFAULT_SENSITIVE_ATTRIBUTE_FRAGMENTS` | Parts of a key that make its value redacted whole: `api_key`, `argument`, `arguments`, `authorization`, `body`, `completion`, `content`, `cookie`, `input`, `message`, `messages`, `output`, `password`, `payload`, `prompt`, `secret`, `set_cookie` and `token`. |
| `redaction.DEFAULT_SENSITIVE_ATTRIBUTE_KEYS` | Trace keys whose values are redacted whole: messages, tool definitions, arguments and results, request and response bodies and headers, URLs, addresses, queries and exception messages. |
| `redaction.DEFAULT_TOKEN_PATTERNS` | Patterns for secrets: bearer tokens, private keys, JSON Web Tokens, webhook URLs, and the API keys of Mistral, GitHub, GitLab, Slack, AWS, Google, Hugging Face, Stripe and other services. |
| `redaction.EMAIL_PATTERN` | A pattern for email addresses. |
| `redaction.IPV4_PATTERN` | A pattern for IPv4 addresses. |
