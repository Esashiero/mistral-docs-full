# Beta Service Accounts Endpoints

(beta) Service Accounts API.

### Examples

Real world code examples

_List Service Accounts_

**GET** /v1/service-accounts

---

List the service accounts in a workspace, or across the organization.

Scoped to a workspace, this requires the Workspace admin (`workspace_admin`) role on it. Omitting the workspace lists the whole organization and requires the Organization admin (`organization_admin`) role instead.

`q` narrows the list to accounts whose name or description contains it. `order` sorts by creation time (ascending by default).

### Parameters

application/json

##### workspace\_id

string|null

##### include\_deleted

boolean

##### q

string|null

##### order

"asc"|"desc"

Direction to sort a service-account listing by creation time.

##### offset

\*integer

##### limit

\*integer

200

Successful Response

##### items

\*[array](https://docs.mistral.ai/api/endpoint/beta/service_accounts#operation-list_service_accounts_v1_service_accounts_get_responses_200_application-json_items_serviceaccount)
<[ServiceAccount](https://docs.mistral.ai/api/endpoint/beta/service_accounts#operation-list_service_accounts_v1_service_accounts_get_responses_200_application-json_items_serviceaccount)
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
      const result = await mistral.beta.serviceAccounts.list({
        offset: 615331,
        limit: 383701,
      });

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
      const result = await mistral.beta.serviceAccounts.list({
        offset: 615331,
        limit: 383701,
      });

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

        res = mistral.beta.service_accounts.list(offset=251948, limit=234499, workspace_id="96e67917-4b94-4dc0-b61a-bd713aa8a4e6", include_deleted=False)

        while res is not None:
            # Handle items

            res = res.next()

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.service_accounts.list(offset=251948, limit=234499, workspace_id="96e67917-4b94-4dc0-b61a-bd713aa8a4e6", include_deleted=False)

        while res is not None:
            # Handle items

            res = res.next()

    curl https://api.mistral.ai/v1/service-accounts \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/service-accounts \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "items": [\
        {\
          "created_at": "2025-12-17T10:25:07.818693Z",\
          "customer_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "deleted_at": null,\
          "description": null,\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "name": "My resource",\
          "organization_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "updated_at": "2025-12-17T10:41:03.469341Z",\
          "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ]
    }

    {
      "items": [\
        {\
          "created_at": "2025-12-17T10:25:07.818693Z",\
          "customer_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "deleted_at": null,\
          "description": null,\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "name": "My resource",\
          "organization_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "updated_at": "2025-12-17T10:41:03.469341Z",\
          "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ]
    }

_Create Service Account_

**POST** /v1/service-accounts

---

Create a service account in a workspace. Requires the Workspace admin (`workspace_admin`) role.

### Request Body

application/json

##### description

string|null

##### name

\*string

##### role\_ids

array<string\>

Workspace role UUIDs to assign. Omitted or empty lists default to member, which grants no role permissions. Workspace-wide sharing may still grant access.

##### workspace\_id

\*string

201

Successful Response

##### created\_at

\*date-time

##### customer\_id

\*string

##### deleted\_at

\*date-time|null

##### description

\*string|null

##### id

\*string

##### name

\*string

##### organization\_id

\*string

##### updated\_at

\*date-time

##### workspace\_id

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
      const result = await mistral.beta.serviceAccounts.create({
        name: "<value>",
        workspaceId: "cf2146d0-158c-4b19-b8b1-ca0c68f41143",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.serviceAccounts.create({
        name: "<value>",
        workspaceId: "cf2146d0-158c-4b19-b8b1-ca0c68f41143",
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

        res = mistral.beta.service_accounts.create(name="<value>", workspace_id="cf2146d0-158c-4b19-b8b1-ca0c68f41143")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.service_accounts.create(name="<value>", workspace_id="cf2146d0-158c-4b19-b8b1-ca0c68f41143")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/service-accounts \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "name": "My resource",
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }'

    curl https://api.mistral.ai/v1/service-accounts \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "name": "My resource",
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }'

201

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "customer_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "deleted_at": null,
      "description": null,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "My resource",
      "organization_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "customer_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "deleted_at": null,
      "description": null,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "My resource",
      "organization_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

_List Assignable Service Account Roles_

**GET** /v1/service-accounts/assignable-roles

---

List the workspace roles that can be assigned to a service account.

Requires the Workspace admin (`workspace_admin`) role.

### Parameters

application/json

##### workspace\_id

\*string

200

Successful Response

##### items

\*[array](https://docs.mistral.ai/api/endpoint/beta/service_accounts#operation-list_assignable_service_account_roles_v1_service_accounts_assignable_roles_get_responses_200_application-json_items_assignableserviceaccountrole)
<[AssignableServiceAccountRole](https://docs.mistral.ai/api/endpoint/beta/service_accounts#operation-list_assignable_service_account_roles_v1_service_accounts_assignable_roles_get_responses_200_application-json_items_assignableserviceaccountrole)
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
      const result = await mistral.beta.serviceAccounts.listAssignableRoles({
        workspaceId: "e9326c4d-7aff-483b-9353-303bf1802e99",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.serviceAccounts.listAssignableRoles({
        workspaceId: "e9326c4d-7aff-483b-9353-303bf1802e99",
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

        res = mistral.beta.service_accounts.list_assignable_roles(workspace_id="e9326c4d-7aff-483b-9353-303bf1802e99")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.service_accounts.list_assignable_roles(workspace_id="e9326c4d-7aff-483b-9353-303bf1802e99")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/service-accounts/assignable-roles \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/service-accounts/assignable-roles \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "items": [\
        {\
          "description": "My resource description.",\
          "is_custom_role": false,\
          "name": "My resource",\
          "uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ]
    }

    {
      "items": [\
        {\
          "description": "My resource description.",\
          "is_custom_role": false,\
          "name": "My resource",\
          "uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ]
    }

_Get Service Account_

**GET** /v1/service-accounts/{service\_account\_id}

---

Retrieve a service account.

Requires the Workspace admin (`workspace_admin`) role.

### Parameters

application/json

##### service\_account\_id

\*string

200

Successful Response

##### created\_at

\*date-time

##### customer\_id

\*string

##### deleted\_at

\*date-time|null

##### description

\*string|null

##### id

\*string

##### name

\*string

##### organization\_id

\*string

##### updated\_at

\*date-time

##### workspace\_id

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
      const result = await mistral.beta.serviceAccounts.get({
        serviceAccountId: "68d1ecd2-32cb-473b-ae76-6d87e59f4cd1",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.serviceAccounts.get({
        serviceAccountId: "68d1ecd2-32cb-473b-ae76-6d87e59f4cd1",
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

        res = mistral.beta.service_accounts.get(service_account_id="68d1ecd2-32cb-473b-ae76-6d87e59f4cd1")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.service_accounts.get(service_account_id="68d1ecd2-32cb-473b-ae76-6d87e59f4cd1")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/service-accounts/{service_account_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/service-accounts/{service_account_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "customer_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "deleted_at": null,
      "description": null,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "My resource",
      "organization_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "customer_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "deleted_at": null,
      "description": null,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "My resource",
      "organization_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

_Delete Service Account_

**DELETE** /v1/service-accounts/{service\_account\_id}

---

Delete a service account.

Requires the Workspace admin (`workspace_admin`) role.

### Parameters

application/json

##### service\_account\_id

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
      await mistral.beta.serviceAccounts.delete({
        serviceAccountId: "10f960e0-abaa-4060-9000-249255e07c45",
      });

    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      await mistral.beta.serviceAccounts.delete({
        serviceAccountId: "10f960e0-abaa-4060-9000-249255e07c45",
      });

    }

    run();

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        mistral.beta.service_accounts.delete(service_account_id="10f960e0-abaa-4060-9000-249255e07c45")

        # Use the SDK ...

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        mistral.beta.service_accounts.delete(service_account_id="10f960e0-abaa-4060-9000-249255e07c45")

        # Use the SDK ...

    curl https://api.mistral.ai/v1/service-accounts/{service_account_id} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/service-accounts/{service_account_id} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

_Update Service Account_

**PATCH** /v1/service-accounts/{service\_account\_id}

---

Update a service account.

Requires the Workspace admin (`workspace_admin`) role.

### Parameters

application/json

##### service\_account\_id

\*string

### Request Body

application/json

##### description

string|null

200

Successful Response

##### created\_at

\*date-time

##### customer\_id

\*string

##### deleted\_at

\*date-time|null

##### description

\*string|null

##### id

\*string

##### name

\*string

##### organization\_id

\*string

##### updated\_at

\*date-time

##### workspace\_id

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
      const result = await mistral.beta.serviceAccounts.update({
        serviceAccountId: "2f4d1ce1-d8ad-4a87-b31b-308088fc2a76",
        updateServiceAccountRequest: {},
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.serviceAccounts.update({
        serviceAccountId: "2f4d1ce1-d8ad-4a87-b31b-308088fc2a76",
        updateServiceAccountRequest: {},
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

        res = mistral.beta.service_accounts.update(service_account_id="2f4d1ce1-d8ad-4a87-b31b-308088fc2a76")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.service_accounts.update(service_account_id="2f4d1ce1-d8ad-4a87-b31b-308088fc2a76")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/service-accounts/{service_account_id} \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

    curl https://api.mistral.ai/v1/service-accounts/{service_account_id} \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

200

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "customer_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "deleted_at": null,
      "description": null,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "My resource",
      "organization_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "customer_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "deleted_at": null,
      "description": null,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "My resource",
      "organization_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

_List Service Account Roles_

**GET** /v1/service-accounts/{service\_account\_id}/roles

---

List the workspace roles assigned to a service account.

Requires the Workspace admin (`workspace_admin`) role.

### Parameters

application/json

##### service\_account\_id

\*string

200

Successful Response

##### items

\*[array](https://docs.mistral.ai/api/endpoint/beta/service_accounts#operation-list_service_account_roles_v1_service_accounts_service_account_id_roles_get_responses_200_application-json_items_serviceaccountrole)
<[ServiceAccountRole](https://docs.mistral.ai/api/endpoint/beta/service_accounts#operation-list_service_account_roles_v1_service_accounts_service_account_id_roles_get_responses_200_application-json_items_serviceaccountrole)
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
      const result = await mistral.beta.serviceAccounts.listRoles({
        serviceAccountId: "0c629f5d-1a74-4b83-a740-14410ecdea21",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.serviceAccounts.listRoles({
        serviceAccountId: "0c629f5d-1a74-4b83-a740-14410ecdea21",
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

        res = mistral.beta.service_accounts.list_roles(service_account_id="0c629f5d-1a74-4b83-a740-14410ecdea21")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.service_accounts.list_roles(service_account_id="0c629f5d-1a74-4b83-a740-14410ecdea21")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/service-accounts/{service_account_id}/roles \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/service-accounts/{service_account_id}/roles \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "items": [\
        {\
          "role_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ]
    }

    {
      "items": [\
        {\
          "role_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ]
    }

_Set Service Account Roles_

**PUT** /v1/service-accounts/{service\_account\_id}/roles

---

Replace the workspace roles assigned to a service account.

Requires the Workspace admin (`workspace_admin`) role.

### Parameters

application/json

##### service\_account\_id

\*string

### Request Body

application/json

Request body for replacing the workspace roles assigned to a service account.

##### role\_ids

\*array<string\>

Workspace role UUIDs to assign. Required and non-empty; omitted or empty lists return 422. Select member explicitly for no role-granted permissions; workspace-wide sharing may still grant access.

200

Successful Response

##### items

\*[array](https://docs.mistral.ai/api/endpoint/beta/service_accounts#operation-set_service_account_roles_v1_service_accounts_service_account_id_roles_put_responses_200_application-json_items_serviceaccountrole)
<[ServiceAccountRole](https://docs.mistral.ai/api/endpoint/beta/service_accounts#operation-set_service_account_roles_v1_service_accounts_service_account_id_roles_put_responses_200_application-json_items_serviceaccountrole)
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
      const result = await mistral.beta.serviceAccounts.setRoles({
        serviceAccountId: "d4686916-124a-42f1-966f-9248b120b13c",
        setServiceAccountRolesRequest: {},
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.serviceAccounts.setRoles({
        serviceAccountId: "d4686916-124a-42f1-966f-9248b120b13c",
        setServiceAccountRolesRequest: {},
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

        res = mistral.beta.service_accounts.set_roles(service_account_id="d4686916-124a-42f1-966f-9248b120b13c", role_ids=[\
            "7e69e493-caf6-4671-af60-84951754d9fc",\
        ])

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.service_accounts.set_roles(service_account_id="d4686916-124a-42f1-966f-9248b120b13c", role_ids=[\
            "7e69e493-caf6-4671-af60-84951754d9fc",\
        ])

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/service-accounts/{service_account_id}/roles \
     -X PUT \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "role_ids": [\
        "ipsum eiusmod"\
      ]
    }'

    curl https://api.mistral.ai/v1/service-accounts/{service_account_id}/roles \
     -X PUT \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "role_ids": [\
        "ipsum eiusmod"\
      ]
    }'

200

    {
      "items": [\
        {\
          "role_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ]
    }

    {
      "items": [\
        {\
          "role_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ]
    }
