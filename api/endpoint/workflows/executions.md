# Workflows Executions Endpoints

Workflows API - executions.

### Examples

Real world code examples

_Get Workflow Execution_

**GET** /v1/workflows/executions/{execution\_id}

---

Get Workflow Execution

### Parameters

application/json

##### execution\_id

\*string

##### include\_search\_keys

boolean

Include the execution's search keys (metadata) in the response.

200

Successful Response

##### deployment\_name

string|null

The name of the deployment that ran this execution

##### end\_time

\*date-time|null

The end time of the workflow execution, if available

##### execution\_id

\*string

The ID of the workflow execution

##### parent\_execution\_id

string|null

The parent execution ID of the workflow execution

##### result

\*any|null

The result of the workflow execution, if available

##### root\_execution\_id

\*string

The root execution ID of the workflow execution

##### run\_id

string|null

The unique run identifier (database UUID)

##### search\_keys

map<string|null\>|null

The execution's search keys (metadata), if requested via include\_search\_keys.

##### start\_time

\*date-time

The start time of the workflow execution

##### status

\*"RUNNING"|"COMPLETED"|"FAILED"|"CANCELED"|"TERMINATED"|"CONTINUED\_AS\_NEW"|"TIMED\_OUT"|"RETRYING\_AFTER\_ERROR"

The status of the workflow execution

##### total\_duration\_ms

integer|null

The total duration of the trace in milliseconds

##### user\_id

string|null

The ID of the user who triggered the execution

##### workflow\_id

string|null

The ID of the workflow

##### workflow\_name

\*string

The name of the workflow

#### Playground

Test the endpoints **live**

TypeScript

Python

cURL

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.executions.get_workflow_execution(execution_id="<id>", include_search_keys=False)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.executions.get_workflow_execution(execution_id="<id>", include_search_keys=False)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/executions/{execution_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/workflows/executions/{execution_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "end_time": null,
      "execution_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "result": null,
      "root_execution_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "start_time": "2025-12-17T10:25:07.818693Z",
      "status": "RUNNING",
      "workflow_name": "support-workflow"
    }

    {
      "end_time": null,
      "execution_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "result": null,
      "root_execution_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "start_time": "2025-12-17T10:25:07.818693Z",
      "status": "RUNNING",
      "workflow_name": "support-workflow"
    }

_Get Workflow Execution History_

**GET** /v1/workflows/executions/{execution\_id}/history

---

Get Workflow Execution History

### Parameters

application/json

##### execution\_id

\*string

##### decode\_payloads

boolean

200

Response Type

any

Successful Response

#### Playground

Test the endpoints **live**

TypeScript

Python

cURL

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.executions.get_workflow_execution_history(execution_id="<id>", decode_payloads=True)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.executions.get_workflow_execution_history(execution_id="<id>", decode_payloads=True)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/history \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/history \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    null

    null

_Signal Workflow Execution_

**POST** /v1/workflows/executions/{execution\_id}/signals

---

Signal Workflow Execution

### Parameters

application/json

##### execution\_id

\*string

### Request Body

application/json

##### input

[NetworkEncodedInput](https://docs.mistral.ai/api/endpoint/workflows/executions#operation-signal_workflow_execution_v1_workflows_executions_execution_id_signals_post_request_input_networkencodedinput)
|map<any\>|null

Input data for the signal, matching its schema

##### name

\*string

The name of the signal to send

202

Successful Response

##### message

string

_Default Value:_ `"Signal accepted"`

#### Playground

Test the endpoints **live**

TypeScript

Python

cURL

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.executions.signal_workflow_execution(execution_id="<id>", name="<value>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.executions.signal_workflow_execution(execution_id="<id>", name="<value>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/signals \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "name": "approve"
    }'

    curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/signals \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "name": "approve"
    }'

202

    {}

    {}

_Query Workflow Execution_

**POST** /v1/workflows/executions/{execution\_id}/queries

---

Query Workflow Execution

### Parameters

application/json

##### execution\_id

\*string

### Request Body

application/json

##### input

[NetworkEncodedInput](https://docs.mistral.ai/api/endpoint/workflows/executions#operation-query_workflow_execution_v1_workflows_executions_execution_id_queries_post_request_input_networkencodedinput)
|map<any\>|null

Input data for the query, matching its schema

##### name

\*string

The name of the query to request

200

Successful Response

##### query\_name

\*string

##### result

\*any

The result of the Query workflow call

#### Playground

Test the endpoints **live**

TypeScript

Python

cURL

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.executions.query_workflow_execution(execution_id="<id>", name="<value>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.executions.query_workflow_execution(execution_id="<id>", name="<value>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/queries \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "name": "get_progress"
    }'

    curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/queries \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "name": "get_progress"
    }'

200

    {
      "query_name": "status",
      "result": null
    }

    {
      "query_name": "status",
      "result": null
    }

_Terminate Workflow Execution_

**POST** /v1/workflows/executions/{execution\_id}/terminate

---

Terminate Workflow Execution

### Parameters

application/json

##### execution\_id

\*string

#### Playground

Test the endpoints **live**

TypeScript

Python

cURL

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        mistral.workflows.executions.terminate_workflow_execution(execution_id="<id>")

        # Use the SDK ...

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        mistral.workflows.executions.terminate_workflow_execution(execution_id="<id>")

        # Use the SDK ...

    curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/terminate \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/terminate \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

_Batch Terminate Workflow Executions_

**POST** /v1/workflows/executions/terminate

---

Batch Terminate Workflow Executions

### Request Body

application/json

##### execution\_ids

\*array<string\>

List of execution IDs to process

200

Successful Response

##### results

[map](https://docs.mistral.ai/api/endpoint/workflows/executions#operation-batch_terminate_workflow_executions_v1_workflows_executions_terminate_post_responses_200_application-json_results_batchexecutionresult)
<[BatchExecutionResult](https://docs.mistral.ai/api/endpoint/workflows/executions#operation-batch_terminate_workflow_executions_v1_workflows_executions_terminate_post_responses_200_application-json_results_batchexecutionresult)
\>

Mapping of execution\_id to result with status and optional error message

#### Playground

Test the endpoints **live**

TypeScript

Python

cURL

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.workflows.executions.batchTerminateWorkflowExecutions({
        executionIds: [\
          "<value 1>",\
          "<value 2>",\
        ],
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.workflows.executions.batchTerminateWorkflowExecutions({
        executionIds: [\
          "<value 1>",\
          "<value 2>",\
        ],
      });

      console.log(result);
    }

    run();

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.executions.batch_terminate_workflow_executions(execution_ids=[\
            "<value 1>",\
            "<value 2>",\
        ])

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.executions.batch_terminate_workflow_executions(execution_ids=[\
            "<value 1>",\
            "<value 2>",\
        ])

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/executions/terminate \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "execution_ids": [\
        "approved"\
      ]
    }'

    curl https://api.mistral.ai/v1/workflows/executions/terminate \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "execution_ids": [\
        "approved"\
      ]
    }'

200

    {}

    {}

_Cancel Workflow Execution_

**POST** /v1/workflows/executions/{execution\_id}/cancel

---

Cancel Workflow Execution

### Parameters

application/json

##### execution\_id

\*string

#### Playground

Test the endpoints **live**

TypeScript

Python

cURL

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        mistral.workflows.executions.cancel_workflow_execution(execution_id="<id>")

        # Use the SDK ...

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        mistral.workflows.executions.cancel_workflow_execution(execution_id="<id>")

        # Use the SDK ...

    curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/cancel \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/cancel \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

_Batch Cancel Workflow Executions_

**POST** /v1/workflows/executions/cancel

---

Batch Cancel Workflow Executions

### Request Body

application/json

##### execution\_ids

\*array<string\>

List of execution IDs to process

200

Successful Response

##### results

[map](https://docs.mistral.ai/api/endpoint/workflows/executions#operation-batch_cancel_workflow_executions_v1_workflows_executions_cancel_post_responses_200_application-json_results_batchexecutionresult)
<[BatchExecutionResult](https://docs.mistral.ai/api/endpoint/workflows/executions#operation-batch_cancel_workflow_executions_v1_workflows_executions_cancel_post_responses_200_application-json_results_batchexecutionresult)
\>

Mapping of execution\_id to result with status and optional error message

#### Playground

Test the endpoints **live**

TypeScript

Python

cURL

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.executions.batch_cancel_workflow_executions(execution_ids=[])

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.executions.batch_cancel_workflow_executions(execution_ids=[])

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/executions/cancel \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "execution_ids": [\
        "approved"\
      ]
    }'

    curl https://api.mistral.ai/v1/workflows/executions/cancel \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "execution_ids": [\
        "approved"\
      ]
    }'

200

    {}

    {}

_Reset Workflow_

**POST** /v1/workflows/executions/{execution\_id}/reset

---

Reset Workflow

### Parameters

application/json

##### execution\_id

\*string

### Request Body

application/json

##### event\_id

\*integer

The event ID to reset the workflow execution to

##### exclude\_signals

boolean

_Default Value:_ `false`

Whether to exclude signals that happened after the reset point

##### exclude\_updates

boolean

_Default Value:_ `false`

Whether to exclude updates that happened after the reset point

##### reason

string|null

Reason for resetting the workflow execution

#### Playground

Test the endpoints **live**

TypeScript

Python

cURL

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        mistral.workflows.executions.reset_workflow(execution_id="<id>", event_id=24149, exclude_signals=False, exclude_updates=False)

        # Use the SDK ...

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        mistral.workflows.executions.reset_workflow(execution_id="<id>", event_id=24149, exclude_signals=False, exclude_updates=False)

        # Use the SDK ...

    curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/reset \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "event_id": 87
    }'

    curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/reset \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "event_id": 87
    }'

_Update Workflow Execution_

**POST** /v1/workflows/executions/{execution\_id}/updates

---

Update Workflow Execution

### Parameters

application/json

##### execution\_id

\*string

### Request Body

application/json

##### input

[NetworkEncodedInput](https://docs.mistral.ai/api/endpoint/workflows/executions#operation-update_workflow_execution_v1_workflows_executions_execution_id_updates_post_request_input_networkencodedinput)
|map<any\>|null

Input data for the update, matching its schema

##### name

\*string

The name of the update to request

200

Successful Response

##### result

\*any

The result of the Update workflow call

##### update\_name

\*string

#### Playground

Test the endpoints **live**

TypeScript

Python

cURL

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.executions.update_workflow_execution(execution_id="<id>", name="<value>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.executions.update_workflow_execution(execution_id="<id>", name="<value>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/updates \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "name": "status_update"
    }'

    curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/updates \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "name": "status_update"
    }'

200

    {
      "result": null,
      "update_name": "status_update"
    }

    {
      "result": null,
      "update_name": "status_update"
    }

_Get Workflow Execution Trace Info_

**GET** /v1/workflows/executions/{execution\_id}/trace/info

---

Get Workflow Execution Trace Info

### Parameters

application/json

##### execution\_id

\*string

200

Successful Response

##### has\_trace\_data

boolean

_Default Value:_ `false`

Whether trace data is available in the trace backend for this execution

##### otel\_trace\_id

string|null

The ID of the trace, if available

#### Playground

Test the endpoints **live**

TypeScript

Python

