# Responses Endpoints

Responses API.

### Examples

Real world code examples

Create a response

**POST** /v1/responses

---

### Request Body

application/json

##### AdditionalProperties

map<any\>

##### background

boolean

_Default Value:_ `false`

Must be `false`. The response is generated during the request.

##### conversation

any|null

Must be omitted or `null`. Keep conversation history in your application and send it in `input`.

##### input

\*string|array<[ResponsesEasyInputMessage](https://docs.mistral.ai/api/endpoint/responses#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage)
|[ResponsesMessage](https://docs.mistral.ai/api/endpoint/responses#operation-create_response_v1_responses_post_request_input_responsesmessage)
|[ResponsesOutputMessage](https://docs.mistral.ai/api/endpoint/responses#operation-create_response_v1_responses_post_request_input_responsesoutputmessage)
|[ResponsesFunctionToolCall](https://docs.mistral.ai/api/endpoint/responses#operation-create_response_v1_responses_post_request_input_responsesfunctiontoolcall)
|[ResponsesFunctionCallOutput](https://docs.mistral.ai/api/endpoint/responses#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput)
|[ResponsesReasoningItem](https://docs.mistral.ai/api/endpoint/responses#operation-create_response_v1_responses_post_request_input_responsesreasoningitem)
\>

A text prompt or an array of messages, prior output items, and function results. For a multi-turn conversation, include the conversation history in this array. Images and files can be included in user messages and function results; support depends on the model.

##### instructions

string|null

Instructions for the model, added before the messages in `input`.

##### max\_output\_tokens

integer|null

The maximum number of tokens to generate, including reasoning tokens and answer text.

##### max\_tool\_calls

integer|null

Accepted for compatibility; currently ignored.

##### metadata

map<string\>|null

String key-value pairs associated with the request.

##### model

\*string

The ID of the model to use. See [Models](https://docs.mistral.ai/models)
 for available models and their capabilities.

##### moderation

any|null

Must be omitted or `null`.

##### parallel\_tool\_calls

boolean

_Default Value:_ `true`

Whether the model can return multiple function calls in one response.

##### previous\_response\_id

any|null

Must be omitted or `null`. This API is stateless; include prior output items in `input`.

##### prompt

any|null

Must be omitted or `null`. Send your prompt in `input` and `instructions`.

##### prompt\_cache\_key

string|null

A key used for prompt cache routing.

##### reasoning

[ResponsesSupportedReasoning](https://docs.mistral.ai/api/endpoint/responses#operation-create_response_v1_responses_post_request_reasoning_responsessupportedreasoning)
|null

The reasoning effort to use. Choose an effort supported by the model; see [Reasoning](https://docs.mistral.ai/studio/conversations/reasoning)
.

##### store

boolean|null

Must be omitted, `false`, or `null`. Responses are stateless.

##### stream

boolean

_Default Value:_ `false`

Set to `true` to receive Server-Sent Events as the response is generated. In the Mistral SDKs, each frame contains an event in `data`.

##### temperature

number|null

Controls sampling randomness. Lower values produce more consistent output. When omitted, the model's default is used.

##### text

[ResponsesTextConfig](https://docs.mistral.ai/api/endpoint/responses#operation-create_response_v1_responses_post_request_text_responsestextconfig)
|null

Configure text output with `format`: plain text, JSON mode, or a JSON Schema.

##### tool\_choice

"none"|"auto"|"required"|[ResponsesToolChoiceFunction](https://docs.mistral.ai/api/endpoint/responses#operation-create_response_v1_responses_post_request_tool_choice_responsestoolchoicefunction)

Controls function calling: `"auto"` lets the model decide, `"none"` disables calls, and `"required"` requires a function call. You can also select a function by name.

##### tools

array<[ResponsesFunctionTool](https://docs.mistral.ai/api/endpoint/responses#operation-create_response_v1_responses_post_request_tools_responsesfunctiontool)
|[ResponsesNamespaceTool](https://docs.mistral.ai/api/endpoint/responses#operation-create_response_v1_responses_post_request_tools_responsesnamespacetool)
\>

Function definitions that the model can call, optionally grouped into namespaces. Your application executes each function and sends its result in a later request.

##### top\_logprobs

integer|null

Must be omitted, `0`, or `null`.

##### top\_p

number|null

Nucleus sampling threshold. When omitted, the model's default is used.

##### truncation

string

_Default Value:_ `"disabled"`

Must be `"disabled"`. Keep the input within the model's context window.

200 (application/json)

200 (text/event-stream)

Successful Response

##### AdditionalProperties

map<any\>

##### background

boolean|null

##### completed\_at

number|null

##### created\_at

\*number

##### error

[ResponsesError](https://docs.mistral.ai/api/endpoint/responses#operation-create_response_v1_responses_post_responses_200_application-json_error_responseserror)
|null

Error details when generation fails.

##### id

\*string

##### incomplete\_details

[ResponsesIncompleteDetails](https://docs.mistral.ai/api/endpoint/responses#operation-create_response_v1_responses_post_responses_200_application-json_incomplete_details_responsesincompletedetails)
|null

Details when generation stops before the response is complete.

##### instructions

string|null

##### max\_output\_tokens

integer|null

##### max\_tool\_calls

integer|null

##### metadata

map<string\>|null

##### model

\*string

##### object

\*string

##### output

\*array<[ResponsesOutputMessage](https://docs.mistral.ai/api/endpoint/responses#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage)
|[ResponsesFunctionToolCall](https://docs.mistral.ai/api/endpoint/responses#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesfunctiontoolcall)
|[ResponsesReasoningItem](https://docs.mistral.ai/api/endpoint/responses#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesreasoningitem)
\>

The generated messages, reasoning items, and function calls. To continue the conversation, append these items to your next request's `input`.

##### parallel\_tool\_calls

\*boolean

##### previous\_response\_id

string|null

##### prompt\_cache\_key

string|null

##### prompt\_cache\_retention

"in\_memory"|"24h"

##### reasoning

[ResponsesSupportedReasoning](https://docs.mistral.ai/api/endpoint/responses#operation-create_response_v1_responses_post_responses_200_application-json_reasoning_responsessupportedreasoning)
|null

##### safety\_identifier

string|null

##### service\_tier

"auto"|"default"|"flex"|"scale"|"priority"

##### status

"completed"|"failed"|"in\_progress"|"cancelled"|"queued"|"incomplete"

The response status. Check this field to see whether generation completed.

##### temperature

number|null

##### text

[ResponsesTextConfig](https://docs.mistral.ai/api/endpoint/responses#operation-create_response_v1_responses_post_responses_200_application-json_text_responsestextconfig)
|null

##### tool\_choice

\*"none"|"auto"|"required"|[ResponsesToolChoiceFunction](https://docs.mistral.ai/api/endpoint/responses#operation-create_response_v1_responses_post_responses_200_application-json_tool_choice_responsestoolchoicefunction)

##### tools

\*array<[ResponsesFunctionTool](https://docs.mistral.ai/api/endpoint/responses#operation-create_response_v1_responses_post_responses_200_application-json_tools_responsesfunctiontool)
|[ResponsesNamespaceTool](https://docs.mistral.ai/api/endpoint/responses#operation-create_response_v1_responses_post_responses_200_application-json_tools_responsesnamespacetool)
\>

##### top\_logprobs

integer|null

##### top\_p

number|null

##### truncation

"auto"|"disabled"

##### usage

[ResponsesUsage](https://docs.mistral.ai/api/endpoint/responses#operation-create_response_v1_responses_post_responses_200_application-json_usage_responsesusage)
|null

Token usage for this response.

##### user

string|null

Response Type

[event-stream](https://docs.mistral.ai/api/endpoint/responses#operation-create_response_v1_responses_post_responses_responsesstreamframe)
<[ResponsesStreamFrame](https://docs.mistral.ai/api/endpoint/responses#operation-create_response_v1_responses_post_responses_responsesstreamframe)
\>

Successful Response

#### ResponsesStreamFrame

{object}

cURL

Python

TypeScript

    curl https://api.mistral.ai/v1/responses \
      -H "Content-Type: application/json" \
      -H "Authorization: Bearer $MISTRAL_API_KEY" \
      -d '{
      "model": "mistral-large-4",
      "input": "Write a one-sentence greeting.",
      "reasoning": {
        "effort": "high"
      },
      "max_output_tokens": 4096
    }'

    curl https://api.mistral.ai/v1/responses \
      -H "Content-Type: application/json" \
      -H "Authorization: Bearer $MISTRAL_API_KEY" \
      -d '{
      "model": "mistral-large-4",
      "input": "Write a one-sentence greeting.",
      "reasoning": {
        "effort": "high"
      },
      "max_output_tokens": 4096
    }'

V2

    import os
    from mistralai.client import Mistral

    with Mistral(api_key=os.environ["MISTRAL_API_KEY"]) as client:
        response = client.responses.create(
            model="mistral-large-4",
            input="Write a one-sentence greeting.",
            reasoning={"effort": "high"},
            max_output_tokens=4096,
        )

        for item in response.output:
            if item.type == "message":
                for part in item.content:
                    if part.type == "output_text":
                        print(part.text)

    import os
    from mistralai.client import Mistral

    with Mistral(api_key=os.environ["MISTRAL_API_KEY"]) as client:
        response = client.responses.create(
            model="mistral-large-4",
            input="Write a one-sentence greeting.",
            reasoning={"effort": "high"},
            max_output_tokens=4096,
        )

        for item in response.output:
            if item.type == "message":
                for part in item.content:
                    if part.type == "output_text":
                        print(part.text)

    import { Mistral } from "@mistralai/mistralai";

    const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY });

    const response = await client.responses.create({
      model: "mistral-large-4",
      input: "Write a one-sentence greeting.",
      reasoning: { effort: "high" },
      maxOutputTokens: 4096,
    });

    for (const item of response.output) {
      if (item.type === "message") {
        for (const part of item.content) {
          if (part.type === "output_text") console.log(part.text);
        }
      }
    }

    import { Mistral } from "@mistralai/mistralai";

    const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY });

    const response = await client.responses.create({
      model: "mistral-large-4",
      input: "Write a one-sentence greeting.",
      reasoning: { effort: "high" },
      maxOutputTokens: 4096,
    });

    for (const item of response.output) {
      if (item.type === "message") {
        for (const part of item.content) {
          if (part.type === "output_text") console.log(part.text);
        }
      }
    }

200 (application/json)

200 (text/event-stream)

    {
      "id": "resp_example",
      "object": "response",
      "created_at": 1792584000,
      "model": "mistral-large-4",
      "status": "completed",
      "output": [\
        {\
          "type": "message",\
          "id": "msg_example",\
          "role": "assistant",\
          "status": "completed",\
          "content": [\
            {\
              "type": "output_text",\
              "text": "Hello! How can I help you today?",\
              "annotations": []\
            }\
          ]\
        }\
      ],
      "parallel_tool_calls": true,
      "tool_choice": "auto",
      "tools": [],
      "store": false,
      "error": null,
      "incomplete_details": null,
      "usage": {
        "input_tokens": 12,
        "input_tokens_details": {
          "cached_tokens": 0
        },
        "output_tokens": 10,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 22
      }
    }

    {
      "id": "resp_example",
      "object": "response",
      "created_at": 1792584000,
      "model": "mistral-large-4",
      "status": "completed",
      "output": [\
        {\
          "type": "message",\
          "id": "msg_example",\
          "role": "assistant",\
          "status": "completed",\
          "content": [\
            {\
              "type": "output_text",\
              "text": "Hello! How can I help you today?",\
              "annotations": []\
            }\
          ]\
        }\
      ],
      "parallel_tool_calls": true,
      "tool_choice": "auto",
      "tools": [],
      "store": false,
      "error": null,
      "incomplete_details": null,
      "usage": {
        "input_tokens": 12,
        "input_tokens_details": {
          "cached_tokens": 0
        },
        "output_tokens": 10,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 22
      }
    }

    {
      "event": "response.output_text.delta",
      "data": {
        "type": "response.output_text.delta",
        "sequence_number": 4,
        "item_id": "msg_example",
        "output_index": 0,
        "content_index": 0,
        "delta": "Hello",
        "logprobs": []
      }
    }

    {
      "event": "response.output_text.delta",
      "data": {
        "type": "response.output_text.delta",
        "sequence_number": 4,
        "item_id": "msg_example",
        "output_index": 0,
        "content_index": 0,
        "delta": "Hello",
        "logprobs": []
      }
    }

_Count input tokens_

**POST** /v1/responses/input\_tokens

---

Count response input tokens.

Count the input tokens for a Responses request without generating a response. The count includes the supplied conversation, instructions, and tool definitions.

Use the same input, instructions, and tools that you plan to send when creating a response. For multi-turn conversations, include prior output items and function results in input.

### Request Body

application/json

##### AdditionalProperties

map<any\>

##### conversation

any|null

Must be omitted or `null`. Keep conversation history in your application and send it in `input`.

##### input

\*string|array<[ResponsesEasyInputMessage](https://docs.mistral.ai/api/endpoint/responses#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage)
|[ResponsesMessage](https://docs.mistral.ai/api/endpoint/responses#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage)
|[ResponsesOutputMessage](https://docs.mistral.ai/api/endpoint/responses#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage)
|[ResponsesFunctionToolCall](https://docs.mistral.ai/api/endpoint/responses#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctiontoolcall)
|[ResponsesFunctionCallOutput](https://docs.mistral.ai/api/endpoint/responses#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput)
|[ResponsesReasoningItem](https://docs.mistral.ai/api/endpoint/responses#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesreasoningitem)
\>

A text prompt or an array of messages, prior output items, and function results. For a multi-turn conversation, include the conversation history in this array. Images and files can be included in user messages and function results; support depends on the model.

##### instructions

string|null

Instructions for the model, added before the messages in `input`.

##### model

\*string

The ID of the model to use. See [Models](https://docs.mistral.ai/models)
 for available models and their capabilities.

##### parallel\_tool\_calls

boolean

_Default Value:_ `true`

Whether the model can return multiple function calls in one response.

##### previous\_response\_id

any|null

Must be omitted or `null`. This API is stateless; include prior output items in `input`.

##### prompt

any|null

Must be omitted or `null`. Send your prompt in `input` and `instructions`.

##### reasoning

[ResponsesSupportedReasoning](https://docs.mistral.ai/api/endpoint/responses#operation-count_input_tokens_v1_responses_input_tokens_post_request_reasoning_responsessupportedreasoning)
|null

The reasoning effort to use. Choose an effort supported by the model; see [Reasoning](https://docs.mistral.ai/studio/conversations/reasoning)
.

##### text

[ResponsesTextConfig](https://docs.mistral.ai/api/endpoint/responses#operation-count_input_tokens_v1_responses_input_tokens_post_request_text_responsestextconfig)
|null

Configure text output with `format`: plain text, JSON mode, or a JSON Schema.

##### tool\_choice

"none"|"auto"|"required"|[ResponsesToolChoiceFunction](https://docs.mistral.ai/api/endpoint/responses#operation-count_input_tokens_v1_responses_input_tokens_post_request_tool_choice_responsestoolchoicefunction)

Controls function calling: `"auto"` lets the model decide, `"none"` disables calls, and `"required"` requires a function call. You can also select a function by name.

##### tools

array<[ResponsesFunctionTool](https://docs.mistral.ai/api/endpoint/responses#operation-count_input_tokens_v1_responses_input_tokens_post_request_tools_responsesfunctiontool)
|[ResponsesNamespaceTool](https://docs.mistral.ai/api/endpoint/responses#operation-count_input_tokens_v1_responses_input_tokens_post_request_tools_responsesnamespacetool)
\>

Function definitions that the model can call, optionally grouped into namespaces. Your application executes each function and sends its result in a later request.

##### truncation

string

_Default Value:_ `"disabled"`

Must be `"disabled"`. Keep the input within the model's context window.

200

Successful Response

##### AdditionalProperties

map<any\>

##### input\_tokens

\*integer

The number of input tokens, including conversation history, instructions, and tool definitions.

##### object

\*string

cURL

Python

TypeScript

    curl https://api.mistral.ai/v1/responses/input_tokens \
      -H "Content-Type: application/json" \
      -H "Authorization: Bearer $MISTRAL_API_KEY" \
      -d '{
      "model": "mistral-large-4",
      "input": "Write a one-sentence greeting."
    }'

    curl https://api.mistral.ai/v1/responses/input_tokens \
      -H "Content-Type: application/json" \
      -H "Authorization: Bearer $MISTRAL_API_KEY" \
      -d '{
      "model": "mistral-large-4",
      "input": "Write a one-sentence greeting."
    }'

V2

    import os
    from mistralai.client import Mistral

    with Mistral(api_key=os.environ["MISTRAL_API_KEY"]) as client:
        response = client.responses.count_input_tokens(
            model="mistral-large-4",
            input="Write a one-sentence greeting.",
        )

        print(response.input_tokens)

    import os
    from mistralai.client import Mistral

    with Mistral(api_key=os.environ["MISTRAL_API_KEY"]) as client:
        response = client.responses.count_input_tokens(
            model="mistral-large-4",
            input="Write a one-sentence greeting.",
        )

        print(response.input_tokens)

    import { Mistral } from "@mistralai/mistralai";

    const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY });

    const response = await client.responses.countInputTokens({
      model: "mistral-large-4",
      input: "Write a one-sentence greeting.",
    });

    console.log(response.inputTokens);

    import { Mistral } from "@mistralai/mistralai";

    const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY });

    const response = await client.responses.countInputTokens({
      model: "mistral-large-4",
      input: "Write a one-sentence greeting.",
    });

    console.log(response.inputTokens);

200

    {
      "object": "response.input_tokens",
      "input_tokens": 12
    }

    {
      "object": "response.input_tokens",
      "input_tokens": 12
    }
