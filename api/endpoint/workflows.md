# Workflows Endpoints

Workflows API.

### Examples

Real world code examples

_Get Workflows_

**GET** /v1/workflows

---

Get Workflows

### Parameters

application/json

##### status

"RUNNING"|"COMPLETED"|"FAILED"|"CANCELED"|"TERMINATED"|"CONTINUED\_AS\_NEW"|"TIMED\_OUT"|"RETRYING\_AFTER\_ERROR"|array<"RUNNING"|"COMPLETED"|"FAILED"|"CANCELED"|"TERMINATED"|"CONTINUED\_AS\_NEW"|"TIMED\_OUT"|"RETRYING\_AFTER\_ERROR"\>|null

Filter by workflow status

##### include\_shared

boolean

Whether to include shared workflows

##### available\_in\_chat\_assistant

boolean|null

Whether to only return workflows available in chat assistant

##### deployment\_name

array<string\>|null

Filter by deployment name(s)

##### deployment\_status

"active"|"inactive"

Filter by deployment activity. active=only active, inactive=only inactive, None=no filter

##### archived

boolean|null

Filter by archived state. False=exclude archived, True=only archived, None=include all

##### tags

array<string\>|null

Filter to workflows tagged with all listed tags (AND).

##### order

"asc"|"desc"

Sort direction

##### cursor

string|null

The cursor for pagination

##### limit

integer

The maximum number of workflows to return

##### active\_only

boolean

Deprecated: use deployment\_status instead

##### search

string|null

Fuzzy search query for workflow name, display name, description, or ID

200

Successful Response

##### next\_cursor

\*string|null

##### workflows

