# Workflows Events Endpoints

Workflows API - events.

### Examples

Real world code examples

_Get Stream Events_

**GET** /v1/workflows/events/stream

---

Stream workflow events as Server-Sent Events (SSE).

One of `root_workflow_exec_id`, `parent_workflow_exec_id` or `workflow_exec_id` is required.

### Parameters

application/json

##### scope

"activity"|"workflow"|"\*"

##### activity\_name

string

##### activity\_id

string

##### workflow\_name

string

##### workflow\_exec\_id

string

##### root\_workflow\_exec\_id

string

##### parent\_workflow\_exec\_id

string

##### stream

string

##### start\_seq

integer

##### metadata\_filters

map<any\>|null

##### workflow\_event\_types

array<"WORKFLOW\_EXECUTION\_STARTED"|"WORKFLOW\_EXECUTION\_COMPLETED"|"WORKFLOW\_EXECUTION\_FAILED"|"WORKFLOW\_EXECUTION\_CANCELED"|"WORKFLOW\_EXECUTION\_CONTINUED\_AS\_NEW"|"WORKFLOW\_TASK\_TIMED\_OUT"|"WORKFLOW\_TASK\_FAILED"|"CUSTOM\_TASK\_STARTED"|"CUSTOM\_TASK\_IN\_PROGRESS"|"CUSTOM\_TASK\_COMPLETED"|"CUSTOM\_TASK\_FAILED"|"CUSTOM\_TASK\_TIMED\_OUT"|"CUSTOM\_TASK\_CANCELED"|"ACTIVITY\_TASK\_STARTED"|"ACTIVITY\_TASK\_COMPLETED"|"ACTIVITY\_TASK\_RETRYING"|"ACTIVITY\_TASK\_FAILED"\>|null

##### last-event-id

string|null

200

Response Type

[event-stream](https://docs.mistral.ai/api/endpoint/workflows/events#operation-get_stream_events_v1_workflows_events_stream_get_responses_responsebody)
<[ResponseBody](https://docs.mistral.ai/api/endpoint/workflows/events#operation-get_stream_events_v1_workflows_events_stream_get_responses_responsebody)
\>

Stream of Server-Sent Events (SSE)

#### ResponseBody

{object}

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/workflows/events/stream \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/workflows/events/stream \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    null

    null

_Get Workflow Events_

**GET** /v1/workflows/events/list

---

Get Workflow Events

### Parameters

application/json

##### root\_workflow\_exec\_id

string|null

Execution ID of the root workflow that initiated this execution chain.

##### workflow\_exec\_id

string|null

Execution ID of the workflow that emitted this event.

##### workflow\_run\_id

string|null

Run ID of the workflow that emitted this event.

##### limit

integer

Maximum number of events to return.

##### cursor

string|null

Cursor for pagination.

200

Successful Response

##### events

\*array<[WorkflowExecutionStartedResponse](https://docs.mistral.ai/api/endpoint/workflows/events#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionstartedresponse)
|[WorkflowExecutionCompletedResponse](https://docs.mistral.ai/api/endpoint/workflows/events#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncompletedresponse)
|[WorkflowExecutionFailedResponse](https://docs.mistral.ai/api/endpoint/workflows/events#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutionfailedresponse)
|[WorkflowExecutionCanceledResponse](https://docs.mistral.ai/api/endpoint/workflows/events#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncanceledresponse)
|[WorkflowExecutionContinuedAsNewResponse](https://docs.mistral.ai/api/endpoint/workflows/events#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowexecutioncontinuedasnewresponse)
|[WorkflowTaskTimedOutResponse](https://docs.mistral.ai/api/endpoint/workflows/events#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtasktimedoutresponse)
|[WorkflowTaskFailedResponse](https://docs.mistral.ai/api/endpoint/workflows/events#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_workflowtaskfailedresponse)
|[CustomTaskStartedResponse](https://docs.mistral.ai/api/endpoint/workflows/events#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskstartedresponse)
|[CustomTaskInProgressResponse](https://docs.mistral.ai/api/endpoint/workflows/events#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskinprogressresponse)
|[CustomTaskCompletedResponse](https://docs.mistral.ai/api/endpoint/workflows/events#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcompletedresponse)
|[CustomTaskFailedResponse](https://docs.mistral.ai/api/endpoint/workflows/events#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskfailedresponse)
|[CustomTaskTimedOutResponse](https://docs.mistral.ai/api/endpoint/workflows/events#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtasktimedoutresponse)
|[CustomTaskCanceledResponse](https://docs.mistral.ai/api/endpoint/workflows/events#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_customtaskcanceledresponse)
|[ActivityTaskStartedResponse](https://docs.mistral.ai/api/endpoint/workflows/events#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskstartedresponse)
|[ActivityTaskCompletedResponse](https://docs.mistral.ai/api/endpoint/workflows/events#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskcompletedresponse)
|[ActivityTaskRetryingResponse](https://docs.mistral.ai/api/endpoint/workflows/events#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskretryingresponse)
|[ActivityTaskFailedResponse](https://docs.mistral.ai/api/endpoint/workflows/events#operation-get_workflow_events_v1_workflows_events_list_get_responses_200_application-json_events_activitytaskfailedresponse)
\>

List of workflow events.

##### next\_cursor

string|null

Cursor for pagination.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/workflows/events/list \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/workflows/events/list \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "events": [\
        {\
          "attributes": {\
            "input": {\
              "value": "approved"\
            },\
            "task_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
            "workflow_name": "support-workflow"\
          },\
          "event_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "event_timestamp": 87,\
          "parent_workflow_exec_id": null,\
          "root_workflow_exec_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "workflow_exec_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "workflow_name": "support-workflow",\
          "workflow_run_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ]
    }

    {
      "events": [\
        {\
          "attributes": {\
            "input": {\
              "value": "approved"\
            },\
            "task_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
            "workflow_name": "support-workflow"\
          },\
          "event_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "event_timestamp": 87,\
          "parent_workflow_exec_id": null,\
          "root_workflow_exec_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "workflow_exec_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "workflow_name": "support-workflow",\
          "workflow_run_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ]
    }
