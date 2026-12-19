# Agents

Source: /api/endpoint/agents

> Agents API.

## Agents Endpoints

Agents API.

### <b>POST</b> /v1/agents/completions \{#operation-agents_completion_v1_agents_completions_post\}

_Agents Completion_

Agents Completion

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.agents.complete({
    messages: [
      {
        role: "user",
        content: "Who is the best French painter? Answer in one short sentence.",
      },
    ],
    responseFormat: {
      type: "text",
    },
    agentId: "<id>",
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

    res = mistral.agents.complete(messages=[
        {
            "role": "user",
            "content": "Who is the best French painter? Answer in one short sentence.",
        },
    ], agent_id="<id>", stream=False, response_format={
        "type": "text",
    })

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/agents/completions \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "agent_id": "ipsum eiusmod",
  "messages": [
    {
      "content": "consequat do"
    }
  ]
}'
```

#### Request Example \{#operation-agents_completion_v1_agents_completions_post_request-examples\}

```json
{
  "agent_id": "ipsum eiusmod",
  "messages": [
    {
      "content": "consequat do"
    }
  ]
}
```

#### Request Body \{#operation-agents_completion_v1_agents_completions_post_request\}

###### agent_id \{#operation-agents_completion_v1_agents_completions_post_request_agent_id\}

The ID of the agent to use for this completion.

###### frequency_penalty \{#operation-agents_completion_v1_agents_completions_post_request_frequency_penalty\}

The `frequency_penalty` penalizes the repetition of words based on their frequency in the generated text. A higher frequency penalty discourages the model from repeating words that have already appeared frequently in the output, promoting diversity and reducing repetition.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### guardrails \{#operation-agents_completion_v1_agents_completions_post_request_guardrails\}

##### GuardrailConfig \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig\}

###### block_on_error \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_block_on_error\}

If true, return HTTP 403 and block request in the event of a server-side error

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v1 \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v1\}

##### ModerationLLMV1Config \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config\}

###### action \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds\}

##### ModerationLLMV1CategoryThresholds \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds\}

###### dangerous_and_criminal_content \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_dangerous_and_criminal_content\}

###### financial \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_health\}

###### law \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_law\}

###### pii \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_pii\}

###### selfharm \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_selfharm\}

###### sexual \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2411"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v2 \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2\}

##### ModerationLLMV2Config \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config\}

###### action \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds\}

##### ModerationLLMV2CategoryThresholds \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds\}

###### criminal \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_criminal\}

###### dangerous \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_dangerous\}

###### financial \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_health\}

###### jailbreaking \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_jailbreaking\}

###### law \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_law\}

###### pii \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_pii\}

###### selfharm \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_selfharm\}

###### sexual \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_completion_v1_agents_completions_post_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2603"`

###### logprobs \{#operation-agents_completion_v1_agents_completions_post_request_logprobs\}

###### max_tokens \{#operation-agents_completion_v1_agents_completions_post_request_max_tokens\}

The maximum number of tokens to generate in the completion. The token count of your prompt plus `max_tokens` cannot exceed the model's context length.

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### messages \{#operation-agents_completion_v1_agents_completions_post_request_messages\}

The prompt(s) to generate completions for, encoded as a list of dict with role and content.

##### SystemMessage \{#operation-agents_completion_v1_agents_completions_post_request_messages_systemmessage\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-agents_completion_v1_agents_completions_post_request_messages_systemmessage_content\}

##### TextChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_systemmessage_content_textchunk\}

###### text \{#operation-agents_completion_v1_agents_completions_post_request_messages_systemmessage_content_textchunk_text\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_systemmessage_content_textchunk_type\}

_Default Value:_ `"text"`

##### ThinkChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_systemmessage_content_thinkchunk\}

###### closed \{#operation-agents_completion_v1_agents_completions_post_request_messages_systemmessage_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-agents_completion_v1_agents_completions_post_request_messages_systemmessage_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-agents_completion_v1_agents_completions_post_request_messages_systemmessage_content_thinkchunk_thinking\}

##### TextChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_systemmessage_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-agents_completion_v1_agents_completions_post_request_messages_systemmessage_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_systemmessage_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_systemmessage_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-agents_completion_v1_agents_completions_post_request_messages_systemmessage_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-agents_completion_v1_agents_completions_post_request_messages_systemmessage_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-agents_completion_v1_agents_completions_post_request_messages_systemmessage_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-agents_completion_v1_agents_completions_post_request_messages_systemmessage_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_systemmessage_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_completion_v1_agents_completions_post_request_messages_systemmessage_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_systemmessage_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-agents_completion_v1_agents_completions_post_request_messages_systemmessage_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_systemmessage_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_systemmessage_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

###### role \{#operation-agents_completion_v1_agents_completions_post_request_messages_systemmessage_role\}

_Default Value:_ `"system"`

##### UserMessage \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content\}

##### TextChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_textchunk\}

###### text \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_textchunk_text\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### DocumentURLChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_documenturlchunk\}

###### document_name \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_documenturlchunk_document_url\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ReferenceChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_referencechunk\}

###### reference_ids \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_referencechunk_reference_ids\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_referencechunk_type\}

_Default Value:_ `"reference"`

##### FileChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_filechunk\}

###### file_id \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_filechunk_file_id\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_filechunk_type\}

_Default Value:_ `"file"`

##### ThinkChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_thinkchunk\}

###### closed \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_thinkchunk_thinking\}

##### TextChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### AudioChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_audiochunk\}

###### input_audio \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_audiochunk_input_audio\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_audiochunk_type\}

_Default Value:_ `"input_audio"`

##### ResourceChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_resourcechunk\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_resourcechunk_type\}

_Default Value:_ `"resource"`

###### uri \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_resourcechunk_uri\}

##### ResourceLinkChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_resourcelinkchunk\}

###### metadata \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_resourcelinkchunk_metadata\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_resourcelinkchunk_type\}

_Default Value:_ `"resource_link"`

###### uri \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_content_resourcelinkchunk_uri\}

###### role \{#operation-agents_completion_v1_agents_completions_post_request_messages_usermessage_role\}

_Default Value:_ `"user"`

##### AssistantMessage \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content\}

##### TextChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_textchunk\}

###### text \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_textchunk_text\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### DocumentURLChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_documenturlchunk\}

###### document_name \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_documenturlchunk_document_url\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ReferenceChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_referencechunk\}

###### reference_ids \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_referencechunk_reference_ids\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_referencechunk_type\}

_Default Value:_ `"reference"`

##### FileChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_filechunk\}

###### file_id \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_filechunk_file_id\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_filechunk_type\}

_Default Value:_ `"file"`

##### ThinkChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_thinkchunk\}

###### closed \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_thinkchunk_thinking\}

##### TextChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### AudioChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_audiochunk\}

###### input_audio \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_audiochunk_input_audio\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_audiochunk_type\}

_Default Value:_ `"input_audio"`

##### ResourceChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_resourcechunk\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_resourcechunk_type\}

_Default Value:_ `"resource"`

###### uri \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_resourcechunk_uri\}

##### ResourceLinkChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_resourcelinkchunk\}

###### metadata \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_resourcelinkchunk_metadata\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_resourcelinkchunk_type\}

_Default Value:_ `"resource_link"`

###### uri \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_content_resourcelinkchunk_uri\}

###### prefix \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_prefix\}

Set this to `true` when adding an assistant message as prefix to condition the model response. The role of the prefix message is to force the model to start its answer by the content of the message.

_Default Value:_ `false`

###### role \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_role\}

_Default Value:_ `"assistant"`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tool_calls \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_tool_calls\}

