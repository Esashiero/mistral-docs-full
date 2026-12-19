# Batch Endpoints

Batch API

### Examples

Real world code examples

_Get Batch Jobs_

**GET** /v1/batch/jobs

---

Get a list of batch jobs for your organization and user.

### Parameters

application/json

##### page

integer

##### page\_size

integer

##### model

string|null

##### agent\_id

string|null

##### metadata

map<any\>|null

##### created\_after

date-time|null

##### created\_by\_me

boolean

##### status

array<"QUEUED"|"RUNNING"|"SUCCESS"|"FAILED"|"TIMEOUT\_EXCEEDED"|"CANCELLATION\_REQUESTED"|"CANCELLED"\>|null

##### order\_by

"created"|"-created"

200

OK

##### data

[array](https://docs.mistral.ai/api/endpoint/batch#operation-jobs_api_routes_batch_get_batch_jobs_responses_200_application-json_data_batchjob)
<[BatchJob](https://docs.mistral.ai/api/endpoint/batch#operation-jobs_api_routes_batch_get_batch_jobs_responses_200_application-json_data_batchjob)
\>

##### object

string

_Default Value:_ `"list"`

##### total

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
      const result = await mistral.batch.jobs.list({});

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.batch.jobs.list({});

      console.log(result);
    }

    run();

V2V1

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.batch.jobs.list(page=0, page_size=100, created_by_me=False, order_by="-created")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.batch.jobs.list(page=0, page_size=100, created_by_me=False, order_by="-created")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/batch/jobs \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/batch/jobs \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "total": 87
    }

    {
      "total": 87
    }

_Create Batch Job_

**POST** /v1/batch/jobs

---

Create a new batch job, it will be queued for processing.

### Request Body

application/json

##### agent\_id

string|null

In case you want to use a specific agent from the **deprecated** agents api for batch inference, you can specify the agent ID here.

##### endpoint

\*"/v1/chat/completions"|"/v1/embeddings"|"/v1/fim/completions"|"/v1/moderations"|"/v1/chat/moderations"|"/v1/ocr"|"/v1/classifications"|"/v1/chat/classifications"|"/v1/conversations"|"/v1/audio/transcriptions"

##### input\_files

array<string\>|null

A list of `.jsonl` files for batch inference. Each line must be a JSON object with a `body` field containing the request payload:

    \{"custom_id": "0", "body": \{"max_tokens": 100, "messages": [\{"role": "user", "content": "What is the best French cheese?"\}]\}\}
    \{"custom_id": "1", "body": \{"max_tokens": 100, "messages": [\{"role": "user", "content": "What is the best French wine?"\}]\}\}

    \{"custom_id": "0", "body": \{"max_tokens": 100, "messages": [\{"role": "user", "content": "What is the best French cheese?"\}]\}\}
    \{"custom_id": "1", "body": \{"max_tokens": 100, "messages": [\{"role": "user", "content": "What is the best French wine?"\}]\}\}

##### metadata

map<string\>|null

The metadata of your choice to be associated with the batch inference job.

##### model

string|null

The model to be used for batch inference.

##### requests

[array](https://docs.mistral.ai/api/endpoint/batch#operation-jobs_api_routes_batch_create_batch_job_request_requests_batchrequest)
<[BatchRequest](https://docs.mistral.ai/api/endpoint/batch#operation-jobs_api_routes_batch_create_batch_job_request_requests_batchrequest)
\>|null

##### timeout\_hours

integer

_Default Value:_ `24`

The timeout in hours for the batch inference job.

200

OK

##### agent\_id

string|null

##### completed\_at

integer|null

##### completed\_requests

\*integer

##### created\_at

\*integer

##### endpoint

\*string

##### error\_file

string|null

##### errors

\*[array](https://docs.mistral.ai/api/endpoint/batch#operation-jobs_api_routes_batch_create_batch_job_responses_200_application-json_errors_batcherror)
<[BatchError](https://docs.mistral.ai/api/endpoint/batch#operation-jobs_api_routes_batch_create_batch_job_responses_200_application-json_errors_batcherror)
\>

##### failed\_requests

\*integer

##### id

\*string

##### input\_files

\*array<string\>

##### metadata

map<any\>|null

##### model

string|null

##### object

string

_Default Value:_ `"batch"`

##### output\_file

string|null

##### outputs

array<map<any\>\>|null

##### started\_at

integer|null

##### status

\*"QUEUED"|"RUNNING"|"SUCCESS"|"FAILED"|"TIMEOUT\_EXCEEDED"|"CANCELLATION\_REQUESTED"|"CANCELLED"

##### succeeded\_requests

\*integer

##### total\_requests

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
      const result = await mistral.batch.jobs.create({
        endpoint: "/v1/moderations",
        model: "mistral-small-latest",
      });

      console.log(result);
    }

    run();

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

V2V1

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.batch.jobs.create(endpoint="/v1/moderations", model="mistral-small-latest", timeout_hours=24)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.batch.jobs.create(endpoint="/v1/moderations", model="mistral-small-latest", timeout_hours=24)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/batch/jobs \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "endpoint": "/v1/chat/completions"
    }'

    curl https://api.mistral.ai/v1/batch/jobs \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "endpoint": "/v1/chat/completions"
    }'

200

    {
      "completed_requests": "10",
      "created_at": 14,
      "endpoint": "/v1/chat/completions",
      "errors": [\
        {\
          "message": "Example message."\
        }\
      ],
      "failed_requests": "0",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "input_files": [\
        "019b2bd7-96e7-7219-8c0b-45a73da50088"\
      ],
      "status": "QUEUED",
      "succeeded_requests": "10",
      "total_requests": "10"
    }

    {
      "completed_requests": "10",
      "created_at": 14,
      "endpoint": "/v1/chat/completions",
      "errors": [\
        {\
          "message": "Example message."\
        }\
      ],
      "failed_requests": "0",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "input_files": [\
        "019b2bd7-96e7-7219-8c0b-45a73da50088"\
      ],
      "status": "QUEUED",
      "succeeded_requests": "10",
      "total_requests": "10"
    }

_Get Batch Job_

**GET** /v1/batch/jobs/{job\_id}

---

Get a batch job details by its UUID.

Args: inline: If True, return results inline in the response.

### Parameters

application/json

##### job\_id

\*string

##### inline

boolean|null

200

OK

##### agent\_id

string|null

##### completed\_at

integer|null

##### completed\_requests

\*integer

##### created\_at

\*integer

##### endpoint

\*string

##### error\_file

string|null

##### errors

\*[array](https://docs.mistral.ai/api/endpoint/batch#operation-jobs_api_routes_batch_get_batch_job_responses_200_application-json_errors_batcherror)
<[BatchError](https://docs.mistral.ai/api/endpoint/batch#operation-jobs_api_routes_batch_get_batch_job_responses_200_application-json_errors_batcherror)
\>

##### failed\_requests

\*integer

##### id

\*string

##### input\_files

\*array<string\>

##### metadata

map<any\>|null

##### model

string|null

##### object

string

_Default Value:_ `"batch"`

##### output\_file

string|null

##### outputs

array<map<any\>\>|null

##### started\_at

integer|null

##### status

\*"QUEUED"|"RUNNING"|"SUCCESS"|"FAILED"|"TIMEOUT\_EXCEEDED"|"CANCELLATION\_REQUESTED"|"CANCELLED"

##### succeeded\_requests

\*integer

##### total\_requests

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
      const result = await mistral.batch.jobs.get({
        jobId: "4017dc9f-b629-42f4-9700-8c681b9e7f0f",
      });

      console.log(result);
    }

    run();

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

V2V1

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.batch.jobs.get(job_id="4017dc9f-b629-42f4-9700-8c681b9e7f0f")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.batch.jobs.get(job_id="4017dc9f-b629-42f4-9700-8c681b9e7f0f")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/batch/jobs/{job_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/batch/jobs/{job_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "completed_requests": "10",
      "created_at": 14,
      "endpoint": "/v1/chat/completions",
      "errors": [\
        {\
          "message": "Example message."\
        }\
      ],
      "failed_requests": "0",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "input_files": [\
        "019b2bd7-96e7-7219-8c0b-45a73da50088"\
      ],
      "status": "QUEUED",
      "succeeded_requests": "10",
      "total_requests": "10"
    }

    {
      "completed_requests": "10",
      "created_at": 14,
      "endpoint": "/v1/chat/completions",
      "errors": [\
        {\
          "message": "Example message."\
        }\
      ],
      "failed_requests": "0",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "input_files": [\
        "019b2bd7-96e7-7219-8c0b-45a73da50088"\
      ],
      "status": "QUEUED",
      "succeeded_requests": "10",
      "total_requests": "10"
    }

_Delete Batch Job_

**DELETE** /v1/batch/jobs/{job\_id}

---

Request the deletion of a batch job.

### Parameters

application/json

##### job\_id

\*string

200

OK

##### deleted

boolean

_Default Value:_ `true`

##### id

\*string

##### object

string

_Default Value:_ `"batch"`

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
      const result = await mistral.batch.jobs.delete({
        jobId: "d9e71426-5791-49ad-b8d1-cf0d90d1b7d0",
      });

      console.log(result);
    }

    run();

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.batch.jobs.delete(job_id="d9e71426-5791-49ad-b8d1-cf0d90d1b7d0")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.batch.jobs.delete(job_id="d9e71426-5791-49ad-b8d1-cf0d90d1b7d0")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/batch/jobs/{job_id} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/batch/jobs/{job_id} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

200

    {
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

    {
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

_Cancel Batch Job_

**POST** /v1/batch/jobs/{job\_id}/cancel

---

Request the cancellation of a batch job.

### Parameters

application/json

##### job\_id

\*string

200

OK

##### agent\_id

string|null

##### completed\_at

integer|null

##### completed\_requests

\*integer

##### created\_at

\*integer

##### endpoint

\*string

##### error\_file

string|null

##### errors

\*[array](https://docs.mistral.ai/api/endpoint/batch#operation-jobs_api_routes_batch_cancel_batch_job_responses_200_application-json_errors_batcherror)
<[BatchError](https://docs.mistral.ai/api/endpoint/batch#operation-jobs_api_routes_batch_cancel_batch_job_responses_200_application-json_errors_batcherror)
\>

##### failed\_requests

\*integer

##### id

\*string

##### input\_files

\*array<string\>

##### metadata

map<any\>|null

##### model

string|null

##### object

string

_Default Value:_ `"batch"`

##### output\_file

string|null

##### outputs

array<map<any\>\>|null

##### started\_at

integer|null

##### status

\*"QUEUED"|"RUNNING"|"SUCCESS"|"FAILED"|"TIMEOUT\_EXCEEDED"|"CANCELLATION\_REQUESTED"|"CANCELLED"

##### succeeded\_requests

\*integer

##### total\_requests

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
      const result = await mistral.batch.jobs.cancel({
        jobId: "4fb29d1c-535b-4f0a-a1cb-2167f86da569",
      });

      console.log(result);
    }

    run();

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

V2V1

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.batch.jobs.cancel(job_id="4fb29d1c-535b-4f0a-a1cb-2167f86da569")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.batch.jobs.cancel(job_id="4fb29d1c-535b-4f0a-a1cb-2167f86da569")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/batch/jobs/{job_id}/cancel \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/batch/jobs/{job_id}/cancel \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

200

    {
      "completed_requests": "10",
      "created_at": 14,
      "endpoint": "/v1/chat/completions",
      "errors": [\
        {\
          "message": "Example message."\
        }\
      ],
      "failed_requests": "0",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "input_files": [\
        "019b2bd7-96e7-7219-8c0b-45a73da50088"\
      ],
      "status": "QUEUED",
      "succeeded_requests": "10",
      "total_requests": "10"
    }

    {
      "completed_requests": "10",
      "created_at": 14,
      "endpoint": "/v1/chat/completions",
      "errors": [\
        {\
          "message": "Example message."\
        }\
      ],
      "failed_requests": "0",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "input_files": [\
        "019b2bd7-96e7-7219-8c0b-45a73da50088"\
      ],
      "status": "QUEUED",
      "succeeded_requests": "10",
      "total_requests": "10"
    }
