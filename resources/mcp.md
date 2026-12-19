# MCP

Source: /resources/mcp

> Connect any MCP client to Mistral Studio with your API key.

The Mistral MCP server connects an AI agent to your Studio workspace over the [Model Context Protocol](https://modelcontextprotocol.io). It exposes your workspace as MCP tools and authenticates each request with your Mistral API key.

Use it from wherever your agent runs: a coding CLI, an IDE, a desktop assistant, or your own application.

| | |
|---|---|
| **Endpoint** | `https://api.mistral.ai/mcp` |
| **Transport** | Streamable HTTP |
| **Authentication** | `Authorization: Bearer <MISTRAL_API_KEY>` |

### Before you begin

- A Mistral [API key](/admin/identity-access/api-keys). Keys are workspace-scoped, so the agent gets the access that key already has.
- An MCP client that supports the streamable HTTP transport and static request headers.

Export the key in the environment that launches your client:

```bash
export MISTRAL_API_KEY="your_api_key"
```

### Connect a client

**Vibe Code CLI**

```bash
vibe mcp add mistralai \
  --url https://api.mistral.ai/mcp \
  --transport streamable-http \
  --api-key-env MISTRAL_API_KEY
```

This writes the entry to `~/.vibe/config.toml`:

```toml
[[mcp_servers]]
name = "mistralai"
transport = "streamable-http"
url = "https://api.mistral.ai/mcp"

[mcp_servers.auth]
type = "static"
api_key_env = "MISTRAL_API_KEY"
```

The configuration stores the variable name and the environment holds the key. Run `/mcp mistralai` in a session to list the tools. See [MCP servers](/vibe/code/cli/mcp-servers) for permissions and tool filtering.

**Claude Code**

```bash
claude mcp add --transport http mistral https://api.mistral.ai/mcp \
  --header 'Authorization: Bearer ${MISTRAL_API_KEY}'
```

Run `/mcp` to check the connection.

**Codex**

```bash
codex mcp add mistral \
  --url https://api.mistral.ai/mcp \
  --bearer-token-env-var MISTRAL_API_KEY
```

This writes the entry to `~/.codex/config.toml`:

```toml
[mcp_servers.mistral]
url = "https://api.mistral.ai/mcp"
bearer_token_env_var = "MISTRAL_API_KEY"
```

Run `codex mcp list` to check the connection.

**Other clients**

Clients such as Cursor read a JSON block:

```json
{
  "mcpServers": {
    "mistral": {
      "type": "http",
      "url": "https://api.mistral.ai/mcp",
      "headers": {
        "Authorization": "Bearer ${MISTRAL_API_KEY}"
      }
    }
  }
}
```

Each client has its own config path and its own rules for expanding `${...}`. Check its documentation, then reload the client and open its tool list to check the connection.

**curl**

Probe the endpoint to confirm the key works. The server replies as a server-sent event stream:

```bash
curl https://api.mistral.ai/mcp \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{
    "jsonrpc": "2.0",
    "id": 1,
    "method": "tools/list",
    "params": {}
  }'
```

### What the server exposes

The server groups its tools by Studio capability.

| Capability | What an agent can do |
|---|---|
| **Apps** | List your apps, read an app's modules, environments, and running versions, read deploy runs and module or gateway logs, redeploy or roll back a module to a version it already ran, and publish or unpublish an app in the catalog. Env var values are never returned, only their names. |
| **[Billing](/admin/billing-usage/subscriptions)** | Read your organization's plan, what is left of its included API and Vibe budgets, and its pay-as-you-go spend against its monthly overage spending cap. |
| **[Connectors](/studio/connectors)** | List your connectors, read their details and the tools each one exposes, list their credentials, send a test request through a connector, and link to the Studio page that adds a connector. Secret values are never returned. |
| **Documentation** | Search docs.mistral.ai and read its pages as Markdown. |
| **[Evaluations](/studio/observability/evaluations)** | Manage evaluation projects, evaluations, and datasets, read runs, records, and run statistics, and follow optimizations. |
| **[Knowledge](/studio/search/knowledge)** | List, create, update, run, cancel, and delete knowledge bases, follow a run's state, read a knowledge base's pages, share it with the workspace or make it private, and publish or unpublish it in Vibe Work. |
| **[Libraries](/studio/search/libraries)** | List, create, and delete document libraries, add or remove documents, and manage who can access a library. Document contents are never returned. |
| **[Observability](/studio/observability/traces)** | Search and aggregate traces, spans, and logs from your applications, open a single trace or span, and manage scorers and live evaluations. |
| **Organization** | Identify your user, organization, and workspace, look up workspace members, and resolve a name to a user ID. |
| **[Prompts](/studio/prompts-and-skills)** | List prompts, read a version by number or alias, and write a new version. |
| **[Search](/studio/search/search-index)** | List, create, update, and delete search indexes, and list an index's ingestion runs. |
| **[Secrets](/studio/secrets)** | List secrets, read a secret's metadata and versions, delete a secret or some of its versions, and restore a deleted version. Secret values are never returned. |
| **[Skills](/studio/prompts-and-skills/create-a-skill)** | Browse the same Skill catalog as Studio, read a Skill and its files, write a new version, change sharing, or delete a Skill. |
| **[Workflows](/studio/workflows)** | List and archive workflows, deploy and stop managed workflows, start and signal executions, read events and logs, and manage schedules. |

Apps, Evaluations, Observability, and Secrets tools appear only for workspaces where those features are turned on. The server lists the tools available to your key, so ask your client for its tool list, or call `tools/list`. Each tool describes its own arguments.

### Access and permissions

Every call uses your API key's permissions.

Some tools write: they create, change, or delete resources in your workspace. Configure per-tool approval in your client so you can review those calls before they run.

### Next steps

- [Create a Skill in Studio](/studio/prompts-and-skills/create-a-skill) to give the agent something to work with.
- [Build a workflow](/studio/workflows/quickstarts) that the agent can deploy and run.
- [MCP servers in the Vibe Code CLI](/vibe/code/cli/mcp-servers) for per-tool permissions and filtering.
- [API keys](/admin/identity-access/api-keys) to create and rotate the key you connect with.
