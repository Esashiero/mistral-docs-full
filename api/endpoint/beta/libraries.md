# Beta Libraries

Source: /api/endpoint/beta/libraries

> (beta) Libraries API to create and manage libraries - index your documents to enhance agent capabilities.

## Beta Libraries Endpoints

(beta) Libraries API to create and manage libraries - index your documents to enhance agent capabilities.

### <b>GET</b> /v1/libraries \{#operation-libraries_list_v1\}

_List all libraries you have access to._

List all libraries that you have created or have been shared with you.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.libraries.list({});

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

    res = mistral.beta.libraries.list(page_size=100, page=0)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/libraries \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-libraries_list_v1_parameters\}

###### page_size \{#operation-libraries_list_v1_parameters_page_size\}

###### page_token \{#operation-libraries_list_v1_parameters_page_token\}

Continuation token from a previous response's next_page_token. Preferred over `page`.

###### page \{#operation-libraries_list_v1_parameters_page\}

Deprecated: use page_token. Offset paging re-scans earlier pages and is being phased out.

###### search \{#operation-libraries_list_v1_parameters_search\}

Case-insensitive search on the library name.

###### filter_owned_by_me \{#operation-libraries_list_v1_parameters_filter_owned_by_me\}

Deprecated: this parameter will be removed in a future version.

#### Responses Examples \{#operation-libraries_list_v1_responses-examples\}

200

```json
{
  "data": [
    {
      "chunk_size": null,
      "created_at": "2025-10-07T20:56:01.974Z",
      "id": "ipsum eiusmod",
      "name": "consequat do",
      "nb_documents": 87,
      "owner_id": null,
      "owner_type": "reprehenderit ut dolore",
      "total_size": 14,
      "updated_at": "2025-10-07T20:56:01.974Z"
    }
  ]
}
```

#### Responses \{#operation-libraries_list_v1_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-libraries_list_v1_responses_200_application-json_data\}

##### Library \{#operation-libraries_list_v1_responses_200_application-json_data_library\}

###### chunk_size \{#operation-libraries_list_v1_responses_200_application-json_data_library_chunk_size\}

###### created_at \{#operation-libraries_list_v1_responses_200_application-json_data_library_created_at\}

###### description \{#operation-libraries_list_v1_responses_200_application-json_data_library_description\}

###### emoji \{#operation-libraries_list_v1_responses_200_application-json_data_library_emoji\}

###### explicit_user_members_count \{#operation-libraries_list_v1_responses_200_application-json_data_library_explicit_user_members_count\}

###### explicit_workspace_members_count \{#operation-libraries_list_v1_responses_200_application-json_data_library_explicit_workspace_members_count\}

###### generated_description \{#operation-libraries_list_v1_responses_200_application-json_data_library_generated_description\}

###### generated_name \{#operation-libraries_list_v1_responses_200_application-json_data_library_generated_name\}

Generated Name

###### id \{#operation-libraries_list_v1_responses_200_application-json_data_library_id\}

###### name \{#operation-libraries_list_v1_responses_200_application-json_data_library_name\}

###### nb_documents \{#operation-libraries_list_v1_responses_200_application-json_data_library_nb_documents\}

###### org_sharing_role \{#operation-libraries_list_v1_responses_200_application-json_data_library_org_sharing_role\}

###### owner_id \{#operation-libraries_list_v1_responses_200_application-json_data_library_owner_id\}

###### owner_type \{#operation-libraries_list_v1_responses_200_application-json_data_library_owner_type\}

###### total_size \{#operation-libraries_list_v1_responses_200_application-json_data_library_total_size\}

###### updated_at \{#operation-libraries_list_v1_responses_200_application-json_data_library_updated_at\}

###### next_page_token \{#operation-libraries_list_v1_responses_200_application-json_next_page_token\}

Opaque continuation token for the next page. Pass it back as `page_token` to fetch the next page. Null when there are no more results. Prefer this over the deprecated offset `page` parameter.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### pagination \{#operation-libraries_list_v1_responses_200_application-json_pagination\}

