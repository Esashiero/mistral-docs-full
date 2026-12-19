# Workflows Executions

Source: /api/endpoint/workflows/executions

> Workflows API - executions.

## Workflows Executions Endpoints

Workflows API - executions.

### <b>GET</b> /v1/workflows/executions/\{execution\_id\} \{#operation-get_workflow_execution_v1_workflows_executions_execution_id_get\}

_Get Workflow Execution_

Get Workflow Execution

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.executions.getWorkflowExecution({
    executionId: "<id>",
  });

  console.log(result);
}

run();

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.workflows.executions.get_workflow_execution(execution_id="<id>", include_search_keys=False)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/executions/{execution_id} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_workflow_execution_v1_workflows_executions_execution_id_get_parameters\}

###### execution_id \{#operation-get_workflow_execution_v1_workflows_executions_execution_id_get_parameters_execution_id\}

###### include_search_keys \{#operation-get_workflow_execution_v1_workflows_executions_execution_id_get_parameters_include_search_keys\}

Include the execution's search keys (metadata) in the response.

#### Responses Examples \{#operation-get_workflow_execution_v1_workflows_executions_execution_id_get_responses-examples\}

200

```json
{
  "end_time": null,
  "execution_id": "ipsum eiusmod",
  "result": null,
  "root_execution_id": "consequat do",
  "start_time": "2025-10-07T20:56:01.974Z",
  "status": "RUNNING",
  "workflow_name": "reprehenderit ut dolore"
}
```

#### Responses \{#operation-get_workflow_execution_v1_workflows_executions_execution_id_get_responses\}

200

Successful Response

###### deployment_name \{#operation-get_workflow_execution_v1_workflows_executions_execution_id_get_responses_200_application-json_deployment_name\}

The name of the deployment that ran this execution

###### end_time \{#operation-get_workflow_execution_v1_workflows_executions_execution_id_get_responses_200_application-json_end_time\}

The end time of the workflow execution, if available

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### error \{#operation-get_workflow_execution_v1_workflows_executions_execution_id_get_responses_200_application-json_error\}

Why the execution stopped, when the API can tell. Today only WF_1116: Billing's spend check terminated its latest run before any worker ran it.

##### ExecutionError \{#operation-get_workflow_execution_v1_workflows_executions_execution_id_get_responses_200_application-json_error_executionerror\}

Why the execution stopped, when the API can tell. Today only WF_1116: Billing's spend check terminated its latest run before any worker ran it.

###### code \{#operation-get_workflow_execution_v1_workflows_executions_execution_id_get_responses_200_application-json_error_executionerror_code\}

The error code, such as WF_1116

###### detail \{#operation-get_workflow_execution_v1_workflows_executions_execution_id_get_responses_200_application-json_error_executionerror_detail\}

What stopped the execution, and what to do about it

###### execution_id \{#operation-get_workflow_execution_v1_workflows_executions_execution_id_get_responses_200_application-json_execution_id\}

The ID of the workflow execution

###### parent_execution_id \{#operation-get_workflow_execution_v1_workflows_executions_execution_id_get_responses_200_application-json_parent_execution_id\}

The parent execution ID of the workflow execution

###### result \{#operation-get_workflow_execution_v1_workflows_executions_execution_id_get_responses_200_application-json_result\}

The result of the workflow execution, if available

###### root_execution_id \{#operation-get_workflow_execution_v1_workflows_executions_execution_id_get_responses_200_application-json_root_execution_id\}

The root execution ID of the workflow execution

###### run_id \{#operation-get_workflow_execution_v1_workflows_executions_execution_id_get_responses_200_application-json_run_id\}

The unique run identifier (database UUID)

###### search_keys \{#operation-get_workflow_execution_v1_workflows_executions_execution_id_get_responses_200_application-json_search_keys\}

The execution's search keys (metadata), if requested via include_search_keys.

###### start_time \{#operation-get_workflow_execution_v1_workflows_executions_execution_id_get_responses_200_application-json_start_time\}

The start time of the workflow execution

###### status \{#operation-get_workflow_execution_v1_workflows_executions_execution_id_get_responses_200_application-json_status\}

The status of the workflow execution

###### total_duration_ms \{#operation-get_workflow_execution_v1_workflows_executions_execution_id_get_responses_200_application-json_total_duration_ms\}

The total duration of the trace in milliseconds

###### user_id \{#operation-get_workflow_execution_v1_workflows_executions_execution_id_get_responses_200_application-json_user_id\}

The ID of the user who triggered the execution

###### workflow_id \{#operation-get_workflow_execution_v1_workflows_executions_execution_id_get_responses_200_application-json_workflow_id\}

The ID of the workflow

###### workflow_name \{#operation-get_workflow_execution_v1_workflows_executions_execution_id_get_responses_200_application-json_workflow_name\}

The name of the workflow

### <b>GET</b> /v1/workflows/executions/\{execution\_id\}/history \{#operation-get_workflow_execution_history_v1_workflows_executions_execution_id_history_get\}

_Get Workflow Execution History_

Get Workflow Execution History

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.executions.getWorkflowExecutionHistory({
    executionId: "<id>",
  });

  console.log(result);
}

run();

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.workflows.executions.get_workflow_execution_history(execution_id="<id>", decode_payloads=True)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/history \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_workflow_execution_history_v1_workflows_executions_execution_id_history_get_parameters\}

###### execution_id \{#operation-get_workflow_execution_history_v1_workflows_executions_execution_id_history_get_parameters_execution_id\}

###### decode_payloads \{#operation-get_workflow_execution_history_v1_workflows_executions_execution_id_history_get_parameters_decode_payloads\}

#### Responses Examples \{#operation-get_workflow_execution_history_v1_workflows_executions_execution_id_history_get_responses-examples\}

200

```json
null
```

#### Responses \{#operation-get_workflow_execution_history_v1_workflows_executions_execution_id_history_get_responses\}

200

Successful Response

### <b>POST</b> /v1/workflows/executions/\{execution\_id\}/signals \{#operation-signal_workflow_execution_v1_workflows_executions_execution_id_signals_post\}

_Signal Workflow Execution_

Signal Workflow Execution

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.executions.signalWorkflowExecution({
    executionId: "<id>",
    signalInvocationBody: {
      name: "<value>",
    },
  });

  console.log(result);
}

