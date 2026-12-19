# Beta Prompts Endpoints

(beta) Prompts API.

### Examples

Real world code examples

_ListPrompts_

**GET** /v2/prompts

---

ListPrompts

### Parameters

application/json

##### pageSize

int32

##### pageToken

string

##### alias

string

##### fields

array<string\>

##### sort.field

"list\_sort\_field\_unspecified"|"list\_sort\_field\_created\_at"|"list\_sort\_field\_last\_modified\_at"|"list\_sort\_field\_name"|"list\_sort\_field\_title"

Defaults to created\_at when omitted.

##### sort.direction

"list\_sort\_direction\_unspecified"|"list\_sort\_direction\_asc"|"list\_sort\_direction\_desc"

Defaults to descending for timestamp fields and ascending for text fields.

##### sort\_by

string

REST-friendly alias for sort.field. Supported values: created\_at, last\_modified\_at, name, title.

##### sort\_direction

string

REST-friendly alias for sort.direction. Supported values: asc, desc.

200

Success

##### data

[array](https://docs.mistral.ai/api/endpoint/beta/prompts#operation-prompts_list_responses_200_application-json_data_prompt)
<[Prompt](https://docs.mistral.ai/api/endpoint/beta/prompts#operation-prompts_list_responses_200_application-json_data_prompt)
\>

##### nextPageToken

string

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
      const result = await mistral.beta.prompts.list();

      for await (const page of result) {
        console.log(page);
      }
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.prompts.list();

      for await (const page of result) {
        console.log(page);
      }
    }

    run();

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.prompts.list()

        while res is not None:
            # Handle items

            res = res.next()

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.prompts.list()

        while res is not None:
            # Handle items

            res = res.next()

    curl https://api.mistral.ai/v2/prompts \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v2/prompts \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "data": [\
        {\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "name": "support-answer-style",\
          "definition": {\
            "content": "Write a concise support answer for {{customer_name}} about {{issue}}.",\
            "variables": [\
              {\
                "name": "customer_name"\
              },\
              {\
                "name": "issue"\
              }\
            ]\
          },\
          "version": 1,\
          "notes": "Initial prompt version.",\
          "aliases": [\
            "production"\
          ],\
          "sharingScope": "workspace",\
          "createdAt": "2025-01-15T09:30:00Z",\
          "updatedAt": "2025-01-15T10:00:00Z",\
          "latestVersion": 1,\
          "title": "Support answer style",\
          "description": "Prompt used by the support assistant."\
        }\
      ],
      "nextPageToken": "eyJwYWdlIjoyfQ=="
    }

    {
      "data": [\
        {\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "name": "support-answer-style",\
          "definition": {\
            "content": "Write a concise support answer for {{customer_name}} about {{issue}}.",\
            "variables": [\
              {\
                "name": "customer_name"\
              },\
              {\
                "name": "issue"\
              }\
            ]\
          },\
          "version": 1,\
          "notes": "Initial prompt version.",\
          "aliases": [\
            "production"\
          ],\
          "sharingScope": "workspace",\
          "createdAt": "2025-01-15T09:30:00Z",\
          "updatedAt": "2025-01-15T10:00:00Z",\
          "latestVersion": 1,\
          "title": "Support answer style",\
          "description": "Prompt used by the support assistant."\
        }\
      ],
      "nextPageToken": "eyJwYWdlIjoyfQ=="
    }

_CreatePrompt_

**POST** /v2/prompts

---

CreatePrompt

### Request Body

application/json

##### aliases

array<string\>

Aliases pointing to this version.

##### definition

