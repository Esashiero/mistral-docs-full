# Chat

Source: /api/endpoint/chat

> Chat Completion API.

## Chat Endpoints

Chat Completion API.

### <b>POST</b> /v1/chat/completions \{#operation-chat_completion_v1_chat_completions_post\}

_Chat Completion_

Chat Completion

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.chat.complete({
    model: "mistral-large-latest",
    messages: [
      {
        role: "user",
        content: "Who is the best French painter? Answer in one short sentence.",
      },
    ],
    responseFormat: {
      type: "text",
    },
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

    res = mistral.chat.complete(model="mistral-large-latest", messages=[
        {
            "role": "user",
            "content": "Who is the best French painter? Answer in one short sentence.",
        },
    ], stream=False, response_format={
        "type": "text",
    })

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/chat/completions \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "messages": [
    {
      "content": "ipsum eiusmod"
    }
  ],
  "model": "mistral-large-latest"
}'
```

#### Request Example \{#operation-chat_completion_v1_chat_completions_post_request-examples\}

```json
{
  "model": "mistral-large-latest",
  "messages": [
    {
      "role": "user",
      "content": "Who is the best French painter? Answer in one short sentence."
    }
  ]
}
```

#### Request Body \{#operation-chat_completion_v1_chat_completions_post_request\}

###### frequency_penalty \{#operation-chat_completion_v1_chat_completions_post_request_frequency_penalty\}

The `frequency_penalty` penalizes the repetition of words based on their frequency in the generated text. A higher frequency penalty discourages the model from repeating words that have already appeared frequently in the output, promoting diversity and reducing repetition.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### guardrails \{#operation-chat_completion_v1_chat_completions_post_request_guardrails\}

##### GuardrailConfig \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig\}

###### block_on_error \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_block_on_error\}

If true, return HTTP 403 and block request in the event of a server-side error

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v1 \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v1\}

##### ModerationLLMV1Config \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config\}

###### action \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds\}

##### ModerationLLMV1CategoryThresholds \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds\}

###### dangerous_and_criminal_content \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_dangerous_and_criminal_content\}

###### financial \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_financial\}

###### hate_and_discrimination \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_hate_and_discrimination\}

###### health \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_health\}

###### law \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_law\}

###### pii \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_pii\}

###### selfharm \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_selfharm\}

###### sexual \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_sexual\}

###### violence_and_threats \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2411"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v2 \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2\}

##### ModerationLLMV2Config \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config\}

###### action \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds\}

##### ModerationLLMV2CategoryThresholds \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds\}

###### criminal \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_criminal\}

###### dangerous \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_dangerous\}

###### financial \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_financial\}

###### hate_and_discrimination \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_hate_and_discrimination\}

###### health \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_health\}

###### jailbreaking \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_jailbreaking\}

###### law \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_law\}

###### pii \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_pii\}

###### selfharm \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_selfharm\}

###### sexual \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_sexual\}

###### violence_and_threats \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-chat_completion_v1_chat_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2603"`

###### logprobs \{#operation-chat_completion_v1_chat_completions_post_request_logprobs\}

###### max_tokens \{#operation-chat_completion_v1_chat_completions_post_request_max_tokens\}

The maximum number of tokens to generate in the completion. The token count of your prompt plus `max_tokens` cannot exceed the model's context length.

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### messages \{#operation-chat_completion_v1_chat_completions_post_request_messages\}

The prompt(s) to generate completions for, encoded as a list of dict with role and content.

##### SystemMessage \{#operation-chat_completion_v1_chat_completions_post_request_messages_systemmessage\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-chat_completion_v1_chat_completions_post_request_messages_systemmessage_content\}

##### TextChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_systemmessage_content_textchunk\}

###### text \{#operation-chat_completion_v1_chat_completions_post_request_messages_systemmessage_content_textchunk_text\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_systemmessage_content_textchunk_type\}

_Default Value:_ `"text"`

##### ThinkChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_systemmessage_content_thinkchunk\}

###### closed \{#operation-chat_completion_v1_chat_completions_post_request_messages_systemmessage_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-chat_completion_v1_chat_completions_post_request_messages_systemmessage_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-chat_completion_v1_chat_completions_post_request_messages_systemmessage_content_thinkchunk_thinking\}

##### TextChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_systemmessage_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-chat_completion_v1_chat_completions_post_request_messages_systemmessage_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_systemmessage_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_systemmessage_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-chat_completion_v1_chat_completions_post_request_messages_systemmessage_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-chat_completion_v1_chat_completions_post_request_messages_systemmessage_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-chat_completion_v1_chat_completions_post_request_messages_systemmessage_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-chat_completion_v1_chat_completions_post_request_messages_systemmessage_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_systemmessage_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-chat_completion_v1_chat_completions_post_request_messages_systemmessage_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_systemmessage_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-chat_completion_v1_chat_completions_post_request_messages_systemmessage_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_systemmessage_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_systemmessage_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

###### role \{#operation-chat_completion_v1_chat_completions_post_request_messages_systemmessage_role\}

_Default Value:_ `"system"`

##### UserMessage \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content\}

##### TextChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_textchunk\}

###### text \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_textchunk_text\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### DocumentURLChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_documenturlchunk\}

###### document_name \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_documenturlchunk_document_url\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ReferenceChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_referencechunk\}

###### reference_ids \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_referencechunk_reference_ids\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_referencechunk_type\}

_Default Value:_ `"reference"`

##### FileChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_filechunk\}

###### file_id \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_filechunk_file_id\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_filechunk_type\}

_Default Value:_ `"file"`

##### ThinkChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_thinkchunk\}

###### closed \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_thinkchunk_thinking\}

##### TextChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### AudioChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_audiochunk\}

###### input_audio \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_audiochunk_input_audio\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_audiochunk_type\}

_Default Value:_ `"input_audio"`

##### ResourceChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_resourcechunk\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_resourcechunk_type\}

_Default Value:_ `"resource"`

###### uri \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_resourcechunk_uri\}

##### ResourceLinkChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_resourcelinkchunk\}

###### metadata \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_resourcelinkchunk_metadata\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_resourcelinkchunk_type\}

_Default Value:_ `"resource_link"`

###### uri \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_content_resourcelinkchunk_uri\}

###### role \{#operation-chat_completion_v1_chat_completions_post_request_messages_usermessage_role\}

_Default Value:_ `"user"`

##### AssistantMessage \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content\}

##### TextChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_textchunk\}

###### text \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_textchunk_text\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### DocumentURLChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_documenturlchunk\}

###### document_name \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_documenturlchunk_document_url\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ReferenceChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_referencechunk\}

###### reference_ids \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_referencechunk_reference_ids\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_referencechunk_type\}

_Default Value:_ `"reference"`

##### FileChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_filechunk\}

###### file_id \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_filechunk_file_id\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_filechunk_type\}

_Default Value:_ `"file"`

##### ThinkChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_thinkchunk\}

###### closed \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_thinkchunk_thinking\}

##### TextChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### AudioChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_audiochunk\}

###### input_audio \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_audiochunk_input_audio\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_audiochunk_type\}

_Default Value:_ `"input_audio"`

##### ResourceChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_resourcechunk\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_resourcechunk_type\}

_Default Value:_ `"resource"`

###### uri \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_resourcechunk_uri\}

##### ResourceLinkChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_resourcelinkchunk\}

###### metadata \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_resourcelinkchunk_metadata\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_resourcelinkchunk_type\}

_Default Value:_ `"resource_link"`

###### uri \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_content_resourcelinkchunk_uri\}

###### prefix \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_prefix\}

Set this to `true` when adding an assistant message as prefix to condition the model response. The role of the prefix message is to force the model to start its answer by the content of the message.

_Default Value:_ `false`

###### role \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_role\}

_Default Value:_ `"assistant"`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tool_calls \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_tool_calls\}

