# Beta Skills Endpoints

(beta) Skills API.

### Examples

Real world code examples

_ListSkills_

**GET** /v2/skills

---

ListSkills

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

[array](https://docs.mistral.ai/api/endpoint/beta/skills#operation-skills_list_responses_200_application-json_data_skill)
<[Skill](https://docs.mistral.ai/api/endpoint/beta/skills#operation-skills_list_responses_200_application-json_data_skill)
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
      const result = await mistral.beta.skills.list();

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
      const result = await mistral.beta.skills.list();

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

        res = mistral.beta.skills.list()

        while res is not None:
            # Handle items

            res = res.next()

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.skills.list()

        while res is not None:
            # Handle items

            res = res.next()

    curl https://api.mistral.ai/v2/skills \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v2/skills \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "data": [\
        {\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "name": "ticket-triage",\
          "definition": {\
            "description": "Triage a customer support ticket and suggest the next action.",\
            "body": "Use this skill when a support ticket needs triage.\nReturn the issue category, urgency, and the next best action.\n",\
            "assets": {\
              "policy.md": {\
                "textContent": "Use the enterprise support policy before escalating.",\
                "isExecutable": false\
              }\
            }\
          },\
          "version": 1,\
          "notes": "Initial skill version.",\
          "aliases": [\
            "production"\
          ],\
          "sharingScope": "workspace",\
          "createdAt": "2025-01-15T09:30:00Z",\
          "updatedAt": "2025-01-15T10:00:00Z",\
          "latestVersion": 1\
        }\
      ],
      "nextPageToken": "eyJwYWdlIjoyfQ=="
    }

    {
      "data": [\
        {\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "name": "ticket-triage",\
          "definition": {\
            "description": "Triage a customer support ticket and suggest the next action.",\
            "body": "Use this skill when a support ticket needs triage.\nReturn the issue category, urgency, and the next best action.\n",\
            "assets": {\
              "policy.md": {\
                "textContent": "Use the enterprise support policy before escalating.",\
                "isExecutable": false\
              }\
            }\
          },\
          "version": 1,\
          "notes": "Initial skill version.",\
          "aliases": [\
            "production"\
          ],\
          "sharingScope": "workspace",\
          "createdAt": "2025-01-15T09:30:00Z",\
          "updatedAt": "2025-01-15T10:00:00Z",\
          "latestVersion": 1\
        }\
      ],
      "nextPageToken": "eyJwYWdlIjoyfQ=="
    }

_CreateSkill_

**POST** /v2/skills

---

CreateSkill

### Request Body

application/json

##### aliases

array<string\>

Aliases pointing to this version.

##### definition