\*[array](https://docs.mistral.ai/api/endpoint/workflows#operation-get_workflows_v1_workflows_get_responses_200_application-json_workflows_workflowbasicdefinition)
<[WorkflowBasicDefinition](https://docs.mistral.ai/api/endpoint/workflows#operation-get_workflows_v1_workflows_get_responses_200_application-json_workflows_workflowbasicdefinition)
\>

A list of workflows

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
      const result = await mistral.workflows.getWorkflows({});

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
      const result = await mistral.workflows.getWorkflows({});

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

        res = mistral.workflows.get_workflows(include_shared=True, order="asc", limit=50, active_only=False)

        while res is not None:
            # Handle items

            res = res.next()

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.get_workflows(include_shared=True, order="asc", limit=50, active_only=False)

        while res is not None:
            # Handle items

            res = res.next()

    curl https://api.mistral.ai/v1/workflows \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/workflows \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "next_cursor": null,
      "workflows": [\
        {\
          "archived": "false",\
          "display_name": "My workflow",\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "name": "My resource"\
        }\
      ]
    }

    {
      "next_cursor": null,
      "workflows": [\
        {\
          "archived": "false",\
          "display_name": "My workflow",\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "name": "My resource"\
        }\
      ]
    }

_Get Workflow Registrations_

**GET** /v1/workflows/registrations

---

Get Workflow Registrations

### Parameters

application/json

##### workflow\_id

string|null

The workflow ID to filter by

##### active\_only

boolean

Whether to only return active workflows versions

##### include\_shared

boolean

Whether to include shared workflow versions

##### workflow\_name

string|null

Exact workflow name to filter by

##### workflow\_search

string|null

The workflow name to filter by

##### archived

boolean|null

Filter by archived state. False=exclude archived, True=only archived, None=include all

##### with\_workflow

boolean

Whether to include the workflow definition

##### available\_in\_chat\_assistant

boolean|null

Whether to only return workflows available in chat assistant

##### limit

integer

The maximum number of workflows versions to return

##### cursor

string|null

The cursor for pagination

200

Successful Response

##### next\_cursor

\*string|null

##### workflow\_registrations

\*[array](https://docs.mistral.ai/api/endpoint/workflows#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration)
<[WorkflowRegistration](https://docs.mistral.ai/api/endpoint/workflows#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration)
\>

A list of workflow registrations

##### workflow\_versions

\*[array](https://docs.mistral.ai/api/endpoint/workflows#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration)
<[WorkflowRegistration](https://docs.mistral.ai/api/endpoint/workflows#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration)
\>

A list of workflow registrations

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
      const result = await mistral.workflows.getWorkflowRegistrations({});

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.workflows.getWorkflowRegistrations({});

      console.log(result);
    }

    run();

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.get_workflow_registrations(active_only=False, include_shared=True, with_workflow=False, limit=50)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.get_workflow_registrations(active_only=False, include_shared=True, with_workflow=False, limit=50)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/registrations \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/workflows/registrations \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "next_cursor": null,
      "workflow_registrations": [\
        {\
          "definition": {\
            "input_schema": [\
              null\
            ]\
          },\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "workflow_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ],
      "workflow_versions": [\
        {\
          "definition": {\
            "input_schema": [\
              null\
            ]\
          },\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "workflow_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ]
    }

    {
      "next_cursor": null,
      "workflow_registrations": [\
        {\
          "definition": {\
            "input_schema": [\
              null\
            ]\
          },\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "workflow_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ],
      "workflow_versions": [\
        {\
          "definition": {\
            "input_schema": [\
              null\
            ]\
          },\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "workflow_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ]
    }

_Execute Workflow_

**POST** /v1/workflows/{workflow\_identifier}/execute

---

Execute Workflow

### Parameters

application/json

##### workflow\_identifier

\*string

### Request Body

application/json

##### custom\_tracing\_attributes

map<string\>|null

##### deployment\_name

string|null

Name of the deployment to route this execution to

##### execution\_id

string|null

Allows you to specify a custom execution ID. If not provided, a random ID will be generated.

##### extensions

map<any\>|null

Plugin-specific data to propagate into WorkflowContext.extensions at execution time.

##### force\_new\_trace

boolean

_Default Value:_ `false`

If true, ignore the caller's trace context and start a new, independent trace for this execution instead of joining the caller's trace.

##### input

any|null

The input to the workflow. This should be a dictionary or a BaseModel that matches the workflow's input schema.

##### timeout\_seconds

number|null

Maximum time to wait for completion when wait\_for\_result is true.

##### traceparent

string|null

W3C trace context to join this execution to the caller's trace. Ignored when force\_new\_trace is set.

##### wait\_for\_result

boolean

_Default Value:_ `false`

If true, wait for the workflow to complete and return the result directly.

200

Response Type

[WorkflowExecutionResponse](https://docs.mistral.ai/api/endpoint/workflows#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_responses_workflowexecutionresponse)
|[WorkflowExecutionSyncResponse](https://docs.mistral.ai/api/endpoint/workflows#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_responses_workflowexecutionsyncresponse)

Successful Response

#### WorkflowExecutionResponse

{object}

#### WorkflowExecutionSyncResponse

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
      const result = await mistral.workflows.executeWorkflow({
        workflowIdentifier: "<value>",
        workflowExecutionRequest: {},
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.workflows.executeWorkflow({
        workflowIdentifier: "<value>",
        workflowExecutionRequest: {},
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

        res = mistral.workflows.execute_workflow(workflow_identifier="<value>", wait_for_result=False, force_new_trace=False)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.execute_workflow(workflow_identifier="<value>", wait_for_result=False, force_new_trace=False)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/{workflow_identifier}/execute \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

    curl https://api.mistral.ai/v1/workflows/{workflow_identifier}/execute \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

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

_Execute Workflow Registration_

**POST** /v1/workflows/registrations/{workflow\_registration\_id}/execute

---

Execute Workflow Registration

### Parameters

application/json

##### workflow\_registration\_id

\*string

### Request Body

application/json

##### custom\_tracing\_attributes

map<string\>|null

##### deployment\_name

string|null

Name of the deployment to route this execution to

##### execution\_id

string|null

Allows you to specify a custom execution ID. If not provided, a random ID will be generated.

##### extensions

map<any\>|null

Plugin-specific data to propagate into WorkflowContext.extensions at execution time.

##### force\_new\_trace

boolean

_Default Value:_ `false`

If true, ignore the caller's trace context and start a new, independent trace for this execution instead of joining the caller's trace.

##### input

any|null

The input to the workflow. This should be a dictionary or a BaseModel that matches the workflow's input schema.

##### timeout\_seconds

number|null

Maximum time to wait for completion when wait\_for\_result is true.

##### traceparent

string|null

W3C trace context to join this execution to the caller's trace. Ignored when force\_new\_trace is set.

##### wait\_for\_result

boolean

_Default Value:_ `false`

If true, wait for the workflow to complete and return the result directly.

200

Response Type

[WorkflowExecutionResponse](https://docs.mistral.ai/api/endpoint/workflows#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_responses_workflowexecutionresponse)
|[WorkflowExecutionSyncResponse](https://docs.mistral.ai/api/endpoint/workflows#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_responses_workflowexecutionsyncresponse)

Successful Response

#### WorkflowExecutionResponse

{object}

#### WorkflowExecutionSyncResponse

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
      const result = await mistral.workflows.executeWorkflowRegistration({
        workflowRegistrationId: "de11d76a-e0fb-44dd-abd9-2e75fc275b94",
        workflowExecutionRequest: {},
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.workflows.executeWorkflowRegistration({
        workflowRegistrationId: "de11d76a-e0fb-44dd-abd9-2e75fc275b94",
        workflowExecutionRequest: {},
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

        res = mistral.workflows.execute_workflow_registration(workflow_registration_id="de11d76a-e0fb-44dd-abd9-2e75fc275b94", wait_for_result=False, force_new_trace=False)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.execute_workflow_registration(workflow_registration_id="de11d76a-e0fb-44dd-abd9-2e75fc275b94", wait_for_result=False, force_new_trace=False)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/registrations/{workflow_registration_id}/execute \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

    curl https://api.mistral.ai/v1/workflows/registrations/{workflow_registration_id}/execute \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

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

_Get Workflow_

**GET** /v1/workflows/{workflow\_identifier}

---

Get Workflow

### Parameters

application/json

##### workflow\_identifier

\*string

200

Successful Response

##### workflow

\*[WorkflowWithWorkerStatus](https://docs.mistral.ai/api/endpoint/workflows#operation-get_workflow_v1_workflows_workflow_identifier_get_responses_200_application-json_workflow_workflowwithworkerstatus)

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
      const result = await mistral.workflows.getWorkflow({
        workflowIdentifier: "<value>",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.workflows.getWorkflow({
        workflowIdentifier: "<value>",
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

        res = mistral.workflows.get_workflow(workflow_identifier="<value>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.get_workflow(workflow_identifier="<value>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/{workflow_identifier} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/workflows/{workflow_identifier} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "workflow": {
        "active": "true",
        "customer_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
        "display_name": "My workflow",
        "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
        "name": "My resource",
        "type": "code",
        "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
      }
    }

    {
      "workflow": {
        "active": "true",
        "customer_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
        "display_name": "My workflow",
        "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
        "name": "My resource",
        "type": "code",
        "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
      }
    }

_Update Workflow_

**PUT** /v1/workflows/{workflow\_identifier}

---

Update Workflow

### Parameters

application/json

##### workflow\_identifier

\*string

### Request Body

application/json

##### available\_in\_chat\_assistant

boolean|null

Whether to make the workflow available in the chat assistant

##### description

string|null

New description value

##### display\_name

string|null

New display name value

##### tags

array<string\>|null

New tags. Replaces the existing tag list.

200

Successful Response

##### workflow

\*[Workflow](https://docs.mistral.ai/api/endpoint/workflows#operation-update_workflow_v1_workflows_workflow_identifier_put_responses_200_application-json_workflow_workflow)
|null

Workflow of the workflow registration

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
      const result = await mistral.workflows.updateWorkflow({
        workflowIdentifier: "<value>",
        workflowUpdateRequest: {},
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.workflows.updateWorkflow({
        workflowIdentifier: "<value>",
        workflowUpdateRequest: {},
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

        res = mistral.workflows.update_workflow(workflow_identifier="<value>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.update_workflow(workflow_identifier="<value>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/{workflow_identifier} \
     -X PUT \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

    curl https://api.mistral.ai/v1/workflows/{workflow_identifier} \
     -X PUT \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

200

    {
      "workflow": null
    }

    {
      "workflow": null
    }

_Get Workflow Registration_

**GET** /v1/workflows/registrations/{workflow\_registration\_id}

---

Get Workflow Registration

### Parameters

application/json

##### workflow\_registration\_id

\*string

##### with\_workflow

boolean

Whether to include the workflow definition

##### include\_shared

boolean

Whether to include shared workflow versions

200

Successful Response

##### workflow\_registration

\*[WorkflowRegistrationWithWorkerStatus](https://docs.mistral.ai/api/endpoint/workflows#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus)

##### workflow\_version

\*[WorkflowRegistrationWithWorkerStatus](https://docs.mistral.ai/api/endpoint/workflows#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus)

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
      const result = await mistral.workflows.getWorkflowRegistration({
        workflowRegistrationId: "c4d86c40-960f-4e9a-9d6f-ad8342d7aa83",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.workflows.getWorkflowRegistration({
        workflowRegistrationId: "c4d86c40-960f-4e9a-9d6f-ad8342d7aa83",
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

        res = mistral.workflows.get_workflow_registration(workflow_registration_id="c4d86c40-960f-4e9a-9d6f-ad8342d7aa83", with_workflow=False, include_shared=True)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.get_workflow_registration(workflow_registration_id="c4d86c40-960f-4e9a-9d6f-ad8342d7aa83", with_workflow=False, include_shared=True)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/registrations/{workflow_registration_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/workflows/registrations/{workflow_registration_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "workflow_registration": {
        "active": "true",
        "definition": {
          "input_schema": [\
            null\
          ]
        },
        "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
        "workflow_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
      },
      "workflow_version": {
        "active": "true",
        "definition": {
          "input_schema": [\
            null\
          ]
        },
        "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
        "workflow_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
      }
    }

    {
      "workflow_registration": {
        "active": "true",
        "definition": {
          "input_schema": [\
            null\
          ]
        },
        "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
        "workflow_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
      },
      "workflow_version": {
        "active": "true",
        "definition": {
          "input_schema": [\
            null\
          ]
        },
        "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
        "workflow_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
      }
    }

_Bulk Archive Workflows_

**PUT** /v1/workflows/archive

---

Bulk Archive Workflows

### Request Body

application/json

##### workflow\_ids

\*array<string\>

List of workflow IDs to archive

200

Successful Response

##### archived

\*array<[Workflow](https://docs.mistral.ai/api/endpoint/workflows#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_archived_workflow)
|null\>

Workflows that were successfully archived or were already archived

##### errored

[array](https://docs.mistral.ai/api/endpoint/workflows#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_errored_workflowbulkerror)
<[WorkflowBulkError](https://docs.mistral.ai/api/endpoint/workflows#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_errored_workflowbulkerror)
\>

Workflows that could not be archived and the corresponding error messages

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
      const result = await mistral.workflows.bulkArchiveWorkflows({
        workflowIds: [],
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.workflows.bulkArchiveWorkflows({
        workflowIds: [],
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

        res = mistral.workflows.bulk_archive_workflows(workflow_ids=[])

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.bulk_archive_workflows(workflow_ids=[])

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/archive \
     -X PUT \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "workflow_ids": [\
        "019b2bd7-96e7-7219-8c0b-45a73da50088"\
      ]
    }'

    curl https://api.mistral.ai/v1/workflows/archive \
     -X PUT \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "workflow_ids": [\
        "019b2bd7-96e7-7219-8c0b-45a73da50088"\
      ]
    }'

200

    {
      "archived": [\
        null\
      ]
    }

    {
      "archived": [\
        null\
      ]
    }

_Bulk Unarchive Workflows_

**PUT** /v1/workflows/unarchive

---

Bulk Unarchive Workflows

### Request Body

application/json

##### workflow\_ids

\*array<string\>

List of workflow IDs to unarchive

200

Successful Response

##### errored

[array](https://docs.mistral.ai/api/endpoint/workflows#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_errored_workflowbulkerror)
<[WorkflowBulkError](https://docs.mistral.ai/api/endpoint/workflows#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_errored_workflowbulkerror)
\>

Workflows that could not be archived and the corresponding error messages

##### unarchived

\*array<[Workflow](https://docs.mistral.ai/api/endpoint/workflows#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_unarchived_workflow)
|null\>

Workflows that were successfully archived or were already archived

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
      const result = await mistral.workflows.bulkUnarchiveWorkflows({
        workflowIds: [],
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.workflows.bulkUnarchiveWorkflows({
        workflowIds: [],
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

        res = mistral.workflows.bulk_unarchive_workflows(workflow_ids=[])

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.bulk_unarchive_workflows(workflow_ids=[])

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/unarchive \
     -X PUT \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "workflow_ids": [\
        "019b2bd7-96e7-7219-8c0b-45a73da50088"\
      ]
    }'

    curl https://api.mistral.ai/v1/workflows/unarchive \
     -X PUT \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "workflow_ids": [\
        "019b2bd7-96e7-7219-8c0b-45a73da50088"\
      ]
    }'

200

    {
      "unarchived": [\
        null\
      ]
    }

    {
      "unarchived": [\
        null\
      ]
    }

_Archive Workflow_

**PUT** /v1/workflows/{workflow\_identifier}/archive

---

Archive Workflow

### Parameters

application/json

##### workflow\_identifier

\*string

200

Successful Response

##### workflow

\*[Workflow](https://docs.mistral.ai/api/endpoint/workflows#operation-archive_workflow_v1_workflows_workflow_identifier_archive_put_responses_200_application-json_workflow_workflow)
|null

Workflow of the workflow registration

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
      const result = await mistral.workflows.archiveWorkflow({
        workflowIdentifier: "<value>",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.workflows.archiveWorkflow({
        workflowIdentifier: "<value>",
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

        res = mistral.workflows.archive_workflow(workflow_identifier="<value>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.archive_workflow(workflow_identifier="<value>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/{workflow_identifier}/archive \
     -X PUT \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/workflows/{workflow_identifier}/archive \
     -X PUT \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

200

    {
      "workflow": null
    }

    {
      "workflow": null
    }

_Unarchive Workflow_

**PUT** /v1/workflows/{workflow\_identifier}/unarchive

---

Unarchive Workflow

### Parameters

application/json

##### workflow\_identifier

\*string

200

Successful Response

##### workflow

\*[Workflow](https://docs.mistral.ai/api/endpoint/workflows#operation-unarchive_workflow_v1_workflows_workflow_identifier_unarchive_put_responses_200_application-json_workflow_workflow)
|null

Workflow of the workflow registration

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
      const result = await mistral.workflows.unarchiveWorkflow({
        workflowIdentifier: "<value>",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.workflows.unarchiveWorkflow({
        workflowIdentifier: "<value>",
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

        res = mistral.workflows.unarchive_workflow(workflow_identifier="<value>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.unarchive_workflow(workflow_identifier="<value>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/{workflow_identifier}/unarchive \
     -X PUT \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/workflows/{workflow_identifier}/unarchive \
     -X PUT \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

200

    {
      "workflow": null
    }

    {
      "workflow": null
    }