##### ToolCall \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_tool_calls_toolcall\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### function \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_tool_calls_toolcall_function\}

##### FunctionCall \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_tool_calls_toolcall_function_functioncall\}

###### arguments \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_tool_calls_toolcall_function_functioncall_arguments\}

###### name \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_tool_calls_toolcall_function_functioncall_name\}

###### id \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_tool_calls_toolcall_id\}

###### index \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_tool_calls_toolcall_index\}

_Default Value:_ `0`

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_assistantmessage_tool_calls_toolcall_type\}

##### ToolMessage \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content\}

##### TextChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_textchunk\}

###### text \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_textchunk_text\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### DocumentURLChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_documenturlchunk\}

###### document_name \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_documenturlchunk_document_url\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ReferenceChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_referencechunk\}

###### reference_ids \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_referencechunk_reference_ids\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_referencechunk_type\}

_Default Value:_ `"reference"`

##### FileChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_filechunk\}

###### file_id \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_filechunk_file_id\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_filechunk_type\}

_Default Value:_ `"file"`

##### ThinkChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_thinkchunk\}

###### closed \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_thinkchunk_thinking\}

##### TextChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### AudioChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_audiochunk\}

###### input_audio \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_audiochunk_input_audio\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_audiochunk_type\}

