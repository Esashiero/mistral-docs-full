# Product Limits

Source: /studio/workflows/managing-workflows-in-production/limits

> Limits on execution length, payload size, execution rate, retention, workers, and workflow names in Mistral Workflows.

Mistral Workflows applies limits to keep the platform fast and predictable for every workflow. Each section lists a limit and how to design around it.

Most values are platform limits that you can't change. Concurrency and retry values are SDK defaults that you can override in your worker or activity configuration.

### Summary

| Limit | Value |
|-------|-------|
| Event history per execution | 51,200 events or 50 MB |
| Workflow input | 2 MB |
| Activity input or output | 2 MB per call |
| Child workflow inputs started at once | 3 MB in total |
| Workflow executions started | 500 per minute per caller |
| Execution retention | 30 days |
| Synchronous execution wait | 290 seconds by default, 600 seconds maximum |
| Search keys per execution | 20 |
| Workflow name length | 128 characters |
| Concurrent activities per worker | 100 |
| Activity attempts | 3, with 2x backoff |

### Workflow run duration

A workflow can run indefinitely, as long as it starts a new run with [Continue-As-New](/studio/workflows/building-workflows/continue-as-new) before its event history reaches the cap.

- The platform caps each execution's event history at **51,200 events or 50 MB**, whichever comes first.
- When an execution reaches the cap, the platform terminates it. You can't resume a terminated execution.

For long-running workflows, call `workflows.workflow.should_continue_as_new()` in your main loop. It returns `True` when the history is close to the cap, so you can call `continue_as_new()` with the state to carry forward.

### How much data you can pass

| Payload | Limit |
|---------|-------|
| Workflow input | 2 MB |
| Activity input or output | 2 MB per call |

The SDK checks payloads against 1.9 MB to leave room for metadata, so plan for 1.9 MB of serialized data per payload.

When a workflow starts many [child workflows](/studio/workflows/building-workflows/sub-workflows) at once, the SDK keeps the inputs of the starts in progress under 3 MB in total. It waits for earlier starts to complete before sending more, so a large fan-out starts progressively instead of failing. Pass references instead of data to start children faster.

For larger data:

- Keep it inside activities: fetch, process, and store it in the same activity. Return only a reference, such as a file path or an ID.
- Use [payload offloading](/studio/workflows/building-workflows/payload-offloading) to store large payloads in your own blob storage automatically.

### How often you can start a workflow

Start up to **500 workflow executions per minute**.  The limit applies per caller: per user, per service account, or per workspace for workspace API keys. It covers every way of starting an execution through the API, including the SDK and webhooks.

When you exceed it, the API returns `429 Too Many Requests` with the error code `WF_1108`. Wait and retry with exponential backoff.

To limit how fast your own activities call an upstream API, refer to [Rate Limiting in Workflows](/studio/workflows/managing-workflows-in-production/rate-limiting).

### How long executions stay available

The platform keeps executions for **30 days**. After that, the platform deletes their event history, logs, inputs, and results.

To keep results longer, store them yourself from an activity, for example in a database or blob storage.

### How long a schedule runs

A [schedule](/studio/workflows/building-workflows/scheduling) runs until you delete it. To stop it after a fixed number of runs, set `max_executions`. To stop it at a given date, set `end_at`.

### How long a synchronous call waits

When you start an execution with `wait_for_result=true`, the call waits **290 seconds** for the result by default. Set `timeout_seconds` to wait longer, up to **600 seconds**.

If the execution doesn't finish in time, the call returns an error, but the execution keeps running. For anything longer, start the execution asynchronously and read its result later.

### How many activities run in parallel

These values are SDK defaults. Change them in your worker configuration or with the matching environment variable.

| Setting | Default | Environment variable |
|---------|---------|----------------------|
| Concurrent activities per worker | 100 | `MAX_CONCURRENT_ACTIVITIES` |
| Workflow-task polls per worker | 5 | `MAX_WORKFLOW_TASK_POLLERS` |
| Activity-task polls per worker | 5 | `MAX_ACTIVITY_TASK_POLLERS` |

Each distinct rate limit key adds an internal worker with its own polls. A worker process supports 100 concurrent calls in total, so keep the number of keys low. See [Rate limit keys and poll limits](/studio/workflows/managing-workflows-in-production/rate-limiting#rate-limit-keys-and-poll-limits).

To run more activities in parallel, run more worker replicas rather than raising the limits of one process.

### How many times an activity is retried

By default, an activity gets **3 attempts in total**, including the first one. The wait between attempts starts at 1 second and doubles each time, up to 100 seconds.

Change these per activity with `retry_policy_max_attempts` and `retry_policy_backoff_coefficient`, or for the whole worker with the matching worker settings. See [Activities](/studio/workflows/concepts/activities).

### Search key limits

| Limit | Value |
|-------|-------|
| Keys per execution | 20 |
| Key name length | 256 characters |
| Value length | 8,192 characters (the platform truncates longer values) |

See [Key rules](/studio/workflows/building-workflows/search-keys#key-rules) for the full list.

### How long a worker stays registered

- A worker sends heartbeats to the platform. If no heartbeat arrives for about **1 minute**, the platform considers the worker offline.
- A workflow's registration expires after **2 hours** if no worker registers it again. Running workers refresh it automatically.

### Workflow name rules

- A workflow name is at most **128 characters** and uses only letters, digits, `-`, and `_`.
- A workflow tag is at most **100 characters**.
