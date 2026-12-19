# Beta Service Accounts

Source: /api/endpoint/beta/service_accounts

> (beta) Service Accounts API.

## Beta Service Accounts Endpoints

(beta) Service Accounts API.

### <b>GET</b> /v1/service-accounts \{#operation-list_service_accounts_v1_service_accounts_get\}

_List Service Accounts_

List the service accounts in a workspace, or across the organization.

Scoped to a workspace, this requires the Workspace admin (`workspace_admin`) role on
it. Omitting the workspace lists the whole organization and requires the Organization
admin (`organization_admin`) role instead.

``q`` narrows the list to accounts whose name or description contains it. ``order``
sorts by creation time (ascending by default). ``kind`` narrows the list to one
kind of service account; omitted, every kind is returned.

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.beta.service_accounts.list(offset=251948, limit=234499, workspace_id="96e67917-4b94-4dc0-b61a-bd713aa8a4e6", include_deleted=False)

    while res is not None:
        # Handle items

        res = res.next()

```

cURL

```curl
curl https://api.mistral.ai/v1/service-accounts \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-list_service_accounts_v1_service_accounts_get_parameters\}

###### workspace_id \{#operation-list_service_accounts_v1_service_accounts_get_parameters_workspace_id\}

###### include_deleted \{#operation-list_service_accounts_v1_service_accounts_get_parameters_include_deleted\}

###### q \{#operation-list_service_accounts_v1_service_accounts_get_parameters_q\}

###### order \{#operation-list_service_accounts_v1_service_accounts_get_parameters_order\}

Direction to sort a service-account listing by creation time.

###### kind \{#operation-list_service_accounts_v1_service_accounts_get_parameters_kind\}

Immutable kind of a service account, set at creation.

###### offset \{#operation-list_service_accounts_v1_service_accounts_get_parameters_offset\}

###### limit \{#operation-list_service_accounts_v1_service_accounts_get_parameters_limit\}

#### Responses Examples \{#operation-list_service_accounts_v1_service_accounts_get_responses-examples\}

200

```json
{
  "items": [
    {
      "created_at": "2025-10-07T20:56:01.974Z",
      "customer_id": "ipsum eiusmod",
      "deleted_at": null,
      "description": null,
      "id": "consequat do",
      "kind": "service",
      "name": "reprehenderit ut dolore",
      "organization_id": "occaecat dolor sit",
      "owner_id": null,
      "owner_type": "api_key",
      "suspended_at": null,
      "updated_at": "2025-10-07T20:56:01.974Z",
      "workspace_id": "nostrud"
    }
  ]
}
```

#### Responses \{#operation-list_service_accounts_v1_service_accounts_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### items \{#operation-list_service_accounts_v1_service_accounts_get_responses_200_application-json_items\}

##### ServiceAccount \{#operation-list_service_accounts_v1_service_accounts_get_responses_200_application-json_items_serviceaccount\}

###### created_at \{#operation-list_service_accounts_v1_service_accounts_get_responses_200_application-json_items_serviceaccount_created_at\}

###### customer_id \{#operation-list_service_accounts_v1_service_accounts_get_responses_200_application-json_items_serviceaccount_customer_id\}

###### deleted_at \{#operation-list_service_accounts_v1_service_accounts_get_responses_200_application-json_items_serviceaccount_deleted_at\}

###### description \{#operation-list_service_accounts_v1_service_accounts_get_responses_200_application-json_items_serviceaccount_description\}

###### id \{#operation-list_service_accounts_v1_service_accounts_get_responses_200_application-json_items_serviceaccount_id\}

###### kind \{#operation-list_service_accounts_v1_service_accounts_get_responses_200_application-json_items_serviceaccount_kind\}

Immutable kind of a service account, set at creation.

###### name \{#operation-list_service_accounts_v1_service_accounts_get_responses_200_application-json_items_serviceaccount_name\}

###### organization_id \{#operation-list_service_accounts_v1_service_accounts_get_responses_200_application-json_items_serviceaccount_organization_id\}

###### owner_id \{#operation-list_service_accounts_v1_service_accounts_get_responses_200_application-json_items_serviceaccount_owner_id\}

ID of the user or service account (see owner_type) who sponsored the service account, if any. Recorded at creation and not updated afterwards, so it may name a user who has since left the organization or a service account that has since been deleted.

###### owner_type \{#operation-list_service_accounts_v1_service_accounts_get_responses_200_application-json_items_serviceaccount_owner_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### role_ids \{#operation-list_service_accounts_v1_service_accounts_get_responses_200_application-json_items_serviceaccount_role_ids\}

Workspace role UUIDs the service account holds, when the caller may see them.

###### suspended_at \{#operation-list_service_accounts_v1_service_accounts_get_responses_200_application-json_items_serviceaccount_suspended_at\}

###### updated_at \{#operation-list_service_accounts_v1_service_accounts_get_responses_200_application-json_items_serviceaccount_updated_at\}

###### workspace_id \{#operation-list_service_accounts_v1_service_accounts_get_responses_200_application-json_items_serviceaccount_workspace_id\}

### <b>POST</b> /v1/service-accounts \{#operation-create_service_account_v1_service_accounts_post\}

_Create Service Account_

Create a service account in a workspace. Requires the Workspace admin (`workspace_admin`) role.

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.beta.service_accounts.create(name="<value>", workspace_id="cf2146d0-158c-4b19-b8b1-ca0c68f41143")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/service-accounts \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "name": "ipsum eiusmod",
  "workspace_id": "consequat do"
}'
```

#### Request Example \{#operation-create_service_account_v1_service_accounts_post_request-examples\}

```json
{
  "name": "ipsum eiusmod",
  "workspace_id": "consequat do"
}
```

#### Request Body \{#operation-create_service_account_v1_service_accounts_post_request\}

###### description \{#operation-create_service_account_v1_service_accounts_post_request_description\}

###### name \{#operation-create_service_account_v1_service_accounts_post_request_name\}

Workspace-unique, immutable slug: a lowercase letter followed by lowercase letters, digits, or hyphens, 2-63 characters total. The `agent-` prefix is reserved for agent service accounts, so new non-agent service accounts cannot use it.

###### role_ids \{#operation-create_service_account_v1_service_accounts_post_request_role_ids\}

Workspace role UUIDs to assign; omit them to get member, which grants no role permissions.

###### workspace_id \{#operation-create_service_account_v1_service_accounts_post_request_workspace_id\}

#### Responses Examples \{#operation-create_service_account_v1_service_accounts_post_responses-examples\}

201

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "customer_id": "ipsum eiusmod",
  "deleted_at": null,
  "description": null,
  "id": "consequat do",
  "kind": "service",
  "name": "reprehenderit ut dolore",
  "organization_id": "occaecat dolor sit",
  "owner_id": null,
  "owner_type": "api_key",
  "suspended_at": null,
  "updated_at": "2025-10-07T20:56:01.974Z",
  "workspace_id": "nostrud"
}
```

#### Server-Side Events \{#operation-create_service_account_v1_service_accounts_post_responses\}

201

Successful Response

###### created_at \{#operation-create_service_account_v1_service_accounts_post_responses_201_application-json_created_at\}

###### customer_id \{#operation-create_service_account_v1_service_accounts_post_responses_201_application-json_customer_id\}

###### deleted_at \{#operation-create_service_account_v1_service_accounts_post_responses_201_application-json_deleted_at\}

###### description \{#operation-create_service_account_v1_service_accounts_post_responses_201_application-json_description\}

###### id \{#operation-create_service_account_v1_service_accounts_post_responses_201_application-json_id\}

###### kind \{#operation-create_service_account_v1_service_accounts_post_responses_201_application-json_kind\}

Immutable kind of a service account, set at creation.

###### name \{#operation-create_service_account_v1_service_accounts_post_responses_201_application-json_name\}

###### organization_id \{#operation-create_service_account_v1_service_accounts_post_responses_201_application-json_organization_id\}

###### owner_id \{#operation-create_service_account_v1_service_accounts_post_responses_201_application-json_owner_id\}

ID of the user or service account (see owner_type) who sponsored the service account, if any. Recorded at creation and not updated afterwards, so it may name a user who has since left the organization or a service account that has since been deleted.

###### owner_type \{#operation-create_service_account_v1_service_accounts_post_responses_201_application-json_owner_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### role_ids \{#operation-create_service_account_v1_service_accounts_post_responses_201_application-json_role_ids\}

Workspace role UUIDs the service account holds, when the caller may see them.

