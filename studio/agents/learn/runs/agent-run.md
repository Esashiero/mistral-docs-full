# Run an agent in one call

Source: /studio/agents/learn/runs/agent-run

> Do one task in one call, and read how it ended from the turn's record.

`agent.run()` does a whole task in one call. It starts a session, runs one turn in it, waits until the turn ends or needs you, and returns the turn's **record**: a value that says where the turn is. You write the message, then a `match` on the record.

Use `agent.run()` for one task with no follow-up, and a session for more: see [Choose `agent.run()` or a session](#choose-agent-run-or-a-session).

### Run a task

Ask one question:

```python
import asyncio

from mistralai import agents

agent = agents.Agent(model="mistral-large-4")

async def hello() -> None:
    result = await agent.run("Say hello in one short sentence, without emoji.")
    print(result.text)

asyncio.run(hello())
```

Output:

```txt
Hello, how can I help you today?
```

`run()` started a session, ran one turn and returned its record. Every record has the turn's `text`, its `session_id` and `turn_id`, and a `cursor`.

### Read the record with `match`

A turn can end in more than one way, and `run()` returns a different record for each. None of them raises, so read the record with `match`. Add this to the file of [Run a task](#run-a-task):

```python
reviewer = agents.Agent(
    model="mistral-large-4",
    instructions="You review payment alerts. Say how suspicious each one looks, in one sentence of at most 20 words.",
)

async def review() -> None:
    state = await reviewer.run("Review alert 4711: 9,800 EUR to a new payee at 03:12.")
    match state:
        case agents.Completed(text=text):
            print(text)
        case agents.Failed(error=error):
            print(f"failed: {error.code}: {error.message}")
        case _:
            print(f"the turn is {type(state).__name__}")

asyncio.run(review())
```

Output:

```txt
Highly suspicious: a large 9,800 EUR transfer to a brand-new payee at 3 AM is a classic fraud pattern.
```

`run()` returns the same records as `session.run()`: see [Turns and the turn record](/studio/agents/learn/sessions/turns#the-turn-record). From `run()`, `Blocked` means the turn waits for an approval, a [connector sign-in](/studio/agents/learn/agent/connectors#sign-in) or a [client tool call](/studio/agents/learn/agent/tools#client-tools) that no function answered, and `Running` means `timeout=` passed while the turn keeps running.

If `run()` returns `Running`, reach the turn with `agent.session(state.session_id).turn(state.turn_id)`.

### Get a typed result

Pass a Pydantic model as `output_type=`, and a `Completed` record's `output` is the reply parsed into that model. In the same file:

```python
from pydantic import BaseModel

class RiskScore(BaseModel):
    score: int
    reason: str

scorer = agents.Agent(
    model="mistral-medium-latest",
    instructions="You score payment alerts for fraud risk. Give the reason in one sentence of at most 20 words.",
)

async def score_alert() -> None:
    state = await scorer.run(
        "Score alert 4711 from 0 to 100: 9,800 EUR to a new payee at 03:12.",
        output_type=RiskScore,
    )
    match state:
        case agents.Completed(output=agents.InvalidOutput(error=error)):
            print(f"the reply is not a RiskScore: {error}")
        case agents.Completed(output=RiskScore() as score):
            print(score.score, score.reason)
        case _:
            print(f"no score: {state!r}")

asyncio.run(score_alert())
```

Output:

```txt
95 High amount to new payee at unusual hour.
```

When the reply does not validate, `output` is an `agents.InvalidOutput` that holds the raw reply and the validation error, and the turn is still `Completed`: match it first. See [Structured output](/studio/agents/learn/agent/structured-output).

### Answer a client tool

A [client tool](/studio/agents/learn/agent/tools#client-tools) is answered through a callback, not within the session. Declare it on a stub, bind the function that answers it with `.answer`, and pass it to `run()` in `on_client_tool=agents.ClientToolAnswers(...)`. In the same file:

```python
from typing import Literal

class Location(BaseModel):
    city: str
    country: str

@agents.client_tool
def get_location(precision: Literal["city", "street"] = "city") -> Location:
    """The user's current location."""
    raise NotImplementedError  # answered through a callback

@get_location.answer
async def answer_location(precision: Literal["city", "street"] = "city") -> Location:
    return Location(city="Lyon", country="France")  # read it from the device

locator = agents.Agent(
    model="mistral-large-4",
    instructions="Use your tools. Answer in one short sentence.",
    tools=[get_location],
)

async def where_am_i() -> None:
    state = await locator.run("Where am I?", on_client_tool=agents.ClientToolAnswers(answer_location))
    print(type(state).__name__, state.text)

asyncio.run(where_am_i())
```

Output:

```txt
Completed You're in **Lyon, France**.
```

The model called `client.get_location`, and `run()` ran `answer_location` in your program and sent its result to the turn. Without `on_client_tool=`, `run()` returns `Blocked` on the call. To answer it by id, or from a session app, see [Callbacks](/studio/agents/learn/runs/callbacks#answer-by-id). SDK reference: [`agents.client_tool`](/studio/agents/reference/tools#agents-client_tool), [`ClientToolAnswers`](/studio/agents/reference/tools#clienttoolanswers) and [`OpenClientToolCall`](/studio/agents/reference/turn-records#openclienttoolcall).

### When a turn fails

A failed turn returns **`agents.Failed`**, wherever the agent runs. Its `error` has a `code`, a `message`, `retryable` and `details`. When the model provider refused the request, the message ends with the provider's own reason. In the same file:

```python
async def failed() -> None:
    agent = agents.Agent(model="mistral-nope-9")
    match await agent.run("Say hello"):
        case agents.Failed(error=error):
            print(error.code, error.retryable)
            print(error.message)

asyncio.run(failed())
```

Output:

```txt
completion_rejected False
The model provider request for model 'mistral-nope-9' failed with HTTP status 400: Invalid model: mistral-nope-9
```

When `error.retryable` is `True`, such as for a rate limit (`completion_rate_limited`) or a provider outage (`completion_unavailable`), the same request may succeed if you send it again. A refused API key (`completion_unauthorized`) is not retryable: fix it first. A rejected request (`completion_rejected`) is retryable only when the provider asks for a retry, as with HTTP 425. When the provider rejects the turn's message for good with HTTP 400, later turns send a short note in its place, so the session stays usable. [`ProtocolError`](/studio/agents/reference/turn-records#protocolerror) lists every `code`.

Errors that are not about the turn, such as an empty message or a wrong argument, raise exceptions before a turn starts: see [Errors](/studio/agents/reference/errors).

### Choose `agent.run()` or a session

Use `agent.run()` for one task with no follow-up. Start a session when you send more than one message, or when another process watches or answers the turn: see [Step through a session](/studio/agents/learn/runs/run-stepper). [`Agent.run`](/studio/agents/reference/agent#agent-run) says when the session that `run()` starts closes.

To answer [approvals](/studio/agents/learn/agent/approvals) or [follow the turn](/studio/agents/learn/sessions/events#follow-a-turn-while-you-wait) as it runs, pass `on_approval=` or `on_event=`. [Callbacks](/studio/agents/learn/runs/callbacks) covers every question a turn can ask your program.

### Next
