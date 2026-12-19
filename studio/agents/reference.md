# The whole API on one page

Source: /studio/agents/reference

> Every Python call of the Agents SDK on one page, by what you want to do.

Every block assumes this import and agent:

```python
from mistralai import agents

agent = agents.Agent(model="mistral-large-4", instructions="You review pull requests.")
```

A call that talks to the agent, local or deployed, is a coroutine: `await` it. `iter_events` and
`list_sessions` are async iterators: read them with `async for`. A call marked "no request" only
builds a handle. Only the calls under [Run an agent](#run-an-agent) and [Wait for a turn](#wait-for-a-turn) run your
`on_approval=`, `on_client_tool=` and `on_sign_in=` handlers.

### Run an agent

```python
state = await agent.run("Review this diff")               # start_session, then run
while isinstance(state, agents.Blocked):                  # the turn waits on you: answer, then wait again
    if any(not isinstance(c, agents.OpenApproval) for c in state.callbacks):
        break                                             # a sign-in or a client tool call: answer it by id
    turn = agent.session(state.session_id).turn(state.turn_id)
    for callback in state.callbacks:
        await turn.answer(callback.id, agents.AllowApproval())
    state = await turn.result(after=state)
reviewer = agents.Agent(model="mistral-medium-latest", instructions="You review pull requests.")
state = await reviewer.run("Review this diff", output_type=Review)   # Completed.output is a Review
```

Reference: [`Agent.run`](/studio/agents/reference/agent#agent-run), [the turn record](/studio/agents/reference/turn-records).
Learn: [Run an agent in one call](/studio/agents/learn/runs/agent-run), [Step through a session](/studio/agents/learn/runs/run-stepper).

### Start or bind a session

```python
session = await agent.start_session(on_approval=policy, idempotency_key=key)
session = agent.session(session_id, on_approval=policy)   # bind an existing session: no request
turn = session.turn(turn_id)                              # bind an existing turn: no request
agent = agents.Agent.load_from(agent_name="triage")       # a deployed agent, by name or agent_id=
# more start options
session = await agent.start_session(agent={"model": "mistral-large-4"})   # or an agents.SessionAgentCustomization
session = await agent.start_session(session_inputs={"acme.ticket": ticket})  # agents.SessionInput instances
session = await agent.start_session(history=[agents.HistoryImportMessage(role="user", content=blocks)])  # local only
```

Reference: [Session and Turn](/studio/agents/reference/session-and-turn), [`Agent.start_session`](/studio/agents/reference/agent#agent-start_session).
Learn: [Sessions](/studio/agents/learn/sessions).

### Send a message or start a turn

```python
turn = await session.send_message("also check CI", idempotency_key=key)   # a new turn, or steers the running one
turn = await session.start_turn("Deploy to staging", idempotency_key=key) # a Turn, or agents.Busy: never steers
```

Reference: [`Session.send_message`](/studio/agents/reference/session-and-turn#session-send_message),
[`Session.start_turn`](/studio/agents/reference/session-and-turn#session-start_turn).
Learn: [Turns and the turn record](/studio/agents/learn/sessions/turns).

### Set standing instructions

```python
agent = agents.Agent(model="mistral-large-4", keyed_instructions={"repository": "Repository: acme/web."})
session = await agent.start_session()
await session.upsert_instructions("repository", "Repository: acme/api.")  # replaces the text; starts no turn
await session.delete_instructions("repository")
```

Reference: [`Session.upsert_instructions`](/studio/agents/reference/session-and-turn#session-upsert_instructions),
[`Session.delete_instructions`](/studio/agents/reference/session-and-turn#session-delete_instructions).
Learn: [Standing instructions](/studio/agents/learn/sessions#standing-instructions).

### Wait for a turn

```python
state = await turn.result(timeout=600)                    # waits for the end of the turn, or Blocked
state = await turn.result(after=state)                    # waits past what state showed
state = await session.run("Deploy to staging")            # start_turn, then result
state = await session.run("Draft a plan", on_event=show)  # show(event) for each event
```

Reference: [`Turn.result`](/studio/agents/reference/session-and-turn#turn-result), [`Session.run`](/studio/agents/reference/session-and-turn#session-run),
[the turn record](/studio/agents/reference/turn-records).
Learn: [Step through a session](/studio/agents/learn/runs/run-stepper) and [Approvals](/studio/agents/learn/agent/approvals).

### Read and follow a session

```python
state = await turn.get()
async for event in turn.iter_events(): ...                # this turn only; stops at its end
async for event in session.iter_events(after=state.cursor): ...   # the whole session; waits for new events
children = await session.subagents()
async for info in agents.list_sessions(status="running"): ...     # deployed sessions by default
async for info in agents.list_sessions(host="local", scope="tree", root=session.id, limit=100): ...
async with agents.Client(api_key=api_key) as client:      # your key, URLs and connection pool
    async for info in client.list_sessions(): ...         # or agents.list_sessions(client=client)
```

Reference: [Events and entries](/studio/agents/reference/events-and-entries), [Listing and client](/studio/agents/reference/listing-and-client).
Learn: [Build a session app](/studio/agents/learn/runs/channel), [Events](/studio/agents/learn/sessions/events) and
[Session lifecycle and listing](/studio/agents/learn/where-it-runs/session-lifecycle).

### Steer, answer, interrupt, cancel

```python
await turn.steer("use the staging cluster")               # Turn | TurnConflict
await turn.answer(callback_id, agents.AllowApproval())    # Answered | AlreadySettled | NotFound
await turn.interrupt()                                    # Turn | TurnConflict
await session.cancel()                                    # ends the session and its subagents
```

Reference: [`Turn.steer`](/studio/agents/reference/session-and-turn#turn-steer), [`Turn.answer`](/studio/agents/reference/session-and-turn#turn-answer),
[`TurnConflict`](/studio/agents/reference/turn-records#turnconflict).
Learn: [Build a session app](/studio/agents/learn/runs/channel) and [Approvals](/studio/agents/learn/agent/approvals).

### Define the agent

```python
class Agent:
    def __init__(self, *, model, instructions=None, keyed_instructions=None, name="default_agent", description=None,
                 tools=None, environment=None, connectors=None, mcps=None, skills=None,
                 hooks=None, guardrails=None, subagents=(), subagent_policy=None,
                 permission_mode="auto", permission_policy=None, output_type=None,
                 tool_errors="hide", secrets=None, redaction=None, builtins=None,
                 provider="mistral", temperature=None, reasoning_effort=None,
                 max_iterations=None, first_output_timeout_seconds=None,
                 auto_compact_threshold=None): ...
    def override(self, *, model: testing.ScriptedModel) -> Agent: ...   # the same agent on a scripted model
```

```python
environment=agents.MistralSandbox(network=agents.Network.all())   # Network.none() by default
environment=agents.BashkitSandbox(network=agents.Network.allow(hosts=("api.github.com",)))   # only these hosts
    # every sandbox is an agents.Sandbox: NoSandbox, MistralSandbox, LocalDockerSandbox,
    # BashkitSandbox, DangerousLocalSandbox
permission_policy=agents.PermissionPolicy(default="ask", rules=[agents.PermissionRule(...)])
subagent_policy=agents.SubagentPolicy(max_depth=2)   # on the root agent
desk: Annotated[ReviewDesk, agents.Depends()]   # a tool, hook or sandbox hook parameter: reads the agents.SessionInput subclass ReviewDesk
```

`MistralSandbox` needs the `cloud_user` workspace role: see [Mistral sandbox](/studio/agents/learn/environment/mistral-sandbox#requirements).

Reference: [Agent](/studio/agents/reference/agent), every keyword with its type and default;
[Agent settings](/studio/agents/reference/agent-settings), the same settings as data;
[Sandboxes](/studio/agents/reference/sandboxes), [Tools](/studio/agents/reference/tools), [Connectors and MCP](/studio/agents/reference/connectors-and-mcp),
[`Depends`](/studio/agents/reference/session-and-turn#depends).
Learn: [What an agent is](/studio/agents/learn/agent), [Tools](/studio/agents/learn/agent/tools),
[Environment](/studio/agents/learn/environment), [Connectors and MCP](/studio/agents/learn/agent/connectors),
[Skills](/studio/agents/learn/agent/skills), [Guardrails](/studio/agents/learn/agent/guardrails),
[Subagents](/studio/agents/learn/multiagent), [Approvals](/studio/agents/learn/agent/approvals),
[Structured output](/studio/agents/learn/agent/structured-output), [Secrets](/studio/agents/learn/agent/secrets) and
[Give a tool a value per session](/studio/agents/learn/agent/tools#give-a-tool-a-value-per-session).

### Classes the calls use

#### Agent, Session and Turn

```python
# all in mistralai.agents
class Agent:
    async def start_session(self, *, history=None, session_inputs=None, agent=None,
                            idempotency_key=None, on_approval=None, on_sign_in=None,
                            on_client_tool=None) -> Session: ...
    def session(self, session_id: str, *, on_approval=None, on_sign_in=None,
                on_client_tool=None) -> Session: ...
    async def run(self, content, *, output_type=None, on_approval=None,
                  on_sign_in=None, on_client_tool=None, on_event=None,
                  idempotency_key=None, timeout=None) -> TurnState[T]: ...
                  # with idempotency_key=: TurnState[T] | Busy
    # @classmethod Agent.load_from(agent_name="triage", client=client) -> Agent: a deployed agent
    #   agent_id=: names it by ID instead; pass one of the two
    #   client=, or server_url= and api_key= to build an agents.Client

class Session:
    id: str
    def turn(self, turn_id: str) -> Turn: ...
    async def send_message(self, content, *, idempotency_key=None) -> Turn: ...
    async def start_turn(self, content, *, idempotency_key=None) -> Turn | Busy: ...
    async def run(self, content, *, output_type=None, idempotency_key=None,
                  timeout=None, on_event=None) -> TurnState[T] | Busy: ...
    async def upsert_instructions(self, key, content, *, idempotency_key=None) -> None: ...
    async def delete_instructions(self, key, *, idempotency_key=None) -> None: ...
    def iter_events(self, *, after=None) -> AsyncIterator[Event]: ...
    async def subagents(self) -> list[Session]: ...
    async def cancel(self) -> None: ...

class Turn:
    id: str
    started: bool | None      # from send_message: True new turn, False steered; None when bound by id
    async def get(self) -> TurnState[T]: ...
    async def result(self, *, output_type=None, after=None, timeout=None,
                     on_event=None) -> TurnState[T]: ...   # after=: any record, or a cursor
    def iter_events(self, *, after=None) -> AsyncIterator[Event]: ...
    async def answer(self, callback_id: str, answer: AllowApproval | DenyApproval
                     | SignInAnswer | object) -> Answered | AlreadySettled | NotFound: ...
                     # any open callback: an approval, a sign-in, or a client tool call's result
    async def steer(self, content) -> Turn | TurnConflict: ...
    async def interrupt(self) -> Turn | TurnConflict: ...
```

`T` is the `output_type=` model, the call's or else the agent's; with none, `output` is the reply
text.

Reference: [Agent](/studio/agents/reference/agent), [Session and Turn](/studio/agents/reference/session-and-turn).
Learn: [Structured output](/studio/agents/learn/agent/structured-output).

#### Listing and the local runtime

```python
def list_sessions(*, host="deployed", scope="roots", root=None, parent=None,
                  status=None, limit=None, client=None) -> AsyncIterator[SessionInfo]: ...
    # host: "deployed" | "local"; scope: "roots" | "children" | "tree"
    # status: "running" | "waiting" | "terminated"

class Client:                 # async only; with no client, the SDK builds one from the environment
    def __init__(self, *, api_key=None, server_url=None, agents_url=None, async_client=None): ...
    def list_sessions(self, **filters) -> AsyncIterator[SessionInfo]: ...
    async def aclose(self) -> None: ...                # or: async with agents.Client(...) as client

async with agents.local_runtime(
    program_timeout_seconds=None, journal_factory=None, event_log_directory=None
) as runtime:
    # a LocalRuntime; journal_factory= and event_log_directory=: experimental, warn agents.ExperimentalWarning
    ...                       # the local work stops when the block exits
    runtime.list_sessions()   # runtime.program_timeout_seconds: read-only

class SessionInfo:            # frozen
    id; parent_id; root_id; title
    status: Literal["running", "waiting", "terminated"] | UnknownValue
    created_at; updated_at; archived_at
    termination: Termination | None     # None while the session lives
type Termination = CompletedTermination | CancelledTermination | FailedTermination | UnknownTermination
class CompletedTermination: stop_reason: Literal["iteration_limit", "skipped", "rejected", "output_limit", "repeated_tool_failure"] | UnknownValue | None  # "repeated_tool_failure": experimental
class CancelledTermination: cause: str | None    # "lifetime_limit" | "idle_limit" | None
class FailedTermination: error: ProtocolError
class UnknownTermination: outcome: str; raw: dict  # an outcome added after your SDK version
class UnknownValue: text  # a status, kind or level added after your SDK version; str(value) gives it
```

Reference: [Listing and client](/studio/agents/reference/listing-and-client).
Learn: [Session lifecycle and listing](/studio/agents/learn/where-it-runs/session-lifecycle) and
[Local: in your process](/studio/agents/learn/where-it-runs/local-runtime).

#### The turn record

Every read call and every call that waits for a turn returns one of these. Every record has `session_id`, `turn_id`,
`cursor` and `text`.

```python
type TurnState[T] = Running | Blocked | Completed[T] | Interrupted | Failed | UnknownOutcome

class Running: ...
class Blocked: callbacks: tuple[OpenCallback, ...]    # what the turn waits on
class Completed[T]: output: T | InvalidOutput | None; stop_reason: Literal["iteration_limit", "skipped", "rejected", "output_limit", "repeated_tool_failure"] | UnknownValue | None; tool_calls: tuple[ToolCall, ...]
    # stop_reason "repeated_tool_failure": experimental
class Interrupted: cause: str     # "interrupted" | "cancelled" | "lifetime_limit" | "idle_limit" | "budget_limit"
class Failed: error: ProtocolError
class UnknownOutcome: outcome: str; raw: dict    # an outcome added after your SDK version

class ProtocolError: message: str; code: str | None; retryable: bool; details: dict | None
class InvalidOutput: raw: Any; error: str   # a reply that does not match output_type=
class ToolCall: name: str; arguments    # one tool call the model made, in Completed.tool_calls
```

Reference: [Turn records](/studio/agents/reference/turn-records).
Learn: [Turns and the turn record](/studio/agents/learn/sessions/turns).

#### Approvals, sign-ins and open callbacks

```python
class ApprovalHandler(Protocol):   # a plain or async function; any parameter names
    def __call__(self, ctx: ApprovalCallbackContext, request: ApprovalRequest, /)
        -> AllowApproval | DenyApproval | KeepCallbackOpen   # or an awaitable of one
        # KeepCallbackOpen() leaves it open; any other return, None included, raises SdkError
on_sign_in: Callable[[OpenSignIn], SignInAnswer | KeepCallbackOpen | Awaitable[...]]
                              # KeepCallbackOpen() leaves it open; any other return raises SdkError

class ApprovalRequest: tool: ApprovalTool; hook; title; input
class ApprovalTool:
    id: str; name: str
    kind: Literal["builtin", "client", "mcp", "connector", "plugin"] | UnknownValue
    description; input_schema; output_schema
    annotations: ToolAnnotations     # the hints the tool declares; MCP's defaults for the rest
    definition: PythonTool | ClientTool | ToolDefinition | None    # your tool object; for an MCP or connector tool, the tool as its server listed it; .display_title on each
class ToolAnnotations: read_only_hint; destructive_hint; idempotent_hint; open_world_hint
class AllowApproval: scope: Literal["once", "session"] = "once"   # "session": this same call again
class DenyApproval: ...
class SignInAnswer: connected: tuple[str, ...]; denied: tuple[str, ...]   # source ids
class KeepCallbackOpen: ...      # an approval, sign-in or client tool handler's answer that leaves it open

class OpenCallback: id; session_id; turn_id; kind; title
class OpenApproval(OpenCallback): request: ApprovalRequest       # the request on_approval gets
class OpenClientToolCall(OpenCallback): call: ClientToolCall     # a client tool call to answer
class OpenSignIn(OpenCallback): requests: tuple[SignInRequest, ...]   # sources to connect
class SignInRequest: source: Literal["connector", "mcp"] | UnknownValue; id; name
    mode: Literal["connect", "reconnect"] | UnknownValue
class UnknownOpenCallback(OpenCallback): raw: dict               # any other kind
```

Reference: [Approvals](/studio/agents/reference/approvals).
Learn: [Approvals](/studio/agents/learn/agent/approvals).

#### Tools

```python
@agents.tool                       # or @agents.tool(name=, namespace=, title=, description=, input_schema=,
def search(ctx: agents.ToolCallbackContext, /, query: str) -> list[str]: ...   # output_schema=, annotations=, model_access=)
                                   # ctx: optional, positional-only, first
search.tool_definition             # ToolDefinition: name, description, input_schema, output_schema
                                   # search is an agents.PythonTool
                                   # model_access=: an agents.ToolModelAccess, "programmatic" (default) | "direct" | "both"
agent = agents.Agent(tools=[search, plain_function])    # a plain function is a tool too

@agents.client_tool                # a stub, answered through a callback
def get_location(precision: str = "city") -> Location: raise NotImplementedError
                                   # get_location is an agents.ClientTool
@get_location.answer               # typed against the stub; returns an agents.ClientToolAnswer
async def answer_location(precision: str = "city") -> Location: ...
answers = agents.ClientToolAnswers(answer_location, default=handle)   # default: every other client tool call
state = await agent.run("...", on_client_tool=answers)   # also on start_session() and agent.session(id)
async def handle(call: agents.ClientToolCall) -> object: ...

@agents.tool(namespace="billing")  # the tool's id is billing.refund; the default namespace is "client"
def refund(order_id: str) -> agents.ToolResult: ...
raise agents.ToolError("order not found")                 # the model sees this text
return agents.ToolResult.error("order not found")         # the same, as a value
agent = agents.Agent(tools=[refund], tool_errors="hide")  # other exceptions: "hide" (default) | "show" | "raise"

class ToolResult: content; structured_content; is_error; meta
    # content: TextContentBlock, ImageContentBlock, AudioContentBlock,
    #          ResourceLinkContentBlock, EmbeddedResourceContentBlock,
    #          UnknownContentBlock (original_type: a block type added after your SDK version)
    # a block's annotations: ContentAnnotations(audience, priority, last_modified)
class ToolError(Exception): message; structured_content; meta   # the model never sees meta
```

Reference: [Tools](/studio/agents/reference/tools) and [Client tools](/studio/agents/reference/tools#client-tools).
Learn: [Tools](/studio/agents/learn/agent/tools).

#### Contexts

What the SDK passes to your code when it calls it.

```python
class CallbackContext: session: CallbackSession; sandbox   # the shared base
class CallbackSession: id; turn_id
# ctx.sandbox: workspace
#   await ctx.sandbox.execute(command, cwd=, timeout_seconds=, env=) -> SandboxExecutionResult
#   await ctx.sandbox.read_file(path, max_bytes=) -> bytes
#   await ctx.sandbox.write_file(name, content: bytes) -> str
class SandboxExecutionResult: exit_code: int; stdout: str; stderr: str
class HookCallbackContext(CallbackContext): ...    # hook methods
class ToolCallbackContext(CallbackContext): tool_call_id   # tool bodies and client tool answers
class ApprovalCallbackContext(CallbackContext): callback_id   # on_approval; its sandbox is unbound: calling it raises
class SandboxCallbackContext: ...                  # a sandbox hook's on_create and on_destroy
```

Reference: [Hooks and contexts](/studio/agents/reference/hooks-and-contexts).
Learn: [Guardrails](/studio/agents/learn/agent/guardrails).

#### Hooks

A hook method returns `None` to continue, an `agents.hook` result, or a decision.

```python
class Hook:                        # pass subclasses to hooks= or guardrails=
    async def pre_agent_turn(self, ctx: HookCallbackContext, request: hook.PreAgentTurn)
        # -> hook.PreAgentTurnHookContinue | hook.PreAgentTurnHookSkip | skip
    async def post_agent_turn(self, ctx, result: hook.PostAgentTurn)    # -> hook.PostAgentTurnHookAccept
    async def pre_llm_call(self, ctx, invocation: hook.PreLlmCall)
        # -> hook.PreLlmCallHookContinue | hook.PreLlmCallHookSkip | skip
    async def post_llm_call(self, ctx, invocation: hook.PostLlmCall)
        # -> hook.PostLlmCallHookAccept | hook.PostLlmCallHookRetry | hook.PostLlmCallHookReject | retry | reject
    async def pre_tool_call(self, ctx, call: hook.PreToolCall)
        # -> hook.PreToolCallHookContinue | hook.PreToolCallHookSkip | skip
    async def post_tool_call(self, ctx, result: hook.PostToolCall)     # -> hook.PostToolCallHookContinue

# what each method gets, in agents.hook; every one has turn_id
class PreAgentTurn: user_content: list[ContentBlock]
class PreLlmCall: ...
class PostLlmCall: content; text; tool_calls: tuple[ToolCall, ...]; reasoning; finish_reason; usage: agents.TokenUsage | None
class PostAgentTurn: ...           # the same fields as PostLlmCall, for the turn's final answer
class PreToolCall: tool_name; tool_id; tool_call_id; arguments
class PostToolCall(PreToolCall): tool_result: ToolResult   # arguments: as the tool ran with them
hook.PostLlmCallHookAccept(acceptance=hook.ReplaceAssistantContent(content=[agents.TextContentBlock(text="...")]))

agents.skip(reason) -> HookDecision        # pre_tool_call: the model reads reason as the result; pre_agent_turn, pre_llm_call: the turn ends "skipped"
agents.retry(feedback) -> HookDecision     # call the model again with this feedback
agents.reject(reason) -> HookDecision      # end the turn
class HookDecision: kind; message
class agents.TokenUsage: input_tokens; output_tokens; total_tokens; cached_input_tokens; cache_write_tokens; reasoning_tokens

class SandboxHook:                 # pass to a sandbox's hooks=
    async def on_create(self, ctx: SandboxCallbackContext) -> None: ...
    async def on_destroy(self, ctx: SandboxCallbackContext) -> None: ...

agents.pattern.hook.StructuredOutputHook[City](max_retries=2)              # a ready-made hook
agents.pattern.sandbox_hook.GitIdentity(name="Acme Bot", email="bot@acme.com")  # a ready-made sandbox hook
```

In the agent loop of a deployed agent, such as in a `SandboxHook`,
`agents.now()`, `agents.uuid4()`, `agents.random()` (a `random.Random`) and
`await agents.sleep(duration, summary=None)` give the same values when the agent runs the loop again
to resume a session. Tools and `Hook` methods run as recorded steps, outside the part of the loop a
deployed agent replays: there, and in a local run, they are the plain clock, UUID, random and sleep,
and a sleep must end within the step's time limit.

Reference: [Hooks and contexts](/studio/agents/reference/hooks-and-contexts), [Sandboxes](/studio/agents/reference/sandboxes).
Learn: [Guardrails](/studio/agents/learn/agent/guardrails) and [Self-hosted: `mistral agents serve`](/studio/agents/learn/where-it-runs/serve).

#### Other values

```python
class Busy: session_id; active_turn_id: str; turn: Turn    # the running turn
class TurnConflict: session_id; expected_turn_id; active_turn_id
class Answered: session_id; callback_id; answer: AllowApproval | DenyApproval | None   # the answer that counted
    # None for a client tool call or a sign-in, or when the answer that counted could not be read in time
class AlreadySettled: session_id; callback_id
class NotFound: session_id; callback_id

# history entries: frozen
class MessageEntry: id; turn_id; role: Literal["user", "assistant", "system", "context"]; content; text
class ContextMessage(MessageEntry): kind: Literal["input", "capability_source"]; source: str | None   # role="context"
class ToolCallEntry: id; turn_id; tool_call_id; name; arguments
class ToolResultEntry: id; turn_id; tool_call_id; name; content; structured_content; is_error; meta
class UnknownEntry: id; turn_id; type; raw          # an entry of a type added after your SDK version, or one read only as raw data, such as a checkpoint
```

Reference: [Session and Turn](/studio/agents/reference/session-and-turn), [Approvals](/studio/agents/reference/approvals),
[Events and entries](/studio/agents/reference/events-and-entries), [Errors](/studio/agents/reference/errors).
Learn: [History entries](/studio/agents/learn/sessions/history-entries).

#### Events

Every event has `id`, `session_id` and `turn_id`.

```python
class TurnStarted(Event): ...
class TurnUpdated(Event): status: Literal["running", "blocked", "terminated"] | UnknownValue
class TurnEnded(Event): state: Completed | Interrupted | Failed | UnknownOutcome
class CallbackOpened(Event): callback: OpenCallback
class CallbackResolved(Event): callback_id: str
class SessionUpdated(Event): status: Literal["running", "waiting", "terminated"] | UnknownValue
    title: str | None; archived: bool
class EntryAdded(Event): entry: MessageEntry | ToolCallEntry | ToolResultEntry | UnknownEntry       # started, may be partial
class EntryCompleted(Event): entry: MessageEntry | ToolCallEntry | ToolResultEntry | UnknownEntry   # the final entry
class TextDelta(Event): entry_id: str; text: str      # a piece of a message, live only
class ToolCallArgumentsDelta(Event): entry_id: str; json: str   # a piece of a tool call's arguments, live only
class Notice(Event): message; source; details   # for you; the model does not get it
    level: Literal["info", "warning", "error"] | UnknownValue
class UnknownEvent(Event): type: str; raw: dict    # an event type added after your SDK version
```

Reference: [Events and entries](/studio/agents/reference/events-and-entries).
Learn: [Events](/studio/agents/learn/sessions/events).

#### Errors

Every error from the session or the transport is an `agents.AgentsError`. Most classes also keep a
builtin or `httpx` base, so `except LookupError` still works. An `after=` from another session
raises `InvalidCursorError`, a `ValueError`; an error your own approval or sign-in handler raises
reaches you as it is, and so does one a client tool answer or `on_client_tool` handler raises with
`tool_errors="raise"`.

```python
class AgentsError(Exception)
class SdkError(AgentsError, ValueError)                     # an invalid call or setting
class UnsupportedAgentFeatureError(SdkError, RuntimeError)  # a feature this agent's runtime cannot run
class LegacySessionError(UnsupportedAgentFeatureError)      # a session an older version of the platform created: start a new one
class SessionNotFoundError(AgentsError, LookupError)
class SessionIdempotencyConflictError(AgentsError, RuntimeError)   # a repeated key returns its first result; raised only by older deployed agents or a key another caller used
class SessionMessageRejectedError(AgentsError, RuntimeError)   # the session refused the message: fix it, send with a new key
class SessionInstructionsRejectedError(AgentsError, RuntimeError)   # the instructions do not fit: nothing was applied
class TurnNotFoundError(AgentsError, LookupError)
class InvalidCursorError(SdkError)                          # after= is not a position of the session
class SessionBusyError(AgentsError, RuntimeError)           # nothing was applied: retry the same request later
class SessionTerminatedError(AgentsError, RuntimeError)     # the session has ended and takes no more calls
class RemoteAgentDeploymentNotFoundError(AgentsError, RuntimeError)   # the deployment behind the handle is gone
class ObservationLost(AgentsError, RuntimeError)            # the event stream was lost
class OutcomeUnknownError(AgentsError, RuntimeError)        # a request may or may not have landed
class SessionStartupTimeoutError(OutcomeUnknownError)
class SessionInUseError(AgentsError, RuntimeError)          # another process holds a saved session
class SessionConfigMismatchError(AgentsError, RuntimeError) # a saved session, another agent setup
class ClientToolAnswerError(AgentsError, RuntimeError)      # a client tool answer could not be sent
class MistralConnectorNotFoundError(AgentsError, LookupError)   # not raised for connectors=: the session sends a Notice
class UnsupportedSessionProcedureError(AgentsError, RuntimeError)   # this session cannot run the call, such as an upload
class APIStatusError(AgentsError, httpx.HTTPStatusError)
    # AuthenticationError, PermissionDeniedError, RateLimitError, InternalServerError
class APIConnectionError(AgentsError, httpx.TransportError)
class APITimeoutError(APIConnectionError, httpx.TimeoutException)

# a warning, not an error
class ExperimentalWarning(UserWarning)                      # see The experimental layer below
```

Reference: [Errors](/studio/agents/reference/errors).

### The experimental layer

`mistralai.agents.experimental` holds the names that a minor release can change;
[Experimental](/studio/agents/reference/experimental) says how.

### Next

- [CLI reference](/studio/agents/reference/cli): every `agents` command and option.
