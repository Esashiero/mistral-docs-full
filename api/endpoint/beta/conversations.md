# Beta Conversations Endpoints

(beta) Conversations API

### Examples

Real world code examples

_List all created conversations._

**GET** /v1/conversations

---

Retrieve a list of conversation entities sorted by creation time.

### Parameters

application/json

##### page

integer

##### page\_size

integer

##### metadata

map<any\>|null

200

Response Type

array<[ModelConversation](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_list_responses_modelconversation)
|[AgentConversation](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_list_responses_agentconversation)
\>

Successful Response

#### ModelConversation

{object}

#### AgentConversation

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
      const result = await mistral.beta.conversations.list({});

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.conversations.list({});

      console.log(result);
    }

    run();

V2V1

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.conversations.list(page=0, page_size=100)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.conversations.list(page=0, page_size=100)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/conversations \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/conversations \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    [\
      {\
        "created_at": "2025-12-17T10:25:07.818693Z",\
        "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
        "model": "mistral-small-latest",\
        "updated_at": "2025-12-17T10:41:03.469341Z"\
      }\
    ]

    [\
      {\
        "created_at": "2025-12-17T10:25:07.818693Z",\
        "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
        "model": "mistral-small-latest",\
        "updated_at": "2025-12-17T10:41:03.469341Z"\
      }\
    ]

_Create a conversation and append entries to it._

**POST** /v1/conversations

---

Create a new conversation, using a base model or an agent and append entries. Completion and tool executions are run and the response is appended to the conversation.Use the returned conversation\_id to continue the conversation.

### Request Body

application/json

##### agent\_id

string|null

##### agent\_version

string|integer|null

##### completion\_args

[CompletionArgs](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_request_completion_args_completionargs)

White-listed arguments from the completion API

##### description

string|null

##### guardrails

[array](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig)
<[GuardrailConfig](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig)
\>|null

##### handoff\_execution

"client"|"server"

##### inputs

\*string|array<[MessageInputEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry)
|[MessageOutputEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry)
|[FunctionResultEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_request_inputs_functionresultentry)
|[FunctionCallEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_request_inputs_functioncallentry)
|[ToolExecutionEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_request_inputs_toolexecutionentry)
|[AgentHandoffEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_request_inputs_agenthandoffentry)
\>

##### instructions

string|null

##### metadata

map<any\>|null

##### model

string|null

##### name

string|null

##### store

boolean|null

##### stream

boolean

_Default Value:_ `false`

##### tools

array<[FunctionTool](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_request_tools_functiontool)
|[WebSearchTool](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_request_tools_websearchtool)
|[WebSearchPremiumTool](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_request_tools_websearchpremiumtool)
|[CodeInterpreterTool](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_request_tools_codeinterpretertool)
|[ImageGenerationTool](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_request_tools_imagegenerationtool)
|[DocumentLibraryTool](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_request_tools_documentlibrarytool)
|[CustomConnector](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_request_tools_customconnector)
\>|null

200

Successful Response

##### conversation\_id

\*string

##### guardrails

array<map<any\>\>|null

##### object

string

_Default Value:_ `"conversation.response"`

##### outputs

\*array<[MessageOutputEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry)
|[ToolExecutionEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_toolexecutionentry)
|[FunctionCallEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_functioncallentry)
|[AgentHandoffEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_agenthandoffentry)
\>

##### usage

\*[ConversationUsageInfo](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_responses_200_application-json_usage_conversationusageinfo)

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
      const result = await mistral.beta.conversations.start({
        inputs: "<value>",
        completionArgs: {
          responseFormat: {
            type: "text",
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
      const result = await mistral.beta.conversations.start({
        inputs: "<value>",
        completionArgs: {
          responseFormat: {
            type: "text",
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

        res = mistral.beta.conversations.start(inputs="<value>", completion_args={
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

        res = mistral.beta.conversations.start(inputs="<value>", completion_args={
            "response_format": {
                "type": "text",
            },
        })

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/conversations \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "inputs": "Example input."
    }'

    curl https://api.mistral.ai/v1/conversations \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "inputs": "Example input."
    }'

200

    {
      "conversation_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "outputs": [\
        {\
          "content": "Example content."\
        }\
      ],
      "usage": {}
    }

    {
      "conversation_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "outputs": [\
        {\
          "content": "Example content."\
        }\
      ],
      "usage": {}
    }

_Retrieve a conversation information._

**GET** /v1/conversations/{conversation\_id}

---

Given a conversation\_id retrieve a conversation entity with its attributes.

### Parameters

application/json

##### conversation\_id

\*string

ID of the conversation from which we are fetching metadata.

200

Response Type

[ModelConversation](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_get_responses_modelconversation)
|[AgentConversation](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_get_responses_agentconversation)

Successful Response

#### ModelConversation

{object}

#### AgentConversation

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
      const result = await mistral.beta.conversations.get({
        conversationId: "<id>",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.conversations.get({
        conversationId: "<id>",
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

        res = mistral.beta.conversations.get(conversation_id="<id>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.conversations.get(conversation_id="<id>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/conversations/{conversation_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/conversations/{conversation_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "model": "mistral-small-latest",
      "updated_at": "2025-12-17T10:41:03.469341Z"
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "model": "mistral-small-latest",
      "updated_at": "2025-12-17T10:41:03.469341Z"
    }

_Append new entries to an existing conversation._

**POST** /v1/conversations/{conversation\_id}

---

Run completion on the history of the conversation and the user entries. Return the new created entries.

### Parameters

application/json

##### conversation\_id

\*string

ID of the conversation to which we append entries.

### Request Body

application/json

##### completion\_args

[CompletionArgs](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_append_request_completion_args_completionargs)

White-listed arguments from the completion API

##### handoff\_execution

"client"|"server"

_Default Value:_ `"server"`

##### inputs

string|array<[MessageInputEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry)
|[MessageOutputEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry)
|[FunctionResultEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_append_request_inputs_functionresultentry)
|[FunctionCallEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_append_request_inputs_functioncallentry)
|[ToolExecutionEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_append_request_inputs_toolexecutionentry)
|[AgentHandoffEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_append_request_inputs_agenthandoffentry)
\>

##### store

boolean

_Default Value:_ `true`

Whether to store the results into our servers or not.

##### stream

boolean

_Default Value:_ `false`

##### tool\_confirmations

[array](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_append_request_tool_confirmations_toolcallconfirmation)
<[ToolCallConfirmation](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_append_request_tool_confirmations_toolcallconfirmation)
\>|null

200

Successful Response

##### conversation\_id

\*string

##### guardrails

array<map<any\>\>|null

##### object

string

_Default Value:_ `"conversation.response"`

##### outputs

\*array<[MessageOutputEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry)
|[ToolExecutionEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_toolexecutionentry)
|[FunctionCallEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_functioncallentry)
|[AgentHandoffEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_agenthandoffentry)
\>

##### usage

\*[ConversationUsageInfo](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_append_responses_200_application-json_usage_conversationusageinfo)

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
      const result = await mistral.beta.conversations.append({
        conversationId: "<id>",
        conversationAppendRequest: {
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
      const result = await mistral.beta.conversations.append({
        conversationId: "<id>",
        conversationAppendRequest: {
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

        res = mistral.beta.conversations.append(conversation_id="<id>", store=True, handoff_execution="server", completion_args={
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

        res = mistral.beta.conversations.append(conversation_id="<id>", store=True, handoff_execution="server", completion_args={
            "response_format": {
                "type": "text",
            },
        })

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/conversations/{conversation_id} \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

    curl https://api.mistral.ai/v1/conversations/{conversation_id} \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

200

    {
      "conversation_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "outputs": [\
        {\
          "content": "Example content."\
        }\
      ],
      "usage": {}
    }

    {
      "conversation_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "outputs": [\
        {\
          "content": "Example content."\
        }\
      ],
      "usage": {}
    }

_Delete a conversation._

**DELETE** /v1/conversations/{conversation\_id}

---

Delete a conversation given a conversation\_id.

### Parameters

application/json

##### conversation\_id

\*string

ID of the conversation from which we are fetching metadata.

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
      await mistral.beta.conversations.delete({
        conversationId: "<id>",
      });

    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      await mistral.beta.conversations.delete({
        conversationId: "<id>",
      });

    }

    run();

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        mistral.beta.conversations.delete(conversation_id="<id>")

        # Use the SDK ...

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        mistral.beta.conversations.delete(conversation_id="<id>")

        # Use the SDK ...

    curl https://api.mistral.ai/v1/conversations/{conversation_id} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/conversations/{conversation_id} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

_Retrieve all entries in a conversation._

**GET** /v1/conversations/{conversation\_id}/history

---

Given a conversation\_id retrieve all the entries belonging to that conversation. The entries are sorted in the order they were appended, those can be messages, connectors or function\_call.

### Parameters

application/json

##### conversation\_id

\*string

ID of the conversation from which we are fetching entries.

200

Successful Response

##### conversation\_id

\*string

##### entries

\*array<[MessageInputEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry)
|[MessageOutputEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry)
|[FunctionResultEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_functionresultentry)
|[FunctionCallEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_functioncallentry)
|[ToolExecutionEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_toolexecutionentry)
|[AgentHandoffEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_agenthandoffentry)
\>

##### object

string

_Default Value:_ `"conversation.history"`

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
      const result = await mistral.beta.conversations.getHistory({
        conversationId: "<id>",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.conversations.getHistory({
        conversationId: "<id>",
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

        res = mistral.beta.conversations.get_history(conversation_id="<id>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.conversations.get_history(conversation_id="<id>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/conversations/{conversation_id}/history \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/conversations/{conversation_id}/history \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "conversation_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "entries": [\
        {\
          "content": "Example content.",\
          "role": "assistant"\
        }\
      ]
    }

    {
      "conversation_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "entries": [\
        {\
          "content": "Example content.",\
          "role": "assistant"\
        }\
      ]
    }

_Retrieve all messages in a conversation._

**GET** /v1/conversations/{conversation\_id}/messages

---

Given a conversation\_id retrieve all the messages belonging to that conversation. This is similar to retrieving all entries except we filter the messages only.

### Parameters

application/json

##### conversation\_id

\*string

ID of the conversation from which we are fetching messages.

200

Successful Response

##### conversation\_id

\*string

##### messages

\*array<[MessageInputEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry)
|[MessageOutputEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry)
\>

##### object

string

_Default Value:_ `"conversation.messages"`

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
      const result = await mistral.beta.conversations.getMessages({
        conversationId: "<id>",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.conversations.getMessages({
        conversationId: "<id>",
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

        res = mistral.beta.conversations.get_messages(conversation_id="<id>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.conversations.get_messages(conversation_id="<id>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/conversations/{conversation_id}/messages \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/conversations/{conversation_id}/messages \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "conversation_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "messages": [\
        {\
          "content": "Example content.",\
          "role": "assistant"\
        }\
      ]
    }

    {
      "conversation_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "messages": [\
        {\
          "content": "Example content.",\
          "role": "assistant"\
        }\
      ]
    }

_Restart a conversation starting from a given entry._

**POST** /v1/conversations/{conversation\_id}/restart

---

Given a conversation\_id and an id, recreate a conversation from this point and run completion. A new conversation is returned with the new entries returned.

### Parameters

application/json

##### conversation\_id

\*string

ID of the original conversation which is being restarted.

### Request Body

application/json

Request to restart a new conversation from a given entry in the conversation.

##### agent\_version

string|integer|null

Specific version of the agent to use when restarting. If not provided, uses the current version.

##### completion\_args

[CompletionArgs](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_restart_request_completion_args_completionargs)

White-listed arguments from the completion API

##### from\_entry\_id

\*string

##### guardrails

[array](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig)
<[GuardrailConfig](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig)
\>|null

##### handoff\_execution

"client"|"server"

_Default Value:_ `"server"`

##### inputs

string|array<[MessageInputEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry)
|[MessageOutputEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry)
|[FunctionResultEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_restart_request_inputs_functionresultentry)
|[FunctionCallEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_restart_request_inputs_functioncallentry)
|[ToolExecutionEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_restart_request_inputs_toolexecutionentry)
|[AgentHandoffEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_restart_request_inputs_agenthandoffentry)
\>

##### metadata

map<any\>|null

Custom metadata for the conversation.

##### store

boolean

_Default Value:_ `true`

Whether to store the results into our servers or not.

##### stream

boolean

_Default Value:_ `false`

200

Successful Response

##### conversation\_id

\*string

##### guardrails

array<map<any\>\>|null

##### object

string

_Default Value:_ `"conversation.response"`

##### outputs

\*array<[MessageOutputEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry)
|[ToolExecutionEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_toolexecutionentry)
|[FunctionCallEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_functioncallentry)
|[AgentHandoffEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_agenthandoffentry)
\>

##### usage

\*[ConversationUsageInfo](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_restart_responses_200_application-json_usage_conversationusageinfo)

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
      const result = await mistral.beta.conversations.restart({
        conversationId: "<id>",
        conversationRestartRequest: {
          completionArgs: {
            responseFormat: {
              type: "text",
            },
          },
          fromEntryId: "<id>",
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
      const result = await mistral.beta.conversations.restart({
        conversationId: "<id>",
        conversationRestartRequest: {
          completionArgs: {
            responseFormat: {
              type: "text",
            },
          },
          fromEntryId: "<id>",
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

        res = mistral.beta.conversations.restart(conversation_id="<id>", from_entry_id="<id>", store=True, handoff_execution="server", completion_args={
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

        res = mistral.beta.conversations.restart(conversation_id="<id>", from_entry_id="<id>", store=True, handoff_execution="server", completion_args={
            "response_format": {
                "type": "text",
            },
        })

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/conversations/{conversation_id}/restart \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "from_entry_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }'

    curl https://api.mistral.ai/v1/conversations/{conversation_id}/restart \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "from_entry_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }'

200

    {
      "conversation_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "outputs": [\
        {\
          "content": "Example content."\
        }\
      ],
      "usage": {}
    }

    {
      "conversation_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "outputs": [\
        {\
          "content": "Example content."\
        }\
      ],
      "usage": {}
    }

_Create a conversation and append entries to it._

**POST** /v1/conversations#stream

---

Create a new conversation, using a base model or an agent and append entries. Completion and tool executions are run and the response is appended to the conversation.Use the returned conversation\_id to continue the conversation.

### Request Body

application/json

##### agent\_id

string|null

##### agent\_version

string|integer|null

##### completion\_args

[CompletionArgs](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_stream_request_completion_args_completionargs)

White-listed arguments from the completion API

##### description

string|null

##### guardrails

[array](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig)
<[GuardrailConfig](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig)
\>|null

##### handoff\_execution

"client"|"server"

##### inputs

\*string|array<[MessageInputEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry)
|[MessageOutputEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry)
|[FunctionResultEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_stream_request_inputs_functionresultentry)
|[FunctionCallEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_stream_request_inputs_functioncallentry)
|[ToolExecutionEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_stream_request_inputs_toolexecutionentry)
|[AgentHandoffEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_stream_request_inputs_agenthandoffentry)
\>

##### instructions

string|null

##### metadata

map<any\>|null

##### model

string|null

##### name

string|null

##### store

boolean|null

##### stream

boolean

_Default Value:_ `true`

##### tools

array<[FunctionTool](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_stream_request_tools_functiontool)
|[WebSearchTool](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_stream_request_tools_websearchtool)
|[WebSearchPremiumTool](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_stream_request_tools_websearchpremiumtool)
|[CodeInterpreterTool](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_stream_request_tools_codeinterpretertool)
|[ImageGenerationTool](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_stream_request_tools_imagegenerationtool)
|[DocumentLibraryTool](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_stream_request_tools_documentlibrarytool)
|[CustomConnector](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_stream_request_tools_customconnector)
\>|null

200

Response Type

[event-stream](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_stream_responses_conversationevents)
<[ConversationEvents](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_start_stream_responses_conversationevents)
\>

Successful Response

#### ConversationEvents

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
      const result = await mistral.beta.conversations.startStream({
        inputs: [\
          {\
            object: "entry",\
            type: "agent.handoff",\
            previousAgentId: "<id>",\
            previousAgentName: "<value>",\
            nextAgentId: "<id>",\
            nextAgentName: "<value>",\
          },\
        ],
        completionArgs: {
          responseFormat: {
            type: "text",
          },
        },
      });

      for await (const event of result) {
        console.log(event);
      }
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.conversations.startStream({
        inputs: [\
          {\
            object: "entry",\
            type: "agent.handoff",\
            previousAgentId: "<id>",\
            previousAgentName: "<value>",\
            nextAgentId: "<id>",\
            nextAgentName: "<value>",\
          },\
        ],
        completionArgs: {
          responseFormat: {
            type: "text",
          },
        },
      });

      for await (const event of result) {
        console.log(event);
      }
    }

    run();

V2V1

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.conversations.start_stream(inputs=[\
            {\
                "object": "entry",\
                "type": "function.result",\
                "tool_call_id": "<id>",\
                "result": "<value>",\
            },\
        ], completion_args={
            "response_format": {
                "type": "text",
            },
        })

        with res as event_stream:
            for event in event_stream:
                # handle event
                print(event, flush=True)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.conversations.start_stream(inputs=[\
            {\
                "object": "entry",\
                "type": "function.result",\
                "tool_call_id": "<id>",\
                "result": "<value>",\
            },\
        ], completion_args={
            "response_format": {
                "type": "text",
            },
        })

        with res as event_stream:
            for event in event_stream:
                # handle event
                print(event, flush=True)

    curl https://api.mistral.ai/v1/conversations#stream \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "inputs": "Example input."
    }'

    curl https://api.mistral.ai/v1/conversations#stream \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "inputs": "Example input."
    }'

200

    null

    null

_Append new entries to an existing conversation._

**POST** /v1/conversations/{conversation\_id}#stream

---

Run completion on the history of the conversation and the user entries. Return the new created entries.

### Parameters

application/json

##### conversation\_id

\*string

ID of the conversation to which we append entries.

### Request Body

application/json

##### completion\_args

[CompletionArgs](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_append_stream_request_completion_args_completionargs)

White-listed arguments from the completion API

##### handoff\_execution

"client"|"server"

_Default Value:_ `"server"`

##### inputs

string|array<[MessageInputEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry)
|[MessageOutputEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry)
|[FunctionResultEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_append_stream_request_inputs_functionresultentry)
|[FunctionCallEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_append_stream_request_inputs_functioncallentry)
|[ToolExecutionEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_append_stream_request_inputs_toolexecutionentry)
|[AgentHandoffEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_append_stream_request_inputs_agenthandoffentry)
\>

##### store

boolean

_Default Value:_ `true`

Whether to store the results into our servers or not.

##### stream

boolean

_Default Value:_ `true`

##### tool\_confirmations

[array](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_append_stream_request_tool_confirmations_toolcallconfirmation)
<[ToolCallConfirmation](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_append_stream_request_tool_confirmations_toolcallconfirmation)
\>|null

200

Response Type

[event-stream](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_append_stream_responses_conversationevents)
<[ConversationEvents](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_append_stream_responses_conversationevents)
\>

Successful Response

#### ConversationEvents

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
      const result = await mistral.beta.conversations.appendStream({
        conversationId: "<id>",
        conversationAppendStreamRequest: {
          completionArgs: {
            responseFormat: {
              type: "text",
            },
          },
        },
      });

      for await (const event of result) {
        console.log(event);
      }
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.conversations.appendStream({
        conversationId: "<id>",
        conversationAppendStreamRequest: {
          completionArgs: {
            responseFormat: {
              type: "text",
            },
          },
        },
      });

      for await (const event of result) {
        console.log(event);
      }
    }

    run();

V2V1

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.conversations.append_stream(conversation_id="<id>", store=True, handoff_execution="server", completion_args={
            "response_format": {
                "type": "text",
            },
        })

        with res as event_stream:
            for event in event_stream:
                # handle event
                print(event, flush=True)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.conversations.append_stream(conversation_id="<id>", store=True, handoff_execution="server", completion_args={
            "response_format": {
                "type": "text",
            },
        })

        with res as event_stream:
            for event in event_stream:
                # handle event
                print(event, flush=True)

    curl https://api.mistral.ai/v1/conversations/{conversation_id}#stream \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

    curl https://api.mistral.ai/v1/conversations/{conversation_id}#stream \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

200

    null

    null

_Restart a conversation starting from a given entry._

**POST** /v1/conversations/{conversation\_id}/restart#stream

---

Given a conversation\_id and an id, recreate a conversation from this point and run completion. A new conversation is returned with the new entries returned.

### Parameters

application/json

##### conversation\_id

\*string

ID of the original conversation which is being restarted.

### Request Body

application/json

Request to restart a new conversation from a given entry in the conversation.

##### agent\_version

string|integer|null

Specific version of the agent to use when restarting. If not provided, uses the current version.

##### completion\_args

[CompletionArgs](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_restart_stream_request_completion_args_completionargs)

White-listed arguments from the completion API

##### from\_entry\_id

\*string

##### guardrails

[array](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig)
<[GuardrailConfig](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig)
\>|null

##### handoff\_execution

"client"|"server"

_Default Value:_ `"server"`

##### inputs

string|array<[MessageInputEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry)
|[MessageOutputEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry)
|[FunctionResultEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_restart_stream_request_inputs_functionresultentry)
|[FunctionCallEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_restart_stream_request_inputs_functioncallentry)
|[ToolExecutionEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_restart_stream_request_inputs_toolexecutionentry)
|[AgentHandoffEntry](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_restart_stream_request_inputs_agenthandoffentry)
\>

##### metadata

map<any\>|null

Custom metadata for the conversation.

##### store

boolean

_Default Value:_ `true`

Whether to store the results into our servers or not.

##### stream

boolean

_Default Value:_ `true`

200

Response Type

[event-stream](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_restart_stream_responses_conversationevents)
<[ConversationEvents](https://docs.mistral.ai/api/endpoint/beta/conversations#operation-agents_api_v1_conversations_restart_stream_responses_conversationevents)
\>

Successful Response

#### ConversationEvents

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
      const result = await mistral.beta.conversations.restartStream({
        conversationId: "<id>",
        conversationRestartStreamRequest: {
          completionArgs: {
            responseFormat: {
              type: "text",
            },
          },
          fromEntryId: "<id>",
        },
      });

      for await (const event of result) {
        console.log(event);
      }
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.conversations.restartStream({
        conversationId: "<id>",
        conversationRestartStreamRequest: {
          completionArgs: {
            responseFormat: {
              type: "text",
            },
          },
          fromEntryId: "<id>",
        },
      });

      for await (const event of result) {
        console.log(event);
      }
    }

    run();

V2V1

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.conversations.restart_stream(conversation_id="<id>", from_entry_id="<id>", store=True, handoff_execution="server", completion_args={
            "response_format": {
                "type": "text",
            },
        })

        with res as event_stream:
            for event in event_stream:
                # handle event
                print(event, flush=True)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.conversations.restart_stream(conversation_id="<id>", from_entry_id="<id>", store=True, handoff_execution="server", completion_args={
            "response_format": {
                "type": "text",
            },
        })

        with res as event_stream:
            for event in event_stream:
                # handle event
                print(event, flush=True)

    curl https://api.mistral.ai/v1/conversations/{conversation_id}/restart#stream \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "from_entry_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }'

    curl https://api.mistral.ai/v1/conversations/{conversation_id}/restart#stream \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "from_entry_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }'

200

    null

    null