##### ToolCall \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_tool_calls_toolcall\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### function \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_tool_calls_toolcall_function\}

##### FunctionCall \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_tool_calls_toolcall_function_functioncall\}

###### arguments \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_tool_calls_toolcall_function_functioncall_arguments\}

###### name \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_tool_calls_toolcall_function_functioncall_name\}

###### id \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_tool_calls_toolcall_id\}

###### index \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_tool_calls_toolcall_index\}

_Default Value:_ `0`

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_assistantmessage_tool_calls_toolcall_type\}

##### ToolMessage \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content\}

##### TextChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_textchunk\}

###### text \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_textchunk_text\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### DocumentURLChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_documenturlchunk\}

###### document_name \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_documenturlchunk_document_url\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ReferenceChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_referencechunk\}

###### reference_ids \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_referencechunk_reference_ids\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_referencechunk_type\}

_Default Value:_ `"reference"`

##### FileChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_filechunk\}

###### file_id \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_filechunk_file_id\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_filechunk_type\}

_Default Value:_ `"file"`

##### ThinkChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_thinkchunk\}

###### closed \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_thinkchunk_thinking\}

##### TextChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### AudioChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_audiochunk\}

###### input_audio \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_audiochunk_input_audio\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_audiochunk_type\}

