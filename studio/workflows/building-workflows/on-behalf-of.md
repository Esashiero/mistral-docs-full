# On-behalf-of workflows

Source: /studio/workflows/building-workflows/on-behalf-of

> Run a workflow as the user who triggered it, with short-lived user credentials in activities, on a hardened deployment.

> **Warning:**
>
> On-behalf-of workflows require a [hardened deployment](/studio/deployments/self-hosted/hardened-workflows). They cannot be registered in a non-hardened deployment.

Some workflows need to act **as the user who triggered them** — for example, accessing the user's connectors, querying resources scoped to their workspace, or calling the Mistral API with their identity. On-behalf-of (OBO) mode makes this possible.

When a workflow is marked as OBO, the platform captures the triggering user's identity at execution time and makes it available to the worker. The worker can then obtain short-lived credentials that represent that user, without ever seeing their API key or session token.

### How it works

At execution time, the platform attaches the triggering user's identity to the execution context. When an activity requests user credentials, the SDK:

1. Retrieves the execution token from the current workflow context.
2. Exchanges it with the platform for a short-lived JWT representing the triggering user.
3. Injects the JWT into the `Authorization` header of every outgoing request.
4. Caches and refreshes the JWT automatically.

From the activity's perspective, the client behaves like a normal Mistral client — the identity swap is transparent.

### Enabling OBO mode

Set `on_behalf_of=True` on the workflow definition:

**Python**

```python
import mistralai.workflows as workflows

@workflows.workflow.define(name="user_report", on_behalf_of=True)
class UserReportWorkflow:
    @workflows.workflow.entrypoint
    async def run(self, report_type: str) -> dict:
        ...
```

### Using user credentials in activities

Inside an activity, create a Mistral client with `run_as=RunAs.EXECUTOR`:

**SDK v4**

```python
from datetime import timedelta

import mistralai.workflows as workflows
from mistralai.workflows.client import get_mistral_client
from mistralai.workflows.core.auth import RunAs

@workflows.workflow.define(name="user_search", on_behalf_of=True)
class UserSearchWorkflow:
    @workflows.workflow.entrypoint
    async def run(self, query: str) -> str:
        return await search_with_user_identity(query)

@workflows.activity(start_to_close_timeout=timedelta(seconds=30))
async def search_with_user_identity(query: str) -> str:
    client = get_mistral_client(run_as=RunAs.EXECUTOR)
    response = await client.chat.complete_async(
        model="mistral-medium-latest",
        messages=[{"role": "user", "content": query}],
    )
    return response.choices[0].message.content
```

**SDK v3**

```python
from datetime import timedelta

import mistralai.workflows as workflows
from mistralai.workflows.client import get_mistral_client

@workflows.workflow.define(name="user_search", on_behalf_of=True)
class UserSearchWorkflow:
    @workflows.workflow.entrypoint
    async def run(self, query: str) -> str:
        return await search_with_user_identity(query)

@workflows.activity(start_to_close_timeout=timedelta(seconds=30))
async def search_with_user_identity(query: str) -> str:
    client = get_mistral_client(use_executor_credentials=True)
    response = await client.chat.complete_async(
        model="mistral-medium-latest",
        messages=[{"role": "user", "content": query}],
    )
    return response.choices[0].message.content
```

`run_as` chooses the identity of each request the client sends:

| `run_as` | In an `on_behalf_of=True` workflow | In any other workflow | Outside a workflow |
| --- | --- | --- | --- |
| `RunAs.AUTO` (default) | Triggering user | Worker | Raises |
| `RunAs.EXECUTOR` | Triggering user | Raises | Raises |
| `RunAs.DEPLOYMENT` | Worker | Worker | Worker |

Every "Raises" is a non-retryable `WorkflowError`, raised before the request is sent. In an `on_behalf_of=True` workflow, `RunAs.AUTO` and `RunAs.EXECUTOR` also raise when the run has no triggering user, for example when a schedule started it.

Use `RunAs.EXECUTOR` when a request must act as the user, such as reading their resources: `RunAs.AUTO` silently calls as the worker if the workflow is not declared `on_behalf_of=True`. `RunAs.AUTO` follows the declaration of the workflow that sends the request, not of its parent: a child workflow without `on_behalf_of=True` calls as the worker even when its parent runs on behalf of a user.

> **Note:**
>
> `get_mistral_client()` provides more than OBO support — it also handles telemetry and observability metadata. See [Mistral client](/studio/workflows/building-workflows/mistral-client) for the full list of features.

### Mixing worker and user credentials

You can call the Mistral API **as the worker** within an OBO workflow, for example to ensure requests are rate-limited against the worker's workspace rather than the user's. Create a second client with `run_as=RunAs.DEPLOYMENT`:

**SDK v4**

```python
@workflows.activity(start_to_close_timeout=timedelta(seconds=30))
async def my_activity(query: str) -> str:
    # Calls the API as the triggering user
    user_client = get_mistral_client(run_as=RunAs.EXECUTOR)

    # Calls the API as the worker (uses the worker's own credentials)
    worker_client = get_mistral_client(run_as=RunAs.DEPLOYMENT)
    ...
```

**SDK v3**

```python
@workflows.activity(start_to_close_timeout=timedelta(seconds=30))
async def my_activity(query: str) -> str:
    # Calls the API as the triggering user
    user_client = get_mistral_client(use_executor_credentials=True)

    # Calls the API as the worker (uses the worker's own API key)
    worker_client = get_mistral_client(use_executor_credentials=False)
    ...
```

This lets you choose the right identity on a per-call basis within the same activity.

### Constraints

> **Warning:**
>
> A run started by a schedule can't act on behalf of a user: it has no user identity. Its requests with `RunAs.AUTO` or `RunAs.EXECUTOR` fail with "This workflow runs on behalf of a user, but this run has no user identity." Use `RunAs.DEPLOYMENT` for those requests, or don't declare the workflow `on_behalf_of=True`.

- Only a user can start an on-behalf-of workflow: from AI Studio, or with an API key the user owns. An API key owned by a service account carries no user, so the start is refused with a 403, "On-behalf-of workflows require user identity".
- The identity JWT is short-lived and scoped to the execution. If the execution ends, the JWT can no longer be refreshed.
- A workflow that doesn't run on behalf of a user can't start an on-behalf-of child, or continue as new into an on-behalf-of workflow. The child or new run fails with a 403: "On-behalf-of workflows cannot be started by a workflow that does not run on behalf of a user", or "On-behalf-of workflows cannot continue an execution that does not run on behalf of a user".
- An execution keeps the `on_behalf_of` flag it started with. Runs started by continue-as-new, a retry or a cron run keep that flag after a redeploy, so a changed declaration applies only to executions started afterwards.