run();

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.workflows.executions.signal_workflow_execution(execution_id="<id>", name="<value>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/signals \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "name": "ipsum eiusmod"
}'
```

#### Parameters \{#operation-signal_workflow_execution_v1_workflows_executions_execution_id_signals_post_parameters\}

###### execution_id \{#operation-signal_workflow_execution_v1_workflows_executions_execution_id_signals_post_parameters_execution_id\}

#### Request Example \{#operation-signal_workflow_execution_v1_workflows_executions_execution_id_signals_post_request-examples\}

```json
{
  "name": "ipsum eiusmod"
}
```

#### Request Body \{#operation-signal_workflow_execution_v1_workflows_executions_execution_id_signals_post_request\}

###### call_context \{#operation-signal_workflow_execution_v1_workflows_executions_execution_id_signals_post_request_call_context\}

Cleartext technical values (ids, flags) for the code this call runs, read with `get_call_context()`. Not covered by payload encryption: never put customer content here.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### input \{#operation-signal_workflow_execution_v1_workflows_executions_execution_id_signals_post_request_input\}

Input data for the signal, matching its schema

##### NetworkEncodedInput \{#operation-signal_workflow_execution_v1_workflows_executions_execution_id_signals_post_request_input_networkencodedinput\}

###### AdditionalProperties \{#operation-signal_workflow_execution_v1_workflows_executions_execution_id_signals_post_request_input_networkencodedinput_additionalproperties\}

###### b64payload \{#operation-signal_workflow_execution_v1_workflows_executions_execution_id_signals_post_request_input_networkencodedinput_b64payload\}

The encoded payload

###### empty \{#operation-signal_workflow_execution_v1_workflows_executions_execution_id_signals_post_request_input_networkencodedinput_empty\}

Whether the payload is empty

_Default Value:_ `false`

###### encoding_options \{#operation-signal_workflow_execution_v1_workflows_executions_execution_id_signals_post_request_input_networkencodedinput_encoding_options\}

The encoding of the payload

###### name \{#operation-signal_workflow_execution_v1_workflows_executions_execution_id_signals_post_request_name\}

The name of the signal to send

#### Responses Examples \{#operation-signal_workflow_execution_v1_workflows_executions_execution_id_signals_post_responses-examples\}

202

```json
{}
```

#### Server-Side Events \{#operation-signal_workflow_execution_v1_workflows_executions_execution_id_signals_post_responses\}

202

Successful Response

###### message \{#operation-signal_workflow_execution_v1_workflows_executions_execution_id_signals_post_responses_202_application-json_message\}

_Default Value:_ `"Signal accepted"`

### <b>POST</b> /v1/workflows/executions/\{execution\_id\}/queries \{#operation-query_workflow_execution_v1_workflows_executions_execution_id_queries_post\}

_Query Workflow Execution_

Query Workflow Execution

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.executions.queryWorkflowExecution({
    executionId: "<id>",
    queryInvocationBody: {
      name: "<value>",
    },
  });

  console.log(result);
}

run();

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.workflows.executions.query_workflow_execution(execution_id="<id>", name="<value>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/queries \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "name": "ipsum eiusmod"
}'
```

#### Parameters \{#operation-query_workflow_execution_v1_workflows_executions_execution_id_queries_post_parameters\}

###### execution_id \{#operation-query_workflow_execution_v1_workflows_executions_execution_id_queries_post_parameters_execution_id\}

#### Request Example \{#operation-query_workflow_execution_v1_workflows_executions_execution_id_queries_post_request-examples\}

```json
{
  "name": "ipsum eiusmod"
}
```

#### Request Body \{#operation-query_workflow_execution_v1_workflows_executions_execution_id_queries_post_request\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### input \{#operation-query_workflow_execution_v1_workflows_executions_execution_id_queries_post_request_input\}

Input data for the query, matching its schema

##### NetworkEncodedInput \{#operation-query_workflow_execution_v1_workflows_executions_execution_id_queries_post_request_input_networkencodedinput\}

###### b64payload \{#operation-query_workflow_execution_v1_workflows_executions_execution_id_queries_post_request_input_networkencodedinput_b64payload\}

The encoded payload

###### empty \{#operation-query_workflow_execution_v1_workflows_executions_execution_id_queries_post_request_input_networkencodedinput_empty\}

Whether the payload is empty

_Default Value:_ `false`

###### encoding_options \{#operation-query_workflow_execution_v1_workflows_executions_execution_id_queries_post_request_input_networkencodedinput_encoding_options\}

The encoding of the payload

###### name \{#operation-query_workflow_execution_v1_workflows_executions_execution_id_queries_post_request_name\}

The name of the query to request

#### Responses Examples \{#operation-query_workflow_execution_v1_workflows_executions_execution_id_queries_post_responses-examples\}

200

```json
{
  "query_name": "ipsum eiusmod",
  "result": null
}
```

#### Responses \{#operation-query_workflow_execution_v1_workflows_executions_execution_id_queries_post_responses\}

200

Successful Response

###### query_name \{#operation-query_workflow_execution_v1_workflows_executions_execution_id_queries_post_responses_200_application-json_query_name\}

###### result \{#operation-query_workflow_execution_v1_workflows_executions_execution_id_queries_post_responses_200_application-json_result\}

The result of the Query workflow call

### <b>POST</b> /v1/workflows/executions/\{execution\_id\}/terminate \{#operation-terminate_workflow_execution_v1_workflows_executions_execution_id_terminate_post\}

_Terminate Workflow Execution_

Terminate Workflow Execution

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  await mistral.workflows.executions.terminateWorkflowExecution({
    executionId: "<id>",
  });

}

run();

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    mistral.workflows.executions.terminate_workflow_execution(execution_id="<id>")

    # Use the SDK ...

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/terminate \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-terminate_workflow_execution_v1_workflows_executions_execution_id_terminate_post_parameters\}

###### execution_id \{#operation-terminate_workflow_execution_v1_workflows_executions_execution_id_terminate_post_parameters_execution_id\}

### <b>POST</b> /v1/workflows/executions/terminate \{#operation-batch_terminate_workflow_executions_v1_workflows_executions_terminate_post\}

_Batch Terminate Workflow Executions_

Batch Terminate Workflow Executions

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.executions.batchTerminateWorkflowExecutions({
    executionIds: [
      "<value 1>",
      "<value 2>",
    ],
  });

  console.log(result);
}

run();

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.workflows.executions.batch_terminate_workflow_executions(execution_ids=[
        "<value 1>",
        "<value 2>",
    ])

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/executions/terminate \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "execution_ids": [
    "ipsum eiusmod"
  ]
}'
```

#### Request Example \{#operation-batch_terminate_workflow_executions_v1_workflows_executions_terminate_post_request-examples\}

```json
{
  "execution_ids": [
    "ipsum eiusmod"
  ]
}
```

#### Request Body \{#operation-batch_terminate_workflow_executions_v1_workflows_executions_terminate_post_request\}

###### execution_ids \{#operation-batch_terminate_workflow_executions_v1_workflows_executions_terminate_post_request_execution_ids\}

List of execution IDs to process

#### Responses Examples \{#operation-batch_terminate_workflow_executions_v1_workflows_executions_terminate_post_responses-examples\}

200

```json
{}
```

#### Responses \{#operation-batch_terminate_workflow_executions_v1_workflows_executions_terminate_post_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### results \{#operation-batch_terminate_workflow_executions_v1_workflows_executions_terminate_post_responses_200_application-json_results\}

Mapping of execution_id to result with status and optional error message

##### BatchExecutionResult \{#operation-batch_terminate_workflow_executions_v1_workflows_executions_terminate_post_responses_200_application-json_results_batchexecutionresult\}

###### error \{#operation-batch_terminate_workflow_executions_v1_workflows_executions_terminate_post_responses_200_application-json_results_batchexecutionresult_error\}

Error message if operation failed

###### status \{#operation-batch_terminate_workflow_executions_v1_workflows_executions_terminate_post_responses_200_application-json_results_batchexecutionresult_status\}

Status of the operation (success/failure)

### <b>POST</b> /v1/workflows/executions/\{execution\_id\}/cancel \{#operation-cancel_workflow_execution_v1_workflows_executions_execution_id_cancel_post\}

_Cancel Workflow Execution_

Cancel Workflow Execution

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  await mistral.workflows.executions.cancelWorkflowExecution({
    executionId: "<id>",
  });

}

run();

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    mistral.workflows.executions.cancel_workflow_execution(execution_id="<id>")

    # Use the SDK ...

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/cancel \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-cancel_workflow_execution_v1_workflows_executions_execution_id_cancel_post_parameters\}

###### execution_id \{#operation-cancel_workflow_execution_v1_workflows_executions_execution_id_cancel_post_parameters_execution_id\}

### <b>POST</b> /v1/workflows/executions/cancel \{#operation-batch_cancel_workflow_executions_v1_workflows_executions_cancel_post\}

_Batch Cancel Workflow Executions_

Batch Cancel Workflow Executions

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.executions.batchCancelWorkflowExecutions({
    executionIds: [],
  });

  console.log(result);
}

run();

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.workflows.executions.batch_cancel_workflow_executions(execution_ids=[])

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/executions/cancel \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "execution_ids": [
    "ipsum eiusmod"
  ]
}'
```

