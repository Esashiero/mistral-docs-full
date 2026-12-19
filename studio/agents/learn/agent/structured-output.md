# Structured output

Source: /studio/agents/learn/agent/structured-output

> Get the agent's answer back as a Pydantic model instead of text.

The SDK can return the agent's final answer as an instance of your own Pydantic model. You pass the
model as `output_type=`, and the `output` of the `agents.Completed` record holds the parsed
answer, typed as your model. A reply that does not match comes back as an `agents.InvalidOutput`
value, not as an exception.

Use it when your code acts on the answer: pull the fields of an invoice into a database row, sort a
support ticket into a category with a priority, or get an approve or refuse decision with its reason.

Pass `output_type=` to `agent.run`, as here, or to `session.run` for one turn, or set it on the Agent
when every answer has the same shape:

```python
import asyncio

from pydantic import BaseModel

from mistralai import agents

class City(BaseModel):
    name: str
    country: str

agent = agents.Agent(model="mistral-medium-latest")

async def main() -> None:
    match await agent.run("Where is the Eiffel Tower?", output_type=City):
        case agents.Completed(output=City() as city):
            print(city)
        case agents.Completed(output=agents.InvalidOutput(error=error)):
            print(f"not a City: {error}")
        case state:
            print(f"no answer: {state}")

asyncio.run(main())
```

Output:

```txt
name='Paris' country='France'
```

`output` is a `City` when the answer validates, an
[`agents.InvalidOutput`](/studio/agents/reference/turn-records#invalidoutput) when it does not, and `None`
when the turn ended without an answer: see
[`Completed.output`](/studio/agents/reference/turn-records#Completed.output).

`output_type=` takes a Pydantic model class. To get a list or a single value back, wrap it in a
model, such as `class Tags(BaseModel): tags: list[str]`.

### Where structured output applies

| Where you pass it | Which turns it covers | Does the model get the schema? | Is `output` parsed? |
| --- | --- | --- | --- |
| `agents.Agent(..., output_type=M)` | every turn of every session, deployed too | yes; a custom completion provider needs its structured-output flag, else it raises `UnsupportedAgentFeatureError` | yes, on handles of this Agent |
| `agent.run(..., output_type=M)`, in-process or deployed | that run's turn only, overriding the Agent's | yes, except on a custom completion provider without its structured-output flag | yes |
| `session.run(..., output_type=M)` | that one turn, overriding the Agent's | yes, except on a custom completion provider without its structured-output flag | yes |
| `turn.result(output_type=M)` | that call's record only | no: the turn keeps the format it started with | yes |

### On the Agent

Set `output_type=` on the Agent to give a deployed agent an output type:

```python
import asyncio

from pydantic import BaseModel

from mistralai import agents

class City(BaseModel):
    name: str
    country: str

agent = agents.Agent(model="mistral-medium-latest", output_type=City)

async def main() -> None:
    state = await agent.run("Where is the Eiffel Tower?")
    if isinstance(state, agents.Completed):
        print(repr(state.output))
        print(state.text)

asyncio.run(main())
```

Output:

```txt
City(name='Paris', country='France')
{"name": "Paris", "country": "France"}
```

`agent.run(..., output_type=SomeModel)` overrides the Agent's output type for that run, deployed
too.

Without `output_type=` on the call, the static type of `output` is `Any`. Pass the model to
`run()` as well when you want your type checker to see `City`.

### On session handles

A handle from `agent.start_session()` or `agent.session(session_id)` keeps the Agent's
`output_type`, and so do its turns: `session.run()` and `turn.result()` parse with it when you pass
none, and `turn.get()` parses with it.

`session.run()` and `turn.result()` also take `output_type=` (see
[`Session.run`](/studio/agents/reference/session-and-turn#session-run)), and it replaces the Agent's for that
call. Use it when one turn of a session needs a structured answer and the others do not.

On `session.run()`, the model of that turn answers in the format, as on `agent.run`.
`turn.result()` reads a turn that has already started, so it only parses the reply: the model got
the format the turn started with. If the reply validates, `output` holds an instance of your model.
If not, `output` is an `agents.InvalidOutput`, and `text` keeps the reply:

```python
import asyncio

from pydantic import BaseModel

from mistralai import agents

class City(BaseModel):
    name: str
    country: str

agent = agents.Agent(model="mistral-medium-latest")

async def main() -> None:
    session = await agent.start_session()
    state = await session.run("Where is Big Ben?", output_type=City)
    if isinstance(state, agents.Completed) and isinstance(state.output, City):
        print(f"{state.output.name} is in {state.output.country}.")
    elif isinstance(state, agents.Completed):
        print(f"No city in the answer: {state.text}")
    else:
        print(f"No answer: {state}")
    await session.cancel()

asyncio.run(main())
```

Keep the fallback: an answer in the format can still fail your model's own validators. When every
turn needs the same shape, set `output_type` on the Agent instead.

### Tools and the final answer

An output type does not stop the agent from using its tools. The model can call tools first, then
give its final answer in your output type, built from what the tools returned. For example, an agent
with a `get_weather` tool and `output_type=Forecast` calls the tool, then answers with a `Forecast`.

This applies to an output type set on the Agent, `agent.run` or `session.run`: the SDK sends it
with every model call of the turn, along with the tools. It also ends the model's system prompt
with an instruction to answer with raw JSON that matches the output type, without a code fence or text
around it.

With a list output, such as `RootModel[list[str]]`, a small model like `mistral-small-latest` can keep calling tools to
build the list instead of answering in the format: `output` is `None` with `stop_reason="iteration_limit"`, or the run
never returns when `max_iterations` isn't set. Wrap the list in a model, such as
`class Fruits(BaseModel): fruits: list[str]`, or use a larger model, such as `mistral-medium-latest`.

### When the model cannot answer in the format

`output_type=` never falls back to free text. When the model cannot answer in the format, the turn
fails at once with `agents.Failed`: its `error.code` is `"completion_output_type_unsupported"`, it
is not retryable, and `error.details["output_type"]` names your model. This happens in two cases:

- The model takes no structured outputs, for example an older Claude model, when Anthropic's
  model list says it has none. The turn fails before any model call, and the
  message names the model. `details["reason"]` is `"model_takes_no_structured_outputs"`.
- The model provider refuses your model's schema. Anthropic refuses a recursive model, such as a
  `Tree` whose field is `children: list["Tree"]`. The turn fails after that one model call, without
  a retry, and the message ends with the provider's reason. `details["reason"]` is
  `"provider_refused_schema"`.

For a recursive model on Anthropic, or a model without structured outputs, leave out
`output_type=` and add
[`agents.pattern.hook.StructuredOutputHook[Tree]()`](/studio/agents/examples/cookbooks/structured-output-hook)
to the agent's `hooks=[...]`. The hook checks the final answer against your model and asks the
model to correct it. With its default `schema_in_prompt=True`, it gives the model your model's
schema; with `schema_in_prompt=False`, describe the shape in the agent's instructions. Parse `text`
with `Tree.model_validate_json` yourself, or pass `output_type=Tree` to `turn.result()`, which only
parses the reply.

If the agent's final answer doesn't validate against your model, add
[`agents.pattern.hook.StructuredOutputHook[YourModel]()`](/studio/agents/examples/cookbooks/structured-output-hook)
to the agent's `hooks=[...]`: it checks the final JSON and asks the model to try again.

### Next

[Secrets](/studio/agents/learn/agent/secrets): give your tools an API key without putting it in your code.

See also:
