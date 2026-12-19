# Workflows Runs Endpoints

Workflows API - runs.

### Examples

Real world code examples

_List Runs_

**GET** /v1/workflows/runs

---

List Runs

### Parameters

application/json

##### workflow\_identifier

string|null

Filter by workflow name or id

##### root\_execution\_id

string|null

Filter by root execution id; returns the whole execution tree (the root and all its descendant sub-workflows).

##### search

string|null

Search by workflow name, display name, or ID

##### status

"RUNNING"|"COMPLETED"|"FAILED"|"CANCELED"|"TERMINATED"|"CONTINUED\_AS\_NEW"|"TIMED\_OUT"|"RETRYING\_AFTER\_ERROR"|array<"RUNNING"|"COMPLETED"|"FAILED"|"CANCELED"|"TERMINATED"|"CONTINUED\_AS\_NEW"|"TIMED\_OUT"|"RETRYING\_AFTER\_ERROR"\>|null

Filter by workflow status

##### deployment\_name

string|null

Filter by deployment name

##### sort\_by

"start\_time"|"end\_time"

Field to sort by

##### order

"asc"|"desc"

Sort direction

##### start\_time\_after

date-time|null

Include runs with start\_time >= value

##### start\_time\_before

date-time|null

Include runs with start\_time <= value

##### end\_time\_after

date-time|null

Include runs with end\_time >= value. Running executions (no end\_time) are excluded; use the status filter to include them.

##### end\_time\_before

date-time|null

Include runs with end\_time <= value. Running executions (no end\_time) are excluded; use the status filter to include them.

##### user\_id

string|null

Filter by user id. Use 'current' to filter by the authenticated user

##### workflow\_tags

array<string\>|null

Filter to runs of workflows tagged with all listed tags (AND).

##### include\_internal

boolean

Include runs of internal/technical workflows (e.g. parallel-execution)

##### page\_size

integer

Number of items per page

##### next\_page\_token

string|null

Token for the next page of results

##### search\_key

array<string\>|null

Filter executions by search key as repeated entries (max 3, AND'd together). 'key

' matches a similar value, 'key==

' matches the exact value, a bare 'key' matches executions that have the key set at all, and 'key==' matches executions whose value for the key is null.

200

Successful Response

##### executions

\*[array](https://docs.mistral.ai/api/endpoint/workflows/runs#operation-list_runs_v1_workflows_runs_get_responses_200_application-json_executions_workflowexecutionwithoutresultresponse)
<[WorkflowExecutionWithoutResultResponse](https://docs.mistral.ai/api/endpoint/workflows/runs#operation-list_runs_v1_workflows_runs_get_responses_200_application-json_executions_workflowexecutionwithoutresultresponse)
\>

A list of workflow executions

##### next\_page\_token

string|null

Token to use for fetching the next page of results. Null if this is the last page.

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
      const result = await mistral.workflows.runs.listRuns({});

      for await (const page of result) {
        console.log(page);
      }
    }

    run();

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.runs.list_runs(order="desc", include_internal=True, page_size=50)

        while res is not None:
            # Handle items

            res = res.next()

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.runs.list_runs(order="desc", include_internal=True, page_size=50)

        while res is not None:
            # Handle items

            res = res.next()

    curl https://api.mistral.ai/v1/workflows/runs \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/workflows/runs \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "executions": [\
        {\
          "end_time": null,\
          "execution_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "root_execution_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "start_time": "2025-12-17T10:25:07.818693Z",\
          "status": "RUNNING",\
          "workflow_name": "support-workflow"\
        }\
      ]
    }

    {
      "executions": [\
        {\
          "end_time": null,\
          "execution_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "root_execution_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "start_time": "2025-12-17T10:25:07.818693Z",\
          "status": "RUNNING",\
          "workflow_name": "support-workflow"\
        }\
      ]
    }

_Get Run_

**GET** /v1/workflows/runs/{run\_id}

---

Get Run

### Parameters

application/json

##### run\_id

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
      const result = await mistral.workflows.runs.getRun({
        runId: "553b071e-3d04-46aa-aa9a-0fca61dc60fa",
      });

      console.log(result);
    }

    run();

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.runs.get_run(run_id="553b071e-3d04-46aa-aa9a-0fca61dc60fa")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.runs.get_run(run_id="553b071e-3d04-46aa-aa9a-0fca61dc60fa")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/runs/{run_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/workflows/runs/{run_id} \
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

_Get Run History_

**GET** /v1/workflows/runs/{run\_id}/history

---

Get Run History

### Parameters

application/json

##### run\_id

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
      const result = await mistral.workflows.runs.getRunHistory({
        runId: "f7296489-0212-4239-9e35-12fabfe8cd11",
      });

      console.log(result);
    }

    run();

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.runs.get_run_history(run_id="f7296489-0212-4239-9e35-12fabfe8cd11", decode_payloads=True)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.runs.get_run_history(run_id="f7296489-0212-4239-9e35-12fabfe8cd11", decode_payloads=True)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/runs/{run_id}/history \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/workflows/runs/{run_id}/history \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    null

    null