#### Request Example \{#operation-batch_cancel_workflow_executions_v1_workflows_executions_cancel_post_request-examples\}

```json
{
  "execution_ids": [
    "ipsum eiusmod"
  ]
}
```

#### Request Body \{#operation-batch_cancel_workflow_executions_v1_workflows_executions_cancel_post_request\}

###### execution_ids \{#operation-batch_cancel_workflow_executions_v1_workflows_executions_cancel_post_request_execution_ids\}

List of execution IDs to process

#### Responses Examples \{#operation-batch_cancel_workflow_executions_v1_workflows_executions_cancel_post_responses-examples\}

200

```json
{}
```

#### Responses \{#operation-batch_cancel_workflow_executions_v1_workflows_executions_cancel_post_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### results \{#operation-batch_cancel_workflow_executions_v1_workflows_executions_cancel_post_responses_200_application-json_results\}

Mapping of execution_id to result with status and optional error message

##### BatchExecutionResult \{#operation-batch_cancel_workflow_executions_v1_workflows_executions_cancel_post_responses_200_application-json_results_batchexecutionresult\}

###### error \{#operation-batch_cancel_workflow_executions_v1_workflows_executions_cancel_post_responses_200_application-json_results_batchexecutionresult_error\}

Error message if operation failed

###### status \{#operation-batch_cancel_workflow_executions_v1_workflows_executions_cancel_post_responses_200_application-json_results_batchexecutionresult_status\}

Status of the operation (success/failure)

### <b>POST</b> /v1/workflows/executions/\{execution\_id\}/reset \{#operation-reset_workflow_v1_workflows_executions_execution_id_reset_post\}

_Reset Workflow_

Reset Workflow

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  await mistral.workflows.executions.resetWorkflow({
    executionId: "<id>",
    resetInvocationBody: {
      eventId: 24149,
    },
  });

}

run();

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    mistral.workflows.executions.reset_workflow(execution_id="<id>", event_id=24149, exclude_signals=False, exclude_updates=False)

    # Use the SDK ...

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/reset \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "event_id": 87
}'
```

#### Parameters \{#operation-reset_workflow_v1_workflows_executions_execution_id_reset_post_parameters\}

###### execution_id \{#operation-reset_workflow_v1_workflows_executions_execution_id_reset_post_parameters_execution_id\}

#### Request Example \{#operation-reset_workflow_v1_workflows_executions_execution_id_reset_post_request-examples\}

```json
{
  "event_id": 87
}
```

#### Request Body \{#operation-reset_workflow_v1_workflows_executions_execution_id_reset_post_request\}

###### event_id \{#operation-reset_workflow_v1_workflows_executions_execution_id_reset_post_request_event_id\}

The event ID to reset the workflow execution to

###### exclude_signals \{#operation-reset_workflow_v1_workflows_executions_execution_id_reset_post_request_exclude_signals\}

Whether to exclude signals that happened after the reset point

_Default Value:_ `false`

###### exclude_updates \{#operation-reset_workflow_v1_workflows_executions_execution_id_reset_post_request_exclude_updates\}

Whether to exclude updates that happened after the reset point

_Default Value:_ `false`

###### reason \{#operation-reset_workflow_v1_workflows_executions_execution_id_reset_post_request_reason\}

Reason for resetting the workflow execution

### <b>POST</b> /v1/workflows/executions/\{execution\_id\}/updates \{#operation-update_workflow_execution_v1_workflows_executions_execution_id_updates_post\}

_Update Workflow Execution_

Update Workflow Execution

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.executions.updateWorkflowExecution({
    executionId: "<id>",
    updateInvocationBody: {
      name: "<value>",
    },
  });

  console.log(result);
}

run();

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.workflows.executions.update_workflow_execution(execution_id="<id>", name="<value>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/updates \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "name": "ipsum eiusmod"
}'
```

#### Parameters \{#operation-update_workflow_execution_v1_workflows_executions_execution_id_updates_post_parameters\}

###### execution_id \{#operation-update_workflow_execution_v1_workflows_executions_execution_id_updates_post_parameters_execution_id\}

#### Request Example \{#operation-update_workflow_execution_v1_workflows_executions_execution_id_updates_post_request-examples\}

```json
{
  "name": "ipsum eiusmod"
}
```

#### Request Body \{#operation-update_workflow_execution_v1_workflows_executions_execution_id_updates_post_request\}

###### call_context \{#operation-update_workflow_execution_v1_workflows_executions_execution_id_updates_post_request_call_context\}

Cleartext technical values (ids, flags) for the code this call runs, read with `get_call_context()`. Not covered by payload encryption: never put customer content here.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### input \{#operation-update_workflow_execution_v1_workflows_executions_execution_id_updates_post_request_input\}

Input data for the update, matching its schema

##### NetworkEncodedInput \{#operation-update_workflow_execution_v1_workflows_executions_execution_id_updates_post_request_input_networkencodedinput\}

###### b64payload \{#operation-update_workflow_execution_v1_workflows_executions_execution_id_updates_post_request_input_networkencodedinput_b64payload\}

The encoded payload

###### empty \{#operation-update_workflow_execution_v1_workflows_executions_execution_id_updates_post_request_input_networkencodedinput_empty\}

Whether the payload is empty

_Default Value:_ `false`

###### encoding_options \{#operation-update_workflow_execution_v1_workflows_executions_execution_id_updates_post_request_input_networkencodedinput_encoding_options\}

The encoding of the payload

###### name \{#operation-update_workflow_execution_v1_workflows_executions_execution_id_updates_post_request_name\}

The name of the update to request

#### Responses Examples \{#operation-update_workflow_execution_v1_workflows_executions_execution_id_updates_post_responses-examples\}

200

```json
{
  "result": null,
  "update_name": "ipsum eiusmod"
}
```

#### Responses \{#operation-update_workflow_execution_v1_workflows_executions_execution_id_updates_post_responses\}

200

Successful Response

###### result \{#operation-update_workflow_execution_v1_workflows_executions_execution_id_updates_post_responses_200_application-json_result\}

The result of the Update workflow call

###### update_name \{#operation-update_workflow_execution_v1_workflows_executions_execution_id_updates_post_responses_200_application-json_update_name\}

### <b>GET</b> /v1/workflows/executions/\{execution\_id\}/trace/info \{#operation-get_workflow_execution_trace_info\}

_Get Workflow Execution Trace Info_

Get Workflow Execution Trace Info

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.executions.getWorkflowExecutionTraceInfo({
    executionId: "<id>",
  });

  console.log(result);
}

run();

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.workflows.executions.get_workflow_execution_trace_info(execution_id="<id>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/trace/info \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_workflow_execution_trace_info_parameters\}

###### execution_id \{#operation-get_workflow_execution_trace_info_parameters_execution_id\}

#### Responses Examples \{#operation-get_workflow_execution_trace_info_responses-examples\}

200

```json
{}
```

#### Responses \{#operation-get_workflow_execution_trace_info_responses\}

200

Successful Response

###### has_trace_data \{#operation-get_workflow_execution_trace_info_responses_200_application-json_has_trace_data\}

Whether trace data is available in the trace backend for this execution

_Default Value:_ `false`

###### otel_trace_id \{#operation-get_workflow_execution_trace_info_responses_200_application-json_otel_trace_id\}

The ID of the trace, if available

### <b>GET</b> /v1/workflows/executions/\{execution\_id\}/trace/otel \{#operation-get_workflow_execution_trace_otel\}

_Get Workflow Execution Trace Otel_

Get Workflow Execution Trace Otel

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.executions.getWorkflowExecutionTraceOtel({
    executionId: "<id>",
  });

  console.log(result);
}

