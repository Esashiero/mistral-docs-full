# Beta Observability Evaluations Records Endpoints

(beta) Observability - Evaluations - Records API.

### Examples

Real world code examples

_Get a specific record from an evaluation run_

**GET** /v1/observability/evaluation-runs\_v2/{run\_id}/records/{record\_id}

---

Get a specific record from an evaluation run

### Parameters

application/json

##### run\_id

\*string

##### record\_id

\*string

200

Successful Response

##### created\_at

\*date-time

##### dataset\_record\_id

string|null

##### deleted\_at

\*date-time|null

##### id

\*string

##### input

\*any

##### output\_record

[EvaluationRunOutputRecordV2](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/records#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2)
|null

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
      const result = await mistral.beta.observability.evaluations.records.get({
        runId: "4561f251-c638-4a33-8739-db876b032f73",
        recordId: "24b40e66-4e0d-4788-bb5a-df09239c7ba9",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.observability.evaluations.records.get({
        runId: "4561f251-c638-4a33-8739-db876b032f73",
        recordId: "24b40e66-4e0d-4788-bb5a-df09239c7ba9",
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

        res = mistral.beta.observability.evaluations.records.get(run_id="4561f251-c638-4a33-8739-db876b032f73", record_id="24b40e66-4e0d-4788-bb5a-df09239c7ba9")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.evaluations.records.get(run_id="4561f251-c638-4a33-8739-db876b032f73", record_id="24b40e66-4e0d-4788-bb5a-df09239c7ba9")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/evaluation-runs_v2/{run_id}/records/{record_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/observability/evaluation-runs_v2/{run_id}/records/{record_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "deleted_at": null,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "input": null,
      "updated_at": "2025-12-17T10:41:03.469341Z"
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "deleted_at": null,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "input": null,
      "updated_at": "2025-12-17T10:41:03.469341Z"
    }

_Search records for an evaluation run with content filters_

**POST** /v1/observability/evaluation-runs\_v2/{run\_id}/records/search

---

Search records for an evaluation run with content filters

### Parameters

application/json

##### run\_id

\*string

##### page\_size

integer

##### page

integer

### Request Body

application/json

[EvaluationRunRecordFilterInput](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/records#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_evaluationrunrecordfilterinput)
|null

#### EvaluationRunRecordFilterInput

{object}

200

Successful Response

##### records

\*[PaginatedResultEvaluationRunRecordV2Response](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/records#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response)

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
      const result = await mistral.beta.observability.evaluations.records.search({
        runId: "3ec2a158-4bb7-4020-8a52-0f64a2745094",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.observability.evaluations.records.search({
        runId: "3ec2a158-4bb7-4020-8a52-0f64a2745094",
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

        res = mistral.beta.observability.evaluations.records.search(run_id="3ec2a158-4bb7-4020-8a52-0f64a2745094", page_size=50, page=1)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.evaluations.records.search(run_id="3ec2a158-4bb7-4020-8a52-0f64a2745094", page_size=50, page=1)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/evaluation-runs_v2/{run_id}/records/search \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d 'null'

    curl https://api.mistral.ai/v1/observability/evaluation-runs_v2/{run_id}/records/search \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d 'null'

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
