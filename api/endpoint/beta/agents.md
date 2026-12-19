# Beta Agents Endpoints

(beta) Agents API

### Examples

Real world code examples

_List agent entities._

**GET** /v1/agents

---

Retrieve a list of agent entities sorted by creation time. Deprecated: some features such as agent sharing are not supported by this endpoint. Use the cursor-paginated `GET /v1/agents/pages` instead.

### Parameters

application/json

##### page

integer

Page number (0-indexed)

##### page\_size

integer

Number of agents per page

##### deployment\_chat

boolean|null

##### sources

array<"api"|"playground"|"agent\_builder\_v1"\>|null

##### name

string|null

Filter by agent name

##### search

string|null

Search agents by name or ID

##### id

string|null

##### metadata

map<any\>|null

200

Response Type

[array](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_list_responses_agent)
<[Agent](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_list_responses_agent)
\>

Successful Response

#### Agent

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
      const result = await mistral.beta.agents.list({});

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.agents.list({});

      console.log(result);
    }

    run();

V2V1

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.agents.list(page=0, page_size=20)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.agents.list(page=0, page_size=20)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/agents \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/agents \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    [\
      {\
        "created_at": "2025-12-17T10:25:07.818693Z",\
        "deployment_chat": false,\
        "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
        "model": "mistral-small-latest",\
        "name": "My resource",\
        "source": "upload",\
        "updated_at": "2025-12-17T10:41:03.469341Z",\
        "version": 87,\
        "versions": [\
          14\
        ]\
      }\
    ]

    [\
      {\
        "created_at": "2025-12-17T10:25:07.818693Z",\
        "deployment_chat": false,\
        "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
        "model": "mistral-small-latest",\
        "name": "My resource",\
        "source": "upload",\
        "updated_at": "2025-12-17T10:41:03.469341Z",\
        "version": 87,\
        "versions": [\
          14\
        ]\
      }\
    ]

_Create a agent that can be used within a conversation._

**POST** /v1/agents

---

Create a new agent giving it instructions, tools, description. The agent is then available to be used as a regular assistant in a conversation or as part of an agent pool from which it can be used.

### Request Body

application/json

##### completion\_args

[CompletionArgs](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_create_request_completion_args_completionargs)

White-listed arguments from the completion API

##### description

string|null

##### guardrails

[array](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig)
<[GuardrailConfig](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig)
\>|null

##### handoffs

array<string\>|null

##### instructions

string|null

Instruction prompt the model will follow during the conversation.

##### metadata

map<any\>|null

##### model

\*string

##### name

\*string

##### tools

array<[FunctionTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_create_request_tools_functiontool)
|[WebSearchTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_create_request_tools_websearchtool)
|[WebSearchPremiumTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_create_request_tools_websearchpremiumtool)
|[CodeInterpreterTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_create_request_tools_codeinterpretertool)
|[ImageGenerationTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_create_request_tools_imagegenerationtool)
|[DocumentLibraryTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_create_request_tools_documentlibrarytool)
|[CustomConnector](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_create_request_tools_customconnector)
\>

List of tools which are available to the model during the conversation.

##### version\_message

string|null

200

Successful Response

##### completion\_args

[CompletionArgs](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_create_responses_200_application-json_completion_args_completionargs)

White-listed arguments from the completion API

##### created\_at

\*date-time

##### deployment\_chat

\*boolean

##### description

string|null

##### guardrails

[array](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig)
<[GuardrailConfig](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig)
\>|null

##### handoffs

array<string\>|null

##### id

\*string

##### instructions

string|null

Instruction prompt the model will follow during the conversation.

##### metadata

map<any\>|null

##### model

\*string

##### name

\*string

##### object

string

_Default Value:_ `"agent"`

##### owner\_id

string|null

##### source

\*string

##### tools

