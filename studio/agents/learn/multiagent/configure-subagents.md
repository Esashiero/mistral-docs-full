# Configure subagents

Source: /studio/agents/learn/multiagent/configure-subagents

> What a subagent inherits from its parent, how to give it its own tools, and how a subagent starts subagents of its own.

SDK reference: [`Subagent`](/studio/agents/reference/agent#subagent)

Fields you leave unset, such as the model, the tools or the hooks, are inherited from the parent,
with the exceptions in the table below. `name`, `description` and `instructions` are required. An
`agents.Subagent` sets only what differs:

- A field you set replaces the inherited value.
- An empty list clears it (`{}` for `mcps`). `connectors=[]` gives a subagent no connectors.

### What a subagent inherits

| What | A subagent gets |
| --- | --- |
| `model`, `reasoning_effort`, `temperature`, `max_iterations`, `tools`, `hooks`, `mcps`, `connectors`, `skills`, `subagents` | The parent's, unless you set them |
| `builtins` | The parent's; each field you set in `agents.Builtins(...)` replaces the parent's |
| `sandbox_access` | The parent's, unless you set it; it applies in the sandbox the tree shares |
| Instructions | Its own, always |
| Permission mode and policy | The root's, always |
| Sandbox | The root's, shared by the whole tree |
| Subagent policy | The root's |
| `output_type` | None: its result is its final answer |

Every subagent session runs as the user who started the root session. A subagent that uses that
user's identity, through `all_connectors()` or connectors with the default `run_as="auto"`, acts on
behalf of that user, as the same connectors on the root do. See
[Connectors and MCP](/studio/agents/learn/agent/connectors).

A subagent that turns off programmatic tool calling with
`agents.Builtins(programmatic_tool_calling=False, subagents=False)` also needs `connectors=[]`: see
[`Subagent`](/studio/agents/reference/agent#subagent).

A subagent starts with only its task message, unless the parent's model chooses to copy its own
history into it. Tell the parent to put everything the subagent needs in the task.

### Give a subagent its own Python tools

A subagent can bring Python functions that the parent does not have. Pass it in
`Agent(subagents=[...])`, as on [Subagents](/studio/agents/learn/multiagent):

```python
from pydantic import BaseModel

from mistralai import agents

class DeployArgs(BaseModel):
    build_id: str

@agents.tool(name="deploy", description="Deploy one reviewed build.", input_schema=DeployArgs)
async def deploy(args: DeployArgs) -> dict[str, str]:
    return {"status": f"deployed {args.build_id}"}

deployer = agents.Subagent(
    name="deployer",
    description="Deploys a reviewed build.",
    instructions="Deploy only what you are asked to deploy.",
    tools=[deploy],
)

agent = agents.Agent(
    model="mistral-large-4",
    instructions="Review the build you are given. Ask the deployer to deploy it when the review passes.",
    subagents=[deployer],
)
```

In your process, the subagent's functions run in the same process as the parent's, so they can
share process memory. When you deploy with Studio (self-hosted or Mistral-managed), a subagent can
run in another process. Keep the state that a parent and its subagents share in the sandbox or in
an external store.

Tool names are shared by the whole tree, so two different functions cannot use one name anywhere in
it.

### Let a subagent start subagents

A `Subagent` can carry its own `subagents`. Pass the coordinator in `Agent(subagents=[...])`:

```python
from pydantic import BaseModel

from mistralai import agents

PRICES = {"atlas": "1,200 EUR", "nova": "850 EUR"}

class PriceArgs(BaseModel):
    product: str

@agents.tool(name="lookup_price", description="Price of one product.", input_schema=PriceArgs)
async def lookup_price(args: PriceArgs) -> dict[str, str]:
    return {"price": PRICES.get(args.product.casefold(), "unknown")}

coordinator = agents.Subagent(
    name="coordinator",
    description="Splits a product question across researchers.",
    instructions="Start one researcher per product, wait for every result, then summarize.",
    subagents=[
        agents.Subagent(
            name="researcher",
            description="Prices one product.",
            instructions="Call lookup_price once, then answer with the product name and its price.",
            tools=[lookup_price],
        )
    ],
)

agent = agents.Agent(
    model="mistral-large-4",
    instructions="Ask the coordinator for the prices, then answer in one sentence.",
    subagents=[coordinator],
)
```

Each researcher's result reaches the coordinator, and the coordinator's result reaches the root. By
default the tree is two levels deep, so a researcher here cannot start subagents of its own. See
[Limits](/studio/agents/learn/multiagent#limits).

### Next