run();

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.workflows.executions.get_workflow_execution_trace_otel(execution_id="<id>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/trace/otel \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_workflow_execution_trace_otel_parameters\}

###### execution_id \{#operation-get_workflow_execution_trace_otel_parameters_execution_id\}

#### Responses Examples \{#operation-get_workflow_execution_trace_otel_responses-examples\}

200

```json
{
  "data_source": "ipsum eiusmod",
  "end_time": null,
  "execution_id": "consequat do",
  "result": null,
  "root_execution_id": "reprehenderit ut dolore",
  "start_time": "2025-10-07T20:56:01.974Z",
  "status": "RUNNING",
  "workflow_name": "occaecat dolor sit"
}
```

#### Responses \{#operation-get_workflow_execution_trace_otel_responses\}

200

Successful Response

###### data_source \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_data_source\}

The data source of the trace

###### deployment_name \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_deployment_name\}

The name of the deployment that ran this execution

###### end_time \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_end_time\}

The end time of the workflow execution, if available

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### error \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_error\}

Why the execution stopped, when the API can tell. Today only WF_1116: Billing's spend check terminated its latest run before any worker ran it.

##### ExecutionError \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_error_executionerror\}

Why the execution stopped, when the API can tell. Today only WF_1116: Billing's spend check terminated its latest run before any worker ran it.

###### code \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_error_executionerror_code\}

The error code, such as WF_1116

###### detail \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_error_executionerror_detail\}

What stopped the execution, and what to do about it

###### execution_id \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_execution_id\}

The ID of the workflow execution

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### otel_trace_data \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data\}

Trace response in OpenTelemetry format.

This is the unified trace format used across all trace providers (Tempo, ClickHouse, etc.).
Regardless of the underlying backend, all trace data is normalized to this Tempo-compatible
OpenTelemetry format to ensure consistency in the API response structure.

##### TempoGetTraceResponse \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse\}

Trace response in OpenTelemetry format.

This is the unified trace format used across all trace providers (Tempo, ClickHouse, etc.).
Regardless of the underlying backend, all trace data is normalized to this Tempo-compatible
OpenTelemetry format to ensure consistency in the API response structure.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### batches \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches\}

The batches of the trace

##### TempoTraceBatch \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### resource \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_resource\}

##### TempoTraceResource \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_resource_tempotraceresource\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### attributes \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_resource_tempotraceresource_attributes\}

The attributes of the resource

##### TempoTraceAttribute \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_resource_tempotraceresource_attributes_tempotraceattribute\}

###### key \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_resource_tempotraceresource_attributes_tempotraceattribute_key\}

The key of the attribute

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### value \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_resource_tempotraceresource_attributes_tempotraceattribute_value\}

The value of the attribute

##### TempoTraceAttributeStringValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_resource_tempotraceresource_attributes_tempotraceattribute_value_tempotraceattributestringvalue\}

###### stringValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_resource_tempotraceresource_attributes_tempotraceattribute_value_tempotraceattributestringvalue_stringvalue\}

The string value of the attribute

##### TempoTraceAttributeIntValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_resource_tempotraceresource_attributes_tempotraceattribute_value_tempotraceattributeintvalue\}

###### intValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_resource_tempotraceresource_attributes_tempotraceattribute_value_tempotraceattributeintvalue_intvalue\}

The integer value of the attribute

##### TempoTraceAttributeDoubleValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_resource_tempotraceresource_attributes_tempotraceattribute_value_tempotraceattributedoublevalue\}

###### doubleValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_resource_tempotraceresource_attributes_tempotraceattribute_value_tempotraceattributedoublevalue_doublevalue\}

The floating point value of the attribute

##### TempoTraceAttributeBoolValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_resource_tempotraceresource_attributes_tempotraceattribute_value_tempotraceattributeboolvalue\}

###### boolValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_resource_tempotraceresource_attributes_tempotraceattribute_value_tempotraceattributeboolvalue_boolvalue\}

The boolean value of the attribute

##### TempoTraceAttributeArrayValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_resource_tempotraceresource_attributes_tempotraceattribute_value_tempotraceattributearrayvalue\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### arrayValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_resource_tempotraceresource_attributes_tempotraceattribute_value_tempotraceattributearrayvalue_arrayvalue\}

##### TempoTraceAttributeArrayContainer \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_resource_tempotraceresource_attributes_tempotraceattribute_value_tempotraceattributearrayvalue_arrayvalue_tempotraceattributearraycontainer\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### values \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_resource_tempotraceresource_attributes_tempotraceattribute_value_tempotraceattributearrayvalue_arrayvalue_tempotraceattributearraycontainer_values\}

The values of the array

##### TempoTraceAttributeArrayElement \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_resource_tempotraceresource_attributes_tempotraceattribute_value_tempotraceattributearrayvalue_arrayvalue_tempotraceattributearraycontainer_values_tempotraceattributearrayelement\}

###### boolValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_resource_tempotraceresource_attributes_tempotraceattribute_value_tempotraceattributearrayvalue_arrayvalue_tempotraceattributearraycontainer_values_tempotraceattributearrayelement_boolvalue\}

A boolean element in the array

###### doubleValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_resource_tempotraceresource_attributes_tempotraceattribute_value_tempotraceattributearrayvalue_arrayvalue_tempotraceattributearraycontainer_values_tempotraceattributearrayelement_doublevalue\}

A floating point element in the array

###### intValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_resource_tempotraceresource_attributes_tempotraceattribute_value_tempotraceattributearrayvalue_arrayvalue_tempotraceattributearraycontainer_values_tempotraceattributearrayelement_intvalue\}

An integer element in the array

###### stringValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_resource_tempotraceresource_attributes_tempotraceattribute_value_tempotraceattributearrayvalue_arrayvalue_tempotraceattributearraycontainer_values_tempotraceattributearrayelement_stringvalue\}

A string element in the array

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### scopeSpans \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans\}

The spans of the scope

##### TempoTraceScopeSpan \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### scope \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_scope\}

##### TempoTraceScope \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_scope_tempotracescope\}

###### name \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_scope_tempotracescope_name\}

The name of the span

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### spans \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans\}

The spans of the scope

##### TempoTraceSpan \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### attributes \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_attributes\}

The attributes of the resource

##### TempoTraceAttribute \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_attributes_tempotraceattribute\}

###### key \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_attributes_tempotraceattribute_key\}

The key of the attribute

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### value \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_attributes_tempotraceattribute_value\}

The value of the attribute

##### TempoTraceAttributeStringValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_attributes_tempotraceattribute_value_tempotraceattributestringvalue\}

###### stringValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_attributes_tempotraceattribute_value_tempotraceattributestringvalue_stringvalue\}

The string value of the attribute

##### TempoTraceAttributeIntValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_attributes_tempotraceattribute_value_tempotraceattributeintvalue\}

###### intValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_attributes_tempotraceattribute_value_tempotraceattributeintvalue_intvalue\}

The integer value of the attribute

##### TempoTraceAttributeDoubleValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_attributes_tempotraceattribute_value_tempotraceattributedoublevalue\}

###### doubleValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_attributes_tempotraceattribute_value_tempotraceattributedoublevalue_doublevalue\}

The floating point value of the attribute

##### TempoTraceAttributeBoolValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_attributes_tempotraceattribute_value_tempotraceattributeboolvalue\}

###### boolValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_attributes_tempotraceattribute_value_tempotraceattributeboolvalue_boolvalue\}

The boolean value of the attribute

##### TempoTraceAttributeArrayValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_attributes_tempotraceattribute_value_tempotraceattributearrayvalue\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### arrayValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_attributes_tempotraceattribute_value_tempotraceattributearrayvalue_arrayvalue\}

##### TempoTraceAttributeArrayContainer \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_attributes_tempotraceattribute_value_tempotraceattributearrayvalue_arrayvalue_tempotraceattributearraycontainer\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### values \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_attributes_tempotraceattribute_value_tempotraceattributearrayvalue_arrayvalue_tempotraceattributearraycontainer_values\}

The values of the array

##### TempoTraceAttributeArrayElement \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_attributes_tempotraceattribute_value_tempotraceattributearrayvalue_arrayvalue_tempotraceattributearraycontainer_values_tempotraceattributearrayelement\}

###### boolValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_attributes_tempotraceattribute_value_tempotraceattributearrayvalue_arrayvalue_tempotraceattributearraycontainer_values_tempotraceattributearrayelement_boolvalue\}

A boolean element in the array

###### doubleValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_attributes_tempotraceattribute_value_tempotraceattributearrayvalue_arrayvalue_tempotraceattributearraycontainer_values_tempotraceattributearrayelement_doublevalue\}

A floating point element in the array

###### intValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_attributes_tempotraceattribute_value_tempotraceattributearrayvalue_arrayvalue_tempotraceattributearraycontainer_values_tempotraceattributearrayelement_intvalue\}

An integer element in the array

###### stringValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_attributes_tempotraceattribute_value_tempotraceattributearrayvalue_arrayvalue_tempotraceattributearraycontainer_values_tempotraceattributearrayelement_stringvalue\}

A string element in the array

###### endTimeUnixNano \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_endtimeunixnano\}

The end time of the scope in Unix nano

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### events \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_events\}

The events of the scope

##### TempoTraceEvent \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_events_tempotraceevent\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### attributes \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_events_tempotraceevent_attributes\}

The attributes of the resource

##### TempoTraceAttribute \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_events_tempotraceevent_attributes_tempotraceattribute\}

###### key \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_events_tempotraceevent_attributes_tempotraceattribute_key\}

The key of the attribute

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### value \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_events_tempotraceevent_attributes_tempotraceattribute_value\}

The value of the attribute

##### TempoTraceAttributeStringValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_events_tempotraceevent_attributes_tempotraceattribute_value_tempotraceattributestringvalue\}

###### stringValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_events_tempotraceevent_attributes_tempotraceattribute_value_tempotraceattributestringvalue_stringvalue\}

The string value of the attribute

##### TempoTraceAttributeIntValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_events_tempotraceevent_attributes_tempotraceattribute_value_tempotraceattributeintvalue\}

###### intValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_events_tempotraceevent_attributes_tempotraceattribute_value_tempotraceattributeintvalue_intvalue\}

The integer value of the attribute

##### TempoTraceAttributeDoubleValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_events_tempotraceevent_attributes_tempotraceattribute_value_tempotraceattributedoublevalue\}

###### doubleValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_events_tempotraceevent_attributes_tempotraceattribute_value_tempotraceattributedoublevalue_doublevalue\}

The floating point value of the attribute

##### TempoTraceAttributeBoolValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_events_tempotraceevent_attributes_tempotraceattribute_value_tempotraceattributeboolvalue\}

###### boolValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_events_tempotraceevent_attributes_tempotraceattribute_value_tempotraceattributeboolvalue_boolvalue\}

The boolean value of the attribute

##### TempoTraceAttributeArrayValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_events_tempotraceevent_attributes_tempotraceattribute_value_tempotraceattributearrayvalue\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### arrayValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_events_tempotraceevent_attributes_tempotraceattribute_value_tempotraceattributearrayvalue_arrayvalue\}

##### TempoTraceAttributeArrayContainer \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_events_tempotraceevent_attributes_tempotraceattribute_value_tempotraceattributearrayvalue_arrayvalue_tempotraceattributearraycontainer\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### values \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_events_tempotraceevent_attributes_tempotraceattribute_value_tempotraceattributearrayvalue_arrayvalue_tempotraceattributearraycontainer_values\}

The values of the array

##### TempoTraceAttributeArrayElement \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_events_tempotraceevent_attributes_tempotraceattribute_value_tempotraceattributearrayvalue_arrayvalue_tempotraceattributearraycontainer_values_tempotraceattributearrayelement\}

###### boolValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_events_tempotraceevent_attributes_tempotraceattribute_value_tempotraceattributearrayvalue_arrayvalue_tempotraceattributearraycontainer_values_tempotraceattributearrayelement_boolvalue\}

A boolean element in the array

###### doubleValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_events_tempotraceevent_attributes_tempotraceattribute_value_tempotraceattributearrayvalue_arrayvalue_tempotraceattributearraycontainer_values_tempotraceattributearrayelement_doublevalue\}

A floating point element in the array

###### intValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_events_tempotraceevent_attributes_tempotraceattribute_value_tempotraceattributearrayvalue_arrayvalue_tempotraceattributearraycontainer_values_tempotraceattributearrayelement_intvalue\}

An integer element in the array

###### stringValue \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_events_tempotraceevent_attributes_tempotraceattribute_value_tempotraceattributearrayvalue_arrayvalue_tempotraceattributearraycontainer_values_tempotraceattributearrayelement_stringvalue\}

A string element in the array

###### name \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_events_tempotraceevent_name\}

The name of the event

###### timeUnixNano \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_events_tempotraceevent_timeunixnano\}

The time of the event in Unix nano

###### kind \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_kind\}

###### name \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_name\}

The name of the scope

###### parentSpanId \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_parentspanid\}

The parent span ID of the scope

###### spanId \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_spanid\}

The span ID of the scope

###### startTimeUnixNano \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_starttimeunixnano\}

The start time of the scope in Unix nano

###### traceId \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse_batches_tempotracebatch_scopespans_tempotracescopespan_spans_tempotracespan_traceid\}

The trace ID of the scope

###### otel_trace_id \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_id\}

The ID of the trace

###### parent_execution_id \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_parent_execution_id\}

The parent execution ID of the workflow execution

###### result \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_result\}

The result of the workflow execution, if available

###### root_execution_id \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_root_execution_id\}

The root execution ID of the workflow execution

###### run_id \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_run_id\}

The unique run identifier (database UUID)

###### search_keys \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_search_keys\}

The execution's search keys (metadata), if requested via include_search_keys.

###### start_time \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_start_time\}

The start time of the workflow execution

###### status \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_status\}

The status of the workflow execution

###### total_duration_ms \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_total_duration_ms\}

The total duration of the trace in milliseconds

###### user_id \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_user_id\}

The ID of the user who triggered the execution

###### workflow_id \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_workflow_id\}

The ID of the workflow

###### workflow_name \{#operation-get_workflow_execution_trace_otel_responses_200_application-json_workflow_name\}

The name of the workflow

### <b>GET</b> /v1/workflows/executions/\{execution\_id\}/trace/summary \{#operation-get_workflow_execution_trace_summary\}

_Get Workflow Execution Trace Summary_

Get Workflow Execution Trace Summary

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.executions.getWorkflowExecutionTraceSummary({
    executionId: "<id>",
  });

  console.log(result);
}

