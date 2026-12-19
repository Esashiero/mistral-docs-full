# Events

Source: /api/endpoint/events

> Events API.

## Events Endpoints

Events API.

### <b>GET</b> /v1/workflows/events/stream \{#operation-get_stream_events_v1_workflows_events_stream_get\}

_Get Stream Events_

Stream workflow events as Server-Sent Events (SSE).

One of `root_workflow_exec_id`, `parent_workflow_exec_id` or `workflow_exec_id` is required.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.events.getStreamEvents({});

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

    res = mistral.workflows.events.get_stream_events(scope="*", activity_name="*", activity_id="*", workflow_name="*", workflow_exec_id="*", root_workflow_exec_id="*", parent_workflow_exec_id="*", stream="*", start_seq=0)

    with res as event_stream:
        for event in event_stream:
            # handle event
            print(event, flush=True)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/events/stream \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_stream_events_v1_workflows_events_stream_get_parameters\}

###### scope \{#operation-get_stream_events_v1_workflows_events_stream_get_parameters_scope\}

###### activity_name \{#operation-get_stream_events_v1_workflows_events_stream_get_parameters_activity_name\}

###### activity_id \{#operation-get_stream_events_v1_workflows_events_stream_get_parameters_activity_id\}

###### workflow_name \{#operation-get_stream_events_v1_workflows_events_stream_get_parameters_workflow_name\}

###### workflow_exec_id \{#operation-get_stream_events_v1_workflows_events_stream_get_parameters_workflow_exec_id\}

###### root_workflow_exec_id \{#operation-get_stream_events_v1_workflows_events_stream_get_parameters_root_workflow_exec_id\}

###### parent_workflow_exec_id \{#operation-get_stream_events_v1_workflows_events_stream_get_parameters_parent_workflow_exec_id\}

###### stream \{#operation-get_stream_events_v1_workflows_events_stream_get_parameters_stream\}

###### start_seq \{#operation-get_stream_events_v1_workflows_events_stream_get_parameters_start_seq\}

###### metadata_filters \{#operation-get_stream_events_v1_workflows_events_stream_get_parameters_metadata_filters\}

###### workflow_event_types \{#operation-get_stream_events_v1_workflows_events_stream_get_parameters_workflow_event_types\}

###### last-event-id \{#operation-get_stream_events_v1_workflows_events_stream_get_parameters_last-event-id\}

#### Responses Examples \{#operation-get_stream_events_v1_workflows_events_stream_get_responses-examples\}

200

```json
null
```

#### Server-Side Events \{#operation-get_stream_events_v1_workflows_events_stream_get_responses\}

200

<FrontMatterDisplayType
/>

Stream of Server-Sent Events (SSE)

##### ResponseBody \{#operation-get_stream_events_v1_workflows_events_stream_get_responses_200_text-event-stream_responsebody\}

Stream of Server-Sent Events (SSE)

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-get_stream_events_v1_workflows_events_stream_get_responses_200_text-event-stream_responsebody_data\}

##### StreamEventSsePayload \{#operation-get_stream_events_v1_workflows_events_stream_get_responses_200_text-event-stream_responsebody_data_streameventssepayload\}

###### broker_sequence \{#operation-get_stream_events_v1_workflows_events_stream_get_responses_200_text-event-stream_responsebody_data_streameventssepayload_broker_sequence\}

###### metadata \{#operation-get_stream_events_v1_workflows_events_stream_get_responses_200_text-event-stream_responsebody_data_streameventssepayload_metadata\}

###### stream \{#operation-get_stream_events_v1_workflows_events_stream_get_responses_200_text-event-stream_responsebody_data_streameventssepayload_stream\}

###### timestamp \{#operation-get_stream_events_v1_workflows_events_stream_get_responses_200_text-event-stream_responsebody_data_streameventssepayload_timestamp\}

###### timestamp_unix_nano \{#operation-get_stream_events_v1_workflows_events_stream_get_responses_200_text-event-stream_responsebody_data_streameventssepayload_timestamp_unix_nano\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### workflow_context \{#operation-get_stream_events_v1_workflows_events_stream_get_responses_200_text-event-stream_responsebody_data_streameventssepayload_workflow_context\}

##### StreamEventWorkflowContext \{#operation-get_stream_events_v1_workflows_events_stream_get_responses_200_text-event-stream_responsebody_data_streameventssepayload_workflow_context_streameventworkflowcontext\}

###### namespace \{#operation-get_stream_events_v1_workflows_events_stream_get_responses_200_text-event-stream_responsebody_data_streameventssepayload_workflow_context_streameventworkflowcontext_namespace\}

###### parent_workflow_exec_id \{#operation-get_stream_events_v1_workflows_events_stream_get_responses_200_text-event-stream_responsebody_data_streameventssepayload_workflow_context_streameventworkflowcontext_parent_workflow_exec_id\}

###### root_workflow_exec_id \{#operation-get_stream_events_v1_workflows_events_stream_get_responses_200_text-event-stream_responsebody_data_streameventssepayload_workflow_context_streameventworkflowcontext_root_workflow_exec_id\}

###### workflow_exec_id \{#operation-get_stream_events_v1_workflows_events_stream_get_responses_200_text-event-stream_responsebody_data_streameventssepayload_workflow_context_streameventworkflowcontext_workflow_exec_id\}

###### workflow_name \{#operation-get_stream_events_v1_workflows_events_stream_get_responses_200_text-event-stream_responsebody_data_streameventssepayload_workflow_context_streameventworkflowcontext_workflow_name\}

##### StreamEventSseErrorData \{#operation-get_stream_events_v1_workflows_events_stream_get_responses_200_text-event-stream_responsebody_data_streameventsseerrordata\}

###### error \{#operation-get_stream_events_v1_workflows_events_stream_get_responses_200_text-event-stream_responsebody_data_streameventsseerrordata_error\}

###### reason \{#operation-get_stream_events_v1_workflows_events_stream_get_responses_200_text-event-stream_responsebody_data_streameventsseerrordata_reason\}

###### event \{#operation-get_stream_events_v1_workflows_events_stream_get_responses_200_text-event-stream_responsebody_event\}

###### id \{#operation-get_stream_events_v1_workflows_events_stream_get_responses_200_text-event-stream_responsebody_id\}

###### retry \{#operation-get_stream_events_v1_workflows_events_stream_get_responses_200_text-event-stream_responsebody_retry\}

### <b>GET</b> /v1/workflows/events/list \{#operation-get_workflow_events_v1_workflows_events_list_get\}

_Get Workflow Events_

Get Workflow Events

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.events.getWorkflowEvents({});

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

    res = mistral.workflows.events.get_workflow_events(limit=100)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/events/list \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_workflow_events_v1_workflows_events_list_get_parameters\}

###### root_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_parameters_root_workflow_exec_id\}

Execution ID of the root workflow that initiated this execution chain.

###### workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_parameters_workflow_exec_id\}

Execution ID of the workflow that emitted this event.

###### workflow_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_parameters_workflow_run_id\}

Run ID of the workflow that emitted this event.

###### limit \{#operation-get_workflow_events_v1_workflows_events_list_get_parameters_limit\}

Maximum number of events to return.

###### cursor \{#operation-get_workflow_events_v1_workflows_events_list_get_parameters_cursor\}

Cursor for pagination.

#### Responses Examples \{#operation-get_workflow_events_v1_workflows_events_list_get_responses-examples\}

200

```json
{
  "events": [
    {
      "attributes": {
        "input": {
          "value": null
        },
        "task_id": "ipsum eiusmod",
        "workflow_name": "consequat do"
      },
      "event_id": "reprehenderit ut dolore",
      "event_timestamp": 87,
      "parent_workflow_exec_id": null,
      "root_workflow_exec_id": "occaecat dolor sit",
      "workflow_exec_id": "nostrud",
      "workflow_name": "aute aliqua aute commodo",
      "workflow_run_id": "irure"
    }
  ]
}
```

#### Responses \{#operation-get_workflow_events_v1_workflows_events_list_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### events \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events\}

List of workflow events.

##### WorkflowExecutionStartedResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionstartedresponse\}

Emitted when a workflow execution begins.

This is the first event in any workflow execution lifecycle.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### attributes \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionstartedresponse_attributes\}

Attributes for workflow execution started events.

##### WorkflowExecutionStartedAttributesResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionstartedresponse_attributes_workflowexecutionstartedattributesresponse\}

Attributes for workflow execution started events.

###### attempt \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionstartedresponse_attributes_workflowexecutionstartedattributesresponse_attempt\}

Workflow retry attempt number. 1 on first run and CAN; >1 on workflow-level retries.

_Default Value:_ `1`

###### display_name \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionstartedresponse_attributes_workflowexecutionstartedattributesresponse_display_name\}

The user-friendly display name of the workflow, if available.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### input \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionstartedresponse_attributes_workflowexecutionstartedattributesresponse_input\}

A payload containing arbitrary JSON data.

Used for complete state snapshots or final results.
When encrypted, the value field contains base64-encoded encrypted data
and encoding_options indicates the type of encryption applied.

##### JSONPayloadResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionstartedresponse_attributes_workflowexecutionstartedattributesresponse_input_jsonpayloadresponse\}

A payload containing arbitrary JSON data.

Used for complete state snapshots or final results.
When encrypted, the value field contains base64-encoded encrypted data
and encoding_options indicates the type of encryption applied.

###### encoding_options \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionstartedresponse_attributes_workflowexecutionstartedattributesresponse_input_jsonpayloadresponse_encoding_options\}

The encoding of the payload

###### type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionstartedresponse_attributes_workflowexecutionstartedattributesresponse_input_jsonpayloadresponse_type\}

Discriminator indicating this is a raw JSON payload.

_Default Value:_ `"json"`

###### value \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionstartedresponse_attributes_workflowexecutionstartedattributesresponse_input_jsonpayloadresponse_value\}

The JSON-serializable payload value. When encrypted, contains base64-encoded data.

###### task_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionstartedresponse_attributes_workflowexecutionstartedattributesresponse_task_id\}

Unique identifier for the task within the workflow execution.

###### workflow_name \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionstartedresponse_attributes_workflowexecutionstartedattributesresponse_workflow_name\}

The registered name of the workflow being executed.

###### chain_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionstartedresponse_chain_run_id\}

Identifies one start of an execution. Shared by its continue-as-new, retry and reset runs, and by every sub-workflow below it. Starting the same execution ID again gives a new value.

###### continued_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionstartedresponse_continued_run_id\}

Run ID of the execution this run continued from. Non-null for continue-as-new runs.

###### event_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionstartedresponse_event_id\}

Unique identifier for this event instance.

###### event_timestamp \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionstartedresponse_event_timestamp\}

Unix timestamp in nanoseconds when the event was created.

###### event_type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionstartedresponse_event_type\}

Event type discriminator.

_Default Value:_ `"WORKFLOW_EXECUTION_STARTED"`

###### first_execution_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionstartedresponse_first_execution_run_id\}

Run ID of the first execution in this workflow chain. Equals workflow_run_id on a fresh start. Continue-as-new, retry and reset runs keep the original value.

###### parent_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionstartedresponse_parent_workflow_exec_id\}

Execution ID of the parent workflow that initiated this execution. If this is a root workflow, this field is not set.

###### root_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionstartedresponse_root_workflow_exec_id\}

Execution ID of the root workflow that initiated this execution chain.

###### schedule_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionstartedresponse_schedule_id\}

Temporal schedule ID that triggered this execution, if any.

###### workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionstartedresponse_workflow_exec_id\}

Execution ID of the workflow that emitted this event.

###### workflow_name \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionstartedresponse_workflow_name\}

The registered name of the workflow that emitted this event.

###### workflow_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionstartedresponse_workflow_run_id\}

Run ID of the workflow execution. Changes on continue-as-new while workflow_exec_id stays the same.

##### WorkflowExecutionCompletedResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncompletedresponse\}

Emitted when a workflow execution completes successfully.

This is a terminal event indicating the workflow finished without errors.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### attributes \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncompletedresponse_attributes\}

Attributes for workflow execution completed events.

##### WorkflowExecutionCompletedAttributesResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncompletedresponse_attributes_workflowexecutioncompletedattributesresponse\}

Attributes for workflow execution completed events.

###### attempt \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncompletedresponse_attributes_workflowexecutioncompletedattributesresponse_attempt\}

Workflow retry attempt number. 1 on first run and CAN; >1 on workflow-level retries.

_Default Value:_ `1`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### result \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncompletedresponse_attributes_workflowexecutioncompletedattributesresponse_result\}

A payload containing arbitrary JSON data.

Used for complete state snapshots or final results.
When encrypted, the value field contains base64-encoded encrypted data
and encoding_options indicates the type of encryption applied.

##### JSONPayloadResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncompletedresponse_attributes_workflowexecutioncompletedattributesresponse_result_jsonpayloadresponse\}

A payload containing arbitrary JSON data.

Used for complete state snapshots or final results.
When encrypted, the value field contains base64-encoded encrypted data
and encoding_options indicates the type of encryption applied.

###### encoding_options \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncompletedresponse_attributes_workflowexecutioncompletedattributesresponse_result_jsonpayloadresponse_encoding_options\}

The encoding of the payload

###### type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncompletedresponse_attributes_workflowexecutioncompletedattributesresponse_result_jsonpayloadresponse_type\}

Discriminator indicating this is a raw JSON payload.

_Default Value:_ `"json"`

###### value \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncompletedresponse_attributes_workflowexecutioncompletedattributesresponse_result_jsonpayloadresponse_value\}

The JSON-serializable payload value. When encrypted, contains base64-encoded data.

###### task_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncompletedresponse_attributes_workflowexecutioncompletedattributesresponse_task_id\}

Unique identifier for the task within the workflow execution.

###### chain_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncompletedresponse_chain_run_id\}

Identifies one start of an execution. Shared by its continue-as-new, retry and reset runs, and by every sub-workflow below it. Starting the same execution ID again gives a new value.

###### continued_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncompletedresponse_continued_run_id\}

Run ID of the execution this run continued from. Non-null for continue-as-new runs.

###### event_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncompletedresponse_event_id\}

Unique identifier for this event instance.

###### event_timestamp \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncompletedresponse_event_timestamp\}

Unix timestamp in nanoseconds when the event was created.

###### event_type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncompletedresponse_event_type\}

Event type discriminator.

_Default Value:_ `"WORKFLOW_EXECUTION_COMPLETED"`

###### first_execution_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncompletedresponse_first_execution_run_id\}

Run ID of the first execution in this workflow chain. Equals workflow_run_id on a fresh start. Continue-as-new, retry and reset runs keep the original value.

###### parent_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncompletedresponse_parent_workflow_exec_id\}

Execution ID of the parent workflow that initiated this execution. If this is a root workflow, this field is not set.

###### root_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncompletedresponse_root_workflow_exec_id\}

Execution ID of the root workflow that initiated this execution chain.

###### schedule_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncompletedresponse_schedule_id\}

Temporal schedule ID that triggered this execution, if any.

###### workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncompletedresponse_workflow_exec_id\}

Execution ID of the workflow that emitted this event.

###### workflow_name \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncompletedresponse_workflow_name\}

The registered name of the workflow that emitted this event.

###### workflow_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncompletedresponse_workflow_run_id\}

Run ID of the workflow execution. Changes on continue-as-new while workflow_exec_id stays the same.

##### WorkflowExecutionFailedResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionfailedresponse\}

Emitted when a workflow execution fails due to an unhandled exception.

This is a terminal event indicating the workflow ended with an error.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### attributes \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionfailedresponse_attributes\}

Attributes for workflow execution failed events.

##### WorkflowExecutionFailedAttributes \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionfailedresponse_attributes_workflowexecutionfailedattributes\}

Attributes for workflow execution failed events.

