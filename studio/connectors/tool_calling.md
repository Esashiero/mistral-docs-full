# Direct tool calling

The `call_tool` method calls one MCP tool of a connector directly, without a conversation or a model.

Call a tool directly when you:

- Already know which tool to call and with which arguments.
- Want the raw tool output for further processing.
- Build pipelines that chain tool calls in code.
- Want to check the tools of a connector before you use them in conversations.

When the model must pick the tools, use [connectors in conversations](/studio/connectors/conversations) instead. In both cases, [connect the connector](/studio/connectors/management#get-auth-url) before you call its tools.

## Call a tool directly

To call a tool, pass the name or ID of the connector, the name of the tool, and the arguments that the tool expects.

<Tabs groupId="code">
  <TabItem value="python" label="python" default>

```python
import asyncio
from mistralai.client import Mistral

client = Mistral(api_key="your-api-key")


async def main() -> None:
    result = await client.beta.connectors.call_tool_async(
        connector_id_or_name="my_deepwiki",
        tool_name="read_wiki_structure",
        arguments={"repoName": "sqlite/sqlite"},
    )

    # result.content is a list of content blocks (TextContent, ImageContent, etc.)
    for item in result.content:
        if hasattr(item, "text"):
            print(item.text)


asyncio.run(main())
```

  </TabItem>
  <TabItem value="typescript" label="typescript">

```typescript
import { Mistral } from "@mistralai/mistralai";

const client = new Mistral({ apiKey: "your-api-key" });

async function main(): Promise<void> {
  const result = await client.beta.connectors.callTool({
    connectorIdOrName: "my_deepwiki",
    toolName: "read_wiki_structure",
    connectorCallToolRequest: {
      arguments: { repoName: "sqlite/sqlite" },
    },
  });

  // result.content is an array of content blocks (text, image, etc.)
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

The `tool_name` is part of the URL path, not the request body. The body only contains `arguments`.

```bash
curl -X POST "https://api.mistral.ai/v1/connectors/my_deepwiki/tools/read_wiki_structure/call" \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "arguments": {"repoName": "sqlite/sqlite"}
  }'
```

  </TabItem>
</Tabs>

The `content` array of the response contains the typed blocks that the MCP server returns: text, image, audio, resource link, or embedded resource.

:::tip
Tool names must match exactly. To check the names, [list the tools](/studio/connectors/management#list-tools) of the connector.
:::

## Chain multiple tool calls

To build a pipeline, call several tools in sequence. The model isn't involved at any step.

<Tabs groupId="code">
  <TabItem value="python" label="python" default>

```python
import asyncio
from mistralai.client import Mistral

client = Mistral(api_key="your-api-key")


async def main() -> None:
    # First call: get the repository structure
    structure = await client.beta.connectors.call_tool_async(
        connector_id_or_name="my_deepwiki",
        tool_name="read_wiki_structure",
        arguments={"repoName": "sqlite/sqlite"},
    )
    for item in structure.content:
        if hasattr(item, "text"):
            print("Structure:", item.text[:300])

    # Second call: ask a question about the repo
    answer = await client.beta.connectors.call_tool_async(
        connector_id_or_name="my_deepwiki",
        tool_name="ask_wiki_question",
        arguments={
            "repoName": "sqlite/sqlite",
            "question": "What is the purpose of the VDBE?",
        },
    )
    for item in answer.content:
        if hasattr(item, "text"):
            print("Answer:", item.text[:300])


asyncio.run(main())
```

  </TabItem>
  <TabItem value="typescript" label="typescript">

```typescript
import { Mistral } from "@mistralai/mistralai";

const client = new Mistral({ apiKey: "your-api-key" });

async function main(): Promise<void> {
  // First call: get the repository structure
  const structure = await client.beta.connectors.callTool({
    connectorIdOrName: "my_deepwiki",
    toolName: "read_wiki_structure",
    connectorCallToolRequest: {
      arguments: { repoName: "sqlite/sqlite" },
    },
  });
  for (const item of structure.content ?? []) {
    if ("text" in item) {
      console.log("Structure:", item.text.substring(0, 300));
    }
  }

  // Second call: ask a question about the repo
  const answer = await client.beta.connectors.callTool({
    connectorIdOrName: "my_deepwiki",
    toolName: "ask_wiki_question",
    connectorCallToolRequest: {
      arguments: {
        repoName: "sqlite/sqlite",
        question: "What is the purpose of the VDBE?",
      },
    },
  });
  for (const item of answer.content ?? []) {
    if ("text" in item) {
      console.log("Answer:", item.text.substring(0, 300));
    }
  }
}

main();
```

  </TabItem>
  <TabItem value="curl" label="curl">

```bash
# First call
curl -X POST "https://api.mistral.ai/v1/connectors/my_deepwiki/tools/read_wiki_structure/call" \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"arguments": {"repoName": "sqlite/sqlite"}}'

# Second call
curl -X POST "https://api.mistral.ai/v1/connectors/my_deepwiki/tools/ask_wiki_question/call" \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"arguments": {"repoName": "sqlite/sqlite", "question": "What is the purpose of the VDBE?"}}'
```

  </TabItem>
</Tabs>
