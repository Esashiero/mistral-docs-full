# Search and read the web with ready-made tools

Source: /studio/agents/examples/cookbooks/web-tools

> Give the agent web search and page fetching as two tools, with one import.

`agents.pattern.tool.web_search` and `agents.pattern.tool.web_fetch` are two ready-made tools. They let
the agent search the web and read a page. Give them to the agent in `tools=`, like your own tools.

The harness has no built-in web tools: use these two, Mistral's `WebSearch()` connector (see below),
or your own.

**Demonstrates:** two ready-made tools in `tools=`, a search tool that calls a third-party API with
a key from a secret, and a page fetch that goes through an egress proxy.

**Run**: put the code block of the [Usage](#usage) section in one file, `web_tools.py`, and run
`python web_tools.py` ([setup](/studio/agents/examples#run-an-example)).

### When to use it

- **`web_search`** sends the query to a third-party Search API, here
  [Tavily](https://docs.tavily.com/api-reference/endpoint/search). It returns the title, URL and
  content of each result. It reads the API key from `TAVILY_API_KEY`.
- **`web_fetch`** fetches a URL through an egress proxy, and returns the page as markdown. It reads
  text only (HTML, JSON, XML, plain text): a PDF, an image or another binary file raises
  `agents.ToolError`. It returns at most 120,000 bytes of markdown, and marks a longer page as truncated. Without
  `AGENTS_SDK_WEB_FETCH_EGRESS_PROXY_URL`, it fetches nothing: see
  [Why web_fetch goes through a proxy](#why-web_fetch-goes-through-a-proxy).

The model finds both tools through tool discovery, with `search_tool_functions`, and calls them from
code it writes in the built-in `run_typescript` tool. It reaches a connector's tools the same way. An
agent with programmatic tool calling off gets them in its tool list instead: see
[How the model calls a tool](/studio/agents/learn/agent/tools#how-the-model-calls-a-tool).

A failed search or fetch raises `agents.ToolError`, so the model reads the cause and can act on it: a
`404` means another URL, a `429` or a `5xx` means try again later. Do the same in your own tools: see
[Report a failure to the model](/studio/agents/learn/agent/tools#report-a-failure-to-the-model).

To search with Mistral's `web_search` connector instead, add
[`agents.pattern.connector.WebSearch()`](/studio/agents/reference/connectors-and-mcp#pattern-connector-websearch)
to `connectors=`.

### The tools

The two tools are `@agents.tool` functions. The [reference](/studio/agents/reference/tools#ready-made-tools)
gives their signatures and arguments.

- `web_fetch` sends every `httpx` request through the proxy, redirects included, follows at most
  three redirects, and converts an HTML or XHTML page to markdown.
- `web_search` takes four arguments from the model: `query`, `start_date`, `end_date` and `limit`,
  1 to 20. It sends them to the Search API with one `httpx` request, and returns the results as a
  Pydantic model.

### Use another search provider

`web_search` is a template for any search API, such as Brave Search. To build your own:

1. Copy `mistralai/agents/pattern/tool/web_search.py` from your installed `mistralai-agents` into your
   project, and import `tool` and `ToolError` from `mistralai.agents` (`agents.tool`, `agents.ToolError`).
2. Change the API key variable, for example to `BRAVE_SEARCH_API_KEY`.
3. Change the request. Brave takes a `GET` on `https://api.search.brave.com/res/v1/web/search`, with
   the key in the `X-Subscription-Token` header and the query in the `q` parameter and the number of results in `count`.
4. Change the response model to read the provider's fields. Brave returns its results in
   `web.results`, each with a `title`, a `url` and a `description`.

Keep the tool's name, `web_search`, and its arguments. Then your instructions and your tests do not
change when you change the provider.

When you deploy the agent, give it the key as a [secret](/studio/agents/learn/agent/secrets), as the
Usage section below does for `TAVILY_API_KEY`.

### Why web_fetch goes through a proxy

The model chooses the URL that `web_fetch` fetches, and a page can redirect anywhere. A tool that
fetches directly can reach every address that the process that runs it can reach. When you deploy
the agent, that process runs in your deployment. A page the model reads can then steer the model to the cloud
metadata address `169.254.169.254`, which gives out credentials, or to an internal service. This is
**server-side request forgery** (SSRF).

So `web_fetch` sends every request, redirects included, through an **egress proxy**: a proxy that
refuses private, loopback and link-local addresses. The proxy decides which addresses the tool
reaches, so the tool needs no address check of its own.

With [Squid](https://www.squid-cache.org/) as the proxy, these rules refuse those addresses. Squid
checks the address that the host name resolves to, so a host name cannot point the tool at a
private address:

```txt
acl private_dst dst 0.0.0.0/8 10.0.0.0/8 100.64.0.0/10 127.0.0.0/8 169.254.0.0/16 172.16.0.0/12 192.168.0.0/16
acl private_dst dst ::1 fc00::/7 fe80::/10
http_access deny private_dst
http_access allow localnet
http_access deny all
```

Set `AGENTS_SDK_WEB_FETCH_EGRESS_PROXY_URL` to the proxy, such as `http://squid.internal:3128`.
The tool passes it to `httpx.AsyncClient(proxy=...)`, so only its own requests use the proxy. Do not
set `HTTPS_PROXY` instead: it sends every request of the process through the proxy, the agent's
Mistral API calls included.

When the proxy refuses a URL, the model reads that the request was refused, and can try another
URL. To try the tool on your machine, any HTTP proxy works, but only one that refuses private
addresses protects a deployed agent.

### Usage

Import the two tools, pass them in `tools=`, and declare the API key and the proxy as secrets. The
proxy URL is a secret because it can hold the proxy's credentials. In your process, the tools read
`TAVILY_API_KEY` and `AGENTS_SDK_WEB_FETCH_EGRESS_PROXY_URL` from your environment. When you
deploy, bind each secret with `mistral agents deploy --secret-binding NAME=secret:workspace:...`.

```python title="web_tools.py"
"""Search the web and read a page with the ready-made web tools."""

import asyncio

from mistralai import agents
from mistralai.agents.pattern.tool import web_fetch, web_search

agent = agents.Agent(
    model="mistral-large-4",
    name="web-tools-example",
    instructions="Answer in two sentences, and give the URL of the page you read.",
    tools=[web_fetch, web_search],
    secrets={
        "TAVILY_API_KEY": agents.MistralSecret(worker_env=True),
        "AGENTS_SDK_WEB_FETCH_EGRESS_PROXY_URL": agents.MistralSecret(worker_env=True),
    },
)

async def main() -> None:
    question = "Find the official site of the Model Context Protocol, read its home page, and say what MCP is."
    match await agent.run(question):
        case agents.Completed(text=text, tool_calls=tool_calls):
            print([call.name for call in tool_calls])
            print(text)
        case state:
            raise RuntimeError(f"The run did not complete: {state!r}")

if __name__ == "__main__":
    asyncio.run(main())
```

### Output

Output:

```txt
['client.web_search', 'client.web_fetch', 'client.web_fetch', 'client.web_fetch']
The official site of the **Model Context Protocol (MCP)** is [https://modelcontextprotocol.io](https://modelcontextprotocol.io).

MCP is an **open-source standard for connecting AI applications to external systems**, enabling them to access data sources, tools, and workflows—like a USB-C port for AI.
```

The agent found the site with `web_search`, then read pages of it with `web_fetch` through the proxy. It
called both tools from programs it wrote, so each call is listed under its tool's id: `client`, the default namespace of your tools, then
the tool's name.

### Next

- [Tools](/studio/agents/learn/agent/tools): write your own tools.
- [Connectors](/studio/agents/learn/agent/connectors): give the agent a hosted service's tools.
