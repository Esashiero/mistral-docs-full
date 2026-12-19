# Quickstart: add a connector

In this quickstart, you register the public DeepWiki MCP server as a connector, connect it, list the tools it exposes, and call one of them directly. It takes about 10 minutes.

A connector is a registered MCP server. After you connect it, you can call its tools directly, or let a model pick them in a conversation or an agent. For more, see [Connectors](/studio/connectors/overview).

## Before you begin

- A Mistral API key, exported as `MISTRAL_API_KEY`. To create one, see [Create your first API key](/getting-started/quickstarts/studio/activate-and-generate-api-key).
- If you don't use curl, the Python SDK `mistralai` 3.0 or later (`uv add mistralai`), or the TypeScript SDK `@mistralai/mistralai`.
- An API key with the `Private and shared connectors` [Connector access scope](/admin/identity-access/api-keys#api-key-scope), because this page creates a private connector. The default scope, `Shared connectors only`, doesn't give access to private connectors.

You don't need administrator rights: this page creates a `private` connector that only you can see. To share a connector with a workspace or an organization, see [visibility scopes](/studio/connectors/management#create). You don't need an account on DeepWiki either: its MCP server is public and requires no OAuth.

## 1. Create the connector

Register the MCP server URL under a name of up to 64 characters: letters, digits, underscores, and dashes.

<Tabs groupId="code">
  <TabItem value="python" label="python" default>

```python
import asyncio
import os

from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])


async def main() -> None:
    connector = await client.beta.connectors.create_async(
        request={
            "protocol": "mcp",
            "name": "my_deepwiki",
            "description": "DeepWiki MCP connector for code repository exploration",
            "server": "https://mcp.deepwiki.com/mcp",
            "visibility": "private",
        },
    )
    print(f"Name:        {connector.name}")
    print(f"ID:          {connector.id}")


asyncio.run(main())
```

  </TabItem>
  <TabItem value="typescript" label="typescript">

```typescript
import { Mistral } from "@mistralai/mistralai";

const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY });

async function main(): Promise<void> {
  const connector = await client.beta.connectors.create({
    protocol: "mcp",
    name: "my_deepwiki",
    description: "DeepWiki MCP connector for code repository exploration",
    server: "https://mcp.deepwiki.com/mcp",
    visibility: "private",
  });
  if (connector.protocol !== "mcp") return;
  console.log(`Name:        ${connector.name}`);
  console.log(`ID:          ${connector.id}`);
}

main();
```

  </TabItem>
  <TabItem value="curl" label="curl">

```bash
curl -X POST "https://api.mistral.ai/v1/connectors" \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "my_deepwiki",
    "description": "DeepWiki MCP connector for code repository exploration",
    "server": "https://mcp.deepwiki.com/mcp",
    "visibility": "private"
  }'
```

  </TabItem>
</Tabs>

The response contains the `name` and `id` of the connector:

```text
Name:        my_deepwiki_be27
ID:          01a1a2e6-f102-7031-84f9-b0a02c623660
```

The API can add a short suffix to the name, as in `my_deepwiki_be27`. In the next steps, replace `my_deepwiki` with the `name` or `id` from the response, and keep the `id` for the clean-up.

## 2. Connect it

Before you list or call the tools of a connector, connect it, even when the server needs no credentials. Create empty credentials for your user and make them the default. You do this once per connector.

<Tabs groupId="code">
  <TabItem value="python" label="python" default>

```python
import asyncio
import os

from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])


async def main() -> None:
    await client.beta.connectors.create_credentials_async(
        connector_id_or_name="my_deepwiki",
        consumer_scope="user",
        name="deepwiki-default",
        credentials={"headers": {}},
        is_default=True,
    )


asyncio.run(main())
```

  </TabItem>
  <TabItem value="typescript" label="typescript">

```typescript
import { Mistral } from "@mistralai/mistralai";

const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY });

async function main(): Promise<void> {
  await client.beta.connectors.createCredentials({
    connectorIdOrName: "my_deepwiki",
    consumerScope: "user",
    credentialsCreateOrUpdate: {
      name: "deepwiki-default",
      credentials: { headers: {} },
      isDefault: true,
    },
  });
}

main();
```

  </TabItem>
</Tabs>

If the MCP server requires OAuth, get an authorization URL and complete the flow instead. You can't pass OAuth tokens to the API. For details, see [Connect a connector](/studio/connectors/management#get-auth-url).

## 3. List its tools

Before you call a tool, check which tools the connector exposes. Tool names must match exactly.

<Tabs groupId="code">
  <TabItem value="python" label="python" default>

```python
import asyncio
import os

from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])


async def main() -> None:
    tools = await client.beta.connectors.list_tools_async(
        connector_id_or_name="my_deepwiki",
    )
    for tool in tools:
        print(f"  - {tool.name}: {tool.description}")


asyncio.run(main())
```

  </TabItem>
  <TabItem value="typescript" label="typescript">

```typescript
import { Mistral } from "@mistralai/mistralai";

const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY });

async function main(): Promise<void> {
  const tools = await client.beta.connectors.listTools({
    connectorIdOrName: "my_deepwiki",
  });
  for (const tool of tools) {
    console.log(`  - ${tool.name}: ${tool.description}`);
  }
}

main();
```

  </TabItem>
  <TabItem value="curl" label="curl">

```bash
curl "https://api.mistral.ai/v1/connectors/my_deepwiki/tools?pretty=true" \
  -H "Authorization: Bearer $MISTRAL_API_KEY"
```

  </TabItem>
</Tabs>

The response lists three tools:

```text
  - ask_wiki_question: Ask any question about a GitHub repository's codebase and get an AI-powered answer
grounded in its DeepWiki.
  - read_wiki_contents: View documentation about a GitHub repository.
  - read_wiki_structure: Get a list of documentation topics for a GitHub repository.
```

## 4. Call a tool

Call `read_wiki_structure` directly, without a conversation or a model. The result lists the documentation pages of the `sqlite/sqlite` repository.

<Tabs groupId="code">
  <TabItem value="python" label="python" default>

```python
import asyncio
import os

from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])


async def main() -> None:
    result = await client.beta.connectors.call_tool_async(
        connector_id_or_name="my_deepwiki",
        tool_name="read_wiki_structure",
        arguments={"repoName": "sqlite/sqlite"},
    )
    for item in result.content:
        if hasattr(item, "text"):
            print(item.text)


asyncio.run(main())
```

  </TabItem>
  <TabItem value="typescript" label="typescript">

```typescript
import { Mistral } from "@mistralai/mistralai";

const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY });

async function main(): Promise<void> {
  const result = await client.beta.connectors.callTool({
    connectorIdOrName: "my_deepwiki",
    toolName: "read_wiki_structure",
    connectorCallToolRequest: {
      arguments: { repoName: "sqlite/sqlite" },
    },
  });
  for (const item of result.content ?? []) {
    if ("text" in item) {
      console.log(item.text);
    }
  }
}

main();
```

  </TabItem>
  <TabItem value="curl" label="curl">

```bash
curl -X POST "https://api.mistral.ai/v1/connectors/my_deepwiki/tools/read_wiki_structure/call" \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"arguments": {"repoName": "sqlite/sqlite"}}'
```

  </TabItem>
</Tabs>

## You should see

The tool returns the documentation topics of the `sqlite/sqlite` repository, as text:

```text
Available pages for sqlite/sqlite:

- 1 Overview
- 2 Core Architecture
  - 2.1 SQL Compilation Pipeline
  - 2.2 Virtual Database Engine (VDBE)
```

You called a tool of your connector without a model or a conversation. If a call returns `404`, check that you used the `name` or `id` from step 1. If it returns a permission error, check the `Connector access scope` of your API key.

## Use it from an agent

Name the connector on an Agents SDK agent so the model can pick its tools during a session. The connector must be available to your organization and connected by the user who runs the session.

```python
import mistralai.agents as agents

agent = agents.Agent(
    model="mistral-large-4",
    name="deepwiki-agent",
    instructions="You answer questions about open-source repositories using DeepWiki.",
    harness=agents.Harness(connectors=[agents.connector("my_deepwiki")]),
)
```

For the requirements that apply when the agent runs on a worker, such as hardened deployments, see [Connectors & MCP](/studio/agents/learn/agent/connectors).

To let a model pick the tools inside a single conversation instead, see [Connectors in conversations](/studio/connectors/conversations).

## Clean up

To delete the connector, use the `id` from step 1:

<Tabs groupId="code">
  <TabItem value="python" label="python" default>

```python
import os

from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

result = client.beta.connectors.delete(connector_id="your-connector-id")
print(result.message)
```

  </TabItem>
  <TabItem value="curl" label="curl">

```bash
curl -X DELETE "https://api.mistral.ai/v1/connectors/your-connector-id" \
  -H "Authorization: Bearer $MISTRAL_API_KEY"
```

  </TabItem>
</Tabs>

```text
Connector deleted successfully
```

## Going further

<UsefullLinkContainer>
  <LinkCard href="/studio/workflows/building-workflows/connectors" title="Use connectors in workflows" />
  <LinkCard href="/studio/connectors/management" title="Manage connectors" />
  <LinkCard href="/studio/connectors/conversations" title="Use connectors in conversations" />
  <LinkCard href="/studio/connectors/tool_calling" title="Direct tool calling" />
  <LinkCard href="/studio/connectors/http-connectors" title="HTTP connectors" />
</UsefullLinkContainer>
