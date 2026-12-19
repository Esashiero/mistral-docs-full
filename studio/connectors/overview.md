# Connectors

:::info
Connectors are in **Public Preview**. The API can change.
:::

A connector is a registered [MCP server](https://modelcontextprotocol.io/) that you use as a tool in conversations and agents, from the SDKs or the API. You don't run an MCP client yourself.

After you register a connector, the model discovers its tools and calls the ones that match the request of the user. You can also call a tool directly, without the model.

The [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) is an open standard that connects AI models to external tools and data sources. You can register any MCP-compatible server as a connector.

API keys have a Connector access scope. The default scope, `Shared connectors only`, gives access to the connectors shared with the workspace, not to your private connectors. To use your private connectors with a key, create the key with the `Private and shared connectors` scope. For details, see [API keys](/admin/identity-access/api-keys#api-key-scope).

## Next steps

- **[Quickstart](/studio/connectors/quickstart)**: register a public MCP server, connect it, and call one of its tools.
- **[Manage connectors](/studio/connectors/management)**: register a connector with the MCP server URL and a visibility scope.
- **[Debug connectors](/studio/connectors/debugger)**: test an MCP server from Studio before you use it.
- **[Use connectors in conversations](/studio/connectors/conversations)**: pass a connector in the `tools` array and let the model pick the tool.
- **[Call tools directly](/studio/connectors/tool_calling)**: call a specific tool when you know which one and with which arguments.
- **[Human-in-the-loop](/studio/connectors/confirmation)**: stop tool calls until a user approves them.

{/* Connectors overview rewrite plan (Studio v2 IA, DOC-616): cover MCP and HTTP connectors (this page says MCP only today), add a Use it from section (Agents SDK, Workflows, Apps, CLI / MCP) and an In production section (credentials stored in Secrets Manager, approved connections in Admin). */}
