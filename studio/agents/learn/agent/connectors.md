# Connectors and MCP

The agent calls external services through **connectors**, services from Mistral's connector catalog
that act as the user who runs the session, and through **MCP servers** that you reach with a
credential you hold. Use a connector when the catalog has the service; use your own MCP server when
it does not, or when the server takes a static credential, such as an API key.

## Connectors

Add a connector to the agent by name:

```python
from mistralai import agents

agent = agents.Agent(model="mistral-large-4", connectors=[agents.connector("github")])
```

The agent can then call the connector's tools like any other [tool](/studio/agents/learn/agent/tools). The connector
must be:

- **available** on the organization of the user who runs a session against the agent. The user or
  an admin makes it available on [Mistral Studio](https://console.mistral.ai/build/connectors).
- **connected** by the user who runs the session: the user has followed the connection flow, which
  lets the platform act with their permissions in the third-party service.

If no connector has that name, or a connector fails to load when the session starts, the session
starts without it. The model is told the connector is unavailable, and you get an `agents.Notice`,
such as `Connector 'Lienar' is unavailable: no connector has this name. Did you mean 'linear'?`.
Check its `details["status"]`, not its message: `"unsupported"` means no retry fixes the connector
in this session, and `"unavailable"` means it may recover.

### Every connector available to the user

`agents.all_connectors()` selects every connector available to the user who runs the session, when
the session starts:

```python
from mistralai import agents

agent = agents.Agent(model="mistral-large-4", connectors=[agents.all_connectors()])
```

Two users of the same agent therefore get their own connectors. Name the connectors you know the
agent needs, or drop the others with `exclude=`. See
[`agents.all_connectors`](/studio/agents/reference/connectors-and-mcp#agents.all_connectors) for its
options.

### Sign-in

A connector acts as the user who runs the session. When that user has not connected it, the turn
waits on a **sign-in** until your app answers it: see [Callbacks](/studio/agents/learn/runs/callbacks) and
[Sign-ins](/studio/agents/reference/approvals#sign-ins).

## Bring your own MCP server

Declare the server yourself in `mcps=` when it takes a static credential that you, the developer,
hold:

```python
import asyncio

from mistralai import agents

agent = agents.Agent(
    model="mistral-large-4",
    mcps={"deepwiki": agents.RemoteMCP(url="https://mcp.deepwiki.com/mcp", model_access="direct")},
)

async def main() -> None:
    result = await agent.run("In one sentence, what is the GitHub repository facebook/react about? Use deepwiki.")
    if isinstance(result, agents.Completed):
        print(result.text)
        print([call.name for call in result.tool_calls])

asyncio.run(main())
```

```output
The facebook/react repository is the open-source codebase for React, Meta's JavaScript library for building declarative, component-based user interfaces, containing the core `react` package along with renderers like `react-dom`, the React Compiler, and the build/test/release tooling for the monorepo.
['deepwiki.deepwiki_ask_wiki_question']
```

The key of `mcps=` names the server, and `model_access` sets how the model calls its tools, as for
your own tools; see [Tools](/studio/agents/learn/agent/tools#model-access).

### Pass a credential

`auth_header_env_vars` maps a **header name** to the **name of an environment variable** that holds
the header's complete value:

```python
from mistralai import agents

agent = agents.Agent(
    model="mistral-large-4",
    mcps={
        "github_copilot": agents.RemoteMCP(
            url="https://api.githubcopilot.com/mcp/",
            auth_header_env_vars={"Authorization": "GITHUB_MCP_TOKEN"},  # GITHUB_MCP_TOKEN="Bearer ghp_..."
        )
    },
)
```

You pass the variable's name, never its value. The SDK reads the variable where the agent runs, on
each request, so the credential never enters the session. A missing variable fails before any
session starts. With `agents deploy`, bind it to a workspace secret: see
[Deploy](/studio/agents/learn/where-it-runs/deploy#secrets).

### When a server cannot be used

A server that rejects the credential, cannot be reached or never answers does not stop the run. The
session drops that server for the turn, tells the model why, and logs a warning naming the server and the
cause. The session retries the server before later turns, with backoff after repeated failures.
The session also gives you an [`agents.Notice`](/studio/agents/learn/sessions/events#event-types) for the server, whose
`source` is the server's ID (its key in `mcps` unless you set `id=`) and whose `details` carry the
`reason`. Continuing the example above, in an async function:

```python
session = await agent.start_session()
await session.run("Find my open pull requests.")

async for event in session.iter_events():
    if isinstance(event, agents.Notice) and event.source == "github_copilot":
        print(event.details["reason"], event.message)
    if isinstance(event, agents.TurnEnded):
        break
await session.cancel()
```

```output
credential_rejected github_copilot tools are unavailable because the server rejected the credential (MCP request failed: HTTP 401 Unauthorized).
```

`reason` is one of `credential_rejected` (HTTP 401 or 403), `credential_unavailable`, `unreachable`,
`timeout`, `invalid_catalog` or `request_failed`. A failure of another kind gives a notice without a
`reason`.

## Common issues

| You see | Fix |
| --- | --- |
| A notice: `Connector 'Lienar' is unavailable: no connector has this name. Did you mean 'linear'?` | Use the suggested name. |
| `agent.run()` returns `Blocked` on an `agents.OpenSignIn` callback | Answer the sign-in, or connect the connector on [Mistral Studio](https://console.mistral.ai/build/connectors) and run again. |
| `MCP sources cannot authenticate: github_copilot needs GITHUB_MCP_TOKEN. ...` | Set the variable where the agent runs: in your shell, or in your deployment's environment. |

## Next

[Skills](/studio/agents/learn/agent/skills): give the agent long instructions that it loads only when it needs them.
