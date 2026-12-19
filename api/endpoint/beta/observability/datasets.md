# Beta Observability Datasets Endpoints

(beta) Observability API - datasets.

### Examples

Real world code examples

_List existing datasets_

**GET** /v1/observability/datasets

---

List existing datasets

### Parameters

application/json

##### page\_size

integer

##### page

integer

##### q

string|null

200

Successful Response

##### datasets

\*[PaginatedResultDatasetPreview](https://docs.mistral.ai/api/endpoint/beta/observability/datasets#operation-get_datasets_v1_observability_datasets_get_responses_200_application-json_datasets_paginatedresultdatasetpreview)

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
      const result = await mistral.beta.observability.datasets.list({});

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.observability.datasets.list({});

      console.log(result);
    }

    run();

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.datasets.list(page_size=50, page=1)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.datasets.list(page_size=50, page=1)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/datasets \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/observability/datasets \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "datasets": {
        "count": 87
      }
    }

    {
      "datasets": {
        "count": 87
      }
    }

_Create a new empty dataset_

**POST** /v1/observability/datasets

---

Create a new empty dataset

### Request Body

application/json

##### description

\*string

##### name

\*string

201

Successful Response

##### created\_at

\*date-time

##### deleted\_at

\*date-time|null

##### description

\*string

##### id

\*string

##### name

\*string

##### owner\_id

\*string

##### slug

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
      const result = await mistral.beta.observability.datasets.create({
        name: "<value>",
        description: "citizen whoever sustenance necessary vibrant openly",
      });

      console.log(result);
    }

    run();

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.datasets.create(name="<value>", description="citizen whoever sustenance necessary vibrant openly")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.datasets.create(name="<value>", description="citizen whoever sustenance necessary vibrant openly")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/datasets \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "description": "My Dataset description",
      "name": "My Dataset"
    }'

    curl https://api.mistral.ai/v1/observability/datasets \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "description": "My Dataset description",
      "name": "My Dataset"
    }'

201

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "deleted_at": null,
      "description": "My resource description.",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "My resource",
      "owner_id": "9c0ab39f-0cd0-46cd-bd30-8bf2d50be5ce",
      "slug": "nostrud",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "deleted_at": null,
      "description": "My resource description.",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "My resource",
      "owner_id": "9c0ab39f-0cd0-46cd-bd30-8bf2d50be5ce",
      "slug": "nostrud",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

_Get dataset by ID or slug_

**GET** /v1/observability/datasets/{dataset\_id}

---

Get dataset by ID or slug

### Parameters

application/json

##### dataset\_id

\*string

Dataset UUID or workspace-scoped slug. UUID-shaped values are always interpreted as dataset IDs.

200

Successful Response

##### created\_at

\*date-time

##### deleted\_at

\*date-time|null

##### description

\*string

##### id

\*string

##### name

\*string

##### owner\_id

\*string

