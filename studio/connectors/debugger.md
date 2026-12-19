# Debug connectors

Source: /studio/connectors/debugger

> Test an MCP server in the Connectors Debugger before you register it, and troubleshoot reachability, authentication, and tool errors.

The Connectors Debugger tests an MCP server before you register it as a connector. It checks that Studio can reach the server, that authentication works, and that the server exposes valid tools, and it reports the errors it finds.

> **Info:**
>
> The Connectors Debugger is in **Public Preview**. Its checks and error details can change.

### Before you start

You need:

- Permission to create connectors in your Studio workspace. Without it, Studio shows a permission message instead of the Debugger.
- The URL of the MCP server that you want to test.

If the server requires authentication, prepare one of the following:

- A static HTTP header, such as `Authorization: Bearer <token>`.
- OAuth2 client credentials for the server.

If the server uses OAuth2, add this redirect URI to your OAuth application:

```txt
https://console.mistral.ai/build/connectors/debugger/oauth-callback
```

> **Info:**
>
> The Debugger doesn't store the credentials that you enter. They last only for the current session.

### Open the Connectors Debugger

1. Open [Studio](https://console.mistral.ai/).
2. In the navigation menu, click `Connectors`.
3. Click `Debugger`.

You can also open the Debugger directly: [Studio › Connectors › Debugger](https://console.mistral.ai/build/connectors/debugger)

### Configure the test

1. In the URL field, enter the MCP server URL.
2. If the server requires credentials, click the settings icon next to `Run diagnostic`:
    + In `Credentials`, select `Custom header` or `OAuth 2.0`.
    + For a custom header, set `Header name` to `Authorization` and `Header value` to `Bearer <token>`.
    + For OAuth, enter `Client ID` and `Client Secret`.
3. Click `Run diagnostic`.

> **Warning:**
>
> Only test servers that you trust. The Debugger sends the headers and credentials that you configure to the server URL.

### Run a diagnostic

The Debugger runs the diagnostic and shows a report. To repeat the test after you change the URL or the credentials, click `Run again`.

When a step fails, the report names the step and adds troubleshooting details. Depending on the failure, the report can include:

- `Likely cause`
- `Suggested fix`
- `Raw response`
- `Copy as curl`
- `Headers`
- `Body`
- A JSON report for the failed step

For example, if the server responds with HTML instead of an MCP JSON-RPC response, the report can show `The server responded but does not appear to be an MCP server` as the likely cause and `Verify the URL points to an MCP server, not a regular web page or REST API` as the suggested fix.

A failed step report can look like this:

```json
{
  "step": "transport_detection",
  "status": "error",
  "duration": 259,
  "data": {
    "attempt": {
      "request": {
        "method": "POST",
        "url": "https://chaos-mcp.example.com/"
      },
      "response": {
        "status": 200,
        "headers": {
          "content-type": "text/html; charset=utf-8"
        },
        "body": "<!DOCTYPE html><html lang=\"en\">..."
      }
    }
  },
  "error": {
    "type": "not_mcp_server"
  }
}
```

When a step fails, start with the report: it shows the failed step, the `Likely cause`, and the `Suggested fix`.

### Fix failed diagnostic steps

Each failed step points to a change on the MCP server or in the test configuration. Find the step that failed, apply its fix, then click `Run again`.

#### Fix the response format

If the response starts with HTML or isn't JSON-RPC, the URL points to a web page, a login page, or a representational state transfer (REST) API, not to the MCP endpoint. Use the Streamable HTTP MCP endpoint URL, such as a path ending in `/mcp`, and confirm that the endpoint returns JSON-RPC 2.0 responses.

If the report shows malformed JSON, an empty body, or invalid JSON-RPC, the server response can't be parsed as a valid JSON-RPC 2.0 message. Return a complete JSON body with `jsonrpc`, `id`, and either `result` or `error`. Remove HTML, byte order marks, debug banners, and empty `200` responses.

#### Fix the content type

If the response has the wrong content type or a gzip error, the server headers don't match the body. Set the JSON or event stream content type that your MCP transport expects. Set `Content-Encoding: gzip` only when the body is gzip encoded.

#### Return an authentication challenge

If authentication doesn't start after a `401` response, the server might not return a usable authentication challenge. Include a valid `WWW-Authenticate` header, and make protected resource metadata available when discovery requires it.

#### Fix discovery and token exchange

If discovery or token exchange fails, the metadata, authorization, or token endpoint might be missing or might reject the Debugger request. Check the issuer metadata, client registration settings, `Client ID`, `Client Secret`, scopes, token endpoint, and redirect URI. The redirect URI must match the one in [Before you start](#before-you-start).

#### Fix a token rejected after consent

If the MCP server rejects the token right after consent, the server might not accept the issued token, or the token might lack required scopes. Validate the issuer, audience, expiry, scopes, and signature of the token on the server side. Check that the same authorization server protects the MCP endpoint.

#### Allow cross-origin requests

If browser-based validation fails with a cross-origin resource sharing (CORS) error, the MCP server might not allow the Studio origin or the required MCP headers. Add CORS headers for the Studio origin. Allow `Authorization`, `Content-Type`, `Accept`, `Mcp-Session-Id`, and `Mcp-Protocol-Version` where relevant.

#### Keep the MCP session

If session resume fails or the client keeps reinitializing, the server might not return or keep `Mcp-Session-Id`. Return `Mcp-Session-Id` when required, and keep session state available for later requests.

#### Fix the initialize response

If initialization fails because of capabilities, protocol version, or `serverInfo`, the `initialize` response might not match the MCP schema, or might advertise unsupported protocol metadata. Return a valid `initialize` result with a supported protocol version, capabilities, and a correctly shaped `serverInfo` object.

#### Fix tool discovery

If tool discovery fails or the discovered tools look wrong, tool names, descriptions, or `inputSchema` values might be invalid, duplicated, too large, or unsafe. Use unique tool names, concise descriptions, and valid JSON Schema input definitions. Review the tool metadata for prompt injection.

#### Fix tool calls

If tool calls hang, return huge payloads, `isError`, or malformed content, the `tools/call` implementation might not return the expected MCP result shape, or might not handle errors consistently. Return bounded results with valid `content` blocks. Use `isError` for tool-level failures and JSON-RPC errors for protocol-level failures. Add timeouts around slow downstream calls.

#### Fix timeouts and server errors

If the request times out, hangs, returns `500`, or returns `429`, the server might be slow, unavailable, rate limited, or unstable when the client retries. Check the server logs, timeout settings, retry behavior, and rate limits. Return `Retry-After` with `429` responses, and make initialization fast.

### Review a successful test

When all checks pass, the report shows that the MCP server is ready. It includes the MCP protocol version, a `View official docs` link, summary metrics, the server instructions when the server returns them, and the discovered MCP content.

A successful report can include:

- `MCP server ready`
- `Protocol 2025-11-25`
- `View official docs`
- `Tools`: the number of tools discovered
- `Prompts`: the number of prompts discovered
- `Resources`: the number of resources discovered
- `Duration`: how long the validation took
- `Checks`: the number of checks that passed, such as `3/3`
- `Instructions`: server instructions when the MCP server returns them

The `Tools` section lists the discovered tools. To filter them, use `Search...`. To inspect them, select `Interactive`. For example, a test server might return tools named `echo`, `add`, and `current_time`. Selecting `echo` shows `Echo back the provided message.` as the description and shows the input schema:

```json
{
  "type": "object",
  "properties": {
    "message": {
      "description": "Text to echo",
      "type": "string"
    }
  },
  "required": ["message"]
}
```

### Next steps after a successful test

The Debugger doesn't register the server. To register it as a connector, see [Manage connectors](/studio/connectors/management#create-a-connector), or follow the [Quickstart](/studio/connectors/quickstart).
