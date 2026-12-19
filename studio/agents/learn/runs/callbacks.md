# Callbacks: answer approvals, client tools and sign-ins

Source: /studio/agents/learn/runs/callbacks

> Answer the questions a turn asks your program, approvals, client tool calls and sign-ins, from a run or from a session app.

A **callback** is a question a turn asks your program and waits for. The turn stops at the callback and continues once it has an answer. A turn asks three kinds:

| Callback | The turn asks when | You answer with |
| --- | --- | --- |
| [Approval](/studio/agents/learn/agent/approvals) | the agent's permissions or a hook ask before a tool call | [`agents.AllowApproval()`](/studio/agents/reference/approvals#allowapproval) or [`agents.DenyApproval()`](/studio/agents/reference/approvals#denyapproval) |
| [Client tool call](/studio/agents/learn/agent/tools#client-tools) | the model calls a client tool | the tool's result |
| [Sign-in](/studio/agents/learn/agent/connectors#sign-in) | the agent needs a connector or MCP server the user has not connected, or must reconnect | [`agents.SignInAnswer(connected=[...], denied=[...])`](/studio/agents/reference/approvals#signinanswer) |

How you answer depends on how you drive the session:

- **With `run()`**: functions you pass as `on_approval=`, `on_client_tool=` and `on_sign_in=` answer while the run waits. The callbacks they leave open come back in `agents.Blocked`, and you answer them by id.
- **In a session app, with functions**: pass them to the session, and wait with `turn.result(on_event=)` while the app shows the events. `Blocked` returns what they leave open.
- **In a session app, by hand**: follow the turn with `iter_events()`, and answer each `agents.CallbackOpened` by id.

Use functions when your program can decide. When a person or another process decides, leave the callback open and answer it by id. The two combine: the functions answer what they can, and `Blocked` returns the rest.

### The example agent

The examples use an assistant with a client tool and the gmail connector, made available on [Mistral Studio](https://console.mistral.ai/build/connectors) (see [Connectors](/studio/agents/learn/agent/connectors)). Its [permission policy](/studio/agents/learn/agent/approvals#which-calls-ask-the-permission-policy) asks before each `get_location` call, so that your program decides. `get_location` declares that it only reads:

```python
import asyncio
from typing import Literal

from pydantic import BaseModel

from mistralai import agents

class Location(BaseModel):
    city: str
    country: str

@agents.client_tool(annotations=agents.ToolAnnotations(read_only_hint=True))
def get_location(precision: Literal["city", "street"] = "city") -> Location:
    """The user's current location."""
    raise NotImplementedError  # answered through a callback

def read_location(precision: Literal["city", "street"] = "city") -> Location:
    return Location(city="Lyon", country="France")  # read it from the device

rules = agents.PermissionPolicy(
    default="allow",
    rules=[agents.PermissionRule(tools=["client.get_location"], decision="ask")],
)

assistant = agents.Agent(
    model="mistral-large-4",
    instructions="Use your tools. Answer in one short sentence.",
    tools=[get_location],
    connectors=[agents.connector("gmail")],
    permission_policy=rules,
)
```

### Answer while a run waits

Pass one function per kind to `agent.run()`, `agent.start_session()` or `agent.session(id)`. They answer while `agent.run()`, `session.run()` or `turn.result()` waits. Add to the file of [The example agent](#the-example-agent):

```python
def approve_reads(
    ctx: agents.ApprovalCallbackContext, request: agents.ApprovalRequest
) -> agents.AllowApproval | agents.DenyApproval | agents.KeepCallbackOpen:
    if request.tool.annotations.read_only_hint:
        return agents.AllowApproval()
    return agents.KeepCallbackOpen()  # not mine: a person decides

def refuse_sign_ins(sign_in: agents.OpenSignIn) -> agents.SignInAnswer:
    return agents.SignInAnswer(denied=[request.id for request in sign_in.requests])

async def with_run() -> None:
    state = await assistant.run(
        "Where am I, and what is my latest email about?",
        on_approval=approve_reads,
        on_client_tool=agents.ClientToolAnswers(get_location.answer(read_location)),
        on_sign_in=refuse_sign_ins,
    )
    print(type(state).__name__, state.text)
    await assistant.session(state.session_id).cancel()

asyncio.run(with_run())
```

Output:

```txt
Completed You're in **Lyon, France**.

As for your latest email — I asked you to sign in to Gmail so I could check, but the sign-in was denied, so I wasn't able to read your inbox. If you'd like, I can ask again to enable the Gmail connector and then pull up your most recent email.
```

`approve_reads` allowed the `get_location` call, because the tool declares that it only reads. `read_location` answered the call, and `refuse_sign_ins` refused the gmail sign-in.

`get_location.answer(read_location)` binds `read_location` without the decorator form of [Answer a client tool](/studio/agents/learn/runs/agent-run#answer-a-client-tool), so `read_location` stays a plain function that [Answer by id](#answer-by-id) can pass to `callback.run()`.

The functions also answer the callbacks of the session's [subagents](/studio/agents/learn/multiagent). `on_approval=`, `on_client_tool=`, `on_sign_in=` and a client tool's answer can return `agents.KeepCallbackOpen()` to leave the callback to a person. A callback that no function answers stays open, and the run returns `Blocked`.

### Answer by id

`Blocked` lists the open callbacks in `state.callbacks`. Answer each one with `turn.answer(callback.id, answer)`, from this process or, for a deployed agent, from any other process. Match the callback's class to pick the answer. Add to the file:

```python
async def answer_callback(turn: agents.Turn, callback: agents.OpenCallback) -> None:
    """Answer one open callback, whatever its kind."""
    match callback:
        case agents.OpenApproval():
            await turn.answer(callback.id, agents.AllowApproval())  # a person said yes
        case agents.OpenClientToolCall() if get_location.called(callback):
            await turn.answer(callback.id, await callback.run(read_location))
        case agents.OpenSignIn(requests=requests):
            await turn.answer(callback.id, agents.SignInAnswer(denied=[request.id for request in requests]))
        case _:
            pass  # not ours: leave it open for another client
```

`callback.run()` checks the call's arguments against `get_location` in the agent's `tools=`, and `turn.answer()` checks the result. An agent from [`Agent.load_from()`](/studio/agents/reference/agent#agent-load_from) holds none of your tools, so `callback.run()` raises `agents.SdkError` on it and `turn.answer()` sends the result unchecked. To answer its client tool calls from another process, pass `on_client_tool=agents.ClientToolAnswers(get_location.answer(read_location))` to `session(state.session_id)` and wait with `turn.result(after=state)`, as in [Answer while a run waits](#answer-while-a-run-waits). The SDK then checks the arguments against your `get_location`. An app that answers by id calls your function with `callback.call.arguments` instead.

A run without functions returns `Blocked` as soon as the turn waits on a callback. Answer what it lists, then wait for the turn again with `turn.result(after=state)`, until the turn ends. Add to the file:

```python
async def by_id() -> None:
    state = await assistant.run("Where am I, and what is my latest email about?")
    session = assistant.session(state.session_id)
    while isinstance(state, agents.Blocked):
        turn = session.turn(state.turn_id)
        for callback in state.callbacks:
            print("answering:", callback.kind)
            await answer_callback(turn, callback)
        state = await turn.result(after=state)
    print(type(state).__name__, state.text)
    await session.cancel()

asyncio.run(by_id())
```

Output:

```txt
answering: sign_in
answering: approval
answering: client_tool
Completed You're in **Lyon, France**.

As for your latest email: I asked to connect your Gmail account, but the sign-in was denied, so I wasn't able to access your inbox. If you'd like, I can ask again to authorize Gmail and then tell you what your latest email is about.
```

To hand some approvals to a person in this loop, see [Hand an approval off](/studio/agents/learn/runs/run-stepper#hand-an-approval-off).

### Answer from a session app

A [session app](/studio/agents/learn/runs/channel) starts a turn with `send_message()` and shows its events. To let the functions answer while the app shows the turn, pass them to the session and wait with `turn.result(on_event=)`. It calls your function with each event as it comes. Add to the file:

```python
def show(event: agents.Event) -> None:
    match event:
        case agents.CallbackOpened(callback=callback):
            print(f"waiting on: {callback.kind}")  # in an app: show it until its CallbackResolved

async def show_and_answer() -> None:
    session = await assistant.start_session(
        on_approval=approve_reads,
        on_client_tool=agents.ClientToolAnswers(get_location.answer(read_location)),
        on_sign_in=refuse_sign_ins,
    )
    turn = await session.send_message("Where am I, and what is my latest email about?")
    state = await turn.result(on_event=show)
    while isinstance(state, agents.Blocked):
        for callback in state.callbacks:
            await answer_callback(turn, callback)  # in an app: when the person clicks
        state = await turn.result(after=state, on_event=show)
    print(type(state).__name__, state.text)
    await session.cancel()

asyncio.run(show_and_answer())
```

Output:

```txt
waiting on: sign_in
waiting on: approval
waiting on: client_tool
Completed You're in **Lyon, France**.

As for your latest email: the Gmail connector isn't signed in, and when I asked to enable it, the sign-in was denied — so I can't read your inbox right now. If you sign in to Gmail, I can check your latest email for you.
```

`iter_events()` only reads: functions passed to the session never answer while it runs. An app where a person answers every callback follows the turn with `iter_events()`, and answers each callback by id when its `CallbackOpened` event comes, with the same `answer_callback()`. Add to the file:

```python
async def from_app() -> None:
    session = await assistant.start_session()
    turn = await session.send_message("Where am I, and what is my latest email about?")
    async for event in turn.iter_events():
        match event:
            case agents.CallbackOpened(callback=callback):
                print("answering:", callback.kind)
                await answer_callback(turn, callback)  # in an app: when the person clicks
            case agents.TurnEnded(state=state):
                print(type(state).__name__)
    await session.cancel()

asyncio.run(from_app())
```

Output:

```txt
answering: approval
answering: client_tool
answering: sign_in
Completed
```

`turn.iter_events()` ends with the turn's `TurnEnded` event. A `CallbackResolved` event says a callback is no longer open: a client answered it, or it closed because its turn ended or it timed out. [Build a session app](/studio/agents/learn/runs/channel) shows each open approval as a button, and removes it on `CallbackResolved`.

An approval or a client tool call waits one hour for an answer by default: see [Approval timeout](/studio/agents/learn/agent/approvals#approval-timeout).

### Next

- [Run modes](/studio/agents/learn/where-it-runs): choose where the agent runs.
- [Approvals](/studio/agents/learn/agent/approvals): which tool calls ask, and how to answer them.
- [Build a session app](/studio/agents/learn/runs/channel): show callbacks as buttons a person clicks.
- SDK reference: [`OpenCallback`](/studio/agents/reference/turn-records#opencallback), [`Turn.answer`](/studio/agents/reference/session-and-turn#turn-answer) and [`CallbackOpened`](/studio/agents/reference/events-and-entries#callbackopened).
