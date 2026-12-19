# Connectors and MCP

Source: /studio/agents/learn/agent/connectors

> Connect the agent to external services through Mistral connectors or your own MCP servers.

The agent reaches external services in two ways. **Connectors**, from Mistral's catalog, act as the
user who runs the session. **MCP servers** are servers you reach with a credential you hold. Use a
connector when the catalog has the service. Use your own MCP server when the catalog doesn't have
it, or when the server takes a static key.

### Connectors

Add a connector to the agent by name:

```python
from mistralai import agents

agent = agents.Agent(model="mistral-large-4", connectors=[agents.connector("github_app")])
```

The agent can then call the connector's tools like any other [tool](/studio/agents/learn/agent/tools). The connector
must be:

- **available** on the organization of the user who runs a session against the agent. The user or
  an admin makes it available on [Mistral Studio](https://console.mistral.ai/build/connectors).
- **connected** by the user who runs the session: the user has followed the connection flow, which
  lets the platform act with their permissions in the third-party service.

#### Every connector available to the user

`agents.all_connectors()` selects every connector available to the user who runs the session, when
the session starts:

```python
from mistralai import agents

agent = agents.Agent(model="mistral-large-4", connectors=[agents.all_connectors()])
```

Two users of the same agent therefore get their own connectors. Name the connectors you know the
agent needs, or drop the others with `exclude=`, which takes the names that `agents.connector(...)`
takes. See [`agents.all_connectors`](/studio/agents/reference/connectors-and-mcp#agents-all_connectors) for its
options.

#### Web search

[`agents.pattern.connector.WebSearch()`](/studio/agents/reference/connectors-and-mcp#pattern-connector-websearch)
gives the agent web search and page fetching through Mistral's `web_search` connector. It needs no
sign-in:

```python
from mistralai import agents

agent = agents.Agent(model="mistral-large-4", connectors=[agents.pattern.connector.WebSearch()])
```

#### Sign-in

A connector acts as the user who runs the session. When that user has not connected it, the turn
waits on a **sign-in** until your app answers it: see [Callbacks](/studio/agents/learn/runs/callbacks) and
[Sign-ins](/studio/agents/reference/approvals#sign-ins).

### Bring your own MCP server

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

Output:

```txt
The facebook/react repository is the open-source codebase for React, Meta's JavaScript library for building declarative, component-based user interfaces, containing the core `react` package along with renderers like `react-dom`, the React Compiler, and the build/test/release tooling for the monorepo.
['deepwiki.deepwiki_ask_wiki_question']
```

The key of `mcps=` names the server, and `model_access` sets how the model calls its tools, as for
your own tools; see [Tools](/studio/agents/learn/agent/tools#how-the-model-calls-a-tool).

#### Pass a credential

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
each request, so the credential never enters the session. Where the variable is unset, or holds a
value a header cannot carry, the session starts without that server, behind a notice whose reason is
`credential_unavailable` (see [When a connector or server cannot be used](#when-a-connector-or-server-cannot-be-used)).
A worker refuses to start instead: `mistral agents serve`, `agents run-worker` and a deployed agent's worker.
With `mistral agents deploy`, bind the variable to a workspace secret: see [Pass secrets to the deployed agent](/studio/agents/learn/where-it-runs/deploy#pass-secrets-to-the-deployed-agent).

### When a connector or server cannot be used

If no connector has that name, or a connector fails to load when the session starts, the session
starts without it. The model is told the connector is unavailable, and you get an [`agents.Notice`](/studio/agents/reference/events-and-entries#notice),
such as `Connector 'Lienar' is unavailable: no connector has this name. Did you mean 'linear'?`.
Check its `details["status"]`, not its message: `"unsupported"` means no retry fixes the connector
in this session, and `"unavailable"` means it may recover.

An MCP server that rejects the credential, cannot be reached or never answers does not stop the run. The
session drops that server for the turn, tells the model why, and logs a warning naming the server and the
cause. At the start of each later turn, the session tries to list the server again, less often while it stays
down, without delaying the turn; once the server answers, the session uses it from the next turn. The session
also gives you an `agents.Notice`
for the server, whose `source` is the server's ID and whose `details` carry the `reason`. Continuing the MCP example above, in an async function:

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

Output:

```txt
credential_rejected github_copilot tools are unavailable because the server rejected the credential (MCP request failed: HTTP 401 Unauthorized; the server also accepts OAuth sign-in).
```

[`agents.Notice`](/studio/agents/reference/events-and-entries#notice) lists every `reason`.

When the server also accepts OAuth sign-in, the notice says so:

- If you sent a credential, the reason is `credential_rejected` and the message ends with "the
  server also accepts OAuth sign-in". Most MCP servers say this on every rejected credential, so
  check the credential first.
- If you sent none, the reason is `oauth_required`.

To sign users in to a server with OAuth, add the server as a custom connector on
[Mistral Studio](https://console.mistral.ai/build/connectors), then add it to the agent by name with
`agents.connector(...)`. The connector runs the OAuth sign-in for the user who runs the session.

#### Fail at session start instead

In CI, in tests, or wherever a server that cannot be used is a mistake, set
`AGENTS_SDK_STRICT_SOURCES=1` where you start sessions. Starting a session then raises
`agents.SdkError`, which lists the notice of each connector or MCP server the session would start
without. Printed with its note:

```txt
AGENTS_SDK_STRICT_SOURCES is on, and Session 37495f97-4614-4df0-9e0b-b1a9299d842d started without these sources:
- docs_search tools are unavailable because the server could not be reached (MCP request failed: ConnectError).
Fix them, or turn AGENTS_SDK_STRICT_SOURCES off to start without them.
Session 37495f97-4614-4df0-9e0b-b1a9299d842d was cancelled.
```

The error comes once the session has started, on every host, and the SDK has cancelled the session
by then. A connector the user has not signed in to counts too, so the sign-in does not run. Only the
agent you start is checked, not its subagents. The setting takes `1`, `true`, `yes` or `on`, and is
off by default.

### Next

[Skills](/studio/agents/learn/agent/skills): give the agent long instructions that it loads only when it needs them.