run();

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.workflows.executions.get_workflow_execution_trace_summary(execution_id="<id>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/trace/summary \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_workflow_execution_trace_summary_parameters\}

###### execution_id \{#operation-get_workflow_execution_trace_summary_parameters_execution_id\}

#### Responses Examples \{#operation-get_workflow_execution_trace_summary_responses-examples\}

200

```json
{
  "end_time": null,
  "execution_id": "ipsum eiusmod",
  "result": null,
  "root_execution_id": "consequat do",
  "start_time": "2025-10-07T20:56:01.974Z",
  "status": "RUNNING",
  "workflow_name": "reprehenderit ut dolore"
}
```

#### Responses \{#operation-get_workflow_execution_trace_summary_responses\}

200

Successful Response

###### deployment_name \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_deployment_name\}

The name of the deployment that ran this execution

###### end_time \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_end_time\}

The end time of the workflow execution, if available

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### error \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_error\}

Why the execution stopped, when the API can tell. Today only WF_1116: Billing's spend check terminated its latest run before any worker ran it.

##### ExecutionError \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_error_executionerror\}

Why the execution stopped, when the API can tell. Today only WF_1116: Billing's spend check terminated its latest run before any worker ran it.

###### code \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_error_executionerror_code\}

The error code, such as WF_1116

###### detail \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_error_executionerror_detail\}

What stopped the execution, and what to do about it

###### execution_id \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_execution_id\}

The ID of the workflow execution

###### parent_execution_id \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_parent_execution_id\}

The parent execution ID of the workflow execution

###### result \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_result\}

The result of the workflow execution, if available

###### root_execution_id \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_root_execution_id\}

The root execution ID of the workflow execution

###### run_id \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_run_id\}

The unique run identifier (database UUID)

###### search_keys \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_search_keys\}

The execution's search keys (metadata), if requested via include_search_keys.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### span_tree \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_span_tree\}

The root span of the trace

##### WorkflowExecutionTraceSummarySpan \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_span_tree_workflowexecutiontracesummaryspan\}

The root span of the trace

###### attributes \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_span_tree_workflowexecutiontracesummaryspan_attributes\}

The attributes of the span

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### children \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_span_tree_workflowexecutiontracesummaryspan_children\}

The child spans of the span

###### end_time_unix_nano \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_span_tree_workflowexecutiontracesummaryspan_end_time_unix_nano\}

The end time of the span in nanoseconds since the Unix epoch

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### events \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_span_tree_workflowexecutiontracesummaryspan_events\}

The events of the span

##### WorkflowExecutionTraceEvent \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_span_tree_workflowexecutiontracesummaryspan_events_workflowexecutiontraceevent\}

###### attributes \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_span_tree_workflowexecutiontracesummaryspan_events_workflowexecutiontraceevent_attributes\}

The attributes of the span

###### id \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_span_tree_workflowexecutiontracesummaryspan_events_workflowexecutiontraceevent_id\}

The ID of the event

###### internal \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_span_tree_workflowexecutiontracesummaryspan_events_workflowexecutiontraceevent_internal\}

Whether the event is internal

_Default Value:_ `false`

###### name \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_span_tree_workflowexecutiontracesummaryspan_events_workflowexecutiontraceevent_name\}

Name of the event

###### timestamp_unix_nano \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_span_tree_workflowexecutiontracesummaryspan_events_workflowexecutiontraceevent_timestamp_unix_nano\}

The timestamp of the event in nanoseconds since the Unix epoch

###### type \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_span_tree_workflowexecutiontracesummaryspan_events_workflowexecutiontraceevent_type\}

###### name \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_span_tree_workflowexecutiontracesummaryspan_name\}

The name of the span

###### span_id \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_span_tree_workflowexecutiontracesummaryspan_span_id\}

The ID of the span

###### start_time_unix_nano \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_span_tree_workflowexecutiontracesummaryspan_start_time_unix_nano\}

The start time of the span in nanoseconds since the Unix epoch

###### start_time \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_start_time\}

The start time of the workflow execution

###### status \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_status\}

The status of the workflow execution

###### total_duration_ms \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_total_duration_ms\}

The total duration of the trace in milliseconds

###### user_id \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_user_id\}

The ID of the user who triggered the execution

###### workflow_id \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_workflow_id\}

The ID of the workflow

###### workflow_name \{#operation-get_workflow_execution_trace_summary_responses_200_application-json_workflow_name\}

The name of the workflow

### <b>GET</b> /v1/workflows/executions/\{execution\_id\}/trace/events \{#operation-get_workflow_execution_trace_events\}

_Get Workflow Execution Trace Events_

Get Workflow Execution Trace Events

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.executions.getWorkflowExecutionTraceEvents({
    executionId: "<id>",
  });

  console.log(result);
}