_Default Value:_ `"input_audio"`

##### ResourceChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_resourcechunk\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_resourcechunk_type\}

_Default Value:_ `"resource"`

###### uri \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_resourcechunk_uri\}

##### ResourceLinkChunk \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_resourcelinkchunk\}

###### metadata \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_resourcelinkchunk_metadata\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_resourcelinkchunk_type\}

_Default Value:_ `"resource_link"`

###### uri \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_content_resourcelinkchunk_uri\}

###### name \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_name\}

###### role \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_role\}

_Default Value:_ `"tool"`

###### tool_call_id \{#operation-agents_completion_v1_agents_completions_post_request_messages_toolmessage_tool_call_id\}

###### metadata \{#operation-agents_completion_v1_agents_completions_post_request_metadata\}

###### min_tokens \{#operation-agents_completion_v1_agents_completions_post_request_min_tokens\}

###### n \{#operation-agents_completion_v1_agents_completions_post_request_n\}

Number of completions to return for each request, input tokens are only billed once.

###### parallel_tool_calls \{#operation-agents_completion_v1_agents_completions_post_request_parallel_tool_calls\}

_Default Value:_ `true`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### prediction \{#operation-agents_completion_v1_agents_completions_post_request_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

##### Prediction \{#operation-agents_completion_v1_agents_completions_post_request_prediction_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

###### content \{#operation-agents_completion_v1_agents_completions_post_request_prediction_prediction_content\}

_Default Value:_ `""`

###### type \{#operation-agents_completion_v1_agents_completions_post_request_prediction_prediction_type\}

_Default Value:_ `"content"`

###### presence_penalty \{#operation-agents_completion_v1_agents_completions_post_request_presence_penalty\}

The `presence_penalty` determines how much the model penalizes the repetition of words or phrases. A higher presence penalty encourages the model to use a wider variety of words and phrases, making the output more diverse and creative.

###### prompt_cache_key \{#operation-agents_completion_v1_agents_completions_post_request_prompt_cache_key\}

###### prompt_logprobs \{#operation-agents_completion_v1_agents_completions_post_request_prompt_logprobs\}

###### prompt_mode \{#operation-agents_completion_v1_agents_completions_post_request_prompt_mode\}

Available options to the prompt_mode argument on the chat completion endpoint.
Values represent high-level intent. Assignment to actual SPs is handled internally.
System prompt may include knowledge cutoff date, model capabilities, tone to use, safety guidelines, etc.

###### random_seed \{#operation-agents_completion_v1_agents_completions_post_request_random_seed\}

The seed to use for random sampling. If set, different calls will generate deterministic results.

###### reasoning_effort \{#operation-agents_completion_v1_agents_completions_post_request_reasoning_effort\}

###### repetition_penalty \{#operation-agents_completion_v1_agents_completions_post_request_repetition_penalty\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### response_format \{#operation-agents_completion_v1_agents_completions_post_request_response_format\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

##### ResponseFormat \{#operation-agents_completion_v1_agents_completions_post_request_response_format_responseformat\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### json_schema \{#operation-agents_completion_v1_agents_completions_post_request_response_format_responseformat_json_schema\}

##### JsonSchema \{#operation-agents_completion_v1_agents_completions_post_request_response_format_responseformat_json_schema_jsonschema\}

###### description \{#operation-agents_completion_v1_agents_completions_post_request_response_format_responseformat_json_schema_jsonschema_description\}

###### name \{#operation-agents_completion_v1_agents_completions_post_request_response_format_responseformat_json_schema_jsonschema_name\}

###### schema_definition \{#operation-agents_completion_v1_agents_completions_post_request_response_format_responseformat_json_schema_jsonschema_schema_definition\}

###### strict \{#operation-agents_completion_v1_agents_completions_post_request_response_format_responseformat_json_schema_jsonschema_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_completion_v1_agents_completions_post_request_response_format_responseformat_type\}

###### service_tier \{#operation-agents_completion_v1_agents_completions_post_request_service_tier\}

Use auto to request priority capacity with standard fallback. Use priority or fast to require priority capacity. No entitlement returns 403, exhausted priority limits return 429, and unavailable priority service returns 503. Priority requires an enabled model and an available allocation. Use standard_only to request standard capacity. An omitted field selects standard capacity, unless the customer is configured to default to auto.

###### stop \{#operation-agents_completion_v1_agents_completions_post_request_stop\}

Stop generation if this token is detected. Or if one of these tokens is detected when providing an array

