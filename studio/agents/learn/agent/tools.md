# Tools

Source: /studio/agents/learn/agent/tools

> Turn your Python functions into tools the agent calls, and decide what the model reads when one fails.

A **tool** lets the model call your Python code, such as an API call, a database query or a calculation. The SDK describes the tool to the model, runs the function when the model calls it, and sends the result back.

`tools=` takes only your own tools. Built-in tools are not named there: `bash` and the file tools come from the sandbox's [`access` level](/studio/agents/learn/environment#sandbox-access), and the other built-ins are switched with `builtins=agents.Builtins(...)`.

For web search and page fetching, import the ready-made tools `web_search` and `web_fetch` from `agents.pattern.tool`. See [Search and read the web](/studio/agents/examples/cookbooks/web-tools).

### Write a tool

Decorate a function with `@agents.tool` and pass it in `tools=`. Here the agent reads an order with it:

```python title="main.py"
import asyncio

from mistralai import agents

@agents.tool
async def get_order(order_id: str) -> dict[str, str]:
    """Get the status of an order."""
    return {"order_id": order_id, "status": "shipped on Monday"}  # read from your database

agent = agents.Agent(
    model="mistral-large-4",
    instructions="Answer questions about orders in one plain sentence.",
    tools=[get_order],
)

async def main() -> None:
    state = await agent.run("Has order 1042 shipped?")
    if isinstance(state, agents.Completed):
        print(state.text)
        print(state.tool_calls)

if __name__ == "__main__":
    asyncio.run(main())
```

Output:

```txt
Yes, order 1042 has shipped — its status is "shipped on Monday."
(ToolCall(name='client.get_order', arguments={'order_id': '1042'}),)
```

The model called `get_order` once, and the turn's record lists the call under the tool's id, `client.get_order`: `client` is the default namespace of your own tools.

The SDK builds what the model reads from the function itself. It takes the **name** from the function's name, the **description** from its docstring, and the **input schema** from its typed parameters. Annotate the return type too: it becomes the output schema.

The decorated function stays callable, so you can test it like any other function with `await get_order("1042")`. Define tools at module level, since the decorator raises `ValueError` for a nested function or a lambda.

Do not block in an `async def` tool, for example with `time.sleep`. Write a blocking tool as a plain `def`, which runs in its own thread.

#### Describe the arguments

Describe an argument to the model with `Annotated` and a Pydantic `Field`:

```python
from typing import Annotated

from pydantic import Field

from mistralai import agents

@agents.tool
async def search_issues(
    query: Annotated[str, Field(description="Full-text query, such as 'login timeout'.")],
    limit: int = 10,
) -> list[str]:
    """Search the issue tracker."""
    return [f"#{n}: {query}" for n in range(limit)]  # call your tracker here
```

Every parameter needs a type annotation. Pass `name=`, `description=` or `input_schema=` to override what the function gives. A tool name can contain ASCII letters, digits, `_` and `$`, and must not start with a digit, as in `search_issues`: another name raises `agents.SdkError`.

### Report a failure to the model

**A failure you expect**, such as an unknown invoice, is part of the tool's answer. Raise `agents.ToolError` with a message for the model. The model reads that message as written, and can act on it:

```python
import asyncio

from mistralai import agents

INVOICES = {"A-1": {"id": "A-1", "status": "paid"}}

@agents.tool
async def get_invoice(invoice_id: str) -> dict[str, str]:
    """Fetch an invoice."""
    if invoice_id not in INVOICES:
        raise agents.ToolError(f"No invoice {invoice_id}. Ask the user to check the number.")
    return INVOICES[invoice_id]

agent = agents.Agent(model="mistral-large-4", instructions="Answer in one plain sentence.", tools=[get_invoice])

async def main() -> None:
    state = await agent.run("What is the status of invoice B-7?")
    if isinstance(state, agents.Completed):
        print(state.text)

asyncio.run(main())
```

Output:

```txt
I wasn't able to find invoice **B-7** in the system — the lookup returned "No invoice B-7" for that ID and several common variations (B7, B-007, INV-B-7, etc.). Could you double-check the invoice number? It may have a different format (e.g., a different prefix, more digits, or a typo).
```

The model asked the user to check the number, as the message told it to.

**An unexpected error**, any other exception, is a bug or an outage. The SDK logs it with its traceback, and by default the model reads only `The tool failed with an unexpected error.`, since a traceback can hold internal names or customer data. Set `tool_errors="show"` on the agent while you develop to show the model the exception, or `tool_errors="raise"` to fail the turn instead.

With `"raise"`, your code handles the failure instead of the model:

```python
import asyncio

from mistralai import agents

@agents.tool
async def get_region_price(region: str) -> int:
    """Price of the plan in a region."""
    return {"us-east": 10}[region]  # raises KeyError for any other region

agent = agents.Agent(model="mistral-large-4", tools=[get_region_price], tool_errors="raise")

async def main() -> None:
    match await agent.run("What does the plan cost in eu-west?"):
        case agents.Failed(error=error):
            print(error.code, error.message)
        case agents.Completed(text=text):
            print(text)

asyncio.run(main())
```

