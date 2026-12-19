# Mistral client

Source: /studio/workflows/building-workflows/mistral-client

> Use get_mistral_client() in activities to get a Mistral SDK client with authentication, telemetry, and on-behalf-of credentials.

`get_mistral_client()` returns a standard [Mistral SDK client](/resources/sdks) pre-configured with workflow-aware hooks. It handles authentication, telemetry, and observability metadata automatically.

> **Warning:**
>
> Always use `get_mistral_client()` inside activities instead of constructing `Mistral(api_key=...)` directly. A vanilla client does not collect workflow-specific telemetry, does not inject observability metadata, and does not support on-behalf-of credentials.

### Quick start

```python
# ❌ Don't — misses telemetry, observability metadata, and proper auth
from mistralai.client import Mistral

client = Mistral(api_key="your_api_key")
```

```python
# ✅ Do — automatically configured for workflows
from mistralai.workflows.client import get_mistral_client

client = get_mistral_client()
```

`get_mistral_client()` is meant for code that runs inside a workflow. Its default identity, `RunAs.AUTO`, needs a workflow context and raises without one. In a script, at worker startup, or in test setup, pass `run_as=RunAs.DEPLOYMENT`:

```python
from mistralai.workflows.client import get_mistral_client
from mistralai.workflows.core.auth import RunAs

client = get_mistral_client(run_as=RunAs.DEPLOYMENT)
```

### What it adds

| Feature                      | Description                                                                                               |
| ---------------------------- | --------------------------------------------------------------------------------------------------------- |
| **Telemetry**                | Collects Mistral API telemetry for your workflow traces                                                   |
| **Observability metadata**   | Adds workflow metadata with execution and activity IDs for workflow tracing                               |
| **On-behalf-of credentials** | Calls the Mistral API as the triggering user in [on-behalf-of workflows](/studio/workflows/building-workflows/on-behalf-of), as chosen by `run_as` |
| **Automatic authentication** | Selects the correct credential for your deployment — API key, Service Account token file, or explicit key |

### Telemetry

When the workflow's OpenTelemetry provider is enabled, `get_mistral_client()` ensures that Mistral API calls automatically appear in your workflow traces.

If telemetry is disabled in the worker configuration, the wiring is skipped silently. See [Observability](/studio/workflows/observability) for more telemetry details.

### Observability metadata

Every outgoing HTTP request gets an `x-metadata` JSON header containing:

| Field          | Description               |
| -------------- | ------------------------- |
| `execution_id` | The workflow execution ID |
| `run_id`       | The workflow run ID       |
| `task_id`      | The activity ID           |
| `attempt`      | The retry attempt number  |

This metadata links each API call to the exact workflow execution and activity attempt.

### On-behalf-of credentials

`run_as` chooses the identity of each request:

- `RunAs.AUTO` (default): the triggering user in an [on-behalf-of workflow](/studio/workflows/building-workflows/on-behalf-of), the worker in any other workflow. Raises outside a workflow.
- `RunAs.EXECUTOR`: always the triggering user. Raises unless the workflow is declared `on_behalf_of=True`.
- `RunAs.DEPLOYMENT`: always the worker, inside or outside a workflow.

The identity is resolved on each request, not when the client is created. Every argument after `api_key` is keyword-only.

### Automatic authentication

`get_mistral_client()` handles authentication automatically. It selects credentials in the following order:

1. **Explicit `api_key` argument** — if you pass `get_mistral_client(api_key="...")`, that key is used directly.
2. **Service Account token file** — if `MISTRAL_SA_TOKEN_PATH` is set, Service Account authentication is used instead of `MISTRAL_API_KEY`.
3. **`MISTRAL_API_KEY` environment variable** — used as a static API key when neither of the above is set.

In most cases you can call `get_mistral_client()` with no arguments — the correct token is resolved automatically from your environment.

### Using with dependency injection

`get_mistral_client` works as a `Depends()` provider. The worker initializes it once at startup and reuses the same client across all activity executions. Because the client resolves `RunAs.AUTO` on each request, this shared client calls as the triggering user in an on-behalf-of workflow:

**Python**

```python
import mistralai.workflows as workflows
from mistralai.workflows.client import get_mistral_client
from mistralai.workflows import Depends

@workflows.activity()
async def summarize(text: str, client = Depends(get_mistral_client)) -> str:
    response = await client.chat.complete_async(
        model="mistral-large-latest",
        messages=[{"role": "user", "content": f"Summarize:\n\n{text}"}],
    )
    return response.choices[0].message.content
```

For more on the `Depends()` pattern and provider lifecycle, see [Dependency injection](/studio/workflows/building-workflows/dependency-injection).
