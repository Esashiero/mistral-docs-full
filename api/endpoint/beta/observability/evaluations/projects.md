# Beta Observability Evaluations Projects Endpoints

(beta) Observability - Evaluations - Projects API.

### Examples

Real world code examples

_List projects_

**GET** /v1/observability/projects

---

List projects

### Parameters

application/json

##### q

string|null

Case-insensitive filter on project name/slug.

##### page\_size

integer

##### page

integer

200

Successful Response

##### projects

\*[PaginatedResultProject](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/projects#operation-get_projects_v1_observability_projects_get_responses_200_application-json_projects_paginatedresultproject)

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
      const result = await mistral.beta.observability.evaluations.projects.list({});

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.observability.evaluations.projects.list({});

      console.log(result);
    }

    run();

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.evaluations.projects.list(page_size=50, page=1)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.evaluations.projects.list(page_size=50, page=1)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/projects \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/observability/projects \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "projects": {
        "count": 87
      }
    }

    {
      "projects": {
        "count": 87
      }
    }

_Get project by slug_

**GET** /v1/observability/projects/{project\_slug}

---

Get project by slug

### Parameters

application/json

##### project\_slug

\*string

200

Successful Response

##### created\_at

\*date-time

##### creator\_id

\*string

##### creator\_type

"api\_key"|"service\_account"|"user"

##### deleted\_at

\*date-time|null

##### description

\*string|null

##### evaluations

[array](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/projects#operation-get_project_v1_observability_projects_project_slug_get_responses_200_application-json_evaluations_projectevaluationsummary)
<[ProjectEvaluationSummary](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/projects#operation-get_project_v1_observability_projects_project_slug_get_responses_200_application-json_evaluations_projectevaluationsummary)
\>

##### id

\*string

##### is\_favorite

boolean

_Default Value:_ `false`

##### name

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
      const result = await mistral.beta.observability.evaluations.projects.get({
        projectSlug: "<value>",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.observability.evaluations.projects.get({
        projectSlug: "<value>",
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

        res = mistral.beta.observability.evaluations.projects.get(project_slug="<value>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.evaluations.projects.get(project_slug="<value>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/projects/{project_slug} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/observability/projects/{project_slug} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "creator_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "deleted_at": null,
      "description": null,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "My resource",
      "slug": "occaecat dolor sit",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "creator_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "deleted_at": null,
      "description": null,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "My resource",
      "slug": "occaecat dolor sit",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }
