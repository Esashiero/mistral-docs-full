# FIM

Source: /api/endpoint/fim

> Fill-in-the-middle API.

## FIM Endpoints

Fill-in-the-middle API.

### <b>POST</b> /v1/fim/completions \{#operation-fim_completion_v1_fim_completions_post\}

_Fim Completion_

FIM completion.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.fim.complete({
    model: "codestral-latest",
    prompt: "def",
    suffix: "return a+b",
  });

  console.log(result);
}

run();

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.fim.complete(model="codestral-latest", prompt="def", stream=False, suffix="return a+b")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/fim/completions \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "prompt": "def"
}'
```

#### Request Example \{#operation-fim_completion_v1_fim_completions_post_request-examples\}

```json
{
  "prompt": "def"
}
```

#### Request Body \{#operation-fim_completion_v1_fim_completions_post_request\}

###### max_tokens \{#operation-fim_completion_v1_fim_completions_post_request_max_tokens\}

The maximum number of tokens to generate in the completion. The token count of your prompt plus `max_tokens` cannot exceed the model's context length.

###### metadata \{#operation-fim_completion_v1_fim_completions_post_request_metadata\}

###### min_tokens \{#operation-fim_completion_v1_fim_completions_post_request_min_tokens\}

The minimum number of tokens to generate in the completion.

###### model \{#operation-fim_completion_v1_fim_completions_post_request_model\}

ID of the model with FIM to use.

_Example:_

```
codestral-latest
```

_Default Value:_ `"codestral-2404"`

###### prompt \{#operation-fim_completion_v1_fim_completions_post_request_prompt\}

The text/code to complete.

_Example:_

```
def
```

###### prompt_cache_key \{#operation-fim_completion_v1_fim_completions_post_request_prompt_cache_key\}

###### random_seed \{#operation-fim_completion_v1_fim_completions_post_request_random_seed\}

The seed to use for random sampling. If set, different calls will generate deterministic results.

###### stop \{#operation-fim_completion_v1_fim_completions_post_request_stop\}

Stop generation if this token is detected. Or if one of these tokens is detected when providing an array

###### stream \{#operation-fim_completion_v1_fim_completions_post_request_stream\}

Whether to stream back partial progress. If set, tokens will be sent as data-only server-side events as they become available, with the stream terminated by a data: [DONE] message. Otherwise, the server will hold the request open until the timeout or until completion, with the response containing the full result as JSON.

_Default Value:_ `false`

###### suffix \{#operation-fim_completion_v1_fim_completions_post_request_suffix\}

Optional text/code that adds more context for the model. When given a `prompt` and a `suffix` the model will fill what is between them. When `suffix` is not provided, the model will simply execute completion starting with `prompt`.

_Example:_

```
return a+b
```

###### temperature \{#operation-fim_completion_v1_fim_completions_post_request_temperature\}

What sampling temperature to use, we recommend between 0.0 and 0.7. Higher values like 0.7 will make the output more random, while lower values like 0.2 will make it more focused and deterministic. We generally recommend altering this or `top_p` but not both. The default value varies depending on the model you are targeting. Call the `/models` endpoint to retrieve the appropriate value.

###### top_p \{#operation-fim_completion_v1_fim_completions_post_request_top_p\}

Nucleus sampling, where the model considers the results of the tokens with `top_p` probability mass. So 0.1 means only the tokens comprising the top 10% probability mass are considered. We generally recommend altering this or `temperature` but not both.

#### Responses Examples \{#operation-fim_completion_v1_fim_completions_post_responses-examples\}

200 (application/json)

```json
{
  "id": "447e3e0d457e42e98248b5d2ef52a2a3",
  "object": "chat.completion",
  "model": "codestral-2508",
  "usage": {
    "prompt_tokens": 8,
    "completion_tokens": 91,
    "total_tokens": 99
  },
  "created": 1759496862,
  "choices": [
    {
      "index": 0,
      "message": {
        "content": "add_numbers(a: int, b: int) -> int:\n    \"\"\"\n    You are given two integers `a` and `b`. Your task is to write a function that\n    returns the sum of these two integers. The function should be implemented in a\n    way that it can handle very large integers (up to 10^18). As a reminder, your\n    code has to be in python\n    \"\"\"\n",
        "tool_calls": null,
        "prefix": false,
        "role": "assistant"
      },
      "finish_reason": "stop"
    }
  ]
}
```

200 (text/event-stream)

```json
null
```

#### Responses \{#operation-fim_completion_v1_fim_completions_post_responses\}

200 (application/json)

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### choices \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices\}

##### ChatCompletionChoice \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice\}

###### finish_reason \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_finish_reason\}

_Example:_

```
stop
```

###### index \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_index\}

_Example:_

```
0
```

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### logprobs \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs\}

##### ChatCompletionResponseChoiceLogprobs \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content\}

##### ChatCompletionResponseTokenLogprobsTopK \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk\}

###### bytes \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_bytes\}

###### logprob \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_logprob\}

###### token \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_token\}

###### token_id \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_token_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### top_logprobs \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs\}

##### ChatCompletionResponseTokenLogprobs \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs\}

###### bytes \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_bytes\}

###### logprob \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_logprob\}

###### token \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_token\}

###### token_id \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_token_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### message \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message\}

##### AssistantMessage \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content\}

##### TextChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_textchunk\}

###### text \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_textchunk_text\}

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### DocumentURLChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_documenturlchunk\}

###### document_name \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_documenturlchunk_document_url\}

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ReferenceChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_referencechunk\}

###### reference_ids \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_referencechunk_reference_ids\}

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_referencechunk_type\}

_Default Value:_ `"reference"`

##### FileChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_filechunk\}

###### file_id \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_filechunk_file_id\}

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_filechunk_type\}

_Default Value:_ `"file"`

##### ThinkChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk\}

###### closed \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking\}

##### TextChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### AudioChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_audiochunk\}

###### input_audio \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_audiochunk_input_audio\}

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_audiochunk_type\}

_Default Value:_ `"input_audio"`

##### ResourceChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_resourcechunk\}

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_resourcechunk_type\}

_Default Value:_ `"resource"`

###### uri \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_resourcechunk_uri\}

##### ResourceLinkChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_resourcelinkchunk\}

###### metadata \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_resourcelinkchunk_metadata\}

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_resourcelinkchunk_type\}

_Default Value:_ `"resource_link"`

###### uri \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_resourcelinkchunk_uri\}

###### prefix \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_prefix\}

Set this to `true` when adding an assistant message as prefix to condition the model response. The role of the prefix message is to force the model to start its answer by the content of the message.

_Default Value:_ `false`

###### role \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_role\}

_Default Value:_ `"assistant"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_calls \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_tool_calls\}

##### ToolCall \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_tool_calls_toolcall\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### function \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_tool_calls_toolcall_function\}

##### FunctionCall \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_tool_calls_toolcall_function_functioncall\}

###### arguments \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_tool_calls_toolcall_function_functioncall_arguments\}

###### name \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_tool_calls_toolcall_function_functioncall_name\}

###### id \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_tool_calls_toolcall_id\}

###### index \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_tool_calls_toolcall_index\}

_Default Value:_ `0`

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_tool_calls_toolcall_type\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### messages \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages\}

##### DeltaMessage \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content\}

##### TextChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_textchunk\}

###### text \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_textchunk_text\}

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### DocumentURLChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_documenturlchunk\}

###### document_name \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_documenturlchunk_document_url\}

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ReferenceChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_referencechunk\}

###### reference_ids \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_referencechunk_reference_ids\}

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_referencechunk_type\}

_Default Value:_ `"reference"`

##### FileChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_filechunk\}

###### file_id \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_filechunk_file_id\}

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_filechunk_type\}

_Default Value:_ `"file"`

##### ThinkChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk\}

###### closed \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking\}

##### TextChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### AudioChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_audiochunk\}

###### input_audio \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_audiochunk_input_audio\}

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_audiochunk_type\}

_Default Value:_ `"input_audio"`

##### ResourceChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_resourcechunk\}

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_resourcechunk_type\}

_Default Value:_ `"resource"`

###### uri \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_resourcechunk_uri\}

##### ResourceLinkChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_resourcelinkchunk\}

###### metadata \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_resourcelinkchunk_metadata\}

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_resourcelinkchunk_type\}

_Default Value:_ `"resource_link"`

###### uri \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_resourcelinkchunk_uri\}

###### index \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_index\}

If the completion returns multiple messages, this is to specify which message this delta is for.

###### metadata \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_metadata\}

###### role \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_role\}

###### tool_call_id \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_tool_call_id\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tool_calls \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_tool_calls\}

##### ToolCall \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_tool_calls_toolcall\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### function \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_tool_calls_toolcall_function\}

##### FunctionCall \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_tool_calls_toolcall_function_functioncall\}

###### arguments \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_tool_calls_toolcall_function_functioncall_arguments\}

###### name \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_tool_calls_toolcall_function_functioncall_name\}

###### id \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_tool_calls_toolcall_id\}

###### index \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_tool_calls_toolcall_index\}

_Default Value:_ `0`

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_tool_calls_toolcall_type\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### prompt_logprobs \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs\}

##### ChatCompletionResponseChoiceLogprobs \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content\}

##### ChatCompletionResponseTokenLogprobsTopK \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk\}

###### bytes \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_bytes\}

###### logprob \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_logprob\}

###### token \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_token\}

###### token_id \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_token_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### top_logprobs \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs\}

##### ChatCompletionResponseTokenLogprobs \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs\}

###### bytes \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_bytes\}

###### logprob \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_logprob\}

###### token \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_token\}

###### token_id \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_token_id\}

###### created \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_created\}

_Example:_

```
1702256327
```

###### id \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_id\}

_Example:_

```
cmpl-e5cc70bb28c444948073e77776eb30ef
```

###### model \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_model\}

_Example:_

```
codestral-latest
```

###### object \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_object\}

_Example:_

```
chat.completion
```

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### usage \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_usage\}

##### UsageInfo \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_usage_usageinfo\}

###### completion_tokens \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_usage_usageinfo_completion_tokens\}

_Default Value:_ `0`

###### prompt_audio_seconds \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_usage_usageinfo_prompt_audio_seconds\}

###### prompt_tokens \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_usage_usageinfo_prompt_tokens\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompt_tokens_details \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_usage_usageinfo_prompt_tokens_details\}

Token usage details for the prompt.

##### PromptTokensDetails \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_usage_usageinfo_prompt_tokens_details_prompttokensdetails\}

Token usage details for the prompt.

###### audio_tokens \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_usage_usageinfo_prompt_tokens_details_prompttokensdetails_audio_tokens\}

_Default Value:_ `0`

###### cached_tokens \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_usage_usageinfo_prompt_tokens_details_prompttokensdetails_cached_tokens\}

_Default Value:_ `0`

###### service_tier \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_usage_usageinfo_service_tier\}

The service tier at which the request was processed: standard or priority.

###### total_tokens \{#operation-fim_completion_v1_fim_completions_post_responses_200_application-json_usage_usageinfo_total_tokens\}

_Default Value:_ `0`

200 (text/event-stream)

<FrontMatterDisplayType
/>

Successful Response

##### CompletionEvent \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data\}

##### CompletionChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### choices \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices\}

##### CompletionResponseStreamChoice \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### delta \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta\}

##### DeltaMessage \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content\}

##### TextChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_textchunk\}

###### text \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_textchunk_text\}

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### DocumentURLChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_documenturlchunk\}

###### document_name \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_documenturlchunk_document_url\}

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ReferenceChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_referencechunk\}

###### reference_ids \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_referencechunk_reference_ids\}

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_referencechunk_type\}

_Default Value:_ `"reference"`

##### FileChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_filechunk\}

###### file_id \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_filechunk_file_id\}

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_filechunk_type\}

