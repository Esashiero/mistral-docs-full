# WorkflowsException

Source: /studio/workflows/building-workflows/workflow-exception

> Raise WorkflowsException for expected, structured errors with a code and HTTP status, and look up the error codes.

Workflows provides a structured exception class, `WorkflowsException`, for consistent error handling across workflows and activities.

### When to use

Raise `WorkflowsException` for **expected, structured errors** that callers (other workflows, activities, or API consumers) need to inspect and react to — invalid input, business-rule violations, known failure modes of an external service. The structured `code` and HTTP `status` make these errors recognizable across the system and surfaceable in API responses.

For **unexpected errors** (a `KeyError`, an `httpx.ConnectError`, a panic in a third-party library), let the exception propagate. The platform will record the error in the activity/workflow event history, apply your retry policy, and ultimately mark the execution as failed if retries are exhausted. Wrapping every exception in `WorkflowsException` adds noise without information.

### Overview

`WorkflowsException` provides:

- Structured error codes via the `ErrorCode` enum
- HTTP status code mapping
- Serialization to JSON responses
- Factory methods for common error scenarios

### Basic usage

**SDK v4**

```python
import asyncio
import http
import mistralai.workflows as workflows
from mistralai.workflows.exceptions import WorkflowsException, ErrorCode
from pydantic import BaseModel

@workflows.activity()
async def validate_input(value: str) -> str:
    if not value:
        raise WorkflowsException(
            code=ErrorCode.INVALID_ARGUMENTS_ERROR,
            message="Input value cannot be empty",
            status=http.HTTPStatus.BAD_REQUEST,
        )
    return f"valid:{value}"

class Input(BaseModel):
    value: str

@workflows.workflow.define(name="exception_workflow")
class ExceptionWorkflow:
    @workflows.workflow.entrypoint
    async def run(self, params: Input) -> str:
        return await validate_input(params.value)

async def main():
    # The activity raises outside a workflow too: call it directly to see the error.
    print(await validate_input("hello"))

    try:
        await validate_input("")
    except WorkflowsException as e:
        print(f"code:    {e.code}")
        print(f"message: {e.message}")
        print(f"status:  {e.status}")

if __name__ == "__main__":
    asyncio.run(main())
```

**SDK v3**

```python
import asyncio
import http
import mistralai.workflows as workflows
from mistralai.workflows.exceptions import WorkflowsException, ErrorCode
from pydantic import BaseModel

@workflows.activity()
async def validate_input(value: str) -> str:
    if not value:
        raise WorkflowsException(
            code=ErrorCode.INVALID_ARGUMENTS_ERROR,
            message="Input value cannot be empty",
            status=http.HTTPStatus.BAD_REQUEST,
        )
    return f"valid:{value}"

class Input(BaseModel):
    value: str

@workflows.workflow.define(name="exception_workflow")
class ExceptionWorkflow:
    @workflows.workflow.entrypoint
    async def run(self, params: Input) -> str:
        return await validate_input(params.value)

async def main():
    result = await workflows.execute_workflow(
        ExceptionWorkflow,
        params=Input(value="hello"),
    )
    print(result)

    try:
        await workflows.execute_workflow(
            ExceptionWorkflow,
            params=Input(value=""),
        )
    except WorkflowsException as e:
        print(f"code:    {e.code}")
        print(f"message: {e.message}")
        print(f"status:  {e.status}")
```

**Output**

```
valid:hello
code:    invalid_arguments_error
message: Input value cannot be empty
status:  400
```

A direct call runs the activity in-process and retries it according to its retry policy before the exception reaches the caller. Run on a worker, the same exception fails the activity, and `ExceptionWorkflow` fails once the activity's retries are exhausted. A workflow started with `execute_workflow()` outside workflow code is not run inline: since Workflows SDK v4, that call raises a `WorkflowsException` with code `child_workflow_outside_workflow`.

### Constructor Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `message` | `str` | required | Human-readable error message |
| `status` | `HTTPStatus` | `INTERNAL_SERVER_ERROR` | HTTP status code |
| `code` | `ErrorCode \| str` | `TEMPORAL_SERVICE_ERROR` | Structured error code. Pass one explicitly: the default describes a Temporal service failure, not an error raised by your code. |
| `type` | `str` | `"invalid_request_error"` | Top-level error type string surfaced in API responses (matches the `type` field used by other Mistral APIs). Most callers can leave this default. |