\*[PromptDefinition](https://docs.mistral.ai/api/endpoint/beta/prompts#operation-prompts_create_request_definition_promptdefinition)

Versioned prompt content.

##### description

string|null

Display description.

##### name

\*string

Stable object name.

##### notes

string|null

Notes for this version.

##### sharingScope

"sharing\_scope\_unspecified"|"private"|"workspace"

##### title

string|null

Display title.

##### workspaceRelation

"share\_relation\_unspecified"|"reader"|"writer"

Relation a subject holds on a shared registry object.

200

Success

##### aliases

array<string\>

Aliases pointing to this version.

##### createdAt

date-time

RFC 3339 timestamp.

##### createdBy

string

##### definition

[PromptDefinition](https://docs.mistral.ai/api/endpoint/beta/prompts#operation-prompts_create_responses_200_application-json_definition_promptdefinition)

Versioned prompt content.

##### description

string

Display description.

##### id

string

##### latestVersion

int32

Latest version number.

##### name

string

Stable object name.

##### notes

string

Notes for this version.

##### sharingScope

"sharing\_scope\_unspecified"|"private"|"workspace"

##### title

string

Display title.

##### updatedAt

date-time

RFC 3339 timestamp.

##### version

int32

##### versionCreatedAt

date-time

RFC 3339 timestamp.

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
      const result = await mistral.beta.prompts.create({
        name: "<value>",
        definition: {
          content: "<value>",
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
      const result = await mistral.beta.prompts.create({
        name: "<value>",
        definition: {
          content: "<value>",
        },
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

        res = mistral.beta.prompts.create(name="<value>", definition={
            "content": "<value>",
        })

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.prompts.create(name="<value>", definition={
            "content": "<value>",
        })

        # Handle response
        print(res)

    curl https://api.mistral.ai/v2/prompts \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "definition": {
        "content": "Example content."
      },
      "name": "My resource"
    }'

    curl https://api.mistral.ai/v2/prompts \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "definition": {
        "content": "Example content."
      },
      "name": "My resource"
    }'

200

    {
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "support-answer-style",
      "definition": {
        "content": "Write a concise support answer for {{customer_name}} about {{issue}}.",
        "variables": [\
          {\
            "name": "customer_name"\
          },\
          {\
            "name": "issue"\
          }\
        ]
      },
      "version": 1,
      "notes": "Initial prompt version.",
      "aliases": [\
        "production"\
      ],
      "sharingScope": "workspace",
      "createdAt": "2025-01-15T09:30:00Z",
      "updatedAt": "2025-01-15T10:00:00Z",
      "latestVersion": 1,
      "title": "Support answer style",
      "description": "Prompt used by the support assistant."
    }

    {
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "support-answer-style",
      "definition": {
        "content": "Write a concise support answer for {{customer_name}} about {{issue}}.",
        "variables": [\
          {\
            "name": "customer_name"\
          },\
          {\
            "name": "issue"\
          }\
        ]
      },
      "version": 1,
      "notes": "Initial prompt version.",
      "aliases": [\
        "production"\
      ],
      "sharingScope": "workspace",
      "createdAt": "2025-01-15T09:30:00Z",
      "updatedAt": "2025-01-15T10:00:00Z",
      "latestVersion": 1,
      "title": "Support answer style",
      "description": "Prompt used by the support assistant."
    }

_GetPrompt_

**GET** /v2/prompts/{prompt\_id}

---

GetPrompt

### Parameters

application/json

##### prompt\_id

\*string

##### version

int32

##### alias

string

##### fields

array<string\>

200

Success

##### aliases

array<string\>

Aliases pointing to this version.

##### createdAt

date-time

RFC 3339 timestamp.

##### createdBy

string

##### definition

[PromptDefinition](https://docs.mistral.ai/api/endpoint/beta/prompts#operation-prompts_get_responses_200_application-json_definition_promptdefinition)

Versioned prompt content.

##### description

string

Display description.

##### id

string

##### latestVersion

int32

Latest version number.

##### name

string

Stable object name.

##### notes

string

Notes for this version.

##### sharingScope

"sharing\_scope\_unspecified"|"private"|"workspace"

##### title

string

Display title.

##### updatedAt

date-time

RFC 3339 timestamp.

##### version

int32

##### versionCreatedAt

date-time

RFC 3339 timestamp.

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
      const result = await mistral.beta.prompts.get({
        promptId: "<id>",
        version: 1,
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.prompts.get({
        promptId: "<id>",
        version: 1,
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

        res = mistral.beta.prompts.get(prompt_id="<id>", version=1)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.prompts.get(prompt_id="<id>", version=1)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v2/prompts/{prompt_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v2/prompts/{prompt_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "support-answer-style",
      "definition": {
        "content": "Write a concise support answer for {{customer_name}} about {{issue}}.",
        "variables": [\
          {\
            "name": "customer_name"\
          },\
          {\
            "name": "issue"\
          }\
        ]
      },
      "version": 1,
      "notes": "Initial prompt version.",
      "aliases": [\
        "production"\
      ],
      "sharingScope": "workspace",
      "createdAt": "2025-01-15T09:30:00Z",
      "updatedAt": "2025-01-15T10:00:00Z",
      "latestVersion": 1,
      "title": "Support answer style",
      "description": "Prompt used by the support assistant."
    }

    {
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "support-answer-style",
      "definition": {
        "content": "Write a concise support answer for {{customer_name}} about {{issue}}.",
        "variables": [\
          {\
            "name": "customer_name"\
          },\
          {\
            "name": "issue"\
          }\
        ]
      },
      "version": 1,
      "notes": "Initial prompt version.",
      "aliases": [\
        "production"\
      ],
      "sharingScope": "workspace",
      "createdAt": "2025-01-15T09:30:00Z",
      "updatedAt": "2025-01-15T10:00:00Z",
      "latestVersion": 1,
      "title": "Support answer style",
      "description": "Prompt used by the support assistant."
    }

_DeletePrompt_

**DELETE** /v2/prompts/{prompt\_id}

---

DeletePrompt

### Parameters

application/json

##### prompt\_id

\*string

200

Success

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
      const result = await mistral.beta.prompts.delete({
        promptId: "<id>",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.prompts.delete({
        promptId: "<id>",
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

        res = mistral.beta.prompts.delete(prompt_id="<id>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.prompts.delete(prompt_id="<id>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v2/prompts/{prompt_id} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v2/prompts/{prompt_id} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

200

    {}

    {}

_UpdatePrompt_

**PATCH** /v2/prompts/{prompt\_id}

---

UpdatePrompt

### Parameters

application/json

##### prompt\_id

\*string

### Request Body

application/json

##### description

string|null

Display description.

##### sharingScope

"sharing\_scope\_unspecified"|"private"|"workspace"

##### title

string|null

Display title.

##### workspaceRelation

"share\_relation\_unspecified"|"reader"|"writer"

Relation a subject holds on a shared registry object.

200

Success

##### aliases

array<string\>

Aliases pointing to this version.

##### createdAt

date-time

RFC 3339 timestamp.

##### createdBy

string

##### definition

[PromptDefinition](https://docs.mistral.ai/api/endpoint/beta/prompts#operation-prompts_update_responses_200_application-json_definition_promptdefinition)

Versioned prompt content.

##### description

string

Display description.

##### id

string

##### latestVersion

int32

Latest version number.

##### name

string

Stable object name.

##### notes

string

Notes for this version.

##### sharingScope

"sharing\_scope\_unspecified"|"private"|"workspace"

##### title

string

Display title.

##### updatedAt

date-time

RFC 3339 timestamp.

##### version

int32

##### versionCreatedAt

date-time

RFC 3339 timestamp.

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
      const result = await mistral.beta.prompts.updateMetadata("<id>", {});

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.prompts.updateMetadata("<id>", {});

      console.log(result);
    }

    run();

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.prompts.update_metadata(prompt_id="<id>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.prompts.update_metadata(prompt_id="<id>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v2/prompts/{prompt_id} \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

    curl https://api.mistral.ai/v2/prompts/{prompt_id} \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

200

    {
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "support-answer-style",
      "definition": {
        "content": "Write a concise support answer for {{customer_name}} about {{issue}}.",
        "variables": [\
          {\
            "name": "customer_name"\
          },\
          {\
            "name": "issue"\
          }\
        ]
      },
      "version": 1,
      "notes": "Initial prompt version.",
      "aliases": [\
        "production"\
      ],
      "sharingScope": "workspace",
      "createdAt": "2025-01-15T09:30:00Z",
      "updatedAt": "2025-01-15T10:00:00Z",
      "latestVersion": 1,
      "title": "Support answer style",
      "description": "Prompt used by the support assistant."
    }

    {
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "support-answer-style",
      "definition": {
        "content": "Write a concise support answer for {{customer_name}} about {{issue}}.",
        "variables": [\
          {\
            "name": "customer_name"\
          },\
          {\
            "name": "issue"\
          }\
        ]
      },
      "version": 1,
      "notes": "Initial prompt version.",
      "aliases": [\
        "production"\
      ],
      "sharingScope": "workspace",
      "createdAt": "2025-01-15T09:30:00Z",
      "updatedAt": "2025-01-15T10:00:00Z",
      "latestVersion": 1,
      "title": "Support answer style",
      "description": "Prompt used by the support assistant."
    }

_ListPromptVersions_

**GET** /v2/prompts/{prompt\_id}/versions

---

ListPromptVersions

### Parameters

application/json

##### prompt\_id

\*string

200

Success

##### data

[array](https://docs.mistral.ai/api/endpoint/beta/prompts#operation-prompts_list_versions_responses_200_application-json_data_promptversion)
<[PromptVersion](https://docs.mistral.ai/api/endpoint/beta/prompts#operation-prompts_list_versions_responses_200_application-json_data_promptversion)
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
      const result = await mistral.beta.prompts.listVersions({
        promptId: "<id>",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.prompts.listVersions({
        promptId: "<id>",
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

        res = mistral.beta.prompts.list_versions(prompt_id="<id>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.prompts.list_versions(prompt_id="<id>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v2/prompts/{prompt_id}/versions \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v2/prompts/{prompt_id}/versions \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "data": [\
        {\
          "version": 1,\
          "definition": {\
            "content": "Write a concise support answer for {{customer_name}} about {{issue}}.",\
            "variables": [\
              {\
                "name": "customer_name"\
              },\
              {\
                "name": "issue"\
              }\
            ]\
          },\
          "notes": "Initial prompt version.",\
          "aliases": [\
            "production"\
          ],\
          "createdAt": "2025-01-15T09:30:00Z"\
        }\
      ]
    }

    {
      "data": [\
        {\
          "version": 1,\
          "definition": {\
            "content": "Write a concise support answer for {{customer_name}} about {{issue}}.",\
            "variables": [\
              {\
                "name": "customer_name"\
              },\
              {\
                "name": "issue"\
              }\
            ]\
          },\
          "notes": "Initial prompt version.",\
          "aliases": [\
            "production"\
          ],\
          "createdAt": "2025-01-15T09:30:00Z"\
        }\
      ]
    }

_CreatePromptVersion_

**POST** /v2/prompts/{prompt\_id}/versions

---

CreatePromptVersion

### Parameters

application/json

##### prompt\_id

\*string

### Request Body

application/json

##### aliases

array<string\>

Aliases pointing to this version.

##### definition

\*[PromptDefinition](https://docs.mistral.ai/api/endpoint/beta/prompts#operation-prompts_create_version_request_definition_promptdefinition)

Versioned prompt content.

##### notes

string|null

Notes for this version.

200

Success

##### deduplicated

boolean

##### version

int32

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
      const result = await mistral.beta.prompts.createVersion("<id>", {
        definition: {
          content: "<value>",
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
      const result = await mistral.beta.prompts.createVersion("<id>", {
        definition: {
          content: "<value>",
        },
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

        res = mistral.beta.prompts.create_version(prompt_id="<id>", definition={
            "content": "<value>",
        })

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.prompts.create_version(prompt_id="<id>", definition={
            "content": "<value>",
        })

        # Handle response
        print(res)

    curl https://api.mistral.ai/v2/prompts/{prompt_id}/versions \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "definition": {
        "content": "Example content."
      }
    }'

    curl https://api.mistral.ai/v2/prompts/{prompt_id}/versions \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "definition": {
        "content": "Example content."
      }
    }'

200

    {
      "version": 2,
      "deduplicated": false
    }

    {
      "version": 2,
      "deduplicated": false
    }

_GetPromptVersion_

**GET** /v2/prompts/{prompt\_id}/versions/{version}

---

GetPromptVersion

### Parameters

application/json

##### prompt\_id

\*string

##### version

\*int32

##### fields

array<string\>

200

Success

##### aliases

array<string\>

Aliases pointing to this version.

##### createdAt

date-time

RFC 3339 timestamp.

##### createdBy

string

##### definition

[PromptDefinition](https://docs.mistral.ai/api/endpoint/beta/prompts#operation-prompts_get_version_responses_200_application-json_definition_promptdefinition)

Versioned prompt content.

##### description

string

Display description.

##### id

string

##### latestVersion

int32

Latest version number.

##### name

string

Stable object name.

##### notes

string

Notes for this version.

##### sharingScope

"sharing\_scope\_unspecified"|"private"|"workspace"

##### title

string

Display title.

##### updatedAt

date-time

RFC 3339 timestamp.

##### version

int32

##### versionCreatedAt

date-time

RFC 3339 timestamp.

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
      const result = await mistral.beta.prompts.getVersion({
        promptId: "<id>",
        version: 1,
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.prompts.getVersion({
        promptId: "<id>",
        version: 1,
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

        res = mistral.beta.prompts.get_version(prompt_id="<id>", version=1)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.prompts.get_version(prompt_id="<id>", version=1)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v2/prompts/{prompt_id}/versions/{version} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v2/prompts/{prompt_id}/versions/{version} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "support-answer-style",
      "definition": {
        "content": "Write a concise support answer for {{customer_name}} about {{issue}}.",
        "variables": [\
          {\
            "name": "customer_name"\
          },\
          {\
            "name": "issue"\
          }\
        ]
      },
      "version": 1,
      "notes": "Initial prompt version.",
      "aliases": [\
        "production"\
      ],
      "sharingScope": "workspace",
      "createdAt": "2025-01-15T09:30:00Z",
      "updatedAt": "2025-01-15T10:00:00Z",
      "latestVersion": 1,
      "title": "Support answer style",
      "description": "Prompt used by the support assistant."
    }

    {
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "support-answer-style",
      "definition": {
        "content": "Write a concise support answer for {{customer_name}} about {{issue}}.",
        "variables": [\
          {\
            "name": "customer_name"\
          },\
          {\
            "name": "issue"\
          }\
        ]
      },
      "version": 1,
      "notes": "Initial prompt version.",
      "aliases": [\
        "production"\
      ],
      "sharingScope": "workspace",
      "createdAt": "2025-01-15T09:30:00Z",
      "updatedAt": "2025-01-15T10:00:00Z",
      "latestVersion": 1,
      "title": "Support answer style",
      "description": "Prompt used by the support assistant."
    }

_UpdatePromptVersionMetadata_

**PATCH** /v2/prompts/{prompt\_id}/versions/{version}

---

UpdatePromptVersionMetadata

### Parameters

application/json

##### prompt\_id

\*string

##### version

\*int32

### Request Body

application/json

##### aliases

[AliasList](https://docs.mistral.ai/api/endpoint/beta/prompts#operation-prompts_update_version_metadata_request_aliases_aliaslist)

Presence wrapper for a set of alias labels on update RPCs. As a message field it carries presence, so callers can distinguish "leave aliases unchanged" (field omitted) from "clear all aliases" (field set, empty `values`).

##### notes

string|null

Notes for this version.

200

Success

##### aliases

array<string\>

Aliases pointing to this version.

##### createdAt

date-time

RFC 3339 timestamp.

##### createdBy

string

##### definition

[PromptDefinition](https://docs.mistral.ai/api/endpoint/beta/prompts#operation-prompts_update_version_metadata_responses_200_application-json_definition_promptdefinition)

Versioned prompt content.

##### description

string

Display description.

##### id

string

##### latestVersion

int32

Latest version number.

##### name

string

Stable object name.

##### notes

string

Notes for this version.

##### sharingScope

"sharing\_scope\_unspecified"|"private"|"workspace"

##### title

string

Display title.

##### updatedAt

date-time

RFC 3339 timestamp.

##### version

int32

##### versionCreatedAt

date-time

RFC 3339 timestamp.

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
      const result = await mistral.beta.prompts.updateVersionMetadata("<id>", 1, {});

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.prompts.updateVersionMetadata("<id>", 1, {});

      console.log(result);
    }

    run();

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.prompts.update_version_metadata(prompt_id="<id>", version=1)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.prompts.update_version_metadata(prompt_id="<id>", version=1)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v2/prompts/{prompt_id}/versions/{version} \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

    curl https://api.mistral.ai/v2/prompts/{prompt_id}/versions/{version} \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

200

    {
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "support-answer-style",
      "definition": {
        "content": "Write a concise support answer for {{customer_name}} about {{issue}}.",
        "variables": [\
          {\
            "name": "customer_name"\
          },\
          {\
            "name": "issue"\
          }\
        ]
      },
      "version": 1,
      "notes": "Promote this version after support review.",
      "aliases": [\
        "production"\
      ],
      "sharingScope": "workspace",
      "createdAt": "2025-01-15T09:30:00Z",
      "updatedAt": "2025-01-15T10:00:00Z",
      "latestVersion": 1,
      "title": "Support answer style",
      "description": "Prompt used by the support assistant."
    }

    {
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "support-answer-style",
      "definition": {
        "content": "Write a concise support answer for {{customer_name}} about {{issue}}.",
        "variables": [\
          {\
            "name": "customer_name"\
          },\
          {\
            "name": "issue"\
          }\
        ]
      },
      "version": 1,
      "notes": "Promote this version after support review.",
      "aliases": [\
        "production"\
      ],
      "sharingScope": "workspace",
      "createdAt": "2025-01-15T09:30:00Z",
      "updatedAt": "2025-01-15T10:00:00Z",
      "latestVersion": 1,
      "title": "Support answer style",
      "description": "Prompt used by the support assistant."
    }