_Default Value:_ `"file"`

##### ThinkChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk\}

###### closed \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_thinking\}

##### TextChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### AudioChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_audiochunk\}

###### input_audio \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_audiochunk_input_audio\}

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_audiochunk_type\}

_Default Value:_ `"input_audio"`

##### ResourceChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_resourcechunk\}

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_resourcechunk_type\}

_Default Value:_ `"resource"`

###### uri \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_resourcechunk_uri\}

##### ResourceLinkChunk \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_resourcelinkchunk\}

###### metadata \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_resourcelinkchunk_metadata\}

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_resourcelinkchunk_type\}

_Default Value:_ `"resource_link"`

###### uri \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_resourcelinkchunk_uri\}

###### index \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_index\}

If the completion returns multiple messages, this is to specify which message this delta is for.

###### metadata \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_metadata\}

###### role \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_role\}

###### tool_call_id \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_tool_call_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_calls \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_tool_calls\}

##### ToolCall \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_tool_calls_toolcall\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### function \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_tool_calls_toolcall_function\}

##### FunctionCall \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_tool_calls_toolcall_function_functioncall\}

###### arguments \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_tool_calls_toolcall_function_functioncall_arguments\}

###### name \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_tool_calls_toolcall_function_functioncall_name\}

###### id \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_tool_calls_toolcall_id\}

###### index \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_tool_calls_toolcall_index\}

_Default Value:_ `0`

###### type \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_tool_calls_toolcall_type\}

###### finish_reason \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_finish_reason\}

###### index \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_index\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### logprobs \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_logprobs\}

##### ChatCompletionResponseChoiceLogprobs \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_logprobs_chatcompletionresponsechoicelogprobs\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_logprobs_chatcompletionresponsechoicelogprobs_content\}

##### ChatCompletionResponseTokenLogprobsTopK \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk\}

###### bytes \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_bytes\}

###### logprob \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_logprob\}

###### token \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_token\}

###### token_id \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_token_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### top_logprobs \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs\}

##### ChatCompletionResponseTokenLogprobs \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs\}

###### bytes \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_bytes\}

###### logprob \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_logprob\}

###### token \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_token\}

###### token_id \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_token_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompt_logprobs \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_prompt_logprobs\}

##### ChatCompletionResponseChoiceLogprobs \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content\}

##### ChatCompletionResponseTokenLogprobsTopK \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk\}

###### bytes \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_bytes\}

###### logprob \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_logprob\}

###### token \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_token\}

###### token_id \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_token_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### top_logprobs \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs\}

##### ChatCompletionResponseTokenLogprobs \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs\}

###### bytes \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_bytes\}

###### logprob \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_logprob\}

###### token \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_token\}

###### token_id \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_token_id\}

###### created \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_created\}

###### id \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_id\}

###### model \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_model\}

###### object \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_object\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### usage \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_usage\}

##### UsageInfo \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_usage_usageinfo\}

###### completion_tokens \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_usage_usageinfo_completion_tokens\}

_Default Value:_ `0`

###### prompt_audio_seconds \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_usage_usageinfo_prompt_audio_seconds\}

###### prompt_tokens \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_usage_usageinfo_prompt_tokens\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompt_tokens_details \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_usage_usageinfo_prompt_tokens_details\}

Token usage details for the prompt.

##### PromptTokensDetails \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_usage_usageinfo_prompt_tokens_details_prompttokensdetails\}

Token usage details for the prompt.

###### audio_tokens \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_usage_usageinfo_prompt_tokens_details_prompttokensdetails_audio_tokens\}

_Default Value:_ `0`

###### cached_tokens \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_usage_usageinfo_prompt_tokens_details_prompttokensdetails_cached_tokens\}

_Default Value:_ `0`

###### service_tier \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_usage_usageinfo_service_tier\}

The service tier at which the request was processed: standard or priority.

###### total_tokens \{#operation-fim_completion_v1_fim_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_usage_usageinfo_total_tokens\}

_Default Value:_ `0`