run();

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.workflows.executions.get_workflow_execution_trace_events(execution_id="<id>", merge_same_id_events=False, include_internal_events=False)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/trace/events \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_workflow_execution_trace_events_parameters\}

###### execution_id \{#operation-get_workflow_execution_trace_events_parameters_execution_id\}

###### merge_same_id_events \{#operation-get_workflow_execution_trace_events_parameters_merge_same_id_events\}

###### include_internal_events \{#operation-get_workflow_execution_trace_events_parameters_include_internal_events\}

#### Responses Examples \{#operation-get_workflow_execution_trace_events_responses-examples\}

200

```json
{
  "end_time": null,
  "execution_id": "ipsum eiusmod",
  "result": null,
  "root_execution_id": "consequat do",
  "start_time": "2025-10-07T20:56:01.974Z",
  "status": "RUNNING",
  "workflow_name": "reprehenderit ut dolore"
}
```

#### Responses \{#operation-get_workflow_execution_trace_events_responses\}

200

Successful Response

###### deployment_name \{#operation-get_workflow_execution_trace_events_responses_200_application-json_deployment_name\}

The name of the deployment that ran this execution

###### end_time \{#operation-get_workflow_execution_trace_events_responses_200_application-json_end_time\}

The end time of the workflow execution, if available

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### error \{#operation-get_workflow_execution_trace_events_responses_200_application-json_error\}

Why the execution stopped, when the API can tell. Today only WF_1116: Billing's spend check terminated its latest run before any worker ran it.

##### ExecutionError \{#operation-get_workflow_execution_trace_events_responses_200_application-json_error_executionerror\}

Why the execution stopped, when the API can tell. Today only WF_1116: Billing's spend check terminated its latest run before any worker ran it.

###### code \{#operation-get_workflow_execution_trace_events_responses_200_application-json_error_executionerror_code\}

The error code, such as WF_1116

###### detail \{#operation-get_workflow_execution_trace_events_responses_200_application-json_error_executionerror_detail\}

What stopped the execution, and what to do about it

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### events \{#operation-get_workflow_execution_trace_events_responses_200_application-json_events\}

The events of the workflow execution

##### WorkflowExecutionTraceEvent \{#operation-get_workflow_execution_trace_events_responses_200_application-json_events_workflowexecutiontraceevent\}

###### attributes \{#operation-get_workflow_execution_trace_events_responses_200_application-json_events_workflowexecutiontraceevent_attributes\}

The attributes of the span

###### id \{#operation-get_workflow_execution_trace_events_responses_200_application-json_events_workflowexecutiontraceevent_id\}

The ID of the event

###### internal \{#operation-get_workflow_execution_trace_events_responses_200_application-json_events_workflowexecutiontraceevent_internal\}

Whether the event is internal

_Default Value:_ `false`

###### name \{#operation-get_workflow_execution_trace_events_responses_200_application-json_events_workflowexecutiontraceevent_name\}

Name of the event

###### timestamp_unix_nano \{#operation-get_workflow_execution_trace_events_responses_200_application-json_events_workflowexecutiontraceevent_timestamp_unix_nano\}

The timestamp of the event in nanoseconds since the Unix epoch

###### type \{#operation-get_workflow_execution_trace_events_responses_200_application-json_events_workflowexecutiontraceevent_type\}

##### WorkflowExecutionProgressTraceEvent \{#operation-get_workflow_execution_trace_events_responses_200_application-json_events_workflowexecutionprogresstraceevent\}

