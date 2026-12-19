# Beta Observability Evaluations Scorers Endpoints

(beta) Observability - Evaluations - Scorers API.

### Examples

Real world code examples

_List scorers_

**GET** /v1/observability/scorers

---

List scorers

### Parameters

application/json

##### created\_by\_me

boolean

Only return scorers created by the current user

##### ootb

boolean

Only return out-of-the-box scorers

##### q

string|null

Case-insensitive filter on scorer slug, name, or description

##### page\_size

integer

##### page

integer

200

Successful Response

##### scorers

\*[PaginatedResultScorerSummary](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/scorers#operation-list_scorers_v1_observability_scorers_get_responses_200_application-json_scorers_paginatedresultscorersummary)

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/observability/scorers \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/observability/scorers \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "scorers": {
        "count": 87
      }
    }

    {
      "scorers": {
        "count": 87
      }
    }

_Create a scorer_

**POST** /v1/observability/scorers

---

Create a scorer

### Request Body

application/json

##### config

\*[LlmJudgeConfig](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/scorers#operation-create_scorer_v1_observability_scorers_post_request_config_llmjudgeconfig)

##### description

string|null

##### kind

\*"llm\_judge"

##### name

\*string

201

Successful Response

##### created\_at

\*date-time

##### description

\*string|null

##### kind

\*"llm\_judge"

##### latest\_version

\*[ScorerVersion](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/scorers#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_latest_version_scorerversion)

##### name

\*string

##### slug

\*string

##### updated\_at

\*date-time

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/observability/scorers \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "config": {
        "model": "mistral-small-latest",
        "output_spec": {},
        "prompt_template": "consequat do"
      },
      "kind": "llm_judge",
      "name": "My resource"
    }'

    curl https://api.mistral.ai/v1/observability/scorers \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "config": {
        "model": "mistral-small-latest",
        "output_spec": {},
        "prompt_template": "consequat do"
      },
      "kind": "llm_judge",
      "name": "My resource"
    }'

201

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "description": null,
      "kind": "llm_judge",
      "latest_version": {
        "config": {
          "model": "mistral-small-latest",
          "output_spec": {},
          "prompt_template": "consequat do"
        },
        "created_at": "2025-12-17T10:25:07.818693Z",
        "creator_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
        "variables": [\
          "occaecat dolor sit"\
        ],
        "version": 87
      },
      "name": "My resource",
      "slug": "aute aliqua aute commodo",
      "updated_at": "2025-12-17T10:41:03.469341Z"
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "description": null,
      "kind": "llm_judge",
      "latest_version": {
        "config": {
          "model": "mistral-small-latest",
          "output_spec": {},
          "prompt_template": "consequat do"
        },
        "created_at": "2025-12-17T10:25:07.818693Z",
        "creator_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
        "variables": [\
          "occaecat dolor sit"\
        ],
        "version": 87
      },
      "name": "My resource",
      "slug": "aute aliqua aute commodo",
      "updated_at": "2025-12-17T10:41:03.469341Z"
    }

_Get a scorer by slug_

**GET** /v1/observability/scorers/{scorer\_slug}

---

Get a scorer by slug

### Parameters

application/json

##### scorer\_slug

\*string

200

Successful Response

##### created\_at

\*date-time

##### description

\*string|null

##### kind

\*"llm\_judge"

##### latest\_version

\*[ScorerVersion](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/scorers#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_latest_version_scorerversion)

##### name

\*string

##### slug

\*string

##### updated\_at

\*date-time

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/observability/scorers/{scorer_slug} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/observability/scorers/{scorer_slug} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "description": null,
      "kind": "llm_judge",
      "latest_version": {
        "config": {
          "model": "mistral-small-latest",
          "output_spec": {},
          "prompt_template": "consequat do"
        },
        "created_at": "2025-12-17T10:25:07.818693Z",
        "creator_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
        "variables": [\
          "occaecat dolor sit"\
        ],
        "version": 87
      },
      "name": "My resource",
      "slug": "aute aliqua aute commodo",
      "updated_at": "2025-12-17T10:41:03.469341Z"
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "description": null,
      "kind": "llm_judge",
      "latest_version": {
        "config": {
          "model": "mistral-small-latest",
          "output_spec": {},
          "prompt_template": "consequat do"
        },
        "created_at": "2025-12-17T10:25:07.818693Z",
        "creator_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
        "variables": [\
          "occaecat dolor sit"\
        ],
        "version": 87
      },
      "name": "My resource",
      "slug": "aute aliqua aute commodo",
      "updated_at": "2025-12-17T10:41:03.469341Z"
    }

_Edit a scorer_

**PATCH** /v1/observability/scorers/{scorer\_slug}

---

Edit a scorer

### Parameters

application/json

##### scorer\_slug

\*string

### Request Body

application/json

##### config

[LlmJudgeConfig](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/scorers#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_request_config_llmjudgeconfig)

##### description

string|null

##### name

string|null

200

Successful Response

##### created\_at

\*date-time

##### description

\*string|null

##### kind

\*"llm\_judge"

##### latest\_version

\*[ScorerVersion](https://docs.mistral.ai/api/endpoint/beta/observability/evaluations/scorers#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_latest_version_scorerversion)

##### name

\*string

##### slug

\*string

##### updated\_at

\*date-time

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/observability/scorers/{scorer_slug} \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

    curl https://api.mistral.ai/v1/observability/scorers/{scorer_slug} \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

200

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "description": null,
      "kind": "llm_judge",
      "latest_version": {
        "config": {
          "model": "mistral-small-latest",
          "output_spec": {},
          "prompt_template": "consequat do"
        },
        "created_at": "2025-12-17T10:25:07.818693Z",
        "creator_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
        "variables": [\
          "occaecat dolor sit"\
        ],
        "version": 87
      },
      "name": "My resource",
      "slug": "aute aliqua aute commodo",
      "updated_at": "2025-12-17T10:41:03.469341Z"
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "description": null,
      "kind": "llm_judge",
      "latest_version": {
        "config": {
          "model": "mistral-small-latest",
          "output_spec": {},
          "prompt_template": "consequat do"
        },
        "created_at": "2025-12-17T10:25:07.818693Z",
        "creator_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
        "variables": [\
          "occaecat dolor sit"\
        ],
        "version": 87
      },
      "name": "My resource",
      "slug": "aute aliqua aute commodo",
      "updated_at": "2025-12-17T10:41:03.469341Z"
    }