###### attempt \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionfailedresponse_attributes_workflowexecutionfailedattributes_attempt\}

Workflow retry attempt number. 1 on first run and CAN; >1 on workflow-level retries.

_Default Value:_ `1`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### failure \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionfailedresponse_attributes_workflowexecutionfailedattributes_failure\}

Represents an error or exception that occurred during execution.

##### Failure \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionfailedresponse_attributes_workflowexecutionfailedattributes_failure_failure\}

Represents an error or exception that occurred during execution.

###### message \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionfailedresponse_attributes_workflowexecutionfailedattributes_failure_failure_message\}

A human-readable description of the failure.

###### task_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionfailedresponse_attributes_workflowexecutionfailedattributes_task_id\}

Unique identifier for the task within the workflow execution.

###### chain_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionfailedresponse_chain_run_id\}

Identifies one start of an execution. Shared by its continue-as-new, retry and reset runs, and by every sub-workflow below it. Starting the same execution ID again gives a new value.

###### continued_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionfailedresponse_continued_run_id\}

Run ID of the execution this run continued from. Non-null for continue-as-new runs.

###### event_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionfailedresponse_event_id\}

Unique identifier for this event instance.

###### event_timestamp \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionfailedresponse_event_timestamp\}

Unix timestamp in nanoseconds when the event was created.

###### event_type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionfailedresponse_event_type\}

Event type discriminator.

_Default Value:_ `"WORKFLOW_EXECUTION_FAILED"`

###### first_execution_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionfailedresponse_first_execution_run_id\}

Run ID of the first execution in this workflow chain. Equals workflow_run_id on a fresh start. Continue-as-new, retry and reset runs keep the original value.

###### parent_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionfailedresponse_parent_workflow_exec_id\}

Execution ID of the parent workflow that initiated this execution. If this is a root workflow, this field is not set.

###### root_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionfailedresponse_root_workflow_exec_id\}

Execution ID of the root workflow that initiated this execution chain.

###### schedule_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionfailedresponse_schedule_id\}

Temporal schedule ID that triggered this execution, if any.

###### workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionfailedresponse_workflow_exec_id\}

Execution ID of the workflow that emitted this event.

###### workflow_name \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionfailedresponse_workflow_name\}

The registered name of the workflow that emitted this event.

###### workflow_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionfailedresponse_workflow_run_id\}

Run ID of the workflow execution. Changes on continue-as-new while workflow_exec_id stays the same.

##### WorkflowExecutionCanceledResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncanceledresponse\}

Emitted when a workflow execution is canceled.

This is a terminal event indicating the workflow was explicitly canceled.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### attributes \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncanceledresponse_attributes\}

Attributes for workflow execution canceled events.

##### WorkflowExecutionCanceledAttributes \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncanceledresponse_attributes_workflowexecutioncanceledattributes\}

Attributes for workflow execution canceled events.

###### attempt \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncanceledresponse_attributes_workflowexecutioncanceledattributes_attempt\}

Workflow retry attempt number. 1 on first run and CAN; >1 on workflow-level retries.

_Default Value:_ `1`

###### reason \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncanceledresponse_attributes_workflowexecutioncanceledattributes_reason\}

Optional reason provided for the cancellation.

###### task_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncanceledresponse_attributes_workflowexecutioncanceledattributes_task_id\}

Unique identifier for the task within the workflow execution.

###### chain_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncanceledresponse_chain_run_id\}

Identifies one start of an execution. Shared by its continue-as-new, retry and reset runs, and by every sub-workflow below it. Starting the same execution ID again gives a new value.

###### continued_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncanceledresponse_continued_run_id\}

Run ID of the execution this run continued from. Non-null for continue-as-new runs.

###### event_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncanceledresponse_event_id\}

Unique identifier for this event instance.

###### event_timestamp \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncanceledresponse_event_timestamp\}

Unix timestamp in nanoseconds when the event was created.

###### event_type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncanceledresponse_event_type\}

Event type discriminator.

_Default Value:_ `"WORKFLOW_EXECUTION_CANCELED"`

###### first_execution_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncanceledresponse_first_execution_run_id\}

Run ID of the first execution in this workflow chain. Equals workflow_run_id on a fresh start. Continue-as-new, retry and reset runs keep the original value.

###### parent_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncanceledresponse_parent_workflow_exec_id\}

Execution ID of the parent workflow that initiated this execution. If this is a root workflow, this field is not set.

###### root_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncanceledresponse_root_workflow_exec_id\}

Execution ID of the root workflow that initiated this execution chain.

###### schedule_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncanceledresponse_schedule_id\}

Temporal schedule ID that triggered this execution, if any.

###### workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncanceledresponse_workflow_exec_id\}

Execution ID of the workflow that emitted this event.

###### workflow_name \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncanceledresponse_workflow_name\}

The registered name of the workflow that emitted this event.

###### workflow_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncanceledresponse_workflow_run_id\}

Run ID of the workflow execution. Changes on continue-as-new while workflow_exec_id stays the same.

##### WorkflowExecutionContinuedAsNewResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncontinuedasnewresponse\}

Emitted when a workflow continues as a new execution.

This occurs when a workflow uses continue-as-new to reset its history
while maintaining logical continuity.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### attributes \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncontinuedasnewresponse_attributes\}

Attributes for workflow execution continued-as-new events.

##### WorkflowExecutionContinuedAsNewAttributesResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncontinuedasnewresponse_attributes_workflowexecutioncontinuedasnewattributesresponse\}

Attributes for workflow execution continued-as-new events.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### input \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncontinuedasnewresponse_attributes_workflowexecutioncontinuedasnewattributesresponse_input\}

A payload containing arbitrary JSON data.

Used for complete state snapshots or final results.
When encrypted, the value field contains base64-encoded encrypted data
and encoding_options indicates the type of encryption applied.

##### JSONPayloadResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncontinuedasnewresponse_attributes_workflowexecutioncontinuedasnewattributesresponse_input_jsonpayloadresponse\}

A payload containing arbitrary JSON data.

Used for complete state snapshots or final results.
When encrypted, the value field contains base64-encoded encrypted data
and encoding_options indicates the type of encryption applied.

###### encoding_options \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncontinuedasnewresponse_attributes_workflowexecutioncontinuedasnewattributesresponse_input_jsonpayloadresponse_encoding_options\}

The encoding of the payload

###### type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncontinuedasnewresponse_attributes_workflowexecutioncontinuedasnewattributesresponse_input_jsonpayloadresponse_type\}

Discriminator indicating this is a raw JSON payload.

_Default Value:_ `"json"`

###### value \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncontinuedasnewresponse_attributes_workflowexecutioncontinuedasnewattributesresponse_input_jsonpayloadresponse_value\}

The JSON-serializable payload value. When encrypted, contains base64-encoded data.

###### new_execution_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncontinuedasnewresponse_attributes_workflowexecutioncontinuedasnewattributesresponse_new_execution_run_id\}

The run ID of the new workflow execution that continues this workflow.

###### task_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncontinuedasnewresponse_attributes_workflowexecutioncontinuedasnewattributesresponse_task_id\}

Unique identifier for the task within the workflow execution.

###### workflow_name \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncontinuedasnewresponse_attributes_workflowexecutioncontinuedasnewattributesresponse_workflow_name\}

The registered name of the continued workflow.

###### chain_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncontinuedasnewresponse_chain_run_id\}

Identifies one start of an execution. Shared by its continue-as-new, retry and reset runs, and by every sub-workflow below it. Starting the same execution ID again gives a new value.

###### continued_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncontinuedasnewresponse_continued_run_id\}

Run ID of the execution this run continued from. Non-null for continue-as-new runs.

###### event_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncontinuedasnewresponse_event_id\}

Unique identifier for this event instance.

###### event_timestamp \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncontinuedasnewresponse_event_timestamp\}

Unix timestamp in nanoseconds when the event was created.

###### event_type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncontinuedasnewresponse_event_type\}

Event type discriminator.

_Default Value:_ `"WORKFLOW_EXECUTION_CONTINUED_AS_NEW"`

###### first_execution_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncontinuedasnewresponse_first_execution_run_id\}

Run ID of the first execution in this workflow chain. Equals workflow_run_id on a fresh start. Continue-as-new, retry and reset runs keep the original value.

###### parent_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncontinuedasnewresponse_parent_workflow_exec_id\}

Execution ID of the parent workflow that initiated this execution. If this is a root workflow, this field is not set.

###### root_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncontinuedasnewresponse_root_workflow_exec_id\}

Execution ID of the root workflow that initiated this execution chain.

###### schedule_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncontinuedasnewresponse_schedule_id\}

Temporal schedule ID that triggered this execution, if any.

###### workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncontinuedasnewresponse_workflow_exec_id\}

Execution ID of the workflow that emitted this event.

###### workflow_name \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncontinuedasnewresponse_workflow_name\}

The registered name of the workflow that emitted this event.

###### workflow_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncontinuedasnewresponse_workflow_run_id\}

Run ID of the workflow execution. Changes on continue-as-new while workflow_exec_id stays the same.

##### WorkflowTaskTimedOutResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtasktimedoutresponse\}

Emitted when a workflow task times out.

This indicates the workflow task (a unit of workflow execution) exceeded
its configured timeout.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### attributes \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtasktimedoutresponse_attributes\}

Attributes for workflow task timed out events.

##### WorkflowTaskTimedOutAttributes \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtasktimedoutresponse_attributes_workflowtasktimedoutattributes\}

Attributes for workflow task timed out events.

###### task_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtasktimedoutresponse_attributes_workflowtasktimedoutattributes_task_id\}

Unique identifier for the task within the workflow execution.

###### timeout_type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtasktimedoutresponse_attributes_workflowtasktimedoutattributes_timeout_type\}

The type of timeout that occurred (e.g., 'START_TO_CLOSE', 'SCHEDULE_TO_START').

###### chain_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtasktimedoutresponse_chain_run_id\}

Identifies one start of an execution. Shared by its continue-as-new, retry and reset runs, and by every sub-workflow below it. Starting the same execution ID again gives a new value.

###### continued_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtasktimedoutresponse_continued_run_id\}

Run ID of the execution this run continued from. Non-null for continue-as-new runs.

###### event_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtasktimedoutresponse_event_id\}

Unique identifier for this event instance.

###### event_timestamp \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtasktimedoutresponse_event_timestamp\}

Unix timestamp in nanoseconds when the event was created.

###### event_type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtasktimedoutresponse_event_type\}

Event type discriminator.

_Default Value:_ `"WORKFLOW_TASK_TIMED_OUT"`

###### first_execution_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtasktimedoutresponse_first_execution_run_id\}

Run ID of the first execution in this workflow chain. Equals workflow_run_id on a fresh start. Continue-as-new, retry and reset runs keep the original value.

###### parent_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtasktimedoutresponse_parent_workflow_exec_id\}

Execution ID of the parent workflow that initiated this execution. If this is a root workflow, this field is not set.

###### root_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtasktimedoutresponse_root_workflow_exec_id\}

Execution ID of the root workflow that initiated this execution chain.

###### schedule_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtasktimedoutresponse_schedule_id\}

Temporal schedule ID that triggered this execution, if any.

###### workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtasktimedoutresponse_workflow_exec_id\}

Execution ID of the workflow that emitted this event.

###### workflow_name \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtasktimedoutresponse_workflow_name\}

The registered name of the workflow that emitted this event.

###### workflow_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtasktimedoutresponse_workflow_run_id\}

Run ID of the workflow execution. Changes on continue-as-new while workflow_exec_id stays the same.

##### WorkflowTaskFailedResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtaskfailedresponse\}

Emitted when a workflow task fails.

This indicates an error occurred during workflow task execution,
which may trigger a retry depending on configuration.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### attributes \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtaskfailedresponse_attributes\}

Attributes for workflow task failed events.

##### WorkflowTaskFailedAttributes \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtaskfailedresponse_attributes_workflowtaskfailedattributes\}

Attributes for workflow task failed events.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### failure \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtaskfailedresponse_attributes_workflowtaskfailedattributes_failure\}

Represents an error or exception that occurred during execution.

##### Failure \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtaskfailedresponse_attributes_workflowtaskfailedattributes_failure_failure\}

Represents an error or exception that occurred during execution.

###### message \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtaskfailedresponse_attributes_workflowtaskfailedattributes_failure_failure_message\}

A human-readable description of the failure.

###### task_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtaskfailedresponse_attributes_workflowtaskfailedattributes_task_id\}

Unique identifier for the task within the workflow execution.

###### chain_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtaskfailedresponse_chain_run_id\}

Identifies one start of an execution. Shared by its continue-as-new, retry and reset runs, and by every sub-workflow below it. Starting the same execution ID again gives a new value.

###### continued_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtaskfailedresponse_continued_run_id\}

Run ID of the execution this run continued from. Non-null for continue-as-new runs.

###### event_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtaskfailedresponse_event_id\}

Unique identifier for this event instance.

###### event_timestamp \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtaskfailedresponse_event_timestamp\}

Unix timestamp in nanoseconds when the event was created.

###### event_type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtaskfailedresponse_event_type\}

Event type discriminator.

_Default Value:_ `"WORKFLOW_TASK_FAILED"`

###### first_execution_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtaskfailedresponse_first_execution_run_id\}

Run ID of the first execution in this workflow chain. Equals workflow_run_id on a fresh start. Continue-as-new, retry and reset runs keep the original value.

###### parent_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtaskfailedresponse_parent_workflow_exec_id\}

Execution ID of the parent workflow that initiated this execution. If this is a root workflow, this field is not set.

###### root_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtaskfailedresponse_root_workflow_exec_id\}

Execution ID of the root workflow that initiated this execution chain.

###### schedule_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtaskfailedresponse_schedule_id\}

Temporal schedule ID that triggered this execution, if any.

###### workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtaskfailedresponse_workflow_exec_id\}

Execution ID of the workflow that emitted this event.

###### workflow_name \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtaskfailedresponse_workflow_name\}

The registered name of the workflow that emitted this event.

###### workflow_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtaskfailedresponse_workflow_run_id\}

Run ID of the workflow execution. Changes on continue-as-new while workflow_exec_id stays the same.

##### CustomTaskStartedResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskstartedresponse\}

Emitted when a custom task begins execution.

Custom tasks represent user-defined units of work within a workflow,
such as LLM calls, API requests, or data processing steps.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### attributes \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskstartedresponse_attributes\}

Attributes for custom task started events.

##### CustomTaskStartedAttributesResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskstartedresponse_attributes_customtaskstartedattributesresponse\}

Attributes for custom task started events.

###### custom_task_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskstartedresponse_attributes_customtaskstartedattributesresponse_custom_task_id\}

Unique identifier for the custom task within the workflow.

###### custom_task_type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskstartedresponse_attributes_customtaskstartedattributesresponse_custom_task_type\}

The type/category of the custom task (e.g., 'llm_call', 'api_request').

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### payload \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskstartedresponse_attributes_customtaskstartedattributesresponse_payload\}

A payload containing arbitrary JSON data.

Used for complete state snapshots or final results.
When encrypted, the value field contains base64-encoded encrypted data
and encoding_options indicates the type of encryption applied.

##### JSONPayloadResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskstartedresponse_attributes_customtaskstartedattributesresponse_payload_jsonpayloadresponse\}

A payload containing arbitrary JSON data.

Used for complete state snapshots or final results.
When encrypted, the value field contains base64-encoded encrypted data
and encoding_options indicates the type of encryption applied.

###### encoding_options \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskstartedresponse_attributes_customtaskstartedattributesresponse_payload_jsonpayloadresponse_encoding_options\}

The encoding of the payload

###### type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskstartedresponse_attributes_customtaskstartedattributesresponse_payload_jsonpayloadresponse_type\}

Discriminator indicating this is a raw JSON payload.

_Default Value:_ `"json"`

###### value \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskstartedresponse_attributes_customtaskstartedattributesresponse_payload_jsonpayloadresponse_value\}

The JSON-serializable payload value. When encrypted, contains base64-encoded data.

###### chain_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskstartedresponse_chain_run_id\}

Identifies one start of an execution. Shared by its continue-as-new, retry and reset runs, and by every sub-workflow below it. Starting the same execution ID again gives a new value.

###### continued_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskstartedresponse_continued_run_id\}

Run ID of the execution this run continued from. Non-null for continue-as-new runs.

###### event_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskstartedresponse_event_id\}

Unique identifier for this event instance.

###### event_timestamp \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskstartedresponse_event_timestamp\}

Unix timestamp in nanoseconds when the event was created.

###### event_type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskstartedresponse_event_type\}

Event type discriminator.

_Default Value:_ `"CUSTOM_TASK_STARTED"`

###### first_execution_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskstartedresponse_first_execution_run_id\}

Run ID of the first execution in this workflow chain. Equals workflow_run_id on a fresh start. Continue-as-new, retry and reset runs keep the original value.

###### parent_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskstartedresponse_parent_workflow_exec_id\}

Execution ID of the parent workflow that initiated this execution. If this is a root workflow, this field is not set.

###### root_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskstartedresponse_root_workflow_exec_id\}

Execution ID of the root workflow that initiated this execution chain.

###### schedule_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskstartedresponse_schedule_id\}

Temporal schedule ID that triggered this execution, if any.

###### workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskstartedresponse_workflow_exec_id\}

Execution ID of the workflow that emitted this event.

###### workflow_name \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskstartedresponse_workflow_name\}

The registered name of the workflow that emitted this event.

###### workflow_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskstartedresponse_workflow_run_id\}

Run ID of the workflow execution. Changes on continue-as-new while workflow_exec_id stays the same.

##### CustomTaskInProgressResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse\}

Emitted during custom task execution to report progress.

This event supports streaming updates via JSON or JSON Patch payloads,
enabling real-time progress tracking for long-running tasks.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### attributes \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_attributes\}

Attributes for custom task in-progress events with streaming updates.

##### CustomTaskInProgressAttributesResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_attributes_customtaskinprogressattributesresponse\}

Attributes for custom task in-progress events with streaming updates.

###### custom_task_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_attributes_customtaskinprogressattributesresponse_custom_task_id\}

Unique identifier for the custom task within the workflow.

###### custom_task_type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_attributes_customtaskinprogressattributesresponse_custom_task_type\}

The type/category of the custom task (e.g., 'llm_call', 'api_request').

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### payload \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_attributes_customtaskinprogressattributesresponse_payload\}

The current state or incremental update for the task.

##### JSONPayloadResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_attributes_customtaskinprogressattributesresponse_payload_jsonpayloadresponse\}

A payload containing arbitrary JSON data.

Used for complete state snapshots or final results.
When encrypted, the value field contains base64-encoded encrypted data
and encoding_options indicates the type of encryption applied.

###### encoding_options \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_attributes_customtaskinprogressattributesresponse_payload_jsonpayloadresponse_encoding_options\}

The encoding of the payload

###### type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_attributes_customtaskinprogressattributesresponse_payload_jsonpayloadresponse_type\}

Discriminator indicating this is a raw JSON payload.

_Default Value:_ `"json"`

###### value \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_attributes_customtaskinprogressattributesresponse_payload_jsonpayloadresponse_value\}

The JSON-serializable payload value. When encrypted, contains base64-encoded data.

##### JSONPatchPayloadResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_attributes_customtaskinprogressattributesresponse_payload_jsonpatchpayloadresponse\}

A payload containing a list of JSON Patch operations.

Used for streaming incremental updates to workflow state.
When encrypted, the value field contains base64-encoded encrypted data
and encoding_options indicates the type of encryption applied.

###### encoding_options \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_attributes_customtaskinprogressattributesresponse_payload_jsonpatchpayloadresponse_encoding_options\}

The encoding of the payload

###### type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_attributes_customtaskinprogressattributesresponse_payload_jsonpatchpayloadresponse_type\}

Discriminator indicating this is a JSON Patch payload.

_Default Value:_ `"json_patch"`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### value \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_attributes_customtaskinprogressattributesresponse_payload_jsonpatchpayloadresponse_value\}

##### JSONPatchAppend \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_attributes_customtaskinprogressattributesresponse_payload_jsonpatchpayloadresponse_value_jsonpatchappend\}

###### op \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_attributes_customtaskinprogressattributesresponse_payload_jsonpatchpayloadresponse_value_jsonpatchappend_op\}

'append' is an extension for efficient string concatenation in streaming scenarios.

###### path \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_attributes_customtaskinprogressattributesresponse_payload_jsonpatchpayloadresponse_value_jsonpatchappend_path\}

A JSON Pointer (RFC 6901) identifying the target location within the document. Can be a string path (e.g., '/foo/bar'), '/', '', or an empty list [] for root-level operations.

##### JSONPatchAdd \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_attributes_customtaskinprogressattributesresponse_payload_jsonpatchpayloadresponse_value_jsonpatchadd\}

###### op \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_attributes_customtaskinprogressattributesresponse_payload_jsonpatchpayloadresponse_value_jsonpatchadd_op\}

Add operation

###### path \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_attributes_customtaskinprogressattributesresponse_payload_jsonpatchpayloadresponse_value_jsonpatchadd_path\}

A JSON Pointer (RFC 6901) identifying the target location within the document. Can be a string path (e.g., '/foo/bar'), '/', '', or an empty list [] for root-level operations.

##### JSONPatchReplace \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_attributes_customtaskinprogressattributesresponse_payload_jsonpatchpayloadresponse_value_jsonpatchreplace\}

###### op \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_attributes_customtaskinprogressattributesresponse_payload_jsonpatchpayloadresponse_value_jsonpatchreplace_op\}

Replace operation

###### path \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_attributes_customtaskinprogressattributesresponse_payload_jsonpatchpayloadresponse_value_jsonpatchreplace_path\}

A JSON Pointer (RFC 6901) identifying the target location within the document. Can be a string path (e.g., '/foo/bar'), '/', '', or an empty list [] for root-level operations.

##### JSONPatchRemove \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_attributes_customtaskinprogressattributesresponse_payload_jsonpatchpayloadresponse_value_jsonpatchremove\}

###### op \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_attributes_customtaskinprogressattributesresponse_payload_jsonpatchpayloadresponse_value_jsonpatchremove_op\}

Remove operation

###### path \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_attributes_customtaskinprogressattributesresponse_payload_jsonpatchpayloadresponse_value_jsonpatchremove_path\}

A JSON Pointer (RFC 6901) identifying the target location within the document. Can be a string path (e.g., '/foo/bar'), '/', '', or an empty list [] for root-level operations.

###### chain_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_chain_run_id\}

Identifies one start of an execution. Shared by its continue-as-new, retry and reset runs, and by every sub-workflow below it. Starting the same execution ID again gives a new value.

###### continued_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_continued_run_id\}

Run ID of the execution this run continued from. Non-null for continue-as-new runs.

###### event_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_event_id\}

Unique identifier for this event instance.

###### event_timestamp \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_event_timestamp\}

Unix timestamp in nanoseconds when the event was created.

###### event_type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_event_type\}

Event type discriminator.

_Default Value:_ `"CUSTOM_TASK_IN_PROGRESS"`

###### first_execution_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_first_execution_run_id\}

Run ID of the first execution in this workflow chain. Equals workflow_run_id on a fresh start. Continue-as-new, retry and reset runs keep the original value.

###### parent_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_parent_workflow_exec_id\}

Execution ID of the parent workflow that initiated this execution. If this is a root workflow, this field is not set.

###### root_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_root_workflow_exec_id\}

Execution ID of the root workflow that initiated this execution chain.

###### schedule_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_schedule_id\}

Temporal schedule ID that triggered this execution, if any.

###### workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_workflow_exec_id\}

Execution ID of the workflow that emitted this event.

###### workflow_name \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_workflow_name\}

The registered name of the workflow that emitted this event.

###### workflow_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse_workflow_run_id\}

Run ID of the workflow execution. Changes on continue-as-new while workflow_exec_id stays the same.

##### CustomTaskCompletedResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcompletedresponse\}

Emitted when a custom task completes successfully.

Contains the final result of the task execution.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### attributes \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcompletedresponse_attributes\}

Attributes for custom task completed events.

##### CustomTaskCompletedAttributesResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcompletedresponse_attributes_customtaskcompletedattributesresponse\}

Attributes for custom task completed events.

###### custom_task_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcompletedresponse_attributes_customtaskcompletedattributesresponse_custom_task_id\}

Unique identifier for the custom task within the workflow.

###### custom_task_type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcompletedresponse_attributes_customtaskcompletedattributesresponse_custom_task_type\}

The type/category of the custom task (e.g., 'llm_call', 'api_request').

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### payload \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcompletedresponse_attributes_customtaskcompletedattributesresponse_payload\}

A payload containing arbitrary JSON data.

Used for complete state snapshots or final results.
When encrypted, the value field contains base64-encoded encrypted data
and encoding_options indicates the type of encryption applied.

##### JSONPayloadResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcompletedresponse_attributes_customtaskcompletedattributesresponse_payload_jsonpayloadresponse\}

A payload containing arbitrary JSON data.

Used for complete state snapshots or final results.
When encrypted, the value field contains base64-encoded encrypted data
and encoding_options indicates the type of encryption applied.

###### encoding_options \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcompletedresponse_attributes_customtaskcompletedattributesresponse_payload_jsonpayloadresponse_encoding_options\}

The encoding of the payload

###### type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcompletedresponse_attributes_customtaskcompletedattributesresponse_payload_jsonpayloadresponse_type\}

Discriminator indicating this is a raw JSON payload.

_Default Value:_ `"json"`

###### value \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcompletedresponse_attributes_customtaskcompletedattributesresponse_payload_jsonpayloadresponse_value\}

The JSON-serializable payload value. When encrypted, contains base64-encoded data.

###### chain_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcompletedresponse_chain_run_id\}

Identifies one start of an execution. Shared by its continue-as-new, retry and reset runs, and by every sub-workflow below it. Starting the same execution ID again gives a new value.

###### continued_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcompletedresponse_continued_run_id\}

Run ID of the execution this run continued from. Non-null for continue-as-new runs.

###### event_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcompletedresponse_event_id\}

Unique identifier for this event instance.

###### event_timestamp \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcompletedresponse_event_timestamp\}

Unix timestamp in nanoseconds when the event was created.

###### event_type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcompletedresponse_event_type\}

Event type discriminator.

_Default Value:_ `"CUSTOM_TASK_COMPLETED"`

###### first_execution_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcompletedresponse_first_execution_run_id\}

Run ID of the first execution in this workflow chain. Equals workflow_run_id on a fresh start. Continue-as-new, retry and reset runs keep the original value.

###### parent_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcompletedresponse_parent_workflow_exec_id\}

Execution ID of the parent workflow that initiated this execution. If this is a root workflow, this field is not set.

###### root_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcompletedresponse_root_workflow_exec_id\}

Execution ID of the root workflow that initiated this execution chain.

###### schedule_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcompletedresponse_schedule_id\}

Temporal schedule ID that triggered this execution, if any.

###### workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcompletedresponse_workflow_exec_id\}

Execution ID of the workflow that emitted this event.

###### workflow_name \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcompletedresponse_workflow_name\}

The registered name of the workflow that emitted this event.

###### workflow_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcompletedresponse_workflow_run_id\}

Run ID of the workflow execution. Changes on continue-as-new while workflow_exec_id stays the same.

##### CustomTaskFailedResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskfailedresponse\}

Emitted when a custom task fails.

Contains details about the failure for debugging and error handling.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### attributes \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskfailedresponse_attributes\}

Attributes for custom task failed events.

##### CustomTaskFailedAttributes \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskfailedresponse_attributes_customtaskfailedattributes\}

Attributes for custom task failed events.

###### custom_task_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskfailedresponse_attributes_customtaskfailedattributes_custom_task_id\}

Unique identifier for the custom task within the workflow.

###### custom_task_type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskfailedresponse_attributes_customtaskfailedattributes_custom_task_type\}

The type/category of the custom task (e.g., 'llm_call', 'api_request').

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### failure \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskfailedresponse_attributes_customtaskfailedattributes_failure\}

Represents an error or exception that occurred during execution.

##### Failure \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskfailedresponse_attributes_customtaskfailedattributes_failure_failure\}

Represents an error or exception that occurred during execution.

###### message \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskfailedresponse_attributes_customtaskfailedattributes_failure_failure_message\}

A human-readable description of the failure.

###### chain_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskfailedresponse_chain_run_id\}

Identifies one start of an execution. Shared by its continue-as-new, retry and reset runs, and by every sub-workflow below it. Starting the same execution ID again gives a new value.

###### continued_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskfailedresponse_continued_run_id\}

Run ID of the execution this run continued from. Non-null for continue-as-new runs.

###### event_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskfailedresponse_event_id\}

Unique identifier for this event instance.

###### event_timestamp \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskfailedresponse_event_timestamp\}

Unix timestamp in nanoseconds when the event was created.

###### event_type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskfailedresponse_event_type\}

Event type discriminator.

_Default Value:_ `"CUSTOM_TASK_FAILED"`

###### first_execution_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskfailedresponse_first_execution_run_id\}

Run ID of the first execution in this workflow chain. Equals workflow_run_id on a fresh start. Continue-as-new, retry and reset runs keep the original value.

###### parent_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskfailedresponse_parent_workflow_exec_id\}

Execution ID of the parent workflow that initiated this execution. If this is a root workflow, this field is not set.

###### root_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskfailedresponse_root_workflow_exec_id\}

Execution ID of the root workflow that initiated this execution chain.

###### schedule_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskfailedresponse_schedule_id\}

Temporal schedule ID that triggered this execution, if any.

###### workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskfailedresponse_workflow_exec_id\}

Execution ID of the workflow that emitted this event.

###### workflow_name \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskfailedresponse_workflow_name\}

The registered name of the workflow that emitted this event.

###### workflow_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskfailedresponse_workflow_run_id\}

Run ID of the workflow execution. Changes on continue-as-new while workflow_exec_id stays the same.

##### CustomTaskTimedOutResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtasktimedoutresponse\}

Emitted when a custom task exceeds its timeout.

Indicates the task did not complete within its configured time limit.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### attributes \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtasktimedoutresponse_attributes\}

Attributes for custom task timed out events.

##### CustomTaskTimedOutAttributes \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtasktimedoutresponse_attributes_customtasktimedoutattributes\}

Attributes for custom task timed out events.

###### custom_task_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtasktimedoutresponse_attributes_customtasktimedoutattributes_custom_task_id\}

Unique identifier for the custom task within the workflow.

###### custom_task_type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtasktimedoutresponse_attributes_customtasktimedoutattributes_custom_task_type\}

The type/category of the custom task (e.g., 'llm_call', 'api_request').

###### timeout_type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtasktimedoutresponse_attributes_customtasktimedoutattributes_timeout_type\}

The type of timeout that occurred.

###### chain_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtasktimedoutresponse_chain_run_id\}

Identifies one start of an execution. Shared by its continue-as-new, retry and reset runs, and by every sub-workflow below it. Starting the same execution ID again gives a new value.

###### continued_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtasktimedoutresponse_continued_run_id\}

Run ID of the execution this run continued from. Non-null for continue-as-new runs.

###### event_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtasktimedoutresponse_event_id\}

Unique identifier for this event instance.

###### event_timestamp \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtasktimedoutresponse_event_timestamp\}

Unix timestamp in nanoseconds when the event was created.

###### event_type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtasktimedoutresponse_event_type\}

Event type discriminator.

_Default Value:_ `"CUSTOM_TASK_TIMED_OUT"`

###### first_execution_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtasktimedoutresponse_first_execution_run_id\}

Run ID of the first execution in this workflow chain. Equals workflow_run_id on a fresh start. Continue-as-new, retry and reset runs keep the original value.

###### parent_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtasktimedoutresponse_parent_workflow_exec_id\}

Execution ID of the parent workflow that initiated this execution. If this is a root workflow, this field is not set.

###### root_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtasktimedoutresponse_root_workflow_exec_id\}

Execution ID of the root workflow that initiated this execution chain.

###### schedule_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtasktimedoutresponse_schedule_id\}

Temporal schedule ID that triggered this execution, if any.

###### workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtasktimedoutresponse_workflow_exec_id\}

Execution ID of the workflow that emitted this event.

###### workflow_name \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtasktimedoutresponse_workflow_name\}

The registered name of the workflow that emitted this event.

###### workflow_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtasktimedoutresponse_workflow_run_id\}

Run ID of the workflow execution. Changes on continue-as-new while workflow_exec_id stays the same.

##### CustomTaskCanceledResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcanceledresponse\}

Emitted when a custom task is canceled.

Indicates the task was explicitly stopped before completion.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### attributes \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcanceledresponse_attributes\}

Attributes for custom task canceled events.

##### CustomTaskCanceledAttributes \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcanceledresponse_attributes_customtaskcanceledattributes\}

Attributes for custom task canceled events.

###### custom_task_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcanceledresponse_attributes_customtaskcanceledattributes_custom_task_id\}

Unique identifier for the custom task within the workflow.

###### custom_task_type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcanceledresponse_attributes_customtaskcanceledattributes_custom_task_type\}

The type/category of the custom task (e.g., 'llm_call', 'api_request').

###### reason \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcanceledresponse_attributes_customtaskcanceledattributes_reason\}

Optional reason provided for the cancellation.

###### chain_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcanceledresponse_chain_run_id\}

Identifies one start of an execution. Shared by its continue-as-new, retry and reset runs, and by every sub-workflow below it. Starting the same execution ID again gives a new value.

###### continued_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcanceledresponse_continued_run_id\}

Run ID of the execution this run continued from. Non-null for continue-as-new runs.

###### event_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcanceledresponse_event_id\}

Unique identifier for this event instance.

###### event_timestamp \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcanceledresponse_event_timestamp\}

Unix timestamp in nanoseconds when the event was created.

###### event_type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcanceledresponse_event_type\}

Event type discriminator.

_Default Value:_ `"CUSTOM_TASK_CANCELED"`

###### first_execution_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcanceledresponse_first_execution_run_id\}

Run ID of the first execution in this workflow chain. Equals workflow_run_id on a fresh start. Continue-as-new, retry and reset runs keep the original value.

###### parent_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcanceledresponse_parent_workflow_exec_id\}

Execution ID of the parent workflow that initiated this execution. If this is a root workflow, this field is not set.

###### root_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcanceledresponse_root_workflow_exec_id\}

Execution ID of the root workflow that initiated this execution chain.

###### schedule_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcanceledresponse_schedule_id\}

Temporal schedule ID that triggered this execution, if any.

###### workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcanceledresponse_workflow_exec_id\}

Execution ID of the workflow that emitted this event.

###### workflow_name \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcanceledresponse_workflow_name\}

The registered name of the workflow that emitted this event.

###### workflow_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcanceledresponse_workflow_run_id\}

Run ID of the workflow execution. Changes on continue-as-new while workflow_exec_id stays the same.

##### ActivityTaskStartedResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskstartedresponse\}

Emitted when an activity task begins execution.

This is the first event for an activity, emitted on the first attempt only.
Subsequent retry attempts emit ACTIVITY_TASK_RETRYING instead.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### attributes \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskstartedresponse_attributes\}

Attributes for activity task started events.

##### ActivityTaskStartedAttributesResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskstartedresponse_attributes_activitytaskstartedattributesresponse\}

Attributes for activity task started events.

###### activity_name \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskstartedresponse_attributes_activitytaskstartedattributesresponse_activity_name\}

The registered name of the activity being executed.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### input \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskstartedresponse_attributes_activitytaskstartedattributesresponse_input\}

A payload containing arbitrary JSON data.

Used for complete state snapshots or final results.
When encrypted, the value field contains base64-encoded encrypted data
and encoding_options indicates the type of encryption applied.

##### JSONPayloadResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskstartedresponse_attributes_activitytaskstartedattributesresponse_input_jsonpayloadresponse\}

A payload containing arbitrary JSON data.

Used for complete state snapshots or final results.
When encrypted, the value field contains base64-encoded encrypted data
and encoding_options indicates the type of encryption applied.

###### encoding_options \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskstartedresponse_attributes_activitytaskstartedattributesresponse_input_jsonpayloadresponse_encoding_options\}

The encoding of the payload

###### type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskstartedresponse_attributes_activitytaskstartedattributesresponse_input_jsonpayloadresponse_type\}

Discriminator indicating this is a raw JSON payload.

_Default Value:_ `"json"`

###### value \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskstartedresponse_attributes_activitytaskstartedattributesresponse_input_jsonpayloadresponse_value\}

The JSON-serializable payload value. When encrypted, contains base64-encoded data.

###### task_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskstartedresponse_attributes_activitytaskstartedattributesresponse_task_id\}

Unique identifier for the activity task within the workflow.

###### chain_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskstartedresponse_chain_run_id\}

Identifies one start of an execution. Shared by its continue-as-new, retry and reset runs, and by every sub-workflow below it. Starting the same execution ID again gives a new value.

###### continued_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskstartedresponse_continued_run_id\}

Run ID of the execution this run continued from. Non-null for continue-as-new runs.

###### event_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskstartedresponse_event_id\}

Unique identifier for this event instance.

###### event_timestamp \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskstartedresponse_event_timestamp\}

Unix timestamp in nanoseconds when the event was created.

###### event_type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskstartedresponse_event_type\}

Event type discriminator.

_Default Value:_ `"ACTIVITY_TASK_STARTED"`

###### first_execution_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskstartedresponse_first_execution_run_id\}

Run ID of the first execution in this workflow chain. Equals workflow_run_id on a fresh start. Continue-as-new, retry and reset runs keep the original value.

###### parent_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskstartedresponse_parent_workflow_exec_id\}

Execution ID of the parent workflow that initiated this execution. If this is a root workflow, this field is not set.

###### root_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskstartedresponse_root_workflow_exec_id\}

Execution ID of the root workflow that initiated this execution chain.

###### schedule_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskstartedresponse_schedule_id\}

Temporal schedule ID that triggered this execution, if any.

###### workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskstartedresponse_workflow_exec_id\}

Execution ID of the workflow that emitted this event.

###### workflow_name \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskstartedresponse_workflow_name\}

The registered name of the workflow that emitted this event.

###### workflow_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskstartedresponse_workflow_run_id\}

Run ID of the workflow execution. Changes on continue-as-new while workflow_exec_id stays the same.

##### ActivityTaskCompletedResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskcompletedresponse\}

Emitted when an activity task completes successfully.

Contains timing information about the successful execution.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### attributes \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskcompletedresponse_attributes\}

Attributes for activity task completed events.

##### ActivityTaskCompletedAttributesResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskcompletedresponse_attributes_activitytaskcompletedattributesresponse\}

Attributes for activity task completed events.

###### activity_name \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskcompletedresponse_attributes_activitytaskcompletedattributesresponse_activity_name\}

The registered name of the activity being executed.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### result \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskcompletedresponse_attributes_activitytaskcompletedattributesresponse_result\}

A payload containing arbitrary JSON data.

Used for complete state snapshots or final results.
When encrypted, the value field contains base64-encoded encrypted data
and encoding_options indicates the type of encryption applied.

##### JSONPayloadResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskcompletedresponse_attributes_activitytaskcompletedattributesresponse_result_jsonpayloadresponse\}

A payload containing arbitrary JSON data.

Used for complete state snapshots or final results.
When encrypted, the value field contains base64-encoded encrypted data
and encoding_options indicates the type of encryption applied.

###### encoding_options \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskcompletedresponse_attributes_activitytaskcompletedattributesresponse_result_jsonpayloadresponse_encoding_options\}

