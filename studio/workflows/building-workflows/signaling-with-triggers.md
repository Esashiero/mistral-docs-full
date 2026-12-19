# Signaling workflows with triggers

Source: /studio/workflows/building-workflows/signaling-with-triggers

> Send trigger events to running workflows: a handler subscribes to a conversation with a routing key, and a router relays each event to the handlers that follow it with `route`.

A [trigger](/studio/workflows/building-workflows/triggers-and-webhooks) starts a new workflow for each event. A long-lived workflow, such as an agent following a Slack thread or a pull request, also needs the events that come after it starts, like the replies in the thread or the reviews on the pull request. A trigger can't send them to a running workflow, so another workflow relays them.

### How it works

Two workflows share the work:

- A **handler** follows a conversation for as long as it needs to. Anything can start it: a trigger, the API, a schedule, or a parent workflow.
- A **router** runs once per event. A trigger starts it with the event as input, and it relays the event to the handlers that follow the event's conversation.

The router finds those handlers with [search keys](/studio/workflows/building-workflows/search-keys):

1. The handler saves a key on its execution that names the conversation, for example `slack_thread: C0123ABCD.1700000000.000100`, then waits.
2. An event of the conversation reaches the webhook. Its trigger starts a router.
3. The router builds the same key from the event, and looks up the running executions of the handler workflow that carry it.
4. The router sends the event to each of them as a [signal](/studio/workflows/interacting-with-workflows/signals). The handler takes it and carries on.

Both sides must build the key the same way, or the event never matches. The router never starts a handler: it drops an event that arrives while no handler follows its conversation.

### The triggers plugin helpers

The triggers plugin (`mistralai-workflows-plugins-triggers`) provides each part:

| Part | Helper |
|------|--------|
| Handler | `Subscriber`, a base class that saves keys, receives events, and queues them |
| Router | `route`, which looks up the handlers and signals them |
| Keys | Key builders for each provider, which both sides call |

#### Handler: `Subscriber`

Subclass `Subscriber`, declare the event types the workflow accepts, then:

- `await self.subscribe(keys)` saves routing keys on the execution. It fails the execution if it can't save the keys, because the handler would otherwise never receive an event.
- `await self.next_event(*types, timeout=None)` returns the oldest received event of one of `types`, or of any declared type without `types`, waiting for one if needed. It raises `asyncio.TimeoutError` when `timeout` runs out.
- `await self.unsubscribe(key_names)` removes keys, to stop following a conversation.
- `self.pending_events()` lists the events received but not read yet.

Events arrive at any time and wait in a queue until `next_event` takes them. On arrival, the handler drops events of undeclared types or with an invalid payload, with a warning: one bad event never fails the workflow. The queue holds at most 100 events or 1 megabyte (MB), and drops the oldest beyond that.

#### Router: `route`

```python
count = await route(to, search_keys, event, retry_for=timedelta(seconds=5))
```

Workflow code calls `route`, typically from a router's entrypoint. It looks up the running executions of workflow `to` that carry every key in `search_keys` (up to 3, matched exactly), and sends `event` to each of them. It returns how many executions it signaled.

When nothing matches, `route` retries every second for `retry_for`, in case the handler is still saving its keys, then logs a warning and returns 0. Set `retry_for=0` to give up at once. The event must be the router's trigger input, or built from it: handlers drop redeliveries by its trigger event id.

#### Keys: builders and your own

Each provider module has builders for the conversations it can follow. Each takes an event or plain values, so a handler can subscribe to something it creates mid-run, like a pull request it opens:

| Provider | Builders |
|----------|----------|
| Slack | `slack.thread_key`, `slack.message_key`, `slack.view_key`, `slack.channel_key` |
| GitHub | `github.pr_key`, `github.pr_keys` (check runs), `github.issue_key`, `github.commit_key`, `github.branch_key` |
| Linear | `linear.session_key`, `linear.issue_key`, `linear.project_key` |
| Notion | `notion.page_key`, `notion.database_key`, `notion.data_source_key`, `notion.file_upload_key` |
| Lucca | `lucca.resource_key` |

A builder raises `MissingRoutingKey` for an event that doesn't belong to such a conversation, like a GitHub comment on an issue passed to `pr_key`. A router can catch it to skip the event.

For other providers, or to route on your own identifiers, pass a dict of keys. Declare `TriggerEvent` to accept events of any provider, untyped, and read their body with `parse_body`:

