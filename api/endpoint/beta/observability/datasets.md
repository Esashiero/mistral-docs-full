# Beta Observability Datasets

Source: /api/endpoint/beta/observability/datasets

> (beta) Observability API - datasets.

## Beta Observability Datasets Endpoints

(beta) Observability API - datasets.

### <b>GET</b> /v1/observability/datasets \{#operation-get_datasets_v1_observability_datasets_get\}

_List existing datasets_

List existing datasets

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.datasets.list({});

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

    res = mistral.beta.observability.datasets.list(page_size=50, page=1)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/datasets \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_datasets_v1_observability_datasets_get_parameters\}

###### page_size \{#operation-get_datasets_v1_observability_datasets_get_parameters_page_size\}

###### page \{#operation-get_datasets_v1_observability_datasets_get_parameters_page\}

###### q \{#operation-get_datasets_v1_observability_datasets_get_parameters_q\}

#### Responses Examples \{#operation-get_datasets_v1_observability_datasets_get_responses-examples\}

200

```json
{
  "datasets": {
    "count": 87
  }
}
```

#### Responses \{#operation-get_datasets_v1_observability_datasets_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### datasets \{#operation-get_datasets_v1_observability_datasets_get_responses_200_application-json_datasets\}

##### PaginatedResultDatasetPreview \{#operation-get_datasets_v1_observability_datasets_get_responses_200_application-json_datasets_paginatedresultdatasetpreview\}

###### count \{#operation-get_datasets_v1_observability_datasets_get_responses_200_application-json_datasets_paginatedresultdatasetpreview_count\}

###### next \{#operation-get_datasets_v1_observability_datasets_get_responses_200_application-json_datasets_paginatedresultdatasetpreview_next\}

###### previous \{#operation-get_datasets_v1_observability_datasets_get_responses_200_application-json_datasets_paginatedresultdatasetpreview_previous\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### results \{#operation-get_datasets_v1_observability_datasets_get_responses_200_application-json_datasets_paginatedresultdatasetpreview_results\}

##### DatasetPreview \{#operation-get_datasets_v1_observability_datasets_get_responses_200_application-json_datasets_paginatedresultdatasetpreview_results_datasetpreview\}

###### created_at \{#operation-get_datasets_v1_observability_datasets_get_responses_200_application-json_datasets_paginatedresultdatasetpreview_results_datasetpreview_created_at\}

###### deleted_at \{#operation-get_datasets_v1_observability_datasets_get_responses_200_application-json_datasets_paginatedresultdatasetpreview_results_datasetpreview_deleted_at\}

###### description \{#operation-get_datasets_v1_observability_datasets_get_responses_200_application-json_datasets_paginatedresultdatasetpreview_results_datasetpreview_description\}

###### id \{#operation-get_datasets_v1_observability_datasets_get_responses_200_application-json_datasets_paginatedresultdatasetpreview_results_datasetpreview_id\}

###### metadata \{#operation-get_datasets_v1_observability_datasets_get_responses_200_application-json_datasets_paginatedresultdatasetpreview_results_datasetpreview_metadata\}

###### name \{#operation-get_datasets_v1_observability_datasets_get_responses_200_application-json_datasets_paginatedresultdatasetpreview_results_datasetpreview_name\}

###### owner_id \{#operation-get_datasets_v1_observability_datasets_get_responses_200_application-json_datasets_paginatedresultdatasetpreview_results_datasetpreview_owner_id\}

###### owner_type \{#operation-get_datasets_v1_observability_datasets_get_responses_200_application-json_datasets_paginatedresultdatasetpreview_results_datasetpreview_owner_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### slug \{#operation-get_datasets_v1_observability_datasets_get_responses_200_application-json_datasets_paginatedresultdatasetpreview_results_datasetpreview_slug\}

###### updated_at \{#operation-get_datasets_v1_observability_datasets_get_responses_200_application-json_datasets_paginatedresultdatasetpreview_results_datasetpreview_updated_at\}

###### workspace_id \{#operation-get_datasets_v1_observability_datasets_get_responses_200_application-json_datasets_paginatedresultdatasetpreview_results_datasetpreview_workspace_id\}

### <b>POST</b> /v1/observability/datasets \{#operation-create_dataset_v1_observability_datasets_post\}

_Create a new empty dataset_

Create a new empty dataset

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.datasets.create({
    name: "<value>",
    description: "citizen whoever sustenance necessary vibrant openly",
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

    res = mistral.beta.observability.datasets.create(name="<value>", description="citizen whoever sustenance necessary vibrant openly")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/datasets \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "description": "ipsum eiusmod",
  "name": "consequat do"
}'
```

#### Request Example \{#operation-create_dataset_v1_observability_datasets_post_request-examples\}

```json
{
  "description": "ipsum eiusmod",
  "name": "consequat do"
}
```

#### Request Body \{#operation-create_dataset_v1_observability_datasets_post_request\}

###### description \{#operation-create_dataset_v1_observability_datasets_post_request_description\}

###### metadata \{#operation-create_dataset_v1_observability_datasets_post_request_metadata\}

###### name \{#operation-create_dataset_v1_observability_datasets_post_request_name\}

#### Responses Examples \{#operation-create_dataset_v1_observability_datasets_post_responses-examples\}

201

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "deleted_at": null,
  "description": "ipsum eiusmod",
  "id": "consequat do",
  "name": "reprehenderit ut dolore",
  "owner_id": "occaecat dolor sit",
  "slug": "nostrud",
  "updated_at": "2025-10-07T20:56:01.974Z",
  "workspace_id": "aute aliqua aute commodo"
}
```

#### Server-Side Events \{#operation-create_dataset_v1_observability_datasets_post_responses\}

201

Successful Response

###### created_at \{#operation-create_dataset_v1_observability_datasets_post_responses_201_application-json_created_at\}

###### deleted_at \{#operation-create_dataset_v1_observability_datasets_post_responses_201_application-json_deleted_at\}

###### description \{#operation-create_dataset_v1_observability_datasets_post_responses_201_application-json_description\}

###### id \{#operation-create_dataset_v1_observability_datasets_post_responses_201_application-json_id\}

###### metadata \{#operation-create_dataset_v1_observability_datasets_post_responses_201_application-json_metadata\}

###### name \{#operation-create_dataset_v1_observability_datasets_post_responses_201_application-json_name\}

###### owner_id \{#operation-create_dataset_v1_observability_datasets_post_responses_201_application-json_owner_id\}

###### owner_type \{#operation-create_dataset_v1_observability_datasets_post_responses_201_application-json_owner_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### slug \{#operation-create_dataset_v1_observability_datasets_post_responses_201_application-json_slug\}

###### updated_at \{#operation-create_dataset_v1_observability_datasets_post_responses_201_application-json_updated_at\}

###### workspace_id \{#operation-create_dataset_v1_observability_datasets_post_responses_201_application-json_workspace_id\}

### <b>GET</b> /v1/observability/datasets/\{dataset\_id\} \{#operation-get_dataset_by_id_v1_observability_datasets_dataset_id_get\}

_Get dataset by ID or slug_

Get dataset by ID or slug

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.datasets.fetch({
    datasetId: "036fa362-e080-4fa5-beff-a334a70efb58",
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

    res = mistral.beta.observability.datasets.fetch(dataset_id="036fa362-e080-4fa5-beff-a334a70efb58")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/datasets/{dataset_id} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_dataset_by_id_v1_observability_datasets_dataset_id_get_parameters\}

###### dataset_id \{#operation-get_dataset_by_id_v1_observability_datasets_dataset_id_get_parameters_dataset_id\}

Dataset UUID or workspace-scoped slug. UUID-shaped values are always interpreted as dataset IDs.

#### Responses Examples \{#operation-get_dataset_by_id_v1_observability_datasets_dataset_id_get_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "deleted_at": null,
  "description": "ipsum eiusmod",
  "id": "consequat do",
  "name": "reprehenderit ut dolore",
  "owner_id": "occaecat dolor sit",
  "slug": "nostrud",
  "updated_at": "2025-10-07T20:56:01.974Z",
  "workspace_id": "aute aliqua aute commodo"
}
```

#### Responses \{#operation-get_dataset_by_id_v1_observability_datasets_dataset_id_get_responses\}

200

Successful Response

###### created_at \{#operation-get_dataset_by_id_v1_observability_datasets_dataset_id_get_responses_200_application-json_created_at\}

###### deleted_at \{#operation-get_dataset_by_id_v1_observability_datasets_dataset_id_get_responses_200_application-json_deleted_at\}

###### description \{#operation-get_dataset_by_id_v1_observability_datasets_dataset_id_get_responses_200_application-json_description\}

###### id \{#operation-get_dataset_by_id_v1_observability_datasets_dataset_id_get_responses_200_application-json_id\}

###### metadata \{#operation-get_dataset_by_id_v1_observability_datasets_dataset_id_get_responses_200_application-json_metadata\}

###### name \{#operation-get_dataset_by_id_v1_observability_datasets_dataset_id_get_responses_200_application-json_name\}

###### owner_id \{#operation-get_dataset_by_id_v1_observability_datasets_dataset_id_get_responses_200_application-json_owner_id\}

###### owner_type \{#operation-get_dataset_by_id_v1_observability_datasets_dataset_id_get_responses_200_application-json_owner_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### slug \{#operation-get_dataset_by_id_v1_observability_datasets_dataset_id_get_responses_200_application-json_slug\}

###### updated_at \{#operation-get_dataset_by_id_v1_observability_datasets_dataset_id_get_responses_200_application-json_updated_at\}

###### workspace_id \{#operation-get_dataset_by_id_v1_observability_datasets_dataset_id_get_responses_200_application-json_workspace_id\}

### <b>DELETE</b> /v1/observability/datasets/\{dataset\_id\} \{#operation-delete_dataset_v1_observability_datasets_dataset_id_delete\}

_Delete a dataset_

Delete a dataset

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  await mistral.beta.observability.datasets.delete({
    datasetId: "baf961a3-bb8e-4085-89ef-de9c5d8c4e77",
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

    mistral.beta.observability.datasets.delete(dataset_id="baf961a3-bb8e-4085-89ef-de9c5d8c4e77")

    # Use the SDK ...

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/datasets/{dataset_id} \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-delete_dataset_v1_observability_datasets_dataset_id_delete_parameters\}

###### dataset_id \{#operation-delete_dataset_v1_observability_datasets_dataset_id_delete_parameters_dataset_id\}

Dataset UUID or workspace-scoped slug. UUID-shaped values are always interpreted as dataset IDs.

### <b>PATCH</b> /v1/observability/datasets/\{dataset\_id\} \{#operation-update_dataset_v1_observability_datasets_dataset_id_patch\}

_Patch dataset_

Patch dataset

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.datasets.update({
    datasetId: "95be9afc-fc05-44a6-af9f-2362de1224f9",
    updateDatasetRequest: {},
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

    res = mistral.beta.observability.datasets.update(dataset_id="95be9afc-fc05-44a6-af9f-2362de1224f9")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/datasets/{dataset_id} \
 -X PATCH \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Parameters \{#operation-update_dataset_v1_observability_datasets_dataset_id_patch_parameters\}

###### dataset_id \{#operation-update_dataset_v1_observability_datasets_dataset_id_patch_parameters_dataset_id\}

Dataset UUID or workspace-scoped slug. UUID-shaped values are always interpreted as dataset IDs.

#### Request Example \{#operation-update_dataset_v1_observability_datasets_dataset_id_patch_request-examples\}

```json
{}
```

#### Request Body \{#operation-update_dataset_v1_observability_datasets_dataset_id_patch_request\}

###### description \{#operation-update_dataset_v1_observability_datasets_dataset_id_patch_request_description\}

###### metadata \{#operation-update_dataset_v1_observability_datasets_dataset_id_patch_request_metadata\}

###### name \{#operation-update_dataset_v1_observability_datasets_dataset_id_patch_request_name\}

#### Responses Examples \{#operation-update_dataset_v1_observability_datasets_dataset_id_patch_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "deleted_at": null,
  "description": "ipsum eiusmod",
  "id": "consequat do",
  "name": "reprehenderit ut dolore",
  "owner_id": "occaecat dolor sit",
  "slug": "nostrud",
  "updated_at": "2025-10-07T20:56:01.974Z",
  "workspace_id": "aute aliqua aute commodo"
}
```

#### Responses \{#operation-update_dataset_v1_observability_datasets_dataset_id_patch_responses\}

200

Successful Response

###### created_at \{#operation-update_dataset_v1_observability_datasets_dataset_id_patch_responses_200_application-json_created_at\}

###### deleted_at \{#operation-update_dataset_v1_observability_datasets_dataset_id_patch_responses_200_application-json_deleted_at\}

###### description \{#operation-update_dataset_v1_observability_datasets_dataset_id_patch_responses_200_application-json_description\}

###### id \{#operation-update_dataset_v1_observability_datasets_dataset_id_patch_responses_200_application-json_id\}

###### metadata \{#operation-update_dataset_v1_observability_datasets_dataset_id_patch_responses_200_application-json_metadata\}

###### name \{#operation-update_dataset_v1_observability_datasets_dataset_id_patch_responses_200_application-json_name\}

###### owner_id \{#operation-update_dataset_v1_observability_datasets_dataset_id_patch_responses_200_application-json_owner_id\}

###### owner_type \{#operation-update_dataset_v1_observability_datasets_dataset_id_patch_responses_200_application-json_owner_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### slug \{#operation-update_dataset_v1_observability_datasets_dataset_id_patch_responses_200_application-json_slug\}

###### updated_at \{#operation-update_dataset_v1_observability_datasets_dataset_id_patch_responses_200_application-json_updated_at\}

###### workspace_id \{#operation-update_dataset_v1_observability_datasets_dataset_id_patch_responses_200_application-json_workspace_id\}

### <b>GET</b> /v1/observability/datasets/\{dataset\_id\}/records \{#operation-get_dataset_records_v1_observability_datasets_dataset_id_records_get\}

_List existing records in the dataset_

List existing records in the dataset

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.datasets.listRecords({
    datasetId: "444d2a88-e636-4bc0-ab6c-919bedaed112",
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

    res = mistral.beta.observability.datasets.list_records(dataset_id="444d2a88-e636-4bc0-ab6c-919bedaed112", page_size=50, page=1)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/datasets/{dataset_id}/records \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_dataset_records_v1_observability_datasets_dataset_id_records_get_parameters\}

###### dataset_id \{#operation-get_dataset_records_v1_observability_datasets_dataset_id_records_get_parameters_dataset_id\}

Dataset UUID or workspace-scoped slug. UUID-shaped values are always interpreted as dataset IDs.

###### split \{#operation-get_dataset_records_v1_observability_datasets_dataset_id_records_get_parameters_split\}

Only the records of this split: those whose label at `split_path` equals it, as text.

###### split_path \{#operation-get_dataset_records_v1_observability_datasets_dataset_id_records_get_parameters_split_path\}

Where the split label is read in each record: `payload` or `properties`, then the nested keys, separated by dots. Only used with `split`.

###### page_size \{#operation-get_dataset_records_v1_observability_datasets_dataset_id_records_get_parameters_page_size\}

###### page \{#operation-get_dataset_records_v1_observability_datasets_dataset_id_records_get_parameters_page\}

#### Responses Examples \{#operation-get_dataset_records_v1_observability_datasets_dataset_id_records_get_responses-examples\}

200

```json
{
  "records": {
    "count": 87
  }
}
```

#### Responses \{#operation-get_dataset_records_v1_observability_datasets_dataset_id_records_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### records \{#operation-get_dataset_records_v1_observability_datasets_dataset_id_records_get_responses_200_application-json_records\}

##### PaginatedResultDatasetRecord \{#operation-get_dataset_records_v1_observability_datasets_dataset_id_records_get_responses_200_application-json_records_paginatedresultdatasetrecord\}

###### count \{#operation-get_dataset_records_v1_observability_datasets_dataset_id_records_get_responses_200_application-json_records_paginatedresultdatasetrecord_count\}

###### next \{#operation-get_dataset_records_v1_observability_datasets_dataset_id_records_get_responses_200_application-json_records_paginatedresultdatasetrecord_next\}

###### previous \{#operation-get_dataset_records_v1_observability_datasets_dataset_id_records_get_responses_200_application-json_records_paginatedresultdatasetrecord_previous\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### results \{#operation-get_dataset_records_v1_observability_datasets_dataset_id_records_get_responses_200_application-json_records_paginatedresultdatasetrecord_results\}

##### DatasetRecord \{#operation-get_dataset_records_v1_observability_datasets_dataset_id_records_get_responses_200_application-json_records_paginatedresultdatasetrecord_results_datasetrecord\}

###### created_at \{#operation-get_dataset_records_v1_observability_datasets_dataset_id_records_get_responses_200_application-json_records_paginatedresultdatasetrecord_results_datasetrecord_created_at\}

###### dataset_id \{#operation-get_dataset_records_v1_observability_datasets_dataset_id_records_get_responses_200_application-json_records_paginatedresultdatasetrecord_results_datasetrecord_dataset_id\}

###### deleted_at \{#operation-get_dataset_records_v1_observability_datasets_dataset_id_records_get_responses_200_application-json_records_paginatedresultdatasetrecord_results_datasetrecord_deleted_at\}

###### id \{#operation-get_dataset_records_v1_observability_datasets_dataset_id_records_get_responses_200_application-json_records_paginatedresultdatasetrecord_results_datasetrecord_id\}

###### payload \{#operation-get_dataset_records_v1_observability_datasets_dataset_id_records_get_responses_200_application-json_records_paginatedresultdatasetrecord_results_datasetrecord_payload\}

Caller-authored input object stored on a dataset record.

###### properties \{#operation-get_dataset_records_v1_observability_datasets_dataset_id_records_get_responses_200_application-json_records_paginatedresultdatasetrecord_results_datasetrecord_properties\}

###### source \{#operation-get_dataset_records_v1_observability_datasets_dataset_id_records_get_responses_200_application-json_records_paginatedresultdatasetrecord_results_datasetrecord_source\}

###### updated_at \{#operation-get_dataset_records_v1_observability_datasets_dataset_id_records_get_responses_200_application-json_records_paginatedresultdatasetrecord_results_datasetrecord_updated_at\}

### <b>POST</b> /v1/observability/datasets/\{dataset\_id\}/records \{#operation-create_dataset_record_v1_observability_datasets_dataset_id_records_post\}

_Add a record to the dataset_

Add a record to the dataset

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.datasets.createRecord({
    datasetId: "4c54ed13-1459-44e1-8696-1a6df06f7177",
    createDatasetRecordRequest: {
      payload: {
        "messages": [
          {
            "key": "<value>",
          },
          {
            "key": "<value>",
            "key1": "<value>",
          },
        ],
      },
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

    res = mistral.beta.observability.datasets.create_record(dataset_id="4c54ed13-1459-44e1-8696-1a6df06f7177", payload={
        "messages": [
            {
                "key": "<value>",
            },
            {
                "key": "<value>",
                "key1": "<value>",
            },
        ],
    }, source="DIRECT_INPUT")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/datasets/{dataset_id}/records \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "payload": [
    null
  ]
}'
```

#### Parameters \{#operation-create_dataset_record_v1_observability_datasets_dataset_id_records_post_parameters\}

###### dataset_id \{#operation-create_dataset_record_v1_observability_datasets_dataset_id_records_post_parameters_dataset_id\}

Dataset UUID or workspace-scoped slug. UUID-shaped values are always interpreted as dataset IDs.

#### Request Example \{#operation-create_dataset_record_v1_observability_datasets_dataset_id_records_post_request-examples\}

```json
{
  "payload": [
    null
  ]
}
```

#### Request Body \{#operation-create_dataset_record_v1_observability_datasets_dataset_id_records_post_request\}

###### payload \{#operation-create_dataset_record_v1_observability_datasets_dataset_id_records_post_request_payload\}

Caller-authored input object stored on a dataset record.

###### properties \{#operation-create_dataset_record_v1_observability_datasets_dataset_id_records_post_request_properties\}

###### source \{#operation-create_dataset_record_v1_observability_datasets_dataset_id_records_post_request_source\}

Caller-declared channel that initiated record creation. This value does not certify that the payload is an unmodified copy of its source.

_Default Value:_ `"DIRECT_INPUT"`

#### Responses Examples \{#operation-create_dataset_record_v1_observability_datasets_dataset_id_records_post_responses-examples\}

201

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "dataset_id": "ipsum eiusmod",
  "deleted_at": null,
  "id": "consequat do",
  "payload": [
    null
  ],
  "properties": [
    null
  ],
  "source": "EXPLORER",
  "updated_at": "2025-10-07T20:56:01.974Z"
}
```

#### Server-Side Events \{#operation-create_dataset_record_v1_observability_datasets_dataset_id_records_post_responses\}

201

Successful Response

###### created_at \{#operation-create_dataset_record_v1_observability_datasets_dataset_id_records_post_responses_201_application-json_created_at\}

###### dataset_id \{#operation-create_dataset_record_v1_observability_datasets_dataset_id_records_post_responses_201_application-json_dataset_id\}

###### deleted_at \{#operation-create_dataset_record_v1_observability_datasets_dataset_id_records_post_responses_201_application-json_deleted_at\}

###### id \{#operation-create_dataset_record_v1_observability_datasets_dataset_id_records_post_responses_201_application-json_id\}

###### payload \{#operation-create_dataset_record_v1_observability_datasets_dataset_id_records_post_responses_201_application-json_payload\}

Caller-authored input object stored on a dataset record.

###### properties \{#operation-create_dataset_record_v1_observability_datasets_dataset_id_records_post_responses_201_application-json_properties\}

###### source \{#operation-create_dataset_record_v1_observability_datasets_dataset_id_records_post_responses_201_application-json_source\}

###### updated_at \{#operation-create_dataset_record_v1_observability_datasets_dataset_id_records_post_responses_201_application-json_updated_at\}

### <b>POST</b> /v1/observability/datasets/\{dataset\_id\}/records/bulk \{#operation-create_dataset_records_v1_observability_datasets_dataset_id_records_bulk_post\}

_Add several records to the dataset_

Creates 1 to 100 records in one transaction: if one record is invalid, none is created. Records are returned in the request order.

cURL

```curl
curl https://api.mistral.ai/v1/observability/datasets/{dataset_id}/records/bulk \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "records": [
    {
      "payload": [
        null
      ]
    }
  ]
}'
```

#### Parameters \{#operation-create_dataset_records_v1_observability_datasets_dataset_id_records_bulk_post_parameters\}

###### dataset_id \{#operation-create_dataset_records_v1_observability_datasets_dataset_id_records_bulk_post_parameters_dataset_id\}

Dataset UUID or workspace-scoped slug. UUID-shaped values are always interpreted as dataset IDs.

#### Request Example \{#operation-create_dataset_records_v1_observability_datasets_dataset_id_records_bulk_post_request-examples\}

```json
{
  "records": [
    {
      "payload": [
        null
      ]
    }
  ]
}
```

#### Request Body \{#operation-create_dataset_records_v1_observability_datasets_dataset_id_records_bulk_post_request\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"},{"title":"Min Items: 1","variant":"warning"},{"title":"Max Items: 100","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### records \{#operation-create_dataset_records_v1_observability_datasets_dataset_id_records_bulk_post_request_records\}

Records to add. They are created together: if one is invalid, none is created.

##### CreateDatasetRecordsItem \{#operation-create_dataset_records_v1_observability_datasets_dataset_id_records_bulk_post_request_records_createdatasetrecordsitem\}

###### id \{#operation-create_dataset_records_v1_observability_datasets_dataset_id_records_bulk_post_request_records_createdatasetrecordsitem_id\}

Optional client-generated record ID, to retry safely: a record with this ID that already exists in the dataset is returned as is instead of being created again.

###### payload \{#operation-create_dataset_records_v1_observability_datasets_dataset_id_records_bulk_post_request_records_createdatasetrecordsitem_payload\}

Caller-authored input object stored on a dataset record.

###### properties \{#operation-create_dataset_records_v1_observability_datasets_dataset_id_records_bulk_post_request_records_createdatasetrecordsitem_properties\}

###### source \{#operation-create_dataset_records_v1_observability_datasets_dataset_id_records_bulk_post_request_records_createdatasetrecordsitem_source\}

Caller-declared channel that initiated record creation. This value does not certify that the payload is an unmodified copy of its source.

_Default Value:_ `"DIRECT_INPUT"`

#### Responses Examples \{#operation-create_dataset_records_v1_observability_datasets_dataset_id_records_bulk_post_responses-examples\}

201

```json
{
  "records": [
    {
      "created_at": "2025-10-07T20:56:01.974Z",
      "dataset_id": "ipsum eiusmod",
      "deleted_at": null,
      "id": "consequat do",
      "payload": [
        null
      ],
      "properties": [
        null
      ],
      "source": "EXPLORER",
      "updated_at": "2025-10-07T20:56:01.974Z"
    }
  ]
}
```

#### Server-Side Events \{#operation-create_dataset_records_v1_observability_datasets_dataset_id_records_bulk_post_responses\}

201

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### records \{#operation-create_dataset_records_v1_observability_datasets_dataset_id_records_bulk_post_responses_201_application-json_records\}

##### DatasetRecord \{#operation-create_dataset_records_v1_observability_datasets_dataset_id_records_bulk_post_responses_201_application-json_records_datasetrecord\}

###### created_at \{#operation-create_dataset_records_v1_observability_datasets_dataset_id_records_bulk_post_responses_201_application-json_records_datasetrecord_created_at\}

###### dataset_id \{#operation-create_dataset_records_v1_observability_datasets_dataset_id_records_bulk_post_responses_201_application-json_records_datasetrecord_dataset_id\}

###### deleted_at \{#operation-create_dataset_records_v1_observability_datasets_dataset_id_records_bulk_post_responses_201_application-json_records_datasetrecord_deleted_at\}

###### id \{#operation-create_dataset_records_v1_observability_datasets_dataset_id_records_bulk_post_responses_201_application-json_records_datasetrecord_id\}

###### payload \{#operation-create_dataset_records_v1_observability_datasets_dataset_id_records_bulk_post_responses_201_application-json_records_datasetrecord_payload\}

Caller-authored input object stored on a dataset record.

###### properties \{#operation-create_dataset_records_v1_observability_datasets_dataset_id_records_bulk_post_responses_201_application-json_records_datasetrecord_properties\}

###### source \{#operation-create_dataset_records_v1_observability_datasets_dataset_id_records_bulk_post_responses_201_application-json_records_datasetrecord_source\}

###### updated_at \{#operation-create_dataset_records_v1_observability_datasets_dataset_id_records_bulk_post_responses_201_application-json_records_datasetrecord_updated_at\}

### <b>POST</b> /v1/observability/datasets/\{dataset\_id\}/imports/from-file \{#operation-post_dataset_records_from_file_v1_observability_datasets_dataset_id_imports_from_file_post\}

_Populate the dataset with records from an uploaded file_

Populate the dataset with records from an uploaded file

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.datasets.importFromFile({
    datasetId: "1c96c925-cc58-4529-863d-9fe66a6f1924",
    importDatasetFromFileRequest: {
      fileId: "<id>",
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

    res = mistral.beta.observability.datasets.import_from_file(dataset_id="1c96c925-cc58-4529-863d-9fe66a6f1924", file_id="<id>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/datasets/{dataset_id}/imports/from-file \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "file_id": "ipsum eiusmod"
}'
```

#### Parameters \{#operation-post_dataset_records_from_file_v1_observability_datasets_dataset_id_imports_from_file_post_parameters\}

###### dataset_id \{#operation-post_dataset_records_from_file_v1_observability_datasets_dataset_id_imports_from_file_post_parameters_dataset_id\}

Dataset UUID or workspace-scoped slug. UUID-shaped values are always interpreted as dataset IDs.

#### Request Example \{#operation-post_dataset_records_from_file_v1_observability_datasets_dataset_id_imports_from_file_post_request-examples\}

```json
{
  "file_id": "ipsum eiusmod"
}
```

#### Request Body \{#operation-post_dataset_records_from_file_v1_observability_datasets_dataset_id_imports_from_file_post_request\}

###### file_id \{#operation-post_dataset_records_from_file_v1_observability_datasets_dataset_id_imports_from_file_post_request_file_id\}

#### Responses Examples \{#operation-post_dataset_records_from_file_v1_observability_datasets_dataset_id_imports_from_file_post_responses-examples\}

202

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "creator_id": "ipsum eiusmod",
  "dataset_id": "consequat do",
  "deleted_at": null,
  "id": "reprehenderit ut dolore",
  "status": "RUNNING",
  "updated_at": "2025-10-07T20:56:01.974Z",
  "workspace_id": "occaecat dolor sit"
}
```

#### Server-Side Events \{#operation-post_dataset_records_from_file_v1_observability_datasets_dataset_id_imports_from_file_post_responses\}

202

Successful Response

###### created_at \{#operation-post_dataset_records_from_file_v1_observability_datasets_dataset_id_imports_from_file_post_responses_202_application-json_created_at\}

###### creator_id \{#operation-post_dataset_records_from_file_v1_observability_datasets_dataset_id_imports_from_file_post_responses_202_application-json_creator_id\}

###### creator_type \{#operation-post_dataset_records_from_file_v1_observability_datasets_dataset_id_imports_from_file_post_responses_202_application-json_creator_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### dataset_id \{#operation-post_dataset_records_from_file_v1_observability_datasets_dataset_id_imports_from_file_post_responses_202_application-json_dataset_id\}

###### deleted_at \{#operation-post_dataset_records_from_file_v1_observability_datasets_dataset_id_imports_from_file_post_responses_202_application-json_deleted_at\}

###### id \{#operation-post_dataset_records_from_file_v1_observability_datasets_dataset_id_imports_from_file_post_responses_202_application-json_id\}

###### message \{#operation-post_dataset_records_from_file_v1_observability_datasets_dataset_id_imports_from_file_post_responses_202_application-json_message\}

###### progress \{#operation-post_dataset_records_from_file_v1_observability_datasets_dataset_id_imports_from_file_post_responses_202_application-json_progress\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### result \{#operation-post_dataset_records_from_file_v1_observability_datasets_dataset_id_imports_from_file_post_responses_202_application-json_result\}

Source-agnostic counts for a completed dataset import.

##### DatasetImportResult \{#operation-post_dataset_records_from_file_v1_observability_datasets_dataset_id_imports_from_file_post_responses_202_application-json_result_datasetimportresult\}

Source-agnostic counts for a completed dataset import.

###### imported_record_count \{#operation-post_dataset_records_from_file_v1_observability_datasets_dataset_id_imports_from_file_post_responses_202_application-json_result_datasetimportresult_imported_record_count\}

###### requested_record_count \{#operation-post_dataset_records_from_file_v1_observability_datasets_dataset_id_imports_from_file_post_responses_202_application-json_result_datasetimportresult_requested_record_count\}

###### skipped_record_count \{#operation-post_dataset_records_from_file_v1_observability_datasets_dataset_id_imports_from_file_post_responses_202_application-json_result_datasetimportresult_skipped_record_count\}

###### status \{#operation-post_dataset_records_from_file_v1_observability_datasets_dataset_id_imports_from_file_post_responses_202_application-json_status\}

###### updated_at \{#operation-post_dataset_records_from_file_v1_observability_datasets_dataset_id_imports_from_file_post_responses_202_application-json_updated_at\}

###### workspace_id \{#operation-post_dataset_records_from_file_v1_observability_datasets_dataset_id_imports_from_file_post_responses_202_application-json_workspace_id\}

### <b>POST</b> /v1/observability/datasets/\{dataset\_id\}/imports/from-spans \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post\}

_Populate the dataset with records mapped from telemetry spans_

Starts an asynchronous import of the requested telemetry spans. References not returned by the tenant-scoped telemetry query are skipped without distinguishing absence from access restrictions.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.datasets.importFromSpans({
    datasetId: "<id>",
    importDatasetFromSpansRequest: {
      spanReferences: [
        {
          traceId: "<id>",
          spanId: "<id>",
        },
      ],
      mappingContract: {
        version: 1,
        mappings: [
          {
            targetField: "<value>",
            sourceField: {
              namespace: "span_attributes",
              key: "<key>",
            },
          },
        ],
      },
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

    res = mistral.beta.observability.datasets.import_from_spans(dataset_id="fd9efcfd-d8a6-4c7b-82cb-b2f9bde2b4bf", span_references=[
        {
            "trace_id": "<id>",
            "span_id": "<id>",
        },
    ], mapping_contract={
        "version": 1,
        "mappings": [
            {
                "target_field": "<value>",
                "source_field": {
                    "namespace": "span_attributes",
                    "key": "<key>",
                },
            },
        ],
    })

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/datasets/{dataset_id}/imports/from-spans \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "mapping_contract": {
    "mappings": [
      {
        "source_field": {
          "key": "ipsum eiusmod",
          "namespace": "span_attributes"
        },
        "target_field": "consequat do"
      }
    ],
    "version": 87
  },
  "span_references": [
    {
      "span_id": "reprehenderit ut dolore",
      "trace_id": "occaecat dolor sit"
    }
  ]
}'
```

#### Parameters \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_parameters\}

###### dataset_id \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_parameters_dataset_id\}

Dataset UUID or workspace-scoped slug. UUID-shaped values are always interpreted as dataset IDs.

#### Request Example \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_request-examples\}

```json
{
  "mapping_contract": {
    "mappings": [
      {
        "source_field": {
          "key": "ipsum eiusmod",
          "namespace": "span_attributes"
        },
        "target_field": "consequat do"
      }
    ],
    "version": 87
  },
  "span_references": [
    {
      "span_id": "reprehenderit ut dolore",
      "trace_id": "occaecat dolor sit"
    }
  ]
}
```

#### Request Body \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_request\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### mapping_contract \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_request_mapping_contract\}

Mapping rules applied independently to every requested telemetry span.

Version 1 mappings are optional per span: a missing, null, blank-string, or empty-array
source omits the target key. JSON object and array strings become structured values;
scalar-looking and malformed JSON strings remain strings.

##### SpanDatasetMappingContract \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_request_mapping_contract_spandatasetmappingcontract\}

Mapping rules applied independently to every requested telemetry span.

Version 1 mappings are optional per span: a missing, null, blank-string, or empty-array
source omits the target key. JSON object and array strings become structured values;
scalar-looking and malformed JSON strings remain strings.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### mappings \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_request_mapping_contract_spandatasetmappingcontract_mappings\}

##### SpanDatasetMapping \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_request_mapping_contract_spandatasetmappingcontract_mappings_spandatasetmapping\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### source_field \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_request_mapping_contract_spandatasetmappingcontract_mappings_spandatasetmapping_source_field\}

##### SpanDatasetSourceReference \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_request_mapping_contract_spandatasetmappingcontract_mappings_spandatasetmapping_source_field_spandatasetsourcereference\}

###### key \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_request_mapping_contract_spandatasetmappingcontract_mappings_spandatasetmapping_source_field_spandatasetsourcereference_key\}

Literal attribute dictionary key; dots do not denote a nested path.

###### namespace \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_request_mapping_contract_spandatasetmappingcontract_mappings_spandatasetmapping_source_field_spandatasetsourcereference_namespace\}

Attribute maps that may supply dataset payload values.

###### target_field \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_request_mapping_contract_spandatasetmappingcontract_mappings_spandatasetmapping_target_field\}

Literal top-level key to create in the dataset record payload.

###### version \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_request_mapping_contract_spandatasetmappingcontract_version\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"},{"title":"Min Items: 1","variant":"warning"},{"title":"Max Items: 500","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### span_references \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_request_span_references\}

Spans to attempt to import; unavailable references are skipped, and trace and span IDs are attached as record properties automatically.

##### TelemetrySpanReference \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_request_span_references_telemetryspanreference\}

Immutable provenance used to identify a telemetry span.

###### span_id \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_request_span_references_telemetryspanreference_span_id\}

###### trace_id \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_request_span_references_telemetryspanreference_trace_id\}

#### Responses Examples \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_responses-examples\}

202

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "creator_id": "ipsum eiusmod",
  "dataset_id": "consequat do",
  "deleted_at": null,
  "id": "reprehenderit ut dolore",
  "status": "RUNNING",
  "updated_at": "2025-10-07T20:56:01.974Z",
  "workspace_id": "occaecat dolor sit"
}
```

#### Server-Side Events \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_responses\}

202

Successful Response

###### created_at \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_responses_202_application-json_created_at\}

###### creator_id \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_responses_202_application-json_creator_id\}

###### creator_type \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_responses_202_application-json_creator_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### dataset_id \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_responses_202_application-json_dataset_id\}

###### deleted_at \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_responses_202_application-json_deleted_at\}

###### id \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_responses_202_application-json_id\}

###### message \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_responses_202_application-json_message\}

###### progress \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_responses_202_application-json_progress\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### result \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_responses_202_application-json_result\}

Source-agnostic counts for a completed dataset import.

##### DatasetImportResult \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_responses_202_application-json_result_datasetimportresult\}

Source-agnostic counts for a completed dataset import.

###### imported_record_count \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_responses_202_application-json_result_datasetimportresult_imported_record_count\}

###### requested_record_count \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_responses_202_application-json_result_datasetimportresult_requested_record_count\}

###### skipped_record_count \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_responses_202_application-json_result_datasetimportresult_skipped_record_count\}

###### status \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_responses_202_application-json_status\}

###### updated_at \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_responses_202_application-json_updated_at\}

###### workspace_id \{#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_responses_202_application-json_workspace_id\}

### <b>POST</b> /v1/observability/datasets/\{dataset\_id\}/imports/from-dataset \{#operation-post_dataset_records_from_dataset_v1_observability_datasets_dataset_id_imports_from_dataset_post\}

_Populate the dataset with records from another dataset_

Populate the dataset with records from another dataset

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.datasets.importFromDatasetRecords({
    datasetId: "ada96a08-d724-4e5c-9111-aaf1bdb7d588",
    importDatasetFromDatasetRequest: {
      datasetRecordIds: [
        "58fe798a-537b-4c61-9efc-d1d96d5d264a",
        "cfa1d197-deda-456e-906b-dd84dccfcd17",
      ],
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

    res = mistral.beta.observability.datasets.import_from_dataset_records(dataset_id="ada96a08-d724-4e5c-9111-aaf1bdb7d588", dataset_record_ids=[
        "58fe798a-537b-4c61-9efc-d1d96d5d264a",
        "cfa1d197-deda-456e-906b-dd84dccfcd17",
    ])

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/datasets/{dataset_id}/imports/from-dataset \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "dataset_record_ids": [
    "ipsum eiusmod"
  ]
}'
```

#### Parameters \{#operation-post_dataset_records_from_dataset_v1_observability_datasets_dataset_id_imports_from_dataset_post_parameters\}

###### dataset_id \{#operation-post_dataset_records_from_dataset_v1_observability_datasets_dataset_id_imports_from_dataset_post_parameters_dataset_id\}

Dataset UUID or workspace-scoped slug. UUID-shaped values are always interpreted as dataset IDs.

#### Request Example \{#operation-post_dataset_records_from_dataset_v1_observability_datasets_dataset_id_imports_from_dataset_post_request-examples\}

```json
{
  "dataset_record_ids": [
    "ipsum eiusmod"
  ]
}
```

#### Request Body \{#operation-post_dataset_records_from_dataset_v1_observability_datasets_dataset_id_imports_from_dataset_post_request\}

###### dataset_record_ids \{#operation-post_dataset_records_from_dataset_v1_observability_datasets_dataset_id_imports_from_dataset_post_request_dataset_record_ids\}

#### Responses Examples \{#operation-post_dataset_records_from_dataset_v1_observability_datasets_dataset_id_imports_from_dataset_post_responses-examples\}

202

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "creator_id": "ipsum eiusmod",
  "dataset_id": "consequat do",
  "deleted_at": null,
  "id": "reprehenderit ut dolore",
  "status": "RUNNING",
  "updated_at": "2025-10-07T20:56:01.974Z",
  "workspace_id": "occaecat dolor sit"
}
```

#### Server-Side Events \{#operation-post_dataset_records_from_dataset_v1_observability_datasets_dataset_id_imports_from_dataset_post_responses\}

202

Successful Response

###### created_at \{#operation-post_dataset_records_from_dataset_v1_observability_datasets_dataset_id_imports_from_dataset_post_responses_202_application-json_created_at\}

###### creator_id \{#operation-post_dataset_records_from_dataset_v1_observability_datasets_dataset_id_imports_from_dataset_post_responses_202_application-json_creator_id\}

###### creator_type \{#operation-post_dataset_records_from_dataset_v1_observability_datasets_dataset_id_imports_from_dataset_post_responses_202_application-json_creator_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### dataset_id \{#operation-post_dataset_records_from_dataset_v1_observability_datasets_dataset_id_imports_from_dataset_post_responses_202_application-json_dataset_id\}

###### deleted_at \{#operation-post_dataset_records_from_dataset_v1_observability_datasets_dataset_id_imports_from_dataset_post_responses_202_application-json_deleted_at\}

###### id \{#operation-post_dataset_records_from_dataset_v1_observability_datasets_dataset_id_imports_from_dataset_post_responses_202_application-json_id\}

###### message \{#operation-post_dataset_records_from_dataset_v1_observability_datasets_dataset_id_imports_from_dataset_post_responses_202_application-json_message\}

###### progress \{#operation-post_dataset_records_from_dataset_v1_observability_datasets_dataset_id_imports_from_dataset_post_responses_202_application-json_progress\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### result \{#operation-post_dataset_records_from_dataset_v1_observability_datasets_dataset_id_imports_from_dataset_post_responses_202_application-json_result\}

Source-agnostic counts for a completed dataset import.

##### DatasetImportResult \{#operation-post_dataset_records_from_dataset_v1_observability_datasets_dataset_id_imports_from_dataset_post_responses_202_application-json_result_datasetimportresult\}

Source-agnostic counts for a completed dataset import.

###### imported_record_count \{#operation-post_dataset_records_from_dataset_v1_observability_datasets_dataset_id_imports_from_dataset_post_responses_202_application-json_result_datasetimportresult_imported_record_count\}

###### requested_record_count \{#operation-post_dataset_records_from_dataset_v1_observability_datasets_dataset_id_imports_from_dataset_post_responses_202_application-json_result_datasetimportresult_requested_record_count\}

###### skipped_record_count \{#operation-post_dataset_records_from_dataset_v1_observability_datasets_dataset_id_imports_from_dataset_post_responses_202_application-json_result_datasetimportresult_skipped_record_count\}

###### status \{#operation-post_dataset_records_from_dataset_v1_observability_datasets_dataset_id_imports_from_dataset_post_responses_202_application-json_status\}

###### updated_at \{#operation-post_dataset_records_from_dataset_v1_observability_datasets_dataset_id_imports_from_dataset_post_responses_202_application-json_updated_at\}

###### workspace_id \{#operation-post_dataset_records_from_dataset_v1_observability_datasets_dataset_id_imports_from_dataset_post_responses_202_application-json_workspace_id\}

### <b>GET</b> /v1/observability/datasets/\{dataset\_id\}/exports/to-jsonl \{#operation-export_dataset_to_jsonl_v1_observability_datasets_dataset_id_exports_to_jsonl_get\}

_Export to the Files API and retrieve presigned URL to download the resulting JSONL file_

Export to the Files API and retrieve presigned URL to download the resulting JSONL file

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.datasets.exportToJsonl({
    datasetId: "d521add6-d909-4a69-a460-cb880d87b773",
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

    res = mistral.beta.observability.datasets.export_to_jsonl(dataset_id="d521add6-d909-4a69-a460-cb880d87b773")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/datasets/{dataset_id}/exports/to-jsonl \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-export_dataset_to_jsonl_v1_observability_datasets_dataset_id_exports_to_jsonl_get_parameters\}

###### dataset_id \{#operation-export_dataset_to_jsonl_v1_observability_datasets_dataset_id_exports_to_jsonl_get_parameters_dataset_id\}

Dataset UUID or workspace-scoped slug. UUID-shaped values are always interpreted as dataset IDs.

#### Responses Examples \{#operation-export_dataset_to_jsonl_v1_observability_datasets_dataset_id_exports_to_jsonl_get_responses-examples\}

200

```json
{
  "file_url": "ipsum eiusmod"
}
```

#### Responses \{#operation-export_dataset_to_jsonl_v1_observability_datasets_dataset_id_exports_to_jsonl_get_responses\}

200

Successful Response

###### file_url \{#operation-export_dataset_to_jsonl_v1_observability_datasets_dataset_id_exports_to_jsonl_get_responses_200_application-json_file_url\}

### <b>GET</b> /v1/observability/datasets/\{dataset\_id\}/tasks/\{task\_id\} \{#operation-get_dataset_import_task_v1_observability_datasets_dataset_id_tasks_task_id_get\}

_Get status of a dataset import task_

Get status of a dataset import task

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.datasets.fetchTask({
    datasetId: "b64b504e-58a2-4d52-979b-e2634b301235",
    taskId: "1713cde2-dea1-410d-851e-8cea964ffa14",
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

    res = mistral.beta.observability.datasets.fetch_task(dataset_id="b64b504e-58a2-4d52-979b-e2634b301235", task_id="1713cde2-dea1-410d-851e-8cea964ffa14")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/datasets/{dataset_id}/tasks/{task_id} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_dataset_import_task_v1_observability_datasets_dataset_id_tasks_task_id_get_parameters\}

###### dataset_id \{#operation-get_dataset_import_task_v1_observability_datasets_dataset_id_tasks_task_id_get_parameters_dataset_id\}

Dataset UUID or workspace-scoped slug. UUID-shaped values are always interpreted as dataset IDs.

###### task_id \{#operation-get_dataset_import_task_v1_observability_datasets_dataset_id_tasks_task_id_get_parameters_task_id\}

#### Responses Examples \{#operation-get_dataset_import_task_v1_observability_datasets_dataset_id_tasks_task_id_get_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "creator_id": "ipsum eiusmod",
  "dataset_id": "consequat do",
  "deleted_at": null,
  "id": "reprehenderit ut dolore",
  "status": "RUNNING",
  "updated_at": "2025-10-07T20:56:01.974Z",
  "workspace_id": "occaecat dolor sit"
}
```

#### Responses \{#operation-get_dataset_import_task_v1_observability_datasets_dataset_id_tasks_task_id_get_responses\}

200

Successful Response

###### created_at \{#operation-get_dataset_import_task_v1_observability_datasets_dataset_id_tasks_task_id_get_responses_200_application-json_created_at\}

###### creator_id \{#operation-get_dataset_import_task_v1_observability_datasets_dataset_id_tasks_task_id_get_responses_200_application-json_creator_id\}

###### creator_type \{#operation-get_dataset_import_task_v1_observability_datasets_dataset_id_tasks_task_id_get_responses_200_application-json_creator_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### dataset_id \{#operation-get_dataset_import_task_v1_observability_datasets_dataset_id_tasks_task_id_get_responses_200_application-json_dataset_id\}

###### deleted_at \{#operation-get_dataset_import_task_v1_observability_datasets_dataset_id_tasks_task_id_get_responses_200_application-json_deleted_at\}

###### id \{#operation-get_dataset_import_task_v1_observability_datasets_dataset_id_tasks_task_id_get_responses_200_application-json_id\}

###### message \{#operation-get_dataset_import_task_v1_observability_datasets_dataset_id_tasks_task_id_get_responses_200_application-json_message\}

###### progress \{#operation-get_dataset_import_task_v1_observability_datasets_dataset_id_tasks_task_id_get_responses_200_application-json_progress\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### result \{#operation-get_dataset_import_task_v1_observability_datasets_dataset_id_tasks_task_id_get_responses_200_application-json_result\}

Source-agnostic counts for a completed dataset import.

##### DatasetImportResult \{#operation-get_dataset_import_task_v1_observability_datasets_dataset_id_tasks_task_id_get_responses_200_application-json_result_datasetimportresult\}

Source-agnostic counts for a completed dataset import.

###### imported_record_count \{#operation-get_dataset_import_task_v1_observability_datasets_dataset_id_tasks_task_id_get_responses_200_application-json_result_datasetimportresult_imported_record_count\}

###### requested_record_count \{#operation-get_dataset_import_task_v1_observability_datasets_dataset_id_tasks_task_id_get_responses_200_application-json_result_datasetimportresult_requested_record_count\}

###### skipped_record_count \{#operation-get_dataset_import_task_v1_observability_datasets_dataset_id_tasks_task_id_get_responses_200_application-json_result_datasetimportresult_skipped_record_count\}

###### status \{#operation-get_dataset_import_task_v1_observability_datasets_dataset_id_tasks_task_id_get_responses_200_application-json_status\}

###### updated_at \{#operation-get_dataset_import_task_v1_observability_datasets_dataset_id_tasks_task_id_get_responses_200_application-json_updated_at\}

###### workspace_id \{#operation-get_dataset_import_task_v1_observability_datasets_dataset_id_tasks_task_id_get_responses_200_application-json_workspace_id\}

### <b>GET</b> /v1/observability/datasets/\{dataset\_id\}/tasks \{#operation-get_dataset_import_tasks_v1_observability_datasets_dataset_id_tasks_get\}

_List import tasks for the given dataset_

List import tasks for the given dataset

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.datasets.listTasks({
    datasetId: "29903443-7f9c-42a6-9b6b-fc5cbef4191a",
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

    res = mistral.beta.observability.datasets.list_tasks(dataset_id="29903443-7f9c-42a6-9b6b-fc5cbef4191a", page_size=50, page=1)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/datasets/{dataset_id}/tasks \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_dataset_import_tasks_v1_observability_datasets_dataset_id_tasks_get_parameters\}

###### dataset_id \{#operation-get_dataset_import_tasks_v1_observability_datasets_dataset_id_tasks_get_parameters_dataset_id\}

Dataset UUID or workspace-scoped slug. UUID-shaped values are always interpreted as dataset IDs.

###### page_size \{#operation-get_dataset_import_tasks_v1_observability_datasets_dataset_id_tasks_get_parameters_page_size\}

###### page \{#operation-get_dataset_import_tasks_v1_observability_datasets_dataset_id_tasks_get_parameters_page\}

#### Responses Examples \{#operation-get_dataset_import_tasks_v1_observability_datasets_dataset_id_tasks_get_responses-examples\}

200

```json
{
  "tasks": {
    "count": 87
  }
}
```

#### Responses \{#operation-get_dataset_import_tasks_v1_observability_datasets_dataset_id_tasks_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### tasks \{#operation-get_dataset_import_tasks_v1_observability_datasets_dataset_id_tasks_get_responses_200_application-json_tasks\}

##### PaginatedResultDatasetImportTask \{#operation-get_dataset_import_tasks_v1_observability_datasets_dataset_id_tasks_get_responses_200_application-json_tasks_paginatedresultdatasetimporttask\}

###### count \{#operation-get_dataset_import_tasks_v1_observability_datasets_dataset_id_tasks_get_responses_200_application-json_tasks_paginatedresultdatasetimporttask_count\}

###### next \{#operation-get_dataset_import_tasks_v1_observability_datasets_dataset_id_tasks_get_responses_200_application-json_tasks_paginatedresultdatasetimporttask_next\}

###### previous \{#operation-get_dataset_import_tasks_v1_observability_datasets_dataset_id_tasks_get_responses_200_application-json_tasks_paginatedresultdatasetimporttask_previous\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### results \{#operation-get_dataset_import_tasks_v1_observability_datasets_dataset_id_tasks_get_responses_200_application-json_tasks_paginatedresultdatasetimporttask_results\}

##### DatasetImportTask \{#operation-get_dataset_import_tasks_v1_observability_datasets_dataset_id_tasks_get_responses_200_application-json_tasks_paginatedresultdatasetimporttask_results_datasetimporttask\}

###### created_at \{#operation-get_dataset_import_tasks_v1_observability_datasets_dataset_id_tasks_get_responses_200_application-json_tasks_paginatedresultdatasetimporttask_results_datasetimporttask_created_at\}

###### creator_id \{#operation-get_dataset_import_tasks_v1_observability_datasets_dataset_id_tasks_get_responses_200_application-json_tasks_paginatedresultdatasetimporttask_results_datasetimporttask_creator_id\}

###### creator_type \{#operation-get_dataset_import_tasks_v1_observability_datasets_dataset_id_tasks_get_responses_200_application-json_tasks_paginatedresultdatasetimporttask_results_datasetimporttask_creator_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### dataset_id \{#operation-get_dataset_import_tasks_v1_observability_datasets_dataset_id_tasks_get_responses_200_application-json_tasks_paginatedresultdatasetimporttask_results_datasetimporttask_dataset_id\}

###### deleted_at \{#operation-get_dataset_import_tasks_v1_observability_datasets_dataset_id_tasks_get_responses_200_application-json_tasks_paginatedresultdatasetimporttask_results_datasetimporttask_deleted_at\}

###### id \{#operation-get_dataset_import_tasks_v1_observability_datasets_dataset_id_tasks_get_responses_200_application-json_tasks_paginatedresultdatasetimporttask_results_datasetimporttask_id\}

###### message \{#operation-get_dataset_import_tasks_v1_observability_datasets_dataset_id_tasks_get_responses_200_application-json_tasks_paginatedresultdatasetimporttask_results_datasetimporttask_message\}

###### progress \{#operation-get_dataset_import_tasks_v1_observability_datasets_dataset_id_tasks_get_responses_200_application-json_tasks_paginatedresultdatasetimporttask_results_datasetimporttask_progress\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### result \{#operation-get_dataset_import_tasks_v1_observability_datasets_dataset_id_tasks_get_responses_200_application-json_tasks_paginatedresultdatasetimporttask_results_datasetimporttask_result\}

Source-agnostic counts for a completed dataset import.

##### DatasetImportResult \{#operation-get_dataset_import_tasks_v1_observability_datasets_dataset_id_tasks_get_responses_200_application-json_tasks_paginatedresultdatasetimporttask_results_datasetimporttask_result_datasetimportresult\}

Source-agnostic counts for a completed dataset import.

###### imported_record_count \{#operation-get_dataset_import_tasks_v1_observability_datasets_dataset_id_tasks_get_responses_200_application-json_tasks_paginatedresultdatasetimporttask_results_datasetimporttask_result_datasetimportresult_imported_record_count\}

###### requested_record_count \{#operation-get_dataset_import_tasks_v1_observability_datasets_dataset_id_tasks_get_responses_200_application-json_tasks_paginatedresultdatasetimporttask_results_datasetimporttask_result_datasetimportresult_requested_record_count\}

###### skipped_record_count \{#operation-get_dataset_import_tasks_v1_observability_datasets_dataset_id_tasks_get_responses_200_application-json_tasks_paginatedresultdatasetimporttask_results_datasetimporttask_result_datasetimportresult_skipped_record_count\}

###### status \{#operation-get_dataset_import_tasks_v1_observability_datasets_dataset_id_tasks_get_responses_200_application-json_tasks_paginatedresultdatasetimporttask_results_datasetimporttask_status\}

###### updated_at \{#operation-get_dataset_import_tasks_v1_observability_datasets_dataset_id_tasks_get_responses_200_application-json_tasks_paginatedresultdatasetimporttask_results_datasetimporttask_updated_at\}

###### workspace_id \{#operation-get_dataset_import_tasks_v1_observability_datasets_dataset_id_tasks_get_responses_200_application-json_tasks_paginatedresultdatasetimporttask_results_datasetimporttask_workspace_id\}