###### suspended_at \{#operation-create_service_account_v1_service_accounts_post_responses_201_application-json_suspended_at\}

###### updated_at \{#operation-create_service_account_v1_service_accounts_post_responses_201_application-json_updated_at\}

###### workspace_id \{#operation-create_service_account_v1_service_accounts_post_responses_201_application-json_workspace_id\}

### <b>GET</b> /v1/service-accounts/assignable-roles \{#operation-list_assignable_service_account_roles_v1_service_accounts_assignable_roles_get\}

_List Assignable Service Account Roles_

List the workspace roles that can be assigned to a service account.

Requires the Workspace admin (`workspace_admin`) role.

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.beta.service_accounts.list_assignable_roles(workspace_id="e9326c4d-7aff-483b-9353-303bf1802e99")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/service-accounts/assignable-roles \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-list_assignable_service_account_roles_v1_service_accounts_assignable_roles_get_parameters\}

###### workspace_id \{#operation-list_assignable_service_account_roles_v1_service_accounts_assignable_roles_get_parameters_workspace_id\}

#### Responses Examples \{#operation-list_assignable_service_account_roles_v1_service_accounts_assignable_roles_get_responses-examples\}

200

```json
{
  "items": [
    {
      "description": "ipsum eiusmod",
      "is_custom_role": false,
      "name": "consequat do",
      "uuid": "reprehenderit ut dolore"
    }
  ]
}
```

#### Responses \{#operation-list_assignable_service_account_roles_v1_service_accounts_assignable_roles_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### items \{#operation-list_assignable_service_account_roles_v1_service_accounts_assignable_roles_get_responses_200_application-json_items\}

##### AssignableServiceAccountRole \{#operation-list_assignable_service_account_roles_v1_service_accounts_assignable_roles_get_responses_200_application-json_items_assignableserviceaccountrole\}

A workspace role that may be assigned to a service account.

###### description \{#operation-list_assignable_service_account_roles_v1_service_accounts_assignable_roles_get_responses_200_application-json_items_assignableserviceaccountrole_description\}

###### is_custom_role \{#operation-list_assignable_service_account_roles_v1_service_accounts_assignable_roles_get_responses_200_application-json_items_assignableserviceaccountrole_is_custom_role\}

###### name \{#operation-list_assignable_service_account_roles_v1_service_accounts_assignable_roles_get_responses_200_application-json_items_assignableserviceaccountrole_name\}

###### uuid \{#operation-list_assignable_service_account_roles_v1_service_accounts_assignable_roles_get_responses_200_application-json_items_assignableserviceaccountrole_uuid\}

### <b>GET</b> /v1/service-accounts/\{service\_account\_id\} \{#operation-get_service_account_v1_service_accounts_service_account_id_get\}

_Get Service Account_

Retrieve a service account.

Requires the `see_all_workspace_service_accounts` or `read_workspace_service_account` permission.
Only the former returns the account's `role_ids`.

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.beta.service_accounts.get(service_account_id="68d1ecd2-32cb-473b-ae76-6d87e59f4cd1")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/service-accounts/{service_account_id} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_service_account_v1_service_accounts_service_account_id_get_parameters\}

###### service_account_id \{#operation-get_service_account_v1_service_accounts_service_account_id_get_parameters_service_account_id\}

