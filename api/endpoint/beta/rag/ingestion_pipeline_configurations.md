# Beta RAG Ingestion Pipeline Configurations

Source: /api/endpoint/beta/rag/ingestion_pipeline_configurations

> (beta) RAG API - ingestion pipeline configurations.

## Beta RAG Ingestion Pipeline Configurations Endpoints

(beta) RAG API - ingestion pipeline configurations.

### <b>GET</b> /v1/rag/ingestion\_pipeline\_configurations \{#operation-get_configs_v1_rag_ingestion_pipeline_configurations_get\}

_List ingestion pipeline configurations_

For the current workspace, lists all of the registered ingestion pipeline configurations.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.rag.ingestionPipelineConfigurations.list();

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

    res = mistral.beta.rag.ingestion_pipeline_configurations.list()

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/rag/ingestion_pipeline_configurations \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Responses Examples \{#operation-get_configs_v1_rag_ingestion_pipeline_configurations_get_responses-examples\}

200

```json
[
  {
    "author_id": "ipsum eiusmod",
    "created_at": "2025-10-07T20:56:01.974Z",
    "id": "consequat do",
    "last_run_chunks_count": 87,
    "last_run_time": null,
    "modified_at": "2025-10-07T20:56:01.974Z",
    "name": "reprehenderit ut dolore",
    "pipeline_composition": null,
    "total_chunks_count": 14
  }
]
```

#### Responses \{#operation-get_configs_v1_rag_ingestion_pipeline_configurations_get_responses\}

200

<FrontMatterDisplayType
/>

Successful Response

##### IngestionPipelineConfiguration \{#operation-get_configs_v1_rag_ingestion_pipeline_configurations_get_responses_200_application-json_ingestionpipelineconfiguration\}

###### author_id \{#operation-get_configs_v1_rag_ingestion_pipeline_configurations_get_responses_200_application-json_ingestionpipelineconfiguration_author_id\}

###### created_at \{#operation-get_configs_v1_rag_ingestion_pipeline_configurations_get_responses_200_application-json_ingestionpipelineconfiguration_created_at\}

###### id \{#operation-get_configs_v1_rag_ingestion_pipeline_configurations_get_responses_200_application-json_ingestionpipelineconfiguration_id\}

###### last_run_chunks_count \{#operation-get_configs_v1_rag_ingestion_pipeline_configurations_get_responses_200_application-json_ingestionpipelineconfiguration_last_run_chunks_count\}

###### last_run_time \{#operation-get_configs_v1_rag_ingestion_pipeline_configurations_get_responses_200_application-json_ingestionpipelineconfiguration_last_run_time\}

###### modified_at \{#operation-get_configs_v1_rag_ingestion_pipeline_configurations_get_responses_200_application-json_ingestionpipelineconfiguration_modified_at\}

###### name \{#operation-get_configs_v1_rag_ingestion_pipeline_configurations_get_responses_200_application-json_ingestionpipelineconfiguration_name\}

###### pipeline_composition \{#operation-get_configs_v1_rag_ingestion_pipeline_configurations_get_responses_200_application-json_ingestionpipelineconfiguration_pipeline_composition\}

###### total_chunks_count \{#operation-get_configs_v1_rag_ingestion_pipeline_configurations_get_responses_200_application-json_ingestionpipelineconfiguration_total_chunks_count\}

### <b>PUT</b> /v1/rag/ingestion\_pipeline\_configurations \{#operation-register_config_v1_rag_ingestion_pipeline_configurations_put\}

_Register Config_

Register an ingestion configuration.

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.beta.rag.ingestion_pipeline_configurations.register(name="<value>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/rag/ingestion_pipeline_configurations \
 -X PUT \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "name": "ipsum eiusmod"
}'
```

#### Request Example \{#operation-register_config_v1_rag_ingestion_pipeline_configurations_put_request-examples\}

```json
{
  "name": "ipsum eiusmod"
}
```

#### Request Body \{#operation-register_config_v1_rag_ingestion_pipeline_configurations_put_request\}

###### name \{#operation-register_config_v1_rag_ingestion_pipeline_configurations_put_request_name\}

###### pipeline_composition \{#operation-register_config_v1_rag_ingestion_pipeline_configurations_put_request_pipeline_composition\}

#### Responses Examples \{#operation-register_config_v1_rag_ingestion_pipeline_configurations_put_responses-examples\}

200

```json
{
  "author_id": "ipsum eiusmod",
  "created_at": "2025-10-07T20:56:01.974Z",
  "id": "consequat do",
  "last_run_chunks_count": 87,
  "last_run_time": null,
  "modified_at": "2025-10-07T20:56:01.974Z",
  "name": "reprehenderit ut dolore",
  "pipeline_composition": null,
  "total_chunks_count": 14
}
```

#### Responses \{#operation-register_config_v1_rag_ingestion_pipeline_configurations_put_responses\}

200

Successful Response

###### author_id \{#operation-register_config_v1_rag_ingestion_pipeline_configurations_put_responses_200_application-json_author_id\}

###### created_at \{#operation-register_config_v1_rag_ingestion_pipeline_configurations_put_responses_200_application-json_created_at\}

###### id \{#operation-register_config_v1_rag_ingestion_pipeline_configurations_put_responses_200_application-json_id\}

###### last_run_chunks_count \{#operation-register_config_v1_rag_ingestion_pipeline_configurations_put_responses_200_application-json_last_run_chunks_count\}

###### last_run_time \{#operation-register_config_v1_rag_ingestion_pipeline_configurations_put_responses_200_application-json_last_run_time\}

###### modified_at \{#operation-register_config_v1_rag_ingestion_pipeline_configurations_put_responses_200_application-json_modified_at\}

###### name \{#operation-register_config_v1_rag_ingestion_pipeline_configurations_put_responses_200_application-json_name\}

###### pipeline_composition \{#operation-register_config_v1_rag_ingestion_pipeline_configurations_put_responses_200_application-json_pipeline_composition\}

###### total_chunks_count \{#operation-register_config_v1_rag_ingestion_pipeline_configurations_put_responses_200_application-json_total_chunks_count\}

### <b>PUT</b> /v1/rag/ingestion\_pipeline\_configurations/\{id\}/run\_info \{#operation-update_run_info_v1_rag_ingestion_pipeline_configurations_id_run_info_put\}

_Update Run Info_

Update Run Info

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
from mistralai.client.utils import parse_datetime
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.beta.rag.ingestion_pipeline_configurations.update_run_info(id="6b630c1b-b57e-4237-a015-ff6247cbbcf8", execution_time=parse_datetime("2024-06-27T06:29:04.390Z"), chunks_count=983906)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/rag/ingestion_pipeline_configurations/{id}/run_info \
 -X PUT \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "chunks_count": 87,
  "execution_time": "2025-10-07T20:56:01.974Z"
}'
```

#### Parameters \{#operation-update_run_info_v1_rag_ingestion_pipeline_configurations_id_run_info_put_parameters\}

###### id \{#operation-update_run_info_v1_rag_ingestion_pipeline_configurations_id_run_info_put_parameters_id\}

#### Request Example \{#operation-update_run_info_v1_rag_ingestion_pipeline_configurations_id_run_info_put_request-examples\}

```json
{
  "chunks_count": 87,
  "execution_time": "2025-10-07T20:56:01.974Z"
}
```

#### Request Body \{#operation-update_run_info_v1_rag_ingestion_pipeline_configurations_id_run_info_put_request\}

###### chunks_count \{#operation-update_run_info_v1_rag_ingestion_pipeline_configurations_id_run_info_put_request_chunks_count\}

###### execution_time \{#operation-update_run_info_v1_rag_ingestion_pipeline_configurations_id_run_info_put_request_execution_time\}

#### Responses Examples \{#operation-update_run_info_v1_rag_ingestion_pipeline_configurations_id_run_info_put_responses-examples\}

200

```json
{
  "author_id": "ipsum eiusmod",
  "created_at": "2025-10-07T20:56:01.974Z",
  "id": "consequat do",
  "last_run_chunks_count": 87,
  "last_run_time": null,
  "modified_at": "2025-10-07T20:56:01.974Z",
  "name": "reprehenderit ut dolore",
  "pipeline_composition": null,
  "total_chunks_count": 14
}
```

#### Responses \{#operation-update_run_info_v1_rag_ingestion_pipeline_configurations_id_run_info_put_responses\}

200

Successful Response

###### author_id \{#operation-update_run_info_v1_rag_ingestion_pipeline_configurations_id_run_info_put_responses_200_application-json_author_id\}

###### created_at \{#operation-update_run_info_v1_rag_ingestion_pipeline_configurations_id_run_info_put_responses_200_application-json_created_at\}

###### id \{#operation-update_run_info_v1_rag_ingestion_pipeline_configurations_id_run_info_put_responses_200_application-json_id\}

###### last_run_chunks_count \{#operation-update_run_info_v1_rag_ingestion_pipeline_configurations_id_run_info_put_responses_200_application-json_last_run_chunks_count\}

###### last_run_time \{#operation-update_run_info_v1_rag_ingestion_pipeline_configurations_id_run_info_put_responses_200_application-json_last_run_time\}

###### modified_at \{#operation-update_run_info_v1_rag_ingestion_pipeline_configurations_id_run_info_put_responses_200_application-json_modified_at\}

###### name \{#operation-update_run_info_v1_rag_ingestion_pipeline_configurations_id_run_info_put_responses_200_application-json_name\}

###### pipeline_composition \{#operation-update_run_info_v1_rag_ingestion_pipeline_configurations_id_run_info_put_responses_200_application-json_pipeline_composition\}

###### total_chunks_count \{#operation-update_run_info_v1_rag_ingestion_pipeline_configurations_id_run_info_put_responses_200_application-json_total_chunks_count\}
