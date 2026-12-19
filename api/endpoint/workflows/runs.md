# Workflows Runs

Source: /api/endpoint/workflows/runs

> Workflows API - runs.

## Workflows Runs Endpoints

Workflows API - runs.

### <b>GET</b> /v1/workflows/runs \{#operation-list_runs_v1_workflows_runs_get\}

_List Runs_

List Runs

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.runs.listRuns({});

  for await (const page of result) {
    console.log(page);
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

    res = mistral.workflows.runs.list_runs(order="desc", include_internal=True, page_size=50)

    while res is not None:
        # Handle items

        res = res.next()

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/runs \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-list_runs_v1_workflows_runs_get_parameters\}

###### workflow_identifier \{#operation-list_runs_v1_workflows_runs_get_parameters_workflow_identifier\}

Filter by workflow name or id

###### root_execution_id \{#operation-list_runs_v1_workflows_runs_get_parameters_root_execution_id\}

Filter by root execution id; returns the whole execution tree (the root and all its descendant sub-workflows).

###### search \{#operation-list_runs_v1_workflows_runs_get_parameters_search\}

Search by workflow name, display name, or ID

###### status \{#operation-list_runs_v1_workflows_runs_get_parameters_status\}

Filter by workflow status

###### deployment_name \{#operation-list_runs_v1_workflows_runs_get_parameters_deployment_name\}

Filter by deployment name

###### sort_by \{#operation-list_runs_v1_workflows_runs_get_parameters_sort_by\}

Field to sort by

###### order \{#operation-list_runs_v1_workflows_runs_get_parameters_order\}

Sort direction

###### start_time_after \{#operation-list_runs_v1_workflows_runs_get_parameters_start_time_after\}

Include runs with start_time >= value

###### start_time_before \{#operation-list_runs_v1_workflows_runs_get_parameters_start_time_before\}

Include runs with start_time &lt;= value

###### end_time_after \{#operation-list_runs_v1_workflows_runs_get_parameters_end_time_after\}

Include runs with end_time >= value. Running executions (no end_time) are excluded; use the status filter to include them.

###### end_time_before \{#operation-list_runs_v1_workflows_runs_get_parameters_end_time_before\}

Include runs with end_time &lt;= value. Running executions (no end_time) are excluded; use the status filter to include them.

###### user_id \{#operation-list_runs_v1_workflows_runs_get_parameters_user_id\}

Filter by user id. Use 'current' to filter by the authenticated user

###### workflow_tags \{#operation-list_runs_v1_workflows_runs_get_parameters_workflow_tags\}

Filter to runs of workflows tagged with all listed tags (AND).

###### exclude_workflow_tags \{#operation-list_runs_v1_workflows_runs_get_parameters_exclude_workflow_tags\}

Exclude runs of workflows tagged with any of the listed tags.

###### include_internal \{#operation-list_runs_v1_workflows_runs_get_parameters_include_internal\}

Include runs of internal/technical workflows (e.g. parallel-execution)

###### page_size \{#operation-list_runs_v1_workflows_runs_get_parameters_page_size\}

Number of items per page

###### next_page_token \{#operation-list_runs_v1_workflows_runs_get_parameters_next_page_token\}

Token for the next page of results

###### search_key \{#operation-list_runs_v1_workflows_runs_get_parameters_search_key\}