##### slug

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
      const result = await mistral.beta.observability.datasets.fetch({
        datasetId: "036fa362-e080-4fa5-beff-a334a70efb58",
      });

      console.log(result);
    }

    run();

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.datasets.fetch(dataset_id="036fa362-e080-4fa5-beff-a334a70efb58")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.datasets.fetch(dataset_id="036fa362-e080-4fa5-beff-a334a70efb58")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/datasets/{dataset_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/observability/datasets/{dataset_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "deleted_at": null,
      "description": "My resource description.",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "My resource",
      "owner_id": "9c0ab39f-0cd0-46cd-bd30-8bf2d50be5ce",
      "slug": "nostrud",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "deleted_at": null,
      "description": "My resource description.",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "My resource",
      "owner_id": "9c0ab39f-0cd0-46cd-bd30-8bf2d50be5ce",
      "slug": "nostrud",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

_Delete a dataset_

**DELETE** /v1/observability/datasets/{dataset\_id}

---

Delete a dataset

### Parameters

application/json

##### dataset\_id

\*string

Dataset UUID or workspace-scoped slug. UUID-shaped values are always interpreted as dataset IDs.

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
      await mistral.beta.observability.datasets.delete({
        datasetId: "baf961a3-bb8e-4085-89ef-de9c5d8c4e77",
      });

    }

    run();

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        mistral.beta.observability.datasets.delete(dataset_id="baf961a3-bb8e-4085-89ef-de9c5d8c4e77")

        # Use the SDK ...

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        mistral.beta.observability.datasets.delete(dataset_id="baf961a3-bb8e-4085-89ef-de9c5d8c4e77")

        # Use the SDK ...

    curl https://api.mistral.ai/v1/observability/datasets/{dataset_id} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/observability/datasets/{dataset_id} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

_Patch dataset_

**PATCH** /v1/observability/datasets/{dataset\_id}

---

Patch dataset

### Parameters

application/json

##### dataset\_id

\*string

Dataset UUID or workspace-scoped slug. UUID-shaped values are always interpreted as dataset IDs.

### Request Body

application/json

##### description

string|null

##### name

string|null

200

Successful Response

##### created\_at

\*date-time

##### deleted\_at

\*date-time|null

##### description

\*string

##### id

\*string

##### name

\*string

##### owner\_id

\*string

##### slug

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
      const result = await mistral.beta.observability.datasets.update({
        datasetId: "95be9afc-fc05-44a6-af9f-2362de1224f9",
        updateDatasetRequest: {},
      });

      console.log(result);
    }

    run();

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.datasets.update(dataset_id="95be9afc-fc05-44a6-af9f-2362de1224f9")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.datasets.update(dataset_id="95be9afc-fc05-44a6-af9f-2362de1224f9")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/datasets/{dataset_id} \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

    curl https://api.mistral.ai/v1/observability/datasets/{dataset_id} \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

200

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "deleted_at": null,
      "description": "My resource description.",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "My resource",
      "owner_id": "9c0ab39f-0cd0-46cd-bd30-8bf2d50be5ce",
      "slug": "nostrud",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "deleted_at": null,
      "description": "My resource description.",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "My resource",
      "owner_id": "9c0ab39f-0cd0-46cd-bd30-8bf2d50be5ce",
      "slug": "nostrud",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

_List existing records in the dataset_

**GET** /v1/observability/datasets/{dataset\_id}/records

---

List existing records in the dataset

### Parameters

application/json

##### dataset\_id

\*string

Dataset UUID or workspace-scoped slug. UUID-shaped values are always interpreted as dataset IDs.

##### page\_size

integer

##### page

integer

200

Successful Response

##### records

\*[PaginatedResultDatasetRecord](https://docs.mistral.ai/api/endpoint/beta/observability/datasets#operation-get_dataset_records_v1_observability_datasets_dataset_id_records_get_responses_200_application-json_records_paginatedresultdatasetrecord)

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
      const result = await mistral.beta.observability.datasets.listRecords({
        datasetId: "444d2a88-e636-4bc0-ab6c-919bedaed112",
      });

      console.log(result);
    }

    run();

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.datasets.list_records(dataset_id="444d2a88-e636-4bc0-ab6c-919bedaed112", page_size=50, page=1)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.datasets.list_records(dataset_id="444d2a88-e636-4bc0-ab6c-919bedaed112", page_size=50, page=1)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/datasets/{dataset_id}/records \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/observability/datasets/{dataset_id}/records \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "records": {
        "count": 87
      }
    }

    {
      "records": {
        "count": 87
      }
    }

_Add a record to the dataset_

**POST** /v1/observability/datasets/{dataset\_id}/records

---

Add a record to the dataset

### Parameters

application/json

##### dataset\_id

\*string

Dataset UUID or workspace-scoped slug. UUID-shaped values are always interpreted as dataset IDs.

### Request Body

application/json

##### payload

\*map<any\>

Caller-authored input object stored on a dataset record.

##### properties

map<any\>

##### source

"DIRECT\_INPUT"|"TELEMETRY\_SPAN"

