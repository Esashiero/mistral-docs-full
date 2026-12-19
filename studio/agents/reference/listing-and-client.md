# Listing, Client and local runtime

Source: /studio/agents/reference/listing-and-client

> List the sessions of a host, hold your own connection settings in a `Client`, and scope the local sessions of a program.

List the sessions of a host, hold your own connection settings in a [`Client`](#client), and scope the local sessions of a program.

Guides: [Run modes](/studio/agents/learn/where-it-runs), [Local: in your process](/studio/agents/learn/where-it-runs/local-runtime) and [Session statuses](/studio/agents/learn/where-it-runs/session-lifecycle#session-statuses).

| Name | What it is |
| --- | --- |
| [`agents.list_sessions`](#agents-list_sessions) | Iterate over the sessions of a host, newest first, reading pages as they are needed. |
| [`SessionInfo`](#sessioninfo) | One session found in a listing. |
| [`Termination`](#termination) | How a session ended: one class for each outcome, and [`UnknownTermination`](#unknowntermination) for an outcome added after your SDK version. |
| [`CompletedTermination`](#completedtermination) | The session completed. |
| [`CancelledTermination`](#cancelledtermination) | The session was cancelled. |
| [`FailedTermination`](#failedtermination) | The session failed. |
| [`UnknownTermination`](#unknowntermination) | The session ended with an outcome added after your SDK version, such as `"future_outcome"`. |
| [`Client`](#client) | A connection to the Mistral API with one API key. |
| [`UnknownValue`](#unknownvalue) | A value added after your SDK version, such as a turn status `"paused"`. |
| [`agents.local_runtime`](#agents-local_runtime) | Return the local runtime of the running event loop, for the calls on local sessions only. |
| [`LocalRuntime`](#localruntime) | The local runtime of the running event loop: the one that `agent.run` and `agent.start_session` use for local agents. |

### `agents.list_sessions`

```python
def agents.list_sessions(
    *,
    host: Literal['deployed', 'local'] = 'deployed',
    scope: Literal['roots', 'children', 'tree'] = 'roots',
    root: str | None = None,
    parent: str | None = None,
    status: Literal['running', 'waiting', 'terminated'] | None = None,
    limit: int | None = None,
    client: Client | None = None,
) -> AsyncIterator[SessionInfo]
```

Iterate over the sessions of a host, newest first, reading pages as they are needed.

`scope="roots"` (the default) lists root sessions, `scope="children", parent=id` the
direct subagents of a session, and `scope="tree", root=id` a root session and all its
subagents. `status=` keeps only the sessions in that status. `limit=` stops after that
many sessions. Archived sessions are not listed.

`host="deployed"` (the default) lists the sessions of your deployed agents that your API key
started, through `client`. Without one, a default [`agents.Client()`](#client) is used: the API key and
URLs come from the environment, and a missing `MISTRAL_API_KEY` raises [`SdkError`](/studio/agents/reference/errors#sdkerror) at the
call. `list_sessions(client=client)` is `client.list_sessions()`. `host="local"` lists the
sessions of this event loop's local runtime, as [`agents.local_runtime().list_sessions()`](#agents-local_runtime) does, and
takes no `client`.

A `root=` or `parent=` that is not a UUID raises [`SdkError`](/studio/agents/reference/errors#sdkerror) at the call. One that names no
session there raises [`SessionNotFoundError`](/studio/agents/reference/errors#sessionnotfounderror), a `LookupError`, whose `session_id` is that
ID, and so does a subagent as the `root=` of `scope="tree"`, for both `host` values. Any other wrong
argument raises [`SdkError`](/studio/agents/reference/errors#sdkerror) at the call too.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="agents.list_sessions.host"></a>`host` | `Literal['deployed', 'local']` | `'deployed'` | `"deployed"` for the sessions of your deployed agents that your API key started, `"local"` for the sessions of this event loop's local runtime. |
| <a id="agents.list_sessions.scope"></a>`scope` | `Literal['roots', 'children', 'tree']` | `'roots'` | `"roots"` for root sessions, `"children"` for the direct subagents of `parent`, or `"tree"` for `root` and all its subagents. |
| <a id="agents.list_sessions.root"></a>`root` | `str \| None` | `None` | The root session of `scope="tree"`. |
| <a id="agents.list_sessions.parent"></a>`parent` | `str \| None` | `None` | The session whose subagents `scope="children"` lists. |
| <a id="agents.list_sessions.status"></a>`status` | `Literal['running', 'waiting', 'terminated'] \| None` | `None` | Keeps only the sessions in that status. |
| <a id="agents.list_sessions.limit"></a>`limit` | `int \| None` | `None` | Stops after that many sessions. `None` lists them all. |
| <a id="agents.list_sessions.client"></a>`client` | `Client \| None` | `None` | The client of a deployed listing. Defaults to a client configured from the environment, as [`agents.Client()`](#client) is, that opens and closes one connection per page. |

### `SessionInfo`

```python
class SessionInfo(
    *,
    id: str,
    parent_id: str | None,
    root_id: str,
    title: str | None,
    status: Literal['running', 'waiting', 'terminated'] | UnknownValue,
    created_at: datetime,
    updated_at: datetime,
    archived_at: datetime | None,
    termination: Termination | None,
)
```

One session found in a listing. The times are in UTC.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="SessionInfo.id"></a>`id` | `str` | required | The session's ID. |
| <a id="SessionInfo.parent_id"></a>`parent_id` | `str \| None` | required | The parent session of a subagent, or `None` for a root session. |
| <a id="SessionInfo.root_id"></a>`root_id` | `str` | required | The root session of its tree, its own `id` for a root. |
| <a id="SessionInfo.title"></a>`title` | `str \| None` | required | The session's title, or `None` when it has none yet. |
| <a id="SessionInfo.status"></a>`status` | `Literal['running', 'waiting', 'terminated'] \| UnknownValue` | required | `"running"` while a turn is active, `"waiting"` when no turn is, `"terminated"` once the session has ended, or an [`UnknownValue`](#unknownvalue) for a status added after your SDK version, such as `"paused"`. |
| <a id="SessionInfo.created_at"></a>`created_at` | `datetime` | required | When the session was created. |
| <a id="SessionInfo.updated_at"></a>`updated_at` | `datetime` | required | When the session last changed. |
| <a id="SessionInfo.archived_at"></a>`archived_at` | `datetime \| None` | required | When the session was archived. A listing gives unarchived sessions only, so it is `None` in every listed record. |
| <a id="SessionInfo.termination"></a>`termination` | `Termination \| None` | required | How the session ended, or `None` until it has. |

### `Termination`

```python
type Termination = (
    CompletedTermination
    | CancelledTermination
    | FailedTermination
    | UnknownTermination
)
```

How a session ended: one class for each outcome, and [`UnknownTermination`](#unknowntermination) for an outcome added
after your SDK version.

### `CompletedTermination`

```python
class CompletedTermination(
    *,
    stop_reason: Literal['iteration_limit', 'skipped', 'rejected', 'output_limit', 'repeated_tool_failure'] | UnknownValue | None = None,
)
```

The session completed.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="CompletedTermination.stop_reason"></a>`stop_reason` | `Literal['iteration_limit', 'skipped', 'rejected', 'output_limit', 'repeated_tool_failure'] \| UnknownValue \| None` | `None` | `"iteration_limit"` when it reached its iteration limit, `"skipped"` when a hook skipped its work, `"rejected"` when a `post_llm_call` or `post_agent_turn` hook rejected the reply, `"output_limit"` when the model's last reply stopped at the output token limit, `"repeated_tool_failure"` (**Experimental**, with [`Agent(max_identical_tool_failures=)`](/studio/agents/reference/agent#agent) or [`AgentSettings.max_identical_tool_failures`](/studio/agents/reference/agent-settings#agentsettings)) when the same tool call failed the same way too many times in a row, `None` when it ended normally, and an [`UnknownValue`](#unknownvalue) for a stop reason added after your SDK version. Always `None` in a deployed session's record: read the reason in the turn's [`Completed.stop_reason`](/studio/agents/reference/turn-records#completed). |

### `CancelledTermination`

```python
class CancelledTermination(*, cause: str | None = None)
```

The session was cancelled.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="CancelledTermination.cause"></a>`cause` | `str \| None` | `None` | `"lifetime_limit"` or `"idle_limit"` when it reached one of its limits, `None` when a client cancelled it, or a cause added after your SDK version. |

### `FailedTermination`

```python
class FailedTermination(*, error: ProtocolError)
```

The session failed.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="FailedTermination.error"></a>`error` | `ProtocolError` | required | The error the session ended with, a [`ProtocolError`](/studio/agents/reference/turn-records#protocolerror). |

### `UnknownTermination`

```python
class UnknownTermination(*, outcome: str, raw: dict[str, JsonValue] = {})
```

The session ended with an outcome added after your SDK version, such as `"future_outcome"`.

Leave a `case` for this record, so your code still runs when outcomes are added.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="UnknownTermination.outcome"></a>`outcome` | `str` | required | The outcome, such as `"future_outcome"`. |
| <a id="UnknownTermination.raw"></a>`raw` | `dict[str, JsonValue]` | `{}` | The termination, unparsed. |

### `Client`

```python
class Client(
    *,
    api_key: str | None = None,
    server_url: str | None = None,
    agents_url: str | None = None,
    async_client: httpx.AsyncClient | None = None,
    content_encryption_key: str | None = None,
    content_encryption_previous_key: str | None = None,
)
```

A connection to the Mistral API with one API key. Every call is async.

`api_key` defaults to `MISTRAL_API_KEY`; with no key from either, `Client()` raises
[`SdkError`](/studio/agents/reference/errors#sdkerror).
`server_url` is the Mistral API root: `MISTRAL_API_URL`, else `https://api.mistral.ai`.
`agents_url` is the URL of the agents endpoints of the Mistral API, by default the API root +
`/v2/agents`, so one URL is enough for another cloud. On an on-premises Mistral platform, its operator may set
`AGENTS_SDK_DEPLOY_CONTROL_PLANE_URL` instead, which applies when `server_url` is not given.

`async_client` is your own `httpx.AsyncClient` for the requests, as in `mistralai.Mistral`;
its timeouts and connection limits apply, and the client never closes it. Without it, the client
opens its own connection pool at its first call, and `await client.aclose()` or the end of
`async with agents.Client() as client:` closes it. Creating a client sends nothing and needs no
event loop. Its own pool serves one event loop: a call from a later one (a second
`asyncio.run`) opens a new pool, and a call while another thread's event loop still uses it
raises [`SdkError`](/studio/agents/reference/errors#sdkerror). `aclose` closes the pool of the event loop it runs in, so call it in the
loop that used the client last. An `async_client` also serves one event loop. Agents loaded
with [`Agent.load_from(client=client)`](/studio/agents/reference/agent#agent-load_from) and their sessions send their requests through the
client; once it is closed, they raise [`SdkError`](/studio/agents/reference/errors#sdkerror).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Client.api_key"></a>`api_key` | `str \| None` | `None` | The Mistral API key. `None` reads `MISTRAL_API_KEY`. |
| <a id="Client.server_url"></a>`server_url` | `str \| None` | `None` | The Mistral API root. `None` reads `MISTRAL_API_URL`, else `https://api.mistral.ai`. |
| <a id="Client.agents_url"></a>`agents_url` | `str \| None` | `None` | The URL of the agents endpoints of the Mistral API. `None` uses the API root + `/v2/agents`, or `AGENTS_SDK_DEPLOY_CONTROL_PLANE_URL` when it is set and `server_url` is not given. |
| <a id="Client.async_client"></a>`async_client` | `httpx.AsyncClient \| None` | `None` | Your own `httpx.AsyncClient` for the requests; the client never closes it. `None` opens the client's own connection pool at its first call. |
| <a id="Client.content_encryption_key"></a>`content_encryption_key` | `str \| None` | `None` | **Experimental**: warns [`ExperimentalWarning`](/studio/agents/reference/errors#experimentalwarning) the first time it is given. The hex key of encrypted sessions, the same as the agent's, deployed or run by `agents serve`: every session started through this client is encrypted, and the client decrypts what it reads. A key that is not a hex AES key of 16, 24 or 32 bytes raises [`SdkError`](/studio/agents/reference/errors#sdkerror) here. A session that is not encrypted is refused with [`experimental.SessionEncryptionMismatchError`](/studio/agents/reference/experimental#experimental-sessionencryptionmismatcherror) before anything is sent to it. The client also refuses what the Agents API would store in clear: a session title, a file upload, and `agent=` settings other than `model`, `reasoning_effort`, `additional_instructions` (encrypted) and `concurrent_child_turn_limit`. An interrupt or cancel sends the default reason, which the Agents API would otherwise store in clear. A value the key cannot decrypt raises [`experimental.SessionDecryptionError`](/studio/agents/reference/experimental#experimental-sessiondecryptionerror). A deployed agent, or one `agents serve` runs, that has no key refuses the start with [`UnsupportedAgentFeatureError`](/studio/agents/reference/errors#unsupportedagentfeatureerror). The client reads no environment variable for its keys. `None` starts plain sessions. |
| <a id="Client.content_encryption_previous_key"></a>`content_encryption_previous_key` | `str \| None` | `None` | **Experimental**, and warns as `content_encryption_key` does. The hex key before a rotation, which only decrypts what it encrypted. It needs `content_encryption_key`, else [`SdkError`](/studio/agents/reference/errors#sdkerror); a malformed key raises [`SdkError`](/studio/agents/reference/errors#sdkerror) too. |

| Attribute | Type | Description |
| --- | --- | --- |
| `server_url` | `str` | The Mistral API root. |
| `agents_url` | `str` | The URL of the agents endpoints of the Mistral API. |

#### `Client.list_sessions`

```python
def list_sessions(
    *,
    scope: Literal['roots', 'children', 'tree'] = 'roots',
    root: str | None = None,
    parent: str | None = None,
    status: Literal['running', 'waiting', 'terminated'] | None = None,
    limit: int | None = None,
) -> AsyncIterator[SessionInfo]
```

Iterate over the deployed sessions of this client's API key, newest first.

The keywords are those of [`agents.list_sessions`](#agents-list_sessions). Pages are read through this client's
connection pool as you iterate.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Client.list_sessions.scope"></a>`scope` | `Literal['roots', 'children', 'tree']` | `'roots'` | `"roots"` for root sessions, `"children"` for the direct subagents of `parent`, or `"tree"` for `root` and all its subagents. |
| <a id="Client.list_sessions.root"></a>`root` | `str \| None` | `None` | The root session of `scope="tree"`. |
| <a id="Client.list_sessions.parent"></a>`parent` | `str \| None` | `None` | The session whose subagents `scope="children"` lists. |
| <a id="Client.list_sessions.status"></a>`status` | `Literal['running', 'waiting', 'terminated'] \| None` | `None` | Keeps only the sessions in that status. |
| <a id="Client.list_sessions.limit"></a>`limit` | `int \| None` | `None` | Stops after that many sessions. `None` lists them all. |

#### `Client.aclose`

```python
async def aclose() -> None
```

Close the client's own connection pool. A given `async_client` stays open.

### Unknown values

#### `UnknownValue`

```python
class UnknownValue(text: str)
```

A value added after your SDK version, such as a turn status `"paused"`.

A field that can get new values, such as [`TurnUpdated.status`](/studio/agents/reference/events-and-entries#turnupdated), is typed as its known values
or `UnknownValue`. `text` is the value as Mistral sent it, and `str(value)` gives it too.
It is not a `str`, so a type checker still flags a typo in a known value.

Use it to log or to fall back, never to match on its text: once a later SDK knows the value,
it reads as the plain string, and `case agents.UnknownValue(text="paused")` stops matching
with no error. `str(status) == "paused"` matches before and after.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="UnknownValue.text"></a>`text` | `str` | required | The value as Mistral sent it, such as `"paused"`. |

### Local runtime

#### `agents.local_runtime`

```python
def agents.local_runtime(
    *,
    program_timeout_seconds: float | None = None,
    journal_factory: Callable[[str], experimental.JsonFileSessionJournal] | None = None,
    event_log_directory: Path | str | None = None,
) -> LocalRuntime
```

Return the local runtime of the running event loop, for the calls on local sessions only.

`program_timeout_seconds` sets the time budget of each program, the code the model runs with
`run_typescript`, in every local session of the event loop. It defaults to 60 seconds and
must be greater than 0 and at most 4 hours (14400 seconds). It applies when the `async
with` block is entered, and the budget is fixed when the loop's runtime starts, so enter the
block before the first local session: `async with
agents.local_runtime(program_timeout_seconds=600):`. Entering the block while the runtime
runs with another budget raises [`SdkError`](/studio/agents/reference/errors#sdkerror). `list_sessions()` neither sets nor checks the budget.

The outermost block's exit ends and frees the sessions of the runtime: a later call on one raises
[`SessionTerminatedError`](/studio/agents/reference/errors#sessionterminatederror). Each event loop remembers the newest 10,000 sessions freed this way;
a call on an older one raises [`SessionNotFoundError`](/studio/agents/reference/errors#sessionnotfounderror) instead.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="agents.local_runtime.program_timeout_seconds"></a>`program_timeout_seconds` | `float \| None` | `None` | The time budget, in seconds, of each program the model runs with `run_typescript`. Defaults to 60 seconds. |
| <a id="agents.local_runtime.journal_factory"></a>`journal_factory` | `Callable[[str], experimental.JsonFileSessionJournal] \| None` | `None` | **Experimental**; see [`experimental.JsonFileSessionJournal`](/studio/agents/reference/experimental#experimental-jsonfilesessionjournal). |
| <a id="agents.local_runtime.event_log_directory"></a>`event_log_directory` | `Path \| str \| None` | `None` | **Experimental**, as the log's format may change; passing it warns [`ExperimentalWarning`](/studio/agents/reference/errors#experimentalwarning) once per process. Appends each committed event of every local session of the event loop, subagents included, as one JSON line to `<event_log_directory>/<session id>/events.jsonl`; the file stays after the process stops. Fixed when the loop's runtime starts: entering the block while the runtime runs with another directory raises [`SdkError`](/studio/agents/reference/errors#sdkerror). Defaults to `None`: no file is written. |

#### `LocalRuntime`

```python
class LocalRuntime
```

The local runtime of the running event loop: the one that `agent.run` and
`agent.start_session` use for local agents.

Getting it starts nothing. Each call reaches the runtime of the event loop it runs in, so it
must run inside one. Two `asyncio.run` calls have two runtimes, which share no session.

`async with agents.local_runtime() as runtime:` starts the runtime if it has not started, and
its exit stops every session of that runtime: running turns, subagents and sandboxes.
The exit frees the stopped sessions: a read or command on one then raises
[`SessionTerminatedError`](/studio/agents/reference/errors#sessionterminatederror). With `journal_factory`, a new block with the same journals
continues them. The next local call starts a new runtime. In a nested block, only the outermost
exit stops them.

While the block is open, no session is closed for being idle: a session that no client holds,
such as the session of an `agent.run` that returned, keeps its sandbox and can be driven
again until the block exits or `session.cancel()`. Outside a block, such a session ends once
it is idle, and frees its sandbox.

| Attribute | Type | Description |
| --- | --- | --- |
| `program_timeout_seconds` | `float` | The time budget, in seconds, of each program that the model runs with `run_typescript` in a local session of this event loop. It is the budget of the loop's runtime, or 60 seconds while it has not started, as the next local session would get. The `program_timeout_seconds` given to [`agents.local_runtime`](#agents-local_runtime) applies when the `async with` block is entered. |

##### `LocalRuntime.list_sessions`

```python
def list_sessions(
    *,
    scope: Literal['roots', 'children', 'tree'] = 'roots',
    root: str | None = None,
    parent: str | None = None,
    status: Literal['running', 'waiting', 'terminated'] | None = None,
    limit: int | None = None,
) -> AsyncIterator[SessionInfo]
```

Iterate over the sessions of this runtime, newest first.

The arguments are those of [`agents.list_sessions`](#agents-list_sessions). An ended session is listed as
`"terminated"` until the event loop stops. Listing starts nothing: before the runtime
starts, it lists no session.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="LocalRuntime.list_sessions.scope"></a>`scope` | `Literal['roots', 'children', 'tree']` | `'roots'` | `"roots"` for root sessions, `"children"` for the direct subagents of `parent`, or `"tree"` for `root` and all its subagents. |
| <a id="LocalRuntime.list_sessions.root"></a>`root` | `str \| None` | `None` | The root session of `scope="tree"`. |
| <a id="LocalRuntime.list_sessions.parent"></a>`parent` | `str \| None` | `None` | The session whose subagents `scope="children"` lists. |
| <a id="LocalRuntime.list_sessions.status"></a>`status` | `Literal['running', 'waiting', 'terminated'] \| None` | `None` | Keeps only the sessions in that status. |
| <a id="LocalRuntime.list_sessions.limit"></a>`limit` | `int \| None` | `None` | Stops after that many sessions. `None` lists them all. |
