# Batch

Source: /api/endpoint/batch

> Batch API

## Batch Endpoints

Batch API

### <b>GET</b> /v1/batch/jobs \{#operation-jobs_api_routes_batch_get_batch_jobs\}

_Get Batch Jobs_

Get a list of batch jobs for your organization and user.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.batch.jobs.list({});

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

    res = mistral.batch.jobs.list(page=0, page_size=100, created_by_me=False, order_by="-created")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/batch/jobs \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-jobs_api_routes_batch_get_batch_jobs_parameters\}

###### page \{#operation-jobs_api_routes_batch_get_batch_jobs_parameters_page\}

###### page_size \{#operation-jobs_api_routes_batch_get_batch_jobs_parameters_page_size\}

###### model \{#operation-jobs_api_routes_batch_get_batch_jobs_parameters_model\}

###### agent_id \{#operation-jobs_api_routes_batch_get_batch_jobs_parameters_agent_id\}

###### metadata \{#operation-jobs_api_routes_batch_get_batch_jobs_parameters_metadata\}

###### created_after \{#operation-jobs_api_routes_batch_get_batch_jobs_parameters_created_after\}

###### created_by_me \{#operation-jobs_api_routes_batch_get_batch_jobs_parameters_created_by_me\}

###### status \{#operation-jobs_api_routes_batch_get_batch_jobs_parameters_status\}

###### order_by \{#operation-jobs_api_routes_batch_get_batch_jobs_parameters_order_by\}

#### Responses Examples \{#operation-jobs_api_routes_batch_get_batch_jobs_responses-examples\}

200

```json
{
  "total": 87
}
```

#### Responses \{#operation-jobs_api_routes_batch_get_batch_jobs_responses\}

200

OK

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-jobs_api_routes_batch_get_batch_jobs_responses_200_application-json_data\}

##### BatchJob \{#operation-jobs_api_routes_batch_get_batch_jobs_responses_200_application-json_data_batchjob\}

###### agent_id \{#operation-jobs_api_routes_batch_get_batch_jobs_responses_200_application-json_data_batchjob_agent_id\}

###### completed_at \{#operation-jobs_api_routes_batch_get_batch_jobs_responses_200_application-json_data_batchjob_completed_at\}

###### completed_requests \{#operation-jobs_api_routes_batch_get_batch_jobs_responses_200_application-json_data_batchjob_completed_requests\}

###### created_at \{#operation-jobs_api_routes_batch_get_batch_jobs_responses_200_application-json_data_batchjob_created_at\}

###### endpoint \{#operation-jobs_api_routes_batch_get_batch_jobs_responses_200_application-json_data_batchjob_endpoint\}

###### error_file \{#operation-jobs_api_routes_batch_get_batch_jobs_responses_200_application-json_data_batchjob_error_file\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### errors \{#operation-jobs_api_routes_batch_get_batch_jobs_responses_200_application-json_data_batchjob_errors\}

##### BatchError \{#operation-jobs_api_routes_batch_get_batch_jobs_responses_200_application-json_data_batchjob_errors_batcherror\}

###### count \{#operation-jobs_api_routes_batch_get_batch_jobs_responses_200_application-json_data_batchjob_errors_batcherror_count\}

_Default Value:_ `1`

###### message \{#operation-jobs_api_routes_batch_get_batch_jobs_responses_200_application-json_data_batchjob_errors_batcherror_message\}

###### failed_requests \{#operation-jobs_api_routes_batch_get_batch_jobs_responses_200_application-json_data_batchjob_failed_requests\}

###### id \{#operation-jobs_api_routes_batch_get_batch_jobs_responses_200_application-json_data_batchjob_id\}

###### input_files \{#operation-jobs_api_routes_batch_get_batch_jobs_responses_200_application-json_data_batchjob_input_files\}

###### metadata \{#operation-jobs_api_routes_batch_get_batch_jobs_responses_200_application-json_data_batchjob_metadata\}

###### model \{#operation-jobs_api_routes_batch_get_batch_jobs_responses_200_application-json_data_batchjob_model\}