###### stream \{#operation-agents_completion_v1_agents_completions_post_request_stream\}

Whether to stream back partial progress. If set, tokens will be sent as data-only server-side events as they become available, with the stream terminated by a data: [DONE] message. Otherwise, the server will hold the request open until the timeout or until completion, with the response containing the full result as JSON.

_Default Value:_ `false`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tool_choice \{#operation-agents_completion_v1_agents_completions_post_request_tool_choice\}

##### NamedToolChoice \{#operation-agents_completion_v1_agents_completions_post_request_tool_choice_namedtoolchoice\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### function \{#operation-agents_completion_v1_agents_completions_post_request_tool_choice_namedtoolchoice_function\}

this restriction of `Function` is used to select a specific function to call

##### FunctionName \{#operation-agents_completion_v1_agents_completions_post_request_tool_choice_namedtoolchoice_function_functionname\}

this restriction of `Function` is used to select a specific function to call

###### name \{#operation-agents_completion_v1_agents_completions_post_request_tool_choice_namedtoolchoice_function_functionname_name\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_tool_choice_namedtoolchoice_type\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-agents_completion_v1_agents_completions_post_request_tools\}

##### Tool \{#operation-agents_completion_v1_agents_completions_post_request_tools_tool\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### function \{#operation-agents_completion_v1_agents_completions_post_request_tools_tool_function\}

##### Function \{#operation-agents_completion_v1_agents_completions_post_request_tools_tool_function_function\}

###### description \{#operation-agents_completion_v1_agents_completions_post_request_tools_tool_function_function_description\}

_Default Value:_ `""`

###### name \{#operation-agents_completion_v1_agents_completions_post_request_tools_tool_function_function_name\}

###### parameters \{#operation-agents_completion_v1_agents_completions_post_request_tools_tool_function_function_parameters\}

###### strict \{#operation-agents_completion_v1_agents_completions_post_request_tools_tool_function_function_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_completion_v1_agents_completions_post_request_tools_tool_type\}

##### ImageGenerationTool \{#operation-agents_completion_v1_agents_completions_post_request_tools_imagegenerationtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_completion_v1_agents_completions_post_request_tools_imagegenerationtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_completion_v1_agents_completions_post_request_tools_imagegenerationtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_completion_v1_agents_completions_post_request_tools_imagegenerationtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_completion_v1_agents_completions_post_request_tools_imagegenerationtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_completion_v1_agents_completions_post_request_tools_imagegenerationtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_tools_imagegenerationtool_type\}

_Default Value:_ `"image_generation"`

##### DocumentLibraryTool \{#operation-agents_completion_v1_agents_completions_post_request_tools_documentlibrarytool\}

###### library_ids \{#operation-agents_completion_v1_agents_completions_post_request_tools_documentlibrarytool_library_ids\}

Ids of the library in which to search.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_completion_v1_agents_completions_post_request_tools_documentlibrarytool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_completion_v1_agents_completions_post_request_tools_documentlibrarytool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_completion_v1_agents_completions_post_request_tools_documentlibrarytool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_completion_v1_agents_completions_post_request_tools_documentlibrarytool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_completion_v1_agents_completions_post_request_tools_documentlibrarytool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_tools_documentlibrarytool_type\}

_Default Value:_ `"document_library"`

##### CustomConnector \{#operation-agents_completion_v1_agents_completions_post_request_tools_customconnector\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### authorization \{#operation-agents_completion_v1_agents_completions_post_request_tools_customconnector_authorization\}

Deprecated: per-request connector credentials will be removed. Authenticate the connector through the Connectors API instead.

##### OAuth2TokenAuth \{#operation-agents_completion_v1_agents_completions_post_request_tools_customconnector_authorization_oauth2tokenauth\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_tools_customconnector_authorization_oauth2tokenauth_type\}

_Default Value:_ `"oauth2-token"`

###### value \{#operation-agents_completion_v1_agents_completions_post_request_tools_customconnector_authorization_oauth2tokenauth_value\}

##### APIKeyAuth \{#operation-agents_completion_v1_agents_completions_post_request_tools_customconnector_authorization_apikeyauth\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_tools_customconnector_authorization_apikeyauth_type\}

_Default Value:_ `"api-key"`

###### value \{#operation-agents_completion_v1_agents_completions_post_request_tools_customconnector_authorization_apikeyauth_value\}

###### connector_id \{#operation-agents_completion_v1_agents_completions_post_request_tools_customconnector_connector_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_completion_v1_agents_completions_post_request_tools_customconnector_tool_configuration\}

