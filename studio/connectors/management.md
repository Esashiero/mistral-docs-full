# Manage connectors

Before you use a connector in conversations or call its tools, register it. This page covers the full lifecycle of a connector:

1. **Test** the MCP server in the [Connectors Debugger](/studio/connectors/debugger), if you want to check it first.
2. **Create** a connector with the MCP server URL and visibility scope.
3. **Connect** it with credentials, or with OAuth if the MCP server requires it.
4. **List tools** to discover what the connector exposes.
5. **Use** the connector in [conversations](/studio/connectors/conversations) or with [direct tool calls](/studio/connectors/tool_calling).
6. **Update** it, or **delete** it when you no longer need it.

## Create a connector

To register an MCP connector, send a name, a description, the MCP server URL, and a visibility scope:

- `private`: only you can use it.
- `shared_workspace`: anyone in the same workspace can use it.
- `shared_org`: anyone in the organization can use it. Only organization admins can create and manage these connectors.

The `name` accepts up to 64 characters: letters, digits, underscores, and dashes. The API can store the name with a short suffix, for example `my_deepwiki_8f11`, and with dashes replaced by underscores. To reference the connector in the next calls, use the `name` or `id` from the response. Both work wherever a call accepts a connector name or ID.

In the SDKs, set `protocol` to `mcp`: the same call also creates [HTTP connectors](/studio/connectors/http-connectors).

<Tabs groupId="code">
  <TabItem value="python" label="python" default>

```python
import asyncio
from mistralai.client import Mistral

client = Mistral(api_key="your-api-key")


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

    print(f"ID:          {connector.id}")
    print(f"Name:        {connector.name}")
    print(f"Description: {connector.description}")
    print(f"Server URL:  {connector.server}")
    print(f"Visibility:  {connector.visibility}")
    print(f"Created at:  {connector.created_at}")
    print(f"Modified at: {connector.modified_at}")


asyncio.run(main())
```

  </TabItem>
  <TabItem value="typescript" label="typescript">

```typescript
import { Mistral } from "@mistralai/mistralai";

const client = new Mistral({ apiKey: "your-api-key" });

async function main(): Promise<void> {
  const connector = await client.beta.connectors.create({
    protocol: "mcp",
    name: "my_deepwiki",
    description: "DeepWiki MCP connector for code repository exploration",
    server: "https://mcp.deepwiki.com/mcp",
    visibility: "private",
  });
  if (connector.protocol !== "mcp") return;

  console.log(`ID:          ${connector.id}`);
  console.log(`Name:        ${connector.name}`);
  console.log(`Description: ${connector.description}`);
  console.log(`Server URL:  ${connector.server}`);
  console.log(`Visibility:  ${connector.visibility}`);
  console.log(`Created at:  ${connector.createdAt}`);
  console.log(`Modified at: ${connector.modifiedAt}`);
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

The `create` endpoint also accepts these optional fields:

| Field | Type | Description |
|-------|------|-------------|
| `title` | `string` | Human-readable title of the connector. |
| `icon_url` | `string` | URL of the icon to associate with the connector. |
| `headers` | `object` | HTTP headers sent with every request to the MCP server, for example a static API key. |
| `oauth2_server_metadata` | `object` | OAuth2 authorization server metadata, such as `authorization_endpoint` and `token_endpoint`. Use it when the server doesn't publish this metadata at a `.well-known` URL. |
| `system_prompt` | `string` | System prompt added when the model uses the tools of this connector. |

For the full list, see the [create connector API reference](/api/endpoint/beta/connectors#operation-connector_create_v1).

## Connect a connector

A new connector isn't connected yet: connect it before you list or call its tools.

When the MCP server needs no credentials, create empty credentials for your user (`consumer_scope` set to `user`) and make them the default:

<Tabs groupId="code">
  <TabItem value="python" label="python" default>

```python
import asyncio
from mistralai.client import Mistral

client = Mistral(api_key="your-api-key")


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

const client = new Mistral({ apiKey: "your-api-key" });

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

If the MCP server requires OAuth, get the authorization URL and redirect the user to it to grant access. After the user completes the flow, the browser returns to `app_return_url`.

:::warning
You can't pass OAuth tokens to the API. To connect an OAuth connector without building this flow, use [Studio](https://console.mistral.ai/build/connectors).
:::

The response contains two fields:

- `auth_url`: the URL to redirect the user to.
- `ttl`: how long the URL stays valid, in seconds.

<Tabs groupId="code">
  <TabItem value="python" label="python" default>

```python
import asyncio
from mistralai.client import Mistral

client = Mistral(api_key="your-api-key")


async def main() -> None:
    result = await client.beta.connectors.get_auth_url_async(
        connector_id_or_name="gmail",
        app_return_url="https://myapp.example.com/oauth/callback",
    )
    print(f"Auth URL: {result.auth_url}")
    print(f"TTL:      {result.ttl}s")


asyncio.run(main())
```

  </TabItem>
  <TabItem value="typescript" label="typescript">