### Error Codes

The `ErrorCode` enum provides structured error codes organized by category:

#### General Errors

| Code | Description |
|------|-------------|
| `execution_error` | General execution error |
| `temporal_error` | Temporal error |
| `temporal_service_error` | Temporal service error |
| `temporal_connection_error` | Connection to the Workflows API or Temporal failed |

#### Activity Errors

| Code | Description |
|------|-------------|
| `activity_definition_error` | Activity incorrectly defined |
| `activity_not_found_error` | Activity not found |
| `invalid_arguments_error` | Invalid arguments provided |
| `activity_not_module_level` | Activity must be at module level |
| `activity_reserved_name` | Activity name uses the prefix reserved for internal framework activities |
| `tool_argument_error` | Tool argument error |
| `rate_limit_error` | Rate limit exceeded |
| `sticky_worker_session_missing` | An activity sticky to its worker was called outside `run_sticky_worker_session` |

#### Workflow Errors

| Code | Description |
|------|-------------|
| `workflow_definition_error` | Workflow incorrectly defined |
| `child_workflow_outside_workflow` | `execute_workflow()`, `execute_activities_in_parallel()` or a workflow entrypoint was called outside workflow code (status 400, Workflows SDK v4) |
| `workflow_description_error` | Workflow description error |
| `workflow_already_started` | Workflow already running |
| `workflow_not_found` | Workflow not found |
| `invalid_params_error` | Invalid parameters |
| `workflow_timeout_error` | Workflow timed out |
| `workflow_signal_definition_error` | Signal incorrectly defined |
| `workflow_update_definition_error` | Update incorrectly defined |
| `workflow_query_error` | Fail to query a workflow |

#### Worker Errors

| Code | Description |
|------|-------------|
| `worker_registration_error` | Worker registration failed |
| `worker_runtime_config_error` | Worker runtime configuration error |
| `worker_payload_encryption_required` | The platform requires a stronger [payload encryption](/studio/workflows/building-workflows/encryption#platforms-that-require-encryption) mode than the worker's |

#### Durable Agent Errors

| Code | Description |
|------|-------------|
| `agent_execution_error` | Agent Execution Error |

#### Infrastructure Errors

| Code | Description |
|------|-------------|
| `in_memory_cache_error` | In-memory cache error |
| `rejected_query_error` | Query was rejected |
| `unserializable_payload_error` | Payload cannot be serialized |
| `blob_storage_config_error` | Blob storage configuration error |
| `input_size_exceeded_error` | Input payload exceeds the size limit |

#### API Errors

Raised when a call from the SDK to the Workflows API fails. Each code names the method and endpoint, following the `{method}_{endpoint}_error` pattern.

| Code | Description |
|------|-------------|
| `get_workflows_error` | Listing workflows failed |
| `get_workflows_versions_error` | Listing workflow versions failed |
| `get_workers_whoami_error` | Resolving the worker identity failed |
| `post_workflows_register_error` | Registering workflows failed |
| `post_workflows_execute_error` | Starting an execution failed |
| `post_executions_terminate_error` | Terminating an execution failed |
| `get_executions_error` | Getting an execution failed |
| `get_executions_trace_otel_error` | Getting an execution's OpenTelemetry trace failed |
| `get_executions_trace_summary_error` | Getting an execution's trace summary failed |
| `get_executions_trace_events_error` | Getting an execution's trace events failed |
| `post_executions_signals_error` | Sending a signal failed |
| `post_executions_queries_error` | Sending a query failed |
| `post_executions_updates_error` | Sending an update failed |
| `post_schedules_error` | Creating a schedule failed |
| `get_events_stream_error` | Streaming events failed |
| `post_events_error` | Publishing an event failed |
| `post_event_route_token_error` | Getting an event route token failed |
| `post_workers_heartbeat_error` | Sending a worker heartbeat failed |
| `post_execution_identity_error` | Getting an execution identity token failed |