###### attributes \{#operation-get_workflow_execution_trace_events_responses_200_application-json_events_workflowexecutionprogresstraceevent_attributes\}

The attributes of the span

###### end_time_unix_ms \{#operation-get_workflow_execution_trace_events_responses_200_application-json_events_workflowexecutionprogresstraceevent_end_time_unix_ms\}

The end time of the event in milliseconds since the Unix epoch

###### error \{#operation-get_workflow_execution_trace_events_responses_200_application-json_events_workflowexecutionprogresstraceevent_error\}

The error message, if any

###### id \{#operation-get_workflow_execution_trace_events_responses_200_application-json_events_workflowexecutionprogresstraceevent_id\}

The ID of the event

###### internal \{#operation-get_workflow_execution_trace_events_responses_200_application-json_events_workflowexecutionprogresstraceevent_internal\}

Whether the event is internal

_Default Value:_ `false`

###### name \{#operation-get_workflow_execution_trace_events_responses_200_application-json_events_workflowexecutionprogresstraceevent_name\}

Name of the event

###### start_time_unix_ms \{#operation-get_workflow_execution_trace_events_responses_200_application-json_events_workflowexecutionprogresstraceevent_start_time_unix_ms\}

The start time of the event in milliseconds since the Unix epoch

###### status \{#operation-get_workflow_execution_trace_events_responses_200_application-json_events_workflowexecutionprogresstraceevent_status\}

###### timestamp_unix_nano \{#operation-get_workflow_execution_trace_events_responses_200_application-json_events_workflowexecutionprogresstraceevent_timestamp_unix_nano\}

The timestamp of the event in nanoseconds since the Unix epoch

###### type \{#operation-get_workflow_execution_trace_events_responses_200_application-json_events_workflowexecutionprogresstraceevent_type\}

###### execution_id \{#operation-get_workflow_execution_trace_events_responses_200_application-json_execution_id\}

The ID of the workflow execution

###### parent_execution_id \{#operation-get_workflow_execution_trace_events_responses_200_application-json_parent_execution_id\}

The parent execution ID of the workflow execution

###### result \{#operation-get_workflow_execution_trace_events_responses_200_application-json_result\}

The result of the workflow execution, if available

###### root_execution_id \{#operation-get_workflow_execution_trace_events_responses_200_application-json_root_execution_id\}

The root execution ID of the workflow execution

###### run_id \{#operation-get_workflow_execution_trace_events_responses_200_application-json_run_id\}

The unique run identifier (database UUID)

###### search_keys \{#operation-get_workflow_execution_trace_events_responses_200_application-json_search_keys\}

The execution's search keys (metadata), if requested via include_search_keys.

###### start_time \{#operation-get_workflow_execution_trace_events_responses_200_application-json_start_time\}

The start time of the workflow execution

###### status \{#operation-get_workflow_execution_trace_events_responses_200_application-json_status\}

The status of the workflow execution

###### total_duration_ms \{#operation-get_workflow_execution_trace_events_responses_200_application-json_total_duration_ms\}

The total duration of the trace in milliseconds

###### user_id \{#operation-get_workflow_execution_trace_events_responses_200_application-json_user_id\}

The ID of the user who triggered the execution

###### workflow_id \{#operation-get_workflow_execution_trace_events_responses_200_application-json_workflow_id\}

The ID of the workflow

###### workflow_name \{#operation-get_workflow_execution_trace_events_responses_200_application-json_workflow_name\}

The name of the workflow

### <b>GET</b> /v1/workflows/executions/\{execution\_id\}/stream \{#operation-stream_v1_workflows_executions_execution_id_stream_get\}

_Stream_

Stream

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.executions.stream({
    executionId: "<id>",
  });

  for await (const event of result) {
    console.log(event);
  }
}

run();

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.workflows.executions.stream(execution_id="<id>")

    with res as event_stream:
        for event in event_stream:
            # handle event
            print(event, flush=True)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/stream \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-stream_v1_workflows_executions_execution_id_stream_get_parameters\}

###### execution_id \{#operation-stream_v1_workflows_executions_execution_id_stream_get_parameters_execution_id\}

###### event_source \{#operation-stream_v1_workflows_executions_execution_id_stream_get_parameters_event_source\}

###### last_event_id \{#operation-stream_v1_workflows_executions_execution_id_stream_get_parameters_last_event_id\}

#### Responses Examples \{#operation-stream_v1_workflows_executions_execution_id_stream_get_responses-examples\}

200

```json
null
```

#### Server-Side Events \{#operation-stream_v1_workflows_executions_execution_id_stream_get_responses\}

200

<FrontMatterDisplayType
/>

Stream of Server-Sent Events (SSE)

##### ResponseBody \{#operation-stream_v1_workflows_executions_execution_id_stream_get_responses_200_text-event-stream_responsebody\}

Stream of Server-Sent Events (SSE)

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-stream_v1_workflows_executions_execution_id_stream_get_responses_200_text-event-stream_responsebody_data\}

##### StreamEventSsePayload \{#operation-stream_v1_workflows_executions_execution_id_stream_get_responses_200_text-event-stream_responsebody_data_streameventssepayload\}

###### broker_sequence \{#operation-stream_v1_workflows_executions_execution_id_stream_get_responses_200_text-event-stream_responsebody_data_streameventssepayload_broker_sequence\}

###### metadata \{#operation-stream_v1_workflows_executions_execution_id_stream_get_responses_200_text-event-stream_responsebody_data_streameventssepayload_metadata\}

###### stream \{#operation-stream_v1_workflows_executions_execution_id_stream_get_responses_200_text-event-stream_responsebody_data_streameventssepayload_stream\}

###### timestamp \{#operation-stream_v1_workflows_executions_execution_id_stream_get_responses_200_text-event-stream_responsebody_data_streameventssepayload_timestamp\}

###### timestamp_unix_nano \{#operation-stream_v1_workflows_executions_execution_id_stream_get_responses_200_text-event-stream_responsebody_data_streameventssepayload_timestamp_unix_nano\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### workflow_context \{#operation-stream_v1_workflows_executions_execution_id_stream_get_responses_200_text-event-stream_responsebody_data_streameventssepayload_workflow_context\}

##### StreamEventWorkflowContext \{#operation-stream_v1_workflows_executions_execution_id_stream_get_responses_200_text-event-stream_responsebody_data_streameventssepayload_workflow_context_streameventworkflowcontext\}

###### namespace \{#operation-stream_v1_workflows_executions_execution_id_stream_get_responses_200_text-event-stream_responsebody_data_streameventssepayload_workflow_context_streameventworkflowcontext_namespace\}

###### parent_workflow_exec_id \{#operation-stream_v1_workflows_executions_execution_id_stream_get_responses_200_text-event-stream_responsebody_data_streameventssepayload_workflow_context_streameventworkflowcontext_parent_workflow_exec_id\}

###### root_workflow_exec_id \{#operation-stream_v1_workflows_executions_execution_id_stream_get_responses_200_text-event-stream_responsebody_data_streameventssepayload_workflow_context_streameventworkflowcontext_root_workflow_exec_id\}

###### workflow_exec_id \{#operation-stream_v1_workflows_executions_execution_id_stream_get_responses_200_text-event-stream_responsebody_data_streameventssepayload_workflow_context_streameventworkflowcontext_workflow_exec_id\}

###### workflow_name \{#operation-stream_v1_workflows_executions_execution_id_stream_get_responses_200_text-event-stream_responsebody_data_streameventssepayload_workflow_context_streameventworkflowcontext_workflow_name\}

##### StreamEventSseErrorData \{#operation-stream_v1_workflows_executions_execution_id_stream_get_responses_200_text-event-stream_responsebody_data_streameventsseerrordata\}

