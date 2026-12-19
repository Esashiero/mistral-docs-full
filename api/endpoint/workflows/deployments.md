# Workflows Deployments Endpoints

Workflows API - deployments.

### Examples

Real world code examples

_Unharden Deployment_

**POST** /v1/workflows/deployments/{deployment\_id}/unharden

---

Unharden Deployment

### Parameters

application/json

##### deployment\_id

\*string

##### workspace\_id

string|null

Workspace ID to scope the request to. Defaults to the caller's context.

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
      await mistral.workflows.deployments.unhardenDeployment({
        deploymentId: "f88c4734-ec6d-4ded-bc49-47a41d4be24b",
      });

    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      await mistral.workflows.deployments.unhardenDeployment({
        deploymentId: "f88c4734-ec6d-4ded-bc49-47a41d4be24b",
      });

    }

    run();

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        mistral.workflows.deployments.unharden_deployment(deployment_id="f88c4734-ec6d-4ded-bc49-47a41d4be24b")

        # Use the SDK ...

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        mistral.workflows.deployments.unharden_deployment(deployment_id="f88c4734-ec6d-4ded-bc49-47a41d4be24b")

        # Use the SDK ...

    curl https://api.mistral.ai/v1/workflows/deployments/{deployment_id}/unharden \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/workflows/deployments/{deployment_id}/unharden \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

_List Deployments_

**GET** /v1/workflows/deployments

---

List Deployments

### Parameters

application/json

##### active\_only

boolean

##### is\_hardened

boolean|null

Filter deployments by hardened status

##### workflow\_name

string|null

##### created\_by

string|null

Filter deployments by creator's user id

##### owner

string|null

Filter deployments by owner's user id

##### location\_types

array<"local"|"k8s"|"managed"\>|null

Filter deployments with at least one worker on any of these location types (OR)

##### search

string|null

Filter deployments by name or ID prefix

##### order\_by

"updated\_at"|"created\_at"

Field to sort by. When omitted, active and managed deployments are grouped first, then sorted by created\_at. When set, results are sorted purely by the specified field with no grouping.

##### order

"asc"|"desc"

Sort direction. Applied to order\_by when set, or within each activity group when omitted.

##### limit

integer|null

Maximum number of deployments to return

##### cursor

string|null

Cursor from a previous response for pagination

##### workspace\_id

string|null

Workspace ID to scope the request to. Defaults to the caller's context.

200

Successful Response

##### deployments