array<[FunctionTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_create_responses_200_application-json_tools_functiontool)
|[WebSearchTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_create_responses_200_application-json_tools_websearchtool)
|[WebSearchPremiumTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_create_responses_200_application-json_tools_websearchpremiumtool)
|[CodeInterpreterTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_create_responses_200_application-json_tools_codeinterpretertool)
|[ImageGenerationTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_create_responses_200_application-json_tools_imagegenerationtool)
|[DocumentLibraryTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_create_responses_200_application-json_tools_documentlibrarytool)
|[CustomConnector](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_create_responses_200_application-json_tools_customconnector)
\>

List of tools which are available to the model during the conversation.

##### updated\_at

\*date-time

##### version

\*integer

##### version\_message

string|null

##### versions

\*array<integer\>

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
      const result = await mistral.beta.agents.create({
        completionArgs: {
          responseFormat: {
            type: "text",
          },
        },
        model: "LeBaron",
        name: "<value>",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.agents.create({
        completionArgs: {
          responseFormat: {
            type: "text",
          },
        },
        model: "LeBaron",
        name: "<value>",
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

        res = mistral.beta.agents.create(model="LeBaron", name="<value>", completion_args={
            "response_format": {
                "type": "text",
            },
        })

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.agents.create(model="LeBaron", name="<value>", completion_args={
            "response_format": {
                "type": "text",
            },
        })

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/agents \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "model": "mistral-small-latest",
      "name": "My Agent"
    }'

    curl https://api.mistral.ai/v1/agents \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "model": "mistral-small-latest",
      "name": "My Agent"
    }'

200

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "deployment_chat": false,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "model": "mistral-small-latest",
      "name": "My resource",
      "source": "upload",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "version": 87,
      "versions": [\
        14\
      ]
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "deployment_chat": false,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "model": "mistral-small-latest",
      "name": "My resource",
      "source": "upload",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "version": 87,
      "versions": [\
        14\
      ]
    }

_List agent entities, cursor-paginated._

**GET** /v1/agents/pages

---

Retrieve a page of agent entities. Unlike the deprecated `GET /v1/agents`, this endpoint paginates by opaque cursor and honors per-agent sharing, returning only agents the caller is authorized to see.

### Parameters

application/json

##### page\_size

integer

Number of agents per page

##### deployment\_chat

boolean|null

##### sources

array<"api"|"playground"|"agent\_builder\_v1"\>|null

##### name

string|null

Filter by agent name

##### search

string|null

Search agents by name or ID

##### id

string|null

##### metadata

map<any\>|null

##### page\_token

string|null

Opaque cursor from a previous response's next\_page\_token. When set, results page forward from the cursor.

200

Successful Response

##### data

\*[array](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent)
<[Agent](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent)
\>

Successful Response

##### next\_page\_token

string|null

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
      const result = await mistral.beta.agents.listPages({});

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
      const result = await mistral.beta.agents.listPages({});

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

        res = mistral.beta.agents.list_pages(page_size=20)

        while res is not None:
            # Handle items

            res = res.next()

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.agents.list_pages(page_size=20)

        while res is not None:
            # Handle items

            res = res.next()

    curl https://api.mistral.ai/v1/agents/pages \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/agents/pages \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "data": [\
        {\
          "created_at": "2025-12-17T10:25:07.818693Z",\
          "deployment_chat": false,\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "model": "mistral-small-latest",\
          "name": "My resource",\
          "source": "upload",\
          "updated_at": "2025-12-17T10:41:03.469341Z",\
          "version": 87,\
          "versions": [\
            14\
          ]\
        }\
      ]
    }

    {
      "data": [\
        {\
          "created_at": "2025-12-17T10:25:07.818693Z",\
          "deployment_chat": false,\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "model": "mistral-small-latest",\
          "name": "My resource",\
          "source": "upload",\
          "updated_at": "2025-12-17T10:41:03.469341Z",\
          "version": 87,\
          "versions": [\
            14\
          ]\
        }\
      ]
    }

_Retrieve an agent entity._

**GET** /v1/agents/{agent\_id}

---

Given an agent, retrieve an agent entity with its attributes. The agent\_version parameter can be an integer version number or a string alias.