###### error \{#operation-stream_v1_workflows_executions_execution_id_stream_get_responses_200_text-event-stream_responsebody_data_streameventsseerrordata_error\}

###### reason \{#operation-stream_v1_workflows_executions_execution_id_stream_get_responses_200_text-event-stream_responsebody_data_streameventsseerrordata_reason\}

###### event \{#operation-stream_v1_workflows_executions_execution_id_stream_get_responses_200_text-event-stream_responsebody_event\}

###### id \{#operation-stream_v1_workflows_executions_execution_id_stream_get_responses_200_text-event-stream_responsebody_id\}

###### retry \{#operation-stream_v1_workflows_executions_execution_id_stream_get_responses_200_text-event-stream_responsebody_retry\}

### <b>GET</b> /v1/workflows/executions/\{execution\_id\}/logs \{#operation-get_workflow_execution_logs\}

_Get Workflow Execution Logs_

Retrieve logs for a workflow execution.

Use `after`/`before`/`order` on the first request to set the time range and sort order; for
the next pages pass the `cursor` from the previous response (it remembers the range and order).

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.executions.getWorkflowExecutionLogs({
    executionId: "<id>",
  });

  console.log(result);
}

run();

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.workflows.executions.get_workflow_execution_logs(execution_id="<id>", order="asc", limit=50)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/logs \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_workflow_execution_logs_parameters\}

###### execution_id \{#operation-get_workflow_execution_logs_parameters_execution_id\}

###### run_id \{#operation-get_workflow_execution_logs_parameters_run_id\}

Filter logs by workflow run ID

###### activity_id \{#operation-get_workflow_execution_logs_parameters_activity_id\}

Filter logs by activity ID

###### after \{#operation-get_workflow_execution_logs_parameters_after\}

Only return logs at or after this timestamp

###### before \{#operation-get_workflow_execution_logs_parameters_before\}

Only return logs before this timestamp

###### order \{#operation-get_workflow_execution_logs_parameters_order\}

First-page sort order: 'asc' (oldest first) or 'desc'. Ignored when `cursor` is set.

###### cursor \{#operation-get_workflow_execution_logs_parameters_cursor\}

Pagination cursor from a previous response's `next_cursor`; carries the window and order

###### limit \{#operation-get_workflow_execution_logs_parameters_limit\}

Maximum number of logs to return

#### Responses Examples \{#operation-get_workflow_execution_logs_responses-examples\}

200

```json
{
  "results": [
    {
      "body": "ipsum eiusmod",
      "log_attributes": [
        "consequat do"
      ],
      "severity_text": "reprehenderit ut dolore",
      "span_id": "occaecat dolor sit",
      "timestamp": "2025-10-07T20:56:01.974Z",
      "trace_id": "nostrud"
    }
  ]
}
```

#### Responses \{#operation-get_workflow_execution_logs_responses\}

200

Successful Response

###### next_cursor \{#operation-get_workflow_execution_logs_responses_200_application-json_next_cursor\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### results \{#operation-get_workflow_execution_logs_responses_200_application-json_results\}

##### ExecutionLogRecord \{#operation-get_workflow_execution_logs_responses_200_application-json_results_executionlogrecord\}

###### body \{#operation-get_workflow_execution_logs_responses_200_application-json_results_executionlogrecord_body\}

###### log_attributes \{#operation-get_workflow_execution_logs_responses_200_application-json_results_executionlogrecord_log_attributes\}

###### severity_text \{#operation-get_workflow_execution_logs_responses_200_application-json_results_executionlogrecord_severity_text\}

###### span_id \{#operation-get_workflow_execution_logs_responses_200_application-json_results_executionlogrecord_span_id\}

###### timestamp \{#operation-get_workflow_execution_logs_responses_200_application-json_results_executionlogrecord_timestamp\}

###### trace_id \{#operation-get_workflow_execution_logs_responses_200_application-json_results_executionlogrecord_trace_id\}

### <b>GET</b> /v1/workflows/executions/\{execution\_id\}/logs/stream \{#operation-stream_workflow_execution_logs\}

_Stream Workflow Execution Logs_

Stream logs for a workflow execution via SSE.

Resume cursor comes from the `Last-Event-ID` header or `last_event_id` query param (header wins)
and takes precedence over `after`; omit all to tail from the execution start.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.executions.streamWorkflowExecutionLogs({
    executionId: "<id>",
  });

  for await (const event of result) {
    console.log(event);
  }
}

run();

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.workflows.executions.stream_workflow_execution_logs(execution_id="<id>")

    with res as event_stream:
        for event in event_stream:
            # handle event
            print(event, flush=True)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/logs/stream \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-stream_workflow_execution_logs_parameters\}

###### execution_id \{#operation-stream_workflow_execution_logs_parameters_execution_id\}

###### run_id \{#operation-stream_workflow_execution_logs_parameters_run_id\}

Filter logs by workflow run ID

###### activity_id \{#operation-stream_workflow_execution_logs_parameters_activity_id\}

Filter logs by activity ID

###### after \{#operation-stream_workflow_execution_logs_parameters_after\}

Start a fresh stream at this timestamp (ignored when resuming via last_event_id)

###### last_event_id \{#operation-stream_workflow_execution_logs_parameters_last_event_id\}

Resume from this cursor (a prior response's SSE id)

###### Last-Event-ID \{#operation-stream_workflow_execution_logs_parameters_last-event-id\}

Resume from this cursor (a prior response's SSE id). Takes precedence over the query parameter.

#### Responses Examples \{#operation-stream_workflow_execution_logs_responses-examples\}

200

```json
null
```

#### Server-Side Events \{#operation-stream_workflow_execution_logs_responses\}

200

<FrontMatterDisplayType
/>

Stream of Server-Sent Events (SSE): `log` events carry an ExecutionLogRecord; `error` events carry a StreamError payload.

##### ResponseBody \{#operation-stream_workflow_execution_logs_responses_200_text-event-stream_responsebody\}

Stream of Server-Sent Events (SSE): `log` events carry an ExecutionLogRecord; `error` events carry a StreamError payload.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-stream_workflow_execution_logs_responses_200_text-event-stream_responsebody_data\}

##### ExecutionLogRecord \{#operation-stream_workflow_execution_logs_responses_200_text-event-stream_responsebody_data_executionlogrecord\}

###### body \{#operation-stream_workflow_execution_logs_responses_200_text-event-stream_responsebody_data_executionlogrecord_body\}

###### log_attributes \{#operation-stream_workflow_execution_logs_responses_200_text-event-stream_responsebody_data_executionlogrecord_log_attributes\}

###### severity_text \{#operation-stream_workflow_execution_logs_responses_200_text-event-stream_responsebody_data_executionlogrecord_severity_text\}

###### span_id \{#operation-stream_workflow_execution_logs_responses_200_text-event-stream_responsebody_data_executionlogrecord_span_id\}

###### timestamp \{#operation-stream_workflow_execution_logs_responses_200_text-event-stream_responsebody_data_executionlogrecord_timestamp\}

###### trace_id \{#operation-stream_workflow_execution_logs_responses_200_text-event-stream_responsebody_data_executionlogrecord_trace_id\}

##### StreamError \{#operation-stream_workflow_execution_logs_responses_200_text-event-stream_responsebody_data_streamerror\}

###### error \{#operation-stream_workflow_execution_logs_responses_200_text-event-stream_responsebody_data_streamerror_error\}

###### reason \{#operation-stream_workflow_execution_logs_responses_200_text-event-stream_responsebody_data_streamerror_reason\}

###### event \{#operation-stream_workflow_execution_logs_responses_200_text-event-stream_responsebody_event\}

###### id \{#operation-stream_workflow_execution_logs_responses_200_text-event-stream_responsebody_id\}