###### object \{#operation-jobs_api_routes_batch_get_batch_jobs_responses_200_application-json_data_batchjob_object\}

_Default Value:_ `"batch"`

###### output_file \{#operation-jobs_api_routes_batch_get_batch_jobs_responses_200_application-json_data_batchjob_output_file\}

###### outputs \{#operation-jobs_api_routes_batch_get_batch_jobs_responses_200_application-json_data_batchjob_outputs\}

###### started_at \{#operation-jobs_api_routes_batch_get_batch_jobs_responses_200_application-json_data_batchjob_started_at\}

###### status \{#operation-jobs_api_routes_batch_get_batch_jobs_responses_200_application-json_data_batchjob_status\}

###### succeeded_requests \{#operation-jobs_api_routes_batch_get_batch_jobs_responses_200_application-json_data_batchjob_succeeded_requests\}

###### total_requests \{#operation-jobs_api_routes_batch_get_batch_jobs_responses_200_application-json_data_batchjob_total_requests\}

###### object \{#operation-jobs_api_routes_batch_get_batch_jobs_responses_200_application-json_object\}

_Default Value:_ `"list"`

###### total \{#operation-jobs_api_routes_batch_get_batch_jobs_responses_200_application-json_total\}

### <b>POST</b> /v1/batch/jobs \{#operation-jobs_api_routes_batch_create_batch_job\}

_Create Batch Job_

