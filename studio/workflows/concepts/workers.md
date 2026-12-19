# Workers

Source: /studio/workflows/concepts/workers

> Understand workers, the stateless processes that register workflows and activities, poll for tasks, and run your code.

A worker is the process that actually runs your code. Workers connect to the Workflows platform, register the workflows and activities they know about, and poll for tasks. When the platform schedules a workflow step or activity, an available worker picks it up and executes it.

Workers are stateless and interchangeable. Any worker that has registered a given workflow or activity can execute it; there is no affinity between a specific execution and a specific worker. This means you can run as many workers as you need, and the platform distributes tasks across them automatically.

> **Tip:**
>
> **Auto-registration**: when you start a worker, all of its workflows and activities are automatically registered with the platform. There is no separate registration step, deployment manifest, or schema to maintain. Define your workflow, point the worker at it, and you can call it.

Workers are also fault-tolerant from the platform's perspective: if a worker crashes mid-execution, the platform detects the absence of [heartbeats](/studio/workflows/concepts/activities#long-running-activities-heartbeats) and reassigns the in-progress task to another worker. The workflow resumes without data loss, because the event history contains everything needed to reconstruct state.

### Starting a worker

Call `run_worker()` with the list of workflow classes the worker should handle. The worker connects to the platform, registers everything, and starts polling for tasks. It runs until the process is stopped.

```python
import asyncio
import mistralai.workflows as workflows

async def main():
    await workflows.run_worker([MyWorkflow])

if __name__ == "__main__":
    asyncio.run(main())
```

The `MISTRAL_API_KEY` environment variable determines which workspace the worker connects to. All workers sharing the same key join the [deployment](/studio/workflows/concepts/deployments) named by `DEPLOYMENT_NAME` and receive executions routed to that deployment.

```bash
MISTRAL_API_KEY=your_key DEPLOYMENT_NAME=invoice-service uv run python my_worker.py
```

By default, the worker discovers its connection settings at `https://api.mistral.ai`. If your workspace uses a dedicated API endpoint, set `SERVER_URL` to that endpoint when starting a self-hosted worker. A dedicated-org API key will not work against the default public endpoint.

```bash
SERVER_URL=https://your-dedicated-endpoint.example \
  MISTRAL_API_KEY=your_key DEPLOYMENT_NAME=invoice-service \
  uv run python my_worker.py
```

Use the base URL of your workspace's API endpoint, without `/v1`. If discovery fails with `401 Wrong API endpoint`, check that `SERVER_URL` matches the endpoint for your API key. For managed deployments, the platform sets `SERVER_URL` automatically.

### Configuring a worker in code

Instead of environment variables, you can pass the configuration to `run_worker()` as a `WorkflowsConfig`:

```python
config = workflows.WorkflowsConfig(
    worker=workflows.WorkerConfig(
        deployment_name="invoice-service",
        server_url="https://your-dedicated-endpoint.example",
    )
)

await workflows.run_worker([MyWorkflow], config=config)
```

Values set in code take precedence over environment variables. Settings you leave out still come from the environment, a `.env` file or the SDK defaults. A `WorkflowsConfig` reads and validates the environment when you create it; without one, `run_worker()` reads it when the worker starts. Header mappings set in code replace the inherited ones instead of merging with them, see [Explicit worker headers replace inherited ones](/studio/workflows/migrate-v3-to-v4#explicit-worker-headers-replace-inherited-ones).

### Stopping a worker

On `SIGTERM`, `run_worker()` stops polling, gives running activities up to `GRACEFUL_SHUTDOWN_TIMEOUT_SECONDS` (default 25) to finish, cancels the rest, flushes telemetry and returns. Ctrl+C runs the same drain, then raises `KeyboardInterrupt`. Set the timeout a few seconds below your platform's delay between `SIGTERM` and `SIGKILL`, or to 0 to cancel running activities at once. A cancelled activity fails its attempt with a retryable error and Temporal retries it on another worker, so give activities that must not be cut off a retry policy with more than one attempt.

`run_worker()` leaves `SIGTERM` alone when another handler is already installed, and never installs one with `detach=True`. See [Migrate from SDK v3 to v4](/studio/workflows/migrate-v3-to-v4#run_worker-stops-the-worker-on-sigterm) for the details.

### Execution flow

End-to-end, an execution moves through these steps:

1. A workflow execution is triggered (via API, schedule, or Studio).
2. The platform schedules a workflow task for the deployment.
3. An available worker picks up the task and starts executing the workflow.
4. When the workflow calls an activity, the platform schedules an activity task for the deployment.
5. Any available worker picks up the activity task and executes it.
6. The result is recorded in the execution history.
7. The workflow resumes with the activity result and continues.

### Worker info

To verify that a worker is connected and inspect its configuration, call the `whoami` endpoint:

```bash
curl -H "Authorization: Bearer $MISTRAL_API_KEY" \
  https://api.mistral.ai/v1/workflows/workers/whoami
```

```json
{
  "scheduler_url": "...",
  "namespace": "mistral-workflows",
  "tls": false
}
```

| Field | Description |
|-------|-------------|
| `scheduler_url` | The platform endpoint the worker is connected to |
| `namespace` | The isolation boundary for this workspace's workflows |
| `tls` | Whether the connection to the scheduler is encrypted |