Deprecated: offset pagination metadata. Only returned for requests using the deprecated `page` parameter; omitted when `page_token` is used. Use `next_page_token` instead — this field will be removed once offset paging is retired.

##### PaginationInfo \{#operation-libraries_list_v1_responses_200_application-json_pagination_paginationinfo\}

Deprecated: offset pagination metadata. Only returned for requests using the deprecated `page` parameter; omitted when `page_token` is used. Use `next_page_token` instead — this field will be removed once offset paging is retired.

###### current_page \{#operation-libraries_list_v1_responses_200_application-json_pagination_paginationinfo_current_page\}

###### has_more \{#operation-libraries_list_v1_responses_200_application-json_pagination_paginationinfo_has_more\}

###### page_size \{#operation-libraries_list_v1_responses_200_application-json_pagination_paginationinfo_page_size\}

###### total_items \{#operation-libraries_list_v1_responses_200_application-json_pagination_paginationinfo_total_items\}

###### total_pages \{#operation-libraries_list_v1_responses_200_application-json_pagination_paginationinfo_total_pages\}

### <b>POST</b> /v1/libraries \{#operation-libraries_create_v1\}

_Create a new Library._

Create a new Library, you will be marked as the owner and only you will have the possibility to share it with others. When first created this will only be accessible by you.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.libraries.create({
    name: "<value>",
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

    res = mistral.beta.libraries.create(name="<value>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/libraries \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "name": "ipsum eiusmod"
}'
```

#### Request Example \{#operation-libraries_create_v1_request-examples\}

```json
{
  "name": "ipsum eiusmod"
}
```

#### Request Body \{#operation-libraries_create_v1_request\}

###### chunk_size \{#operation-libraries_create_v1_request_chunk_size\}

The size of the chunks (in characters) to split document text into. Must be between 256 and 32768.

###### description \{#operation-libraries_create_v1_request_description\}

###### name \{#operation-libraries_create_v1_request_name\}

###### owner_type \{#operation-libraries_create_v1_request_owner_type\}

Determines who owns the created library. 'User' creates a private library accessible only to its owner. 'Workspace' creates a library shared with the workspace. Defaults to 'Workspace' for API key sessions. Only API keys with the 'Private and shared connectors' connector access scope can create private, user-owned libraries.

#### Responses Examples \{#operation-libraries_create_v1_responses-examples\}

201

```json
{
  "chunk_size": null,
  "created_at": "2025-10-07T20:56:01.974Z",
  "id": "ipsum eiusmod",
  "name": "consequat do",
  "nb_documents": 87,
  "owner_id": null,
  "owner_type": "reprehenderit ut dolore",
  "total_size": 14,
  "updated_at": "2025-10-07T20:56:01.974Z"
}
```

#### Server-Side Events \{#operation-libraries_create_v1_responses\}

201

Successful Response

###### chunk_size \{#operation-libraries_create_v1_responses_201_application-json_chunk_size\}

###### created_at \{#operation-libraries_create_v1_responses_201_application-json_created_at\}

###### description \{#operation-libraries_create_v1_responses_201_application-json_description\}

###### emoji \{#operation-libraries_create_v1_responses_201_application-json_emoji\}

###### explicit_user_members_count \{#operation-libraries_create_v1_responses_201_application-json_explicit_user_members_count\}

###### explicit_workspace_members_count \{#operation-libraries_create_v1_responses_201_application-json_explicit_workspace_members_count\}

###### generated_description \{#operation-libraries_create_v1_responses_201_application-json_generated_description\}

###### generated_name \{#operation-libraries_create_v1_responses_201_application-json_generated_name\}

Generated Name

###### id \{#operation-libraries_create_v1_responses_201_application-json_id\}

###### name \{#operation-libraries_create_v1_responses_201_application-json_name\}

###### nb_documents \{#operation-libraries_create_v1_responses_201_application-json_nb_documents\}

###### org_sharing_role \{#operation-libraries_create_v1_responses_201_application-json_org_sharing_role\}

###### owner_id \{#operation-libraries_create_v1_responses_201_application-json_owner_id\}

###### owner_type \{#operation-libraries_create_v1_responses_201_application-json_owner_type\}

###### total_size \{#operation-libraries_create_v1_responses_201_application-json_total_size\}

###### updated_at \{#operation-libraries_create_v1_responses_201_application-json_updated_at\}

### <b>GET</b> /v1/libraries/\{library\_id\} \{#operation-libraries_get_v1\}

_Detailed information about a specific Library._

Given a library id, details information about that Library.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.libraries.get({
    libraryId: "d0d23a1e-bfe5-45e7-b7bb-22a4ea78d47f",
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

    res = mistral.beta.libraries.get(library_id="d0d23a1e-bfe5-45e7-b7bb-22a4ea78d47f")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/libraries/{library_id} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-libraries_get_v1_parameters\}

###### library_id \{#operation-libraries_get_v1_parameters_library_id\}

#### Responses Examples \{#operation-libraries_get_v1_responses-examples\}

200

```json
{
  "chunk_size": null,
  "created_at": "2025-10-07T20:56:01.974Z",
  "id": "ipsum eiusmod",
  "name": "consequat do",
  "nb_documents": 87,
  "owner_id": null,
  "owner_type": "reprehenderit ut dolore",
  "total_size": 14,
  "updated_at": "2025-10-07T20:56:01.974Z"
}
```

#### Responses \{#operation-libraries_get_v1_responses\}

200

Successful Response

###### chunk_size \{#operation-libraries_get_v1_responses_200_application-json_chunk_size\}

###### created_at \{#operation-libraries_get_v1_responses_200_application-json_created_at\}

###### description \{#operation-libraries_get_v1_responses_200_application-json_description\}

###### emoji \{#operation-libraries_get_v1_responses_200_application-json_emoji\}

###### explicit_user_members_count \{#operation-libraries_get_v1_responses_200_application-json_explicit_user_members_count\}

###### explicit_workspace_members_count \{#operation-libraries_get_v1_responses_200_application-json_explicit_workspace_members_count\}

###### generated_description \{#operation-libraries_get_v1_responses_200_application-json_generated_description\}

###### generated_name \{#operation-libraries_get_v1_responses_200_application-json_generated_name\}

Generated Name

###### id \{#operation-libraries_get_v1_responses_200_application-json_id\}

###### name \{#operation-libraries_get_v1_responses_200_application-json_name\}

###### nb_documents \{#operation-libraries_get_v1_responses_200_application-json_nb_documents\}

###### org_sharing_role \{#operation-libraries_get_v1_responses_200_application-json_org_sharing_role\}

###### owner_id \{#operation-libraries_get_v1_responses_200_application-json_owner_id\}

###### owner_type \{#operation-libraries_get_v1_responses_200_application-json_owner_type\}

###### total_size \{#operation-libraries_get_v1_responses_200_application-json_total_size\}

###### updated_at \{#operation-libraries_get_v1_responses_200_application-json_updated_at\}

### <b>PUT</b> /v1/libraries/\{library\_id\} \{#operation-libraries_update_v1\}

_Update a library._

Given a library id, you can update the name and description.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.libraries.librariesUpdateV1({
    libraryId: "e01880c3-d0b5-4a29-8b1b-abdb8ce917e4",
    updateLibraryRequest: {},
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

    res = mistral.beta.libraries.libraries_update_v1(library_id="e01880c3-d0b5-4a29-8b1b-abdb8ce917e4")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/libraries/{library_id} \
 -X PUT \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Parameters \{#operation-libraries_update_v1_parameters\}

###### library_id \{#operation-libraries_update_v1_parameters_library_id\}

#### Request Example \{#operation-libraries_update_v1_request-examples\}

```json
{}
```

#### Request Body \{#operation-libraries_update_v1_request\}

###### description \{#operation-libraries_update_v1_request_description\}

###### name \{#operation-libraries_update_v1_request_name\}

#### Responses Examples \{#operation-libraries_update_v1_responses-examples\}

200

```json
{
  "chunk_size": null,
  "created_at": "2025-10-07T20:56:01.974Z",
  "id": "ipsum eiusmod",
  "name": "consequat do",
  "nb_documents": 87,
  "owner_id": null,
  "owner_type": "reprehenderit ut dolore",
  "total_size": 14,
  "updated_at": "2025-10-07T20:56:01.974Z"
}
```

#### Responses \{#operation-libraries_update_v1_responses\}

200

Successful Response

###### chunk_size \{#operation-libraries_update_v1_responses_200_application-json_chunk_size\}

###### created_at \{#operation-libraries_update_v1_responses_200_application-json_created_at\}

###### description \{#operation-libraries_update_v1_responses_200_application-json_description\}

###### emoji \{#operation-libraries_update_v1_responses_200_application-json_emoji\}

###### explicit_user_members_count \{#operation-libraries_update_v1_responses_200_application-json_explicit_user_members_count\}

###### explicit_workspace_members_count \{#operation-libraries_update_v1_responses_200_application-json_explicit_workspace_members_count\}

###### generated_description \{#operation-libraries_update_v1_responses_200_application-json_generated_description\}

###### generated_name \{#operation-libraries_update_v1_responses_200_application-json_generated_name\}

Generated Name

###### id \{#operation-libraries_update_v1_responses_200_application-json_id\}

###### name \{#operation-libraries_update_v1_responses_200_application-json_name\}

###### nb_documents \{#operation-libraries_update_v1_responses_200_application-json_nb_documents\}

###### org_sharing_role \{#operation-libraries_update_v1_responses_200_application-json_org_sharing_role\}

###### owner_id \{#operation-libraries_update_v1_responses_200_application-json_owner_id\}

###### owner_type \{#operation-libraries_update_v1_responses_200_application-json_owner_type\}

###### total_size \{#operation-libraries_update_v1_responses_200_application-json_total_size\}

###### updated_at \{#operation-libraries_update_v1_responses_200_application-json_updated_at\}

### <b>DELETE</b> /v1/libraries/\{library\_id\} \{#operation-libraries_delete_v1\}

_Delete a library and all of it's document._

Given a library id, deletes it together with all documents that have been uploaded to that library. Warning: the response will change from 200 (returning the deleted library) to 204 No Content in a future version.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.libraries.delete({
    libraryId: "6cad0b6e-fd2e-4d11-a48b-21d30fb7c17a",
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

    res = mistral.beta.libraries.delete(library_id="6cad0b6e-fd2e-4d11-a48b-21d30fb7c17a")

    assert res is not None

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/libraries/{library_id} \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-libraries_delete_v1_parameters\}

###### library_id \{#operation-libraries_delete_v1_parameters_library_id\}

#### Responses Examples \{#operation-libraries_delete_v1_responses-examples\}

200

```json
{
  "chunk_size": null,
  "created_at": "2025-10-07T20:56:01.974Z",
  "id": "ipsum eiusmod",
  "name": "consequat do",
  "nb_documents": 87,
  "owner_id": null,
  "owner_type": "reprehenderit ut dolore",
  "total_size": 14,
  "updated_at": "2025-10-07T20:56:01.974Z"
}
```

#### Responses \{#operation-libraries_delete_v1_responses\}

200

Library deleted (deprecated, will be removed in favor of 204).

###### chunk_size \{#operation-libraries_delete_v1_responses_200_application-json_chunk_size\}

###### created_at \{#operation-libraries_delete_v1_responses_200_application-json_created_at\}

###### description \{#operation-libraries_delete_v1_responses_200_application-json_description\}

###### emoji \{#operation-libraries_delete_v1_responses_200_application-json_emoji\}

###### explicit_user_members_count \{#operation-libraries_delete_v1_responses_200_application-json_explicit_user_members_count\}

###### explicit_workspace_members_count \{#operation-libraries_delete_v1_responses_200_application-json_explicit_workspace_members_count\}

###### generated_description \{#operation-libraries_delete_v1_responses_200_application-json_generated_description\}

###### generated_name \{#operation-libraries_delete_v1_responses_200_application-json_generated_name\}

Generated Name

###### id \{#operation-libraries_delete_v1_responses_200_application-json_id\}

###### name \{#operation-libraries_delete_v1_responses_200_application-json_name\}

###### nb_documents \{#operation-libraries_delete_v1_responses_200_application-json_nb_documents\}

###### org_sharing_role \{#operation-libraries_delete_v1_responses_200_application-json_org_sharing_role\}

###### owner_id \{#operation-libraries_delete_v1_responses_200_application-json_owner_id\}

###### owner_type \{#operation-libraries_delete_v1_responses_200_application-json_owner_type\}

###### total_size \{#operation-libraries_delete_v1_responses_200_application-json_total_size\}

###### updated_at \{#operation-libraries_delete_v1_responses_200_application-json_updated_at\}

### <b>PATCH</b> /v1/libraries/\{library\_id\} \{#operation-libraries_patch_v1\}

_Update a library._

Given a library id, you can update the name and description.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.libraries.update({
    libraryId: "74a30b7a-ba52-49f7-a8a3-7157e1adf565",
    updateLibraryRequest: {},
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

    res = mistral.beta.libraries.update(library_id="74a30b7a-ba52-49f7-a8a3-7157e1adf565")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/libraries/{library_id} \
 -X PATCH \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Parameters \{#operation-libraries_patch_v1_parameters\}

###### library_id \{#operation-libraries_patch_v1_parameters_library_id\}

#### Request Example \{#operation-libraries_patch_v1_request-examples\}

```json
{}
```

#### Request Body \{#operation-libraries_patch_v1_request\}

###### description \{#operation-libraries_patch_v1_request_description\}

###### name \{#operation-libraries_patch_v1_request_name\}

#### Responses Examples \{#operation-libraries_patch_v1_responses-examples\}

200

```json
{
  "chunk_size": null,
  "created_at": "2025-10-07T20:56:01.974Z",
  "id": "ipsum eiusmod",
  "name": "consequat do",
  "nb_documents": 87,
  "owner_id": null,
  "owner_type": "reprehenderit ut dolore",
  "total_size": 14,
  "updated_at": "2025-10-07T20:56:01.974Z"
}
```

#### Responses \{#operation-libraries_patch_v1_responses\}

200

Successful Response

###### chunk_size \{#operation-libraries_patch_v1_responses_200_application-json_chunk_size\}

###### created_at \{#operation-libraries_patch_v1_responses_200_application-json_created_at\}

###### description \{#operation-libraries_patch_v1_responses_200_application-json_description\}

###### emoji \{#operation-libraries_patch_v1_responses_200_application-json_emoji\}

###### explicit_user_members_count \{#operation-libraries_patch_v1_responses_200_application-json_explicit_user_members_count\}

###### explicit_workspace_members_count \{#operation-libraries_patch_v1_responses_200_application-json_explicit_workspace_members_count\}

###### generated_description \{#operation-libraries_patch_v1_responses_200_application-json_generated_description\}

###### generated_name \{#operation-libraries_patch_v1_responses_200_application-json_generated_name\}

Generated Name

###### id \{#operation-libraries_patch_v1_responses_200_application-json_id\}

###### name \{#operation-libraries_patch_v1_responses_200_application-json_name\}

###### nb_documents \{#operation-libraries_patch_v1_responses_200_application-json_nb_documents\}

###### org_sharing_role \{#operation-libraries_patch_v1_responses_200_application-json_org_sharing_role\}

###### owner_id \{#operation-libraries_patch_v1_responses_200_application-json_owner_id\}

###### owner_type \{#operation-libraries_patch_v1_responses_200_application-json_owner_type\}

###### total_size \{#operation-libraries_patch_v1_responses_200_application-json_total_size\}

###### updated_at \{#operation-libraries_patch_v1_responses_200_application-json_updated_at\}