\*[SkillDefinition](https://docs.mistral.ai/api/endpoint/beta/skills#operation-skills_create_request_definition_skilldefinition)

Versioned skill content.

##### name

\*string

Stable object name.

##### notes

string|null

Notes for this version.

##### sharingScope

"sharing\_scope\_unspecified"|"private"|"workspace"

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

##### definition

[SkillDefinition](https://docs.mistral.ai/api/endpoint/beta/skills#operation-skills_create_responses_200_application-json_definition_skilldefinition)

Versioned skill content.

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

##### updatedAt

date-time

RFC 3339 timestamp.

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
      const result = await mistral.beta.skills.create({
        name: "<value>",
        definition: {},
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.skills.create({
        name: "<value>",
        definition: {},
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

        res = mistral.beta.skills.create(name="<value>", definition={})

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.skills.create(name="<value>", definition={})

        # Handle response
        print(res)

    curl https://api.mistral.ai/v2/skills \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "definition": {},
      "name": "My resource"
    }'

    curl https://api.mistral.ai/v2/skills \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "definition": {},
      "name": "My resource"
    }'

200

    {
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "ticket-triage",
      "definition": {
        "description": "Triage a customer support ticket and suggest the next action.",
        "body": "Use this skill when a support ticket needs triage.\nReturn the issue category, urgency, and the next best action.\n",
        "assets": {
          "policy.md": {
            "textContent": "Use the enterprise support policy before escalating.",
            "isExecutable": false
          }
        }
      },
      "version": 1,
      "notes": "Initial skill version.",
      "aliases": [\
        "production"\
      ],
      "sharingScope": "workspace",
      "createdAt": "2025-01-15T09:30:00Z",
      "updatedAt": "2025-01-15T10:00:00Z",
      "latestVersion": 1
    }

    {
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "ticket-triage",
      "definition": {
        "description": "Triage a customer support ticket and suggest the next action.",
        "body": "Use this skill when a support ticket needs triage.\nReturn the issue category, urgency, and the next best action.\n",
        "assets": {
          "policy.md": {
            "textContent": "Use the enterprise support policy before escalating.",
            "isExecutable": false
          }
        }
      },
      "version": 1,
      "notes": "Initial skill version.",
      "aliases": [\
        "production"\
      ],
      "sharingScope": "workspace",
      "createdAt": "2025-01-15T09:30:00Z",
      "updatedAt": "2025-01-15T10:00:00Z",
      "latestVersion": 1
    }

_GetSkill_

**GET** /v2/skills/{skill\_id}

---

GetSkill

### Parameters

application/json

##### skill\_id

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

##### definition

[SkillDefinition](https://docs.mistral.ai/api/endpoint/beta/skills#operation-skills_get_responses_200_application-json_definition_skilldefinition)

Versioned skill content.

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

##### updatedAt

date-time

RFC 3339 timestamp.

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
      const result = await mistral.beta.skills.get({
        skillId: "<id>",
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
      const result = await mistral.beta.skills.get({
        skillId: "<id>",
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

        res = mistral.beta.skills.get(skill_id="<id>", version=1)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.skills.get(skill_id="<id>", version=1)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v2/skills/{skill_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v2/skills/{skill_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "ticket-triage",
      "definition": {
        "description": "Triage a customer support ticket and suggest the next action.",
        "body": "Use this skill when a support ticket needs triage.\nReturn the issue category, urgency, and the next best action.\n",
        "assets": {
          "policy.md": {
            "textContent": "Use the enterprise support policy before escalating.",
            "isExecutable": false
          }
        }
      },
      "version": 1,
      "notes": "Initial skill version.",
      "aliases": [\
        "production"\
      ],
      "sharingScope": "workspace",
      "createdAt": "2025-01-15T09:30:00Z",
      "updatedAt": "2025-01-15T10:00:00Z",
      "latestVersion": 1
    }

    {
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "ticket-triage",
      "definition": {
        "description": "Triage a customer support ticket and suggest the next action.",
        "body": "Use this skill when a support ticket needs triage.\nReturn the issue category, urgency, and the next best action.\n",
        "assets": {
          "policy.md": {
            "textContent": "Use the enterprise support policy before escalating.",
            "isExecutable": false
          }
        }
      },
      "version": 1,
      "notes": "Initial skill version.",
      "aliases": [\
        "production"\
      ],
      "sharingScope": "workspace",
      "createdAt": "2025-01-15T09:30:00Z",
      "updatedAt": "2025-01-15T10:00:00Z",
      "latestVersion": 1
    }

_DeleteSkill_

**DELETE** /v2/skills/{skill\_id}

---

DeleteSkill

### Parameters

application/json

##### skill\_id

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
      const result = await mistral.beta.skills.delete({
        skillId: "<id>",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.skills.delete({
        skillId: "<id>",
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

        res = mistral.beta.skills.delete(skill_id="<id>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.skills.delete(skill_id="<id>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v2/skills/{skill_id} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v2/skills/{skill_id} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

200

    {}

    {}

_UpdateSkill_

**PATCH** /v2/skills/{skill\_id}

---

UpdateSkill

### Parameters

application/json

##### skill\_id

\*string

### Request Body

application/json

##### sharingScope

"sharing\_scope\_unspecified"|"private"|"workspace"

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

##### definition

[SkillDefinition](https://docs.mistral.ai/api/endpoint/beta/skills#operation-skills_update_responses_200_application-json_definition_skilldefinition)

Versioned skill content.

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

##### updatedAt

date-time

RFC 3339 timestamp.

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
      const result = await mistral.beta.skills.updateMetadata("<id>", {});

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.skills.updateMetadata("<id>", {});

      console.log(result);
    }

    run();

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.skills.update_metadata(skill_id="<id>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.skills.update_metadata(skill_id="<id>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v2/skills/{skill_id} \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

    curl https://api.mistral.ai/v2/skills/{skill_id} \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

200

    {
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "ticket-triage",
      "definition": {
        "description": "Triage a customer support ticket and suggest the next action.",
        "body": "Use this skill when a support ticket needs triage.\nReturn the issue category, urgency, and the next best action.\n",
        "assets": {
          "policy.md": {
            "textContent": "Use the enterprise support policy before escalating.",
            "isExecutable": false
          }
        }
      },
      "version": 1,
      "notes": "Initial skill version.",
      "aliases": [\
        "production"\
      ],
      "sharingScope": "workspace",
      "createdAt": "2025-01-15T09:30:00Z",
      "updatedAt": "2025-01-15T10:00:00Z",
      "latestVersion": 1
    }

    {
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "ticket-triage",
      "definition": {
        "description": "Triage a customer support ticket and suggest the next action.",
        "body": "Use this skill when a support ticket needs triage.\nReturn the issue category, urgency, and the next best action.\n",
        "assets": {
          "policy.md": {
            "textContent": "Use the enterprise support policy before escalating.",
            "isExecutable": false
          }
        }
      },
      "version": 1,
      "notes": "Initial skill version.",
      "aliases": [\
        "production"\
      ],
      "sharingScope": "workspace",
      "createdAt": "2025-01-15T09:30:00Z",
      "updatedAt": "2025-01-15T10:00:00Z",
      "latestVersion": 1
    }

_ListSkillVersions_

**GET** /v2/skills/{skill\_id}/versions

---

ListSkillVersions

### Parameters

application/json

##### skill\_id

\*string

200

Success

##### data

[array](https://docs.mistral.ai/api/endpoint/beta/skills#operation-skills_list_versions_responses_200_application-json_data_skillversion)
<[SkillVersion](https://docs.mistral.ai/api/endpoint/beta/skills#operation-skills_list_versions_responses_200_application-json_data_skillversion)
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
      const result = await mistral.beta.skills.listVersions({
        skillId: "<id>",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.skills.listVersions({
        skillId: "<id>",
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

        res = mistral.beta.skills.list_versions(skill_id="<id>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.skills.list_versions(skill_id="<id>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v2/skills/{skill_id}/versions \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v2/skills/{skill_id}/versions \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "data": [\
        {\
          "version": 1,\
          "definition": {\
            "description": "Triage a customer support ticket and suggest the next action.",\
            "body": "Use this skill when a support ticket needs triage.\nReturn the issue category, urgency, and the next best action.\n",\
            "assets": {\
              "policy.md": {\
                "textContent": "Use the enterprise support policy before escalating.",\
                "isExecutable": false\
              }\
            }\
          },\
          "notes": "Initial skill version.",\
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
            "description": "Triage a customer support ticket and suggest the next action.",\
            "body": "Use this skill when a support ticket needs triage.\nReturn the issue category, urgency, and the next best action.\n",\
            "assets": {\
              "policy.md": {\
                "textContent": "Use the enterprise support policy before escalating.",\
                "isExecutable": false\
              }\
            }\
          },\
          "notes": "Initial skill version.",\
          "aliases": [\
            "production"\
          ],\
          "createdAt": "2025-01-15T09:30:00Z"\
        }\
      ]
    }

_CreateSkillVersion_

**POST** /v2/skills/{skill\_id}/versions

---

CreateSkillVersion

### Parameters

application/json

##### skill\_id

\*string

### Request Body

application/json

##### aliases

array<string\>

Aliases pointing to this version.

##### definition

\*[SkillDefinition](https://docs.mistral.ai/api/endpoint/beta/skills#operation-skills_create_version_request_definition_skilldefinition)

Versioned skill content.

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
      const result = await mistral.beta.skills.createVersion("<id>", {
        definition: {},
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.skills.createVersion("<id>", {
        definition: {},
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

        res = mistral.beta.skills.create_version(skill_id="<id>", definition={})

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.skills.create_version(skill_id="<id>", definition={})

        # Handle response
        print(res)

    curl https://api.mistral.ai/v2/skills/{skill_id}/versions \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "definition": {}
    }'

    curl https://api.mistral.ai/v2/skills/{skill_id}/versions \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "definition": {}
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

_GetSkillVersion_

**GET** /v2/skills/{skill\_id}/versions/{version}

---

GetSkillVersion

### Parameters

application/json

##### skill\_id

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

##### definition

[SkillDefinition](https://docs.mistral.ai/api/endpoint/beta/skills#operation-skills_get_version_responses_200_application-json_definition_skilldefinition)

Versioned skill content.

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

##### updatedAt

date-time

RFC 3339 timestamp.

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
      const result = await mistral.beta.skills.getVersion({
        skillId: "<id>",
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
      const result = await mistral.beta.skills.getVersion({
        skillId: "<id>",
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

        res = mistral.beta.skills.get_version(skill_id="<id>", version=1)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.skills.get_version(skill_id="<id>", version=1)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v2/skills/{skill_id}/versions/{version} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v2/skills/{skill_id}/versions/{version} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "ticket-triage",
      "definition": {
        "description": "Triage a customer support ticket and suggest the next action.",
        "body": "Use this skill when a support ticket needs triage.\nReturn the issue category, urgency, and the next best action.\n",
        "assets": {
          "policy.md": {
            "textContent": "Use the enterprise support policy before escalating.",
            "isExecutable": false
          }
        }
      },
      "version": 1,
      "notes": "Initial skill version.",
      "aliases": [\
        "production"\
      ],
      "sharingScope": "workspace",
      "createdAt": "2025-01-15T09:30:00Z",
      "updatedAt": "2025-01-15T10:00:00Z",
      "latestVersion": 1
    }

    {
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "ticket-triage",
      "definition": {
        "description": "Triage a customer support ticket and suggest the next action.",
        "body": "Use this skill when a support ticket needs triage.\nReturn the issue category, urgency, and the next best action.\n",
        "assets": {
          "policy.md": {
            "textContent": "Use the enterprise support policy before escalating.",
            "isExecutable": false
          }
        }
      },
      "version": 1,
      "notes": "Initial skill version.",
      "aliases": [\
        "production"\
      ],
      "sharingScope": "workspace",
      "createdAt": "2025-01-15T09:30:00Z",
      "updatedAt": "2025-01-15T10:00:00Z",
      "latestVersion": 1
    }

_UpdateSkillVersionMetadata_

**PATCH** /v2/skills/{skill\_id}/versions/{version}

---

UpdateSkillVersionMetadata

### Parameters

application/json

##### skill\_id

\*string

##### version

\*int32

### Request Body

application/json

##### aliases

[AliasList](https://docs.mistral.ai/api/endpoint/beta/skills#operation-skills_update_version_metadata_request_aliases_aliaslist)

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

##### definition

[SkillDefinition](https://docs.mistral.ai/api/endpoint/beta/skills#operation-skills_update_version_metadata_responses_200_application-json_definition_skilldefinition)

Versioned skill content.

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

##### updatedAt

date-time

RFC 3339 timestamp.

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
      const result = await mistral.beta.skills.updateVersionMetadata("<id>", 1, {});

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.skills.updateVersionMetadata("<id>", 1, {});

      console.log(result);
    }

    run();

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.skills.update_version_metadata(skill_id="<id>", version=1)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.skills.update_version_metadata(skill_id="<id>", version=1)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v2/skills/{skill_id}/versions/{version} \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

    curl https://api.mistral.ai/v2/skills/{skill_id}/versions/{version} \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

200

    {
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "ticket-triage",
      "definition": {
        "description": "Triage a customer support ticket and suggest the next action.",
        "body": "Use this skill when a support ticket needs triage.\nReturn the issue category, urgency, and the next best action.\n",
        "assets": {
          "policy.md": {
            "textContent": "Use the enterprise support policy before escalating.",
            "isExecutable": false
          }
        }
      },
      "version": 1,
      "notes": "Promote this version after support review.",
      "aliases": [\
        "production"\
      ],
      "sharingScope": "workspace",
      "createdAt": "2025-01-15T09:30:00Z",
      "updatedAt": "2025-01-15T10:00:00Z",
      "latestVersion": 1
    }

    {
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "ticket-triage",
      "definition": {
        "description": "Triage a customer support ticket and suggest the next action.",
        "body": "Use this skill when a support ticket needs triage.\nReturn the issue category, urgency, and the next best action.\n",
        "assets": {
          "policy.md": {
            "textContent": "Use the enterprise support policy before escalating.",
            "isExecutable": false
          }
        }
      },
      "version": 1,
      "notes": "Promote this version after support review.",
      "aliases": [\
        "production"\
      ],
      "sharingScope": "workspace",
      "createdAt": "2025-01-15T09:30:00Z",
      "updatedAt": "2025-01-15T10:00:00Z",
      "latestVersion": 1
    }