Output:

```txt
tool_raised Tool 'get_region_price' raised KeyError
```

`error.message` gives the tool's name and the exception's class, here `KeyError`. It leaves out the exception's own text, `'eu-west'`, because that text can hold internal names or customer data. The full exception and its traceback are in the SDK's log: your terminal for a local run, and when you deploy with Studio, the terminal that runs `mistral agents serve` (self-hosted) or [`mistral agents logs`](/studio/agents/learn/where-it-runs/agent-lifecycle#read-the-logs) (Mistral-managed).

A result that does not match the tool's `output_schema=` is not an unexpected error. The SDK logs a warning. With `"hide"` and `"show"`, the model reads which field is wrong. With `"raise"`, the turn ends `Failed` with error code `tool_output_schema_mismatch`.

### How the model calls a tool

By default, the model calls your tools from code it writes in the built-in `run_typescript` tool, as `tools.client.<name>(...)`, so it can chain several calls in one step.

Set `model_access="direct"` to put a tool in the model's tool list instead:

```python
from mistralai import agents

@agents.tool(model_access="direct")
async def get_weather(city: str) -> str:
    """Weather for a city."""
    return f"Sunny in {city}."
```

### How a tool runs when deployed

Deployed with Studio (self-hosted or Mistral-managed), a tool runs **at most once**. After a lost call, such as a crash, the model reads that the call may or may not have taken effect, so a tool with side effects must be safe to call twice. Pass the service it calls an idempotency key built from the request, so that a second call carries the same key:

```python
@agents.tool
async def refund_order(order_id: str, amount_cents: int) -> str:
    """Refund an order."""
    refund = await payments.refunds.create(  # your payment service's client
        order_id=order_id,
        amount_cents=amount_cents,
        idempotency_key=f"refund-{order_id}",  # the same key when the model calls again
    )
    return f"Refund {refund.id} for order {order_id}: {refund.status}."
```

When the service takes no key, check first: read the order's refunds, and return the one you find instead of refunding again. A tool that only reads needs neither.

### Client tools

A **client tool** is a tool answered through a callback, not within the session. Use one when the answer exists only where the agent is used, such as the user's device or your UI; otherwise use your own tool, since a client tool makes the turn wait on your program. Declare it on a stub and give it to the agent like any tool:

```python
from typing import Literal

from pydantic import BaseModel

from mistralai import agents

class Location(BaseModel):
    city: str
    country: str

@agents.client_tool
def get_location(precision: Literal["city", "street"] = "city") -> Location:
    """The user's current location."""
    raise NotImplementedError  # answered through a callback
```

When the model calls it, the turn waits for your program's answer. See [Answer a client tool](/studio/agents/learn/runs/agent-run#answer-a-client-tool), and [Callbacks](/studio/agents/learn/runs/callbacks#answer-from-a-session-app) to answer it from a session app. SDK reference: [`agents.client_tool`](/studio/agents/reference/tools#agents-client_tool).

### Give a tool a value per session

A **session input** is a value you give one session, such as the review desk that handles its cases. Only the tools and hooks that declare it receive it; the model never sees it. Subclass `agents.SessionInput`, and declare it on a tool with `agents.Depends()`:

```python
from typing import Annotated

from mistralai import agents

class ReviewDesk(agents.SessionInput):
    input_id = "acme.review_desk"

    team: str

@agents.tool
async def open_desk_case(alert_id: str, summary: str, desk: Annotated[ReviewDesk, agents.Depends()]) -> str:
    """Open a case file on a suspicious payment. Returns the case id."""
    return f"CASE-{alert_id} in {desk.team}"

desk_reviewer = agents.Agent(model="mistral-large-4", name="desk-reviewer", tools=[open_desk_case])
```

The tool's schema still has only `alert_id` and `summary`. A session of `desk_reviewer` cannot start without the value. Pass it to `start_session()`, in an async function of the same file:

```python
session = await desk_reviewer.start_session(
    session_inputs={ReviewDesk.input_id: ReviewDesk(team="fraud-paris")},
)
```

A session input is context, never a credential: give credentials as [secrets](/studio/agents/learn/agent/secrets). SDK reference: [`SessionInput`](/studio/agents/reference/session-and-turn#sessioninput).

### Tool, connector or skill

| You have | Use |
| --- | --- |
| A Python function | A tool ([`@agents.tool`](/studio/agents/reference/tools#agents-tool)) |
| A hosted service or an MCP server | A [connector or an MCP server](/studio/agents/learn/agent/connectors) |
| A written procedure | A [skill](/studio/agents/learn/agent/skills) |

### Next

[Approvals](/studio/agents/learn/agent/approvals): choose which tool calls wait for a person.