#### Responses Examples \{#operation-get_service_account_v1_service_accounts_service_account_id_get_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "customer_id": "ipsum eiusmod",
  "deleted_at": null,
  "description": null,
  "id": "consequat do",
  "kind": "service",
  "name": "reprehenderit ut dolore",
  "organization_id": "occaecat dolor sit",
  "owner_id": null,
  "owner_type": "api_key",
  "suspended_at": null,
  "updated_at": "2025-10-07T20:56:01.974Z",
  "workspace_id": "nostrud"
}
```

#### Responses \{#operation-get_service_account_v1_service_accounts_service_account_id_get_responses\}

200

Successful Response

###### created_at \{#operation-get_service_account_v1_service_accounts_service_account_id_get_responses_200_application-json_created_at\}

###### customer_id \{#operation-get_service_account_v1_service_accounts_service_account_id_get_responses_200_application-json_customer_id\}

###### deleted_at \{#operation-get_service_account_v1_service_accounts_service_account_id_get_responses_200_application-json_deleted_at\}

###### description \{#operation-get_service_account_v1_service_accounts_service_account_id_get_responses_200_application-json_description\}

###### id \{#operation-get_service_account_v1_service_accounts_service_account_id_get_responses_200_application-json_id\}

###### kind \{#operation-get_service_account_v1_service_accounts_service_account_id_get_responses_200_application-json_kind\}

Immutable kind of a service account, set at creation.

###### name \{#operation-get_service_account_v1_service_accounts_service_account_id_get_responses_200_application-json_name\}

###### organization_id \{#operation-get_service_account_v1_service_accounts_service_account_id_get_responses_200_application-json_organization_id\}

###### owner_id \{#operation-get_service_account_v1_service_accounts_service_account_id_get_responses_200_application-json_owner_id\}

ID of the user or service account (see owner_type) who sponsored the service account, if any. Recorded at creation and not updated afterwards, so it may name a user who has since left the organization or a service account that has since been deleted.

###### owner_type \{#operation-get_service_account_v1_service_accounts_service_account_id_get_responses_200_application-json_owner_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### role_ids \{#operation-get_service_account_v1_service_accounts_service_account_id_get_responses_200_application-json_role_ids\}

Workspace role UUIDs the service account holds, when the caller may see them.

###### suspended_at \{#operation-get_service_account_v1_service_accounts_service_account_id_get_responses_200_application-json_suspended_at\}

###### updated_at \{#operation-get_service_account_v1_service_accounts_service_account_id_get_responses_200_application-json_updated_at\}

###### workspace_id \{#operation-get_service_account_v1_service_accounts_service_account_id_get_responses_200_application-json_workspace_id\}

### <b>DELETE</b> /v1/service-accounts/\{service\_account\_id\} \{#operation-delete_service_account_v1_service_accounts_service_account_id_delete\}

_Delete Service Account_

Delete a service account.

Requires the Workspace admin (`workspace_admin`) role.

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    mistral.beta.service_accounts.delete(service_account_id="10f960e0-abaa-4060-9000-249255e07c45")

    # Use the SDK ...

```

cURL

```curl
curl https://api.mistral.ai/v1/service-accounts/{service_account_id} \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-delete_service_account_v1_service_accounts_service_account_id_delete_parameters\}

###### service_account_id \{#operation-delete_service_account_v1_service_accounts_service_account_id_delete_parameters_service_account_id\}

### <b>PATCH</b> /v1/service-accounts/\{service\_account\_id\} \{#operation-update_service_account_v1_service_accounts_service_account_id_patch\}

_Update Service Account_

Update a service account.

`role_ids`, when set, becomes the account's full set of workspace roles.
Requires the Workspace admin (`workspace_admin`) role.

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.beta.service_accounts.update(service_account_id="2f4d1ce1-d8ad-4a87-b31b-308088fc2a76")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/service-accounts/{service_account_id} \
 -X PATCH \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Parameters \{#operation-update_service_account_v1_service_accounts_service_account_id_patch_parameters\}

###### service_account_id \{#operation-update_service_account_v1_service_accounts_service_account_id_patch_parameters_service_account_id\}

#### Request Example \{#operation-update_service_account_v1_service_accounts_service_account_id_patch_request-examples\}

```json
{}
```

#### Request Body \{#operation-update_service_account_v1_service_accounts_service_account_id_patch_request\}

###### description \{#operation-update_service_account_v1_service_accounts_service_account_id_patch_request_description\}

###### role_ids \{#operation-update_service_account_v1_service_accounts_service_account_id_patch_request_role_ids\}

Workspace role UUIDs that become the service account's full set of roles; omit to keep them.

#### Responses Examples \{#operation-update_service_account_v1_service_accounts_service_account_id_patch_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "customer_id": "ipsum eiusmod",
  "deleted_at": null,
  "description": null,
  "id": "consequat do",
  "kind": "service",
  "name": "reprehenderit ut dolore",
  "organization_id": "occaecat dolor sit",
  "owner_id": null,
  "owner_type": "api_key",
  "suspended_at": null,
  "updated_at": "2025-10-07T20:56:01.974Z",
  "workspace_id": "nostrud"
}
```

#### Responses \{#operation-update_service_account_v1_service_accounts_service_account_id_patch_responses\}

200

Successful Response

###### created_at \{#operation-update_service_account_v1_service_accounts_service_account_id_patch_responses_200_application-json_created_at\}

###### customer_id \{#operation-update_service_account_v1_service_accounts_service_account_id_patch_responses_200_application-json_customer_id\}

###### deleted_at \{#operation-update_service_account_v1_service_accounts_service_account_id_patch_responses_200_application-json_deleted_at\}

###### description \{#operation-update_service_account_v1_service_accounts_service_account_id_patch_responses_200_application-json_description\}

###### id \{#operation-update_service_account_v1_service_accounts_service_account_id_patch_responses_200_application-json_id\}

###### kind \{#operation-update_service_account_v1_service_accounts_service_account_id_patch_responses_200_application-json_kind\}

Immutable kind of a service account, set at creation.

###### name \{#operation-update_service_account_v1_service_accounts_service_account_id_patch_responses_200_application-json_name\}

###### organization_id \{#operation-update_service_account_v1_service_accounts_service_account_id_patch_responses_200_application-json_organization_id\}

###### owner_id \{#operation-update_service_account_v1_service_accounts_service_account_id_patch_responses_200_application-json_owner_id\}

ID of the user or service account (see owner_type) who sponsored the service account, if any. Recorded at creation and not updated afterwards, so it may name a user who has since left the organization or a service account that has since been deleted.

###### owner_type \{#operation-update_service_account_v1_service_accounts_service_account_id_patch_responses_200_application-json_owner_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### role_ids \{#operation-update_service_account_v1_service_accounts_service_account_id_patch_responses_200_application-json_role_ids\}

Workspace role UUIDs the service account holds, when the caller may see them.

###### suspended_at \{#operation-update_service_account_v1_service_accounts_service_account_id_patch_responses_200_application-json_suspended_at\}

###### updated_at \{#operation-update_service_account_v1_service_accounts_service_account_id_patch_responses_200_application-json_updated_at\}

###### workspace_id \{#operation-update_service_account_v1_service_accounts_service_account_id_patch_responses_200_application-json_workspace_id\}

### <b>POST</b> /v1/service-accounts/\{service\_account\_id\}/suspend \{#operation-suspend_service_account_v1_service_accounts_service_account_id_suspend_post\}

_Suspend Service Account_

Suspend a service account so it can no longer authenticate, until it is resumed.

Requires the Workspace admin (`workspace_admin`) role.

cURL

```curl
curl https://api.mistral.ai/v1/service-accounts/{service_account_id}/suspend \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-suspend_service_account_v1_service_accounts_service_account_id_suspend_post_parameters\}

###### service_account_id \{#operation-suspend_service_account_v1_service_accounts_service_account_id_suspend_post_parameters_service_account_id\}

#### Responses Examples \{#operation-suspend_service_account_v1_service_accounts_service_account_id_suspend_post_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "customer_id": "ipsum eiusmod",
  "deleted_at": null,
  "description": null,
  "id": "consequat do",
  "kind": "service",
  "name": "reprehenderit ut dolore",
  "organization_id": "occaecat dolor sit",
  "owner_id": null,
  "owner_type": "api_key",
  "suspended_at": null,
  "updated_at": "2025-10-07T20:56:01.974Z",
  "workspace_id": "nostrud"
}
```

#### Responses \{#operation-suspend_service_account_v1_service_accounts_service_account_id_suspend_post_responses\}

200

Successful Response

###### created_at \{#operation-suspend_service_account_v1_service_accounts_service_account_id_suspend_post_responses_200_application-json_created_at\}

###### customer_id \{#operation-suspend_service_account_v1_service_accounts_service_account_id_suspend_post_responses_200_application-json_customer_id\}

###### deleted_at \{#operation-suspend_service_account_v1_service_accounts_service_account_id_suspend_post_responses_200_application-json_deleted_at\}

###### description \{#operation-suspend_service_account_v1_service_accounts_service_account_id_suspend_post_responses_200_application-json_description\}

###### id \{#operation-suspend_service_account_v1_service_accounts_service_account_id_suspend_post_responses_200_application-json_id\}

###### kind \{#operation-suspend_service_account_v1_service_accounts_service_account_id_suspend_post_responses_200_application-json_kind\}

Immutable kind of a service account, set at creation.

###### name \{#operation-suspend_service_account_v1_service_accounts_service_account_id_suspend_post_responses_200_application-json_name\}