##### ToolConfiguration \{#operation-agents_completion_v1_agents_completions_post_request_tools_customconnector_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_completion_v1_agents_completions_post_request_tools_customconnector_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_completion_v1_agents_completions_post_request_tools_customconnector_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_completion_v1_agents_completions_post_request_tools_customconnector_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_completion_v1_agents_completions_post_request_tools_customconnector_type\}

_Default Value:_ `"connector"`

###### top_k \{#operation-agents_completion_v1_agents_completions_post_request_top_k\}

###### top_logprobs \{#operation-agents_completion_v1_agents_completions_post_request_top_logprobs\}

###### top_prompt_logprobs \{#operation-agents_completion_v1_agents_completions_post_request_top_prompt_logprobs\}

#### Responses Examples \{#operation-agents_completion_v1_agents_completions_post_responses-examples\}

200

```json
{
  "id": "cf79f7daaee244b1a0ae5c7b1444424a",
  "object": "chat.completion",
  "model": "mistral-medium-latest",
  "usage": {
    "prompt_tokens": 24,
    "completion_tokens": 27,
    "total_tokens": 51,
    "prompt_audio_seconds": {}
  },
  "created": 1759500534,
  "choices": [
    {
      "index": 0,
      "message": {
        "content": "Arrr, the scallywag Claude Monet be the finest French painter to ever splash colors on a canvas, savvy?",
        "tool_calls": null,
        "prefix": false,
        "role": "assistant"
      },
      "finish_reason": "stop"
    }
  ]
}
```

#### Responses \{#operation-agents_completion_v1_agents_completions_post_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### choices \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices\}

##### ChatCompletionChoice \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice\}

###### finish_reason \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_finish_reason\}

_Example:_

```
stop
```

###### index \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_index\}

_Example:_

```
0
```

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### logprobs \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs\}

##### ChatCompletionResponseChoiceLogprobs \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content\}

##### ChatCompletionResponseTokenLogprobsTopK \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk\}

###### bytes \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_bytes\}

###### logprob \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_logprob\}

###### token \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_token\}

###### token_id \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_token_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### top_logprobs \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs\}

##### ChatCompletionResponseTokenLogprobs \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs\}

###### bytes \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_bytes\}

###### logprob \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_logprob\}

###### token \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_token\}

###### token_id \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_token_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### message \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message\}

##### AssistantMessage \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content\}

##### TextChunk \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_textchunk\}

###### text \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_textchunk_text\}

###### type \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### DocumentURLChunk \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_documenturlchunk\}

###### document_name \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_documenturlchunk_document_url\}

###### type \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ReferenceChunk \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_referencechunk\}

###### reference_ids \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_referencechunk_reference_ids\}

###### type \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_referencechunk_type\}

_Default Value:_ `"reference"`

##### FileChunk \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_filechunk\}

###### file_id \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_filechunk_file_id\}

###### type \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_filechunk_type\}

_Default Value:_ `"file"`

##### ThinkChunk \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk\}

###### closed \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking\}

##### TextChunk \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### AudioChunk \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_audiochunk\}

###### input_audio \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_audiochunk_input_audio\}

###### type \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_audiochunk_type\}

_Default Value:_ `"input_audio"`

##### ResourceChunk \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_resourcechunk\}

###### type \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_resourcechunk_type\}

_Default Value:_ `"resource"`

###### uri \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_resourcechunk_uri\}

##### ResourceLinkChunk \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_resourcelinkchunk\}

###### metadata \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_resourcelinkchunk_metadata\}

###### type \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_resourcelinkchunk_type\}

_Default Value:_ `"resource_link"`

###### uri \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_content_resourcelinkchunk_uri\}

###### prefix \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_prefix\}

Set this to `true` when adding an assistant message as prefix to condition the model response. The role of the prefix message is to force the model to start its answer by the content of the message.

_Default Value:_ `false`

###### role \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_role\}

