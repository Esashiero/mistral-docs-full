# Beta Observability Evaluations Runs Endpoints

(beta) Observability - Evaluations - Runs API.

### Examples

Real world code examples

_Search evaluation runs with filters_

**POST** /v1/observability/evaluations\_v2/{evaluation\_slug}/runs/search

---

Search evaluation runs with filters

### Parameters

application/json

##### evaluation\_slug

\*string

##### page\_size

integer

##### page

integer

### Request Body

application/json

[EvaluationRunFilterInput](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/runs#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_evaluationrunfilterinput)
|null

#### EvaluationRunFilterInput

{object}

200

Successful Response

##### runs

\*[PaginatedResultEvaluationRunV2Response](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/runs#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response)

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
      const result = await mistral.beta.observability.evaluations.runs.search({
        evaluationSlug: "<value>",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.observability.evaluations.runs.search({
        evaluationSlug: "<value>",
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

        res = mistral.beta.observability.evaluations.runs.search(evaluation_slug="<value>", page_size=50, page=1)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.evaluations.runs.search(evaluation_slug="<value>", page_size=50, page=1)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/evaluations_v2/{evaluation_slug}/runs/search \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d 'null'

    curl https://api.mistral.ai/v1/observability/evaluations_v2/{evaluation_slug}/runs/search \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d 'null'

200

    {
      "runs": {
        "count": 87
      }
    }

    {
      "runs": {
        "count": 87
      }
    }

_Search evaluation runs across all evaluations_

**POST** /v1/observability/evaluation-runs\_v2/search

---

Search evaluation runs across all evaluations

### Parameters

application/json

##### page\_size

integer

##### page

integer

### Request Body

application/json

[EvaluationRunFilterInput](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/runs#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_evaluationrunfilterinput)
|null

#### EvaluationRunFilterInput

{object}

200

Successful Response

##### runs

\*[PaginatedResultEvaluationRunV2WithRefsResponse](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/runs#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse)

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
      const result = await mistral.beta.observability.evaluations.runs.searchAll({});

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.observability.evaluations.runs.searchAll({});

      console.log(result);
    }

    run();

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.evaluations.runs.search_all(page_size=50, page=1)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.evaluations.runs.search_all(page_size=50, page=1)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/evaluation-runs_v2/search \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d 'null'

    curl https://api.mistral.ai/v1/observability/evaluation-runs_v2/search \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d 'null'

200

    {
      "runs": {
        "count": 87
      }
    }

    {
      "runs": {
        "count": 87
      }
    }

_Get a specific evaluation run by ID_

**GET** /v1/observability/evaluation-runs\_v2/{run\_id}

---

Get a specific evaluation run by ID

### Parameters

application/json

##### run\_id

\*string

200

Successful Response

##### created\_at

\*date-time

##### creator\_id

\*string

##### creator\_type

"api\_key"|"service\_account"|"user"

##### dataset\_id

string|null

##### deleted\_at

\*date-time|null

##### description

\*string|null

##### evaluation\_id

\*string

##### evaluators

\*[array](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/runs#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2)
<[EvaluatorV2](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/runs#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2)
\>

##### failed\_record\_count

integer|null

Records whose task or at least one score failed, out of `record_count`. Failed tasks and scores are left out of `statistics`, `goal_results` and `passed`. Null for runs created before this counter existed.

##### goal\_results

[map](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/runs#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_goal_results_goalresult)
<[GoalResult](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/runs#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_goal_results_goalresult)
\>

##### id

\*string

##### metadata\_

\*map<any\>

##### name

\*string

##### num\_generations

\*integer

##### optimization

[RunOptimizationRef](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/runs#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_optimization_runoptimizationref)
|null

Typed run→optimization back-ref, derived at read from the optimization\_run link.

Not stored on the run (single source of truth = optimization\_run); lets a run row show its optimization (id + name) without an extra request per run.

##### passed

boolean|null

##### record\_count

integer|null

Records whose results were uploaded so far, failed or not. Null for runs created before this counter existed.

##### run\_evaluators

[array](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/runs#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2)
<[EvaluatorV2](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/runs#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2)
\>

##### run\_info

map<any\>|null

##### run\_scores

[map](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/runs#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_scores_evaluationrunscorev2)
<[EvaluationRunScoreV2](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/runs#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_scores_evaluationrunscorev2)
\>

##### statistics

map<[NumericStatistics](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/runs#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_numericstatistics)
|[CategoricalStatistics](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/runs#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_categoricalstatistics)
|[UnsupportedStatistics](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/runs#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_unsupportedstatistics)
\>

##### status

string

_Default Value:_ `"completed"`

##### system

[SystemV2](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/runs#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_system_systemv2)
|null

##### tags

\*array<string\>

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
      const result = await mistral.beta.observability.evaluations.runs.get({
        runId: "c120b634-146a-4ae3-bd38-b7a168c4c8ce",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.observability.evaluations.runs.get({
        runId: "c120b634-146a-4ae3-bd38-b7a168c4c8ce",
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

        res = mistral.beta.observability.evaluations.runs.get(run_id="c120b634-146a-4ae3-bd38-b7a168c4c8ce")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.evaluations.runs.get(run_id="c120b634-146a-4ae3-bd38-b7a168c4c8ce")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/evaluation-runs_v2/{run_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/observability/evaluation-runs_v2/{run_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "creator_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "deleted_at": null,
      "description": null,
      "evaluation_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "evaluators": [\
        {\
          "created_at": "2025-12-17T10:25:07.818693Z",\
          "deleted_at": null,\
          "description": null,\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "name": "My resource",\
          "num_scores": 87,\
          "tags": [\
            "nostrud"\
          ],\
          "updated_at": "2025-12-17T10:41:03.469341Z"\
        }\
      ],
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "metadata_": [\
        null\
      ],
      "name": "My resource",
      "num_generations": 14,
      "tags": [\
        "dolor"\
      ],
      "updated_at": "2025-12-17T10:41:03.469341Z"
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "creator_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "deleted_at": null,
      "description": null,
      "evaluation_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "evaluators": [\
        {\
          "created_at": "2025-12-17T10:25:07.818693Z",\
          "deleted_at": null,\
          "description": null,\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "name": "My resource",\
          "num_scores": 87,\
          "tags": [\
            "nostrud"\
          ],\
          "updated_at": "2025-12-17T10:41:03.469341Z"\
        }\
      ],
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "metadata_": [\
        null\
      ],
      "name": "My resource",
      "num_generations": 14,
      "tags": [\
        "dolor"\
      ],
      "updated_at": "2025-12-17T10:41:03.469341Z"
    }

_Get statistics for a specific evaluation run_

**GET** /v1/observability/evaluation-runs\_v2/{run\_id}/statistics

---

Get statistics for a specific evaluation run

### Parameters

application/json

##### run\_id

\*string

200

Successful Response

##### goal\_results

[map](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/runs#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_goal_results_goalresult)
<[GoalResult](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/runs#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_goal_results_goalresult)
\>

##### passed

boolean|null

##### run\_id

\*string

##### statistics

\*map<[NumericStatistics](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/runs#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_numericstatistics)
|[CategoricalStatistics](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/runs#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_categoricalstatistics)
|[UnsupportedStatistics](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/runs#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_unsupportedstatistics)
\>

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
      const result = await mistral.beta.observability.evaluations.runs.getStatistics({
        runId: "a38473a2-532a-4cb8-9320-a7f617d16595",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.observability.evaluations.runs.getStatistics({
        runId: "a38473a2-532a-4cb8-9320-a7f617d16595",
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

        res = mistral.beta.observability.evaluations.runs.get_statistics(run_id="a38473a2-532a-4cb8-9320-a7f617d16595")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.evaluations.runs.get_statistics(run_id="a38473a2-532a-4cb8-9320-a7f617d16595")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/evaluation-runs_v2/{run_id}/statistics \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/observability/evaluation-runs_v2/{run_id}/statistics \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "run_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "statistics": [\
        {}\
      ]
    }

    {
      "run_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "statistics": [\
        {}\
      ]
    }

_Compute statistics for a specific evaluation run with optional filters_

**POST** /v1/observability/evaluation-runs\_v2/{run\_id}/statistics/compute

---

Compute statistics for a specific evaluation run with optional filters

### Parameters

application/json

##### run\_id

\*string

### Request Body

application/json

[EvaluationRunRecordFilterInput](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/runs#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_evaluationrunrecordfilterinput)
|null

#### EvaluationRunRecordFilterInput

{object}

200

Successful Response

##### goal\_results

[map](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/runs#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_goal_results_goalresult)
<[GoalResult](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/runs#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_goal_results_goalresult)
\>

##### passed

boolean|null

##### run\_id

\*string

##### statistics

\*map<[NumericStatistics](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/runs#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_numericstatistics)
|[CategoricalStatistics](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/runs#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_categoricalstatistics)
|[UnsupportedStatistics](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/runs#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_unsupportedstatistics)
\>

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
      const result = await mistral.beta.observability.evaluations.runs.computeStatistics({
        runId: "c5e1142f-de29-45b2-b29c-fe37e6509c8a",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.observability.evaluations.runs.computeStatistics({
        runId: "c5e1142f-de29-45b2-b29c-fe37e6509c8a",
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

        res = mistral.beta.observability.evaluations.runs.compute_statistics(run_id="c5e1142f-de29-45b2-b29c-fe37e6509c8a")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.evaluations.runs.compute_statistics(run_id="c5e1142f-de29-45b2-b29c-fe37e6509c8a")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/evaluation-runs_v2/{run_id}/statistics/compute \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d 'null'

    curl https://api.mistral.ai/v1/observability/evaluation-runs_v2/{run_id}/statistics/compute \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d 'null'

200

    {
      "run_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "statistics": [\
        {}\
      ]
    }

    {
      "run_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "statistics": [\
        {}\
      ]
    }
