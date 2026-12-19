# Models Endpoints

Model Management API

### Examples

Real world code examples

_List Models_

**GET** /v1/models

---

List all models available to the user.

### Parameters

application/json

##### provider

string|null

##### model

string|null

200

Successful Response

##### data

array<[BaseModelCard](https://docs.mistral.ai/api/endpoint/models#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard)
|[FTModelCard](https://docs.mistral.ai/api/endpoint/models#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard)
\>

##### object

string

_Default Value:_ `"list"`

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
      const result = await mistral.models.list();

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.models.list();

      console.log(result);
    }

    run();

V2V1

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.models.list()

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.models.list()

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/models \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/models \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    [\
      {\
        "id": "<model_id>",\
        "capabilities": {\
          "completion_chat": true,\
          "completion_fim": false,\
          "function_calling": false,\
          "fine_tuning": false,\
          "vision": false,\
          "classification": false\
        },\
        "job": "<job_id>",\
        "root": "open-mistral-7b",\
        "object": "model",\
        "created": 1756746619,\
        "owned_by": "<owner_id>",\
        "max_context_length": 32768,\
        "aliases": [],\
        "TYPE": "fine-tuned",\
        "archived": false\
      }\
    ]

    [\
      {\
        "id": "<model_id>",\
        "capabilities": {\
          "completion_chat": true,\
          "completion_fim": false,\
          "function_calling": false,\
          "fine_tuning": false,\
          "vision": false,\
          "classification": false\
        },\
        "job": "<job_id>",\
        "root": "open-mistral-7b",\
        "object": "model",\
        "created": 1756746619,\
        "owned_by": "<owner_id>",\
        "max_context_length": 32768,\
        "aliases": [],\
        "TYPE": "fine-tuned",\
        "archived": false\
      }\
    ]

_Retrieve Model_

**GET** /v1/models/{model\_id}

---

Retrieve information about a model.

### Parameters

application/json

##### model\_id

\*string

The ID of the model to retrieve.

200

Response Type

[BaseModelCard](https://docs.mistral.ai/api/endpoint/models#operation-retrieve_model_v1_models_model_id_get_responses_basemodelcard)
|[FTModelCard](https://docs.mistral.ai/api/endpoint/models#operation-retrieve_model_v1_models_model_id_get_responses_ftmodelcard)

Successful Response

#### BaseModelCard

{object}

_Example:_

    payload

    payload

#### FTModelCard

{object}

_Example:_

    payload

    payload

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
      const result = await mistral.models.retrieve({
        modelId: "ft:open-mistral-7b:587a6b29:20240514:7e773925",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.models.retrieve({
        modelId: "ft:open-mistral-7b:587a6b29:20240514:7e773925",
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

        res = mistral.models.retrieve(model_id="ft:open-mistral-7b:587a6b29:20240514:7e773925")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.models.retrieve(model_id="ft:open-mistral-7b:587a6b29:20240514:7e773925")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/models/{model_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/models/{model_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "id": "<your_model_id>",
      "capabilities": {
        "completion_chat": true,
        "completion_fim": false,
        "function_calling": false,
        "fine_tuning": false,
        "vision": false,
        "classification": false
      },
      "job": "<job_id>",
      "root": "open-mistral-7b",
      "object": "model",
      "created": 1756746619,
      "owned_by": "<owner_id>",
      "max_context_length": 32768,
      "aliases": [],
      "TYPE": "fine-tuned",
      "archived": false
    }

    {
      "id": "<your_model_id>",
      "capabilities": {
        "completion_chat": true,
        "completion_fim": false,
        "function_calling": false,
        "fine_tuning": false,
        "vision": false,
        "classification": false
      },
      "job": "<job_id>",
      "root": "open-mistral-7b",
      "object": "model",
      "created": 1756746619,
      "owned_by": "<owner_id>",
      "max_context_length": 32768,
      "aliases": [],
      "TYPE": "fine-tuned",
      "archived": false
    }

_Delete Model_

**DELETE** /v1/models/{model\_id}

---

Delete a fine-tuned model.

### Parameters

application/json

##### model\_id

\*string

The ID of the model to delete.

200

Successful Response

##### deleted

boolean

_Default Value:_ `true`

The deletion status.

##### id

\*string

The ID of the deleted model.

##### object

string

_Default Value:_ `"model"`

The object type that was deleted.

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
      const result = await mistral.models.delete({
        modelId: "ft:open-mistral-7b:587a6b29:20240514:7e773925",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.models.delete({
        modelId: "ft:open-mistral-7b:587a6b29:20240514:7e773925",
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

        res = mistral.models.delete(model_id="ft:open-mistral-7b:587a6b29:20240514:7e773925")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.models.delete(model_id="ft:open-mistral-7b:587a6b29:20240514:7e773925")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/models/{model_id} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/models/{model_id} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

200

    {
      "id": "ft:open-mistral-7b:587a6b29:20240514:7e773925",
      "object": "model",
      "deleted": true
    }

    {
      "id": "ft:open-mistral-7b:587a6b29:20240514:7e773925",
      "object": "model",
      "deleted": true
    }

_Update Fine Tuned Model_

**PATCH** /v1/fine\_tuning/models/{model\_id}

---

Update a model name or description.

### Parameters

application/json

##### model\_id

\*string

The ID of the model to update.

### Request Body

application/json

##### description

string|null

##### name

string|null

200

Response Type

[CompletionFineTunedModel](https://docs.mistral.ai/api/endpoint/models#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_completionfinetunedmodel)
|[ClassifierFineTunedModel](https://docs.mistral.ai/api/endpoint/models#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_classifierfinetunedmodel)

OK

#### CompletionFineTunedModel

{object}

#### ClassifierFineTunedModel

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
      const result = await mistral.models.update({
        modelId: "ft:open-mistral-7b:587a6b29:20240514:7e773925",
        updateModelRequest: {},
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.models.update({
        modelId: "ft:open-mistral-7b:587a6b29:20240514:7e773925",
        updateModelRequest: {},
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

        res = mistral.models.update(model_id="ft:open-mistral-7b:587a6b29:20240514:7e773925")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.models.update(model_id="ft:open-mistral-7b:587a6b29:20240514:7e773925")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/fine_tuning/models/{model_id} \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

    curl https://api.mistral.ai/v1/fine_tuning/models/{model_id} \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

200

    {
      "archived": "false",
      "capabilities": {},
      "created": "1735689600",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "owned_by": "9c0ab39f-0cd0-46cd-bd30-8bf2d50be5ce",
      "root": "mistral-small-latest",
      "root_version": "v1",
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

    {
      "archived": "false",
      "capabilities": {},
      "created": "1735689600",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "owned_by": "9c0ab39f-0cd0-46cd-bd30-8bf2d50be5ce",
      "root": "mistral-small-latest",
      "root_version": "v1",
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

_Archive Fine Tuned Model_

**POST** /v1/fine\_tuning/models/{model\_id}/archive

---

Archive a fine-tuned model.

### Parameters

application/json

##### model\_id

\*string

The ID of the model to archive.

200

OK

##### archived

boolean

_Default Value:_ `true`

##### id

\*string

##### object

string

_Default Value:_ `"model"`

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
      const result = await mistral.models.archive({
        modelId: "ft:open-mistral-7b:587a6b29:20240514:7e773925",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.models.archive({
        modelId: "ft:open-mistral-7b:587a6b29:20240514:7e773925",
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

        res = mistral.models.archive(model_id="ft:open-mistral-7b:587a6b29:20240514:7e773925")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.models.archive(model_id="ft:open-mistral-7b:587a6b29:20240514:7e773925")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/fine_tuning/models/{model_id}/archive \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/fine_tuning/models/{model_id}/archive \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

200

    {
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

    {
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

_Unarchive Fine Tuned Model_

**DELETE** /v1/fine\_tuning/models/{model\_id}/archive

---

Un-archive a fine-tuned model.

### Parameters

application/json

##### model\_id

\*string

The ID of the model to unarchive.

200

OK

##### archived

boolean

_Default Value:_ `false`

##### id

\*string

##### object

string

_Default Value:_ `"model"`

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
      const result = await mistral.models.unarchive({
        modelId: "ft:open-mistral-7b:587a6b29:20240514:7e773925",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.models.unarchive({
        modelId: "ft:open-mistral-7b:587a6b29:20240514:7e773925",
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

        res = mistral.models.unarchive(model_id="ft:open-mistral-7b:587a6b29:20240514:7e773925")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.models.unarchive(model_id="ft:open-mistral-7b:587a6b29:20240514:7e773925")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/fine_tuning/models/{model_id}/archive \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/fine_tuning/models/{model_id}/archive \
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