cURL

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.executions.get_workflow_execution_trace_info(execution_id="<id>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.executions.get_workflow_execution_trace_info(execution_id="<id>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/trace/info \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/trace/info \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {}

    {}

_Get Workflow Execution Trace Otel_

**GET** /v1/workflows/executions/{execution\_id}/trace/otel

---

Get Workflow Execution Trace Otel

### Parameters

application/json

##### execution\_id

\*string

200

Successful Response

##### data\_source

\*string

The data source of the trace

##### deployment\_name

string|null

The name of the deployment that ran this execution

##### end\_time

\*date-time|null

The end time of the workflow execution, if available

##### execution\_id

\*string

The ID of the workflow execution

##### otel\_trace\_data

[TempoGetTraceResponse](https://docs.mistral.ai/api/endpoint/workflows/executions#operation-get_workflow_execution_trace_otel_responses_200_application-json_otel_trace_data_tempogettraceresponse)
|null

Trace response in OpenTelemetry format.

This is the unified trace format used across all trace providers (Tempo, ClickHouse, etc.). Regardless of the underlying backend, all trace data is normalized to this Tempo-compatible OpenTelemetry format to ensure consistency in the API response structure.

##### otel\_trace\_id

string|null

The ID of the trace

##### parent\_execution\_id

string|null

The parent execution ID of the workflow execution

##### result

\*any|null

The result of the workflow execution, if available

##### root\_execution\_id

\*string

The root execution ID of the workflow execution

##### run\_id

string|null

The unique run identifier (database UUID)

##### search\_keys

map<string|null\>|null

The execution's search keys (metadata), if requested via include\_search\_keys.

##### start\_time

\*date-time

The start time of the workflow execution

##### status

\*"RUNNING"|"COMPLETED"|"FAILED"|"CANCELED"|"TERMINATED"|"CONTINUED\_AS\_NEW"|"TIMED\_OUT"|"RETRYING\_AFTER\_ERROR"

The status of the workflow execution

##### total\_duration\_ms

integer|null

The total duration of the trace in milliseconds

##### user\_id

string|null

The ID of the user who triggered the execution

##### workflow\_id

string|null

The ID of the workflow

##### workflow\_name

\*string

The name of the workflow

#### Playground

Test the endpoints **live**

TypeScript

Python

cURL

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.executions.get_workflow_execution_trace_otel(execution_id="<id>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.executions.get_workflow_execution_trace_otel(execution_id="<id>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/trace/otel \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/trace/otel \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "data_source": "workflow-trace",
      "end_time": null,
      "execution_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "result": null,
      "root_execution_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "start_time": "2025-12-17T10:25:07.818693Z",
      "status": "RUNNING",
      "workflow_name": "support-workflow"
    }

    {
      "data_source": "workflow-trace",
      "end_time": null,
      "execution_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "result": null,
      "root_execution_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "start_time": "2025-12-17T10:25:07.818693Z",
      "status": "RUNNING",
      "workflow_name": "support-workflow"
    }

_Get Workflow Execution Trace Summary_

**GET** /v1/workflows/executions/{execution\_id}/trace/summary

---

Get Workflow Execution Trace Summary

### Parameters

application/json

##### execution\_id

\*string

200

Successful Response

##### deployment\_name

string|null

The name of the deployment that ran this execution

##### end\_time

\*date-time|null

The end time of the workflow execution, if available

##### execution\_id

\*string

The ID of the workflow execution

##### parent\_execution\_id

string|null

The parent execution ID of the workflow execution

##### result

\*any|null

The result of the workflow execution, if available

##### root\_execution\_id

\*string

The root execution ID of the workflow execution

##### run\_id

string|null

The unique run identifier (database UUID)

##### search\_keys

map<string|null\>|null

The execution's search keys (metadata), if requested via include\_search\_keys.

##### span\_tree

[WorkflowExecutionTraceSummarySpan](https://docs.mistral.ai/api/endpoint/workflows/executions#operation-get_workflow_execution_trace_summary_responses_200_application-json_span_tree_workflowexecutiontracesummaryspan)
|null

The root span of the trace

##### start\_time

\*date-time

The start time of the workflow execution

##### status

\*"RUNNING"|"COMPLETED"|"FAILED"|"CANCELED"|"TERMINATED"|"CONTINUED\_AS\_NEW"|"TIMED\_OUT"|"RETRYING\_AFTER\_ERROR"

The status of the workflow execution

##### total\_duration\_ms

integer|null

The total duration of the trace in milliseconds

##### user\_id

string|null

The ID of the user who triggered the execution

##### workflow\_id

string|null

The ID of the workflow

##### workflow\_name

\*string

The name of the workflow

#### Playground

Test the endpoints **live**

TypeScript

Python

cURL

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.executions.get_workflow_execution_trace_summary(execution_id="<id>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.executions.get_workflow_execution_trace_summary(execution_id="<id>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/trace/summary \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/trace/summary \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "end_time": null,
      "execution_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "result": null,
      "root_execution_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "start_time": "2025-12-17T10:25:07.818693Z",
      "status": "RUNNING",
      "workflow_name": "support-workflow"
    }

    {
      "end_time": null,
      "execution_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "result": null,
      "root_execution_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "start_time": "2025-12-17T10:25:07.818693Z",
      "status": "RUNNING",
      "workflow_name": "support-workflow"
    }

_Get Workflow Execution Trace Events_

**GET** /v1/workflows/executions/{execution\_id}/trace/events

---

Get Workflow Execution Trace Events

### Parameters

application/json

##### execution\_id

\*string

##### merge\_same\_id\_events

boolean

##### include\_internal\_events

boolean

200

Successful Response

##### deployment\_name

string|null

The name of the deployment that ran this execution

##### end\_time

\*date-time|null

The end time of the workflow execution, if available

##### events

array<[WorkflowExecutionTraceEvent](https://docs.mistral.ai/api/endpoint/workflows/executions#operation-get_workflow_execution_trace_events_responses_200_application-json_events_workflowexecutiontraceevent)
|[WorkflowExecutionProgressTraceEvent](https://docs.mistral.ai/api/endpoint/workflows/executions#operation-get_workflow_execution_trace_events_responses_200_application-json_events_workflowexecutionprogresstraceevent)
\>

The events of the workflow execution

##### execution\_id

\*string

The ID of the workflow execution

##### parent\_execution\_id

string|null

The parent execution ID of the workflow execution

##### result

\*any|null

The result of the workflow execution, if available

##### root\_execution\_id

\*string

The root execution ID of the workflow execution

##### run\_id

string|null

The unique run identifier (database UUID)

##### search\_keys

map<string|null\>|null

The execution's search keys (metadata), if requested via include\_search\_keys.

##### start\_time

\*date-time

The start time of the workflow execution

##### status

\*"RUNNING"|"COMPLETED"|"FAILED"|"CANCELED"|"TERMINATED"|"CONTINUED\_AS\_NEW"|"TIMED\_OUT"|"RETRYING\_AFTER\_ERROR"

The status of the workflow execution

##### total\_duration\_ms

integer|null

The total duration of the trace in milliseconds

##### user\_id

string|null

The ID of the user who triggered the execution

##### workflow\_id

string|null

The ID of the workflow

##### workflow\_name

\*string

The name of the workflow

#### Playground

Test the endpoints **live**

TypeScript

Python

cURL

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.executions.get_workflow_execution_trace_events(execution_id="<id>", merge_same_id_events=False, include_internal_events=False)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.executions.get_workflow_execution_trace_events(execution_id="<id>", merge_same_id_events=False, include_internal_events=False)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/trace/events \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/trace/events \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "end_time": null,
      "execution_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "result": null,
      "root_execution_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "start_time": "2025-12-17T10:25:07.818693Z",
      "status": "RUNNING",
      "workflow_name": "support-workflow"
    }

    {
      "end_time": null,
      "execution_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "result": null,
      "root_execution_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "start_time": "2025-12-17T10:25:07.818693Z",
      "status": "RUNNING",
      "workflow_name": "support-workflow"
    }

_Stream_

**GET** /v1/workflows/executions/{execution\_id}/stream

---

Stream

### Parameters

application/json

##### execution\_id

\*string

##### event\_source

"DATABASE"|"LIVE"|"HYBRID"

##### last\_event\_id

string|null

200

Response Type

[event-stream](https://docs.mistral.ai/api/endpoint/workflows/executions#operation-stream_v1_workflows_executions_execution_id_stream_get_responses_responsebody)
<[ResponseBody](https://docs.mistral.ai/api/endpoint/workflows/executions#operation-stream_v1_workflows_executions_execution_id_stream_get_responses_responsebody)
\>

Stream of Server-Sent Events (SSE)

#### ResponseBody

{object}

#### Playground

Test the endpoints **live**

TypeScript

Python

cURL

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

V2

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

    curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/stream \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/stream \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    null

    null

_Get Workflow Execution Logs_

**GET** /v1/workflows/executions/{execution\_id}/logs

---

Retrieve logs for a workflow execution.

Use `after`/`before`/`order` on the first request to set the time range and sort order; for the next pages pass the `cursor` from the previous response (it remembers the range and order).

### Parameters

application/json

##### execution\_id

\*string

##### run\_id

string|null

Filter logs by workflow run ID

##### activity\_id

string|null

Filter logs by activity ID

##### after

date-time|null

Only return logs at or after this timestamp

##### before

date-time|null

Only return logs before this timestamp

##### order

"asc"|"desc"

First-page sort order: 'asc' (oldest first) or 'desc'. Ignored when `cursor` is set.

##### cursor

string|null

Pagination cursor from a previous response's `next_cursor`; carries the window and order

##### limit

integer

Maximum number of logs to return

200

Successful Response

##### next\_cursor

string|null

##### results

\*[array](https://docs.mistral.ai/api/endpoint/workflows/executions#operation-get_workflow_execution_logs_responses_200_application-json_results_executionlogrecord)
<[ExecutionLogRecord](https://docs.mistral.ai/api/endpoint/workflows/executions#operation-get_workflow_execution_logs_responses_200_application-json_results_executionlogrecord)
\>

#### Playground

Test the endpoints **live**

TypeScript

Python

cURL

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.executions.get_workflow_execution_logs(execution_id="<id>", order="asc", limit=50)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.executions.get_workflow_execution_logs(execution_id="<id>", order="asc", limit=50)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/logs \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/logs \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "results": [\
        {\
          "body": "ipsum eiusmod",\
          "log_attributes": [\
            "consequat do"\
          ],\
          "severity_text": "reprehenderit ut dolore",\
          "span_id": "occaecat dolor sit",\
          "timestamp": "2025-12-17T10:25:07.818693Z",\
          "trace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ]
    }

    {
      "results": [\
        {\
          "body": "ipsum eiusmod",\
          "log_attributes": [\
            "consequat do"\
          ],\
          "severity_text": "reprehenderit ut dolore",\
          "span_id": "occaecat dolor sit",\
          "timestamp": "2025-12-17T10:25:07.818693Z",\
          "trace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ]
    }

_Stream Workflow Execution Logs_

**GET** /v1/workflows/executions/{execution\_id}/logs/stream

---

Stream logs for a workflow execution via SSE.

Resume cursor comes from the `Last-Event-ID` header or `last_event_id` query param (header wins) and takes precedence over `after`; omit all to tail from the execution start.

### Parameters

application/json

##### execution\_id

\*string

##### run\_id

string|null

Filter logs by workflow run ID

##### activity\_id

string|null

Filter logs by activity ID

##### after

date-time|null

Start a fresh stream at this timestamp (ignored when resuming via last\_event\_id)

##### last\_event\_id

string|null

Resume from this cursor (a prior response's SSE id)

##### Last-Event-ID

string|null

Resume from this cursor (a prior response's SSE id). Takes precedence over the query parameter.

200

Response Type

[event-stream](https://docs.mistral.ai/api/endpoint/workflows/executions#operation-stream_workflow_execution_logs_responses_responsebody)
<[ResponseBody](https://docs.mistral.ai/api/endpoint/workflows/executions#operation-stream_workflow_execution_logs_responses_responsebody)
\>

Stream of Server-Sent Events (SSE): `log` events carry an ExecutionLogRecord; `error` events carry a StreamError payload.

#### ResponseBody

{object}

#### Playground

Test the endpoints **live**

TypeScript

Python

cURL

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

V2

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

    curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/logs/stream \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/workflows/executions/{execution_id}/logs/stream \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    null

    null
