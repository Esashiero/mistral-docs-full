# Connectors

Source: /studio/connectors

> Register MCP servers as connectors so that models can discover and call their tools in conversations and agents.

> **Info:**
>
> Connectors are in **Public Preview**. The API can change.

A connector is a registered [MCP server](https://modelcontextprotocol.io/) that you use as a tool in conversations and agents, from the SDKs or the API. You don't run an MCP client yourself.

After you register a connector, the model discovers its tools and calls the ones that match the request of the user. You can also call a tool directly, without the model.

The [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) is an open standard that connects AI models to external tools and data sources. You can register any MCP-compatible server as a connector.

API keys have a Connector access scope. The default scope, `Shared connectors only`, gives access to the connectors shared with the workspace, not to your private connectors. To use your private connectors with a key, create the key with the `Private and shared connectors` scope. For details, see [API keys](/admin/identity-access/api-keys#api-key-scope).

### Become an official Marketplace connector

Anyone can register a custom MCP connector for their own workspace. If you build a service and want your connector listed in the Mistral Marketplace for all Mistral users, apply to become an official third-party connector.

Official connectors go through a review covering security, reliability, and MCP compliance. To apply, complete the [Mistral Marketplace connector submission form](https://forms.gle/gkqsqruSPxnzTrJh7).

### Next steps