```typescript
import { Mistral } from "@mistralai/mistralai";

const client = new Mistral({ apiKey: "your-api-key" });

async function main(): Promise<void> {
  const result = await client.beta.connectors.getAuthUrl({
    connectorIdOrName: "gmail",
    appReturnUrl: "https://myapp.example.com/oauth/callback",
  });
  console.log(`Auth URL: ${result.authUrl}`);
  console.log(`TTL:      ${result.ttl}s`);
}

main();
```

  </TabItem>
  <TabItem value="curl" label="curl">

```bash
curl "https://api.mistral.ai/v1/connectors/gmail/auth_url?app_return_url=https://myapp.example.com/oauth/callback" \
  -H "Authorization: Bearer $MISTRAL_API_KEY"
```

  </TabItem>
</Tabs>

## Retrieve connectors

### Get a connector

Get a connector by its name or ID. When the tools are already discovered, the response includes them in a `tools` array. To list or refresh the tools, see [List tools](#list-tools).

<Tabs groupId="code">
  <TabItem value="python" label="python" default>

```python
import asyncio
from mistralai.client import Mistral

client = Mistral(api_key="your-api-key")


async def main() -> None:
    # By name
    connector_by_name = await client.beta.connectors.get_async(
        connector_id_or_name="my_deepwiki"
    )
    print(f"Name: {connector_by_name.name}")
    print(f"ID:   {connector_by_name.id}")

    # By ID (equivalent)
    connector_by_id = await client.beta.connectors.get_async(
        connector_id_or_name=str(connector_by_name.id)
    )
    print(f"Description: {connector_by_id.description}")


asyncio.run(main())
```

  </TabItem>
  <TabItem value="typescript" label="typescript">

```typescript
import { Mistral } from "@mistralai/mistralai";

const client = new Mistral({ apiKey: "your-api-key" });

async function main(): Promise<void> {
  // By name
  const connector = await client.beta.connectors.get({
    connectorIdOrName: "my_deepwiki",
  });
  if (connector.protocol !== "mcp") return;
  console.log(`Name: ${connector.name}`);
  console.log(`ID:   ${connector.id}`);

  // By ID (equivalent)
  const connectorById = await client.beta.connectors.get({
    connectorIdOrName: connector.id,
  });
  if (connectorById.protocol === "mcp") {
    console.log(`Description: ${connectorById.description}`);
  }
}

main();
```

  </TabItem>
  <TabItem value="curl" label="curl">

```bash
# By name
curl "https://api.mistral.ai/v1/connectors/my_deepwiki" \
  -H "Authorization: Bearer $MISTRAL_API_KEY"

# By ID
curl "https://api.mistral.ai/v1/connectors/a1b2c3d4-5678-90ab-cdef-1234567890ab" \
  -H "Authorization: Bearer $MISTRAL_API_KEY"
```

  </TabItem>
</Tabs>

### List connectors

The list uses cursor-based pagination: pass the `next_cursor` of a page to get the next one.

To filter the results, pass `query_filters`. For example, `supports_mcp: true` returns only the connectors that expose MCP tools.

<Tabs groupId="code">
  <TabItem value="python" label="python" default>

```python
import asyncio
from mistralai.client import Mistral

client = Mistral(api_key="your-api-key")


async def main() -> None:
    # List all connectors (first page)
    page = await client.beta.connectors.list_async(page_size=10)
    all_connectors = list(page.items)

    for c in page.items:
        print(f"  - {c.name} ({c.id})")

    # Fetch remaining pages
    while page.pagination.next_cursor:
        page = await client.beta.connectors.list_async(
            page_size=10,
            cursor=page.pagination.next_cursor,
        )
        all_connectors.extend(page.items)

    print(f"Total: {len(all_connectors)} connectors")

    # Filter: MCP connectors only
    mcp_page = await client.beta.connectors.list_async(
        page_size=10,
        query_filters={"supports_mcp": True},
    )
    print(f"MCP connectors: {len(mcp_page.items)}")


asyncio.run(main())
```

  </TabItem>
  <TabItem value="typescript" label="typescript">

```typescript
import { Mistral } from "@mistralai/mistralai";

const client = new Mistral({ apiKey: "your-api-key" });

async function main(): Promise<void> {
  // List all connectors (first page)
  let page = await client.beta.connectors.list({ pageSize: 10 });
  const allConnectors = [...(page.items ?? [])];

  for (const c of page.items ?? []) {
    if (c.protocol === "mcp" || c.protocol === "http") {
      console.log(`  - ${c.name} (${c.id})`);
    }
  }

  // Fetch remaining pages
  while (page.pagination?.nextCursor) {
    page = await client.beta.connectors.list({
      pageSize: 10,
      cursor: page.pagination.nextCursor,
    });
    allConnectors.push(...(page.items ?? []));
  }

  console.log(`Total: ${allConnectors.length} connectors`);

  // Filter: MCP connectors only
  const mcpPage = await client.beta.connectors.list({
    pageSize: 10,
    queryFilters: { supportsMcp: true },
  });
  console.log(`MCP connectors: ${(mcpPage.items ?? []).length}`);
}

main();
```

  </TabItem>
  <TabItem value="curl" label="curl">

```bash
# First page
curl "https://api.mistral.ai/v1/connectors?page_size=10" \
  -H "Authorization: Bearer $MISTRAL_API_KEY"

# Next page (use next_cursor from previous response)
curl "https://api.mistral.ai/v1/connectors?page_size=10&cursor=<next_cursor>" \
  -H "Authorization: Bearer $MISTRAL_API_KEY"
```

  </TabItem>
</Tabs>

## List tools

List the tools of a connector to check their exact names before you use them in [conversations](/studio/connectors/conversations) or [call them directly](/studio/connectors/tool_calling).

:::info
[Connect the connector](#get-auth-url) before you list or call its tools.
:::

<Tabs groupId="code">
  <TabItem value="python" label="python" default>

```python
import asyncio
from mistralai.client import Mistral

client = Mistral(api_key="your-api-key")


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

const client = new Mistral({ apiKey: "your-api-key" });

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
curl "https://api.mistral.ai/v1/connectors/my_deepwiki/tools" \
  -H "Authorization: Bearer $MISTRAL_API_KEY"

# Simplified output: name, description, annotations, and a compact inputSchema
curl "https://api.mistral.ai/v1/connectors/my_deepwiki/tools?pretty=true" \
  -H "Authorization: Bearer $MISTRAL_API_KEY"
```

  </TabItem>
</Tabs>

The endpoint supports these query parameters:

| Parameter | Default | Description |
|-----------|---------|-------------|
| `page_size` | `100` | Number of tools per page. |
| `refresh` | `false` | Fetch the tools from the MCP server again instead of using the cache. |
| `pretty` | `false` | Return a simplified payload with only `name`, `description`, `annotations`, and a compact `inputSchema`. |
| `credentials_name` | Default credentials | Name of the credentials to use. |

## Update a connector

Send only the fields that you want to change. The `connector_id` must be the ID, not the name. In the SDKs, also set `protocol` to `mcp`.

<Tabs groupId="code">
  <TabItem value="python" label="python" default>

```python
import asyncio
from mistralai.client import Mistral

client = Mistral(api_key="your-api-key")


async def main() -> None:
    connector_id = "a1b2c3d4-5678-90ab-cdef-1234567890ab"

    updated = await client.beta.connectors.update_async(
        connector_id=connector_id,
        request_body={
            "protocol": "mcp",
            "description": "Updated: DeepWiki connector for code exploration",
        },
    )
    print(f"New description: {updated.description}")


asyncio.run(main())
```

  </TabItem>
  <TabItem value="typescript" label="typescript">

```typescript
import { Mistral } from "@mistralai/mistralai";

const client = new Mistral({ apiKey: "your-api-key" });

async function main(): Promise<void> {
  const connectorId = "a1b2c3d4-5678-90ab-cdef-1234567890ab";

  // In the TypeScript SDK, the fields to update go inside "requestBody"
  const updated = await client.beta.connectors.update({
    connectorId,
    requestBody: {
      protocol: "mcp",
      description: "Updated: DeepWiki connector for code exploration",
    },
  });
  if (updated.protocol === "mcp") {
    console.log(`New description: ${updated.description}`);
  }
}

main();
```

  </TabItem>
  <TabItem value="curl" label="curl">

```bash
curl -X PATCH "https://api.mistral.ai/v1/connectors/$CONNECTOR_ID" \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"description": "Updated: DeepWiki connector for code exploration"}'
```

  </TabItem>
</Tabs>

You can update these fields: `title`, `description`, `server`, `icon_url`, `system_prompt`, and `auth_methods`. You can change `server` on private connectors only. You can't change the name of a connector.

## Delete a connector

Deleting a connector is permanent. Agents that reference it lose access to its tools.

<Tabs groupId="code">
  <TabItem value="python" label="python" default>

```python
import asyncio
from mistralai.client import Mistral

client = Mistral(api_key="your-api-key")


async def main() -> None:
    connector_id = "a1b2c3d4-5678-90ab-cdef-1234567890ab"

    result = await client.beta.connectors.delete_async(
        connector_id=connector_id,
    )
    print(f"Delete response: {result.message}")


asyncio.run(main())
```

  </TabItem>
  <TabItem value="typescript" label="typescript">

```typescript
import { Mistral } from "@mistralai/mistralai";

const client = new Mistral({ apiKey: "your-api-key" });

async function main(): Promise<void> {
  const connectorId = "a1b2c3d4-5678-90ab-cdef-1234567890ab";

  const result = await client.beta.connectors.delete({ connectorId });
  console.log(`Delete response: ${result.message}`);
}

main();
```

  </TabItem>
  <TabItem value="curl" label="curl">

```bash
curl -X DELETE "https://api.mistral.ai/v1/connectors/$CONNECTOR_ID" \
  -H "Authorization: Bearer $MISTRAL_API_KEY"
```

  </TabItem>
</Tabs>