_Default Value:_ `"DIRECT_INPUT"`

Caller-declared channel that initiated record creation. This value does not certify that the payload is an unmodified copy of its source.

201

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
      const result = await mistral.beta.observability.datasets.createRecord({
        datasetId: "4c54ed13-1459-44e1-8696-1a6df06f7177",
        createDatasetRecordRequest: {
          payload: {
            "messages": [\
              {\
                "key": "<value>",\
              },\
              {\
                "key": "<value>",\
                "key1": "<value>",\
              },\
            ],
          },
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
      const result = await mistral.beta.observability.datasets.createRecord({
        datasetId: "4c54ed13-1459-44e1-8696-1a6df06f7177",
        createDatasetRecordRequest: {
          payload: {
            "messages": [\
              {\
                "key": "<value>",\
              },\
              {\
                "key": "<value>",\
                "key1": "<value>",\
              },\
            ],
          },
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

        res = mistral.beta.observability.datasets.create_record(dataset_id="4c54ed13-1459-44e1-8696-1a6df06f7177", payload={
            "messages": [\
                {\
                    "key": "<value>",\
                },\
                {\
                    "key": "<value>",\
                    "key1": "<value>",\
                },\
            ],
        }, source="DIRECT_INPUT")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.datasets.create_record(dataset_id="4c54ed13-1459-44e1-8696-1a6df06f7177", payload={
            "messages": [\
                {\
                    "key": "<value>",\
                },\
                {\
                    "key": "<value>",\
                    "key1": "<value>",\
                },\
            ],
        }, source="DIRECT_INPUT")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/datasets/{dataset_id}/records \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "payload": [\
        null\
      ]
    }'

    curl https://api.mistral.ai/v1/observability/datasets/{dataset_id}/records \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "payload": [\
        null\
      ]
    }'

201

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

_Populate the dataset with records from an uploaded file_

**POST** /v1/observability/datasets/{dataset\_id}/imports/from-file

---

Populate the dataset with records from an uploaded file

### Parameters

application/json

##### dataset\_id

\*string

Dataset UUID or workspace-scoped slug. UUID-shaped values are always interpreted as dataset IDs.

### Request Body

application/json

##### file\_id

\*string

202

Successful Response

##### created\_at

\*date-time

##### creator\_id

\*string

##### dataset\_id

\*string

##### deleted\_at

\*date-time|null

##### id

\*string

##### message

string|null

##### progress

integer|null

##### result

[DatasetImportResult](https://docs.mistral.ai/api/endpoint/beta/observability/datasets#operation-post_dataset_records_from_file_v1_observability_datasets_dataset_id_imports_from_file_post_responses_202_application-json_result_datasetimportresult)
|null

Source-agnostic counts for a completed dataset import.

##### status

\*"RUNNING"|"COMPLETED"|"FAILED"|"CANCELED"|"TERMINATED"|"CONTINUED\_AS\_NEW"|"TIMED\_OUT"|"UNKNOWN"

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
      const result = await mistral.beta.observability.datasets.importFromFile({
        datasetId: "1c96c925-cc58-4529-863d-9fe66a6f1924",
        importDatasetFromFileRequest: {
          fileId: "<id>",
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
      const result = await mistral.beta.observability.datasets.importFromFile({
        datasetId: "1c96c925-cc58-4529-863d-9fe66a6f1924",
        importDatasetFromFileRequest: {
          fileId: "<id>",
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

        res = mistral.beta.observability.datasets.import_from_file(dataset_id="1c96c925-cc58-4529-863d-9fe66a6f1924", file_id="<id>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.datasets.import_from_file(dataset_id="1c96c925-cc58-4529-863d-9fe66a6f1924", file_id="<id>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/datasets/{dataset_id}/imports/from-file \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "file_id": "7f8e9d0c-1b2a-3c4d-5e6f-7a8b9c0d1e2f"
    }'

    curl https://api.mistral.ai/v1/observability/datasets/{dataset_id}/imports/from-file \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "file_id": "7f8e9d0c-1b2a-3c4d-5e6f-7a8b9c0d1e2f"
    }'

202

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "creator_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "dataset_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "deleted_at": null,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "status": "RUNNING",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "creator_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "dataset_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "deleted_at": null,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "status": "RUNNING",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

_Populate the dataset with records from playground conversations_

**POST** /v1/observability/datasets/{dataset\_id}/imports/from-playground

---

Populate the dataset with records from playground conversations

### Parameters

application/json

##### dataset\_id

\*string

Dataset UUID or workspace-scoped slug. UUID-shaped values are always interpreted as dataset IDs.

### Request Body

application/json

##### conversation\_ids

\*array<string\>

202

Successful Response

##### created\_at

\*date-time

##### creator\_id

\*string

##### dataset\_id

\*string

##### deleted\_at

\*date-time|null

##### id

\*string

##### message

string|null

##### progress

integer|null

##### result

[DatasetImportResult](https://docs.mistral.ai/api/endpoint/beta/observability/datasets#operation-post_dataset_records_from_playground_v1_observability_datasets_dataset_id_imports_from_playground_post_responses_202_application-json_result_datasetimportresult)
|null

Source-agnostic counts for a completed dataset import.

##### status

\*"RUNNING"|"COMPLETED"|"FAILED"|"CANCELED"|"TERMINATED"|"CONTINUED\_AS\_NEW"|"TIMED\_OUT"|"UNKNOWN"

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
      const result = await mistral.beta.observability.datasets.importFromPlayground({
        datasetId: "5cb42584-5fcf-4837-997a-6a67c5e6900d",
        importDatasetFromPlaygroundRequest: {
          conversationIds: [],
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
      const result = await mistral.beta.observability.datasets.importFromPlayground({
        datasetId: "5cb42584-5fcf-4837-997a-6a67c5e6900d",
        importDatasetFromPlaygroundRequest: {
          conversationIds: [],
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

        res = mistral.beta.observability.datasets.import_from_playground(dataset_id="5cb42584-5fcf-4837-997a-6a67c5e6900d", conversation_ids=[])

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.datasets.import_from_playground(dataset_id="5cb42584-5fcf-4837-997a-6a67c5e6900d", conversation_ids=[])

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/datasets/{dataset_id}/imports/from-playground \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "conversation_ids": [\
        "9d8c7b6a-5e4f-3210-fedc-ba9876543210"\
      ]
    }'

    curl https://api.mistral.ai/v1/observability/datasets/{dataset_id}/imports/from-playground \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "conversation_ids": [\
        "9d8c7b6a-5e4f-3210-fedc-ba9876543210"\
      ]
    }'

202

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "creator_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "dataset_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "deleted_at": null,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "status": "RUNNING",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "creator_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "dataset_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "deleted_at": null,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "status": "RUNNING",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

_Populate the dataset with records mapped from telemetry spans_

**POST** /v1/observability/datasets/{dataset\_id}/imports/from-spans

---

Starts an asynchronous import of the requested telemetry spans. References not returned by the tenant-scoped telemetry query are skipped without distinguishing absence from access restrictions.

### Parameters

application/json

##### dataset\_id

\*string

Dataset UUID or workspace-scoped slug. UUID-shaped values are always interpreted as dataset IDs.

### Request Body

application/json

##### mapping\_contract

\*[SpanDatasetMappingContract](https://docs.mistral.ai/api/endpoint/beta/observability/datasets#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_request_mapping_contract_spandatasetmappingcontract)

Mapping rules applied independently to every requested telemetry span.

Version 1 mappings are optional per span: a missing, null, blank-string, or empty-array source omits the target key. JSON object and array strings become structured values; scalar-looking and malformed JSON strings remain strings.

##### span\_references

\*[array](https://docs.mistral.ai/api/endpoint/beta/observability/datasets#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_request_span_references_telemetryspanreference)
<[TelemetrySpanReference](https://docs.mistral.ai/api/endpoint/beta/observability/datasets#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_request_span_references_telemetryspanreference)
\>

Spans to attempt to import; unavailable references are skipped, and trace and span IDs are attached as record properties automatically.

202

Successful Response

##### created\_at

\*date-time

##### creator\_id

\*string

##### dataset\_id

\*string

##### deleted\_at

\*date-time|null

##### id

\*string

##### message

string|null

##### progress

integer|null

##### result

[DatasetImportResult](https://docs.mistral.ai/api/endpoint/beta/observability/datasets#operation-post_dataset_records_from_spans_v1_observability_datasets_dataset_id_imports_from_spans_post_responses_202_application-json_result_datasetimportresult)
|null

Source-agnostic counts for a completed dataset import.

##### status

\*"RUNNING"|"COMPLETED"|"FAILED"|"CANCELED"|"TERMINATED"|"CONTINUED\_AS\_NEW"|"TIMED\_OUT"|"UNKNOWN"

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
      const result = await mistral.beta.observability.datasets.importFromSpans({
        datasetId: "<id>",
        importDatasetFromSpansRequest: {
          spanReferences: [\
            {\
              traceId: "<id>",\
              spanId: "<id>",\
            },\
          ],
          mappingContract: {
            version: 1,
            mappings: [\
              {\
                targetField: "<value>",\
                sourceField: {\
                  namespace: "span_attributes",\
                  key: "<key>",\
                },\
              },\
            ],
          },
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
      const result = await mistral.beta.observability.datasets.importFromSpans({
        datasetId: "<id>",
        importDatasetFromSpansRequest: {
          spanReferences: [\
            {\
              traceId: "<id>",\
              spanId: "<id>",\
            },\
          ],
          mappingContract: {
            version: 1,
            mappings: [\
              {\
                targetField: "<value>",\
                sourceField: {\
                  namespace: "span_attributes",\
                  key: "<key>",\
                },\
              },\
            ],
          },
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

        res = mistral.beta.observability.datasets.import_from_spans(dataset_id="fd9efcfd-d8a6-4c7b-82cb-b2f9bde2b4bf", span_references=[\
            {\
                "trace_id": "<id>",\
                "span_id": "<id>",\
            },\
        ], mapping_contract={
            "version": 1,
            "mappings": [\
                {\
                    "target_field": "<value>",\
                    "source_field": {\
                        "namespace": "span_attributes",\
                        "key": "<key>",\
                    },\
                },\
            ],
        })

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.datasets.import_from_spans(dataset_id="fd9efcfd-d8a6-4c7b-82cb-b2f9bde2b4bf", span_references=[\
            {\
                "trace_id": "<id>",\
                "span_id": "<id>",\
            },\
        ], mapping_contract={
            "version": 1,
            "mappings": [\
                {\
                    "target_field": "<value>",\
                    "source_field": {\
                        "namespace": "span_attributes",\
                        "key": "<key>",\
                    },\
                },\
            ],
        })

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/datasets/{dataset_id}/imports/from-spans \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "mapping_contract": {
        "mappings": [\
          {\
            "source_field": {\
              "key": "ipsum eiusmod",\
              "namespace": "span_attributes"\
            },\
            "target_field": "consequat do"\
          }\
        ],
        "version": 87
      },
      "span_references": [\
        {\
          "span_id": "reprehenderit ut dolore",\
          "trace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ]
    }'

    curl https://api.mistral.ai/v1/observability/datasets/{dataset_id}/imports/from-spans \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "mapping_contract": {
        "mappings": [\
          {\
            "source_field": {\
              "key": "ipsum eiusmod",\
              "namespace": "span_attributes"\
            },\
            "target_field": "consequat do"\
          }\
        ],
        "version": 87
      },
      "span_references": [\
        {\
          "span_id": "reprehenderit ut dolore",\
          "trace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ]
    }'

202

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "creator_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "dataset_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "deleted_at": null,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "status": "RUNNING",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "creator_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "dataset_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "deleted_at": null,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "status": "RUNNING",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

_Populate the dataset with records from another dataset_

**POST** /v1/observability/datasets/{dataset\_id}/imports/from-dataset

---

Populate the dataset with records from another dataset

### Parameters

application/json

##### dataset\_id

\*string

Dataset UUID or workspace-scoped slug. UUID-shaped values are always interpreted as dataset IDs.

### Request Body

application/json

##### dataset\_record\_ids

\*array<string\>

202

Successful Response

##### created\_at

\*date-time

##### creator\_id

\*string

##### dataset\_id

\*string

##### deleted\_at

\*date-time|null

##### id

\*string

##### message

string|null

##### progress

integer|null

##### result

[DatasetImportResult](https://docs.mistral.ai/api/endpoint/beta/observability/datasets#operation-post_dataset_records_from_dataset_v1_observability_datasets_dataset_id_imports_from_dataset_post_responses_202_application-json_result_datasetimportresult)
|null

Source-agnostic counts for a completed dataset import.

##### status

\*"RUNNING"|"COMPLETED"|"FAILED"|"CANCELED"|"TERMINATED"|"CONTINUED\_AS\_NEW"|"TIMED\_OUT"|"UNKNOWN"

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
      const result = await mistral.beta.observability.datasets.importFromDatasetRecords({
        datasetId: "ada96a08-d724-4e5c-9111-aaf1bdb7d588",
        importDatasetFromDatasetRequest: {
          datasetRecordIds: [\
            "58fe798a-537b-4c61-9efc-d1d96d5d264a",\
            "cfa1d197-deda-456e-906b-dd84dccfcd17",\
          ],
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
      const result = await mistral.beta.observability.datasets.importFromDatasetRecords({
        datasetId: "ada96a08-d724-4e5c-9111-aaf1bdb7d588",
        importDatasetFromDatasetRequest: {
          datasetRecordIds: [\
            "58fe798a-537b-4c61-9efc-d1d96d5d264a",\
            "cfa1d197-deda-456e-906b-dd84dccfcd17",\
          ],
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

        res = mistral.beta.observability.datasets.import_from_dataset_records(dataset_id="ada96a08-d724-4e5c-9111-aaf1bdb7d588", dataset_record_ids=[\
            "58fe798a-537b-4c61-9efc-d1d96d5d264a",\
            "cfa1d197-deda-456e-906b-dd84dccfcd17",\
        ])

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.datasets.import_from_dataset_records(dataset_id="ada96a08-d724-4e5c-9111-aaf1bdb7d588", dataset_record_ids=[\
            "58fe798a-537b-4c61-9efc-d1d96d5d264a",\
            "cfa1d197-deda-456e-906b-dd84dccfcd17",\
        ])

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/datasets/{dataset_id}/imports/from-dataset \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "dataset_record_ids": [\
        "c2e8a4f0-1d3b-4a6c-8e9f-0a1b2c3d4e5f"\
      ]
    }'

    curl https://api.mistral.ai/v1/observability/datasets/{dataset_id}/imports/from-dataset \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "dataset_record_ids": [\
        "c2e8a4f0-1d3b-4a6c-8e9f-0a1b2c3d4e5f"\
      ]
    }'

202

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "creator_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "dataset_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "deleted_at": null,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "status": "RUNNING",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "creator_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "dataset_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "deleted_at": null,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "status": "RUNNING",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

_Export to the Files API and retrieve presigned URL to download the resulting JSONL file_

**GET** /v1/observability/datasets/{dataset\_id}/exports/to-jsonl

---

Export to the Files API and retrieve presigned URL to download the resulting JSONL file

### Parameters

application/json

##### dataset\_id

\*string

Dataset UUID or workspace-scoped slug. UUID-shaped values are always interpreted as dataset IDs.

200

Successful Response

##### file\_url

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
      const result = await mistral.beta.observability.datasets.exportToJsonl({
        datasetId: "d521add6-d909-4a69-a460-cb880d87b773",
      });

      console.log(result);
    }

    run();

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.datasets.export_to_jsonl(dataset_id="d521add6-d909-4a69-a460-cb880d87b773")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.datasets.export_to_jsonl(dataset_id="d521add6-d909-4a69-a460-cb880d87b773")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/datasets/{dataset_id}/exports/to-jsonl \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/observability/datasets/{dataset_id}/exports/to-jsonl \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "file_url": "https://example.com/data.jsonl"
    }

    {
      "file_url": "https://example.com/data.jsonl"
    }

_Get status of a dataset import task_

**GET** /v1/observability/datasets/{dataset\_id}/tasks/{task\_id}

---

Get status of a dataset import task

### Parameters

application/json

##### dataset\_id

\*string

Dataset UUID or workspace-scoped slug. UUID-shaped values are always interpreted as dataset IDs.

##### task\_id

\*string

200

Successful Response

##### created\_at

\*date-time

##### creator\_id

\*string

##### dataset\_id

\*string

##### deleted\_at

\*date-time|null

##### id

\*string

##### message

string|null

##### progress

integer|null

##### result

[DatasetImportResult](https://docs.mistral.ai/api/endpoint/beta/observability/datasets#operation-get_dataset_import_task_v1_observability_datasets_dataset_id_tasks_task_id_get_responses_200_application-json_result_datasetimportresult)
|null

Source-agnostic counts for a completed dataset import.

##### status

\*"RUNNING"|"COMPLETED"|"FAILED"|"CANCELED"|"TERMINATED"|"CONTINUED\_AS\_NEW"|"TIMED\_OUT"|"UNKNOWN"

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
      const result = await mistral.beta.observability.datasets.fetchTask({
        datasetId: "b64b504e-58a2-4d52-979b-e2634b301235",
        taskId: "1713cde2-dea1-410d-851e-8cea964ffa14",
      });

      console.log(result);
    }

    run();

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.datasets.fetch_task(dataset_id="b64b504e-58a2-4d52-979b-e2634b301235", task_id="1713cde2-dea1-410d-851e-8cea964ffa14")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.datasets.fetch_task(dataset_id="b64b504e-58a2-4d52-979b-e2634b301235", task_id="1713cde2-dea1-410d-851e-8cea964ffa14")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/datasets/{dataset_id}/tasks/{task_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/observability/datasets/{dataset_id}/tasks/{task_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "creator_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "dataset_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "deleted_at": null,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "status": "RUNNING",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "creator_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "dataset_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "deleted_at": null,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "status": "RUNNING",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

_List import tasks for the given dataset_

**GET** /v1/observability/datasets/{dataset\_id}/tasks

---

List import tasks for the given dataset

### Parameters

application/json

##### dataset\_id

\*string

Dataset UUID or workspace-scoped slug. UUID-shaped values are always interpreted as dataset IDs.

##### page\_size

integer

##### page

integer

200

Successful Response

##### tasks

\*[PaginatedResultDatasetImportTask](https://docs.mistral.ai/api/endpoint/beta/observability/datasets#operation-get_dataset_import_tasks_v1_observability_datasets_dataset_id_tasks_get_responses_200_application-json_tasks_paginatedresultdatasetimporttask)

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
      const result = await mistral.beta.observability.datasets.listTasks({
        datasetId: "29903443-7f9c-42a6-9b6b-fc5cbef4191a",
      });

      console.log(result);
    }

    run();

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.datasets.list_tasks(dataset_id="29903443-7f9c-42a6-9b6b-fc5cbef4191a", page_size=50, page=1)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.datasets.list_tasks(dataset_id="29903443-7f9c-42a6-9b6b-fc5cbef4191a", page_size=50, page=1)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/datasets/{dataset_id}/tasks \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/observability/datasets/{dataset_id}/tasks \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "tasks": {
        "count": 87
      }
    }

    {
      "tasks": {
        "count": 87
      }
    }