_Default Value:_ `"input_audio"`

##### ResourceChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_resourcechunk\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_resourcechunk_type\}

_Default Value:_ `"resource"`

###### uri \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_resourcechunk_uri\}

##### ResourceLinkChunk \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_resourcelinkchunk\}

###### metadata \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_resourcelinkchunk_metadata\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_resourcelinkchunk_type\}

_Default Value:_ `"resource_link"`

###### uri \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_content_resourcelinkchunk_uri\}

###### name \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_name\}

###### role \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_role\}

_Default Value:_ `"tool"`

###### tool_call_id \{#operation-chat_completion_v1_chat_completions_post_request_messages_toolmessage_tool_call_id\}

###### metadata \{#operation-chat_completion_v1_chat_completions_post_request_metadata\}

###### min_tokens \{#operation-chat_completion_v1_chat_completions_post_request_min_tokens\}

###### model \{#operation-chat_completion_v1_chat_completions_post_request_model\}

ID of the model to use. You can use the [List Available Models](/api/#tag/models/operation/list_models_v1_models_get) API to see all of your available models, or see our [Model overview](/models) for model descriptions.

_Example:_

```
mistral-large-latest
```

###### n \{#operation-chat_completion_v1_chat_completions_post_request_n\}

Number of completions to return for each request, input tokens are only billed once.

###### parallel_tool_calls \{#operation-chat_completion_v1_chat_completions_post_request_parallel_tool_calls\}

Whether to enable parallel function calling during tool use, when enabled the model can call multiple tools in parallel.

_Default Value:_ `true`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### prediction \{#operation-chat_completion_v1_chat_completions_post_request_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

##### Prediction \{#operation-chat_completion_v1_chat_completions_post_request_prediction_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

###### content \{#operation-chat_completion_v1_chat_completions_post_request_prediction_prediction_content\}

_Default Value:_ `""`

###### type \{#operation-chat_completion_v1_chat_completions_post_request_prediction_prediction_type\}

_Default Value:_ `"content"`

###### presence_penalty \{#operation-chat_completion_v1_chat_completions_post_request_presence_penalty\}

The `presence_penalty` determines how much the model penalizes the repetition of words or phrases. A higher presence penalty encourages the model to use a wider variety of words and phrases, making the output more diverse and creative.

###### prompt_cache_key \{#operation-chat_completion_v1_chat_completions_post_request_prompt_cache_key\}

###### prompt_logprobs \{#operation-chat_completion_v1_chat_completions_post_request_prompt_logprobs\}

###### prompt_mode \{#operation-chat_completion_v1_chat_completions_post_request_prompt_mode\}

Available options to the prompt_mode argument on the chat completion endpoint.
Values represent high-level intent. Assignment to actual SPs is handled internally.
System prompt may include knowledge cutoff date, model capabilities, tone to use, safety guidelines, etc.

###### random_seed \{#operation-chat_completion_v1_chat_completions_post_request_random_seed\}

The seed to use for random sampling. If set, different calls will generate deterministic results.

###### reasoning_effort \{#operation-chat_completion_v1_chat_completions_post_request_reasoning_effort\}

###### repetition_penalty \{#operation-chat_completion_v1_chat_completions_post_request_repetition_penalty\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### response_format \{#operation-chat_completion_v1_chat_completions_post_request_response_format\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

##### ResponseFormat \{#operation-chat_completion_v1_chat_completions_post_request_response_format_responseformat\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### json_schema \{#operation-chat_completion_v1_chat_completions_post_request_response_format_responseformat_json_schema\}

##### JsonSchema \{#operation-chat_completion_v1_chat_completions_post_request_response_format_responseformat_json_schema_jsonschema\}

###### description \{#operation-chat_completion_v1_chat_completions_post_request_response_format_responseformat_json_schema_jsonschema_description\}

###### name \{#operation-chat_completion_v1_chat_completions_post_request_response_format_responseformat_json_schema_jsonschema_name\}

###### schema_definition \{#operation-chat_completion_v1_chat_completions_post_request_response_format_responseformat_json_schema_jsonschema_schema_definition\}

###### strict \{#operation-chat_completion_v1_chat_completions_post_request_response_format_responseformat_json_schema_jsonschema_strict\}

_Default Value:_ `false`

###### type \{#operation-chat_completion_v1_chat_completions_post_request_response_format_responseformat_type\}

###### safe_prompt \{#operation-chat_completion_v1_chat_completions_post_request_safe_prompt\}

Whether to inject a safety prompt before all conversations.

_Default Value:_ `false`

###### service_tier \{#operation-chat_completion_v1_chat_completions_post_request_service_tier\}

Use auto to request priority capacity with standard fallback. Use priority or fast to require priority capacity. No entitlement returns 403, exhausted priority limits return 429, and unavailable priority service returns 503. Priority requires an enabled model and an available allocation. Use standard_only to request standard capacity. An omitted field selects standard capacity, unless the customer is configured to default to auto.

###### stop \{#operation-chat_completion_v1_chat_completions_post_request_stop\}

Stop generation if this token is detected. Or if one of these tokens is detected when providing an array

###### stream \{#operation-chat_completion_v1_chat_completions_post_request_stream\}

Whether to stream back partial progress. If set, tokens will be sent as data-only server-side events as they become available, with the stream terminated by a data: [DONE] message. Otherwise, the server will hold the request open until the timeout or until completion, with the response containing the full result as JSON.

_Default Value:_ `false`

###### temperature \{#operation-chat_completion_v1_chat_completions_post_request_temperature\}

What sampling temperature to use, we recommend between 0.0 and 0.7. Higher values like 0.7 will make the output more random, while lower values like 0.2 will make it more focused and deterministic. We generally recommend altering this or `top_p` but not both. The default value varies depending on the model you are targeting. Call the `/models` endpoint to retrieve the appropriate value.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tool_choice \{#operation-chat_completion_v1_chat_completions_post_request_tool_choice\}

Controls which (if any) tool is called by the model. `none` means the model will not call any tool and instead generates a message. `auto` means the model can pick between generating a message or calling one or more tools. `any` or `required` means the model must call one or more tools. Specifying a particular tool via `\{"type": "function", "function": \{"name": "my_function"\}\}` forces the model to call that tool.

##### NamedToolChoice \{#operation-chat_completion_v1_chat_completions_post_request_tool_choice_namedtoolchoice\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### function \{#operation-chat_completion_v1_chat_completions_post_request_tool_choice_namedtoolchoice_function\}

this restriction of `Function` is used to select a specific function to call

##### FunctionName \{#operation-chat_completion_v1_chat_completions_post_request_tool_choice_namedtoolchoice_function_functionname\}

this restriction of `Function` is used to select a specific function to call

###### name \{#operation-chat_completion_v1_chat_completions_post_request_tool_choice_namedtoolchoice_function_functionname_name\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_tool_choice_namedtoolchoice_type\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-chat_completion_v1_chat_completions_post_request_tools\}

A list of tools the model may call. Use this to provide a list of functions the model may generate JSON inputs for.

##### Tool \{#operation-chat_completion_v1_chat_completions_post_request_tools_tool\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### function \{#operation-chat_completion_v1_chat_completions_post_request_tools_tool_function\}

##### Function \{#operation-chat_completion_v1_chat_completions_post_request_tools_tool_function_function\}

###### description \{#operation-chat_completion_v1_chat_completions_post_request_tools_tool_function_function_description\}

_Default Value:_ `""`

###### name \{#operation-chat_completion_v1_chat_completions_post_request_tools_tool_function_function_name\}

###### parameters \{#operation-chat_completion_v1_chat_completions_post_request_tools_tool_function_function_parameters\}

###### strict \{#operation-chat_completion_v1_chat_completions_post_request_tools_tool_function_function_strict\}

_Default Value:_ `false`

###### type \{#operation-chat_completion_v1_chat_completions_post_request_tools_tool_type\}

##### ImageGenerationTool \{#operation-chat_completion_v1_chat_completions_post_request_tools_imagegenerationtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-chat_completion_v1_chat_completions_post_request_tools_imagegenerationtool_tool_configuration\}

##### ToolConfiguration \{#operation-chat_completion_v1_chat_completions_post_request_tools_imagegenerationtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-chat_completion_v1_chat_completions_post_request_tools_imagegenerationtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-chat_completion_v1_chat_completions_post_request_tools_imagegenerationtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-chat_completion_v1_chat_completions_post_request_tools_imagegenerationtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_tools_imagegenerationtool_type\}

_Default Value:_ `"image_generation"`

##### DocumentLibraryTool \{#operation-chat_completion_v1_chat_completions_post_request_tools_documentlibrarytool\}

###### library_ids \{#operation-chat_completion_v1_chat_completions_post_request_tools_documentlibrarytool_library_ids\}

Ids of the library in which to search.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-chat_completion_v1_chat_completions_post_request_tools_documentlibrarytool_tool_configuration\}

##### ToolConfiguration \{#operation-chat_completion_v1_chat_completions_post_request_tools_documentlibrarytool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-chat_completion_v1_chat_completions_post_request_tools_documentlibrarytool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-chat_completion_v1_chat_completions_post_request_tools_documentlibrarytool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-chat_completion_v1_chat_completions_post_request_tools_documentlibrarytool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_tools_documentlibrarytool_type\}

_Default Value:_ `"document_library"`

##### CustomConnector \{#operation-chat_completion_v1_chat_completions_post_request_tools_customconnector\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### authorization \{#operation-chat_completion_v1_chat_completions_post_request_tools_customconnector_authorization\}

Deprecated: per-request connector credentials will be removed. Authenticate the connector through the Connectors API instead.

##### OAuth2TokenAuth \{#operation-chat_completion_v1_chat_completions_post_request_tools_customconnector_authorization_oauth2tokenauth\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_tools_customconnector_authorization_oauth2tokenauth_type\}

_Default Value:_ `"oauth2-token"`

###### value \{#operation-chat_completion_v1_chat_completions_post_request_tools_customconnector_authorization_oauth2tokenauth_value\}

##### APIKeyAuth \{#operation-chat_completion_v1_chat_completions_post_request_tools_customconnector_authorization_apikeyauth\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_tools_customconnector_authorization_apikeyauth_type\}

_Default Value:_ `"api-key"`

###### value \{#operation-chat_completion_v1_chat_completions_post_request_tools_customconnector_authorization_apikeyauth_value\}

###### connector_id \{#operation-chat_completion_v1_chat_completions_post_request_tools_customconnector_connector_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-chat_completion_v1_chat_completions_post_request_tools_customconnector_tool_configuration\}

##### ToolConfiguration \{#operation-chat_completion_v1_chat_completions_post_request_tools_customconnector_tool_configuration_toolconfiguration\}

###### exclude \{#operation-chat_completion_v1_chat_completions_post_request_tools_customconnector_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-chat_completion_v1_chat_completions_post_request_tools_customconnector_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-chat_completion_v1_chat_completions_post_request_tools_customconnector_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-chat_completion_v1_chat_completions_post_request_tools_customconnector_type\}

_Default Value:_ `"connector"`

###### top_k \{#operation-chat_completion_v1_chat_completions_post_request_top_k\}

###### top_logprobs \{#operation-chat_completion_v1_chat_completions_post_request_top_logprobs\}

###### top_p \{#operation-chat_completion_v1_chat_completions_post_request_top_p\}

Nucleus sampling, where the model considers the results of the tokens with `top_p` probability mass. So 0.1 means only the tokens comprising the top 10% probability mass are considered. We generally recommend altering this or `temperature` but not both.

###### top_prompt_logprobs \{#operation-chat_completion_v1_chat_completions_post_request_top_prompt_logprobs\}

###### watermarking \{#operation-chat_completion_v1_chat_completions_post_request_watermarking\}

Set to true to watermark the generated text.

#### Responses Examples \{#operation-chat_completion_v1_chat_completions_post_responses-examples\}

200 (application/json)

```json
{
  "choices": [
    {
      "finish_reason": "stop",
      "index": "0"
    }
  ],
  "created": "1702256327",
  "id": "cmpl-e5cc70bb28c444948073e77776eb30ef",
  "model": "mistral-small-latest",
  "object": "chat.completion",
  "usage": {}
}
```

200 (text/event-stream)

```json
null
```

#### Responses \{#operation-chat_completion_v1_chat_completions_post_responses\}

200 (application/json)

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### choices \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices\}

##### ChatCompletionChoice \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice\}

###### finish_reason \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_finish_reason\}

_Example:_

```
stop
```

###### index \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_index\}

_Example:_

```
0
```

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### logprobs \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs\}

##### ChatCompletionResponseChoiceLogprobs \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content\}

##### ChatCompletionResponseTokenLogprobsTopK \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk\}

###### bytes \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_bytes\}

###### logprob \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_logprob\}

###### token \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_token\}

###### token_id \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_token_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### top_logprobs \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs\}

##### ChatCompletionResponseTokenLogprobs \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs\}

###### bytes \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_bytes\}

###### logprob \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_logprob\}

###### token \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_token\}

###### token_id \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_token_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### message \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message\}

##### AssistantMessage \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content\}

##### TextChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_textchunk\}

###### text \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_textchunk_text\}

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### DocumentURLChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_documenturlchunk\}

###### document_name \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_documenturlchunk_document_url\}

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ReferenceChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_referencechunk\}