_Default Value:_ `"assistant"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_calls \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_tool_calls\}

##### ToolCall \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_tool_calls_toolcall\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### function \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_tool_calls_toolcall_function\}

##### FunctionCall \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_tool_calls_toolcall_function_functioncall\}

###### arguments \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_tool_calls_toolcall_function_functioncall_arguments\}

###### name \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_tool_calls_toolcall_function_functioncall_name\}

###### id \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_tool_calls_toolcall_id\}

###### index \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_tool_calls_toolcall_index\}

_Default Value:_ `0`

###### type \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_message_assistantmessage_tool_calls_toolcall_type\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### messages \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages\}

##### DeltaMessage \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content\}

##### TextChunk \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_textchunk\}

###### text \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_textchunk_text\}

###### type \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### DocumentURLChunk \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_documenturlchunk\}

###### document_name \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_documenturlchunk_document_url\}

###### type \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ReferenceChunk \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_referencechunk\}

###### reference_ids \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_referencechunk_reference_ids\}

###### type \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_referencechunk_type\}

_Default Value:_ `"reference"`

##### FileChunk \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_filechunk\}

###### file_id \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_filechunk_file_id\}

###### type \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_filechunk_type\}

_Default Value:_ `"file"`

##### ThinkChunk \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk\}

###### closed \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking\}

##### TextChunk \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### AudioChunk \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_audiochunk\}

###### input_audio \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_audiochunk_input_audio\}

###### type \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_audiochunk_type\}

_Default Value:_ `"input_audio"`

##### ResourceChunk \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_resourcechunk\}

###### type \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_resourcechunk_type\}

_Default Value:_ `"resource"`

###### uri \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_resourcechunk_uri\}

##### ResourceLinkChunk \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_resourcelinkchunk\}

###### metadata \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_resourcelinkchunk_metadata\}

###### type \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_resourcelinkchunk_type\}

_Default Value:_ `"resource_link"`

###### uri \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_content_resourcelinkchunk_uri\}

###### index \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_index\}

If the completion returns multiple messages, this is to specify which message this delta is for.

###### metadata \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_metadata\}

###### role \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_role\}

###### tool_call_id \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_tool_call_id\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tool_calls \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_tool_calls\}

##### ToolCall \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_tool_calls_toolcall\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### function \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_tool_calls_toolcall_function\}

##### FunctionCall \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_tool_calls_toolcall_function_functioncall\}

###### arguments \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_tool_calls_toolcall_function_functioncall_arguments\}

###### name \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_tool_calls_toolcall_function_functioncall_name\}

###### id \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_tool_calls_toolcall_id\}

###### index \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_tool_calls_toolcall_index\}

_Default Value:_ `0`

###### type \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_messages_deltamessage_tool_calls_toolcall_type\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### prompt_logprobs \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs\}

##### ChatCompletionResponseChoiceLogprobs \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content\}

##### ChatCompletionResponseTokenLogprobsTopK \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk\}

###### bytes \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_bytes\}

###### logprob \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_logprob\}

###### token \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_token\}

###### token_id \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_token_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### top_logprobs \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs\}

##### ChatCompletionResponseTokenLogprobs \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs\}

###### bytes \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_bytes\}

###### logprob \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_logprob\}

###### token \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_token\}

###### token_id \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_choices_chatcompletionchoice_prompt_logprobs_chatcompletionresponsechoicelogprobs_content_chatcompletionresponsetokenlogprobstopk_top_logprobs_chatcompletionresponsetokenlogprobs_token_id\}

###### created \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_created\}

_Example:_

```
1702256327
```

###### id \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_id\}

_Example:_

```
cmpl-e5cc70bb28c444948073e77776eb30ef
```

###### model \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_model\}

_Example:_

```
mistral-small-latest
```

###### object \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_object\}

_Example:_

```
chat.completion
```

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### usage \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_usage\}

##### UsageInfo \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_usage_usageinfo\}

###### completion_tokens \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_usage_usageinfo_completion_tokens\}

_Default Value:_ `0`

###### prompt_audio_seconds \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_usage_usageinfo_prompt_audio_seconds\}

###### prompt_tokens \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_usage_usageinfo_prompt_tokens\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompt_tokens_details \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_usage_usageinfo_prompt_tokens_details\}

Token usage details for the prompt.

##### PromptTokensDetails \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_usage_usageinfo_prompt_tokens_details_prompttokensdetails\}

Token usage details for the prompt.

###### audio_tokens \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_usage_usageinfo_prompt_tokens_details_prompttokensdetails_audio_tokens\}

_Default Value:_ `0`

###### cached_tokens \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_usage_usageinfo_prompt_tokens_details_prompttokensdetails_cached_tokens\}

_Default Value:_ `0`

###### service_tier \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_usage_usageinfo_service_tier\}

The service tier at which the request was processed: standard or priority.

###### total_tokens \{#operation-agents_completion_v1_agents_completions_post_responses_200_application-json_usage_usageinfo_total_tokens\}

_Default Value:_ `0`