### Parameters

application/json

##### agent\_id

\*string

##### agent\_version

integer|string|null

200

Successful Response

##### completion\_args

[CompletionArgs](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_get_responses_200_application-json_completion_args_completionargs)

White-listed arguments from the completion API

##### created\_at

\*date-time

##### deployment\_chat

\*boolean

##### description

string|null

##### guardrails

[array](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig)
<[GuardrailConfig](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig)
\>|null

##### handoffs

array<string\>|null

##### id

\*string

##### instructions

string|null

Instruction prompt the model will follow during the conversation.

##### metadata

map<any\>|null

##### model

\*string

##### name

\*string

##### object

string

_Default Value:_ `"agent"`

##### owner\_id

string|null

##### source

\*string

##### tools

array<[FunctionTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_get_responses_200_application-json_tools_functiontool)
|[WebSearchTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_get_responses_200_application-json_tools_websearchtool)
|[WebSearchPremiumTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_get_responses_200_application-json_tools_websearchpremiumtool)
|[CodeInterpreterTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_get_responses_200_application-json_tools_codeinterpretertool)
|[ImageGenerationTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_get_responses_200_application-json_tools_imagegenerationtool)
|[DocumentLibraryTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_get_responses_200_application-json_tools_documentlibrarytool)
|[CustomConnector](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_get_responses_200_application-json_tools_customconnector)
\>

List of tools which are available to the model during the conversation.

##### updated\_at

\*date-time

##### version

\*integer

##### version\_message

string|null

##### versions