Filter executions by search key as repeated entries (max 3, AND'd together). 'key:value' matches a similar value, 'key==:value' matches the exact value, a bare 'key' matches executions that have the key set at all, and 'key==' matches executions whose value for the key is null.

#### Responses Examples \{#operation-list_runs_v1_workflows_runs_get_responses-examples\}

200

```json
{
  "executions": [
    {
      "end_time": null,
      "execution_id": "ipsum eiusmod",
      "root_execution_id": "consequat do",
      "start_time": "2025-10-07T20:56:01.974Z",
      "status": "RUNNING",
      "workflow_name": "reprehenderit ut dolore"
    }
  ]
}
```

#### Responses \{#operation-list_runs_v1_workflows_runs_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### executions \{#operation-list_runs_v1_workflows_runs_get_responses_200_application-json_executions\}

A list of workflow executions

##### WorkflowExecutionWithoutResultResponse \{#operation-list_runs_v1_workflows_runs_get_responses_200_application-json_executions_workflowexecutionwithoutresultresponse\}

###### deployment_name \{#operation-list_runs_v1_workflows_runs_get_responses_200_application-json_executions_workflowexecutionwithoutresultresponse_deployment_name\}

The name of the deployment that ran this execution

###### end_time \{#operation-list_runs_v1_workflows_runs_get_responses_200_application-json_executions_workflowexecutionwithoutresultresponse_end_time\}

The end time of the workflow execution, if available

###### execution_id \{#operation-list_runs_v1_workflows_runs_get_responses_200_application-json_executions_workflowexecutionwithoutresultresponse_execution_id\}

The ID of the workflow execution

###### parent_execution_id \{#operation-list_runs_v1_workflows_runs_get_responses_200_application-json_executions_workflowexecutionwithoutresultresponse_parent_execution_id\}

The parent execution ID of the workflow execution

###### root_execution_id \{#operation-list_runs_v1_workflows_runs_get_responses_200_application-json_executions_workflowexecutionwithoutresultresponse_root_execution_id\}

The root execution ID of the workflow execution

###### run_id \{#operation-list_runs_v1_workflows_runs_get_responses_200_application-json_executions_workflowexecutionwithoutresultresponse_run_id\}

The unique run identifier (database UUID)

###### start_time \{#operation-list_runs_v1_workflows_runs_get_responses_200_application-json_executions_workflowexecutionwithoutresultresponse_start_time\}

The start time of the workflow execution

###### status \{#operation-list_runs_v1_workflows_runs_get_responses_200_application-json_executions_workflowexecutionwithoutresultresponse_status\}

The status of the workflow execution

###### total_duration_ms \{#operation-list_runs_v1_workflows_runs_get_responses_200_application-json_executions_workflowexecutionwithoutresultresponse_total_duration_ms\}

The total duration of the trace in milliseconds

###### user_id \{#operation-list_runs_v1_workflows_runs_get_responses_200_application-json_executions_workflowexecutionwithoutresultresponse_user_id\}

The ID of the user who triggered the execution

###### workflow_id \{#operation-list_runs_v1_workflows_runs_get_responses_200_application-json_executions_workflowexecutionwithoutresultresponse_workflow_id\}

The ID of the workflow

###### workflow_name \{#operation-list_runs_v1_workflows_runs_get_responses_200_application-json_executions_workflowexecutionwithoutresultresponse_workflow_name\}

The name of the workflow

###### next_page_token \{#operation-list_runs_v1_workflows_runs_get_responses_200_application-json_next_page_token\}

Token to use for fetching the next page of results. Null if this is the last page.

### <b>GET</b> /v1/workflows/runs/\{run\_id\} \{#operation-get_run_v1_workflows_runs_run_id_get\}

_Get Run_

Get Run

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.runs.getRun({
    runId: "553b071e-3d04-46aa-aa9a-0fca61dc60fa",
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

    res = mistral.workflows.runs.get_run(run_id="553b071e-3d04-46aa-aa9a-0fca61dc60fa")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/runs/{run_id} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_run_v1_workflows_runs_run_id_get_parameters\}

###### run_id \{#operation-get_run_v1_workflows_runs_run_id_get_parameters_run_id\}

#### Responses Examples \{#operation-get_run_v1_workflows_runs_run_id_get_responses-examples\}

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

#### Responses \{#operation-get_run_v1_workflows_runs_run_id_get_responses\}

200

Successful Response

###### deployment_name \{#operation-get_run_v1_workflows_runs_run_id_get_responses_200_application-json_deployment_name\}

The name of the deployment that ran this execution

###### end_time \{#operation-get_run_v1_workflows_runs_run_id_get_responses_200_application-json_end_time\}

The end time of the workflow execution, if available

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### error \{#operation-get_run_v1_workflows_runs_run_id_get_responses_200_application-json_error\}

Why the execution stopped, when the API can tell. Today only WF_1116: Billing's spend check terminated its latest run before any worker ran it.

##### ExecutionError \{#operation-get_run_v1_workflows_runs_run_id_get_responses_200_application-json_error_executionerror\}

Why the execution stopped, when the API can tell. Today only WF_1116: Billing's spend check terminated its latest run before any worker ran it.

###### code \{#operation-get_run_v1_workflows_runs_run_id_get_responses_200_application-json_error_executionerror_code\}

The error code, such as WF_1116

###### detail \{#operation-get_run_v1_workflows_runs_run_id_get_responses_200_application-json_error_executionerror_detail\}

What stopped the execution, and what to do about it

###### execution_id \{#operation-get_run_v1_workflows_runs_run_id_get_responses_200_application-json_execution_id\}

The ID of the workflow execution

###### parent_execution_id \{#operation-get_run_v1_workflows_runs_run_id_get_responses_200_application-json_parent_execution_id\}

The parent execution ID of the workflow execution

###### result \{#operation-get_run_v1_workflows_runs_run_id_get_responses_200_application-json_result\}

The result of the workflow execution, if available

###### root_execution_id \{#operation-get_run_v1_workflows_runs_run_id_get_responses_200_application-json_root_execution_id\}

The root execution ID of the workflow execution

###### run_id \{#operation-get_run_v1_workflows_runs_run_id_get_responses_200_application-json_run_id\}

The unique run identifier (database UUID)

###### search_keys \{#operation-get_run_v1_workflows_runs_run_id_get_responses_200_application-json_search_keys\}

The execution's search keys (metadata), if requested via include_search_keys.

###### start_time \{#operation-get_run_v1_workflows_runs_run_id_get_responses_200_application-json_start_time\}

The start time of the workflow execution

###### status \{#operation-get_run_v1_workflows_runs_run_id_get_responses_200_application-json_status\}

The status of the workflow execution

###### total_duration_ms \{#operation-get_run_v1_workflows_runs_run_id_get_responses_200_application-json_total_duration_ms\}

The total duration of the trace in milliseconds

###### user_id \{#operation-get_run_v1_workflows_runs_run_id_get_responses_200_application-json_user_id\}

The ID of the user who triggered the execution

###### workflow_id \{#operation-get_run_v1_workflows_runs_run_id_get_responses_200_application-json_workflow_id\}

The ID of the workflow

###### workflow_name \{#operation-get_run_v1_workflows_runs_run_id_get_responses_200_application-json_workflow_name\}

The name of the workflow

### <b>GET</b> /v1/workflows/runs/\{run\_id\}/history \{#operation-get_run_history_v1_workflows_runs_run_id_history_get\}

_Get Run History_

Get Run History

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.runs.getRunHistory({
    runId: "f7296489-0212-4239-9e35-12fabfe8cd11",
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

    res = mistral.workflows.runs.get_run_history(run_id="f7296489-0212-4239-9e35-12fabfe8cd11", decode_payloads=True)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/runs/{run_id}/history \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_run_history_v1_workflows_runs_run_id_history_get_parameters\}

###### run_id \{#operation-get_run_history_v1_workflows_runs_run_id_history_get_parameters_run_id\}

###### decode_payloads \{#operation-get_run_history_v1_workflows_runs_run_id_history_get_parameters_decode_payloads\}

#### Responses Examples \{#operation-get_run_history_v1_workflows_runs_run_id_history_get_responses-examples\}

200

```json
null
```

#### Responses \{#operation-get_run_history_v1_workflows_runs_run_id_history_get_responses\}

200

Successful Response

### <b>GET</b> /v1/workflows/runs/\{run\_id\}/history/stream \{#operation-stream_run_history\}

_Stream Run History_

Stream Run History

cURL

```curl
curl https://api.mistral.ai/v1/workflows/runs/{run_id}/history/stream \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-stream_run_history_parameters\}

###### run_id \{#operation-stream_run_history_parameters_run_id\}

###### decode_payloads \{#operation-stream_run_history_parameters_decode_payloads\}

###### last_event_id \{#operation-stream_run_history_parameters_last_event_id\}

Resume after this Temporal event ID (exclusive) for the same run.

###### Last-Event-ID \{#operation-stream_run_history_parameters_last-event-id\}

Resume after this Temporal event ID (exclusive) for the same run. Takes precedence over the query parameter.

#### Responses Examples \{#operation-stream_run_history_responses-examples\}

200

```json
null
```

#### Server-Side Events \{#operation-stream_run_history_responses\}

200

<FrontMatterDisplayType
/>

Stream of Server-Sent Events (SSE): `history_event` events carry a single Temporal HistoryEvent JSON object matching `GET /v1/workflows/runs/\{run_id\}/history`; `done` marks clean completion of the run history; `error` events carry a StreamError payload.

##### ResponseBody \{#operation-stream_run_history_responses_200_text-event-stream_responsebody\}

Stream of Server-Sent Events (SSE): `history_event` events carry a single Temporal HistoryEvent JSON object matching `GET /v1/workflows/runs/\{run_id\}/history`; `done` marks clean completion of the run history; `error` events carry a StreamError payload.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-stream_run_history_responses_200_text-event-stream_responsebody_data\}

##### StreamError \{#operation-stream_run_history_responses_200_text-event-stream_responsebody_data_streamerror\}

###### error \{#operation-stream_run_history_responses_200_text-event-stream_responsebody_data_streamerror_error\}

###### reason \{#operation-stream_run_history_responses_200_text-event-stream_responsebody_data_streamerror_reason\}

###### event \{#operation-stream_run_history_responses_200_text-event-stream_responsebody_event\}

###### id \{#operation-stream_run_history_responses_200_text-event-stream_responsebody_id\}

###### retry \{#operation-stream_run_history_responses_200_text-event-stream_responsebody_retry\}