###### organization_id \{#operation-suspend_service_account_v1_service_accounts_service_account_id_suspend_post_responses_200_application-json_organization_id\}

###### owner_id \{#operation-suspend_service_account_v1_service_accounts_service_account_id_suspend_post_responses_200_application-json_owner_id\}

ID of the user or service account (see owner_type) who sponsored the service account, if any. Recorded at creation and not updated afterwards, so it may name a user who has since left the organization or a service account that has since been deleted.

###### owner_type \{#operation-suspend_service_account_v1_service_accounts_service_account_id_suspend_post_responses_200_application-json_owner_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### role_ids \{#operation-suspend_service_account_v1_service_accounts_service_account_id_suspend_post_responses_200_application-json_role_ids\}

Workspace role UUIDs the service account holds, when the caller may see them.

###### suspended_at \{#operation-suspend_service_account_v1_service_accounts_service_account_id_suspend_post_responses_200_application-json_suspended_at\}

###### updated_at \{#operation-suspend_service_account_v1_service_accounts_service_account_id_suspend_post_responses_200_application-json_updated_at\}

###### workspace_id \{#operation-suspend_service_account_v1_service_accounts_service_account_id_suspend_post_responses_200_application-json_workspace_id\}

### <b>POST</b> /v1/service-accounts/\{service\_account\_id\}/resume \{#operation-resume_service_account_v1_service_accounts_service_account_id_resume_post\}

_Resume Service Account_

Resume a suspended service account so it can authenticate again.

Requires the Workspace admin (`workspace_admin`) role.

cURL

```curl
curl https://api.mistral.ai/v1/service-accounts/{service_account_id}/resume \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-resume_service_account_v1_service_accounts_service_account_id_resume_post_parameters\}

###### service_account_id \{#operation-resume_service_account_v1_service_accounts_service_account_id_resume_post_parameters_service_account_id\}

#### Responses Examples \{#operation-resume_service_account_v1_service_accounts_service_account_id_resume_post_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "customer_id": "ipsum eiusmod",
  "deleted_at": null,
  "description": null,
  "id": "consequat do",
  "kind": "service",
  "name": "reprehenderit ut dolore",
  "organization_id": "occaecat dolor sit",
  "owner_id": null,
  "owner_type": "api_key",
  "suspended_at": null,
  "updated_at": "2025-10-07T20:56:01.974Z",
  "workspace_id": "nostrud"
}
```

#### Responses \{#operation-resume_service_account_v1_service_accounts_service_account_id_resume_post_responses\}

200

Successful Response

###### created_at \{#operation-resume_service_account_v1_service_accounts_service_account_id_resume_post_responses_200_application-json_created_at\}

###### customer_id \{#operation-resume_service_account_v1_service_accounts_service_account_id_resume_post_responses_200_application-json_customer_id\}

###### deleted_at \{#operation-resume_service_account_v1_service_accounts_service_account_id_resume_post_responses_200_application-json_deleted_at\}

###### description \{#operation-resume_service_account_v1_service_accounts_service_account_id_resume_post_responses_200_application-json_description\}

###### id \{#operation-resume_service_account_v1_service_accounts_service_account_id_resume_post_responses_200_application-json_id\}

###### kind \{#operation-resume_service_account_v1_service_accounts_service_account_id_resume_post_responses_200_application-json_kind\}

Immutable kind of a service account, set at creation.

###### name \{#operation-resume_service_account_v1_service_accounts_service_account_id_resume_post_responses_200_application-json_name\}

###### organization_id \{#operation-resume_service_account_v1_service_accounts_service_account_id_resume_post_responses_200_application-json_organization_id\}

###### owner_id \{#operation-resume_service_account_v1_service_accounts_service_account_id_resume_post_responses_200_application-json_owner_id\}

ID of the user or service account (see owner_type) who sponsored the service account, if any. Recorded at creation and not updated afterwards, so it may name a user who has since left the organization or a service account that has since been deleted.

###### owner_type \{#operation-resume_service_account_v1_service_accounts_service_account_id_resume_post_responses_200_application-json_owner_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### role_ids \{#operation-resume_service_account_v1_service_accounts_service_account_id_resume_post_responses_200_application-json_role_ids\}

Workspace role UUIDs the service account holds, when the caller may see them.

###### suspended_at \{#operation-resume_service_account_v1_service_accounts_service_account_id_resume_post_responses_200_application-json_suspended_at\}