\*[array](https://docs.mistral.ai/api/endpoint/workflows/deployments#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse)
<[DeploymentResponse](https://docs.mistral.ai/api/endpoint/workflows/deployments#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse)
\>

List of deployments

##### next\_cursor

\*string|null

Cursor for the next page of results

##### workspace\_id

\*string

Workspace ID the results are scoped to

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
      const result = await mistral.workflows.deployments.listDeployments({});

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.workflows.deployments.listDeployments({});

      console.log(result);
    }

    run();

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.deployments.list_deployments(active_only=True, order="desc")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.deployments.list_deployments(active_only=True, order="desc")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/deployments \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/workflows/deployments \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "deployments": [\
        {\
          "created_at": "2025-12-17T10:25:07.818693Z",\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "is_active": false,\
          "last_heartbeat": "2025-12-17T10:25:07.818693Z",\
          "name": "My resource",\
          "updated_at": "2025-12-17T10:41:03.469341Z"\
        }\
      ],
      "next_cursor": null,
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

    {
      "deployments": [\
        {\
          "created_at": "2025-12-17T10:25:07.818693Z",\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "is_active": false,\
          "last_heartbeat": "2025-12-17T10:25:07.818693Z",\
          "name": "My resource",\
          "updated_at": "2025-12-17T10:41:03.469341Z"\
        }\
      ],
      "next_cursor": null,
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

_Create Deployment_

**POST** /v1/workflows/deployments

---

Create Deployment

### Request Body

application/json

##### hardened

boolean

_Default Value:_ `false`

##### name

\*string

##### resources

[DeploymentResourceConfig](https://docs.mistral.ai/api/endpoint/workflows/deployments#operation-create_deployment_v1_workflows_deployments_post_request_resources_deploymentresourceconfig)

##### spec

\*[DeploymentWorkerSpecInput](https://docs.mistral.ai/api/endpoint/workflows/deployments#operation-create_deployment_v1_workflows_deployments_post_request_spec_deploymentworkerspecinput)

202

Response Type

[ManagedDeploymentResponse](https://docs.mistral.ai/api/endpoint/workflows/deployments#operation-create_deployment_v1_workflows_deployments_post_responses_manageddeploymentresponse)
|null

Successful Response

#### ManagedDeploymentResponse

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
      const result = await mistral.workflows.deployments.createDeployment({
        name: "<value>",
        spec: {
          githubUrl: "https://ugly-parade.com",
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
      const result = await mistral.workflows.deployments.createDeployment({
        name: "<value>",
        spec: {
          githubUrl: "https://ugly-parade.com",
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

        res = mistral.workflows.deployments.create_deployment(name="<value>", spec={
            "github_url": "https://ugly-parade.com",
        }, hardened=False)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.deployments.create_deployment(name="<value>", spec={
            "github_url": "https://ugly-parade.com",
        }, hardened=False)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/deployments \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "name": "My resource",
      "spec": {
        "github_url": "consequat do"
      }
    }'

    curl https://api.mistral.ai/v1/workflows/deployments \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "name": "My resource",
      "spec": {
        "github_url": "consequat do"
      }
    }'

202

    null

    null

_Get Deployment_

**GET** /v1/workflows/deployments/{name}

---

Get Deployment

### Parameters

application/json

##### name

\*string

##### workflow\_name

string|null

Scope serving status to this workflow

200

Successful Response

##### active\_worker\_count

integer

_Default Value:_ `0`

Number of workers currently live within the liveness cutoff

##### created\_at

\*date-time

When the deployment was first registered

##### id

\*string

Unique identifier of the deployment

##### is\_active

\*boolean

Whether at least one worker is currently live

##### is\_hardened

boolean

_Default Value:_ `false`

Whether the deployment only accepts registrations from authorized principals

##### last\_heartbeat

\*date-time

When the deployment last saw a worker registration

##### location

[DeploymentLocation](https://docs.mistral.ai/api/endpoint/workflows/deployments#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_location_deploymentlocation)
|null

Where the deployment is running

##### locations

array<"local"|"k8s"|"managed"\>|null

Filter deployments with at least one worker on any of these location types (OR)

##### managed

[ManagedDeploymentResponse](https://docs.mistral.ai/api/endpoint/workflows/deployments#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse)
|null

Live managed service state for managed deployments; null for self-hosted deployments or when managed services are unavailable

##### name

\*string

Deployment name

##### owner

string|null

User id that owns the deployment, or null when it is administrator-managed

##### updated\_at

\*date-time

Deprecated alias of last\_heartbeat

##### worker\_count

integer

_Default Value:_ `0`

Number of workers registered to the deployment

##### workers

\*[array](https://docs.mistral.ai/api/endpoint/workflows/deployments#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_workers_deploymentworkerresponse)
<[DeploymentWorkerResponse](https://docs.mistral.ai/api/endpoint/workflows/deployments#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_workers_deploymentworkerresponse)
\>

Workers registered for the deployment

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
      const result = await mistral.workflows.deployments.getDeployment({
        name: "<value>",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.workflows.deployments.getDeployment({
        name: "<value>",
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

        res = mistral.workflows.deployments.get_deployment(name="<value>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.deployments.get_deployment(name="<value>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/deployments/{name} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/workflows/deployments/{name} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "is_active": false,
      "last_heartbeat": "2025-12-17T10:25:07.818693Z",
      "name": "My resource",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "workers": [\
        {\
          "created_at": "2025-12-17T10:25:07.818693Z",\
          "is_active": false,\
          "last_heartbeat": "2025-12-17T10:25:07.818693Z",\
          "name": "My resource",\
          "updated_at": "2025-12-17T10:41:03.469341Z"\
        }\
      ]
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "is_active": false,
      "last_heartbeat": "2025-12-17T10:25:07.818693Z",
      "name": "My resource",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "workers": [\
        {\
          "created_at": "2025-12-17T10:25:07.818693Z",\
          "is_active": false,\
          "last_heartbeat": "2025-12-17T10:25:07.818693Z",\
          "name": "My resource",\
          "updated_at": "2025-12-17T10:41:03.469341Z"\
        }\
      ]
    }

_Delete Deployment_

**DELETE** /v1/workflows/deployments/{name}

---

Delete Deployment

### Parameters

application/json

##### name

\*string

202

Response Type

[ManagedDeploymentResponse](https://docs.mistral.ai/api/endpoint/workflows/deployments#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_manageddeploymentresponse)
|null

Successful Response

#### ManagedDeploymentResponse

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
      const result = await mistral.workflows.deployments.deleteDeployment({
        name: "<value>",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.workflows.deployments.deleteDeployment({
        name: "<value>",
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

        res = mistral.workflows.deployments.delete_deployment(name="<value>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.deployments.delete_deployment(name="<value>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/deployments/{name} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/workflows/deployments/{name} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

202

    null

    null

_Update Deployment_

**PATCH** /v1/workflows/deployments/{name}

---

Update Deployment

### Parameters

application/json

##### name

\*string

### Request Body

application/json

##### resources

[DeploymentResourceConfigUpdate](https://docs.mistral.ai/api/endpoint/workflows/deployments#operation-update_deployment_v1_workflows_deployments_name_patch_request_resources_deploymentresourceconfigupdate)
|null

##### spec

[WorkflowsWorkerSpecUpdate](https://docs.mistral.ai/api/endpoint/workflows/deployments#operation-update_deployment_v1_workflows_deployments_name_patch_request_spec_workflowsworkerspecupdate)
|null

202

Response Type

[ManagedDeploymentResponse](https://docs.mistral.ai/api/endpoint/workflows/deployments#operation-update_deployment_v1_workflows_deployments_name_patch_responses_manageddeploymentresponse)
|null

Successful Response

#### ManagedDeploymentResponse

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
      const result = await mistral.workflows.deployments.updateDeployment({
        name: "<value>",
        updateDeploymentRequest: {},
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.workflows.deployments.updateDeployment({
        name: "<value>",
        updateDeploymentRequest: {},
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

        res = mistral.workflows.deployments.update_deployment(name="<value>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.deployments.update_deployment(name="<value>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/deployments/{name} \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

    curl https://api.mistral.ai/v1/workflows/deployments/{name} \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

202

    null

    null

_Stop Deployment_

**POST** /v1/workflows/deployments/{name}/stop

---

Stop Deployment

### Parameters

application/json

##### name

\*string

202

Response Type

[ManagedDeploymentResponse](https://docs.mistral.ai/api/endpoint/workflows/deployments#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_manageddeploymentresponse)
|null

Successful Response

#### ManagedDeploymentResponse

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
      const result = await mistral.workflows.deployments.stopDeployment({
        name: "<value>",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.workflows.deployments.stopDeployment({
        name: "<value>",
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

        res = mistral.workflows.deployments.stop_deployment(name="<value>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.deployments.stop_deployment(name="<value>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/deployments/{name}/stop \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/workflows/deployments/{name}/stop \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

202

    null

    null

_Start Deployment_

**POST** /v1/workflows/deployments/{name}/start

---

Start Deployment

### Parameters

application/json

##### name

\*string

202

Response Type

[ManagedDeploymentResponse](https://docs.mistral.ai/api/endpoint/workflows/deployments#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_manageddeploymentresponse)
|null

Successful Response

#### ManagedDeploymentResponse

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
      const result = await mistral.workflows.deployments.startDeployment({
        name: "<value>",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.workflows.deployments.startDeployment({
        name: "<value>",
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

        res = mistral.workflows.deployments.start_deployment(name="<value>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.deployments.start_deployment(name="<value>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/deployments/{name}/start \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/workflows/deployments/{name}/start \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

202

    null

    null

_Restart Deployment_

**POST** /v1/workflows/deployments/{name}/restart

---

Restart Deployment

### Parameters

application/json

##### name

\*string

202

Response Type

[ManagedDeploymentResponse](https://docs.mistral.ai/api/endpoint/workflows/deployments#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_manageddeploymentresponse)
|null

Successful Response

#### ManagedDeploymentResponse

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
      const result = await mistral.workflows.deployments.restartDeployment({
        name: "<value>",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.workflows.deployments.restartDeployment({
        name: "<value>",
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

        res = mistral.workflows.deployments.restart_deployment(name="<value>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.deployments.restart_deployment(name="<value>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/deployments/{name}/restart \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/workflows/deployments/{name}/restart \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

202

    null

    null

_List Deployment Workers_

**GET** /v1/workflows/deployments/{name}/workers

---

List Deployment Workers

### Parameters

application/json

##### name

\*string

##### worker\_status

"active"|"inactive"

Filter by worker activity. active=only active, inactive=only inactive, None=no filter

##### limit

integer

Maximum number of workers to return

##### cursor

string|null

Cursor from a previous response's `next_cursor`. Resend `worker_status` unchanged alongside it.

200

Successful Response

##### next\_cursor

\*string|null

Cursor for the next page of results

##### workers

\*[array](https://docs.mistral.ai/api/endpoint/workflows/deployments#operation-list_deployment_workers_v1_workflows_deployments_name_workers_get_responses_200_application-json_workers_deploymentworkerresponse)
<[DeploymentWorkerResponse](https://docs.mistral.ai/api/endpoint/workflows/deployments#operation-list_deployment_workers_v1_workflows_deployments_name_workers_get_responses_200_application-json_workers_deploymentworkerresponse)
\>

Workers registered for the deployment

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
      const result = await mistral.workflows.deployments.listDeploymentWorkers({
        name: "<value>",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.workflows.deployments.listDeploymentWorkers({
        name: "<value>",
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

        res = mistral.workflows.deployments.list_deployment_workers(name="<value>", limit=50)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.deployments.list_deployment_workers(name="<value>", limit=50)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/deployments/{name}/workers \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/workflows/deployments/{name}/workers \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "next_cursor": null,
      "workers": [\
        {\
          "created_at": "2025-12-17T10:25:07.818693Z",\
          "is_active": false,\
          "last_heartbeat": "2025-12-17T10:25:07.818693Z",\
          "name": "My resource",\
          "updated_at": "2025-12-17T10:41:03.469341Z"\
        }\
      ]
    }

    {
      "next_cursor": null,
      "workers": [\
        {\
          "created_at": "2025-12-17T10:25:07.818693Z",\
          "is_active": false,\
          "last_heartbeat": "2025-12-17T10:25:07.818693Z",\
          "name": "My resource",\
          "updated_at": "2025-12-17T10:41:03.469341Z"\
        }\
      ]
    }

_Get Deployment Logs_

**GET** /v1/workflows/deployments/{name}/logs

---

Retrieve logs for a deployment (across all of its workers).

Use `after`/`before`/`order` on the first request to set the time range and sort order; for the next pages pass the `cursor` from the previous response (it remembers the range and order).

`log_type=build` serves the managed build pipeline's output instead. It pages the same way, and a null `next_cursor` means the window is drained.

### Parameters

application/json

##### name

\*string

##### log\_type

"build"|"runtime"

Which stream to read. 'runtime' is the workers' own logs; 'build' reads the image build output and requires a managed deployment.

##### worker\_name

string|null

Filter logs by worker name

##### workflow\_name

string|null

Filter logs by workflow name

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

\*[array](https://docs.mistral.ai/api/endpoint/workflows/deployments#operation-get_deployment_logs_responses_200_application-json_results_deploymentlogrecord)
<[DeploymentLogRecord](https://docs.mistral.ai/api/endpoint/workflows/deployments#operation-get_deployment_logs_responses_200_application-json_results_deploymentlogrecord)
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
      const result = await mistral.workflows.deployments.getDeploymentLogs({
        name: "<value>",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.workflows.deployments.getDeploymentLogs({
        name: "<value>",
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

        res = mistral.workflows.deployments.get_deployment_logs(name="<value>", order="asc", limit=50)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.deployments.get_deployment_logs(name="<value>", order="asc", limit=50)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/deployments/{name}/logs \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/workflows/deployments/{name}/logs \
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

_Stream Deployment Logs_

**GET** /v1/workflows/deployments/{name}/logs/stream

---

Stream logs for a deployment (all of its workers) via SSE.

Resume cursor comes from the `Last-Event-ID` header or `last_event_id` query param (header wins) and takes precedence over `after`; omit all to tail from the deployment start.

### Parameters

application/json

##### name

\*string

##### worker\_name

string|null

Filter logs by worker name

##### workflow\_name

string|null

Filter logs by workflow name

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

[event-stream](https://docs.mistral.ai/api/endpoint/workflows/deployments#operation-stream_deployment_logs_responses_responsebody)
<[ResponseBody](https://docs.mistral.ai/api/endpoint/workflows/deployments#operation-stream_deployment_logs_responses_responsebody)
\>

Stream of Server-Sent Events (SSE): `log` events carry a DeploymentLogRecord; `error` events carry a StreamError payload.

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
      const result = await mistral.workflows.deployments.streamDeploymentLogs({
        name: "<value>",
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
      const result = await mistral.workflows.deployments.streamDeploymentLogs({
        name: "<value>",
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

        res = mistral.workflows.deployments.stream_deployment_logs(name="<value>")

        with res as event_stream:
            for event in event_stream:
                # handle event
                print(event, flush=True)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.deployments.stream_deployment_logs(name="<value>")

        with res as event_stream:
            for event in event_stream:
                # handle event
                print(event, flush=True)

    curl https://api.mistral.ai/v1/workflows/deployments/{name}/logs/stream \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/workflows/deployments/{name}/logs/stream \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    null

    null