The encoding of the payload

###### type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskcompletedresponse_attributes_activitytaskcompletedattributesresponse_result_jsonpayloadresponse_type\}

Discriminator indicating this is a raw JSON payload.

_Default Value:_ `"json"`

###### value \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskcompletedresponse_attributes_activitytaskcompletedattributesresponse_result_jsonpayloadresponse_value\}

The JSON-serializable payload value. When encrypted, contains base64-encoded data.

###### task_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskcompletedresponse_attributes_activitytaskcompletedattributesresponse_task_id\}

Unique identifier for the activity task within the workflow.

###### chain_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskcompletedresponse_chain_run_id\}

Identifies one start of an execution. Shared by its continue-as-new, retry and reset runs, and by every sub-workflow below it. Starting the same execution ID again gives a new value.

###### continued_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskcompletedresponse_continued_run_id\}

Run ID of the execution this run continued from. Non-null for continue-as-new runs.

###### event_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskcompletedresponse_event_id\}

Unique identifier for this event instance.

###### event_timestamp \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskcompletedresponse_event_timestamp\}

Unix timestamp in nanoseconds when the event was created.

###### event_type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskcompletedresponse_event_type\}

Event type discriminator.

_Default Value:_ `"ACTIVITY_TASK_COMPLETED"`

###### first_execution_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskcompletedresponse_first_execution_run_id\}

Run ID of the first execution in this workflow chain. Equals workflow_run_id on a fresh start. Continue-as-new, retry and reset runs keep the original value.

###### parent_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskcompletedresponse_parent_workflow_exec_id\}

Execution ID of the parent workflow that initiated this execution. If this is a root workflow, this field is not set.

###### root_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskcompletedresponse_root_workflow_exec_id\}

Execution ID of the root workflow that initiated this execution chain.

###### schedule_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskcompletedresponse_schedule_id\}

Temporal schedule ID that triggered this execution, if any.

###### workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskcompletedresponse_workflow_exec_id\}

Execution ID of the workflow that emitted this event.

###### workflow_name \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskcompletedresponse_workflow_name\}

The registered name of the workflow that emitted this event.

###### workflow_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskcompletedresponse_workflow_run_id\}

Run ID of the workflow execution. Changes on continue-as-new while workflow_exec_id stays the same.

##### ActivityTaskRetryingResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskretryingresponse\}

Emitted when an activity task fails and will be retried.

Contains information about the failed attempt and the error that occurred.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### attributes \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskretryingresponse_attributes\}

Attributes for activity task retrying events.

##### ActivityTaskRetryingAttributes \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskretryingresponse_attributes_activitytaskretryingattributes\}

Attributes for activity task retrying events.

###### activity_name \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskretryingresponse_attributes_activitytaskretryingattributes_activity_name\}

The registered name of the activity being executed.

###### attempt \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskretryingresponse_attributes_activitytaskretryingattributes_attempt\}

The attempt number that failed (1-indexed).

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### failure \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskretryingresponse_attributes_activitytaskretryingattributes_failure\}

Represents an error or exception that occurred during execution.

##### Failure \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskretryingresponse_attributes_activitytaskretryingattributes_failure_failure\}

Represents an error or exception that occurred during execution.

###### message \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskretryingresponse_attributes_activitytaskretryingattributes_failure_failure_message\}

A human-readable description of the failure.

###### task_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskretryingresponse_attributes_activitytaskretryingattributes_task_id\}

Unique identifier for the activity task within the workflow.

###### chain_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskretryingresponse_chain_run_id\}

Identifies one start of an execution. Shared by its continue-as-new, retry and reset runs, and by every sub-workflow below it. Starting the same execution ID again gives a new value.

###### continued_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskretryingresponse_continued_run_id\}

Run ID of the execution this run continued from. Non-null for continue-as-new runs.

###### event_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskretryingresponse_event_id\}

Unique identifier for this event instance.

###### event_timestamp \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskretryingresponse_event_timestamp\}

Unix timestamp in nanoseconds when the event was created.

###### event_type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskretryingresponse_event_type\}

Event type discriminator.

_Default Value:_ `"ACTIVITY_TASK_RETRYING"`

###### first_execution_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskretryingresponse_first_execution_run_id\}

Run ID of the first execution in this workflow chain. Equals workflow_run_id on a fresh start. Continue-as-new, retry and reset runs keep the original value.

###### parent_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskretryingresponse_parent_workflow_exec_id\}

Execution ID of the parent workflow that initiated this execution. If this is a root workflow, this field is not set.

###### root_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskretryingresponse_root_workflow_exec_id\}

Execution ID of the root workflow that initiated this execution chain.

###### schedule_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskretryingresponse_schedule_id\}

Temporal schedule ID that triggered this execution, if any.

###### workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskretryingresponse_workflow_exec_id\}

Execution ID of the workflow that emitted this event.

###### workflow_name \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskretryingresponse_workflow_name\}

The registered name of the workflow that emitted this event.

###### workflow_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskretryingresponse_workflow_run_id\}

Run ID of the workflow execution. Changes on continue-as-new while workflow_exec_id stays the same.

##### ActivityTaskFailedResponse \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskfailedresponse\}

Emitted when an activity task fails after exhausting all retry attempts.

This is a terminal event indicating the activity could not complete successfully.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### attributes \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskfailedresponse_attributes\}

Attributes for activity task failed events (final failure after all retries).

##### ActivityTaskFailedAttributes \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskfailedresponse_attributes_activitytaskfailedattributes\}

Attributes for activity task failed events (final failure after all retries).

###### activity_name \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskfailedresponse_attributes_activitytaskfailedattributes_activity_name\}

The registered name of the activity being executed.

###### attempt \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskfailedresponse_attributes_activitytaskfailedattributes_attempt\}

The final attempt number that failed (1-indexed).

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### failure \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskfailedresponse_attributes_activitytaskfailedattributes_failure\}

Represents an error or exception that occurred during execution.

##### Failure \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskfailedresponse_attributes_activitytaskfailedattributes_failure_failure\}

Represents an error or exception that occurred during execution.

###### message \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskfailedresponse_attributes_activitytaskfailedattributes_failure_failure_message\}

A human-readable description of the failure.

###### task_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskfailedresponse_attributes_activitytaskfailedattributes_task_id\}

Unique identifier for the activity task within the workflow.

###### chain_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskfailedresponse_chain_run_id\}

Identifies one start of an execution. Shared by its continue-as-new, retry and reset runs, and by every sub-workflow below it. Starting the same execution ID again gives a new value.

###### continued_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskfailedresponse_continued_run_id\}

Run ID of the execution this run continued from. Non-null for continue-as-new runs.

###### event_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskfailedresponse_event_id\}

Unique identifier for this event instance.

###### event_timestamp \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskfailedresponse_event_timestamp\}

Unix timestamp in nanoseconds when the event was created.

###### event_type \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskfailedresponse_event_type\}

Event type discriminator.

_Default Value:_ `"ACTIVITY_TASK_FAILED"`

###### first_execution_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskfailedresponse_first_execution_run_id\}

Run ID of the first execution in this workflow chain. Equals workflow_run_id on a fresh start. Continue-as-new, retry and reset runs keep the original value.

###### parent_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskfailedresponse_parent_workflow_exec_id\}

Execution ID of the parent workflow that initiated this execution. If this is a root workflow, this field is not set.

###### root_workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskfailedresponse_root_workflow_exec_id\}

Execution ID of the root workflow that initiated this execution chain.

###### schedule_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskfailedresponse_schedule_id\}

Temporal schedule ID that triggered this execution, if any.

###### workflow_exec_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskfailedresponse_workflow_exec_id\}

Execution ID of the workflow that emitted this event.

###### workflow_name \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskfailedresponse_workflow_name\}

The registered name of the workflow that emitted this event.

###### workflow_run_id \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskfailedresponse_workflow_run_id\}

Run ID of the workflow execution. Changes on continue-as-new while workflow_exec_id stays the same.

###### next_cursor \{#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_next_cursor\}

Cursor for pagination.
