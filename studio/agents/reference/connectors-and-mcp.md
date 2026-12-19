# Connectors and MCP

Source: /studio/agents/reference/connectors-and-mcp

> Give the agent Mistral connectors and remote MCP servers.

Give the agent Mistral connectors and remote MCP servers.

Guide: [Connectors and MCP](/studio/agents/learn/agent/connectors).

| Name | What it is |
| --- | --- |
| [`agents.connector`](#agents-connector) | Give the agent a Mistral connector by name, such as [`agents.connector("notion")`](#agents-connector). |
| [`Connector`](#connector) | A Mistral connector that the agent uses, as [`agents.connector(name)`](#agents-connector) returns it. |
| [`agents.all_connectors`](#agents-all_connectors) | Give the agent every connector that the user who runs the session has connected. |
| [`AllConnectors`](#allconnectors) | Every connector that the user who runs the session has connected, as of the session's start. |
| [`pattern.connector.WebSearch`](#pattern-connector-websearch) | Give the agent web search and page fetching through Mistral's `web_search` connector. |
| [`RemoteMCP`](#remotemcp) | An MCP server the agent reaches over HTTP, declared under a name in [`Agent(mcps=...)`](/studio/agents/reference/agent#agent). |

### `agents.connector`

```python
def agents.connector(
    name: str,
    *,
    run_as: Literal['auto', 'deployment'] | None = None,
    auto_auth: bool = True,
    credentials_name: str | None = None,
    allow_mcp_ui: bool = False,
) -> Connector
```

Give the agent a Mistral connector by name, such as `agents.connector("notion")`.

The connector uses the connection of the user who runs the session. `run_as="deployment"` uses the connection of the identity the deployment runs with instead; locally, both use your `MISTRAL_API_KEY`. An agent names each connector once, its connectors all use the same `run_as` and `auto_auth`, and it needs programmatic tool calling. Otherwise [`agents.Agent(...)`](/studio/agents/reference/agent#agent) raises an [`agents.SdkError`](/studio/agents/reference/errors#sdkerror) that says how to fix it.

With the default `run_as`, the agent acts as the user who runs the session, so its deployment must be hardened: only the identities pinned to it can run it. `mistral agents serve` and `mistral agents deploy` harden it for you; see [Hardened deployments](/studio/agents/learn/where-it-runs/deploy#hardened-deployments).

A name that matches no connector, or a connector that fails to load, does not stop the session: it starts without that connector, you get an [`agents.Notice`](/studio/agents/reference/events-and-entries#notice), and the SDK logs a warning such as `No Mistral connector is named 'Lienar'. Did you mean 'linear'?`.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="agents.connector.name"></a>`name` | `str` | required | The connector's name, such as `"notion"`. |
| <a id="agents.connector.run_as"></a>`run_as` | `Literal['auto', 'deployment'] \| None` | `None` | Whose connection the connector uses: `"auto"` or `"deployment"`. `None` is `"auto"`. |
| <a id="agents.connector.auto_auth"></a>`auto_auth` | `bool` | `True` | Whether a missing connection starts an authorization flow that asks the user to connect. |
| <a id="agents.connector.credentials_name"></a>`credentials_name` | `str \| None` | `None` | The name of one of the connector's stored credentials, such as `"team"`. `None` leaves the choice to the connectors API. |
| <a id="agents.connector.allow_mcp_ui"></a>`allow_mcp_ui` | `bool` | `False` | Whether MCP app resources the connector's tools declare are shown after their calls. |

### `Connector`

```python
class Connector(
    connector_name: str,
    *,
    run_as: Literal['auto', 'deployment'] | None = None,
    auto_auth: bool = True,
    credentials_name: str | None = None,
    allow_mcp_ui: bool = False,
)
```

A Mistral connector that the agent uses, as [`agents.connector(name)`](#agents-connector) returns it.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Connector.connector_name"></a>`connector_name` | `str` | required | The connector's name, such as `"notion"`. |
| <a id="Connector.run_as"></a>`run_as` | `Literal['auto', 'deployment'] \| None` | `None` | Whose connection the connector uses: `"auto"` or `"deployment"`, as on `connector`. `None` is `"auto"`. |
| <a id="Connector.auto_auth"></a>`auto_auth` | `bool` | `True` | Whether a missing connection starts an authorization flow that asks the user to connect. |
| <a id="Connector.credentials_name"></a>`credentials_name` | `str \| None` | `None` | The name of one of the connector's stored credentials, such as `"team"`. `None` leaves the choice to the connectors API. |
| <a id="Connector.allow_mcp_ui"></a>`allow_mcp_ui` | `bool` | `False` | Whether MCP app resources the connector's tools declare are shown after their calls. |

### `agents.all_connectors`

```python
def agents.all_connectors(
    *,
    exclude: Iterable[str] = (),
    max_connectors: int | None = None,
    auto_auth: bool = True,
    allow_mcp_ui: bool = False,
) -> AllConnectors
```

Give the agent every connector that the user who runs the session has connected.

`exclude` drops connectors by their exact name, as `connector` takes
it. A name that matches none of the user's connectors excludes nothing and logs
a warning naming the closest ones. Leave `max_connectors` unset: it keeps
the first connectors by name, not the ones the task needs. Narrow the set with
`exclude`.

`auto_auth` and `allow_mcp_ui` apply to every discovered connector and
mean what they mean on `connector`. To give one connector its own
`credentials_name` or `allow_mcp_ui`, name it with [`agents.connector(...)`](#agents-connector)
in the same list, and the named declaration wins for that connector. It must keep the
same `auto_auth` and the default `run_as`, or [`agents.Agent(...)`](/studio/agents/reference/agent#agent) raises [`agents.SdkError`](/studio/agents/reference/errors#sdkerror). For example,
this agent gets every connector but Jira, and Notion with the `team` credentials:

```python
agents.Agent(
    model="mistral-large-4",
    connectors=[
        agents.all_connectors(exclude=["jira"]),
        agents.connector("notion", credentials_name="team"),
    ]
)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="agents.all_connectors.exclude"></a>`exclude` | `Iterable[str]` | `()` | Connector names to drop from the set. |
| <a id="agents.all_connectors.max_connectors"></a>`max_connectors` | `int \| None` | `None` | The most discovered connectors the agent mounts, the first by name. Only connectors the user can use count, and a connector you name yourself is never capped away. `None` sets no cap. |
| <a id="agents.all_connectors.auto_auth"></a>`auto_auth` | `bool` | `True` | Whether the agent may ask the user to connect a connector it found unconnected. |
| <a id="agents.all_connectors.allow_mcp_ui"></a>`allow_mcp_ui` | `bool` | `False` | Whether MCP app resources are shown for every discovered connector. |

### `AllConnectors`

```python
class AllConnectors
```

Every connector that the user who runs the session has connected, as of the session's start.

[`agents.all_connectors()`](#agents-all_connectors) returns it. A connector is in the set when it is active in the
user's workspace, has MCP tools, and the user has connected it. With `auto_auth`, the agent
can still find the other connectors and ask the user to connect one.

The set always uses the user's connections: it has no `run_as="deployment"` form.

| Attribute | Type | Description |
| --- | --- | --- |
| `exclude` | `tuple[str, ...]` | Connector names to drop from the set. |
| `max_connectors` | `int \| None` | The most discovered connectors the agent mounts, the first by name. `None` sets no cap. |
| `auto_auth` | `bool` | Whether the agent may ask the user to connect a connector it found unconnected. |
| `allow_mcp_ui` | `bool` | Whether MCP app resources are shown for every discovered connector. |

### Ready-made connectors

#### `pattern.connector.WebSearch`

```python
class WebSearch(Connector)
```

Give the agent web search and page fetching through Mistral's `web_search` connector:

```python
agents.Agent(
    model="mistral-large-4",
    connectors=[agents.all_connectors(), agents.pattern.connector.WebSearch()],
)
```

The agent finds the connector through tool discovery and calls `web_search` to search and
`open_url` to read a page. Like every connector, it needs programmatic tool calling, which is on by
default. The connector needs no sign-in and runs as the session user, so it cannot be combined with
`run_as="deployment"` connectors, and the agent's deployment must be hardened, which `agents deploy`
and `agents serve` do for you. To run the agent without web access, leave it out.

### MCP

#### `RemoteMCP`

```python
class RemoteMCP(
    *,
    url: str,
    auth_header_env_vars: Mapping[str, str] | None = None,
    model_access: ToolModelAccess | None = None,
    disabled_tools: Sequence[str] | None = None,
    startup_timeout_seconds: float | None = None,
    tool_timeout_seconds: float | None = None,
    namespace: str | None = None,
    id: str | None = None,
    name: str | None = None,
)
```

An MCP server the agent reaches over HTTP, declared under a name in [`Agent(mcps=...)`](/studio/agents/reference/agent#agent).

Each of its tools has the ID `<namespace>.<tool name>`, such as `github.create_issue`:
permission rules, approvals and hooks name the tool by it. Two servers of one agent cannot
share a namespace or an `id`, so give each its own key in `mcps=`.

A misspelled keyword raises `TypeError`, and a bad value raises [`SdkError`](/studio/agents/reference/errors#sdkerror) naming the
argument. Defining the agent raises [`SdkError`](/studio/agents/reference/errors#sdkerror) for two servers in one namespace, or for a
namespace that the built-in tools or the SDK's own tools hold.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="RemoteMCP.url"></a>`url` | `str` | required | The server's `http://` or `https://` endpoint. |
| <a id="RemoteMCP.auth_header_env_vars"></a>`auth_header_env_vars` | `Mapping[str, str] \| None` | `None` | Header name to the name of the environment variable that holds the header's full value, read where the agent runs. |
| <a id="RemoteMCP.model_access"></a>`model_access` | `ToolModelAccess \| None` | `None` | How the model reaches the server's tools, an [`agents.ToolModelAccess`](/studio/agents/reference/tools#toolmodelaccess): `"direct"`, `"programmatic"` or `"both"`. Unset, it is `"direct"` for an agent without programs and `"programmatic"` otherwise. |
| <a id="RemoteMCP.disabled_tools"></a>`disabled_tools` | `Sequence[str] \| None` | `None` | The server's own names of tools to leave out. |
| <a id="RemoteMCP.startup_timeout_seconds"></a>`startup_timeout_seconds` | `float \| None` | `None` | How long listing the server's tools may take. Defaults to 30. |
| <a id="RemoteMCP.tool_timeout_seconds"></a>`tool_timeout_seconds` | `float \| None` | `None` | How long one tool call may take. Defaults to 300. |
| <a id="RemoteMCP.namespace"></a>`namespace` | `str \| None` | `None` | The namespace of the server's tools. Defaults to its key in `mcps`. |
| <a id="RemoteMCP.id"></a>`id` | `str \| None` | `None` | The server's ID, which [`Notice.source`](/studio/agents/reference/events-and-entries#notice) and [`ContextMessage.source`](/studio/agents/reference/events-and-entries#contextmessage) give for it. Defaults to its key in `mcps`. |
| <a id="RemoteMCP.name"></a>`name` | `str \| None` | `None` | The server's name in the messages the model gets about it, such as when its tools cannot be used. Defaults to its key in `mcps`. |