Create a new batch job, it will be queued for processing.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.batch.jobs.create({
    endpoint: "/v1/moderations",
    model: "mistral-small-latest",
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

    res = mistral.batch.jobs.create(endpoint="/v1/moderations", model="mistral-small-latest", timeout_hours=24)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/batch/jobs \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "endpoint": "/v1/chat/completions"
}'
```

#### Request Example \{#operation-jobs_api_routes_batch_create_batch_job_request-examples\}

```json
{
  "endpoint": "/v1/chat/completions"
}
```

#### Request Body \{#operation-jobs_api_routes_batch_create_batch_job_request\}

###### agent_id \{#operation-jobs_api_routes_batch_create_batch_job_request_agent_id\}

In case you want to use a specific agent from the **deprecated** agents api for batch inference, you can specify the agent ID here.

###### endpoint \{#operation-jobs_api_routes_batch_create_batch_job_request_endpoint\}

###### input_files \{#operation-jobs_api_routes_batch_create_batch_job_request_input_files\}

A list of `.jsonl` files for batch inference.
Each line must be a JSON object with a `body` field containing the request payload:
```json
\{"custom_id": "0", "body": \{"max_tokens": 100, "messages": [\{"role": "user", "content": "What is the best French cheese?"\}]\}\}
\{"custom_id": "1", "body": \{"max_tokens": 100, "messages": [\{"role": "user", "content": "What is the best French wine?"\}]\}\}
```

###### metadata \{#operation-jobs_api_routes_batch_create_batch_job_request_metadata\}

The metadata of your choice to be associated with the batch inference job.

###### model \{#operation-jobs_api_routes_batch_create_batch_job_request_model\}

The model to be used for batch inference.

_Examples:_

```
mistral-small-latest
```

```
mistral-medium-latest
```

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### requests \{#operation-jobs_api_routes_batch_create_batch_job_request_requests\}

##### BatchRequest \{#operation-jobs_api_routes_batch_create_batch_job_request_requests_batchrequest\}

###### body \{#operation-jobs_api_routes_batch_create_batch_job_request_requests_batchrequest_body\}

###### custom_id \{#operation-jobs_api_routes_batch_create_batch_job_request_requests_batchrequest_custom_id\}

###### timeout_hours \{#operation-jobs_api_routes_batch_create_batch_job_request_timeout_hours\}

The timeout in hours for the batch inference job.

_Default Value:_ `24`

#### Responses Examples \{#operation-jobs_api_routes_batch_create_batch_job_responses-examples\}

200

```json
{
  "completed_requests": 87,
  "created_at": 14,
  "endpoint": "ipsum eiusmod",
  "errors": [
    {
      "message": "consequat do"
    }
  ],
  "failed_requests": 56,
  "id": "reprehenderit ut dolore",
  "input_files": [
    "occaecat dolor sit"
  ],
  "status": "QUEUED",
  "succeeded_requests": 91,
  "total_requests": 32
}
```

#### Responses \{#operation-jobs_api_routes_batch_create_batch_job_responses\}

200

OK

###### agent_id \{#operation-jobs_api_routes_batch_create_batch_job_responses_200_application-json_agent_id\}

###### completed_at \{#operation-jobs_api_routes_batch_create_batch_job_responses_200_application-json_completed_at\}

###### completed_requests \{#operation-jobs_api_routes_batch_create_batch_job_responses_200_application-json_completed_requests\}

###### created_at \{#operation-jobs_api_routes_batch_create_batch_job_responses_200_application-json_created_at\}

###### endpoint \{#operation-jobs_api_routes_batch_create_batch_job_responses_200_application-json_endpoint\}

###### error_file \{#operation-jobs_api_routes_batch_create_batch_job_responses_200_application-json_error_file\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### errors \{#operation-jobs_api_routes_batch_create_batch_job_responses_200_application-json_errors\}

##### BatchError \{#operation-jobs_api_routes_batch_create_batch_job_responses_200_application-json_errors_batcherror\}

###### count \{#operation-jobs_api_routes_batch_create_batch_job_responses_200_application-json_errors_batcherror_count\}

_Default Value:_ `1`

###### message \{#operation-jobs_api_routes_batch_create_batch_job_responses_200_application-json_errors_batcherror_message\}

###### failed_requests \{#operation-jobs_api_routes_batch_create_batch_job_responses_200_application-json_failed_requests\}

###### id \{#operation-jobs_api_routes_batch_create_batch_job_responses_200_application-json_id\}

###### input_files \{#operation-jobs_api_routes_batch_create_batch_job_responses_200_application-json_input_files\}

###### metadata \{#operation-jobs_api_routes_batch_create_batch_job_responses_200_application-json_metadata\}

###### model \{#operation-jobs_api_routes_batch_create_batch_job_responses_200_application-json_model\}

###### object \{#operation-jobs_api_routes_batch_create_batch_job_responses_200_application-json_object\}

_Default Value:_ `"batch"`

###### output_file \{#operation-jobs_api_routes_batch_create_batch_job_responses_200_application-json_output_file\}

###### outputs \{#operation-jobs_api_routes_batch_create_batch_job_responses_200_application-json_outputs\}

###### started_at \{#operation-jobs_api_routes_batch_create_batch_job_responses_200_application-json_started_at\}

###### status \{#operation-jobs_api_routes_batch_create_batch_job_responses_200_application-json_status\}

###### succeeded_requests \{#operation-jobs_api_routes_batch_create_batch_job_responses_200_application-json_succeeded_requests\}

###### total_requests \{#operation-jobs_api_routes_batch_create_batch_job_responses_200_application-json_total_requests\}

### <b>GET</b> /v1/batch/jobs/\{job\_id\} \{#operation-jobs_api_routes_batch_get_batch_job\}

_Get Batch Job_

Get a batch job details by its UUID.

Args:
inline: If True, return results inline in the response.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.batch.jobs.get({
    jobId: "4017dc9f-b629-42f4-9700-8c681b9e7f0f",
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

    res = mistral.batch.jobs.get(job_id="4017dc9f-b629-42f4-9700-8c681b9e7f0f")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/batch/jobs/{job_id} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-jobs_api_routes_batch_get_batch_job_parameters\}

###### job_id \{#operation-jobs_api_routes_batch_get_batch_job_parameters_job_id\}

###### inline \{#operation-jobs_api_routes_batch_get_batch_job_parameters_inline\}

#### Responses Examples \{#operation-jobs_api_routes_batch_get_batch_job_responses-examples\}

200

```json
{
  "completed_requests": 87,
  "created_at": 14,
  "endpoint": "ipsum eiusmod",
  "errors": [
    {
      "message": "consequat do"
    }
  ],
  "failed_requests": 56,
  "id": "reprehenderit ut dolore",
  "input_files": [
    "occaecat dolor sit"
  ],
  "status": "QUEUED",
  "succeeded_requests": 91,
  "total_requests": 32
}
```

#### Responses \{#operation-jobs_api_routes_batch_get_batch_job_responses\}

200

OK

###### agent_id \{#operation-jobs_api_routes_batch_get_batch_job_responses_200_application-json_agent_id\}

###### completed_at \{#operation-jobs_api_routes_batch_get_batch_job_responses_200_application-json_completed_at\}

###### completed_requests \{#operation-jobs_api_routes_batch_get_batch_job_responses_200_application-json_completed_requests\}

###### created_at \{#operation-jobs_api_routes_batch_get_batch_job_responses_200_application-json_created_at\}

###### endpoint \{#operation-jobs_api_routes_batch_get_batch_job_responses_200_application-json_endpoint\}

###### error_file \{#operation-jobs_api_routes_batch_get_batch_job_responses_200_application-json_error_file\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### errors \{#operation-jobs_api_routes_batch_get_batch_job_responses_200_application-json_errors\}

##### BatchError \{#operation-jobs_api_routes_batch_get_batch_job_responses_200_application-json_errors_batcherror\}

###### count \{#operation-jobs_api_routes_batch_get_batch_job_responses_200_application-json_errors_batcherror_count\}

_Default Value:_ `1`

###### message \{#operation-jobs_api_routes_batch_get_batch_job_responses_200_application-json_errors_batcherror_message\}

###### failed_requests \{#operation-jobs_api_routes_batch_get_batch_job_responses_200_application-json_failed_requests\}

###### id \{#operation-jobs_api_routes_batch_get_batch_job_responses_200_application-json_id\}

###### input_files \{#operation-jobs_api_routes_batch_get_batch_job_responses_200_application-json_input_files\}

###### metadata \{#operation-jobs_api_routes_batch_get_batch_job_responses_200_application-json_metadata\}

###### model \{#operation-jobs_api_routes_batch_get_batch_job_responses_200_application-json_model\}

###### object \{#operation-jobs_api_routes_batch_get_batch_job_responses_200_application-json_object\}

_Default Value:_ `"batch"`

###### output_file \{#operation-jobs_api_routes_batch_get_batch_job_responses_200_application-json_output_file\}

###### outputs \{#operation-jobs_api_routes_batch_get_batch_job_responses_200_application-json_outputs\}

###### started_at \{#operation-jobs_api_routes_batch_get_batch_job_responses_200_application-json_started_at\}

###### status \{#operation-jobs_api_routes_batch_get_batch_job_responses_200_application-json_status\}

###### succeeded_requests \{#operation-jobs_api_routes_batch_get_batch_job_responses_200_application-json_succeeded_requests\}

###### total_requests \{#operation-jobs_api_routes_batch_get_batch_job_responses_200_application-json_total_requests\}

### <b>DELETE</b> /v1/batch/jobs/\{job\_id\} \{#operation-jobs_api_routes_batch_delete_batch_job\}

_Delete Batch Job_

Request the deletion of a batch job.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.batch.jobs.delete({
    jobId: "d9e71426-5791-49ad-b8d1-cf0d90d1b7d0",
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

    res = mistral.batch.jobs.delete(job_id="d9e71426-5791-49ad-b8d1-cf0d90d1b7d0")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/batch/jobs/{job_id} \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-jobs_api_routes_batch_delete_batch_job_parameters\}

###### job_id \{#operation-jobs_api_routes_batch_delete_batch_job_parameters_job_id\}

#### Responses Examples \{#operation-jobs_api_routes_batch_delete_batch_job_responses-examples\}

200

```json
{
  "id": "ipsum eiusmod"
}
```

#### Responses \{#operation-jobs_api_routes_batch_delete_batch_job_responses\}

200

OK

###### deleted \{#operation-jobs_api_routes_batch_delete_batch_job_responses_200_application-json_deleted\}

_Default Value:_ `true`

###### id \{#operation-jobs_api_routes_batch_delete_batch_job_responses_200_application-json_id\}

###### object \{#operation-jobs_api_routes_batch_delete_batch_job_responses_200_application-json_object\}

_Default Value:_ `"batch"`

### <b>POST</b> /v1/batch/jobs/\{job\_id\}/cancel \{#operation-jobs_api_routes_batch_cancel_batch_job\}

_Cancel Batch Job_

Request the cancellation of a batch job.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.batch.jobs.cancel({
    jobId: "4fb29d1c-535b-4f0a-a1cb-2167f86da569",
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

    res = mistral.batch.jobs.cancel(job_id="4fb29d1c-535b-4f0a-a1cb-2167f86da569")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/batch/jobs/{job_id}/cancel \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-jobs_api_routes_batch_cancel_batch_job_parameters\}

###### job_id \{#operation-jobs_api_routes_batch_cancel_batch_job_parameters_job_id\}

#### Responses Examples \{#operation-jobs_api_routes_batch_cancel_batch_job_responses-examples\}

200

```json
{
  "completed_requests": 87,
  "created_at": 14,
  "endpoint": "ipsum eiusmod",
  "errors": [
    {
      "message": "consequat do"
    }
  ],
  "failed_requests": 56,
  "id": "reprehenderit ut dolore",
  "input_files": [
    "occaecat dolor sit"
  ],
  "status": "QUEUED",
  "succeeded_requests": 91,
  "total_requests": 32
}
```

#### Responses \{#operation-jobs_api_routes_batch_cancel_batch_job_responses\}

200

OK

###### agent_id \{#operation-jobs_api_routes_batch_cancel_batch_job_responses_200_application-json_agent_id\}

###### completed_at \{#operation-jobs_api_routes_batch_cancel_batch_job_responses_200_application-json_completed_at\}

###### completed_requests \{#operation-jobs_api_routes_batch_cancel_batch_job_responses_200_application-json_completed_requests\}

###### created_at \{#operation-jobs_api_routes_batch_cancel_batch_job_responses_200_application-json_created_at\}

###### endpoint \{#operation-jobs_api_routes_batch_cancel_batch_job_responses_200_application-json_endpoint\}

###### error_file \{#operation-jobs_api_routes_batch_cancel_batch_job_responses_200_application-json_error_file\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### errors \{#operation-jobs_api_routes_batch_cancel_batch_job_responses_200_application-json_errors\}

##### BatchError \{#operation-jobs_api_routes_batch_cancel_batch_job_responses_200_application-json_errors_batcherror\}

###### count \{#operation-jobs_api_routes_batch_cancel_batch_job_responses_200_application-json_errors_batcherror_count\}

_Default Value:_ `1`

###### message \{#operation-jobs_api_routes_batch_cancel_batch_job_responses_200_application-json_errors_batcherror_message\}

###### failed_requests \{#operation-jobs_api_routes_batch_cancel_batch_job_responses_200_application-json_failed_requests\}

###### id \{#operation-jobs_api_routes_batch_cancel_batch_job_responses_200_application-json_id\}

###### input_files \{#operation-jobs_api_routes_batch_cancel_batch_job_responses_200_application-json_input_files\}

###### metadata \{#operation-jobs_api_routes_batch_cancel_batch_job_responses_200_application-json_metadata\}

###### model \{#operation-jobs_api_routes_batch_cancel_batch_job_responses_200_application-json_model\}

###### object \{#operation-jobs_api_routes_batch_cancel_batch_job_responses_200_application-json_object\}

_Default Value:_ `"batch"`

###### output_file \{#operation-jobs_api_routes_batch_cancel_batch_job_responses_200_application-json_output_file\}

###### outputs \{#operation-jobs_api_routes_batch_cancel_batch_job_responses_200_application-json_outputs\}

###### started_at \{#operation-jobs_api_routes_batch_cancel_batch_job_responses_200_application-json_started_at\}

###### status \{#operation-jobs_api_routes_batch_cancel_batch_job_responses_200_application-json_status\}

###### succeeded_requests \{#operation-jobs_api_routes_batch_cancel_batch_job_responses_200_application-json_succeeded_requests\}

###### total_requests \{#operation-jobs_api_routes_batch_cancel_batch_job_responses_200_application-json_total_requests\}
