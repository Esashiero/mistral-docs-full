# Beta Observability Datasets Records

Source: /api/endpoint/beta/observability/datasets/records

> (beta) Observability API - dataset records.

## Beta Observability Datasets Records Endpoints

(beta) Observability API - dataset records.

### <b>GET</b> /v1/observability/dataset-records/\{dataset\_record\_id\} \{#operation-get_dataset_record_v1_observability_dataset_records_dataset_record_id_get\}

_Get the content of a given dataset record_

Get the content of a given dataset record

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.datasets.records.fetch({
    datasetRecordId: "ce995349-abbf-45c0-be75-885fc1c4b4c0",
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

    res = mistral.beta.observability.datasets.records.fetch(dataset_record_id="ce995349-abbf-45c0-be75-885fc1c4b4c0")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/dataset-records/{dataset_record_id} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_dataset_record_v1_observability_dataset_records_dataset_record_id_get_parameters\}

###### dataset_record_id \{#operation-get_dataset_record_v1_observability_dataset_records_dataset_record_id_get_parameters_dataset_record_id\}

#### Responses Examples \{#operation-get_dataset_record_v1_observability_dataset_records_dataset_record_id_get_responses-examples\}

200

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

#### Responses \{#operation-get_dataset_record_v1_observability_dataset_records_dataset_record_id_get_responses\}

200

Successful Response

###### created_at \{#operation-get_dataset_record_v1_observability_dataset_records_dataset_record_id_get_responses_200_application-json_created_at\}

###### dataset_id \{#operation-get_dataset_record_v1_observability_dataset_records_dataset_record_id_get_responses_200_application-json_dataset_id\}

###### deleted_at \{#operation-get_dataset_record_v1_observability_dataset_records_dataset_record_id_get_responses_200_application-json_deleted_at\}

###### id \{#operation-get_dataset_record_v1_observability_dataset_records_dataset_record_id_get_responses_200_application-json_id\}

###### payload \{#operation-get_dataset_record_v1_observability_dataset_records_dataset_record_id_get_responses_200_application-json_payload\}

Caller-authored input object stored on a dataset record.

###### properties \{#operation-get_dataset_record_v1_observability_dataset_records_dataset_record_id_get_responses_200_application-json_properties\}

###### source \{#operation-get_dataset_record_v1_observability_dataset_records_dataset_record_id_get_responses_200_application-json_source\}

###### updated_at \{#operation-get_dataset_record_v1_observability_dataset_records_dataset_record_id_get_responses_200_application-json_updated_at\}

### <b>DELETE</b> /v1/observability/dataset-records/\{dataset\_record\_id\} \{#operation-delete_dataset_record_v1_observability_dataset_records_dataset_record_id_delete\}

_Delete a record from a dataset_

Delete a record from a dataset

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  await mistral.beta.observability.datasets.records.delete({
    datasetRecordId: "799fed99-80b4-4a9a-a15e-05352b811702",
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

    mistral.beta.observability.datasets.records.delete(dataset_record_id="799fed99-80b4-4a9a-a15e-05352b811702")

    # Use the SDK ...

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/dataset-records/{dataset_record_id} \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-delete_dataset_record_v1_observability_dataset_records_dataset_record_id_delete_parameters\}

###### dataset_record_id \{#operation-delete_dataset_record_v1_observability_dataset_records_dataset_record_id_delete_parameters_dataset_record_id\}

### <b>POST</b> /v1/observability/dataset-records/bulk-delete \{#operation-delete_dataset_records_v1_observability_dataset_records_bulk_delete_post\}

_Delete multiple records from datasets_

Delete multiple records from datasets

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  await mistral.beta.observability.datasets.records.bulkDelete({
    datasetRecordIds: [
      "22fc78f7-e774-4ab5-b1ea-63852992ef31",
      "1c533b4f-882e-4bd0-9ef6-9933b825f8b1",
    ],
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

    mistral.beta.observability.datasets.records.bulk_delete(dataset_record_ids=[
        "22fc78f7-e774-4ab5-b1ea-63852992ef31",
        "1c533b4f-882e-4bd0-9ef6-9933b825f8b1",
    ])

    # Use the SDK ...

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/dataset-records/bulk-delete \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "dataset_record_ids": [
    "ipsum eiusmod"
  ]
}'
```

#### Request Example \{#operation-delete_dataset_records_v1_observability_dataset_records_bulk_delete_post_request-examples\}

```json
{
  "dataset_record_ids": [
    "ipsum eiusmod"
  ]
}
```

#### Request Body \{#operation-delete_dataset_records_v1_observability_dataset_records_bulk_delete_post_request\}

###### dataset_record_ids \{#operation-delete_dataset_records_v1_observability_dataset_records_bulk_delete_post_request_dataset_record_ids\}

### <b>PUT</b> /v1/observability/dataset-records/\{dataset\_record\_id\}/payload \{#operation-update_dataset_record_payload_v1_observability_dataset_records_dataset_record_id_payload_put\}

_Update a dataset record payload_

Update a dataset record payload

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  await mistral.beta.observability.datasets.records.updatePayload({
    datasetRecordId: "17506b15-748e-4e7c-9737-c97c44d04b0f",
    updateDatasetRecordPayloadRequest: {
      payload: {
        "messages": [
          {
            "key": "<value>",
          },
          {

          },
          {
            "key": "<value>",
          },
        ],
      },
    },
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

    mistral.beta.observability.datasets.records.update_payload(dataset_record_id="17506b15-748e-4e7c-9737-c97c44d04b0f", payload={
        "messages": [
            {
                "key": "<value>",
            },
            {

            },
            {
                "key": "<value>",
            },
        ],
    })

    # Use the SDK ...

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/dataset-records/{dataset_record_id}/payload \
 -X PUT \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "payload": [
    null
  ]
}'
```

#### Parameters \{#operation-update_dataset_record_payload_v1_observability_dataset_records_dataset_record_id_payload_put_parameters\}

###### dataset_record_id \{#operation-update_dataset_record_payload_v1_observability_dataset_records_dataset_record_id_payload_put_parameters_dataset_record_id\}

#### Request Example \{#operation-update_dataset_record_payload_v1_observability_dataset_records_dataset_record_id_payload_put_request-examples\}

```json
{
  "payload": [
    null
  ]
}
```

#### Request Body \{#operation-update_dataset_record_payload_v1_observability_dataset_records_dataset_record_id_payload_put_request\}

###### payload \{#operation-update_dataset_record_payload_v1_observability_dataset_records_dataset_record_id_payload_put_request_payload\}

Caller-authored input object stored on a dataset record.

### <b>PUT</b> /v1/observability/dataset-records/\{dataset\_record\_id\}/properties \{#operation-update_dataset_record_properties_v1_observability_dataset_records_dataset_record_id_properties_put\}

_Update dataset record properties_

Update dataset record properties

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  await mistral.beta.observability.datasets.records.updateProperties({
    datasetRecordId: "a4deefc5-0905-427e-ad15-1090ef9e216d",
    updateDatasetRecordPropertiesRequest: {
      properties: {
        "key": "<value>",
        "key1": "<value>",
        "key2": "<value>",
      },
    },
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

    mistral.beta.observability.datasets.records.update_properties(dataset_record_id="a4deefc5-0905-427e-ad15-1090ef9e216d", properties={
        "key": "<value>",
        "key1": "<value>",
        "key2": "<value>",
    })

    # Use the SDK ...

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/dataset-records/{dataset_record_id}/properties \
 -X PUT \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "properties": [
    null
  ]
}'
```

#### Parameters \{#operation-update_dataset_record_properties_v1_observability_dataset_records_dataset_record_id_properties_put_parameters\}

###### dataset_record_id \{#operation-update_dataset_record_properties_v1_observability_dataset_records_dataset_record_id_properties_put_parameters_dataset_record_id\}

#### Request Example \{#operation-update_dataset_record_properties_v1_observability_dataset_records_dataset_record_id_properties_put_request-examples\}

```json
{
  "properties": [
    null
  ]
}
```

#### Request Body \{#operation-update_dataset_record_properties_v1_observability_dataset_records_dataset_record_id_properties_put_request\}

###### properties \{#operation-update_dataset_record_properties_v1_observability_dataset_records_dataset_record_id_properties_put_request_properties\}