\*array<integer\>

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
      const result = await mistral.beta.agents.get({
        agentId: "<id>",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.agents.get({
        agentId: "<id>",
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

        res = mistral.beta.agents.get(agent_id="<id>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.agents.get(agent_id="<id>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/agents/{agent_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/agents/{agent_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "deployment_chat": false,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "model": "mistral-small-latest",
      "name": "My resource",
      "source": "upload",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "version": 87,
      "versions": [\
        14\
      ]
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "deployment_chat": false,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "model": "mistral-small-latest",
      "name": "My resource",
      "source": "upload",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "version": 87,
      "versions": [\
        14\
      ]
    }

_Delete an agent entity._

**DELETE** /v1/agents/{agent\_id}

---

Delete an agent entity.

### Parameters

application/json

##### agent\_id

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
      await mistral.beta.agents.delete({
        agentId: "<id>",
      });

    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      await mistral.beta.agents.delete({
        agentId: "<id>",
      });

    }

    run();

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        mistral.beta.agents.delete(agent_id="<id>")

        # Use the SDK ...

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        mistral.beta.agents.delete(agent_id="<id>")

        # Use the SDK ...

    curl https://api.mistral.ai/v1/agents/{agent_id} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/agents/{agent_id} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

_Update an agent entity._

**PATCH** /v1/agents/{agent\_id}

---

Update an agent attributes and create a new version.

### Parameters

application/json

##### agent\_id

\*string

### Request Body

application/json

##### completion\_args

[CompletionArgs](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_update_request_completion_args_completionargs)

White-listed arguments from the completion API

##### deployment\_chat

boolean|null

##### description

string|null

##### guardrails

[array](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig)
<[GuardrailConfig](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig)
\>|null

##### handoffs

array<string\>|null

##### instructions

string|null

Instruction prompt the model will follow during the conversation.

##### metadata

map<any\>|null

##### model

string|null

##### name

string|null

##### tools

array<[FunctionTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_update_request_tools_functiontool)
|[WebSearchTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_update_request_tools_websearchtool)
|[WebSearchPremiumTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_update_request_tools_websearchpremiumtool)
|[CodeInterpreterTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_update_request_tools_codeinterpretertool)
|[ImageGenerationTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_update_request_tools_imagegenerationtool)
|[DocumentLibraryTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_update_request_tools_documentlibrarytool)
|[CustomConnector](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_update_request_tools_customconnector)
\>

List of tools which are available to the model during the conversation.

##### version\_message

string|null

200

Successful Response

##### completion\_args

[CompletionArgs](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_update_responses_200_application-json_completion_args_completionargs)

White-listed arguments from the completion API

##### created\_at

\*date-time

##### deployment\_chat

\*boolean

##### description

string|null

##### guardrails

[array](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig)
<[GuardrailConfig](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig)
\>|null

##### handoffs

array<string\>|null

##### id

\*string

##### instructions

string|null

Instruction prompt the model will follow during the conversation.

##### metadata

map<any\>|null

##### model

\*string

##### name

\*string

##### object

string

_Default Value:_ `"agent"`

##### owner\_id

string|null

##### source

\*string

##### tools

array<[FunctionTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_update_responses_200_application-json_tools_functiontool)
|[WebSearchTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_update_responses_200_application-json_tools_websearchtool)
|[WebSearchPremiumTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_update_responses_200_application-json_tools_websearchpremiumtool)
|[CodeInterpreterTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_update_responses_200_application-json_tools_codeinterpretertool)
|[ImageGenerationTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_update_responses_200_application-json_tools_imagegenerationtool)
|[DocumentLibraryTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_update_responses_200_application-json_tools_documentlibrarytool)
|[CustomConnector](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_update_responses_200_application-json_tools_customconnector)
\>

List of tools which are available to the model during the conversation.

##### updated\_at

\*date-time

##### version

\*integer

##### version\_message

string|null

##### versions

\*array<integer\>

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
      const result = await mistral.beta.agents.update({
        agentId: "<id>",
        updateAgentRequest: {
          completionArgs: {
            responseFormat: {
              type: "text",
            },
          },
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
      const result = await mistral.beta.agents.update({
        agentId: "<id>",
        updateAgentRequest: {
          completionArgs: {
            responseFormat: {
              type: "text",
            },
          },
        },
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

        res = mistral.beta.agents.update(agent_id="<id>", completion_args={
            "response_format": {
                "type": "text",
            },
        })

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.agents.update(agent_id="<id>", completion_args={
            "response_format": {
                "type": "text",
            },
        })

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/agents/{agent_id} \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

    curl https://api.mistral.ai/v1/agents/{agent_id} \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

200

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "deployment_chat": false,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "model": "mistral-small-latest",
      "name": "My resource",
      "source": "upload",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "version": 87,
      "versions": [\
        14\
      ]
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "deployment_chat": false,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "model": "mistral-small-latest",
      "name": "My resource",
      "source": "upload",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "version": 87,
      "versions": [\
        14\
      ]
    }

_Update an agent version._

**PATCH** /v1/agents/{agent\_id}/version

---

Switch the version of an agent.

### Parameters

application/json

##### agent\_id

\*string

##### version

\*integer

200

Successful Response

##### completion\_args

[CompletionArgs](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_update_version_responses_200_application-json_completion_args_completionargs)

White-listed arguments from the completion API

##### created\_at

\*date-time

##### deployment\_chat

\*boolean

##### description

string|null

##### guardrails

[array](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig)
<[GuardrailConfig](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig)
\>|null

##### handoffs

array<string\>|null

##### id

\*string

##### instructions

string|null

Instruction prompt the model will follow during the conversation.

##### metadata

map<any\>|null

##### model

\*string

##### name

\*string

##### object

string

_Default Value:_ `"agent"`

##### owner\_id

string|null

##### source

\*string

##### tools

array<[FunctionTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_functiontool)
|[WebSearchTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_websearchtool)
|[WebSearchPremiumTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_websearchpremiumtool)
|[CodeInterpreterTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_codeinterpretertool)
|[ImageGenerationTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_imagegenerationtool)
|[DocumentLibraryTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_documentlibrarytool)
|[CustomConnector](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_customconnector)
\>

List of tools which are available to the model during the conversation.

##### updated\_at

\*date-time

##### version

\*integer

##### version\_message

string|null

##### versions

\*array<integer\>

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
      const result = await mistral.beta.agents.updateVersion({
        agentId: "<id>",
        version: 157995,
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.agents.updateVersion({
        agentId: "<id>",
        version: 157995,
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

        res = mistral.beta.agents.update_version(agent_id="<id>", version=157995)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.agents.update_version(agent_id="<id>", version=157995)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/agents/{agent_id}/version \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/agents/{agent_id}/version \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

200

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "deployment_chat": false,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "model": "mistral-small-latest",
      "name": "My resource",
      "source": "upload",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "version": 87,
      "versions": [\
        14\
      ]
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "deployment_chat": false,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "model": "mistral-small-latest",
      "name": "My resource",
      "source": "upload",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "version": 87,
      "versions": [\
        14\
      ]
    }

_List all versions of an agent._

**GET** /v1/agents/{agent\_id}/versions

---

Retrieve all versions for a specific agent with full agent context. Supports pagination.

### Parameters

application/json

##### agent\_id

\*string

##### page

integer

Page number (0-indexed)

##### page\_size

integer

Number of versions per page

200

Response Type

[array](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_list_versions_responses_agent)
<[Agent](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_list_versions_responses_agent)
\>

Successful Response

#### Agent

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
      const result = await mistral.beta.agents.listVersions({
        agentId: "<id>",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.agents.listVersions({
        agentId: "<id>",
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

        res = mistral.beta.agents.list_versions(agent_id="<id>", page=0, page_size=20)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.agents.list_versions(agent_id="<id>", page=0, page_size=20)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/agents/{agent_id}/versions \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/agents/{agent_id}/versions \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    [\
      {\
        "created_at": "2025-12-17T10:25:07.818693Z",\
        "deployment_chat": false,\
        "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
        "model": "mistral-small-latest",\
        "name": "My resource",\
        "source": "upload",\
        "updated_at": "2025-12-17T10:41:03.469341Z",\
        "version": 87,\
        "versions": [\
          14\
        ]\
      }\
    ]

    [\
      {\
        "created_at": "2025-12-17T10:25:07.818693Z",\
        "deployment_chat": false,\
        "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
        "model": "mistral-small-latest",\
        "name": "My resource",\
        "source": "upload",\
        "updated_at": "2025-12-17T10:41:03.469341Z",\
        "version": 87,\
        "versions": [\
          14\
        ]\
      }\
    ]

_Retrieve a specific version of an agent._

**GET** /v1/agents/{agent\_id}/versions/{version}

---

Get a specific agent version by version number.

### Parameters

application/json

##### agent\_id

\*string

##### version

\*string

200

Successful Response

##### completion\_args

[CompletionArgs](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_get_version_responses_200_application-json_completion_args_completionargs)

White-listed arguments from the completion API

##### created\_at

\*date-time

##### deployment\_chat

\*boolean

##### description

string|null

##### guardrails

[array](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig)
<[GuardrailConfig](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig)
\>|null

##### handoffs

array<string\>|null

##### id

\*string

##### instructions

string|null

Instruction prompt the model will follow during the conversation.

##### metadata

map<any\>|null

##### model

\*string

##### name

\*string

##### object

string

_Default Value:_ `"agent"`

##### owner\_id

string|null

##### source

\*string

##### tools

array<[FunctionTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_functiontool)
|[WebSearchTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_websearchtool)
|[WebSearchPremiumTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_websearchpremiumtool)
|[CodeInterpreterTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_codeinterpretertool)
|[ImageGenerationTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_imagegenerationtool)
|[DocumentLibraryTool](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_documentlibrarytool)
|[CustomConnector](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_customconnector)
\>

List of tools which are available to the model during the conversation.

##### updated\_at

\*date-time

##### version

\*integer

##### version\_message

string|null

##### versions

\*array<integer\>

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
      const result = await mistral.beta.agents.getVersion({
        agentId: "<id>",
        version: "<value>",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.agents.getVersion({
        agentId: "<id>",
        version: "<value>",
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

        res = mistral.beta.agents.get_version(agent_id="<id>", version="788393")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.agents.get_version(agent_id="<id>", version="788393")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/agents/{agent_id}/versions/{version} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/agents/{agent_id}/versions/{version} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "deployment_chat": false,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "model": "mistral-small-latest",
      "name": "My resource",
      "source": "upload",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "version": 87,
      "versions": [\
        14\
      ]
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "deployment_chat": false,
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "model": "mistral-small-latest",
      "name": "My resource",
      "source": "upload",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "version": 87,
      "versions": [\
        14\
      ]
    }

_List all aliases for an agent._

**GET** /v1/agents/{agent\_id}/aliases

---

Retrieve all version aliases for a specific agent.

### Parameters

application/json

##### agent\_id

\*string

200

Response Type

[array](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_list_version_aliases_responses_agentaliasresponse)
<[AgentAliasResponse](https://docs.mistral.ai/api/endpoint/beta/agents#operation-agents_api_v1_agents_list_version_aliases_responses_agentaliasresponse)
\>

Successful Response

#### AgentAliasResponse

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
      const result = await mistral.beta.agents.listVersionAliases({
        agentId: "<id>",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.agents.listVersionAliases({
        agentId: "<id>",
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

        res = mistral.beta.agents.list_version_aliases(agent_id="<id>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.agents.list_version_aliases(agent_id="<id>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/agents/{agent_id}/aliases \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/agents/{agent_id}/aliases \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    [\
      {\
        "alias": "production",\
        "created_at": "2025-12-17T10:25:07.818693Z",\
        "updated_at": "2025-12-17T10:41:03.469341Z",\
        "version": 87\
      }\
    ]

    [\
      {\
        "alias": "production",\
        "created_at": "2025-12-17T10:25:07.818693Z",\
        "updated_at": "2025-12-17T10:41:03.469341Z",\
        "version": 87\
      }\
    ]

_Create or update an agent version alias._

**PUT** /v1/agents/{agent\_id}/aliases

---

Create a new alias or update an existing alias to point to a specific version. Aliases are unique per agent and can be reassigned to different versions.

### Parameters

application/json

##### agent\_id

\*string

##### alias

\*string

##### version

\*integer

200

Successful Response

##### alias

\*string

##### created\_at

\*date-time

##### updated\_at

\*date-time

##### version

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
      const result = await mistral.beta.agents.createVersionAlias({
        agentId: "<id>",
        alias: "<value>",
        version: 595141,
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.agents.createVersionAlias({
        agentId: "<id>",
        alias: "<value>",
        version: 595141,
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

        res = mistral.beta.agents.create_version_alias(agent_id="<id>", alias="<value>", version=595141)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.agents.create_version_alias(agent_id="<id>", alias="<value>", version=595141)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/agents/{agent_id}/aliases \
     -X PUT \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/agents/{agent_id}/aliases \
     -X PUT \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

200

    {
      "alias": "production",
      "created_at": "2025-12-17T10:25:07.818693Z",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "version": 87
    }

    {
      "alias": "production",
      "created_at": "2025-12-17T10:25:07.818693Z",
      "updated_at": "2025-12-17T10:41:03.469341Z",
      "version": 87
    }

_Delete an agent version alias._

**DELETE** /v1/agents/{agent\_id}/aliases

---

Delete an existing alias for an agent.

### Parameters

application/json

##### agent\_id

\*string

##### alias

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
      await mistral.beta.agents.deleteVersionAlias({
        agentId: "<id>",
        alias: "<value>",
      });

    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      await mistral.beta.agents.deleteVersionAlias({
        agentId: "<id>",
        alias: "<value>",
      });

    }

    run();

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        mistral.beta.agents.delete_version_alias(agent_id="<id>", alias="<value>")

        # Use the SDK ...

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        mistral.beta.agents.delete_version_alias(agent_id="<id>", alias="<value>")

        # Use the SDK ...

    curl https://api.mistral.ai/v1/agents/{agent_id}/aliases \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/agents/{agent_id}/aliases \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'