###### reference_ids \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_referencechunk_reference_ids\}

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_referencechunk_type\}

_Default Value:_ `"reference"`

##### FileChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_filechunk\}

###### file_id \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_filechunk_file_id\}

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_filechunk_type\}

_Default Value:_ `"file"`

##### ThinkChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk\}

###### closed \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking\}

##### TextChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### AudioChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_audiochunk\}

###### input_audio \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_audiochunk_input_audio\}

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_audiochunk_type\}

_Default Value:_ `"input_audio"`

##### ResourceChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_resourcechunk\}

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_resourcechunk_type\}

_Default Value:_ `"resource"`

###### uri \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_resourcechunk_uri\}

##### ResourceLinkChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_resourcelinkchunk\}

###### metadata \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_resourcelinkchunk_metadata\}

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_resourcelinkchunk_type\}

_Default Value:_ `"resource_link"`

###### uri \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_resourcelinkchunk_uri\}

###### prefix \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_prefix\}

Set this to `true` when adding an assistant message as prefix to condition the model response. The role of the prefix message is to force the model to start its answer by the content of the message.

_Default Value:_ `false`

###### role \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_role\}

_Default Value:_ `"assistant"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_calls \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_tool_calls\}

##### ToolCall \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_tool_calls_toolcall\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### function \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_tool_calls_toolcall_function\}

##### FunctionCall \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_tool_calls_toolcall_function_functioncall\}

###### arguments \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_tool_calls_toolcall_function_functioncall_arguments\}

###### name \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_tool_calls_toolcall_function_functioncall_name\}

###### id \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_tool_calls_toolcall_id\}

###### index \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_tool_calls_toolcall_index\}

_Default Value:_ `0`

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_tool_calls_toolcall_type\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### messages \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages\}

##### DeltaMessage \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content\}

##### TextChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_textchunk\}

###### text \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_textchunk_text\}

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### DocumentURLChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_documenturlchunk\}

###### document_name \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_documenturlchunk_document_url\}

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ReferenceChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_referencechunk\}

###### reference_ids \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_referencechunk_reference_ids\}

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_referencechunk_type\}

_Default Value:_ `"reference"`

##### FileChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_filechunk\}

###### file_id \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_filechunk_file_id\}

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_filechunk_type\}

_Default Value:_ `"file"`

##### ThinkChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk\}

###### closed \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking\}

##### TextChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### AudioChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_audiochunk\}

###### input_audio \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_audiochunk_input_audio\}

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_audiochunk_type\}

_Default Value:_ `"input_audio"`

##### ResourceChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_resourcechunk\}

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_resourcechunk_type\}

_Default Value:_ `"resource"`

###### uri \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_resourcechunk_uri\}

##### ResourceLinkChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_resourcelinkchunk\}

###### metadata \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_resourcelinkchunk_metadata\}

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_resourcelinkchunk_type\}

_Default Value:_ `"resource_link"`

###### uri \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_resourcelinkchunk_uri\}

###### index \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_index\}

If the completion returns multiple messages, this is to specify which message this delta is for.

###### metadata \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_metadata\}

###### role \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_role\}

###### tool_call_id \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_tool_call_id\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tool_calls \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_tool_calls\}

##### ToolCall \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_tool_calls_toolcall\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### function \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_tool_calls_toolcall_function\}

##### FunctionCall \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_tool_calls_toolcall_function_functioncall\}

###### arguments \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_tool_calls_toolcall_function_functioncall_arguments\}

###### name \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_tool_calls_toolcall_function_functioncall_name\}

###### id \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_tool_calls_toolcall_id\}

###### index \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_tool_calls_toolcall_index\}

_Default Value:_ `0`

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_tool_calls_toolcall_type\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### prompt_logprobs \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs\}

##### ChatCompletionResponseChoiceLogprobs \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content\}

##### ChatCompletionResponseTokenLogprobsTopK \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk\}

###### bytes \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_bytes\}

###### logprob \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_logprob\}

###### token \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_token\}

###### token_id \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_token_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### top_logprobs \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs\}

##### ChatCompletionResponseTokenLogprobs \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs\}

###### bytes \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_bytes\}

###### logprob \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_logprob\}

###### token \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_token\}

###### token_id \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_token_id\}

###### created \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_created\}

_Example:_

```
1702256327
```

###### id \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_id\}

_Example:_

```
cmpl-e5cc70bb28c444948073e77776eb30ef
```

###### model \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_model\}

_Example:_

```
mistral-small-latest
```

###### object \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_object\}

_Example:_

```
chat.completion
```

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### usage \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_usage\}

##### UsageInfo \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_usage_usageinfo\}

###### completion_tokens \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_usage_usageinfo_completion_tokens\}

_Default Value:_ `0`

###### prompt_audio_seconds \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_usage_usageinfo_prompt_audio_seconds\}

###### prompt_tokens \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_usage_usageinfo_prompt_tokens\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompt_tokens_details \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_usage_usageinfo_prompt_tokens_details\}

Token usage details for the prompt.

##### PromptTokensDetails \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_usage_usageinfo_prompt_tokens_details_prompttokensdetails\}

Token usage details for the prompt.

###### audio_tokens \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_usage_usageinfo_prompt_tokens_details_prompttokensdetails_audio_tokens\}

_Default Value:_ `0`

###### cached_tokens \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_usage_usageinfo_prompt_tokens_details_prompttokensdetails_cached_tokens\}

_Default Value:_ `0`

###### service_tier \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_usage_usageinfo_service_tier\}

The service tier at which the request was processed: standard or priority.

###### total_tokens \{#operation-chat_completion_v1_chat_completions_post_responses_200_application-json_usage_usageinfo_total_tokens\}

_Default Value:_ `0`

200 (text/event-stream)

<FrontMatterDisplayType
/>

Successful Response

##### CompletionEvent \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data\}

##### CompletionChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### choices \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices\}

##### CompletionResponseStreamChoice \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### delta \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta\}

##### DeltaMessage \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content\}

##### TextChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_textchunk\}

###### text \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_textchunk_text\}

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### DocumentURLChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_documenturlchunk\}

###### document_name \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_documenturlchunk_document_url\}

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ReferenceChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_referencechunk\}

###### reference_ids \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_referencechunk_reference_ids\}

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_referencechunk_type\}

_Default Value:_ `"reference"`

##### FileChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_filechunk\}

###### file_id \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_filechunk_file_id\}

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_filechunk_type\}

_Default Value:_ `"file"`

##### ThinkChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk\}

###### closed \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_thinking\}

##### TextChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### AudioChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_audiochunk\}

###### input_audio \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_audiochunk_input_audio\}

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_audiochunk_type\}

_Default Value:_ `"input_audio"`

##### ResourceChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_resourcechunk\}

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_resourcechunk_type\}

_Default Value:_ `"resource"`

###### uri \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_resourcechunk_uri\}

##### ResourceLinkChunk \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_resourcelinkchunk\}

###### metadata \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_resourcelinkchunk_metadata\}

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_resourcelinkchunk_type\}

_Default Value:_ `"resource_link"`

###### uri \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_content_resourcelinkchunk_uri\}

###### index \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_index\}

If the completion returns multiple messages, this is to specify which message this delta is for.

###### metadata \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_metadata\}

###### role \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_role\}

###### tool_call_id \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_tool_call_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_calls \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_tool_calls\}

##### ToolCall \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_tool_calls_toolcall\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### function \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_tool_calls_toolcall_function\}

##### FunctionCall \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_tool_calls_toolcall_function_functioncall\}

###### arguments \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_tool_calls_toolcall_function_functioncall_arguments\}

###### name \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_tool_calls_toolcall_function_functioncall_name\}

###### id \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_tool_calls_toolcall_id\}

###### index \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_tool_calls_toolcall_index\}

_Default Value:_ `0`

###### type \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_delta_deltamessage_tool_calls_toolcall_type\}

###### finish_reason \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_finish_reason\}

###### index \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_index\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### logprobs \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_logprobs\}

##### ChatCompletionResponseChoiceLogprobs \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_logprobs_chatcompletionresponsechoicelogprobs\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_logprobs_chatcompletionresponsechoicelogprobs_content\}

##### ChatCompletionResponseTokenLogprobsTopK \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk\}

###### bytes \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_bytes\}

###### logprob \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_logprob\}

###### token \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_token\}

###### token_id \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_token_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### top_logprobs \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs\}

##### ChatCompletionResponseTokenLogprobs \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs\}

###### bytes \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_bytes\}

###### logprob \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_logprob\}

###### token \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_token\}

###### token_id \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_token_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompt_logprobs \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_prompt_logprobs\}

##### ChatCompletionResponseChoiceLogprobs \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content\}

##### ChatCompletionResponseTokenLogprobsTopK \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk\}

###### bytes \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_bytes\}

###### logprob \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_logprob\}

###### token \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_token\}

###### token_id \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_token_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### top_logprobs \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs\}

##### ChatCompletionResponseTokenLogprobs \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs\}

###### bytes \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_bytes\}

###### logprob \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_logprob\}

###### token \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_token\}

###### token_id \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_choices_completionresponsestreamchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_token_id\}

###### created \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_created\}

###### id \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_id\}

###### model \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_model\}

###### object \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_object\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### usage \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_usage\}

##### UsageInfo \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_usage_usageinfo\}

###### completion_tokens \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_usage_usageinfo_completion_tokens\}

_Default Value:_ `0`

###### prompt_audio_seconds \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_usage_usageinfo_prompt_audio_seconds\}

###### prompt_tokens \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_usage_usageinfo_prompt_tokens\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompt_tokens_details \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_usage_usageinfo_prompt_tokens_details\}

Token usage details for the prompt.

##### PromptTokensDetails \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_usage_usageinfo_prompt_tokens_details_prompttokensdetails\}

Token usage details for the prompt.

###### audio_tokens \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_usage_usageinfo_prompt_tokens_details_prompttokensdetails_audio_tokens\}

_Default Value:_ `0`

###### cached_tokens \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_usage_usageinfo_prompt_tokens_details_prompttokensdetails_cached_tokens\}

_Default Value:_ `0`

###### service_tier \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_usage_usageinfo_service_tier\}

The service tier at which the request was processed: standard or priority.

###### total_tokens \{#operation-chat_completion_v1_chat_completions_post_responses_200_text-event-stream_completionevent_data_completionchunk_usage_usageinfo_total_tokens\}

_Default Value:_ `0`
