# Beta Rag Ingestion Pipeline Configurations Endpoints

(beta) RAG API - ingestion pipeline configurations.

### Examples

Real world code examples

_List ingestion pipeline configurations_

**GET** /v1/rag/ingestion\_pipeline\_configurations

---

For the current workspace, lists all of the registered ingestion pipeline configurations.

200

Response Type

[array](https://docs.mistral.ai/api/endpoint/beta/rag/ingestion_pipeline_configurations#operation-get_configs_v1_rag_ingestion_pipeline_configurations_get_responses_ingestionpipelineconfiguration)
<[IngestionPipelineConfiguration](https://docs.mistral.ai/api/endpoint/beta/rag/ingestion_pipeline_configurations#operation-get_configs_v1_rag_ingestion_pipeline_configurations_get_responses_ingestionpipelineconfiguration)
\>

Successful Response

#### IngestionPipelineConfiguration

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
      const result = await mistral.beta.rag.ingestionPipelineConfigurations.list();

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.rag.ingestionPipelineConfigurations.list();

      console.log(result);
    }

    run();

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.rag.ingestion_pipeline_configurations.list()

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.rag.ingestion_pipeline_configurations.list()

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/rag/ingestion_pipeline_configurations \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/rag/ingestion_pipeline_configurations \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    [\
      {\
        "author_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
        "created_at": "2025-12-17T10:25:07.818693Z",\
        "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
        "last_run_chunks_count": 87,\
        "last_run_time": null,\
        "modified_at": "2025-12-17T10:41:03.469341Z",\
        "name": "My resource",\
        "pipeline_composition": null,\
        "total_chunks_count": 14\
      }\
    ]

    [\
      {\
        "author_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
        "created_at": "2025-12-17T10:25:07.818693Z",\
        "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
        "last_run_chunks_count": 87,\
        "last_run_time": null,\
        "modified_at": "2025-12-17T10:41:03.469341Z",\
        "name": "My resource",\
        "pipeline_composition": null,\
        "total_chunks_count": 14\
      }\
    ]

_Register Config_

**PUT** /v1/rag/ingestion\_pipeline\_configurations

---

Register an ingestion configuration.

### Request Body

application/json

##### name

\*string

##### pipeline\_composition

map<string\>|null

##### target\_indexes

[array](https://docs.mistral.ai/api/endpoint/beta/rag/ingestion_pipeline_configurations#operation-register_config_v1_rag_ingestion_pipeline_configurations_put_request_target_indexes_ingestionpipelinetargetindexref)
<[IngestionPipelineTargetIndexRef](https://docs.mistral.ai/api/endpoint/beta/rag/ingestion_pipeline_configurations#operation-register_config_v1_rag_ingestion_pipeline_configurations_put_request_target_indexes_ingestionpipelinetargetindexref)
\>|null

200

Successful Response

##### author\_id

\*string

##### created\_at

\*date-time

##### id

\*string

##### last\_run\_chunks\_count

\*integer

##### last\_run\_time

\*date-time|null

##### modified\_at

\*date-time

##### name

\*string

##### pipeline\_composition

\*map<string\>|null

##### total\_chunks\_count

\*integer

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
      const result = await mistral.beta.rag.ingestionPipelineConfigurations.register({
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
      const result = await mistral.beta.rag.ingestionPipelineConfigurations.register({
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

        res = mistral.beta.rag.ingestion_pipeline_configurations.register(name="<value>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.rag.ingestion_pipeline_configurations.register(name="<value>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/rag/ingestion_pipeline_configurations \
     -X PUT \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "name": "My resource"
    }'

    curl https://api.mistral.ai/v1/rag/ingestion_pipeline_configurations \
     -X PUT \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "name": "My resource"
    }'

200

    {
      "author_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "created_at": "2025-12-17T10:25:07.818693Z",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "last_run_chunks_count": 87,
      "last_run_time": null,
      "modified_at": "2025-12-17T10:41:03.469341Z",
      "name": "My resource",
      "pipeline_composition": null,
      "total_chunks_count": 14
    }

    {
      "author_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "created_at": "2025-12-17T10:25:07.818693Z",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "last_run_chunks_count": 87,
      "last_run_time": null,
      "modified_at": "2025-12-17T10:41:03.469341Z",
      "name": "My resource",
      "pipeline_composition": null,
      "total_chunks_count": 14
    }

_Update Run Info_

**PUT** /v1/rag/ingestion\_pipeline\_configurations/{id}/run\_info

---

Update Run Info

### Parameters

application/json

##### id

\*string

### Request Body

application/json

##### chunks\_count

\*integer

##### execution\_time

\*date-time

200

Successful Response

##### author\_id

\*string

##### created\_at

\*date-time

##### id

\*string

##### last\_run\_chunks\_count

\*integer

##### last\_run\_time

\*date-time|null

##### modified\_at

\*date-time

##### name

\*string

##### pipeline\_composition

\*map<string\>|null

##### total\_chunks\_count

\*integer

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
      const result = await mistral.beta.rag.ingestionPipelineConfigurations.updateRunInfo({
        id: "6b630c1b-b57e-4237-a015-ff6247cbbcf8",
        updateRunInfo: {
          executionTime: new Date("2024-06-27T06:29:04.390Z"),
          chunksCount: 983906,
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
      const result = await mistral.beta.rag.ingestionPipelineConfigurations.updateRunInfo({
        id: "6b630c1b-b57e-4237-a015-ff6247cbbcf8",
        updateRunInfo: {
          executionTime: new Date("2024-06-27T06:29:04.390Z"),
          chunksCount: 983906,
        },
      });

      console.log(result);
    }

    run();

V2

    from mistralai.client import Mistral
    from mistralai.client.utils import parse_datetime
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.rag.ingestion_pipeline_configurations.update_run_info(id="6b630c1b-b57e-4237-a015-ff6247cbbcf8", execution_time=parse_datetime("2024-06-27T06:29:04.390Z"), chunks_count=983906)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    from mistralai.client.utils import parse_datetime
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.rag.ingestion_pipeline_configurations.update_run_info(id="6b630c1b-b57e-4237-a015-ff6247cbbcf8", execution_time=parse_datetime("2024-06-27T06:29:04.390Z"), chunks_count=983906)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/rag/ingestion_pipeline_configurations/{id}/run_info \
     -X PUT \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "chunks_count": 87,
      "execution_time": "2025-01-15T09:30:00Z"
    }'

    curl https://api.mistral.ai/v1/rag/ingestion_pipeline_configurations/{id}/run_info \
     -X PUT \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "chunks_count": 87,
      "execution_time": "2025-01-15T09:30:00Z"
    }'

200

    {
      "author_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "created_at": "2025-12-17T10:25:07.818693Z",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "last_run_chunks_count": 87,
      "last_run_time": null,
      "modified_at": "2025-12-17T10:41:03.469341Z",
      "name": "My resource",
      "pipeline_composition": null,
      "total_chunks_count": 14
    }

    {
      "author_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "created_at": "2025-12-17T10:25:07.818693Z",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "last_run_chunks_count": 87,
      "last_run_time": null,
      "modified_at": "2025-12-17T10:41:03.469341Z",
      "name": "My resource",
      "pipeline_composition": null,
      "total_chunks_count": 14
    }