###### updated_at \{#operation-resume_service_account_v1_service_accounts_service_account_id_resume_post_responses_200_application-json_updated_at\}

###### workspace_id \{#operation-resume_service_account_v1_service_accounts_service_account_id_resume_post_responses_200_application-json_workspace_id\}

### <b>GET</b> /v1/service-accounts/\{service\_account\_id\}/roles \{#operation-list_service_account_roles_v1_service_accounts_service_account_id_roles_get\}

_List Service Account Roles_

List the workspace roles assigned to a service account.

Requires the Workspace admin (`workspace_admin`) role.

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.beta.service_accounts.list_roles(service_account_id="0c629f5d-1a74-4b83-a740-14410ecdea21")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/service-accounts/{service_account_id}/roles \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-list_service_account_roles_v1_service_accounts_service_account_id_roles_get_parameters\}

###### service_account_id \{#operation-list_service_account_roles_v1_service_accounts_service_account_id_roles_get_parameters_service_account_id\}

#### Responses Examples \{#operation-list_service_account_roles_v1_service_accounts_service_account_id_roles_get_responses-examples\}

200

```json
{
  "items": [
    {
      "role_id": "ipsum eiusmod"
    }
  ]
}
```

#### Responses \{#operation-list_service_account_roles_v1_service_accounts_service_account_id_roles_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### items \{#operation-list_service_account_roles_v1_service_accounts_service_account_id_roles_get_responses_200_application-json_items\}

##### ServiceAccountRole \{#operation-list_service_account_roles_v1_service_accounts_service_account_id_roles_get_responses_200_application-json_items_serviceaccountrole\}

A single workspace-role binding held by a service account.

###### role_id \{#operation-list_service_account_roles_v1_service_accounts_service_account_id_roles_get_responses_200_application-json_items_serviceaccountrole_role_id\}

### <b>PUT</b> /v1/service-accounts/\{service\_account\_id\}/roles \{#operation-set_service_account_roles_v1_service_accounts_service_account_id_roles_put\}

_Set Service Account Roles_

Replace the workspace roles assigned to a service account.

Requires the Workspace admin (`workspace_admin`) role.

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.beta.service_accounts.set_roles(service_account_id="d4686916-124a-42f1-966f-9248b120b13c", role_ids=[
        "7e69e493-caf6-4671-af60-84951754d9fc",
    ])

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/service-accounts/{service_account_id}/roles \
 -X PUT \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "role_ids": [
    "ipsum eiusmod"
  ]
}'
```

#### Parameters \{#operation-set_service_account_roles_v1_service_accounts_service_account_id_roles_put_parameters\}

###### service_account_id \{#operation-set_service_account_roles_v1_service_accounts_service_account_id_roles_put_parameters_service_account_id\}

#### Request Example \{#operation-set_service_account_roles_v1_service_accounts_service_account_id_roles_put_request-examples\}

```json
{
  "role_ids": [
    "ipsum eiusmod"
  ]
}
```

#### Request Body \{#operation-set_service_account_roles_v1_service_accounts_service_account_id_roles_put_request\}

Request body for replacing the workspace roles assigned to a service account.

###### role_ids \{#operation-set_service_account_roles_v1_service_accounts_service_account_id_roles_put_request_role_ids\}

Workspace role UUIDs to assign. Required and non-empty; omitted or empty lists return 422. Select member explicitly for no role-granted permissions; workspace-wide sharing may still grant access.

#### Responses Examples \{#operation-set_service_account_roles_v1_service_accounts_service_account_id_roles_put_responses-examples\}

200

```json
{
  "items": [
    {
      "role_id": "ipsum eiusmod"
    }
  ]
}
```

#### Responses \{#operation-set_service_account_roles_v1_service_accounts_service_account_id_roles_put_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### items \{#operation-set_service_account_roles_v1_service_accounts_service_account_id_roles_put_responses_200_application-json_items\}

##### ServiceAccountRole \{#operation-set_service_account_roles_v1_service_accounts_service_account_id_roles_put_responses_200_application-json_items_serviceaccountrole\}

A single workspace-role binding held by a service account.

###### role_id \{#operation-set_service_account_roles_v1_service_accounts_service_account_id_roles_put_responses_200_application-json_items_serviceaccountrole_role_id\}
