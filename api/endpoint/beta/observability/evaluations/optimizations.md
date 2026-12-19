# Beta Observability Evaluations Optimizations Endpoints

(beta) Observability - Evaluations - Optimizations API.

### Examples

Real world code examples

_List optimizations with optional filters_

**GET** /v1/observability/optimizations

---

List optimizations with optional filters

### Parameters

application/json

##### project

string|null

Filter by project slug

##### evaluation

string|null

Filter by evaluation slug

##### status

string|null

Filter by lifecycle status

##### algorithm

string|null

Filter by algorithm

##### tags

array<string\>|null

Filter by tags

##### page\_size

integer

##### page

integer

200

Successful Response

##### optimizations

\*[PaginatedResultOptimization](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/optimizations#operation-list_optimizations_v1_observability_optimizations_get_responses_200_application-json_optimizations_paginatedresultoptimization)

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
      const result = await mistral.beta.observability.evaluations.optimizations.list({});

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.observability.evaluations.optimizations.list({});

      console.log(result);
    }

    run();

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.evaluations.optimizations.list(page_size=50, page=1)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.evaluations.optimizations.list(page_size=50, page=1)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/optimizations \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/observability/optimizations \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "optimizations": {
        "count": 87
      }
    }

    {
      "optimizations": {
        "count": 87
      }
    }

_Get an optimization by id (with its anchored evaluation + project)_

**GET** /v1/observability/optimizations/{optimization\_id}

---

Get an optimization by id (with its anchored evaluation + project)

### Parameters

application/json

##### optimization\_id

\*string

200

Successful Response

##### algorithm

\*string

##### created\_at

\*date-time

##### creator\_id

\*string

##### creator\_type

"api\_key"|"service\_account"|"user"

##### deleted\_at

\*date-time|null

##### description

string|null

##### evaluation

[OptimizationReference](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/optimizations#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses_200_application-json_evaluation_optimizationreference)
|null

##### evaluation\_id

string|null

##### id

\*string

##### name

\*string

##### objective\_spec

map<any\>|null

##### outcome

map<any\>|null

##### project

[OptimizationReference](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/optimizations#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses_200_application-json_project_optimizationreference)
|null

##### project\_id

\*string

##### source

\*string

##### status

\*string

##### steer

string|null

##### tags

array<string\>

##### updated\_at

\*date-time

##### workflow\_execution\_id

string|null

##### workflow\_run\_id

string|null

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
      const result = await mistral.beta.observability.evaluations.optimizations.get({
        optimizationId: "fd7cc96b-0c32-4b79-b7e4-63786d9dcfea",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.observability.evaluations.optimizations.get({
        optimizationId: "fd7cc96b-0c32-4b79-b7e4-63786d9dcfea",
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

        res = mistral.beta.observability.evaluations.optimizations.get(optimization_id="fd7cc96b-0c32-4b79-b7e4-63786d9dcfea")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.evaluations.optimizations.get(optimization_id="fd7cc96b-0c32-4b79-b7e4-63786d9dcfea")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/optimizations/{optimization_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/observability/optimizations/{optimization_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "algorithm": "ipsum eiusmod",
      "created_at": "2025-12-17T10:25:07.818693Z",
      "creator_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "deleted_at": null,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "My resource",
      "project_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "source": "upload",
      "status": "irure",
      "updated_at": "2025-12-17T10:41:03.469341Z"
    }

    {
      "algorithm": "ipsum eiusmod",
      "created_at": "2025-12-17T10:25:07.818693Z",
      "creator_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "deleted_at": null,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "My resource",
      "project_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "source": "upload",
      "status": "irure",
      "updated_at": "2025-12-17T10:41:03.469341Z"
    }

_List an optimization's trials with their observation runs (paginated)_

**GET** /v1/observability/optimizations/{optimization\_id}/trials

---

List an optimization's trials with their observation runs (paginated)

### Parameters

application/json

##### optimization\_id

\*string

##### page\_size

integer

##### page

integer

200

Successful Response

##### trials

\*[PaginatedResultOptimizationTrialWithObservations](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/optimizations#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations)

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
      const result = await mistral.beta.observability.evaluations.optimizations.listTrials({
        optimizationId: "54622d5d-6e77-4a86-9908-87b1f8f16424",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.observability.evaluations.optimizations.listTrials({
        optimizationId: "54622d5d-6e77-4a86-9908-87b1f8f16424",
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

        res = mistral.beta.observability.evaluations.optimizations.list_trials(optimization_id="54622d5d-6e77-4a86-9908-87b1f8f16424", page_size=50, page=1)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.evaluations.optimizations.list_trials(optimization_id="54622d5d-6e77-4a86-9908-87b1f8f16424", page_size=50, page=1)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/optimizations/{optimization_id}/trials \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/observability/optimizations/{optimization_id}/trials \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "trials": {
        "count": 87
      }
    }

    {
      "trials": {
        "count": 87
      }
    }
