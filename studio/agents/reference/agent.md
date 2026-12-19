# Agent

Source: /studio/agents/reference/agent

> The `Agent` and what it is built from.

The [`Agent`](#agent) and what it is built from: its model settings, subagents, permissions, skills, secrets and redaction.

Guides: [What an agent is](/studio/agents/learn/agent), [Configuring the agent](/studio/agents/learn/agent/configuring-the-agent), [Secrets](/studio/agents/learn/agent/secrets), [Guardrails](/studio/agents/learn/agent/guardrails), [Skills](/studio/agents/learn/agent/skills) and [Subagents](/studio/agents/learn/multiagent).

| Name | What it is |
| --- | --- |
| [`Agent`](#agent) | An agent: a model and its instructions, with the tools, sandbox, connectors, MCP servers, skills, hooks and subagents it can use. |
| [`BashTimeout`](#bashtimeout) | How long an agent's bash commands may run, in seconds. |
| [`Builtins`](#builtins) | Built-in features of the agent. |
| [`ProgrammaticToolCallingConfig`](#programmatictoolcallingconfig) | Options of programmatic tool calling. |
| [`SessionAgentCustomization`](#sessionagentcustomization) | Per-session overrides of an agent's settings: the `agent=` of [`Agent.start_session`](#agent-start_session). |
| [`SessionAgentSettingsPatch`](#sessionagentsettingspatch) | The changes to some settings of an agent that one session may make. |
| [`SessionSandboxSettingsPatch`](#sessionsandboxsettingspatch) | The changes to the agent's sandbox that a session's `agent=` can name. |
| [`Subagent`](#subagent) | A child agent that its parent starts with the `agents.spawn` tool. |
| [`SubagentPolicy`](#subagentpolicy) | Limits on the subagents of one session tree: the root session and every subagent below it. |
| [`PermissionMode`](#permissionmode) | Which tool calls need an approval: `"auto"` runs every call that the agent's `permission_policy` allows (every call without one), `"ask"` opens an approval for each call, and `"deny"` refuses them. |
| [`PermissionPolicy`](#permissionpolicy) | Ordered permission rules and the fallback for calls that match no rule. |
| [`PermissionRule`](#permissionrule) | Whether calls of the tools that match `tools` run, ask for an approval or are refused. |
| [`RegistrySkill`](#registryskill) | One skill from your workspace's AI Registry, by ID and optional version. |
| [`AllRegistrySkills`](#allregistryskills) | Every skill of your workspace's AI Registry, as of the root session's start. |
| [`agents.all_registry_skills`](#agents-all_registry_skills) | Give the agent every skill of your workspace's AI Registry. |
| [`SandboxWorkspaceSkills`](#sandboxworkspaceskills) | Serve the skills already in the sandbox, such as those of a repository a sandbox hook cloned. |
| [`LocalSkillBundle`](#localskillbundle) | A skill that the agent carries with it: the files of a skill folder on your machine. |
| [`LocalSkillFile`](#localskillfile) | One file of a [`LocalSkillBundle`](#localskillbundle). |
| [`MistralSecret`](#mistralsecret) | A secret of the Mistral Secret Manager. |
| [`redaction.Redaction`](#redaction-redaction) | What [`Agent(redaction=...)`](#agent) takes: one [`RedactionPolicy`](#redaction-redactionpolicy) or a list of them, applied in order. |
| [`redaction.RedactionPolicy`](#redaction-redactionpolicy) | One way the agent's traces mask secrets and personal data: a redaction policy or a `(key, value)` function. |
| [`redaction.RegexRedactionPolicy`](#redaction-regexredactionpolicy) | Replaces the matches of patterns, such as API keys, email addresses and card numbers, with `[REDACTED]` in the agent's traces. |
| [`redaction.AttributeRedactionPolicy`](#redaction-attributeredactionpolicy) | Redacts the values of sensitive trace fields whole, such as messages and tool arguments, and replaces tokens in the values it keeps. |
| [`redaction.CallbackRedactionPolicy`](#redaction-callbackredactionpolicy) | Redacts with your function: it gets each field's key and value and returns the value to keep, or `None` to drop the field. |
| [`redaction.AttributeMaskCallback`](#redaction-attributemaskcallback) | A redaction function: it gets a field's key and value and returns the value to keep, or `None` to drop the field. |

### `Agent`

```python
class Agent(
    *,
    model: str,
    instructions: str | None = None,
    keyed_instructions: Mapping[str, str] | None = None,
    provider: str = 'mistral',
    name: str = 'default_agent',
    max_iterations: int | None = None,
    first_output_timeout_seconds: float | None = None,
    bash_timeout: BashTimeout | None = None,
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
    channels: experimental.channels.Channels | None = None,
    file_uploads: bool = False,
    max_identical_tool_failures: int | None = None,
)
```

An agent: a model and its instructions, with the tools, sandbox, connectors, MCP servers, skills,
hooks and subagents it can use.

[`Agent.run()`](#agent-run) runs one turn in a new session, [`Agent.start_session()`](#agent-start_session) starts a session for many
turns, and [`Agent.session(session_id)`](#agent-session) binds a handle to a session that exists. [`Agent.load_from()`](#agent-load_from)
reaches an agent you deployed.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Agent.model"></a>`model` | `str` | required | The model, such as `"mistral-large-4"`. |
| <a id="Agent.instructions"></a>`instructions` | `str \| None` | `None` | Your instructions to the model, added to the agent loop's default system prompt. |
| <a id="Agent.keyed_instructions"></a>`keyed_instructions` | `Mapping[str, str] \| None` | `None` | Standing instructions each session starts with, by key, such as `{"repository": "Repository: acme/web."}`. The model reads them, in this order, before the first user message, and keeps each once after a compaction. Change them in a running session with `session.upsert_instructions` and `session.delete_instructions`. A key is 1 to 128 letters, digits, `.`, `_`, `:` or `-`, not starting with `core.` or `core:` in any letter case, and the model sees it. A blank text, or a key outside these rules, raises [`SdkError`](/studio/agents/reference/errors#sdkerror). A subagent's session starts with none. |
| <a id="Agent.provider"></a>`provider` | `str` | `'mistral'` | The built-in completion provider: `"mistral"`, the default, `"openai"` or `"anthropic"`. It tries a model call up to 5 times when the call fails with a rate limit, a server error such as a 503, or a network error, and waits as long as a `Retry-After` header asks. |
| <a id="Agent.name"></a>`name` | `str` | `'default_agent'` | The agent's name. `mistral agents serve` and `mistral agents deploy` register the agent under it, and your app loads it by it. A name with a dot is reserved for Mistral's own agents. |
| <a id="Agent.max_iterations"></a>`max_iterations` | `int \| None` | `None` | The most steps of the agent loop in one turn. `None` sets no limit. |
| <a id="Agent.first_output_timeout_seconds"></a>`first_output_timeout_seconds` | `float \| None` | `None` | How long one model call waits for its first output. Defaults to 720 seconds. A call stopped this way is retried once. |
| <a id="Agent.bash_timeout"></a>`bash_timeout` | `BashTimeout \| None` | `None` | **Experimental**; how long a bash command may run: `default_seconds` when the call gives no timeout, and at most `max_seconds`. Defaults to 120 seconds, at most 300. Passing it warns [`ExperimentalWarning`](/studio/agents/reference/errors#experimentalwarning) once per process. |
| <a id="Agent.builtins"></a>`builtins` | `Builtins \| None` | `None` | The built-in features to turn off, such as subagents or background processes. |
| <a id="Agent.permission_mode"></a>`permission_mode` | `PermissionMode` | `'auto'` | Which tool calls need an approval: `"auto"` runs every call that `permission_policy` allows (every call without one), `"ask"` opens an approval for each call, and `"deny"` refuses them. |
| <a id="Agent.permission_policy"></a>`permission_policy` | `PermissionPolicy \| None` | `None` | Rules that decide per tool, and per argument, whether a call runs, asks or is refused. It needs `permission_mode="auto"`. |
| <a id="Agent.auto_compact_threshold"></a>`auto_compact_threshold` | `int \| None` | `None` | The number of tokens at which the loop summarizes older turns. Defaults to a value set from the model's context window. |
| <a id="Agent.description"></a>`description` | `str \| None` | `None` | What the agent does, in a sentence. A deployed agent shows it, and its traces record it. |
| <a id="Agent.reasoning_effort"></a>`reasoning_effort` | `Literal['off', 'none', 'minimal', 'low', 'medium', 'high', 'xhigh', 'max'] \| None` | `None` | How much the model reasons, from `"off"` to `"max"`. Defaults to the model's own. |
| <a id="Agent.temperature"></a>`temperature` | `float \| None` | `None` | The sampling temperature, from `0` to `2`. Defaults to the model's own. The `"anthropic"` provider takes none: a run, serve or deploy of an agent that sets it with that provider raises [`UnsupportedAgentFeatureError`](/studio/agents/reference/errors#unsupportedagentfeatureerror). |
| <a id="Agent.output_type"></a>`output_type` | `type[BaseModel] \| None` | `None` | A Pydantic model that the final answer of every turn must match. |
| <a id="Agent.subagents"></a>`subagents` | `Sequence[Subagent]` | `()` | The child agents that the agent can start, each an [`agents.Subagent`](#subagent). |
| <a id="Agent.subagent_policy"></a>`subagent_policy` | `SubagentPolicy \| None` | `None` | Limits on the subagents of a session tree: how many turns run at once and how deep the tree goes. |
| <a id="Agent.tool_errors"></a>`tool_errors` | `Literal['hide', 'show', 'raise']` | `'hide'` | What the model reads when a tool raises an unexpected error: `"hide"`, the default, a generic message, `"show"` the exception's type and message, and `"raise"` fails the turn; for a client tool, with `"raise"`, the exception raises in your program instead, and the call stays open. |
| <a id="Agent.tools"></a>`tools` | `Sequence[PythonTool[..., Any] \| ClientTool[..., Any] \| Callable[..., Any]] \| None` | `None` | Your functions, each a plain or `@agents.tool` function, and client tools. |
| <a id="Agent.environment"></a>`environment` | `Sandbox \| None` | `None` | The sandbox where the agent runs shell commands and edits files. Defaults to [`NoSandbox()`](/studio/agents/reference/sandboxes#nosandbox): no shell and no files. |
| <a id="Agent.connectors"></a>`connectors` | `Sequence[Connector \| AllConnectors] \| None` | `None` | The connectors your workspace set up in Studio, each with [`agents.connector(name)`](/studio/agents/reference/connectors-and-mcp#agents-connector). |
| <a id="Agent.mcps"></a>`mcps` | `dict[str, RemoteMCP] \| None` | `None` | MCP servers that are not Studio connectors, by name. |
| <a id="Agent.skills"></a>`skills` | `Sequence[LocalSkillBundle \| RegistrySkill \| SandboxWorkspaceSkills \| AllRegistrySkills] \| None` | `None` | Instructions that the agent loads only when it needs them. |
| <a id="Agent.hooks"></a>`hooks` | `Sequence[Hook] \| None` | `None` | Code that runs before a turn, around model and tool calls, or after the answer. |
| <a id="Agent.guardrails"></a>`guardrails` | `Sequence[Hook] \| None` | `None` | Hooks for safety checks, which run before `hooks` at every hook point. |
| <a id="Agent.secrets"></a>`secrets` | `Mapping[str, MistralSecret] \| None` | `None` | The credentials that the agent reads, by name, each with where its value comes from. |
| <a id="Agent.redaction"></a>`redaction` | `redaction.Redaction \| None` | `None` | How the agent's traces mask secrets and personal data: a redaction policy, a `(key, value)` function, or a list of them, applied in order. `[]` turns redaction off. A deployed agent and `agents serve` apply it, and with it `agents deploy` deploys the agent with its code; a local run's traces go through the Observability SDK you configure, such as `observability.configure_mistral(...)`, instead. |
| <a id="Agent.channels"></a>`channels` | `experimental.channels.Channels \| None` | `None` | **Experimental**. The events the agent receives from webhooks, as `experimental.channels.Channels(inbounds=[...])`. `agents serve` and `agents deploy` register them, and each event starts or continues a session as the agent's service account. So with inbounds, neither the agent nor its subagents may act as the session's user: each connector uses `run_as="deployment"`. An agent run in-process receives no event. `Channels(outbounds=[...])` declares where each session's events go; `Agent()` checks them, then refuses them with the code `unsupported`. Passing it warns [`ExperimentalWarning`](/studio/agents/reference/errors#experimentalwarning) once per process. |
| <a id="Agent.file_uploads"></a>`file_uploads` | `bool` | `False` | **Experimental**; whether a deployed agent can copy files uploaded to its sessions into its sandbox. Passing `True` warns [`ExperimentalWarning`](/studio/agents/reference/errors#experimentalwarning) once per process. With `environment=agents.MistralSandbox()`, the deployed agent gets the `materialize_resource` tool and reads uploads on behalf of the session user. `agents deploy` and `agents serve` refuse the agent without a [`MistralSandbox`](/studio/agents/reference/sandboxes#mistralsandbox). `agents deploy` also needs a hardened deployment, and deploys the agent with its code. A local run gets no tool. Anything but a `bool` raises [`SdkError`](/studio/agents/reference/errors#sdkerror). Defaults to `False`. |
| <a id="Agent.max_identical_tool_failures"></a>`max_identical_tool_failures` | `int \| None` | `None` | **Experimental**; the most times in a row that the same tool call, with the same arguments, may fail the same way before the turn returns [`Completed`](/studio/agents/reference/turn-records#completed) with stop reason `repeated_tool_failure`, and the session takes a new message. Each call counts, also when one model reply makes several, and the calls of a reply all run before the turn stops. The tool calls that a `run_typescript` program makes count too, but never together with direct calls. Once the limit is reached, the program stops before its next tool call. Passing it warns [`ExperimentalWarning`](/studio/agents/reference/errors#experimentalwarning) once per process. Anything but an `int` greater than 0 raises [`SdkError`](/studio/agents/reference/errors#sdkerror). Subagents inherit it. Defaults to `None`: no such limit. |

#### `Agent.run`

```python
async def run(
    content: str | Sequence[TextContentBlock | ImageContentBlock | AudioContentBlock | ResourceLinkContentBlock | EmbeddedResourceContentBlock | Mapping[str, Any]],
    *,
    output_type: type[BaseModel] | None = None,
    on_approval: ApprovalHandler | None = None,
    on_sign_in: Callable[[OpenSignIn], SignInAnswer | KeepCallbackOpen | Awaitable[SignInAnswer | KeepCallbackOpen]] | None = None,
    on_client_tool: Callable[[ClientToolCall], Any] | ClientToolAnswers | None = None,
    on_event: Callable[[Event], Awaitable[None] | None] | None = None,
    idempotency_key: str | None = None,
    timeout: float | None = None,
) -> TurnState[Any] | Busy
```

Start a session, run one turn in it, and return the turn's record.

The record is a value, never raised: [`Completed`](/studio/agents/reference/turn-records#completed), [`Blocked`](/studio/agents/reference/turn-records#blocked), [`Interrupted`](/studio/agents/reference/turn-records#interrupted), [`Failed`](/studio/agents/reference/turn-records#failed),
[`Running`](/studio/agents/reference/turn-records#running), or [`UnknownOutcome`](/studio/agents/reference/turn-records#unknownoutcome) for an outcome added after your SDK version. With `output_type=T`, it is
a `TurnState[T]`. Its `session_id` and `turn_id` reach the session and the turn again, as in
`agent.session(state.session_id)`.

The model of this turn answers in `output_type`'s format, on a deployed agent too. `output` is
[`InvalidOutput`](/studio/agents/reference/turn-records#invalidoutput) when the answer does not validate, and `None` when the turn ended early.

A callback with no handler for it, or one whose handler returns [`KeepCallbackOpen()`](/studio/agents/reference/approvals#keepcallbackopen), makes
the run return [`Blocked`](/studio/agents/reference/turn-records#blocked). Answer it with
`agent.session(state.session_id).turn(state.turn_id).answer(cb.id, ...)`. An approval or
sign-in handler that raises makes the run raise its error. An approval handler that returns
anything else, `None` included, raises [`SdkError`](/studio/agents/reference/errors#sdkerror). A sign-in handler that returns `None`,
or an answer that leaves a source out, raises [`SdkError`](/studio/agents/reference/errors#sdkerror). A client
tool answer that cannot be sent raises [`ClientToolAnswerError`](/studio/agents/reference/errors#clienttoolanswererror). In each case the callback
stays open and the turn keeps running. A client tool answer or `on_client_tool` handler
that raises follows the agent's `tool_errors`: by default the model reads that the call
failed and the run continues. With `"raise"`, the run raises the error and the call stays
open: the turn stays blocked on it, and the session takes no new turn, until the callback
times out (one hour by default). A message the session refuses, such as one with an image URI it
does not take, one too large for a deployed agent, or one that links an expired or unknown upload,
raises [`agents.SessionMessageRejectedError`](/studio/agents/reference/errors#sessionmessagerejectederror); nothing was applied.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Agent.run.content"></a>`content` | `str \| Sequence[TextContentBlock \| ImageContentBlock \| AudioContentBlock \| ResourceLinkContentBlock \| EmbeddedResourceContentBlock \| Mapping[str, Any]]` | required | The user's message: a string, or a list of content blocks. |
| <a id="Agent.run.output_type"></a>`output_type` | `type[BaseModel] \| None` | `None` | A Pydantic model that this run's answer must match, instead of the agent's own `output_type`; [`Completed.output`](/studio/agents/reference/turn-records#completed) is validated against it. Anything else, such as `list[str]`, raises [`SdkError`](/studio/agents/reference/errors#sdkerror) before a session starts. |
| <a id="Agent.run.on_approval"></a>`on_approval` | `ApprovalHandler \| None` | `None` | A plain or async function that answers each approval of the session and its subagents with [`AllowApproval`](/studio/agents/reference/approvals#allowapproval) or [`DenyApproval`](/studio/agents/reference/approvals#denyapproval), or leaves it open with [`KeepCallbackOpen()`](/studio/agents/reference/approvals#keepcallbackopen), so that the run returns [`Blocked`](/studio/agents/reference/turn-records#blocked). |
| <a id="Agent.run.on_sign_in"></a>`on_sign_in` | `Callable[[OpenSignIn], SignInAnswer \| KeepCallbackOpen \| Awaitable[SignInAnswer \| KeepCallbackOpen]] \| None` | `None` | A function that answers each connector sign-in of the session and its subagents with a [`SignInAnswer`](/studio/agents/reference/approvals#signinanswer), or [`KeepCallbackOpen()`](/studio/agents/reference/approvals#keepcallbackopen). |
| <a id="Agent.run.on_client_tool"></a>`on_client_tool` | `Callable[[ClientToolCall], Any] \| ClientToolAnswers \| None` | `None` | A function that answers each client tool call of the session and its subagents, or an [`agents.ClientToolAnswers`](/studio/agents/reference/tools#clienttoolanswers). |
| <a id="Agent.run.on_event"></a>`on_event` | `Callable[[Event], Awaitable[None] \| None] \| None` | `None` | A function that gets each event of the turn as it comes. When the turn has ended, the last event is [`TurnEnded`](/studio/agents/reference/events-and-entries#turnended). |
| <a id="Agent.run.idempotency_key"></a>`idempotency_key` | `str \| None` | `None` | A key of 1 to 256 characters that makes the run safe to retry: a second run with the same key returns the same turn's record, even once the turn has ended. A key names one request and is not compared with it: the same key with another message or other agent settings gets an unspecified result. Generate it once per request, for example as a UUID. A run with a key can return [`Busy`](/studio/agents/reference/turn-records#busy) while another turn runs. |
| <a id="Agent.run.timeout"></a>`timeout` | `float \| None` | `None` | How long the run waits for the turn, in seconds. An `on_approval` or `on_sign_in` handler's time counts; your client-tool code does not. Then the run returns [`Running`](/studio/agents/reference/turn-records#running) or [`Blocked`](/studio/agents/reference/turn-records#blocked), and the turn keeps running. `None` waits until the turn ends or waits on you. |

#### `Agent.override`

```python
def override(*, model: testing.ScriptedModel) -> Self
```

Return a copy of this agent that sends its model calls to `model`. This agent is unchanged.

Call it on a local agent: on a deployed agent, it raises [`SdkError`](/studio/agents/reference/errors#sdkerror).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Agent.override.model"></a>`model` | `testing.ScriptedModel` | required | The scripted model that answers the copy's model calls, in tests. |

#### `Agent.start_session`

```python
async def start_session(
    *,
    history: Sequence[HistoryImportEntry] | None = None,
    session_inputs: Mapping[str, SessionInput] | None = None,
    agent: SessionAgentCustomization | Mapping[str, object] | None = None,
    idempotency_key: str | None = None,
    on_approval: ApprovalHandler | None = None,
    on_sign_in: Callable[[OpenSignIn], SignInAnswer | KeepCallbackOpen | Awaitable[SignInAnswer | KeepCallbackOpen]] | None = None,
    on_client_tool: Callable[[ClientToolCall], Any] | ClientToolAnswers | None = None,
    channels: experimental.channels.Channels | None = None,
) -> Session
```

Start a session and return its handle.

A local session runs in this process until its event loop shuts down, and its handle binds
again only inside that event loop. A session of a deployed agent is kept by Mistral, and its
handle binds again from any process.

A second call with the same `idempotency_key` returns the same session, even once it is
running a turn or has ended. A key names one request, and its options are not compared: the
same key with other options gets an unspecified result. Generate the key once per request,
for example as a UUID, and reuse it only on that request's retries.

The handlers stay in this process: they are not part of the start, so the same
`idempotency_key` takes other ones. An answer to a stub that is not a tool of this agent, of
its guardrails and hooks, or of its subagents raises [`SdkError`](/studio/agents/reference/errors#sdkerror) before the start.

The handle keeps this agent's `output_type`: `session.run()`, `turn.get()` and
`turn.result()` parse a [`Completed`](/studio/agents/reference/turn-records#completed) output with it when given none.

With the experimental `channels`, the session starts holding those inbounds as its own, as if a tool had added
each with `ctx.session.channels.inbounds.add`. A repeated `idempotency_key` returns the first
session with its inbounds: give a repeat the same `channels`.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Agent.start_session.history"></a>`history` | `Sequence[HistoryImportEntry] \| None` | `None` | Existing entries that seed the session's history. Only a local session takes it. |
| <a id="Agent.start_session.session_inputs"></a>`session_inputs` | `Mapping[str, SessionInput] \| None` | `None` | The session inputs, keyed by each value's `input_id`. They are fixed for the session's lifetime and delivered only to the tools, hooks and sandbox hooks that declare them with [`agents.Depends()`](/studio/agents/reference/session-and-turn#depends). |
| <a id="Agent.start_session.agent"></a>`agent` | `SessionAgentCustomization \| Mapping[str, object] \| None` | `None` | Changes to this agent for this session only, as an [`agents.SessionAgentCustomization`](#sessionagentcustomization) or the same keys as a dict: `additional_instructions` append to its instructions, and `model` and `reasoning_effort` override its completion defaults. The other settings, such as `temperature`, `environment` or `connectors`, take the names of the `Agent` arguments. Your own deployed agent also takes `environment.header_bindings`, `auto_compact_threshold`, `connectors`, `instructions`, `temperature`, `max_iterations`, `first_output_timeout_seconds`, `bash_timeout`, `builtins` and the sandbox's lifetime, timeouts, readiness and `enable_light_sleep` settings, when it runs Agents SDK 1.2.0 or later and the caller may update the agent. Other settings raise [`SdkError`](/studio/agents/reference/errors#sdkerror) when the session starts. A deployment keeps its saved agent unchanged. |
| <a id="Agent.start_session.idempotency_key"></a>`idempotency_key` | `str \| None` | `None` | A key of 1 to 256 characters that makes the start safe to retry. |
| <a id="Agent.start_session.on_approval"></a>`on_approval` | `ApprovalHandler \| None` | `None` | Answers approvals while a call waits on the handle (see [`Session`](/studio/agents/reference/session-and-turn#session)). |
| <a id="Agent.start_session.on_sign_in"></a>`on_sign_in` | `Callable[[OpenSignIn], SignInAnswer \| KeepCallbackOpen \| Awaitable[SignInAnswer \| KeepCallbackOpen]] \| None` | `None` | Answers sign-ins while a call waits on the handle, as on `run`. |
| <a id="Agent.start_session.on_client_tool"></a>`on_client_tool` | `Callable[[ClientToolCall], Any] \| ClientToolAnswers \| None` | `None` | Answers client tool calls while a call waits on the handle, as on `run`. |
| <a id="Agent.start_session.channels"></a>`channels` | `experimental.channels.Channels \| None` | `None` | **Experimental**. The inbounds the session holds from its start, as `experimental.channels.Channels(inbounds=[...])`, each with `session=channels.this_session()`. A local session gets their events only when it is a session of the agent of a `channels.testing.hub`: `hub.agent.start_session(...)`. Passing it warns [`ExperimentalWarning`](/studio/agents/reference/errors#experimentalwarning) once per process. |

| Raises | |
| --- | --- |
| `experimental.channels.ChannelError` | An inbound of `channels` cannot be the session's own: its `code` says why. For a deployed agent, also an inbound class defined in the script you run (`unknown_class`), which an agent run in-process accepts. `channels` with outbounds is refused with `unsupported`: a session starts with the agent's. A start the deployed agent refuses after the session started leaves a failed session that keeps the `idempotency_key`: start again with another key. |

#### `Agent.session`

```python
def session(
    session_id: str,
    *,
    on_approval: ApprovalHandler | None = None,
    on_sign_in: Callable[[OpenSignIn], SignInAnswer | KeepCallbackOpen | Awaitable[SignInAnswer | KeepCallbackOpen]] | None = None,
    on_client_tool: Callable[[ClientToolCall], Any] | ClientToolAnswers | None = None,
) -> Session
```

Return the handle of one of this agent's sessions by its ID. Sends no request.

For a deployed agent, an ID that is not a UUID raises [`SdkError`](/studio/agents/reference/errors#sdkerror) at once. An unknown ID
binds too: the first request through the handle raises [`SessionNotFoundError`](/studio/agents/reference/errors#sessionnotfounderror). The handle
keeps this agent's `output_type`, as `start_session()`'s does. An answer to a stub that
is not a tool of this agent, of its guardrails and hooks, or of its subagents raises
[`SdkError`](/studio/agents/reference/errors#sdkerror) here.

In an `async with agents.local_runtime(journal_factory=...)` block, a local session that
an earlier process saved there reopens on the handle's first request, and keeps running in
this process until the block exits. It must be a session of this agent: one with other
tools, hooks, MCP servers, connectors or sandbox raises [`SessionConfigMismatchError`](/studio/agents/reference/errors#sessionconfigmismatcherror),
and one that another process holds open raises [`SessionInUseError`](/studio/agents/reference/errors#sessioninuseerror).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Agent.session.session_id"></a>`session_id` | `str` | required | The ID of the session. |
| <a id="Agent.session.on_approval"></a>`on_approval` | `ApprovalHandler \| None` | `None` | Answers approvals while a call waits on the handle (see [`Session`](/studio/agents/reference/session-and-turn#session)). |
| <a id="Agent.session.on_sign_in"></a>`on_sign_in` | `Callable[[OpenSignIn], SignInAnswer \| KeepCallbackOpen \| Awaitable[SignInAnswer \| KeepCallbackOpen]] \| None` | `None` | Answers sign-ins while a call waits on the handle, as on `run`. |
| <a id="Agent.session.on_client_tool"></a>`on_client_tool` | `Callable[[ClientToolCall], Any] \| ClientToolAnswers \| None` | `None` | Answers client tool calls while a call waits on the handle, as on `run`. |

#### `Agent.load_from`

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

Pass exactly one of `agent_name` or `agent_id`, of an agent deployed with Studio
(self-hosted or Mistral-managed). To continue a session, bind a handle to it with `.session(session_id)`.

Without `client`, `server_url` and `api_key` build one with no shared connection pool:
each session then opens its own, which closes with the session and serves the event loop
that opened it. Pass either `client` or them, not both.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Agent.load_from.agent_name"></a>`agent_name` | `str \| None` | `None` | The name the agent was deployed under. |
| <a id="Agent.load_from.agent_id"></a>`agent_id` | `str \| None` | `None` | The ID of one version of the deployed agent, a UUID, such as the one `agents serve --no-default` or `agents deploy --no-default` prints. Each session runs that version, even when the agent's name resolves to another one; starting a version that is not the default needs the right to update the workspace's agents. Once that version is shut down, for example when a redeploy replaces the default, a start raises [`RemoteAgentDeploymentNotFoundError`](/studio/agents/reference/errors#remoteagentdeploymentnotfounderror): load the agent by name to follow its redeploys. A patched agent's ID also works: each session then starts on the version it was patched from, with the patched settings. A patch of the default version starts by the name, so it follows the name's redeploys. |
| <a id="Agent.load_from.server_url"></a>`server_url` | `str \| None` | `None` | The Mistral API root, as [`agents.Client`](/studio/agents/reference/listing-and-client#client) takes it. |
| <a id="Agent.load_from.api_key"></a>`api_key` | `str \| None` | `None` | The API key, as [`agents.Client`](/studio/agents/reference/listing-and-client#client) takes it. |
| <a id="Agent.load_from.client"></a>`client` | `Client \| None` | `None` | The client that the agent and its sessions send their requests through. |

#### Advanced: run on your own Workflows worker

##### `Agent.to_workflow`

```python
def to_workflow(name: str | None = None, *, type: Literal['chat', 'session'] = 'session') -> type
```

The workflow class that runs this agent's sessions, to register on a Workflows worker you run yourself.

`agents deploy`, `agents serve` and `run_worker()` build it for you. The workflow calls the
Agents API with the credential the worker runs with.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Agent.to_workflow.name"></a>`name` | `str \| None` | `None` | The workflow's name. Defaults to the agent's `name`. |
| <a id="Agent.to_workflow.type"></a>`type` | `Literal['chat', 'session']` | `'session'` | The kind of workflow: only `"session"`. `"chat"` raises [`UnsupportedAgentFeatureError`](/studio/agents/reference/errors#unsupportedagentfeatureerror). |

##### `Agent.run_worker`

```python
async def run_worker(
    *,
    workflow_name: str | None = None,
    deployment_name: str | None = None,
) -> None
```

Run this agent as a durable worker until cancelled, without registering it.

Something else must route sessions to the worker: `agents deploy`, `agents serve`, or the
platform that runs it. The worker polls the task queue named by `deployment_name`, else by
`DEPLOYMENT_NAME`, else the queue the control plane registered for the agent's name.

The workflow takes the agent name unless `workflow_name` is given, for a platform that
dispatches sessions to another workflow name.

The worker logs as any Workflows worker does: at `LOG_LEVEL` (default `INFO`) in `LOG_FORMAT`
(default `console`). A logging setup the program made before the call wins.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Agent.run_worker.workflow_name"></a>`workflow_name` | `str \| None` | `None` | The name the workflow registers under. Defaults to the agent's name. |
| <a id="Agent.run_worker.deployment_name"></a>`deployment_name` | `str \| None` | `None` | The task queue to poll. Defaults to `DEPLOYMENT_NAME`, else the queue the control plane registered for the agent's name. |

| Raises | |
| --- | --- |
| `ValueError` | The task queue's name holds a character other than letters, digits, `-`, `_` and `.`, or no task queue is named and no agent is registered under the agent's name. |

### `BashTimeout`

```python
class BashTimeout(*, default_seconds: int, max_seconds: int)
```

How long an agent's bash commands may run, in seconds.

`default_seconds` is at most `max_seconds`. Without a `BashTimeout`, a command gets 120 seconds and may
ask for at most 300. A deployed agent takes a `max_seconds` of at most 1200, or 300 when `agents deploy`
runs it without its code, and a session fails to start when `max_seconds` is above what its sandbox can run.

Experimental: a minor release may change or remove this class. The `bash` tool's schema shows both
values to the model.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="BashTimeout.default_seconds"></a>`default_seconds` | `int` | required | What a call without a timeout gets. |
| <a id="BashTimeout.max_seconds"></a>`max_seconds` | `int` | required | The longest timeout a call may ask for. |

### `Builtins`

```python
class Builtins(
    *,
    skills: bool = True,
    subagents: bool = True,
    programmatic_tool_calling: bool | ProgrammaticToolCallingConfig = True,
    background_processes: bool | None = None,
    wake_idle_on_commands: bool = False,
)
```

Built-in features of the agent. Each is on by default, except the experimental `wake_idle_on_commands`; set a
field to False to opt out.

File and shell tools are not here: they come from the sandbox `access` level.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Builtins.skills"></a>`skills` | `bool` | `True` | The `skill` tool, offered while the agent has at least one skill. An agent with it off cannot declare skills. |
| <a id="Builtins.subagents"></a>`subagents` | `bool` | `True` | Starting subagents. Needs programmatic tool calling. An agent with it off cannot declare subagents. |
| <a id="Builtins.programmatic_tool_calling"></a>`programmatic_tool_calling` | `bool \| ProgrammaticToolCallingConfig` | `True` | `run_typescript` and your tools as typed functions, plus `search_tool_functions` when there is something to discover. A tool that a program calls runs within the program's time budget, 60 seconds by default, and fails with `tool_timeout` once it has run for the whole budget (a synchronous tool keeps running): give a slow tool `model_access="direct"`, or, in a local session, raise the budget with [`agents.local_runtime(program_timeout_seconds=...)`](/studio/agents/reference/listing-and-client#agents-local_runtime). |
| <a id="Builtins.background_processes"></a>`background_processes` | `bool \| None` | `None` | Long-running processes, called from programs. Need `full` sandbox access and programmatic tool calling. `None` turns them on when the sandbox supports them. |
| <a id="Builtins.wake_idle_on_commands"></a>`wake_idle_on_commands` | `bool` | `False` | **Experimental**; whether input from work the agent started, a direct subagent's message or result or a background process's end, starts a turn in the idle agent. Off, the input waits for the agent's next turn. Passing `True` warns [`ExperimentalWarning`](/studio/agents/reference/errors#experimentalwarning) once per process. Subagents inherit it. |

#### `Builtins.none`

```python
@classmethod
def none() -> Self
```

No built-in features. With the default [`NoSandbox`](/studio/agents/reference/sandboxes#nosandbox), the model sees only your tools.

A sandbox still gives the file and shell tools its `access` level allows.

### `ProgrammaticToolCallingConfig`

```python
class ProgrammaticToolCallingConfig(*, sleep: bool = True)
```

Options of programmatic tool calling. Passing them turns the feature on.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="ProgrammaticToolCallingConfig.sleep"></a>`sleep` | `bool` | `True` | Let programs wait with `tools.self.sleep`. |

### Per-session customization

#### `SessionAgentCustomization`

```python
class SessionAgentCustomization(
    *,
    model: str | None = None,
    instructions: str | None = None,
    reasoning_effort: Literal['off', 'none', 'minimal', 'low', 'medium', 'high', 'xhigh', 'max'] | None = None,
    temperature: float | None = None,
    max_iterations: int | None = None,
    first_output_timeout_seconds: float | None = None,
    bash_timeout: BashTimeout | None = None,
    auto_compact_threshold: int | None = None,
    builtins: BuiltinsSettingsPatch | None = None,
    environment: SessionSandboxSettingsPatch | UnknownSandboxSettings | None = None,
    connectors: tuple[ConnectorSettings | AllConnectorsSettings | UnknownConnectorSettings, ...] | None = None,
    skills: tuple[LocalSkillBundleSettings | RegistrySkillSettings | AllRegistrySkillsSettings | UnknownSkillSettings, ...] | None = None,
    additional_instructions: str = '',
)
```

Per-session overrides of an agent's settings: the `agent=` of [`Agent.start_session`](#agent-start_session).

It takes the arguments of [`agents.Agent(...)`](#agent) that are data, with the same names. A setting left
out keeps the agent's value, `None` and unknown keys raise a validation error, and `agent=` also
takes the same keys as a dict. The top level, `environment` and `builtins` merge key by key with
the agent's; any other value, such as a list, replaces the agent's. `additional_instructions` is
appended to the instructions. The session's subagents get the same settings.

`model`, `reasoning_effort` and `additional_instructions` work on every agent, and are all that a local
session takes. Your own deployed agent also takes `environment.header_bindings`,
`auto_compact_threshold`, `connectors`, `instructions`, `temperature`, `max_iterations`,
`first_output_timeout_seconds`, `bash_timeout`, `builtins`, and the lifetime, timeouts, readiness and
`enable_light_sleep` settings of `environment`, when it runs Agents SDK 1.2.0 or later and the caller may
update the agent; [Per-session overrides](/studio/agents/learn/sessions#per-session-overrides) lists them.

For any other setting or agent, `start_session` raises [`SdkError`](/studio/agents/reference/errors#sdkerror), whose message names the
settings.

A session cannot change what only the agent's code sets: `provider`, `tool_errors`, the author's
guardrails (`permission_mode`, `permission_policy`, and `access`, `image`, `setup_script`,
`network` and `egress` of `environment`), what acts with the deployed agent's or the platform's authority
(`environment.privileged`, `environment.block_private_ips`, a connector that runs as the
deployment) or `mcps`. `instructions` holds at most 64,000 characters.

The control plane stores the settings with the session, so do not put a secret in them. The settings
apply again on each run of the session: if a redeploy makes the agent refuse them, the run fails.

Inherits `model`, `instructions`, `reasoning_effort`, `temperature`, `max_iterations`, `first_output_timeout_seconds`, `bash_timeout`, `auto_compact_threshold`, `builtins`, `environment`, `connectors` and `skills` from [`SessionAgentSettingsPatch`](#sessionagentsettingspatch).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="SessionAgentCustomization.additional_instructions"></a>`additional_instructions` | `str` | `''` | Text added after the agent's instructions, separated by a blank line. At most 8,000 characters. The default, `""`, adds nothing. |

#### `SessionAgentSettingsPatch`

```python
class SessionAgentSettingsPatch(
    *,
    model: str | None = None,
    instructions: str | None = None,
    reasoning_effort: Literal['off', 'none', 'minimal', 'low', 'medium', 'high', 'xhigh', 'max'] | None = None,
    temperature: float | None = None,
    max_iterations: int | None = None,
    first_output_timeout_seconds: float | None = None,
    bash_timeout: BashTimeout | None = None,
    auto_compact_threshold: int | None = None,
    builtins: BuiltinsSettingsPatch | None = None,
    environment: SessionSandboxSettingsPatch | UnknownSandboxSettings | None = None,
    connectors: tuple[ConnectorSettings | AllConnectorsSettings | UnknownConnectorSettings, ...] | None = None,
    skills: tuple[LocalSkillBundleSettings | RegistrySkillSettings | AllRegistrySkillsSettings | UnknownSkillSettings, ...] | None = None,
)
```

The changes to some settings of an agent that one session may make. A setting left out keeps the agent's
value.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="SessionAgentSettingsPatch.model"></a>`model` | `str \| None` | `None` | A model name, such as `"mistral-large-4"`. |
| <a id="SessionAgentSettingsPatch.instructions"></a>`instructions` | `str \| None` | `None` | Instructions that replace the agent's own. |
| <a id="SessionAgentSettingsPatch.reasoning_effort"></a>`reasoning_effort` | `Literal['off', 'none', 'minimal', 'low', 'medium', 'high', 'xhigh', 'max'] \| None` | `None` | How much the model reasons, from `"off"` to `"max"`. |
| <a id="SessionAgentSettingsPatch.temperature"></a>`temperature` | `float \| None` | `None` | The sampling temperature, from `0` to `2`. |
| <a id="SessionAgentSettingsPatch.max_iterations"></a>`max_iterations` | `int \| None` | `None` | The most steps of the agent loop in one turn. |
| <a id="SessionAgentSettingsPatch.first_output_timeout_seconds"></a>`first_output_timeout_seconds` | `float \| None` | `None` | How long one model call waits for its first output. |
| <a id="SessionAgentSettingsPatch.bash_timeout"></a>`bash_timeout` | `BashTimeout \| None` | `None` | **Experimental**. How long a bash command may run: `default_seconds` when the call gives no timeout, and at most `max_seconds`. |
| <a id="SessionAgentSettingsPatch.auto_compact_threshold"></a>`auto_compact_threshold` | `int \| None` | `None` | The number of tokens at which the loop summarizes older turns. |
| <a id="SessionAgentSettingsPatch.builtins"></a>`builtins` | `BuiltinsSettingsPatch \| None` | `None` | Built-in features to turn on or off. A feature left out keeps the agent's value. |
| <a id="SessionAgentSettingsPatch.environment"></a>`environment` | `SessionSandboxSettingsPatch \| UnknownSandboxSettings \| None` | `None` | Changes to the sandbox: the arguments of [`agents.MistralSandbox`](/studio/agents/reference/sandboxes#mistralsandbox) or [`agents.BashkitSandbox`](/studio/agents/reference/sandboxes#bashkitsandbox). A key left out keeps the agent's value, and a list replaces the agent's. `header_bindings` takes `{"kind": "mistral_api"}`, `{"kind": "workspace_header_bindings"}` and the `git_provider` bindings of Sandbox Proxy. A kind that a newer release adds reads as [`agents.UnknownSandboxSettings`](/studio/agents/reference/agent-settings#unknownsandboxsettings), and what applies the patch refuses it. |
| <a id="SessionAgentSettingsPatch.connectors"></a>`connectors` | `tuple[ConnectorSettings \| AllConnectorsSettings \| UnknownConnectorSettings, ...] \| None` | `None` | Connectors, each `{"connector_name": ...}` with the options of [`agents.connector`](/studio/agents/reference/connectors-and-mcp#agents-connector), or `{"kind": "all_connectors"}` with the options of [`agents.all_connectors`](/studio/agents/reference/connectors-and-mcp#agents-all_connectors). They replace the agent's, except its gateway connectors, such as [`WebSearch()`](/studio/agents/reference/connectors-and-mcp#pattern-connector-websearch), which are code: an empty list leaves only those. A session cannot name a gateway connector, and its connector and credentials names may use only letters, digits, `_`, `.` and `-`. |
| <a id="SessionAgentSettingsPatch.skills"></a>`skills` | `tuple[LocalSkillBundleSettings \| RegistrySkillSettings \| AllRegistrySkillsSettings \| UnknownSkillSettings, ...] \| None` | `None` | Skills, as [`AgentSettings.skills`](/studio/agents/reference/agent-settings#agentsettings) holds them: at most 64. They replace the agent's: an empty list leaves none. A `local_skill_bundle` names a folder of the agent's `skills/` folder, which the agent's code ships: settings cannot bring a skill's files. A session takes `all_registry_skills`, which reads the AI Registry as its user, and no `registry_skill`. |

#### `SessionSandboxSettingsPatch`

```python
class SessionSandboxSettingsPatch(
    *,
    kind: Literal['none', 'bashkit', 'mistral'] | None = None,
    supports_background_processes: bool | None = None,
    instance_type: str | None = None,
    region: str | None = None,
    name_prefix: str | None = None,
    ttl_seconds: int | None = None,
    idle_timeout_seconds: int | None = None,
    default_exec_timeout_seconds: int | None = None,
    enable_light_sleep: bool | None = None,
    setup_script_timeout_seconds: int | None = None,
    readiness_max_retries: int | None = None,
    readiness_interval_seconds: float | None = None,
    readiness_probe_timeout_seconds: int | None = None,
    wait_ready_timeout_seconds: int | None = None,
    block_private_ips: bool | None = None,
    header_bindings: tuple[SessionHeaderBindingSettings, ...] | None = None,
)
```

The changes to the agent's sandbox that a session's `agent=` can name. Which ones an agent takes is listed on
[`SessionAgentCustomization`](#sessionagentcustomization); the others raise [`SdkError`](/studio/agents/reference/errors#sdkerror) when the session starts. A field left out keeps the
agent's value.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="SessionSandboxSettingsPatch.kind"></a>`kind` | `Literal['none', 'bashkit', 'mistral'] \| None` | `None` | The kind of the sandbox: "none", "bashkit" or "mistral". Left out, the fields apply to the agent's own kind; another kind replaces the whole sandbox. A session cannot set it: only an [`AgentSettingsPatch`](/studio/agents/reference/agent-settings#agentsettingspatch) can. |
| <a id="SessionSandboxSettingsPatch.supports_background_processes"></a>`supports_background_processes` | `bool \| None` | `None` | Whether the model can keep commands running in the background. A session cannot set it: only an [`AgentSettingsPatch`](/studio/agents/reference/agent-settings#agentsettingspatch) can. |
| <a id="SessionSandboxSettingsPatch.instance_type"></a>`instance_type` | `str \| None` | `None` | The instance size, such as `"small"`, `"medium"`, `"large"` or `"2xlarge"`. A session cannot set it: only an [`AgentSettingsPatch`](/studio/agents/reference/agent-settings#agentsettingspatch) can. |
| <a id="SessionSandboxSettingsPatch.region"></a>`region` | `str \| None` | `None` | The region the sandbox runs in. A session cannot set it: only an [`AgentSettingsPatch`](/studio/agents/reference/agent-settings#agentsettingspatch) can. |
| <a id="SessionSandboxSettingsPatch.name_prefix"></a>`name_prefix` | `str \| None` | `None` | The start of the sandbox's name. A session cannot set it: only an [`AgentSettingsPatch`](/studio/agents/reference/agent-settings#agentsettingspatch) can. |
| <a id="SessionSandboxSettingsPatch.ttl_seconds"></a>`ttl_seconds` | `int \| None` | `None` | How long after its creation Mistral Cloud deletes the sandbox, whatever happens. |
| <a id="SessionSandboxSettingsPatch.idle_timeout_seconds"></a>`idle_timeout_seconds` | `int \| None` | `None` | The seconds idle before the sandbox sleeps. |
| <a id="SessionSandboxSettingsPatch.default_exec_timeout_seconds"></a>`default_exec_timeout_seconds` | `int \| None` | `None` | The time limit of a command that does not set its own. |
| <a id="SessionSandboxSettingsPatch.enable_light_sleep"></a>`enable_light_sleep` | `bool \| None` | `None` | Whether the sandbox uses light sleep, which wakes faster than deep sleep. |
| <a id="SessionSandboxSettingsPatch.setup_script_timeout_seconds"></a>`setup_script_timeout_seconds` | `int \| None` | `None` | The time limit of `setup_script`. |
| <a id="SessionSandboxSettingsPatch.readiness_max_retries"></a>`readiness_max_retries` | `int \| None` | `None` | How many times the SDK probes the started sandbox before it gives up. |
| <a id="SessionSandboxSettingsPatch.readiness_interval_seconds"></a>`readiness_interval_seconds` | `float \| None` | `None` | The seconds between two readiness probes. |
| <a id="SessionSandboxSettingsPatch.readiness_probe_timeout_seconds"></a>`readiness_probe_timeout_seconds` | `int \| None` | `None` | The time limit of one readiness probe. |
| <a id="SessionSandboxSettingsPatch.wait_ready_timeout_seconds"></a>`wait_ready_timeout_seconds` | `int \| None` | `None` | How long the SDK waits for the sandbox to be ready. |
| <a id="SessionSandboxSettingsPatch.block_private_ips"></a>`block_private_ips` | `bool \| None` | `None` | Whether private and loopback addresses stay refused whatever `network` allows. A session cannot set it: only an [`AgentSettingsPatch`](/studio/agents/reference/agent-settings#agentsettingspatch) can. |
| <a id="SessionSandboxSettingsPatch.header_bindings"></a>`header_bindings` | `tuple[SessionHeaderBindingSettings, ...] \| None` | `None` | The bindings of the sandbox. They replace the agent's own list. |

### Subagents

#### `Subagent`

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
[`agents.Agent`](#agent). `provider` needs `model` too. The parent's `output_type` never reaches
a subagent: its result is its final answer.

A subagent always runs under the root agent's permission policy and mode. To make it stricter,
give it fewer tools.

A subagent can have tools and hooks that its parent does not have. Their functions run where
the parent's run. Tool names are shared by the whole tree, so two different
functions cannot have the same name anywhere in it.

Connectors: `connectors=[]` gives the subagent none. A list takes the same items as
[`Agent(connectors=...)`](#agent): [`agents.connector(...)`](/studio/agents/reference/connectors-and-mcp#agents-connector) gives it exactly those connectors, and
[`agents.all_connectors(...)`](/studio/agents/reference/connectors-and-mcp#agents-all_connectors) gives it every connector the user can use.

`builtins` is the one field that merges: each field you set in [`agents.Builtins(...)`](#builtins)
replaces the parent's value, and each field you leave out keeps it. For example,
[`agents.Builtins(skills=False)`](#builtins) turns off only skills. Turning off `programmatic_tool_calling`
also needs `subagents=False`. A subagent that sets its own skills or subagents needs that
built-in on. `sandbox_access` sets the subagent's access to the sandbox the whole tree shares;
a tree with no sandbox takes only `"none"`.

`skills` takes local bundles and registry skills. On a sandbox that holds files, a subagent's
own skills are written into it when the subagent starts. [`agents.all_registry_skills()`](#agents-all_registry_skills) is for the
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
| <a id="Subagent.name"></a>`name` | `str` | required | The configuration's name, which the parent passes to `agents.spawn` as `config_name`. |
| <a id="Subagent.description"></a>`description` | `str` | required | What the child does, which the parent reads to choose it. The parent's system prompt lists up to 30 subagents by name, each description on one line and cut at 200 characters, and leaves out names over 100 characters; the `agents.list_configs` tool returns them all. |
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

#### `SubagentPolicy`

```python
class SubagentPolicy(
    *,
    concurrent_child_turn_limit: int = 10,
    max_depth: int = 2,
    idle_message_starts: Literal['direct_children', 'none'] = 'direct_children',
)
```

Limits on the subagents of one session tree: the root session and every subagent below it.

Pass it as [`Agent(subagent_policy=...)`](#agent). The root agent's policy applies to every subagent
below it, and a subagent cannot raise it. An agent that has subagents and no policy gets the
defaults below.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="SubagentPolicy.concurrent_child_turn_limit"></a>`concurrent_child_turn_limit` | `int` | `10` | How many subagent turns can run at once across the whole tree. |
| <a id="SubagentPolicy.max_depth"></a>`max_depth` | `int` | `2` | How many levels of subagents the tree can have below the root agent. A subagent on the last level cannot start subagents: with `1`, subagents cannot start their own. |
| <a id="SubagentPolicy.idle_message_starts"></a>`idle_message_starts` | `Literal['direct_children', 'none']` | `'direct_children'` | Whether a message from a parent starts a turn in its idle subagent. `"direct_children"`, the default, starts one. With `"none"`, the subagent reads the message only when its next turn starts. |

### Permissions

#### `PermissionMode`

```python
PermissionMode = Literal['auto', 'ask', 'deny']
```

Which tool calls need an approval: `"auto"` runs every call that the agent's `permission_policy`
allows (every call without one), `"ask"` opens an approval for each call, and `"deny"` refuses them.

#### `PermissionPolicy`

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

#### `PermissionRule`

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

### Skills

#### `RegistrySkill`

```python
class RegistrySkill(*, id: UUID, version: int | None = None)
```

One skill from your workspace's AI Registry, by ID and optional version.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="RegistrySkill.id"></a>`id` | `UUID` | required | The skill's ID in the AI Registry. |
| <a id="RegistrySkill.version"></a>`version` | `int \| None` | `None` | The exact version to use. A skill available to the agent as sandbox files needs it, so every session gets the same files, wherever the agent runs. |

#### `AllRegistrySkills`

```python
class AllRegistrySkills()
```

Every skill of your workspace's AI Registry, as of the root session's start.

[`agents.all_registry_skills()`](#agents-all_registry_skills) returns it.

#### `agents.all_registry_skills`

```python
def agents.all_registry_skills() -> AllRegistrySkills
```

Give the agent every skill of your workspace's AI Registry.

A deployed agent gets the skills that the user who starts the session can use. A local
session uses your Mistral API key. The versions are fixed when the session starts, and each
skill downloads the first time the agent uses it. A [`RegistrySkill`](#registryskill) in the same list keeps
its own version.

#### `SandboxWorkspaceSkills`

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
below it. A skill or a repository whose folder name starts with a dot is skipped. The `dirs`
themselves may start with a dot, as the defaults do.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="SandboxWorkspaceSkills.root"></a>`root` | `str \| None` | `None` | Absolute sandbox path to look in. `None` is the sandbox workspace. |
| <a id="SandboxWorkspaceSkills.dirs"></a>`dirs` | `tuple[str, ...]` | `('.agents/skills', '.vibe/skills')` | Skill folders relative to `root` and to each repository directly below it. |

#### `LocalSkillBundle`

```python
class LocalSkillBundle(*, files: list[LocalSkillFile] = [])
```

A skill that the agent carries with it: the files of a skill folder on your machine.

Build one with [`LocalSkillBundle.from_directory(path)`](#localskillbundle-from_directory).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="LocalSkillBundle.files"></a>`files` | `list[LocalSkillFile]` | `[]` | The skill's files, its `SKILL.md` among them. |

##### `LocalSkillBundle.from_directory`

```python
@classmethod
def from_directory(path: str | Path) -> Self
```

Bundle a skill directory: its SKILL.md and every asset beside it.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="LocalSkillBundle.from_directory.path"></a>`path` | `str \| Path` | required | The skill folder, which holds a `SKILL.md`. |

#### `LocalSkillFile`

```python
class LocalSkillFile(*, path: str, content_base64: str, executable: bool = False)
```

One file of a [`LocalSkillBundle`](#localskillbundle).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="LocalSkillFile.path"></a>`path` | `str` | required | The file's path in the skill folder, such as `SKILL.md` or `scripts/run.sh`. |
| <a id="LocalSkillFile.content_base64"></a>`content_base64` | `str` | required | The file's bytes, base64-encoded. |
| <a id="LocalSkillFile.executable"></a>`executable` | `bool` | `False` | Whether the file is written executable, as a script is. |

### Secrets

#### `MistralSecret`

```python
class MistralSecret(*, ref: str | None = None, worker_env: bool = False)
```

A secret of the Mistral Secret Manager.

Build it with [`MistralSecret.workspace(NAME)`](#mistralsecret-workspace), or leave the reference out with
`MistralSecret()` and bind it at deploy time with
`mistral agents deploy --secret-binding NAME=secret:workspace:...`, which also overrides a reference.
`worker_env=True` also sets the secret as an environment variable where your Python tools
run, so they can read it; without it, the secret reaches only the destinations that name it.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="MistralSecret.ref"></a>`ref` | `str \| None` | `None` | The secret's reference, such as `"secret:workspace:NAME"`. `None` leaves it to `mistral agents deploy --secret-binding`. |
| <a id="MistralSecret.worker_env"></a>`worker_env` | `bool` | `False` | Whether the secret is also an environment variable where your Python tools run. |

| Attribute | Type | Description |
| --- | --- | --- |
| `kind` | `Literal['mistral']` | Always `"mistral"`: the Mistral Secret Manager. |

##### `MistralSecret.workspace`

```python
@classmethod
def workspace(name: str, *, worker_env: bool = False) -> Self
```

The workspace secret `name` of the Secret Manager.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="MistralSecret.workspace.name"></a>`name` | `str` | required | The secret's name in the workspace. |
| <a id="MistralSecret.workspace.worker_env"></a>`worker_env` | `bool` | `False` | Whether the secret is also an environment variable where your Python tools run. |

### Redaction

#### `redaction.Redaction`

```python
type Redaction = (
    redaction.RedactionPolicy
    | list[redaction.RedactionPolicy]
    | tuple[redaction.RedactionPolicy, ...]
)
```

What [`Agent(redaction=...)`](#agent) takes: one [`RedactionPolicy`](#redaction-redactionpolicy) or a list of them, applied in order.
`[]` turns redaction off.

#### `redaction.RedactionPolicy`

```python
type RedactionPolicy = (
    OperationDataTransformer
    | Callable[[str, OperationDataValue], OperationDataValue | None]
)
```

One way the agent's traces mask secrets and personal data: a redaction policy or a
`(key, value)` function.

`OperationDataTransformer` is what a redaction policy is, such as [`RegexRedactionPolicy`](#redaction-regexredactionpolicy): an
object whose `transform` method returns the value to record, or `None` to drop it.
`OperationDataValue` is a trace field's value: a string, a number, a boolean, bytes, `None`,
or a list or a mapping of these.

#### `redaction.RegexRedactionPolicy`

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

#### `redaction.AttributeRedactionPolicy`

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

#### `redaction.CallbackRedactionPolicy`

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

#### `redaction.AttributeMaskCallback`

```python
type AttributeMaskCallback = Callable[[str, OperationDataValue], OperationDataValue | None]
```

A redaction function: it gets a field's key and value and returns the value to keep, or `None` to drop the field.

### Redaction defaults

| Name | What it is |
| --- | --- |
| `redaction.CARD_NUMBER_PATTERN` | A pattern for card numbers: 13 to 16 digits, with optional spaces or dashes. |
| `redaction.DEFAULT_PII_SECRET_PATTERNS` | [`DEFAULT_TOKEN_PATTERNS`](#redaction-defaults), plus [`EMAIL_PATTERN`](#redaction-defaults), [`CARD_NUMBER_PATTERN`](#redaction-defaults) and [`IPV4_PATTERN`](#redaction-defaults). |
| `redaction.DEFAULT_REDACTED_VALUE` | The text that replaces a redacted value: `'[REDACTED]'`. |
| `redaction.DEFAULT_SAFE_ATTRIBUTE_KEYS` | Trace keys whose values are IDs, names and settings, such as `gen_ai.request.model` and `gen_ai.tool.name`: they are only scanned for tokens. |
| `redaction.DEFAULT_SENSITIVE_ATTRIBUTE_FRAGMENTS` | Parts of a key that make its value redacted whole: `api_key`, `argument`, `arguments`, `authorization`, `body`, `completion`, `content`, `cookie`, `input`, `message`, `messages`, `output`, `password`, `payload`, `prompt`, `secret`, `set_cookie` and `token`. |
| `redaction.DEFAULT_SENSITIVE_ATTRIBUTE_KEYS` | Trace keys whose values are redacted whole: messages, tool definitions, arguments and results, request and response bodies and headers, URLs, addresses, queries and exception messages. |
| `redaction.DEFAULT_TOKEN_PATTERNS` | Patterns for secrets: bearer tokens, private keys, JSON Web Tokens, webhook URLs, and the API keys of Mistral, GitHub, GitLab, Slack, AWS, Google, Hugging Face, Stripe and other services. |
| `redaction.EMAIL_PATTERN` | A pattern for email addresses that also takes the address characters glued to an address (a card number before it, a second address after it), so the whole run is redacted. |
| `redaction.IPV4_PATTERN` | A pattern for IPv4 addresses. |
