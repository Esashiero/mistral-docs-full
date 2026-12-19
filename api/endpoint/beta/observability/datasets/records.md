# Beta Observability Datasets Records Endpoints

(beta) Observability API - dataset records.

### Examples

Real world code examples

_Get the content of a given dataset record_

**GET** /v1/observability/dataset-records/{dataset\_record\_id}

---

Get the content of a given dataset record

### Parameters

application/json

##### dataset\_record\_id

\*string

200

Successful Response

##### created\_at

\*date-time

##### dataset\_id

\*string

##### deleted\_at

\*date-time|null

##### id

\*string

##### payload

\*map<any\>

Caller-authored input object stored on a dataset record.

##### properties

\*map<any\>

##### source

\*"EXPLORER"|"UPLOADED\_FILE"|"DIRECT\_INPUT"|"PLAYGROUND"|"TELEMETRY\_SPAN"

##### updated\_at

\*date-time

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
      const result = await mistral.beta.observability.datasets.records.fetch({
        datasetRecordId: "ce995349-abbf-45c0-be75-885fc1c4b4c0",
      });

      console.log(result);
    }

    run();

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.datasets.records.fetch(dataset_record_id="ce995349-abbf-45c0-be75-885fc1c4b4c0")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.datasets.records.fetch(dataset_record_id="ce995349-abbf-45c0-be75-885fc1c4b4c0")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/dataset-records/{dataset_record_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/observability/dataset-records/{dataset_record_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "dataset_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "deleted_at": null,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "payload": [\
        null\
      ],
      "properties": [\
        null\
      ],
      "source": "EXPLORER",
      "updated_at": "2025-12-17T10:41:03.469341Z"
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "dataset_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "deleted_at": null,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "payload": [\
        null\
      ],
      "properties": [\
        null\
      ],
      "source": "EXPLORER",
      "updated_at": "2025-12-17T10:41:03.469341Z"
    }

_Delete a record from a dataset_

**DELETE** /v1/observability/dataset-records/{dataset\_record\_id}

---

Delete a record from a dataset

### Parameters

application/json

##### dataset\_record\_id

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
      await mistral.beta.observability.datasets.records.delete({
        datasetRecordId: "799fed99-80b4-4a9a-a15e-05352b811702",
      });

    }

    run();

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        mistral.beta.observability.datasets.records.delete(dataset_record_id="799fed99-80b4-4a9a-a15e-05352b811702")

        # Use the SDK ...

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        mistral.beta.observability.datasets.records.delete(dataset_record_id="799fed99-80b4-4a9a-a15e-05352b811702")

        # Use the SDK ...

    curl https://api.mistral.ai/v1/observability/dataset-records/{dataset_record_id} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/observability/dataset-records/{dataset_record_id} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

_Delete multiple records from datasets_

**POST** /v1/observability/dataset-records/bulk-delete

---

Delete multiple records from datasets

### Request Body

application/json

##### dataset\_record\_ids

\*array<string\>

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
      await mistral.beta.observability.datasets.records.bulkDelete({
        datasetRecordIds: [\
          "22fc78f7-e774-4ab5-b1ea-63852992ef31",\
          "1c533b4f-882e-4bd0-9ef6-9933b825f8b1",\
        ],
      });

    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      await mistral.beta.observability.datasets.records.bulkDelete({
        datasetRecordIds: [\
          "22fc78f7-e774-4ab5-b1ea-63852992ef31",\
          "1c533b4f-882e-4bd0-9ef6-9933b825f8b1",\
        ],
      });

    }

    run();

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        mistral.beta.observability.datasets.records.bulk_delete(dataset_record_ids=[\
            "22fc78f7-e774-4ab5-b1ea-63852992ef31",\
            "1c533b4f-882e-4bd0-9ef6-9933b825f8b1",\
        ])

        # Use the SDK ...

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        mistral.beta.observability.datasets.records.bulk_delete(dataset_record_ids=[\
            "22fc78f7-e774-4ab5-b1ea-63852992ef31",\
            "1c533b4f-882e-4bd0-9ef6-9933b825f8b1",\
        ])

        # Use the SDK ...

    curl https://api.mistral.ai/v1/observability/dataset-records/bulk-delete \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "dataset_record_ids": [\
        "019b2bd7-96e7-7219-8c0b-45a73da50088"\
      ]
    }'

    curl https://api.mistral.ai/v1/observability/dataset-records/bulk-delete \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "dataset_record_ids": [\
        "019b2bd7-96e7-7219-8c0b-45a73da50088"\
      ]
    }'

_Update a dataset record payload_

**PUT** /v1/observability/dataset-records/{dataset\_record\_id}/payload

---

Update a dataset record payload

### Parameters

application/json

##### dataset\_record\_id

\*string

### Request Body

application/json

##### payload

\*map<any\>

Caller-authored input object stored on a dataset record.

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
      await mistral.beta.observability.datasets.records.updatePayload({
        datasetRecordId: "17506b15-748e-4e7c-9737-c97c44d04b0f",
        updateDatasetRecordPayloadRequest: {
          payload: {
            "messages": [\
              {\
                "key": "<value>",\
              },\
              {\
    \
              },\
              {\
                "key": "<value>",\
              },\
            ],
          },
        },
      });

    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      await mistral.beta.observability.datasets.records.updatePayload({
        datasetRecordId: "17506b15-748e-4e7c-9737-c97c44d04b0f",
        updateDatasetRecordPayloadRequest: {
          payload: {
            "messages": [\
              {\
                "key": "<value>",\
              },\
              {\
    \
              },\
              {\
                "key": "<value>",\
              },\
            ],
          },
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

        mistral.beta.observability.datasets.records.update_payload(dataset_record_id="17506b15-748e-4e7c-9737-c97c44d04b0f", payload={
            "messages": [\
                {\
                    "key": "<value>",\
                },\
                {\
    \
                },\
                {\
                    "key": "<value>",\
                },\
            ],
        })

        # Use the SDK ...

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        mistral.beta.observability.datasets.records.update_payload(dataset_record_id="17506b15-748e-4e7c-9737-c97c44d04b0f", payload={
            "messages": [\
                {\
                    "key": "<value>",\
                },\
                {\
    \
                },\
                {\
                    "key": "<value>",\
                },\
            ],
        })

        # Use the SDK ...

    curl https://api.mistral.ai/v1/observability/dataset-records/{dataset_record_id}/payload \
     -X PUT \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "payload": [\
        null\
      ]
    }'

    curl https://api.mistral.ai/v1/observability/dataset-records/{dataset_record_id}/payload \
     -X PUT \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "payload": [\
        null\
      ]
    }'

_Update dataset record properties_

**PUT** /v1/observability/dataset-records/{dataset\_record\_id}/properties

---

Update dataset record properties

### Parameters

application/json

##### dataset\_record\_id

\*string

### Request Body

application/json

##### properties

\*map<any\>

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

V2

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

    curl https://api.mistral.ai/v1/observability/dataset-records/{dataset_record_id}/properties \
     -X PUT \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "properties": [\
        null\
      ]
    }'

    curl https://api.mistral.ai/v1/observability/dataset-records/{dataset_record_id}/properties \
     -X PUT \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "properties": [\
        null\
      ]
    }'