```python
from pydantic import BaseModel

import mistralai.workflows as workflows
from mistralai.workflows.plugins.triggers import Subscriber, TriggerEvent, route

class OrderEvent(BaseModel):
    order_id: str
    status: str

class Order(BaseModel):
    order_id: str

@workflows.workflow.define(name="order-tracker")
class OrderTracker(Subscriber, events=[TriggerEvent]):
    @workflows.workflow.entrypoint
    async def run(self, order: Order) -> None:
        await self.subscribe({"order_id": order.order_id})
        while True:
            event = (await self.next_event()).parse_body(OrderEvent)
            if event.status == "delivered":
                return

@workflows.workflow.define(name="order-router")
class OrderRouter:
    @workflows.workflow.entrypoint
    async def run(self, event: TriggerEvent) -> int:
        return await route("order-tracker", {"order_id": event.parse_body(OrderEvent).order_id}, event)
```

Keys follow the [search key](/studio/workflows/building-workflows/search-keys) rules. Because the router is workflow code, it can also compute the keys any way it likes: parse an id out of a message, or look it up in another system with an activity.

### Examples

These examples put the pieces together for common provider conversations.

#### Follow a Slack thread

The handler starts on a mention of the app and answers every reply in the thread until nobody has replied for a day:

```python
import asyncio
from datetime import timedelta

import mistralai.workflows as workflows
from mistralai.workflows.plugins.triggers import Subscriber, route, slack

@workflows.activity()
async def reply_in_thread(mention: slack.AppMentioned, text: str) -> None: ...

@workflows.workflow.define(name="slack-thread-agent", execution_timeout=timedelta(days=7))
class SlackThreadAgent(Subscriber, events=[slack.MessagePosted]):
    @workflows.workflow.entrypoint
    async def run(self, event: slack.AppMentioned) -> None:
        await self.subscribe(slack.thread_key(event))
        await reply_in_thread(event, "On it.")
        while True:
            try:
                reply = await self.next_event(slack.MessagePosted, timeout=timedelta(days=1))
            except asyncio.TimeoutError:
                return
            await reply_in_thread(event, f"You said: {reply.body.event.text}")

@workflows.workflow.define(name="slack-thread-router")
class SlackThreadRouter:
    @workflows.workflow.entrypoint
    async def run(self, event: slack.MessagePosted) -> int:
        return await route("slack-thread-agent", slack.thread_key(event), event)
```

Create two triggers on the Slack webhook:

| Trigger | Starts | Filter |
|---------|--------|--------|
| Mentions | `slack-thread-agent` | `event_type == 'app_mentioned' && event.thread_ts == null && event.bot_id == null` |
| Thread replies | `slack-thread-router` | `event_type == 'message_posted' && event.thread_ts != null && event.bot_id == null` |

The mentions trigger keeps only top-level messages: a mention inside a followed thread would start a second handler for it. The replies trigger keeps only messages in a thread: without `event.thread_ts != null`, the top-level message that mentions the app also starts a router.

#### Follow a GitHub pull request

The handler opens a pull request, then waits for reviews on it. It learns the pull request number mid-run, so it builds the key from plain values:

```python
from datetime import timedelta

from pydantic import BaseModel

import mistralai.workflows as workflows
from mistralai.workflows.plugins.triggers import Subscriber, github, route

class Task(BaseModel):
    repo: str
    description: str

class PullRequest(BaseModel):
    number: int

@workflows.activity()
async def open_pull_request(task: Task) -> PullRequest: ...

@workflows.activity()
async def address_review(repo: str, number: int, review: str) -> None: ...

@workflows.workflow.define(name="pr-author", execution_timeout=timedelta(days=7))
class PullRequestAuthor(Subscriber, events=[github.PullRequestReviewSubmitted]):
    @workflows.workflow.entrypoint
    async def run(self, task: Task) -> None:
        pr = await open_pull_request(task)
        await self.subscribe(github.pr_key(repo=task.repo, number=pr.number))
        while True:
            review = (await self.next_event(github.PullRequestReviewSubmitted)).body.review
            if review.state == "approved":
                return
            await address_review(task.repo, pr.number, review.body or "")

@workflows.workflow.define(name="pr-review-router")
class PullRequestReviewRouter:
    @workflows.workflow.entrypoint
    async def run(self, event: github.PullRequestReviewSubmitted) -> int:
        return await route("pr-author", github.pr_key(event), event)
```

Start `pr-review-router` with a trigger on the GitHub webhook, filtered with `event_type == 'pull_request_review' && action == 'submitted' && sender.login != 'my-app[bot]'`.

`repo` is the repository's full name (`owner/name`), and `number` must be an `int`.

#### Follow a Linear agent session

Linear sends an `AgentSessionEvent` with action `created` when a user delegates an issue to your agent, and `prompted` each time they send it a message. The handler starts on the first one and follows the session:

```python
from datetime import timedelta

import mistralai.workflows as workflows
from mistralai.workflows.plugins.triggers import Subscriber, linear, route

@workflows.activity()
async def respond(session_id: str, prompt: str) -> None: ...

@workflows.workflow.define(name="linear-agent", execution_timeout=timedelta(days=7))
class LinearAgent(Subscriber, events=[linear.AgentSessionPrompted]):
    @workflows.workflow.entrypoint
    async def run(self, event: linear.AgentSessionCreated) -> None:
        session = event.body.data.agentSession
        await self.subscribe(linear.session_key(event))
        await respond(session.id, session.promptContext or "")
        while True:
            prompted = await self.next_event(linear.AgentSessionPrompted)
            activity = prompted.body.data.agentActivity
            await respond(session.id, activity.body if activity and activity.body else "")

@workflows.workflow.define(name="linear-agent-router")
class LinearAgentRouter:
    @workflows.workflow.entrypoint
    async def run(self, event: linear.AgentSessionPrompted) -> int:
        return await route("linear-agent", linear.session_key(event), event)
```

| Trigger | Starts | Filter |
|---------|--------|--------|
| New session | `linear-agent` | `event_type == 'AgentSessionEvent.created'` |
| Prompts | `linear-agent-router` | `event_type == 'AgentSessionEvent.prompted'` |

### Filter out your app's own events

Drop your app's own events in the trigger filter. A handler that posts in the conversation it follows triggers a webhook delivery for its own message. Without a filter, the router delivers that message back to the handler, which might answer it, and so on:

- Slack: `event.bot_id == null` drops every message posted by a bot. To drop only your app's, use `event.app_id != 'A0123ABCD'`.
- GitHub: `sender.login != 'my-app[bot]'`, with your GitHub App's bot user.

### Events can arrive out of order

Each event goes through its own router, and routers run concurrently, so a handler can receive two quick replies in the opposite order. When order matters, sort on a timestamp from the payload, such as `ts` on Slack, rather than on arrival order.

The handler drops duplicates: when a delivery is retried, it gets the event only once.

### Keep long-lived handlers running

A workflow's `execution_timeout` defaults to 1 hour, and covers every run of the execution: [continuing as new](/studio/workflows/building-workflows/continue-as-new) doesn't reset it. Raise it on handlers that follow a conversation for longer, as in the [examples](#examples).

To keep the history small in a handler that receives many events, continue as new. The events the handler has received but not read yet, and the ids it uses to drop duplicates, carry over to the next run. The next run starts the entrypoint again from the top, with the input you pass. Pass the event the handler started with: the entrypoint keeps the input type its trigger sends, and the next run subscribes again from it:

```python
from datetime import timedelta

import mistralai.workflows as workflows
from mistralai.workflows.plugins.triggers import Subscriber, slack

@workflows.workflow.define(name="slack-thread-agent", execution_timeout=timedelta(days=30))
class SlackThreadAgent(Subscriber, events=[slack.MessagePosted]):
    @workflows.workflow.entrypoint
    async def run(self, event: slack.AppMentioned) -> None:
        await self.subscribe(slack.thread_key(event))
        while True:
            reply = await self.next_event(slack.MessagePosted)
            ...
            if workflows.workflow.should_continue_as_new():
                workflows.workflow.continue_as_new(event)
```

When the entrypoint returns, the workflow loses the events still queued, with a warning. Check `pending_events()` before returning.

### Follow one conversation per key

An execution holds one value per key: subscribing to a second Slack thread replaces the first. To follow several conversations of the same kind, start a [child workflow](/studio/workflows/building-workflows/sub-workflows) per conversation, each subscribed to its own.

An execution can follow conversations of different kinds at once, such as a Slack thread and a pull request, because their keys differ.

### On-behalf-of handlers

Routers can't signal [on-behalf-of workflows](/studio/workflows/building-workflows/on-behalf-of): only the user who started an on-behalf-of execution can signal it. `route` skips their executions with a warning.

### Test a handler

Test timeouts and continue-as-new against the Temporal dev server, with `WorkflowEnvironment.start_local()`. The time-skipping test server resets the execution timeout when a workflow continues as new, unlike the real server, so a handler that would time out in production can pass its tests there:

```python
from temporalio.testing import WorkflowEnvironment

from mistralai.workflows.testing import create_test_worker

async def test_handler_times_out() -> None:
    async with await WorkflowEnvironment.start_local() as env:
        async with create_test_worker(env, workflows=[SlackThreadAgent], activities=[reply_in_thread]):
            ...
```

> **Note:**
>
> The dev server is a full Temporal server: it waits in real time. Keep the timeouts short in tests.

### Related pages

- [Triggers and webhooks](/studio/workflows/building-workflows/triggers-and-webhooks)
- [Search keys](/studio/workflows/building-workflows/search-keys)
- [Signals](/studio/workflows/interacting-with-workflows/signals)
- [Sub-workflows](/studio/workflows/building-workflows/sub-workflows)
- [Continue-as-new](/studio/workflows/building-workflows/continue-as-new)
