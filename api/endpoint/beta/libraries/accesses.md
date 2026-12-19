# Beta Libraries Accesses

Source: /api/endpoint/beta/libraries/accesses

> (beta) Libraries API - manage access to a library.

## Beta Libraries Accesses Endpoints

(beta) Libraries API - manage access to a library.

### <b>GET</b> /v1/libraries/\{library\_id\}/share \{#operation-libraries_share_list_v1\}

_List all of the access to this library._

Given a library, list all of the Entity that have access and to what level.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.libraries.accesses.list({
    libraryId: "d2169833-d8e2-416e-a372-76518d3d99c2",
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

    res = mistral.beta.libraries.accesses.list(library_id="d2169833-d8e2-416e-a372-76518d3d99c2")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/libraries/{library_id}/share \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-libraries_share_list_v1_parameters\}

###### library_id \{#operation-libraries_share_list_v1_parameters_library_id\}

#### Responses Examples \{#operation-libraries_share_list_v1_responses-examples\}

200

```json
{
  "data": [
    {
      "library_id": "ipsum eiusmod",
      "org_id": "consequat do",
      "role": "reprehenderit ut dolore",
      "share_with_type": "occaecat dolor sit",
      "share_with_uuid": null
    }
  ]
}
```

#### Responses \{#operation-libraries_share_list_v1_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-libraries_share_list_v1_responses_200_application-json_data\}

##### Sharing \{#operation-libraries_share_list_v1_responses_200_application-json_data_sharing\}

###### library_id \{#operation-libraries_share_list_v1_responses_200_application-json_data_sharing_library_id\}

###### org_id \{#operation-libraries_share_list_v1_responses_200_application-json_data_sharing_org_id\}

###### role \{#operation-libraries_share_list_v1_responses_200_application-json_data_sharing_role\}

###### share_with_type \{#operation-libraries_share_list_v1_responses_200_application-json_data_sharing_share_with_type\}

###### share_with_uuid \{#operation-libraries_share_list_v1_responses_200_application-json_data_sharing_share_with_uuid\}

###### user_id \{#operation-libraries_share_list_v1_responses_200_application-json_data_sharing_user_id\}

### <b>PUT</b> /v1/libraries/\{library\_id\}/share \{#operation-libraries_share_create_v1\}

_Create or update an access level._

Given a library id, you can create or update the access level of an entity. You have to be owner of the library to share a library. An owner cannot change their own role. A library cannot be shared outside of the organization.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.libraries.accesses.updateOrCreate({
    libraryId: "ae92ecb2-1ed7-4c5f-97e0-b2cbe325a206",
    sharingRequest: {
      level: "Editor",
      shareWithUuid: "add9ae1f-2854-4378-84a0-91c77efa6fd2",
      shareWithType: "User",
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

    res = mistral.beta.libraries.accesses.update_or_create(library_id="36de3a24-5b1c-4c8f-9d84-d5642205a976", level="Viewer", share_with_uuid="0ae92ecb-21ed-47c5-9f7e-0b2cbe325a20", share_with_type="User")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/libraries/{library_id}/share \
 -X PUT \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "level": "Viewer",
  "share_with_type": "User",
  "share_with_uuid": "ipsum eiusmod"
}'
```

#### Parameters \{#operation-libraries_share_create_v1_parameters\}

###### library_id \{#operation-libraries_share_create_v1_parameters_library_id\}

#### Request Example \{#operation-libraries_share_create_v1_request-examples\}

```json
{
  "level": "Viewer",
  "share_with_type": "User",
  "share_with_uuid": "ipsum eiusmod"
}
```

#### Request Body \{#operation-libraries_share_create_v1_request\}

###### level \{#operation-libraries_share_create_v1_request_level\}

###### org_id \{#operation-libraries_share_create_v1_request_org_id\}

###### share_with_type \{#operation-libraries_share_create_v1_request_share_with_type\}

The type of entity, used to share a library.

###### share_with_uuid \{#operation-libraries_share_create_v1_request_share_with_uuid\}

The id of the user or workspace to share with

#### Responses Examples \{#operation-libraries_share_create_v1_responses-examples\}

200

```json
{
  "library_id": "ipsum eiusmod",
  "org_id": "consequat do",
  "role": "reprehenderit ut dolore",
  "share_with_type": "occaecat dolor sit",
  "share_with_uuid": null
}
```

#### Responses \{#operation-libraries_share_create_v1_responses\}

200

Successful Response

###### library_id \{#operation-libraries_share_create_v1_responses_200_application-json_library_id\}

###### org_id \{#operation-libraries_share_create_v1_responses_200_application-json_org_id\}

###### role \{#operation-libraries_share_create_v1_responses_200_application-json_role\}

###### share_with_type \{#operation-libraries_share_create_v1_responses_200_application-json_share_with_type\}

###### share_with_uuid \{#operation-libraries_share_create_v1_responses_200_application-json_share_with_uuid\}

###### user_id \{#operation-libraries_share_create_v1_responses_200_application-json_user_id\}

### <b>DELETE</b> /v1/libraries/\{library\_id\}/share \{#operation-libraries_share_delete_v1\}

_Delete an access level._

Given a library id, you can delete the access level of an entity. An owner cannot delete their own access. Deleting any access, including your own, requires the permission to share the library. Being a viewer or an editor of the library does not grant it: without it, the request returns 403. Warning: the response will change from 200 (returning the deleted sharing) to 204 No Content in a future version.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.libraries.accesses.delete({
    libraryId: "843cc47c-e8f3-454c-9fc5-fcd7fb2865b0",
    sharingDelete: {
      shareWithUuid: "0814a235-c2d0-4814-875a-4b85f93d3dc7",
      shareWithType: "Org",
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

    res = mistral.beta.libraries.accesses.delete(library_id="709e3cad-9fb2-4f4e-bf88-143cf1808107", share_with_uuid="b843cc47-ce8f-4354-8cfc-5fcd7fb2865b", share_with_type="User")

    assert res is not None

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/libraries/{library_id}/share \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "share_with_type": "User",
  "share_with_uuid": "ipsum eiusmod"
}'
```

#### Parameters \{#operation-libraries_share_delete_v1_parameters\}

###### library_id \{#operation-libraries_share_delete_v1_parameters_library_id\}

#### Request Example \{#operation-libraries_share_delete_v1_request-examples\}

```json
{
  "share_with_type": "User",
  "share_with_uuid": "ipsum eiusmod"
}
```

#### Request Body \{#operation-libraries_share_delete_v1_request\}

###### org_id \{#operation-libraries_share_delete_v1_request_org_id\}

###### share_with_type \{#operation-libraries_share_delete_v1_request_share_with_type\}

The type of entity, used to share a library.

###### share_with_uuid \{#operation-libraries_share_delete_v1_request_share_with_uuid\}

The id of the entity to stop sharing with, as returned by the list endpoint

#### Responses Examples \{#operation-libraries_share_delete_v1_responses-examples\}

200

```json
{
  "library_id": "ipsum eiusmod",
  "org_id": "consequat do",
  "role": "reprehenderit ut dolore",
  "share_with_type": "occaecat dolor sit",
  "share_with_uuid": null
}
```

#### Responses \{#operation-libraries_share_delete_v1_responses\}

200

Access deleted (deprecated, will be removed in favor of 204).

###### library_id \{#operation-libraries_share_delete_v1_responses_200_application-json_library_id\}

###### org_id \{#operation-libraries_share_delete_v1_responses_200_application-json_org_id\}

###### role \{#operation-libraries_share_delete_v1_responses_200_application-json_role\}

###### share_with_type \{#operation-libraries_share_delete_v1_responses_200_application-json_share_with_type\}

###### share_with_uuid \{#operation-libraries_share_delete_v1_responses_200_application-json_share_with_uuid\}

###### user_id \{#operation-libraries_share_delete_v1_responses_200_application-json_user_id\}
