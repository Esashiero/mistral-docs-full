# Beta Conversations

Source: /api/endpoint/beta/conversations

> (beta) Conversations API

## Beta Conversations Endpoints

(beta) Conversations API

### <b>GET</b> /v1/conversations \{#operation-agents_api_v1_conversations_list\}

_List all created conversations._

Retrieve a list of conversation entities sorted by creation time.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.conversations.list({});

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

    res = mistral.beta.conversations.list(page=0, page_size=100)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/conversations \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-agents_api_v1_conversations_list_parameters\}

###### page \{#operation-agents_api_v1_conversations_list_parameters_page\}

###### page_size \{#operation-agents_api_v1_conversations_list_parameters_page_size\}

###### metadata \{#operation-agents_api_v1_conversations_list_parameters_metadata\}

#### Responses Examples \{#operation-agents_api_v1_conversations_list_responses-examples\}

200

```json
[
  {
    "created_at": "2025-10-07T20:56:01.974Z",
    "id": "ipsum eiusmod",
    "model": "consequat do",
    "updated_at": "2025-10-07T20:56:01.974Z"
  }
]
```

#### Responses \{#operation-agents_api_v1_conversations_list_responses\}

200

<FrontMatterDisplayType
/>

Successful Response

##### ModelConversation \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### completion_args \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_completion_args\}

White-listed arguments from the completion API

##### CompletionArgs \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_completion_args_completionargs\}

White-listed arguments from the completion API

###### frequency_penalty \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_completion_args_completionargs_frequency_penalty\}

###### max_tokens \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_completion_args_completionargs_max_tokens\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prediction \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_completion_args_completionargs_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

##### Prediction \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_completion_args_completionargs_prediction_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

###### content \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_completion_args_completionargs_prediction_prediction_content\}

_Default Value:_ `""`

###### type \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_completion_args_completionargs_prediction_prediction_type\}

_Default Value:_ `"content"`

###### presence_penalty \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_completion_args_completionargs_presence_penalty\}

###### random_seed \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_completion_args_completionargs_random_seed\}

###### reasoning_effort \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_completion_args_completionargs_reasoning_effort\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### response_format \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_completion_args_completionargs_response_format\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

##### ResponseFormat \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_completion_args_completionargs_response_format_responseformat\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### json_schema \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_completion_args_completionargs_response_format_responseformat_json_schema\}

##### JsonSchema \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema\}

###### description \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_description\}

###### name \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_name\}

###### schema_definition \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_schema_definition\}

###### strict \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_completion_args_completionargs_response_format_responseformat_type\}

###### stop \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_completion_args_completionargs_stop\}

###### temperature \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_completion_args_completionargs_temperature\}

###### tool_choice \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_completion_args_completionargs_tool_choice\}

###### top_p \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_completion_args_completionargs_top_p\}

###### created_at \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_created_at\}

###### description \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_description\}

Description of the what the conversation is about.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### guardrails \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails\}

##### GuardrailConfig \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig\}

###### block_on_error \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_block_on_error\}

If true, return HTTP 403 and block request in the event of a server-side error

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v1 \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v1\}

##### ModerationLLMV1Config \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config\}

###### action \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds\}

##### ModerationLLMV1CategoryThresholds \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds\}

###### dangerous_and_criminal_content \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_dangerous_and_criminal_content\}

###### financial \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_health\}

###### law \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_law\}

###### pii \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_pii\}

###### selfharm \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_selfharm\}

###### sexual \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2411"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v2 \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2\}

##### ModerationLLMV2Config \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config\}

###### action \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds\}

##### ModerationLLMV2CategoryThresholds \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds\}

###### criminal \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_criminal\}

###### dangerous \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_dangerous\}

###### financial \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_health\}

###### jailbreaking \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_jailbreaking\}

###### law \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_law\}

###### pii \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_pii\}

###### selfharm \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_selfharm\}

###### sexual \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2603"`

###### id \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_id\}

###### instructions \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_instructions\}

Instruction prompt the model will follow during the conversation.

###### metadata \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_metadata\}

Custom metadata for the conversation.

###### model \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_model\}

###### name \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_name\}

Name given to the conversation.

###### object \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_object\}

_Default Value:_ `"conversation"`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools\}

List of tools which are available to the model during the conversation.

##### FunctionTool \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_functiontool\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### function \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_functiontool_function\}

##### Function \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_functiontool_function_function\}

###### description \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_functiontool_function_function_description\}

_Default Value:_ `""`

###### name \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_functiontool_function_function_name\}

###### parameters \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_functiontool_function_function_parameters\}

###### strict \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_functiontool_function_function_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_functiontool_type\}

_Default Value:_ `"function"`

##### WebSearchTool \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_websearchtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_websearchtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_websearchtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_websearchtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_websearchtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_websearchtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_websearchtool_type\}

_Default Value:_ `"web_search"`

##### WebSearchPremiumTool \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_websearchpremiumtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_websearchpremiumtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_websearchpremiumtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_websearchpremiumtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_websearchpremiumtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_websearchpremiumtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_websearchpremiumtool_type\}

_Default Value:_ `"web_search_premium"`

##### CodeInterpreterTool \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_codeinterpretertool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_codeinterpretertool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_codeinterpretertool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_codeinterpretertool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_codeinterpretertool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_codeinterpretertool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_codeinterpretertool_type\}

_Default Value:_ `"code_interpreter"`

##### ImageGenerationTool \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_imagegenerationtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_imagegenerationtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_imagegenerationtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_imagegenerationtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_imagegenerationtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_imagegenerationtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_imagegenerationtool_type\}

_Default Value:_ `"image_generation"`

##### DocumentLibraryTool \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_documentlibrarytool\}

###### library_ids \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_documentlibrarytool_library_ids\}

Ids of the library in which to search.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_documentlibrarytool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_documentlibrarytool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_documentlibrarytool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_documentlibrarytool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_documentlibrarytool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_documentlibrarytool_type\}

_Default Value:_ `"document_library"`

##### CustomConnector \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_customconnector\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### authorization \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_customconnector_authorization\}

Deprecated: per-request connector credentials will be removed. Authenticate the connector through the Connectors API instead.

##### OAuth2TokenAuth \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_customconnector_authorization_oauth2tokenauth\}

###### type \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_customconnector_authorization_oauth2tokenauth_type\}

_Default Value:_ `"oauth2-token"`

###### value \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_customconnector_authorization_oauth2tokenauth_value\}

##### APIKeyAuth \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_customconnector_authorization_apikeyauth\}

###### type \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_customconnector_authorization_apikeyauth_type\}

_Default Value:_ `"api-key"`

###### value \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_customconnector_authorization_apikeyauth_value\}

###### connector_id \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_customconnector_connector_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_customconnector_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_customconnector_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_customconnector_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_customconnector_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_customconnector_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_tools_customconnector_type\}

_Default Value:_ `"connector"`

###### updated_at \{#operation-agents_api_v1_conversations_list_responses_200_application-json_modelconversation_updated_at\}

##### AgentConversation \{#operation-agents_api_v1_conversations_list_responses_200_application-json_agentconversation\}

###### agent_id \{#operation-agents_api_v1_conversations_list_responses_200_application-json_agentconversation_agent_id\}

###### agent_version \{#operation-agents_api_v1_conversations_list_responses_200_application-json_agentconversation_agent_version\}

###### created_at \{#operation-agents_api_v1_conversations_list_responses_200_application-json_agentconversation_created_at\}

###### description \{#operation-agents_api_v1_conversations_list_responses_200_application-json_agentconversation_description\}

Description of the what the conversation is about.

###### id \{#operation-agents_api_v1_conversations_list_responses_200_application-json_agentconversation_id\}

###### metadata \{#operation-agents_api_v1_conversations_list_responses_200_application-json_agentconversation_metadata\}

Custom metadata for the conversation.

###### name \{#operation-agents_api_v1_conversations_list_responses_200_application-json_agentconversation_name\}

Name given to the conversation.

###### object \{#operation-agents_api_v1_conversations_list_responses_200_application-json_agentconversation_object\}

_Default Value:_ `"conversation"`

###### updated_at \{#operation-agents_api_v1_conversations_list_responses_200_application-json_agentconversation_updated_at\}

### <b>POST</b> /v1/conversations \{#operation-agents_api_v1_conversations_start\}

_Create a conversation and append entries to it._

Create a new conversation, using a base model or an agent and append entries. Completion and tool executions are run and the response is appended to the conversation.Use the returned conversation_id to continue the conversation.

TypeScript

```typescript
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

```

Python

```python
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

```

cURL

```curl
curl https://api.mistral.ai/v1/conversations \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "inputs": "ipsum eiusmod"
}'
```

#### Request Example \{#operation-agents_api_v1_conversations_start_request-examples\}

```json
{
  "inputs": "ipsum eiusmod"
}
```

#### Request Body \{#operation-agents_api_v1_conversations_start_request\}

###### agent_id \{#operation-agents_api_v1_conversations_start_request_agent_id\}

###### agent_version \{#operation-agents_api_v1_conversations_start_request_agent_version\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### completion_args \{#operation-agents_api_v1_conversations_start_request_completion_args\}

White-listed arguments from the completion API

##### CompletionArgs \{#operation-agents_api_v1_conversations_start_request_completion_args_completionargs\}

White-listed arguments from the completion API

###### frequency_penalty \{#operation-agents_api_v1_conversations_start_request_completion_args_completionargs_frequency_penalty\}

###### max_tokens \{#operation-agents_api_v1_conversations_start_request_completion_args_completionargs_max_tokens\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prediction \{#operation-agents_api_v1_conversations_start_request_completion_args_completionargs_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

##### Prediction \{#operation-agents_api_v1_conversations_start_request_completion_args_completionargs_prediction_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

###### content \{#operation-agents_api_v1_conversations_start_request_completion_args_completionargs_prediction_prediction_content\}

_Default Value:_ `""`

###### type \{#operation-agents_api_v1_conversations_start_request_completion_args_completionargs_prediction_prediction_type\}

_Default Value:_ `"content"`

###### presence_penalty \{#operation-agents_api_v1_conversations_start_request_completion_args_completionargs_presence_penalty\}

###### random_seed \{#operation-agents_api_v1_conversations_start_request_completion_args_completionargs_random_seed\}

###### reasoning_effort \{#operation-agents_api_v1_conversations_start_request_completion_args_completionargs_reasoning_effort\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### response_format \{#operation-agents_api_v1_conversations_start_request_completion_args_completionargs_response_format\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

##### ResponseFormat \{#operation-agents_api_v1_conversations_start_request_completion_args_completionargs_response_format_responseformat\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### json_schema \{#operation-agents_api_v1_conversations_start_request_completion_args_completionargs_response_format_responseformat_json_schema\}

##### JsonSchema \{#operation-agents_api_v1_conversations_start_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema\}

###### description \{#operation-agents_api_v1_conversations_start_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_description\}

###### name \{#operation-agents_api_v1_conversations_start_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_name\}

###### schema_definition \{#operation-agents_api_v1_conversations_start_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_schema_definition\}

###### strict \{#operation-agents_api_v1_conversations_start_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_api_v1_conversations_start_request_completion_args_completionargs_response_format_responseformat_type\}

###### stop \{#operation-agents_api_v1_conversations_start_request_completion_args_completionargs_stop\}

###### temperature \{#operation-agents_api_v1_conversations_start_request_completion_args_completionargs_temperature\}

###### tool_choice \{#operation-agents_api_v1_conversations_start_request_completion_args_completionargs_tool_choice\}

###### top_p \{#operation-agents_api_v1_conversations_start_request_completion_args_completionargs_top_p\}

###### description \{#operation-agents_api_v1_conversations_start_request_description\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### guardrails \{#operation-agents_api_v1_conversations_start_request_guardrails\}

##### GuardrailConfig \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig\}

###### block_on_error \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_block_on_error\}

If true, return HTTP 403 and block request in the event of a server-side error

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v1 \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v1\}

##### ModerationLLMV1Config \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config\}

###### action \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds\}

##### ModerationLLMV1CategoryThresholds \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds\}

###### dangerous_and_criminal_content \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_dangerous_and_criminal_content\}

###### financial \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_health\}

###### law \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_law\}

###### pii \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_pii\}

###### selfharm \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_selfharm\}

###### sexual \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2411"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v2 \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v2\}

##### ModerationLLMV2Config \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config\}

###### action \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds\}

##### ModerationLLMV2CategoryThresholds \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds\}

###### criminal \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_criminal\}

###### dangerous \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_dangerous\}

###### financial \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_health\}

###### jailbreaking \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_jailbreaking\}

###### law \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_law\}

###### pii \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_pii\}

###### selfharm \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_selfharm\}

###### sexual \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_api_v1_conversations_start_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2603"`

###### handoff_execution \{#operation-agents_api_v1_conversations_start_request_handoff_execution\}

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### inputs \{#operation-agents_api_v1_conversations_start_request_inputs\}

##### MessageInputEntry \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry\}

Representation of an input message inside the conversation.

###### completed_at \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_completed_at\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content\}

##### TextChunk \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_textchunk\}

###### text \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### ToolFileChunk \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_toolfilechunk\}

###### file_id \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_toolfilechunk_file_id\}

###### file_name \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_toolfilechunk_file_name\}

###### file_type \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_toolfilechunk_file_type\}

###### tool \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_toolfilechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_toolfilechunk_type\}

_Default Value:_ `"tool_file"`

##### DocumentURLChunk \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_documenturlchunk\}

###### document_name \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_documenturlchunk_document_url\}

###### type \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ThinkChunk \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_thinkchunk\}

###### closed \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_thinkchunk_thinking\}

##### TextChunk \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

###### created_at \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_id\}

###### object \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_object\}

_Default Value:_ `"entry"`

###### prefix \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_prefix\}

_Default Value:_ `false`

###### role \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_role\}

###### type \{#operation-agents_api_v1_conversations_start_request_inputs_messageinputentry_type\}

_Default Value:_ `"message.input"`

##### MessageOutputEntry \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry\}

###### agent_id \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_agent_id\}

###### completed_at \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_completed_at\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content\}

##### TextChunk \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_textchunk\}

###### text \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### ToolFileChunk \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_toolfilechunk\}

###### file_id \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_toolfilechunk_file_id\}

###### file_name \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_toolfilechunk_file_name\}

###### file_type \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_toolfilechunk_file_type\}

###### tool \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_toolfilechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_toolfilechunk_type\}

_Default Value:_ `"tool_file"`

##### DocumentURLChunk \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_documenturlchunk\}

###### document_name \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_documenturlchunk_document_url\}

###### type \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ThinkChunk \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_thinkchunk\}

###### closed \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_thinkchunk_thinking\}

##### TextChunk \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_content_toolreferencechunk_url\}

###### created_at \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_id\}

###### model \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_model\}

###### object \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_object\}

_Default Value:_ `"entry"`

###### role \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_role\}

_Default Value:_ `"assistant"`

###### type \{#operation-agents_api_v1_conversations_start_request_inputs_messageoutputentry_type\}

_Default Value:_ `"message.output"`

##### FunctionResultEntry \{#operation-agents_api_v1_conversations_start_request_inputs_functionresultentry\}

###### completed_at \{#operation-agents_api_v1_conversations_start_request_inputs_functionresultentry_completed_at\}

###### created_at \{#operation-agents_api_v1_conversations_start_request_inputs_functionresultentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_start_request_inputs_functionresultentry_id\}

###### object \{#operation-agents_api_v1_conversations_start_request_inputs_functionresultentry_object\}

_Default Value:_ `"entry"`

###### result \{#operation-agents_api_v1_conversations_start_request_inputs_functionresultentry_result\}

###### tool_call_id \{#operation-agents_api_v1_conversations_start_request_inputs_functionresultentry_tool_call_id\}

###### type \{#operation-agents_api_v1_conversations_start_request_inputs_functionresultentry_type\}

_Default Value:_ `"function.result"`

##### FunctionCallEntry \{#operation-agents_api_v1_conversations_start_request_inputs_functioncallentry\}

###### agent_id \{#operation-agents_api_v1_conversations_start_request_inputs_functioncallentry_agent_id\}

###### arguments \{#operation-agents_api_v1_conversations_start_request_inputs_functioncallentry_arguments\}

###### completed_at \{#operation-agents_api_v1_conversations_start_request_inputs_functioncallentry_completed_at\}

###### confirmation_status \{#operation-agents_api_v1_conversations_start_request_inputs_functioncallentry_confirmation_status\}

###### created_at \{#operation-agents_api_v1_conversations_start_request_inputs_functioncallentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_start_request_inputs_functioncallentry_id\}

###### model \{#operation-agents_api_v1_conversations_start_request_inputs_functioncallentry_model\}

###### name \{#operation-agents_api_v1_conversations_start_request_inputs_functioncallentry_name\}

###### object \{#operation-agents_api_v1_conversations_start_request_inputs_functioncallentry_object\}

_Default Value:_ `"entry"`

###### tool_call_id \{#operation-agents_api_v1_conversations_start_request_inputs_functioncallentry_tool_call_id\}

###### type \{#operation-agents_api_v1_conversations_start_request_inputs_functioncallentry_type\}

_Default Value:_ `"function.call"`

##### ToolExecutionEntry \{#operation-agents_api_v1_conversations_start_request_inputs_toolexecutionentry\}

###### agent_id \{#operation-agents_api_v1_conversations_start_request_inputs_toolexecutionentry_agent_id\}

###### arguments \{#operation-agents_api_v1_conversations_start_request_inputs_toolexecutionentry_arguments\}

###### completed_at \{#operation-agents_api_v1_conversations_start_request_inputs_toolexecutionentry_completed_at\}

###### created_at \{#operation-agents_api_v1_conversations_start_request_inputs_toolexecutionentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_start_request_inputs_toolexecutionentry_id\}

###### info \{#operation-agents_api_v1_conversations_start_request_inputs_toolexecutionentry_info\}

###### model \{#operation-agents_api_v1_conversations_start_request_inputs_toolexecutionentry_model\}

###### name \{#operation-agents_api_v1_conversations_start_request_inputs_toolexecutionentry_name\}

###### object \{#operation-agents_api_v1_conversations_start_request_inputs_toolexecutionentry_object\}

_Default Value:_ `"entry"`

###### type \{#operation-agents_api_v1_conversations_start_request_inputs_toolexecutionentry_type\}

_Default Value:_ `"tool.execution"`

##### AgentHandoffEntry \{#operation-agents_api_v1_conversations_start_request_inputs_agenthandoffentry\}

###### completed_at \{#operation-agents_api_v1_conversations_start_request_inputs_agenthandoffentry_completed_at\}

###### created_at \{#operation-agents_api_v1_conversations_start_request_inputs_agenthandoffentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_start_request_inputs_agenthandoffentry_id\}

###### next_agent_id \{#operation-agents_api_v1_conversations_start_request_inputs_agenthandoffentry_next_agent_id\}

###### next_agent_name \{#operation-agents_api_v1_conversations_start_request_inputs_agenthandoffentry_next_agent_name\}

###### object \{#operation-agents_api_v1_conversations_start_request_inputs_agenthandoffentry_object\}

_Default Value:_ `"entry"`

###### previous_agent_id \{#operation-agents_api_v1_conversations_start_request_inputs_agenthandoffentry_previous_agent_id\}

###### previous_agent_name \{#operation-agents_api_v1_conversations_start_request_inputs_agenthandoffentry_previous_agent_name\}

###### type \{#operation-agents_api_v1_conversations_start_request_inputs_agenthandoffentry_type\}

_Default Value:_ `"agent.handoff"`

###### instructions \{#operation-agents_api_v1_conversations_start_request_instructions\}

###### metadata \{#operation-agents_api_v1_conversations_start_request_metadata\}

###### model \{#operation-agents_api_v1_conversations_start_request_model\}

###### name \{#operation-agents_api_v1_conversations_start_request_name\}

###### store \{#operation-agents_api_v1_conversations_start_request_store\}

###### stream \{#operation-agents_api_v1_conversations_start_request_stream\}

_Default Value:_ `false`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-agents_api_v1_conversations_start_request_tools\}

##### FunctionTool \{#operation-agents_api_v1_conversations_start_request_tools_functiontool\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### function \{#operation-agents_api_v1_conversations_start_request_tools_functiontool_function\}

##### Function \{#operation-agents_api_v1_conversations_start_request_tools_functiontool_function_function\}

###### description \{#operation-agents_api_v1_conversations_start_request_tools_functiontool_function_function_description\}

_Default Value:_ `""`

###### name \{#operation-agents_api_v1_conversations_start_request_tools_functiontool_function_function_name\}

###### parameters \{#operation-agents_api_v1_conversations_start_request_tools_functiontool_function_function_parameters\}

###### strict \{#operation-agents_api_v1_conversations_start_request_tools_functiontool_function_function_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_api_v1_conversations_start_request_tools_functiontool_type\}

_Default Value:_ `"function"`

##### WebSearchTool \{#operation-agents_api_v1_conversations_start_request_tools_websearchtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_conversations_start_request_tools_websearchtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_conversations_start_request_tools_websearchtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_conversations_start_request_tools_websearchtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_conversations_start_request_tools_websearchtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_conversations_start_request_tools_websearchtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_conversations_start_request_tools_websearchtool_type\}

_Default Value:_ `"web_search"`

##### WebSearchPremiumTool \{#operation-agents_api_v1_conversations_start_request_tools_websearchpremiumtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_conversations_start_request_tools_websearchpremiumtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_conversations_start_request_tools_websearchpremiumtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_conversations_start_request_tools_websearchpremiumtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_conversations_start_request_tools_websearchpremiumtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_conversations_start_request_tools_websearchpremiumtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_conversations_start_request_tools_websearchpremiumtool_type\}

_Default Value:_ `"web_search_premium"`

##### CodeInterpreterTool \{#operation-agents_api_v1_conversations_start_request_tools_codeinterpretertool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_conversations_start_request_tools_codeinterpretertool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_conversations_start_request_tools_codeinterpretertool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_conversations_start_request_tools_codeinterpretertool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_conversations_start_request_tools_codeinterpretertool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_conversations_start_request_tools_codeinterpretertool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_conversations_start_request_tools_codeinterpretertool_type\}

_Default Value:_ `"code_interpreter"`

##### ImageGenerationTool \{#operation-agents_api_v1_conversations_start_request_tools_imagegenerationtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_conversations_start_request_tools_imagegenerationtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_conversations_start_request_tools_imagegenerationtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_conversations_start_request_tools_imagegenerationtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_conversations_start_request_tools_imagegenerationtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_conversations_start_request_tools_imagegenerationtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_conversations_start_request_tools_imagegenerationtool_type\}

_Default Value:_ `"image_generation"`

##### DocumentLibraryTool \{#operation-agents_api_v1_conversations_start_request_tools_documentlibrarytool\}

###### library_ids \{#operation-agents_api_v1_conversations_start_request_tools_documentlibrarytool_library_ids\}

Ids of the library in which to search.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_conversations_start_request_tools_documentlibrarytool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_conversations_start_request_tools_documentlibrarytool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_conversations_start_request_tools_documentlibrarytool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_conversations_start_request_tools_documentlibrarytool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_conversations_start_request_tools_documentlibrarytool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_conversations_start_request_tools_documentlibrarytool_type\}

_Default Value:_ `"document_library"`

##### CustomConnector \{#operation-agents_api_v1_conversations_start_request_tools_customconnector\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### authorization \{#operation-agents_api_v1_conversations_start_request_tools_customconnector_authorization\}

Deprecated: per-request connector credentials will be removed. Authenticate the connector through the Connectors API instead.

##### OAuth2TokenAuth \{#operation-agents_api_v1_conversations_start_request_tools_customconnector_authorization_oauth2tokenauth\}

###### type \{#operation-agents_api_v1_conversations_start_request_tools_customconnector_authorization_oauth2tokenauth_type\}

_Default Value:_ `"oauth2-token"`

###### value \{#operation-agents_api_v1_conversations_start_request_tools_customconnector_authorization_oauth2tokenauth_value\}

##### APIKeyAuth \{#operation-agents_api_v1_conversations_start_request_tools_customconnector_authorization_apikeyauth\}

###### type \{#operation-agents_api_v1_conversations_start_request_tools_customconnector_authorization_apikeyauth_type\}

_Default Value:_ `"api-key"`

###### value \{#operation-agents_api_v1_conversations_start_request_tools_customconnector_authorization_apikeyauth_value\}

###### connector_id \{#operation-agents_api_v1_conversations_start_request_tools_customconnector_connector_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_conversations_start_request_tools_customconnector_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_conversations_start_request_tools_customconnector_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_conversations_start_request_tools_customconnector_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_conversations_start_request_tools_customconnector_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_conversations_start_request_tools_customconnector_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_conversations_start_request_tools_customconnector_type\}

_Default Value:_ `"connector"`

#### Responses Examples \{#operation-agents_api_v1_conversations_start_responses-examples\}

200

```json
{
  "conversation_id": "ipsum eiusmod",
  "outputs": [
    {
      "content": "consequat do"
    }
  ],
  "usage": {}
}
```

#### Responses \{#operation-agents_api_v1_conversations_start_responses\}

200

Successful Response

###### conversation_id \{#operation-agents_api_v1_conversations_start_responses_200_application-json_conversation_id\}

###### guardrails \{#operation-agents_api_v1_conversations_start_responses_200_application-json_guardrails\}

###### object \{#operation-agents_api_v1_conversations_start_responses_200_application-json_object\}

_Default Value:_ `"conversation.response"`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### outputs \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs\}

##### MessageOutputEntry \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry\}

###### agent_id \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_agent_id\}

###### completed_at \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_completed_at\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content\}

##### TextChunk \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_textchunk\}

###### text \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### ToolFileChunk \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_toolfilechunk\}

###### file_id \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_toolfilechunk_file_id\}

###### file_name \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_toolfilechunk_file_name\}

###### file_type \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_toolfilechunk_file_type\}

###### tool \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_toolfilechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_toolfilechunk_type\}

_Default Value:_ `"tool_file"`

##### DocumentURLChunk \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_documenturlchunk\}

###### document_name \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_documenturlchunk_document_url\}

###### type \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ThinkChunk \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk\}

###### closed \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking\}

##### TextChunk \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_content_toolreferencechunk_url\}

###### created_at \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_id\}

###### model \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_model\}

###### object \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_object\}

_Default Value:_ `"entry"`

###### role \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_role\}

_Default Value:_ `"assistant"`

###### type \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_messageoutputentry_type\}

_Default Value:_ `"message.output"`

##### ToolExecutionEntry \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_toolexecutionentry\}

###### agent_id \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_toolexecutionentry_agent_id\}

###### arguments \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_toolexecutionentry_arguments\}

###### completed_at \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_toolexecutionentry_completed_at\}

###### created_at \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_toolexecutionentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_toolexecutionentry_id\}

###### info \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_toolexecutionentry_info\}

###### model \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_toolexecutionentry_model\}

###### name \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_toolexecutionentry_name\}

###### object \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_toolexecutionentry_object\}

_Default Value:_ `"entry"`

###### type \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_toolexecutionentry_type\}

_Default Value:_ `"tool.execution"`

##### FunctionCallEntry \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_functioncallentry\}

###### agent_id \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_functioncallentry_agent_id\}

###### arguments \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_functioncallentry_arguments\}

###### completed_at \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_functioncallentry_completed_at\}

###### confirmation_status \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_functioncallentry_confirmation_status\}

###### created_at \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_functioncallentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_functioncallentry_id\}

###### model \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_functioncallentry_model\}

###### name \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_functioncallentry_name\}

###### object \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_functioncallentry_object\}

_Default Value:_ `"entry"`

###### tool_call_id \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_functioncallentry_tool_call_id\}

###### type \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_functioncallentry_type\}

_Default Value:_ `"function.call"`

##### AgentHandoffEntry \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_agenthandoffentry\}

###### completed_at \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_agenthandoffentry_completed_at\}

###### created_at \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_agenthandoffentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_agenthandoffentry_id\}

###### next_agent_id \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_agenthandoffentry_next_agent_id\}

###### next_agent_name \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_agenthandoffentry_next_agent_name\}

###### object \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_agenthandoffentry_object\}

_Default Value:_ `"entry"`

###### previous_agent_id \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_agenthandoffentry_previous_agent_id\}

###### previous_agent_name \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_agenthandoffentry_previous_agent_name\}

###### type \{#operation-agents_api_v1_conversations_start_responses_200_application-json_outputs_agenthandoffentry_type\}

_Default Value:_ `"agent.handoff"`

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### usage \{#operation-agents_api_v1_conversations_start_responses_200_application-json_usage\}

##### ConversationUsageInfo \{#operation-agents_api_v1_conversations_start_responses_200_application-json_usage_conversationusageinfo\}

###### completion_tokens \{#operation-agents_api_v1_conversations_start_responses_200_application-json_usage_conversationusageinfo_completion_tokens\}

_Default Value:_ `0`

###### connector_tokens \{#operation-agents_api_v1_conversations_start_responses_200_application-json_usage_conversationusageinfo_connector_tokens\}

###### connectors \{#operation-agents_api_v1_conversations_start_responses_200_application-json_usage_conversationusageinfo_connectors\}

###### prompt_tokens \{#operation-agents_api_v1_conversations_start_responses_200_application-json_usage_conversationusageinfo_prompt_tokens\}

_Default Value:_ `0`

###### total_tokens \{#operation-agents_api_v1_conversations_start_responses_200_application-json_usage_conversationusageinfo_total_tokens\}

_Default Value:_ `0`

### <b>GET</b> /v1/conversations/\{conversation\_id\} \{#operation-agents_api_v1_conversations_get\}

_Retrieve a conversation information._

Given a conversation_id retrieve a conversation entity with its attributes.

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.beta.conversations.get(conversation_id="<id>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/conversations/{conversation_id} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-agents_api_v1_conversations_get_parameters\}

###### conversation_id \{#operation-agents_api_v1_conversations_get_parameters_conversation_id\}

ID of the conversation from which we are fetching metadata.

#### Responses Examples \{#operation-agents_api_v1_conversations_get_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "id": "ipsum eiusmod",
  "model": "consequat do",
  "updated_at": "2025-10-07T20:56:01.974Z"
}
```

#### Responses \{#operation-agents_api_v1_conversations_get_responses\}

200

<FrontMatterDisplayType
/>

Successful Response

##### ModelConversation \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### completion_args \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_completion_args\}

White-listed arguments from the completion API

##### CompletionArgs \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_completion_args_completionargs\}

White-listed arguments from the completion API

###### frequency_penalty \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_completion_args_completionargs_frequency_penalty\}

###### max_tokens \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_completion_args_completionargs_max_tokens\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prediction \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_completion_args_completionargs_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

##### Prediction \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_completion_args_completionargs_prediction_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

###### content \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_completion_args_completionargs_prediction_prediction_content\}

_Default Value:_ `""`

###### type \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_completion_args_completionargs_prediction_prediction_type\}

_Default Value:_ `"content"`

###### presence_penalty \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_completion_args_completionargs_presence_penalty\}

###### random_seed \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_completion_args_completionargs_random_seed\}

###### reasoning_effort \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_completion_args_completionargs_reasoning_effort\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### response_format \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_completion_args_completionargs_response_format\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

##### ResponseFormat \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_completion_args_completionargs_response_format_responseformat\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### json_schema \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_completion_args_completionargs_response_format_responseformat_json_schema\}

##### JsonSchema \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema\}

###### description \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_description\}

###### name \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_name\}

###### schema_definition \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_schema_definition\}

###### strict \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_completion_args_completionargs_response_format_responseformat_type\}

###### stop \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_completion_args_completionargs_stop\}

###### temperature \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_completion_args_completionargs_temperature\}

###### tool_choice \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_completion_args_completionargs_tool_choice\}

###### top_p \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_completion_args_completionargs_top_p\}

###### created_at \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_created_at\}

###### description \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_description\}

Description of the what the conversation is about.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### guardrails \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails\}

##### GuardrailConfig \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig\}

###### block_on_error \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_block_on_error\}

If true, return HTTP 403 and block request in the event of a server-side error

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v1 \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v1\}

##### ModerationLLMV1Config \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config\}

###### action \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds\}

##### ModerationLLMV1CategoryThresholds \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds\}

###### dangerous_and_criminal_content \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_dangerous_and_criminal_content\}

###### financial \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_health\}

###### law \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_law\}

###### pii \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_pii\}

###### selfharm \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_selfharm\}

###### sexual \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2411"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v2 \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2\}

##### ModerationLLMV2Config \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config\}

###### action \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds\}

##### ModerationLLMV2CategoryThresholds \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds\}

###### criminal \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_criminal\}

###### dangerous \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_dangerous\}

###### financial \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_health\}

###### jailbreaking \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_jailbreaking\}

###### law \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_law\}

###### pii \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_pii\}

###### selfharm \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_selfharm\}

###### sexual \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2603"`

###### id \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_id\}

###### instructions \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_instructions\}

Instruction prompt the model will follow during the conversation.

###### metadata \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_metadata\}

Custom metadata for the conversation.

###### model \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_model\}

###### name \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_name\}

Name given to the conversation.

###### object \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_object\}

_Default Value:_ `"conversation"`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools\}

List of tools which are available to the model during the conversation.

##### FunctionTool \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_functiontool\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### function \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_functiontool_function\}

##### Function \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_functiontool_function_function\}

###### description \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_functiontool_function_function_description\}

_Default Value:_ `""`

###### name \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_functiontool_function_function_name\}

###### parameters \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_functiontool_function_function_parameters\}

###### strict \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_functiontool_function_function_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_functiontool_type\}

_Default Value:_ `"function"`

##### WebSearchTool \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_websearchtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_websearchtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_websearchtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_websearchtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_websearchtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_websearchtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_websearchtool_type\}

_Default Value:_ `"web_search"`

##### WebSearchPremiumTool \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_websearchpremiumtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_websearchpremiumtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_websearchpremiumtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_websearchpremiumtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_websearchpremiumtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_websearchpremiumtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_websearchpremiumtool_type\}

_Default Value:_ `"web_search_premium"`

##### CodeInterpreterTool \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_codeinterpretertool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_codeinterpretertool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_codeinterpretertool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_codeinterpretertool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_codeinterpretertool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_codeinterpretertool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_codeinterpretertool_type\}

_Default Value:_ `"code_interpreter"`

##### ImageGenerationTool \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_imagegenerationtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_imagegenerationtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_imagegenerationtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_imagegenerationtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_imagegenerationtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_imagegenerationtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_imagegenerationtool_type\}

_Default Value:_ `"image_generation"`

##### DocumentLibraryTool \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_documentlibrarytool\}

###### library_ids \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_documentlibrarytool_library_ids\}

Ids of the library in which to search.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_documentlibrarytool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_documentlibrarytool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_documentlibrarytool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_documentlibrarytool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_documentlibrarytool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_documentlibrarytool_type\}

_Default Value:_ `"document_library"`

##### CustomConnector \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_customconnector\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### authorization \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_customconnector_authorization\}

Deprecated: per-request connector credentials will be removed. Authenticate the connector through the Connectors API instead.

##### OAuth2TokenAuth \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_customconnector_authorization_oauth2tokenauth\}

###### type \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_customconnector_authorization_oauth2tokenauth_type\}

_Default Value:_ `"oauth2-token"`

###### value \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_customconnector_authorization_oauth2tokenauth_value\}

##### APIKeyAuth \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_customconnector_authorization_apikeyauth\}

###### type \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_customconnector_authorization_apikeyauth_type\}

_Default Value:_ `"api-key"`

###### value \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_customconnector_authorization_apikeyauth_value\}

###### connector_id \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_customconnector_connector_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_customconnector_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_customconnector_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_customconnector_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_customconnector_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_customconnector_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_tools_customconnector_type\}

_Default Value:_ `"connector"`

###### updated_at \{#operation-agents_api_v1_conversations_get_responses_200_application-json_modelconversation_updated_at\}

##### AgentConversation \{#operation-agents_api_v1_conversations_get_responses_200_application-json_agentconversation\}

###### agent_id \{#operation-agents_api_v1_conversations_get_responses_200_application-json_agentconversation_agent_id\}

###### agent_version \{#operation-agents_api_v1_conversations_get_responses_200_application-json_agentconversation_agent_version\}

###### created_at \{#operation-agents_api_v1_conversations_get_responses_200_application-json_agentconversation_created_at\}

###### description \{#operation-agents_api_v1_conversations_get_responses_200_application-json_agentconversation_description\}

Description of the what the conversation is about.

###### id \{#operation-agents_api_v1_conversations_get_responses_200_application-json_agentconversation_id\}

###### metadata \{#operation-agents_api_v1_conversations_get_responses_200_application-json_agentconversation_metadata\}

Custom metadata for the conversation.

###### name \{#operation-agents_api_v1_conversations_get_responses_200_application-json_agentconversation_name\}

Name given to the conversation.

###### object \{#operation-agents_api_v1_conversations_get_responses_200_application-json_agentconversation_object\}

_Default Value:_ `"conversation"`

###### updated_at \{#operation-agents_api_v1_conversations_get_responses_200_application-json_agentconversation_updated_at\}

### <b>POST</b> /v1/conversations/\{conversation\_id\} \{#operation-agents_api_v1_conversations_append\}

_Append new entries to an existing conversation._

Run completion on the history of the conversation and the user entries. Return the new created entries.

TypeScript

```typescript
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

```

Python

```python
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

```

cURL

```curl
curl https://api.mistral.ai/v1/conversations/{conversation_id} \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Parameters \{#operation-agents_api_v1_conversations_append_parameters\}

###### conversation_id \{#operation-agents_api_v1_conversations_append_parameters_conversation_id\}

ID of the conversation to which we append entries.

#### Request Example \{#operation-agents_api_v1_conversations_append_request-examples\}

```json
{}
```

#### Request Body \{#operation-agents_api_v1_conversations_append_request\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### completion_args \{#operation-agents_api_v1_conversations_append_request_completion_args\}

White-listed arguments from the completion API

##### CompletionArgs \{#operation-agents_api_v1_conversations_append_request_completion_args_completionargs\}

White-listed arguments from the completion API

###### frequency_penalty \{#operation-agents_api_v1_conversations_append_request_completion_args_completionargs_frequency_penalty\}

###### max_tokens \{#operation-agents_api_v1_conversations_append_request_completion_args_completionargs_max_tokens\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prediction \{#operation-agents_api_v1_conversations_append_request_completion_args_completionargs_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

##### Prediction \{#operation-agents_api_v1_conversations_append_request_completion_args_completionargs_prediction_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

###### content \{#operation-agents_api_v1_conversations_append_request_completion_args_completionargs_prediction_prediction_content\}

_Default Value:_ `""`

###### type \{#operation-agents_api_v1_conversations_append_request_completion_args_completionargs_prediction_prediction_type\}

_Default Value:_ `"content"`

###### presence_penalty \{#operation-agents_api_v1_conversations_append_request_completion_args_completionargs_presence_penalty\}

###### random_seed \{#operation-agents_api_v1_conversations_append_request_completion_args_completionargs_random_seed\}

###### reasoning_effort \{#operation-agents_api_v1_conversations_append_request_completion_args_completionargs_reasoning_effort\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### response_format \{#operation-agents_api_v1_conversations_append_request_completion_args_completionargs_response_format\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

##### ResponseFormat \{#operation-agents_api_v1_conversations_append_request_completion_args_completionargs_response_format_responseformat\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### json_schema \{#operation-agents_api_v1_conversations_append_request_completion_args_completionargs_response_format_responseformat_json_schema\}

##### JsonSchema \{#operation-agents_api_v1_conversations_append_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema\}

###### description \{#operation-agents_api_v1_conversations_append_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_description\}

###### name \{#operation-agents_api_v1_conversations_append_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_name\}

###### schema_definition \{#operation-agents_api_v1_conversations_append_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_schema_definition\}

###### strict \{#operation-agents_api_v1_conversations_append_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_api_v1_conversations_append_request_completion_args_completionargs_response_format_responseformat_type\}

###### stop \{#operation-agents_api_v1_conversations_append_request_completion_args_completionargs_stop\}

###### temperature \{#operation-agents_api_v1_conversations_append_request_completion_args_completionargs_temperature\}

###### tool_choice \{#operation-agents_api_v1_conversations_append_request_completion_args_completionargs_tool_choice\}

###### top_p \{#operation-agents_api_v1_conversations_append_request_completion_args_completionargs_top_p\}

###### handoff_execution \{#operation-agents_api_v1_conversations_append_request_handoff_execution\}

_Default Value:_ `"server"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### inputs \{#operation-agents_api_v1_conversations_append_request_inputs\}

##### MessageInputEntry \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry\}

Representation of an input message inside the conversation.

###### completed_at \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_completed_at\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content\}

##### TextChunk \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_textchunk\}

###### text \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### ToolFileChunk \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_toolfilechunk\}

###### file_id \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_toolfilechunk_file_id\}

###### file_name \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_toolfilechunk_file_name\}

###### file_type \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_toolfilechunk_file_type\}

###### tool \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_toolfilechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_toolfilechunk_type\}

_Default Value:_ `"tool_file"`

##### DocumentURLChunk \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_documenturlchunk\}

###### document_name \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_documenturlchunk_document_url\}

###### type \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ThinkChunk \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_thinkchunk\}

###### closed \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_thinkchunk_thinking\}

##### TextChunk \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

###### created_at \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_id\}

###### object \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_object\}

_Default Value:_ `"entry"`

###### prefix \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_prefix\}

_Default Value:_ `false`

###### role \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_role\}

###### type \{#operation-agents_api_v1_conversations_append_request_inputs_messageinputentry_type\}

_Default Value:_ `"message.input"`

##### MessageOutputEntry \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry\}

###### agent_id \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_agent_id\}

###### completed_at \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_completed_at\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content\}

##### TextChunk \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_textchunk\}

###### text \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### ToolFileChunk \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_toolfilechunk\}

###### file_id \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_toolfilechunk_file_id\}

###### file_name \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_toolfilechunk_file_name\}

###### file_type \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_toolfilechunk_file_type\}

###### tool \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_toolfilechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_toolfilechunk_type\}

_Default Value:_ `"tool_file"`

##### DocumentURLChunk \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_documenturlchunk\}

###### document_name \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_documenturlchunk_document_url\}

###### type \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ThinkChunk \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_thinkchunk\}

###### closed \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_thinkchunk_thinking\}

##### TextChunk \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_content_toolreferencechunk_url\}

###### created_at \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_id\}

###### model \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_model\}

###### object \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_object\}

_Default Value:_ `"entry"`

###### role \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_role\}

_Default Value:_ `"assistant"`

###### type \{#operation-agents_api_v1_conversations_append_request_inputs_messageoutputentry_type\}

_Default Value:_ `"message.output"`

##### FunctionResultEntry \{#operation-agents_api_v1_conversations_append_request_inputs_functionresultentry\}

###### completed_at \{#operation-agents_api_v1_conversations_append_request_inputs_functionresultentry_completed_at\}

###### created_at \{#operation-agents_api_v1_conversations_append_request_inputs_functionresultentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_append_request_inputs_functionresultentry_id\}

###### object \{#operation-agents_api_v1_conversations_append_request_inputs_functionresultentry_object\}

_Default Value:_ `"entry"`

###### result \{#operation-agents_api_v1_conversations_append_request_inputs_functionresultentry_result\}

###### tool_call_id \{#operation-agents_api_v1_conversations_append_request_inputs_functionresultentry_tool_call_id\}

###### type \{#operation-agents_api_v1_conversations_append_request_inputs_functionresultentry_type\}

_Default Value:_ `"function.result"`

##### FunctionCallEntry \{#operation-agents_api_v1_conversations_append_request_inputs_functioncallentry\}

###### agent_id \{#operation-agents_api_v1_conversations_append_request_inputs_functioncallentry_agent_id\}

###### arguments \{#operation-agents_api_v1_conversations_append_request_inputs_functioncallentry_arguments\}

###### completed_at \{#operation-agents_api_v1_conversations_append_request_inputs_functioncallentry_completed_at\}

###### confirmation_status \{#operation-agents_api_v1_conversations_append_request_inputs_functioncallentry_confirmation_status\}

###### created_at \{#operation-agents_api_v1_conversations_append_request_inputs_functioncallentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_append_request_inputs_functioncallentry_id\}

###### model \{#operation-agents_api_v1_conversations_append_request_inputs_functioncallentry_model\}

###### name \{#operation-agents_api_v1_conversations_append_request_inputs_functioncallentry_name\}

###### object \{#operation-agents_api_v1_conversations_append_request_inputs_functioncallentry_object\}

_Default Value:_ `"entry"`

###### tool_call_id \{#operation-agents_api_v1_conversations_append_request_inputs_functioncallentry_tool_call_id\}

###### type \{#operation-agents_api_v1_conversations_append_request_inputs_functioncallentry_type\}

_Default Value:_ `"function.call"`

##### ToolExecutionEntry \{#operation-agents_api_v1_conversations_append_request_inputs_toolexecutionentry\}

###### agent_id \{#operation-agents_api_v1_conversations_append_request_inputs_toolexecutionentry_agent_id\}

###### arguments \{#operation-agents_api_v1_conversations_append_request_inputs_toolexecutionentry_arguments\}

###### completed_at \{#operation-agents_api_v1_conversations_append_request_inputs_toolexecutionentry_completed_at\}

###### created_at \{#operation-agents_api_v1_conversations_append_request_inputs_toolexecutionentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_append_request_inputs_toolexecutionentry_id\}

###### info \{#operation-agents_api_v1_conversations_append_request_inputs_toolexecutionentry_info\}

###### model \{#operation-agents_api_v1_conversations_append_request_inputs_toolexecutionentry_model\}

###### name \{#operation-agents_api_v1_conversations_append_request_inputs_toolexecutionentry_name\}

###### object \{#operation-agents_api_v1_conversations_append_request_inputs_toolexecutionentry_object\}

_Default Value:_ `"entry"`

###### type \{#operation-agents_api_v1_conversations_append_request_inputs_toolexecutionentry_type\}

_Default Value:_ `"tool.execution"`

##### AgentHandoffEntry \{#operation-agents_api_v1_conversations_append_request_inputs_agenthandoffentry\}

###### completed_at \{#operation-agents_api_v1_conversations_append_request_inputs_agenthandoffentry_completed_at\}

###### created_at \{#operation-agents_api_v1_conversations_append_request_inputs_agenthandoffentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_append_request_inputs_agenthandoffentry_id\}

###### next_agent_id \{#operation-agents_api_v1_conversations_append_request_inputs_agenthandoffentry_next_agent_id\}

###### next_agent_name \{#operation-agents_api_v1_conversations_append_request_inputs_agenthandoffentry_next_agent_name\}

###### object \{#operation-agents_api_v1_conversations_append_request_inputs_agenthandoffentry_object\}

_Default Value:_ `"entry"`

###### previous_agent_id \{#operation-agents_api_v1_conversations_append_request_inputs_agenthandoffentry_previous_agent_id\}

###### previous_agent_name \{#operation-agents_api_v1_conversations_append_request_inputs_agenthandoffentry_previous_agent_name\}

###### type \{#operation-agents_api_v1_conversations_append_request_inputs_agenthandoffentry_type\}

_Default Value:_ `"agent.handoff"`

###### store \{#operation-agents_api_v1_conversations_append_request_store\}

Whether to store the results into our servers or not.

_Default Value:_ `true`

###### stream \{#operation-agents_api_v1_conversations_append_request_stream\}

_Default Value:_ `false`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tool_confirmations \{#operation-agents_api_v1_conversations_append_request_tool_confirmations\}

##### ToolCallConfirmation \{#operation-agents_api_v1_conversations_append_request_tool_confirmations_toolcallconfirmation\}

###### confirmation \{#operation-agents_api_v1_conversations_append_request_tool_confirmations_toolcallconfirmation_confirmation\}

###### tool_call_id \{#operation-agents_api_v1_conversations_append_request_tool_confirmations_toolcallconfirmation_tool_call_id\}

#### Responses Examples \{#operation-agents_api_v1_conversations_append_responses-examples\}

200

```json
{
  "conversation_id": "ipsum eiusmod",
  "outputs": [
    {
      "content": "consequat do"
    }
  ],
  "usage": {}
}
```

#### Responses \{#operation-agents_api_v1_conversations_append_responses\}

200

Successful Response

###### conversation_id \{#operation-agents_api_v1_conversations_append_responses_200_application-json_conversation_id\}

###### guardrails \{#operation-agents_api_v1_conversations_append_responses_200_application-json_guardrails\}

###### object \{#operation-agents_api_v1_conversations_append_responses_200_application-json_object\}

_Default Value:_ `"conversation.response"`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### outputs \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs\}

##### MessageOutputEntry \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry\}

###### agent_id \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_agent_id\}

###### completed_at \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_completed_at\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content\}

##### TextChunk \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_textchunk\}

###### text \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### ToolFileChunk \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_toolfilechunk\}

###### file_id \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_toolfilechunk_file_id\}

###### file_name \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_toolfilechunk_file_name\}

###### file_type \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_toolfilechunk_file_type\}

###### tool \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_toolfilechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_toolfilechunk_type\}

_Default Value:_ `"tool_file"`

##### DocumentURLChunk \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_documenturlchunk\}

###### document_name \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_documenturlchunk_document_url\}

###### type \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ThinkChunk \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk\}

###### closed \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking\}

##### TextChunk \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_content_toolreferencechunk_url\}

###### created_at \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_id\}

###### model \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_model\}

###### object \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_object\}

_Default Value:_ `"entry"`

###### role \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_role\}

_Default Value:_ `"assistant"`

###### type \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_messageoutputentry_type\}

_Default Value:_ `"message.output"`

##### ToolExecutionEntry \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_toolexecutionentry\}

###### agent_id \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_toolexecutionentry_agent_id\}

###### arguments \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_toolexecutionentry_arguments\}

###### completed_at \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_toolexecutionentry_completed_at\}

###### created_at \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_toolexecutionentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_toolexecutionentry_id\}

###### info \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_toolexecutionentry_info\}

###### model \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_toolexecutionentry_model\}

###### name \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_toolexecutionentry_name\}

###### object \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_toolexecutionentry_object\}

_Default Value:_ `"entry"`

###### type \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_toolexecutionentry_type\}

_Default Value:_ `"tool.execution"`

##### FunctionCallEntry \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_functioncallentry\}

###### agent_id \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_functioncallentry_agent_id\}

###### arguments \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_functioncallentry_arguments\}

###### completed_at \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_functioncallentry_completed_at\}

###### confirmation_status \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_functioncallentry_confirmation_status\}

###### created_at \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_functioncallentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_functioncallentry_id\}

###### model \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_functioncallentry_model\}

###### name \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_functioncallentry_name\}

###### object \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_functioncallentry_object\}

_Default Value:_ `"entry"`

###### tool_call_id \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_functioncallentry_tool_call_id\}

###### type \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_functioncallentry_type\}

_Default Value:_ `"function.call"`

##### AgentHandoffEntry \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_agenthandoffentry\}

###### completed_at \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_agenthandoffentry_completed_at\}

###### created_at \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_agenthandoffentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_agenthandoffentry_id\}

###### next_agent_id \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_agenthandoffentry_next_agent_id\}

###### next_agent_name \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_agenthandoffentry_next_agent_name\}

###### object \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_agenthandoffentry_object\}

_Default Value:_ `"entry"`

###### previous_agent_id \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_agenthandoffentry_previous_agent_id\}

###### previous_agent_name \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_agenthandoffentry_previous_agent_name\}

###### type \{#operation-agents_api_v1_conversations_append_responses_200_application-json_outputs_agenthandoffentry_type\}

_Default Value:_ `"agent.handoff"`

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### usage \{#operation-agents_api_v1_conversations_append_responses_200_application-json_usage\}

##### ConversationUsageInfo \{#operation-agents_api_v1_conversations_append_responses_200_application-json_usage_conversationusageinfo\}

###### completion_tokens \{#operation-agents_api_v1_conversations_append_responses_200_application-json_usage_conversationusageinfo_completion_tokens\}

_Default Value:_ `0`

###### connector_tokens \{#operation-agents_api_v1_conversations_append_responses_200_application-json_usage_conversationusageinfo_connector_tokens\}

###### connectors \{#operation-agents_api_v1_conversations_append_responses_200_application-json_usage_conversationusageinfo_connectors\}

###### prompt_tokens \{#operation-agents_api_v1_conversations_append_responses_200_application-json_usage_conversationusageinfo_prompt_tokens\}

_Default Value:_ `0`

###### total_tokens \{#operation-agents_api_v1_conversations_append_responses_200_application-json_usage_conversationusageinfo_total_tokens\}

_Default Value:_ `0`

### <b>DELETE</b> /v1/conversations/\{conversation\_id\} \{#operation-agents_api_v1_conversations_delete\}

_Delete a conversation._

Delete a conversation given a conversation_id.

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    mistral.beta.conversations.delete(conversation_id="<id>")

    # Use the SDK ...

```

cURL

```curl
curl https://api.mistral.ai/v1/conversations/{conversation_id} \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-agents_api_v1_conversations_delete_parameters\}

###### conversation_id \{#operation-agents_api_v1_conversations_delete_parameters_conversation_id\}

ID of the conversation from which we are fetching metadata.

### <b>GET</b> /v1/conversations/\{conversation\_id\}/history \{#operation-agents_api_v1_conversations_history\}

_Retrieve all entries in a conversation._

Given a conversation_id retrieve all the entries belonging to that conversation. The entries are sorted in the order they were appended, those can be messages, connectors or function_call.

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.beta.conversations.get_history(conversation_id="<id>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/conversations/{conversation_id}/history \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-agents_api_v1_conversations_history_parameters\}

###### conversation_id \{#operation-agents_api_v1_conversations_history_parameters_conversation_id\}

ID of the conversation from which we are fetching entries.

#### Responses Examples \{#operation-agents_api_v1_conversations_history_responses-examples\}

200

```json
{
  "conversation_id": "ipsum eiusmod",
  "entries": [
    {
      "content": "consequat do",
      "role": "assistant"
    }
  ]
}
```

#### Responses \{#operation-agents_api_v1_conversations_history_responses\}

200

Successful Response

###### conversation_id \{#operation-agents_api_v1_conversations_history_responses_200_application-json_conversation_id\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### entries \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries\}

##### MessageInputEntry \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry\}

Representation of an input message inside the conversation.

###### completed_at \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_completed_at\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content\}

##### TextChunk \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_textchunk\}

###### text \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### ToolFileChunk \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_toolfilechunk\}

###### file_id \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_toolfilechunk_file_id\}

###### file_name \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_toolfilechunk_file_name\}

###### file_type \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_toolfilechunk_file_type\}

###### tool \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_toolfilechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_toolfilechunk_type\}

_Default Value:_ `"tool_file"`

##### DocumentURLChunk \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_documenturlchunk\}

###### document_name \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_documenturlchunk_document_url\}

###### type \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ThinkChunk \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_thinkchunk\}

###### closed \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_thinkchunk_thinking\}

##### TextChunk \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

###### created_at \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_id\}

###### object \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_object\}

_Default Value:_ `"entry"`

###### prefix \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_prefix\}

_Default Value:_ `false`

###### role \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_role\}

###### type \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageinputentry_type\}

_Default Value:_ `"message.input"`

##### MessageOutputEntry \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry\}

###### agent_id \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_agent_id\}

###### completed_at \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_completed_at\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content\}

##### TextChunk \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_textchunk\}

###### text \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### ToolFileChunk \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_toolfilechunk\}

###### file_id \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_toolfilechunk_file_id\}

###### file_name \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_toolfilechunk_file_name\}

###### file_type \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_toolfilechunk_file_type\}

###### tool \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_toolfilechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_toolfilechunk_type\}

_Default Value:_ `"tool_file"`

##### DocumentURLChunk \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_documenturlchunk\}

###### document_name \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_documenturlchunk_document_url\}

###### type \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ThinkChunk \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_thinkchunk\}

###### closed \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_thinkchunk_thinking\}

##### TextChunk \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_content_toolreferencechunk_url\}

###### created_at \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_id\}

###### model \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_model\}

###### object \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_object\}

_Default Value:_ `"entry"`

###### role \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_role\}

_Default Value:_ `"assistant"`

###### type \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_messageoutputentry_type\}

_Default Value:_ `"message.output"`

##### FunctionResultEntry \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_functionresultentry\}

###### completed_at \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_functionresultentry_completed_at\}

###### created_at \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_functionresultentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_functionresultentry_id\}

###### object \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_functionresultentry_object\}

_Default Value:_ `"entry"`

###### result \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_functionresultentry_result\}

###### tool_call_id \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_functionresultentry_tool_call_id\}

###### type \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_functionresultentry_type\}

_Default Value:_ `"function.result"`

##### FunctionCallEntry \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_functioncallentry\}

###### agent_id \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_functioncallentry_agent_id\}

###### arguments \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_functioncallentry_arguments\}

###### completed_at \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_functioncallentry_completed_at\}

###### confirmation_status \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_functioncallentry_confirmation_status\}

###### created_at \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_functioncallentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_functioncallentry_id\}

###### model \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_functioncallentry_model\}

###### name \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_functioncallentry_name\}

###### object \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_functioncallentry_object\}

_Default Value:_ `"entry"`

###### tool_call_id \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_functioncallentry_tool_call_id\}

###### type \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_functioncallentry_type\}

_Default Value:_ `"function.call"`

##### ToolExecutionEntry \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_toolexecutionentry\}

###### agent_id \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_toolexecutionentry_agent_id\}

###### arguments \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_toolexecutionentry_arguments\}

###### completed_at \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_toolexecutionentry_completed_at\}

###### created_at \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_toolexecutionentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_toolexecutionentry_id\}

###### info \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_toolexecutionentry_info\}

###### model \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_toolexecutionentry_model\}

###### name \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_toolexecutionentry_name\}

###### object \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_toolexecutionentry_object\}

_Default Value:_ `"entry"`

###### type \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_toolexecutionentry_type\}

_Default Value:_ `"tool.execution"`

##### AgentHandoffEntry \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_agenthandoffentry\}

###### completed_at \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_agenthandoffentry_completed_at\}

###### created_at \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_agenthandoffentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_agenthandoffentry_id\}

###### next_agent_id \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_agenthandoffentry_next_agent_id\}

###### next_agent_name \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_agenthandoffentry_next_agent_name\}

###### object \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_agenthandoffentry_object\}

_Default Value:_ `"entry"`

###### previous_agent_id \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_agenthandoffentry_previous_agent_id\}

###### previous_agent_name \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_agenthandoffentry_previous_agent_name\}

###### type \{#operation-agents_api_v1_conversations_history_responses_200_application-json_entries_agenthandoffentry_type\}

_Default Value:_ `"agent.handoff"`

###### object \{#operation-agents_api_v1_conversations_history_responses_200_application-json_object\}

_Default Value:_ `"conversation.history"`

### <b>GET</b> /v1/conversations/\{conversation\_id\}/messages \{#operation-agents_api_v1_conversations_messages\}

_Retrieve all messages in a conversation._

Given a conversation_id retrieve all the messages belonging to that conversation. This is similar to retrieving all entries except we filter the messages only.

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.beta.conversations.get_messages(conversation_id="<id>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/conversations/{conversation_id}/messages \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-agents_api_v1_conversations_messages_parameters\}

###### conversation_id \{#operation-agents_api_v1_conversations_messages_parameters_conversation_id\}

ID of the conversation from which we are fetching messages.

#### Responses Examples \{#operation-agents_api_v1_conversations_messages_responses-examples\}

200

```json
{
  "conversation_id": "ipsum eiusmod",
  "messages": [
    {
      "content": "consequat do",
      "role": "assistant"
    }
  ]
}
```

#### Responses \{#operation-agents_api_v1_conversations_messages_responses\}

200

Successful Response

###### conversation_id \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_conversation_id\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### messages \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages\}

##### MessageInputEntry \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry\}

Representation of an input message inside the conversation.

###### completed_at \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_completed_at\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content\}

##### TextChunk \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_textchunk\}

###### text \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### ToolFileChunk \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_toolfilechunk\}

###### file_id \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_toolfilechunk_file_id\}

###### file_name \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_toolfilechunk_file_name\}

###### file_type \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_toolfilechunk_file_type\}

###### tool \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_toolfilechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_toolfilechunk_type\}

_Default Value:_ `"tool_file"`

##### DocumentURLChunk \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_documenturlchunk\}

###### document_name \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_documenturlchunk_document_url\}

###### type \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ThinkChunk \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_thinkchunk\}

###### closed \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_thinkchunk_thinking\}

##### TextChunk \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

###### created_at \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_id\}

###### object \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_object\}

_Default Value:_ `"entry"`

###### prefix \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_prefix\}

_Default Value:_ `false`

###### role \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_role\}

###### type \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageinputentry_type\}

_Default Value:_ `"message.input"`

##### MessageOutputEntry \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry\}

###### agent_id \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_agent_id\}

###### completed_at \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_completed_at\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content\}

##### TextChunk \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_textchunk\}

###### text \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### ToolFileChunk \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_toolfilechunk\}

###### file_id \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_toolfilechunk_file_id\}

###### file_name \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_toolfilechunk_file_name\}

###### file_type \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_toolfilechunk_file_type\}

###### tool \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_toolfilechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_toolfilechunk_type\}

_Default Value:_ `"tool_file"`

##### DocumentURLChunk \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_documenturlchunk\}

###### document_name \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_documenturlchunk_document_url\}

###### type \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ThinkChunk \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_thinkchunk\}

###### closed \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_thinkchunk_thinking\}

##### TextChunk \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_content_toolreferencechunk_url\}

###### created_at \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_id\}

###### model \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_model\}

###### object \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_object\}

_Default Value:_ `"entry"`

###### role \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_role\}

_Default Value:_ `"assistant"`

###### type \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_messages_messageoutputentry_type\}

_Default Value:_ `"message.output"`

###### object \{#operation-agents_api_v1_conversations_messages_responses_200_application-json_object\}

_Default Value:_ `"conversation.messages"`

### <b>POST</b> /v1/conversations/\{conversation\_id\}/restart \{#operation-agents_api_v1_conversations_restart\}

_Restart a conversation starting from a given entry._

Given a conversation_id and an id, recreate a conversation from this point and run completion. A new conversation is returned with the new entries returned.

TypeScript

```typescript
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

```

Python

```python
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

```

cURL

```curl
curl https://api.mistral.ai/v1/conversations/{conversation_id}/restart \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "from_entry_id": "ipsum eiusmod"
}'
```

#### Parameters \{#operation-agents_api_v1_conversations_restart_parameters\}

###### conversation_id \{#operation-agents_api_v1_conversations_restart_parameters_conversation_id\}

ID of the original conversation which is being restarted.

#### Request Example \{#operation-agents_api_v1_conversations_restart_request-examples\}

```json
{
  "from_entry_id": "ipsum eiusmod"
}
```

#### Request Body \{#operation-agents_api_v1_conversations_restart_request\}

Request to restart a new conversation from a given entry in the conversation.

###### agent_version \{#operation-agents_api_v1_conversations_restart_request_agent_version\}

Specific version of the agent to use when restarting. If not provided, uses the current version.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### completion_args \{#operation-agents_api_v1_conversations_restart_request_completion_args\}

White-listed arguments from the completion API

##### CompletionArgs \{#operation-agents_api_v1_conversations_restart_request_completion_args_completionargs\}

White-listed arguments from the completion API

###### frequency_penalty \{#operation-agents_api_v1_conversations_restart_request_completion_args_completionargs_frequency_penalty\}

###### max_tokens \{#operation-agents_api_v1_conversations_restart_request_completion_args_completionargs_max_tokens\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prediction \{#operation-agents_api_v1_conversations_restart_request_completion_args_completionargs_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

##### Prediction \{#operation-agents_api_v1_conversations_restart_request_completion_args_completionargs_prediction_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

###### content \{#operation-agents_api_v1_conversations_restart_request_completion_args_completionargs_prediction_prediction_content\}

_Default Value:_ `""`

###### type \{#operation-agents_api_v1_conversations_restart_request_completion_args_completionargs_prediction_prediction_type\}

_Default Value:_ `"content"`

###### presence_penalty \{#operation-agents_api_v1_conversations_restart_request_completion_args_completionargs_presence_penalty\}

###### random_seed \{#operation-agents_api_v1_conversations_restart_request_completion_args_completionargs_random_seed\}

###### reasoning_effort \{#operation-agents_api_v1_conversations_restart_request_completion_args_completionargs_reasoning_effort\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### response_format \{#operation-agents_api_v1_conversations_restart_request_completion_args_completionargs_response_format\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

##### ResponseFormat \{#operation-agents_api_v1_conversations_restart_request_completion_args_completionargs_response_format_responseformat\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### json_schema \{#operation-agents_api_v1_conversations_restart_request_completion_args_completionargs_response_format_responseformat_json_schema\}

##### JsonSchema \{#operation-agents_api_v1_conversations_restart_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema\}

###### description \{#operation-agents_api_v1_conversations_restart_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_description\}

###### name \{#operation-agents_api_v1_conversations_restart_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_name\}

###### schema_definition \{#operation-agents_api_v1_conversations_restart_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_schema_definition\}

###### strict \{#operation-agents_api_v1_conversations_restart_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_api_v1_conversations_restart_request_completion_args_completionargs_response_format_responseformat_type\}

###### stop \{#operation-agents_api_v1_conversations_restart_request_completion_args_completionargs_stop\}

###### temperature \{#operation-agents_api_v1_conversations_restart_request_completion_args_completionargs_temperature\}

###### tool_choice \{#operation-agents_api_v1_conversations_restart_request_completion_args_completionargs_tool_choice\}

###### top_p \{#operation-agents_api_v1_conversations_restart_request_completion_args_completionargs_top_p\}

###### from_entry_id \{#operation-agents_api_v1_conversations_restart_request_from_entry_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### guardrails \{#operation-agents_api_v1_conversations_restart_request_guardrails\}

##### GuardrailConfig \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig\}

###### block_on_error \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_block_on_error\}

If true, return HTTP 403 and block request in the event of a server-side error

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v1 \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v1\}

##### ModerationLLMV1Config \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config\}

###### action \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds\}

##### ModerationLLMV1CategoryThresholds \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds\}

###### dangerous_and_criminal_content \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_dangerous_and_criminal_content\}

###### financial \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_health\}

###### law \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_law\}

###### pii \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_pii\}

###### selfharm \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_selfharm\}

###### sexual \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2411"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v2 \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v2\}

##### ModerationLLMV2Config \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config\}

###### action \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds\}

##### ModerationLLMV2CategoryThresholds \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds\}

###### criminal \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_criminal\}

###### dangerous \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_dangerous\}

###### financial \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_health\}

###### jailbreaking \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_jailbreaking\}

###### law \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_law\}

###### pii \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_pii\}

###### selfharm \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_selfharm\}

###### sexual \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_api_v1_conversations_restart_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2603"`

###### handoff_execution \{#operation-agents_api_v1_conversations_restart_request_handoff_execution\}

_Default Value:_ `"server"`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### inputs \{#operation-agents_api_v1_conversations_restart_request_inputs\}

##### MessageInputEntry \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry\}

Representation of an input message inside the conversation.

###### completed_at \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_completed_at\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content\}

##### TextChunk \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_textchunk\}

###### text \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### ToolFileChunk \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_toolfilechunk\}

###### file_id \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_toolfilechunk_file_id\}

###### file_name \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_toolfilechunk_file_name\}

###### file_type \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_toolfilechunk_file_type\}

###### tool \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_toolfilechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_toolfilechunk_type\}

_Default Value:_ `"tool_file"`

##### DocumentURLChunk \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_documenturlchunk\}

###### document_name \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_documenturlchunk_document_url\}

###### type \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ThinkChunk \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_thinkchunk\}

###### closed \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_thinkchunk_thinking\}

##### TextChunk \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

###### created_at \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_id\}

###### object \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_object\}

_Default Value:_ `"entry"`

###### prefix \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_prefix\}

_Default Value:_ `false`

###### role \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_role\}

###### type \{#operation-agents_api_v1_conversations_restart_request_inputs_messageinputentry_type\}

_Default Value:_ `"message.input"`

##### MessageOutputEntry \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry\}

###### agent_id \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_agent_id\}

###### completed_at \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_completed_at\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content\}

##### TextChunk \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_textchunk\}

###### text \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### ToolFileChunk \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_toolfilechunk\}

###### file_id \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_toolfilechunk_file_id\}

###### file_name \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_toolfilechunk_file_name\}

###### file_type \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_toolfilechunk_file_type\}

###### tool \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_toolfilechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_toolfilechunk_type\}

_Default Value:_ `"tool_file"`

##### DocumentURLChunk \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_documenturlchunk\}

###### document_name \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_documenturlchunk_document_url\}

###### type \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ThinkChunk \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_thinkchunk\}

###### closed \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_thinkchunk_thinking\}

##### TextChunk \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_content_toolreferencechunk_url\}

###### created_at \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_id\}

###### model \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_model\}

###### object \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_object\}

_Default Value:_ `"entry"`

###### role \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_role\}

_Default Value:_ `"assistant"`

###### type \{#operation-agents_api_v1_conversations_restart_request_inputs_messageoutputentry_type\}

_Default Value:_ `"message.output"`

##### FunctionResultEntry \{#operation-agents_api_v1_conversations_restart_request_inputs_functionresultentry\}

###### completed_at \{#operation-agents_api_v1_conversations_restart_request_inputs_functionresultentry_completed_at\}

###### created_at \{#operation-agents_api_v1_conversations_restart_request_inputs_functionresultentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_restart_request_inputs_functionresultentry_id\}

###### object \{#operation-agents_api_v1_conversations_restart_request_inputs_functionresultentry_object\}

_Default Value:_ `"entry"`

###### result \{#operation-agents_api_v1_conversations_restart_request_inputs_functionresultentry_result\}

###### tool_call_id \{#operation-agents_api_v1_conversations_restart_request_inputs_functionresultentry_tool_call_id\}

###### type \{#operation-agents_api_v1_conversations_restart_request_inputs_functionresultentry_type\}

_Default Value:_ `"function.result"`

##### FunctionCallEntry \{#operation-agents_api_v1_conversations_restart_request_inputs_functioncallentry\}

###### agent_id \{#operation-agents_api_v1_conversations_restart_request_inputs_functioncallentry_agent_id\}

###### arguments \{#operation-agents_api_v1_conversations_restart_request_inputs_functioncallentry_arguments\}

###### completed_at \{#operation-agents_api_v1_conversations_restart_request_inputs_functioncallentry_completed_at\}

###### confirmation_status \{#operation-agents_api_v1_conversations_restart_request_inputs_functioncallentry_confirmation_status\}

###### created_at \{#operation-agents_api_v1_conversations_restart_request_inputs_functioncallentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_restart_request_inputs_functioncallentry_id\}

###### model \{#operation-agents_api_v1_conversations_restart_request_inputs_functioncallentry_model\}

###### name \{#operation-agents_api_v1_conversations_restart_request_inputs_functioncallentry_name\}

###### object \{#operation-agents_api_v1_conversations_restart_request_inputs_functioncallentry_object\}

_Default Value:_ `"entry"`

###### tool_call_id \{#operation-agents_api_v1_conversations_restart_request_inputs_functioncallentry_tool_call_id\}

###### type \{#operation-agents_api_v1_conversations_restart_request_inputs_functioncallentry_type\}

_Default Value:_ `"function.call"`

##### ToolExecutionEntry \{#operation-agents_api_v1_conversations_restart_request_inputs_toolexecutionentry\}

###### agent_id \{#operation-agents_api_v1_conversations_restart_request_inputs_toolexecutionentry_agent_id\}

###### arguments \{#operation-agents_api_v1_conversations_restart_request_inputs_toolexecutionentry_arguments\}

###### completed_at \{#operation-agents_api_v1_conversations_restart_request_inputs_toolexecutionentry_completed_at\}

###### created_at \{#operation-agents_api_v1_conversations_restart_request_inputs_toolexecutionentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_restart_request_inputs_toolexecutionentry_id\}

###### info \{#operation-agents_api_v1_conversations_restart_request_inputs_toolexecutionentry_info\}

###### model \{#operation-agents_api_v1_conversations_restart_request_inputs_toolexecutionentry_model\}

###### name \{#operation-agents_api_v1_conversations_restart_request_inputs_toolexecutionentry_name\}

###### object \{#operation-agents_api_v1_conversations_restart_request_inputs_toolexecutionentry_object\}

_Default Value:_ `"entry"`

###### type \{#operation-agents_api_v1_conversations_restart_request_inputs_toolexecutionentry_type\}

_Default Value:_ `"tool.execution"`

##### AgentHandoffEntry \{#operation-agents_api_v1_conversations_restart_request_inputs_agenthandoffentry\}

###### completed_at \{#operation-agents_api_v1_conversations_restart_request_inputs_agenthandoffentry_completed_at\}

###### created_at \{#operation-agents_api_v1_conversations_restart_request_inputs_agenthandoffentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_restart_request_inputs_agenthandoffentry_id\}

###### next_agent_id \{#operation-agents_api_v1_conversations_restart_request_inputs_agenthandoffentry_next_agent_id\}

###### next_agent_name \{#operation-agents_api_v1_conversations_restart_request_inputs_agenthandoffentry_next_agent_name\}

###### object \{#operation-agents_api_v1_conversations_restart_request_inputs_agenthandoffentry_object\}

_Default Value:_ `"entry"`

###### previous_agent_id \{#operation-agents_api_v1_conversations_restart_request_inputs_agenthandoffentry_previous_agent_id\}

###### previous_agent_name \{#operation-agents_api_v1_conversations_restart_request_inputs_agenthandoffentry_previous_agent_name\}

###### type \{#operation-agents_api_v1_conversations_restart_request_inputs_agenthandoffentry_type\}

_Default Value:_ `"agent.handoff"`

###### metadata \{#operation-agents_api_v1_conversations_restart_request_metadata\}

Custom metadata for the conversation.

###### store \{#operation-agents_api_v1_conversations_restart_request_store\}

Whether to store the results into our servers or not.

_Default Value:_ `true`

###### stream \{#operation-agents_api_v1_conversations_restart_request_stream\}

_Default Value:_ `false`

#### Responses Examples \{#operation-agents_api_v1_conversations_restart_responses-examples\}

200

```json
{
  "conversation_id": "ipsum eiusmod",
  "outputs": [
    {
      "content": "consequat do"
    }
  ],
  "usage": {}
}
```

#### Responses \{#operation-agents_api_v1_conversations_restart_responses\}

200

Successful Response

###### conversation_id \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_conversation_id\}

###### guardrails \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_guardrails\}

###### object \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_object\}

_Default Value:_ `"conversation.response"`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### outputs \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs\}

##### MessageOutputEntry \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry\}

###### agent_id \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_agent_id\}

###### completed_at \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_completed_at\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content\}

##### TextChunk \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_textchunk\}

###### text \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### ToolFileChunk \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_toolfilechunk\}

###### file_id \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_toolfilechunk_file_id\}

###### file_name \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_toolfilechunk_file_name\}

###### file_type \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_toolfilechunk_file_type\}

###### tool \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_toolfilechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_toolfilechunk_type\}

_Default Value:_ `"tool_file"`

##### DocumentURLChunk \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_documenturlchunk\}

###### document_name \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_documenturlchunk_document_url\}

###### type \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ThinkChunk \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk\}

###### closed \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking\}

##### TextChunk \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_content_toolreferencechunk_url\}

###### created_at \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_id\}

###### model \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_model\}

###### object \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_object\}

_Default Value:_ `"entry"`

###### role \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_role\}

_Default Value:_ `"assistant"`

###### type \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_messageoutputentry_type\}

_Default Value:_ `"message.output"`

##### ToolExecutionEntry \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_toolexecutionentry\}

###### agent_id \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_toolexecutionentry_agent_id\}

###### arguments \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_toolexecutionentry_arguments\}

###### completed_at \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_toolexecutionentry_completed_at\}

###### created_at \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_toolexecutionentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_toolexecutionentry_id\}

###### info \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_toolexecutionentry_info\}

###### model \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_toolexecutionentry_model\}

###### name \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_toolexecutionentry_name\}

###### object \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_toolexecutionentry_object\}

_Default Value:_ `"entry"`

###### type \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_toolexecutionentry_type\}

_Default Value:_ `"tool.execution"`

##### FunctionCallEntry \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_functioncallentry\}

###### agent_id \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_functioncallentry_agent_id\}

###### arguments \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_functioncallentry_arguments\}

###### completed_at \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_functioncallentry_completed_at\}

###### confirmation_status \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_functioncallentry_confirmation_status\}

###### created_at \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_functioncallentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_functioncallentry_id\}

###### model \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_functioncallentry_model\}

###### name \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_functioncallentry_name\}

###### object \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_functioncallentry_object\}

_Default Value:_ `"entry"`

###### tool_call_id \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_functioncallentry_tool_call_id\}

###### type \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_functioncallentry_type\}

_Default Value:_ `"function.call"`

##### AgentHandoffEntry \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_agenthandoffentry\}

###### completed_at \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_agenthandoffentry_completed_at\}

###### created_at \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_agenthandoffentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_agenthandoffentry_id\}

###### next_agent_id \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_agenthandoffentry_next_agent_id\}

###### next_agent_name \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_agenthandoffentry_next_agent_name\}

###### object \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_agenthandoffentry_object\}

_Default Value:_ `"entry"`

###### previous_agent_id \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_agenthandoffentry_previous_agent_id\}

###### previous_agent_name \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_agenthandoffentry_previous_agent_name\}

###### type \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_outputs_agenthandoffentry_type\}

_Default Value:_ `"agent.handoff"`

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### usage \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_usage\}

##### ConversationUsageInfo \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_usage_conversationusageinfo\}

###### completion_tokens \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_usage_conversationusageinfo_completion_tokens\}

_Default Value:_ `0`

###### connector_tokens \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_usage_conversationusageinfo_connector_tokens\}

###### connectors \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_usage_conversationusageinfo_connectors\}

###### prompt_tokens \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_usage_conversationusageinfo_prompt_tokens\}

_Default Value:_ `0`

###### total_tokens \{#operation-agents_api_v1_conversations_restart_responses_200_application-json_usage_conversationusageinfo_total_tokens\}

_Default Value:_ `0`

### <b>POST</b> /v1/conversations\#stream \{#operation-agents_api_v1_conversations_start_stream\}

_Create a conversation and append entries to it._

Create a new conversation, using a base model or an agent and append entries. Completion and tool executions are run and the response is appended to the conversation.Use the returned conversation_id to continue the conversation.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.conversations.startStream({
    inputs: [
      {
        object: "entry",
        type: "agent.handoff",
        previousAgentId: "<id>",
        previousAgentName: "<value>",
        nextAgentId: "<id>",
        nextAgentName: "<value>",
      },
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.beta.conversations.start_stream(inputs=[
        {
            "object": "entry",
            "type": "function.result",
            "tool_call_id": "<id>",
            "result": "<value>",
        },
    ], completion_args={
        "response_format": {
            "type": "text",
        },
    })

    with res as event_stream:
        for event in event_stream:
            # handle event
            print(event, flush=True)

```

cURL

```curl
curl https://api.mistral.ai/v1/conversations#stream \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "inputs": "ipsum eiusmod"
}'
```

#### Request Example \{#operation-agents_api_v1_conversations_start_stream_request-examples\}

```json
{
  "inputs": "ipsum eiusmod"
}
```

#### Request Body \{#operation-agents_api_v1_conversations_start_stream_request\}

###### agent_id \{#operation-agents_api_v1_conversations_start_stream_request_agent_id\}

###### agent_version \{#operation-agents_api_v1_conversations_start_stream_request_agent_version\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### completion_args \{#operation-agents_api_v1_conversations_start_stream_request_completion_args\}

White-listed arguments from the completion API

##### CompletionArgs \{#operation-agents_api_v1_conversations_start_stream_request_completion_args_completionargs\}

White-listed arguments from the completion API

###### frequency_penalty \{#operation-agents_api_v1_conversations_start_stream_request_completion_args_completionargs_frequency_penalty\}

###### max_tokens \{#operation-agents_api_v1_conversations_start_stream_request_completion_args_completionargs_max_tokens\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prediction \{#operation-agents_api_v1_conversations_start_stream_request_completion_args_completionargs_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

##### Prediction \{#operation-agents_api_v1_conversations_start_stream_request_completion_args_completionargs_prediction_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

###### content \{#operation-agents_api_v1_conversations_start_stream_request_completion_args_completionargs_prediction_prediction_content\}

_Default Value:_ `""`

###### type \{#operation-agents_api_v1_conversations_start_stream_request_completion_args_completionargs_prediction_prediction_type\}

_Default Value:_ `"content"`

###### presence_penalty \{#operation-agents_api_v1_conversations_start_stream_request_completion_args_completionargs_presence_penalty\}

###### random_seed \{#operation-agents_api_v1_conversations_start_stream_request_completion_args_completionargs_random_seed\}

###### reasoning_effort \{#operation-agents_api_v1_conversations_start_stream_request_completion_args_completionargs_reasoning_effort\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### response_format \{#operation-agents_api_v1_conversations_start_stream_request_completion_args_completionargs_response_format\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

##### ResponseFormat \{#operation-agents_api_v1_conversations_start_stream_request_completion_args_completionargs_response_format_responseformat\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### json_schema \{#operation-agents_api_v1_conversations_start_stream_request_completion_args_completionargs_response_format_responseformat_json_schema\}

##### JsonSchema \{#operation-agents_api_v1_conversations_start_stream_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema\}

###### description \{#operation-agents_api_v1_conversations_start_stream_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_description\}

###### name \{#operation-agents_api_v1_conversations_start_stream_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_name\}

###### schema_definition \{#operation-agents_api_v1_conversations_start_stream_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_schema_definition\}

###### strict \{#operation-agents_api_v1_conversations_start_stream_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_api_v1_conversations_start_stream_request_completion_args_completionargs_response_format_responseformat_type\}

###### stop \{#operation-agents_api_v1_conversations_start_stream_request_completion_args_completionargs_stop\}

###### temperature \{#operation-agents_api_v1_conversations_start_stream_request_completion_args_completionargs_temperature\}

###### tool_choice \{#operation-agents_api_v1_conversations_start_stream_request_completion_args_completionargs_tool_choice\}

###### top_p \{#operation-agents_api_v1_conversations_start_stream_request_completion_args_completionargs_top_p\}

###### description \{#operation-agents_api_v1_conversations_start_stream_request_description\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### guardrails \{#operation-agents_api_v1_conversations_start_stream_request_guardrails\}

##### GuardrailConfig \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig\}

###### block_on_error \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_block_on_error\}

If true, return HTTP 403 and block request in the event of a server-side error

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v1 \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v1\}

##### ModerationLLMV1Config \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config\}

###### action \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds\}

##### ModerationLLMV1CategoryThresholds \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds\}

###### dangerous_and_criminal_content \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_dangerous_and_criminal_content\}

###### financial \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_health\}

###### law \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_law\}

###### pii \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_pii\}

###### selfharm \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_selfharm\}

###### sexual \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2411"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v2 \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v2\}

##### ModerationLLMV2Config \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config\}

###### action \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds\}

##### ModerationLLMV2CategoryThresholds \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds\}

###### criminal \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_criminal\}

###### dangerous \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_dangerous\}

###### financial \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_health\}

###### jailbreaking \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_jailbreaking\}

###### law \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_law\}

###### pii \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_pii\}

###### selfharm \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_selfharm\}

###### sexual \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_api_v1_conversations_start_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2603"`

###### handoff_execution \{#operation-agents_api_v1_conversations_start_stream_request_handoff_execution\}

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### inputs \{#operation-agents_api_v1_conversations_start_stream_request_inputs\}

##### MessageInputEntry \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry\}

Representation of an input message inside the conversation.

###### completed_at \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_completed_at\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content\}

##### TextChunk \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_textchunk\}

###### text \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### ToolFileChunk \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_toolfilechunk\}

###### file_id \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_toolfilechunk_file_id\}

###### file_name \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_toolfilechunk_file_name\}

###### file_type \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_toolfilechunk_file_type\}

###### tool \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_toolfilechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_toolfilechunk_type\}

_Default Value:_ `"tool_file"`

##### DocumentURLChunk \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_documenturlchunk\}

###### document_name \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_documenturlchunk_document_url\}

###### type \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ThinkChunk \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_thinkchunk\}

###### closed \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_thinkchunk_thinking\}

##### TextChunk \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

###### created_at \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_id\}

###### object \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_object\}

_Default Value:_ `"entry"`

###### prefix \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_prefix\}

_Default Value:_ `false`

###### role \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_role\}

###### type \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageinputentry_type\}

_Default Value:_ `"message.input"`

##### MessageOutputEntry \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry\}

###### agent_id \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_agent_id\}

###### completed_at \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_completed_at\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content\}

##### TextChunk \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_textchunk\}

###### text \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### ToolFileChunk \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_toolfilechunk\}

###### file_id \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_toolfilechunk_file_id\}

###### file_name \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_toolfilechunk_file_name\}

###### file_type \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_toolfilechunk_file_type\}

###### tool \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_toolfilechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_toolfilechunk_type\}

_Default Value:_ `"tool_file"`

##### DocumentURLChunk \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_documenturlchunk\}

###### document_name \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_documenturlchunk_document_url\}

###### type \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ThinkChunk \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_thinkchunk\}

###### closed \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking\}

##### TextChunk \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_content_toolreferencechunk_url\}

###### created_at \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_id\}

###### model \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_model\}

###### object \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_object\}

_Default Value:_ `"entry"`

###### role \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_role\}

_Default Value:_ `"assistant"`

###### type \{#operation-agents_api_v1_conversations_start_stream_request_inputs_messageoutputentry_type\}

_Default Value:_ `"message.output"`

##### FunctionResultEntry \{#operation-agents_api_v1_conversations_start_stream_request_inputs_functionresultentry\}

###### completed_at \{#operation-agents_api_v1_conversations_start_stream_request_inputs_functionresultentry_completed_at\}

###### created_at \{#operation-agents_api_v1_conversations_start_stream_request_inputs_functionresultentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_start_stream_request_inputs_functionresultentry_id\}

###### object \{#operation-agents_api_v1_conversations_start_stream_request_inputs_functionresultentry_object\}

_Default Value:_ `"entry"`

###### result \{#operation-agents_api_v1_conversations_start_stream_request_inputs_functionresultentry_result\}

###### tool_call_id \{#operation-agents_api_v1_conversations_start_stream_request_inputs_functionresultentry_tool_call_id\}

###### type \{#operation-agents_api_v1_conversations_start_stream_request_inputs_functionresultentry_type\}

_Default Value:_ `"function.result"`

##### FunctionCallEntry \{#operation-agents_api_v1_conversations_start_stream_request_inputs_functioncallentry\}

###### agent_id \{#operation-agents_api_v1_conversations_start_stream_request_inputs_functioncallentry_agent_id\}

###### arguments \{#operation-agents_api_v1_conversations_start_stream_request_inputs_functioncallentry_arguments\}

###### completed_at \{#operation-agents_api_v1_conversations_start_stream_request_inputs_functioncallentry_completed_at\}

###### confirmation_status \{#operation-agents_api_v1_conversations_start_stream_request_inputs_functioncallentry_confirmation_status\}

###### created_at \{#operation-agents_api_v1_conversations_start_stream_request_inputs_functioncallentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_start_stream_request_inputs_functioncallentry_id\}

###### model \{#operation-agents_api_v1_conversations_start_stream_request_inputs_functioncallentry_model\}

###### name \{#operation-agents_api_v1_conversations_start_stream_request_inputs_functioncallentry_name\}

###### object \{#operation-agents_api_v1_conversations_start_stream_request_inputs_functioncallentry_object\}

_Default Value:_ `"entry"`

###### tool_call_id \{#operation-agents_api_v1_conversations_start_stream_request_inputs_functioncallentry_tool_call_id\}

###### type \{#operation-agents_api_v1_conversations_start_stream_request_inputs_functioncallentry_type\}

_Default Value:_ `"function.call"`

##### ToolExecutionEntry \{#operation-agents_api_v1_conversations_start_stream_request_inputs_toolexecutionentry\}

###### agent_id \{#operation-agents_api_v1_conversations_start_stream_request_inputs_toolexecutionentry_agent_id\}

###### arguments \{#operation-agents_api_v1_conversations_start_stream_request_inputs_toolexecutionentry_arguments\}

###### completed_at \{#operation-agents_api_v1_conversations_start_stream_request_inputs_toolexecutionentry_completed_at\}

###### created_at \{#operation-agents_api_v1_conversations_start_stream_request_inputs_toolexecutionentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_start_stream_request_inputs_toolexecutionentry_id\}

###### info \{#operation-agents_api_v1_conversations_start_stream_request_inputs_toolexecutionentry_info\}

###### model \{#operation-agents_api_v1_conversations_start_stream_request_inputs_toolexecutionentry_model\}

###### name \{#operation-agents_api_v1_conversations_start_stream_request_inputs_toolexecutionentry_name\}

###### object \{#operation-agents_api_v1_conversations_start_stream_request_inputs_toolexecutionentry_object\}

_Default Value:_ `"entry"`

###### type \{#operation-agents_api_v1_conversations_start_stream_request_inputs_toolexecutionentry_type\}

_Default Value:_ `"tool.execution"`

##### AgentHandoffEntry \{#operation-agents_api_v1_conversations_start_stream_request_inputs_agenthandoffentry\}

###### completed_at \{#operation-agents_api_v1_conversations_start_stream_request_inputs_agenthandoffentry_completed_at\}

###### created_at \{#operation-agents_api_v1_conversations_start_stream_request_inputs_agenthandoffentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_start_stream_request_inputs_agenthandoffentry_id\}

###### next_agent_id \{#operation-agents_api_v1_conversations_start_stream_request_inputs_agenthandoffentry_next_agent_id\}

###### next_agent_name \{#operation-agents_api_v1_conversations_start_stream_request_inputs_agenthandoffentry_next_agent_name\}

###### object \{#operation-agents_api_v1_conversations_start_stream_request_inputs_agenthandoffentry_object\}

_Default Value:_ `"entry"`

###### previous_agent_id \{#operation-agents_api_v1_conversations_start_stream_request_inputs_agenthandoffentry_previous_agent_id\}

###### previous_agent_name \{#operation-agents_api_v1_conversations_start_stream_request_inputs_agenthandoffentry_previous_agent_name\}

###### type \{#operation-agents_api_v1_conversations_start_stream_request_inputs_agenthandoffentry_type\}

_Default Value:_ `"agent.handoff"`

###### instructions \{#operation-agents_api_v1_conversations_start_stream_request_instructions\}

###### metadata \{#operation-agents_api_v1_conversations_start_stream_request_metadata\}

###### model \{#operation-agents_api_v1_conversations_start_stream_request_model\}

###### name \{#operation-agents_api_v1_conversations_start_stream_request_name\}

###### store \{#operation-agents_api_v1_conversations_start_stream_request_store\}

###### stream \{#operation-agents_api_v1_conversations_start_stream_request_stream\}

_Default Value:_ `true`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-agents_api_v1_conversations_start_stream_request_tools\}

##### FunctionTool \{#operation-agents_api_v1_conversations_start_stream_request_tools_functiontool\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### function \{#operation-agents_api_v1_conversations_start_stream_request_tools_functiontool_function\}

##### Function \{#operation-agents_api_v1_conversations_start_stream_request_tools_functiontool_function_function\}

###### description \{#operation-agents_api_v1_conversations_start_stream_request_tools_functiontool_function_function_description\}

_Default Value:_ `""`

###### name \{#operation-agents_api_v1_conversations_start_stream_request_tools_functiontool_function_function_name\}

###### parameters \{#operation-agents_api_v1_conversations_start_stream_request_tools_functiontool_function_function_parameters\}

###### strict \{#operation-agents_api_v1_conversations_start_stream_request_tools_functiontool_function_function_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_api_v1_conversations_start_stream_request_tools_functiontool_type\}

_Default Value:_ `"function"`

##### WebSearchTool \{#operation-agents_api_v1_conversations_start_stream_request_tools_websearchtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_conversations_start_stream_request_tools_websearchtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_conversations_start_stream_request_tools_websearchtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_conversations_start_stream_request_tools_websearchtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_conversations_start_stream_request_tools_websearchtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_conversations_start_stream_request_tools_websearchtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_conversations_start_stream_request_tools_websearchtool_type\}

_Default Value:_ `"web_search"`

##### WebSearchPremiumTool \{#operation-agents_api_v1_conversations_start_stream_request_tools_websearchpremiumtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_conversations_start_stream_request_tools_websearchpremiumtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_conversations_start_stream_request_tools_websearchpremiumtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_conversations_start_stream_request_tools_websearchpremiumtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_conversations_start_stream_request_tools_websearchpremiumtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_conversations_start_stream_request_tools_websearchpremiumtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_conversations_start_stream_request_tools_websearchpremiumtool_type\}

_Default Value:_ `"web_search_premium"`

##### CodeInterpreterTool \{#operation-agents_api_v1_conversations_start_stream_request_tools_codeinterpretertool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_conversations_start_stream_request_tools_codeinterpretertool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_conversations_start_stream_request_tools_codeinterpretertool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_conversations_start_stream_request_tools_codeinterpretertool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_conversations_start_stream_request_tools_codeinterpretertool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_conversations_start_stream_request_tools_codeinterpretertool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_conversations_start_stream_request_tools_codeinterpretertool_type\}

_Default Value:_ `"code_interpreter"`

##### ImageGenerationTool \{#operation-agents_api_v1_conversations_start_stream_request_tools_imagegenerationtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_conversations_start_stream_request_tools_imagegenerationtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_conversations_start_stream_request_tools_imagegenerationtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_conversations_start_stream_request_tools_imagegenerationtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_conversations_start_stream_request_tools_imagegenerationtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_conversations_start_stream_request_tools_imagegenerationtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_conversations_start_stream_request_tools_imagegenerationtool_type\}

_Default Value:_ `"image_generation"`

##### DocumentLibraryTool \{#operation-agents_api_v1_conversations_start_stream_request_tools_documentlibrarytool\}

###### library_ids \{#operation-agents_api_v1_conversations_start_stream_request_tools_documentlibrarytool_library_ids\}

Ids of the library in which to search.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_conversations_start_stream_request_tools_documentlibrarytool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_conversations_start_stream_request_tools_documentlibrarytool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_conversations_start_stream_request_tools_documentlibrarytool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_conversations_start_stream_request_tools_documentlibrarytool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_conversations_start_stream_request_tools_documentlibrarytool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_conversations_start_stream_request_tools_documentlibrarytool_type\}

_Default Value:_ `"document_library"`

##### CustomConnector \{#operation-agents_api_v1_conversations_start_stream_request_tools_customconnector\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### authorization \{#operation-agents_api_v1_conversations_start_stream_request_tools_customconnector_authorization\}

Deprecated: per-request connector credentials will be removed. Authenticate the connector through the Connectors API instead.

##### OAuth2TokenAuth \{#operation-agents_api_v1_conversations_start_stream_request_tools_customconnector_authorization_oauth2tokenauth\}

###### type \{#operation-agents_api_v1_conversations_start_stream_request_tools_customconnector_authorization_oauth2tokenauth_type\}

_Default Value:_ `"oauth2-token"`

###### value \{#operation-agents_api_v1_conversations_start_stream_request_tools_customconnector_authorization_oauth2tokenauth_value\}

##### APIKeyAuth \{#operation-agents_api_v1_conversations_start_stream_request_tools_customconnector_authorization_apikeyauth\}

###### type \{#operation-agents_api_v1_conversations_start_stream_request_tools_customconnector_authorization_apikeyauth_type\}

_Default Value:_ `"api-key"`

###### value \{#operation-agents_api_v1_conversations_start_stream_request_tools_customconnector_authorization_apikeyauth_value\}

###### connector_id \{#operation-agents_api_v1_conversations_start_stream_request_tools_customconnector_connector_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_conversations_start_stream_request_tools_customconnector_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_conversations_start_stream_request_tools_customconnector_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_conversations_start_stream_request_tools_customconnector_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_conversations_start_stream_request_tools_customconnector_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_conversations_start_stream_request_tools_customconnector_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_conversations_start_stream_request_tools_customconnector_type\}

_Default Value:_ `"connector"`

#### Responses Examples \{#operation-agents_api_v1_conversations_start_stream_responses-examples\}

200

```json
null
```

#### Server-Side Events \{#operation-agents_api_v1_conversations_start_stream_responses\}

200

<FrontMatterDisplayType
/>

Successful Response

##### ConversationEvents \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data\}

##### ResponseStartedEvent \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_responsestartedevent\}

###### conversation_id \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_responsestartedevent_conversation_id\}

###### created_at \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_responsestartedevent_created_at\}

###### type \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_responsestartedevent_type\}

_Default Value:_ `"conversation.response.started"`

##### ResponseDoneEvent \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_responsedoneevent\}

###### created_at \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_responsedoneevent_created_at\}

###### type \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_responsedoneevent_type\}

_Default Value:_ `"conversation.response.done"`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### usage \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_responsedoneevent_usage\}

##### ConversationUsageInfo \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_responsedoneevent_usage_conversationusageinfo\}

###### completion_tokens \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_responsedoneevent_usage_conversationusageinfo_completion_tokens\}

_Default Value:_ `0`

###### connector_tokens \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_responsedoneevent_usage_conversationusageinfo_connector_tokens\}

###### connectors \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_responsedoneevent_usage_conversationusageinfo_connectors\}

###### prompt_tokens \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_responsedoneevent_usage_conversationusageinfo_prompt_tokens\}

_Default Value:_ `0`

###### total_tokens \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_responsedoneevent_usage_conversationusageinfo_total_tokens\}

_Default Value:_ `0`

##### ResponseErrorEvent \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_responseerrorevent\}

###### code \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_responseerrorevent_code\}

###### created_at \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_responseerrorevent_created_at\}

###### message \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_responseerrorevent_message\}

###### type \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_responseerrorevent_type\}

_Default Value:_ `"conversation.response.error"`

##### ToolExecutionStartedEvent \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_toolexecutionstartedevent\}

###### agent_id \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_toolexecutionstartedevent_agent_id\}

###### arguments \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_toolexecutionstartedevent_arguments\}

###### created_at \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_toolexecutionstartedevent_created_at\}

###### id \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_toolexecutionstartedevent_id\}

###### model \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_toolexecutionstartedevent_model\}

###### name \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_toolexecutionstartedevent_name\}

###### output_index \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_toolexecutionstartedevent_output_index\}

_Default Value:_ `0`

###### type \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_toolexecutionstartedevent_type\}

_Default Value:_ `"tool.execution.started"`

##### ToolExecutionDeltaEvent \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondeltaevent\}

###### arguments \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondeltaevent_arguments\}

###### created_at \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondeltaevent_created_at\}

###### id \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondeltaevent_id\}

###### name \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondeltaevent_name\}

###### output_index \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondeltaevent_output_index\}

_Default Value:_ `0`

###### type \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondeltaevent_type\}

_Default Value:_ `"tool.execution.delta"`

##### ToolExecutionDoneEvent \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondoneevent\}

###### created_at \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondoneevent_created_at\}

###### id \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondoneevent_id\}

###### info \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondoneevent_info\}

###### name \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondoneevent_name\}

###### output_index \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondoneevent_output_index\}

_Default Value:_ `0`

###### type \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondoneevent_type\}

_Default Value:_ `"tool.execution.done"`

##### MessageOutputEvent \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent\}

###### agent_id \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_agent_id\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content\}

##### TextChunk \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_textchunk\}

###### text \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### ToolFileChunk \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolfilechunk\}

###### file_id \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolfilechunk_file_id\}

###### file_name \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolfilechunk_file_name\}

###### file_type \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolfilechunk_file_type\}

###### tool \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolfilechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolfilechunk_type\}

_Default Value:_ `"tool_file"`

##### DocumentURLChunk \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_documenturlchunk\}

###### document_name \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_documenturlchunk_document_url\}

###### type \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ThinkChunk \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk\}

###### closed \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking\}

##### TextChunk \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolreferencechunk_url\}

###### content_index \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_index\}

_Default Value:_ `0`

###### created_at \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_created_at\}

###### id \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_id\}

###### model \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_model\}

###### output_index \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_output_index\}

_Default Value:_ `0`

###### role \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_role\}

_Default Value:_ `"assistant"`

###### type \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_type\}

_Default Value:_ `"message.output.delta"`

##### FunctionCallEvent \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_functioncallevent\}

###### agent_id \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_functioncallevent_agent_id\}

###### arguments \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_functioncallevent_arguments\}

###### confirmation_status \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_functioncallevent_confirmation_status\}

###### created_at \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_functioncallevent_created_at\}

###### id \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_functioncallevent_id\}

###### model \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_functioncallevent_model\}

###### name \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_functioncallevent_name\}

###### output_index \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_functioncallevent_output_index\}

_Default Value:_ `0`

###### tool_call_id \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_functioncallevent_tool_call_id\}

###### type \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_functioncallevent_type\}

_Default Value:_ `"function.call.delta"`

##### AgentHandoffStartedEvent \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffstartedevent\}

###### created_at \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffstartedevent_created_at\}

###### id \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffstartedevent_id\}

###### output_index \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffstartedevent_output_index\}

_Default Value:_ `0`

###### previous_agent_id \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffstartedevent_previous_agent_id\}

###### previous_agent_name \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffstartedevent_previous_agent_name\}

###### type \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffstartedevent_type\}

_Default Value:_ `"agent.handoff.started"`

##### AgentHandoffDoneEvent \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffdoneevent\}

###### created_at \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffdoneevent_created_at\}

###### id \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffdoneevent_id\}

###### next_agent_id \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffdoneevent_next_agent_id\}

###### next_agent_name \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffdoneevent_next_agent_name\}

###### output_index \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffdoneevent_output_index\}

_Default Value:_ `0`

###### type \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffdoneevent_type\}

_Default Value:_ `"agent.handoff.done"`

###### event \{#operation-agents_api_v1_conversations_start_stream_responses_200_text-event-stream_conversationevents_event\}

Server side events sent when streaming a conversation response.

### <b>POST</b> /v1/conversations/\{conversation\_id\}\#stream \{#operation-agents_api_v1_conversations_append_stream\}

_Append new entries to an existing conversation._

Run completion on the history of the conversation and the user entries. Return the new created entries.

TypeScript

```typescript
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

```

Python

```python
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

```

cURL

```curl
curl https://api.mistral.ai/v1/conversations/{conversation_id}#stream \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Parameters \{#operation-agents_api_v1_conversations_append_stream_parameters\}

###### conversation_id \{#operation-agents_api_v1_conversations_append_stream_parameters_conversation_id\}

ID of the conversation to which we append entries.

#### Request Example \{#operation-agents_api_v1_conversations_append_stream_request-examples\}

```json
{}
```

#### Request Body \{#operation-agents_api_v1_conversations_append_stream_request\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### completion_args \{#operation-agents_api_v1_conversations_append_stream_request_completion_args\}

White-listed arguments from the completion API

##### CompletionArgs \{#operation-agents_api_v1_conversations_append_stream_request_completion_args_completionargs\}

White-listed arguments from the completion API

###### frequency_penalty \{#operation-agents_api_v1_conversations_append_stream_request_completion_args_completionargs_frequency_penalty\}

###### max_tokens \{#operation-agents_api_v1_conversations_append_stream_request_completion_args_completionargs_max_tokens\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prediction \{#operation-agents_api_v1_conversations_append_stream_request_completion_args_completionargs_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

##### Prediction \{#operation-agents_api_v1_conversations_append_stream_request_completion_args_completionargs_prediction_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

###### content \{#operation-agents_api_v1_conversations_append_stream_request_completion_args_completionargs_prediction_prediction_content\}

_Default Value:_ `""`

###### type \{#operation-agents_api_v1_conversations_append_stream_request_completion_args_completionargs_prediction_prediction_type\}

_Default Value:_ `"content"`

###### presence_penalty \{#operation-agents_api_v1_conversations_append_stream_request_completion_args_completionargs_presence_penalty\}

###### random_seed \{#operation-agents_api_v1_conversations_append_stream_request_completion_args_completionargs_random_seed\}

###### reasoning_effort \{#operation-agents_api_v1_conversations_append_stream_request_completion_args_completionargs_reasoning_effort\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### response_format \{#operation-agents_api_v1_conversations_append_stream_request_completion_args_completionargs_response_format\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

##### ResponseFormat \{#operation-agents_api_v1_conversations_append_stream_request_completion_args_completionargs_response_format_responseformat\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### json_schema \{#operation-agents_api_v1_conversations_append_stream_request_completion_args_completionargs_response_format_responseformat_json_schema\}

##### JsonSchema \{#operation-agents_api_v1_conversations_append_stream_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema\}

###### description \{#operation-agents_api_v1_conversations_append_stream_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_description\}

###### name \{#operation-agents_api_v1_conversations_append_stream_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_name\}

###### schema_definition \{#operation-agents_api_v1_conversations_append_stream_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_schema_definition\}

###### strict \{#operation-agents_api_v1_conversations_append_stream_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_api_v1_conversations_append_stream_request_completion_args_completionargs_response_format_responseformat_type\}

###### stop \{#operation-agents_api_v1_conversations_append_stream_request_completion_args_completionargs_stop\}

###### temperature \{#operation-agents_api_v1_conversations_append_stream_request_completion_args_completionargs_temperature\}

###### tool_choice \{#operation-agents_api_v1_conversations_append_stream_request_completion_args_completionargs_tool_choice\}

###### top_p \{#operation-agents_api_v1_conversations_append_stream_request_completion_args_completionargs_top_p\}

###### handoff_execution \{#operation-agents_api_v1_conversations_append_stream_request_handoff_execution\}

_Default Value:_ `"server"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### inputs \{#operation-agents_api_v1_conversations_append_stream_request_inputs\}

##### MessageInputEntry \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry\}

Representation of an input message inside the conversation.

###### completed_at \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_completed_at\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content\}

##### TextChunk \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_textchunk\}

###### text \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### ToolFileChunk \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_toolfilechunk\}

###### file_id \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_toolfilechunk_file_id\}

###### file_name \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_toolfilechunk_file_name\}

###### file_type \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_toolfilechunk_file_type\}

###### tool \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_toolfilechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_toolfilechunk_type\}

_Default Value:_ `"tool_file"`

##### DocumentURLChunk \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_documenturlchunk\}

###### document_name \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_documenturlchunk_document_url\}

###### type \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ThinkChunk \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_thinkchunk\}

###### closed \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_thinkchunk_thinking\}

##### TextChunk \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

###### created_at \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_id\}

###### object \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_object\}

_Default Value:_ `"entry"`

###### prefix \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_prefix\}

_Default Value:_ `false`

###### role \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_role\}

###### type \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageinputentry_type\}

_Default Value:_ `"message.input"`

##### MessageOutputEntry \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry\}

###### agent_id \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_agent_id\}

###### completed_at \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_completed_at\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content\}

##### TextChunk \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_textchunk\}

###### text \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### ToolFileChunk \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_toolfilechunk\}

###### file_id \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_toolfilechunk_file_id\}

###### file_name \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_toolfilechunk_file_name\}

###### file_type \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_toolfilechunk_file_type\}

###### tool \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_toolfilechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_toolfilechunk_type\}

_Default Value:_ `"tool_file"`

##### DocumentURLChunk \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_documenturlchunk\}

###### document_name \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_documenturlchunk_document_url\}

###### type \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ThinkChunk \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_thinkchunk\}

###### closed \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking\}

##### TextChunk \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_content_toolreferencechunk_url\}

###### created_at \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_id\}

###### model \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_model\}

###### object \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_object\}

_Default Value:_ `"entry"`

###### role \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_role\}

_Default Value:_ `"assistant"`

###### type \{#operation-agents_api_v1_conversations_append_stream_request_inputs_messageoutputentry_type\}

_Default Value:_ `"message.output"`

##### FunctionResultEntry \{#operation-agents_api_v1_conversations_append_stream_request_inputs_functionresultentry\}

###### completed_at \{#operation-agents_api_v1_conversations_append_stream_request_inputs_functionresultentry_completed_at\}

###### created_at \{#operation-agents_api_v1_conversations_append_stream_request_inputs_functionresultentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_append_stream_request_inputs_functionresultentry_id\}

###### object \{#operation-agents_api_v1_conversations_append_stream_request_inputs_functionresultentry_object\}

_Default Value:_ `"entry"`

###### result \{#operation-agents_api_v1_conversations_append_stream_request_inputs_functionresultentry_result\}

###### tool_call_id \{#operation-agents_api_v1_conversations_append_stream_request_inputs_functionresultentry_tool_call_id\}

###### type \{#operation-agents_api_v1_conversations_append_stream_request_inputs_functionresultentry_type\}

_Default Value:_ `"function.result"`

##### FunctionCallEntry \{#operation-agents_api_v1_conversations_append_stream_request_inputs_functioncallentry\}

###### agent_id \{#operation-agents_api_v1_conversations_append_stream_request_inputs_functioncallentry_agent_id\}

###### arguments \{#operation-agents_api_v1_conversations_append_stream_request_inputs_functioncallentry_arguments\}

###### completed_at \{#operation-agents_api_v1_conversations_append_stream_request_inputs_functioncallentry_completed_at\}

###### confirmation_status \{#operation-agents_api_v1_conversations_append_stream_request_inputs_functioncallentry_confirmation_status\}

###### created_at \{#operation-agents_api_v1_conversations_append_stream_request_inputs_functioncallentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_append_stream_request_inputs_functioncallentry_id\}

###### model \{#operation-agents_api_v1_conversations_append_stream_request_inputs_functioncallentry_model\}

###### name \{#operation-agents_api_v1_conversations_append_stream_request_inputs_functioncallentry_name\}

###### object \{#operation-agents_api_v1_conversations_append_stream_request_inputs_functioncallentry_object\}

_Default Value:_ `"entry"`

###### tool_call_id \{#operation-agents_api_v1_conversations_append_stream_request_inputs_functioncallentry_tool_call_id\}

###### type \{#operation-agents_api_v1_conversations_append_stream_request_inputs_functioncallentry_type\}

_Default Value:_ `"function.call"`

##### ToolExecutionEntry \{#operation-agents_api_v1_conversations_append_stream_request_inputs_toolexecutionentry\}

###### agent_id \{#operation-agents_api_v1_conversations_append_stream_request_inputs_toolexecutionentry_agent_id\}

###### arguments \{#operation-agents_api_v1_conversations_append_stream_request_inputs_toolexecutionentry_arguments\}

###### completed_at \{#operation-agents_api_v1_conversations_append_stream_request_inputs_toolexecutionentry_completed_at\}

###### created_at \{#operation-agents_api_v1_conversations_append_stream_request_inputs_toolexecutionentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_append_stream_request_inputs_toolexecutionentry_id\}

###### info \{#operation-agents_api_v1_conversations_append_stream_request_inputs_toolexecutionentry_info\}

###### model \{#operation-agents_api_v1_conversations_append_stream_request_inputs_toolexecutionentry_model\}

###### name \{#operation-agents_api_v1_conversations_append_stream_request_inputs_toolexecutionentry_name\}

###### object \{#operation-agents_api_v1_conversations_append_stream_request_inputs_toolexecutionentry_object\}

_Default Value:_ `"entry"`

###### type \{#operation-agents_api_v1_conversations_append_stream_request_inputs_toolexecutionentry_type\}

_Default Value:_ `"tool.execution"`

##### AgentHandoffEntry \{#operation-agents_api_v1_conversations_append_stream_request_inputs_agenthandoffentry\}

###### completed_at \{#operation-agents_api_v1_conversations_append_stream_request_inputs_agenthandoffentry_completed_at\}

###### created_at \{#operation-agents_api_v1_conversations_append_stream_request_inputs_agenthandoffentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_append_stream_request_inputs_agenthandoffentry_id\}

###### next_agent_id \{#operation-agents_api_v1_conversations_append_stream_request_inputs_agenthandoffentry_next_agent_id\}

###### next_agent_name \{#operation-agents_api_v1_conversations_append_stream_request_inputs_agenthandoffentry_next_agent_name\}

###### object \{#operation-agents_api_v1_conversations_append_stream_request_inputs_agenthandoffentry_object\}

_Default Value:_ `"entry"`

###### previous_agent_id \{#operation-agents_api_v1_conversations_append_stream_request_inputs_agenthandoffentry_previous_agent_id\}

###### previous_agent_name \{#operation-agents_api_v1_conversations_append_stream_request_inputs_agenthandoffentry_previous_agent_name\}

###### type \{#operation-agents_api_v1_conversations_append_stream_request_inputs_agenthandoffentry_type\}

_Default Value:_ `"agent.handoff"`

###### store \{#operation-agents_api_v1_conversations_append_stream_request_store\}

Whether to store the results into our servers or not.

_Default Value:_ `true`

###### stream \{#operation-agents_api_v1_conversations_append_stream_request_stream\}

_Default Value:_ `true`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tool_confirmations \{#operation-agents_api_v1_conversations_append_stream_request_tool_confirmations\}

##### ToolCallConfirmation \{#operation-agents_api_v1_conversations_append_stream_request_tool_confirmations_toolcallconfirmation\}

###### confirmation \{#operation-agents_api_v1_conversations_append_stream_request_tool_confirmations_toolcallconfirmation_confirmation\}

###### tool_call_id \{#operation-agents_api_v1_conversations_append_stream_request_tool_confirmations_toolcallconfirmation_tool_call_id\}

#### Responses Examples \{#operation-agents_api_v1_conversations_append_stream_responses-examples\}

200

```json
null
```

#### Server-Side Events \{#operation-agents_api_v1_conversations_append_stream_responses\}

200

<FrontMatterDisplayType
/>

Successful Response

##### ConversationEvents \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data\}

##### ResponseStartedEvent \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_responsestartedevent\}

###### conversation_id \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_responsestartedevent_conversation_id\}

###### created_at \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_responsestartedevent_created_at\}

###### type \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_responsestartedevent_type\}

_Default Value:_ `"conversation.response.started"`

##### ResponseDoneEvent \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_responsedoneevent\}

###### created_at \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_responsedoneevent_created_at\}

###### type \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_responsedoneevent_type\}

_Default Value:_ `"conversation.response.done"`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### usage \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_responsedoneevent_usage\}

##### ConversationUsageInfo \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_responsedoneevent_usage_conversationusageinfo\}

###### completion_tokens \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_responsedoneevent_usage_conversationusageinfo_completion_tokens\}

_Default Value:_ `0`

###### connector_tokens \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_responsedoneevent_usage_conversationusageinfo_connector_tokens\}

###### connectors \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_responsedoneevent_usage_conversationusageinfo_connectors\}

###### prompt_tokens \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_responsedoneevent_usage_conversationusageinfo_prompt_tokens\}

_Default Value:_ `0`

###### total_tokens \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_responsedoneevent_usage_conversationusageinfo_total_tokens\}

_Default Value:_ `0`

##### ResponseErrorEvent \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_responseerrorevent\}

###### code \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_responseerrorevent_code\}

###### created_at \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_responseerrorevent_created_at\}

###### message \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_responseerrorevent_message\}

###### type \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_responseerrorevent_type\}

_Default Value:_ `"conversation.response.error"`

##### ToolExecutionStartedEvent \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_toolexecutionstartedevent\}

###### agent_id \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_toolexecutionstartedevent_agent_id\}

###### arguments \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_toolexecutionstartedevent_arguments\}

###### created_at \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_toolexecutionstartedevent_created_at\}

###### id \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_toolexecutionstartedevent_id\}

###### model \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_toolexecutionstartedevent_model\}

###### name \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_toolexecutionstartedevent_name\}

###### output_index \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_toolexecutionstartedevent_output_index\}

_Default Value:_ `0`

###### type \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_toolexecutionstartedevent_type\}

_Default Value:_ `"tool.execution.started"`

##### ToolExecutionDeltaEvent \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondeltaevent\}

###### arguments \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondeltaevent_arguments\}

###### created_at \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondeltaevent_created_at\}

###### id \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondeltaevent_id\}

###### name \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondeltaevent_name\}

###### output_index \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondeltaevent_output_index\}

_Default Value:_ `0`

###### type \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondeltaevent_type\}

_Default Value:_ `"tool.execution.delta"`

##### ToolExecutionDoneEvent \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondoneevent\}

###### created_at \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondoneevent_created_at\}

###### id \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondoneevent_id\}

###### info \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondoneevent_info\}

###### name \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondoneevent_name\}

###### output_index \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondoneevent_output_index\}

_Default Value:_ `0`

###### type \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondoneevent_type\}

_Default Value:_ `"tool.execution.done"`

##### MessageOutputEvent \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent\}

###### agent_id \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_agent_id\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content\}

##### TextChunk \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_textchunk\}

###### text \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### ToolFileChunk \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolfilechunk\}

###### file_id \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolfilechunk_file_id\}

###### file_name \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolfilechunk_file_name\}

###### file_type \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolfilechunk_file_type\}

###### tool \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolfilechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolfilechunk_type\}

_Default Value:_ `"tool_file"`

##### DocumentURLChunk \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_documenturlchunk\}

###### document_name \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_documenturlchunk_document_url\}

###### type \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ThinkChunk \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk\}

###### closed \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking\}

##### TextChunk \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolreferencechunk_url\}

###### content_index \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_index\}

_Default Value:_ `0`

###### created_at \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_created_at\}

###### id \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_id\}

###### model \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_model\}

###### output_index \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_output_index\}

_Default Value:_ `0`

###### role \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_role\}

_Default Value:_ `"assistant"`

###### type \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_type\}

_Default Value:_ `"message.output.delta"`

##### FunctionCallEvent \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_functioncallevent\}

###### agent_id \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_functioncallevent_agent_id\}

###### arguments \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_functioncallevent_arguments\}

###### confirmation_status \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_functioncallevent_confirmation_status\}

###### created_at \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_functioncallevent_created_at\}

###### id \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_functioncallevent_id\}

###### model \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_functioncallevent_model\}

###### name \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_functioncallevent_name\}

###### output_index \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_functioncallevent_output_index\}

_Default Value:_ `0`

###### tool_call_id \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_functioncallevent_tool_call_id\}

###### type \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_functioncallevent_type\}

_Default Value:_ `"function.call.delta"`

##### AgentHandoffStartedEvent \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffstartedevent\}

###### created_at \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffstartedevent_created_at\}

###### id \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffstartedevent_id\}

###### output_index \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffstartedevent_output_index\}

_Default Value:_ `0`

###### previous_agent_id \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffstartedevent_previous_agent_id\}

###### previous_agent_name \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffstartedevent_previous_agent_name\}

###### type \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffstartedevent_type\}

_Default Value:_ `"agent.handoff.started"`

##### AgentHandoffDoneEvent \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffdoneevent\}

###### created_at \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffdoneevent_created_at\}

###### id \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffdoneevent_id\}

###### next_agent_id \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffdoneevent_next_agent_id\}

###### next_agent_name \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffdoneevent_next_agent_name\}

###### output_index \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffdoneevent_output_index\}

_Default Value:_ `0`

###### type \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffdoneevent_type\}

_Default Value:_ `"agent.handoff.done"`

###### event \{#operation-agents_api_v1_conversations_append_stream_responses_200_text-event-stream_conversationevents_event\}

Server side events sent when streaming a conversation response.

### <b>POST</b> /v1/conversations/\{conversation\_id\}/restart\#stream \{#operation-agents_api_v1_conversations_restart_stream\}

_Restart a conversation starting from a given entry._

Given a conversation_id and an id, recreate a conversation from this point and run completion. A new conversation is returned with the new entries returned.

TypeScript

```typescript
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

```

Python

```python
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

```

cURL

```curl
curl https://api.mistral.ai/v1/conversations/{conversation_id}/restart#stream \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "from_entry_id": "ipsum eiusmod"
}'
```

#### Parameters \{#operation-agents_api_v1_conversations_restart_stream_parameters\}

###### conversation_id \{#operation-agents_api_v1_conversations_restart_stream_parameters_conversation_id\}

ID of the original conversation which is being restarted.

#### Request Example \{#operation-agents_api_v1_conversations_restart_stream_request-examples\}

```json
{
  "from_entry_id": "ipsum eiusmod"
}
```

#### Request Body \{#operation-agents_api_v1_conversations_restart_stream_request\}

Request to restart a new conversation from a given entry in the conversation.

###### agent_version \{#operation-agents_api_v1_conversations_restart_stream_request_agent_version\}

Specific version of the agent to use when restarting. If not provided, uses the current version.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### completion_args \{#operation-agents_api_v1_conversations_restart_stream_request_completion_args\}

White-listed arguments from the completion API

##### CompletionArgs \{#operation-agents_api_v1_conversations_restart_stream_request_completion_args_completionargs\}

White-listed arguments from the completion API

###### frequency_penalty \{#operation-agents_api_v1_conversations_restart_stream_request_completion_args_completionargs_frequency_penalty\}

###### max_tokens \{#operation-agents_api_v1_conversations_restart_stream_request_completion_args_completionargs_max_tokens\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prediction \{#operation-agents_api_v1_conversations_restart_stream_request_completion_args_completionargs_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

##### Prediction \{#operation-agents_api_v1_conversations_restart_stream_request_completion_args_completionargs_prediction_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

###### content \{#operation-agents_api_v1_conversations_restart_stream_request_completion_args_completionargs_prediction_prediction_content\}

_Default Value:_ `""`

###### type \{#operation-agents_api_v1_conversations_restart_stream_request_completion_args_completionargs_prediction_prediction_type\}

_Default Value:_ `"content"`

###### presence_penalty \{#operation-agents_api_v1_conversations_restart_stream_request_completion_args_completionargs_presence_penalty\}

###### random_seed \{#operation-agents_api_v1_conversations_restart_stream_request_completion_args_completionargs_random_seed\}

###### reasoning_effort \{#operation-agents_api_v1_conversations_restart_stream_request_completion_args_completionargs_reasoning_effort\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### response_format \{#operation-agents_api_v1_conversations_restart_stream_request_completion_args_completionargs_response_format\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

##### ResponseFormat \{#operation-agents_api_v1_conversations_restart_stream_request_completion_args_completionargs_response_format_responseformat\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### json_schema \{#operation-agents_api_v1_conversations_restart_stream_request_completion_args_completionargs_response_format_responseformat_json_schema\}

##### JsonSchema \{#operation-agents_api_v1_conversations_restart_stream_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema\}

###### description \{#operation-agents_api_v1_conversations_restart_stream_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_description\}

###### name \{#operation-agents_api_v1_conversations_restart_stream_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_name\}

###### schema_definition \{#operation-agents_api_v1_conversations_restart_stream_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_schema_definition\}

###### strict \{#operation-agents_api_v1_conversations_restart_stream_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_api_v1_conversations_restart_stream_request_completion_args_completionargs_response_format_responseformat_type\}

###### stop \{#operation-agents_api_v1_conversations_restart_stream_request_completion_args_completionargs_stop\}

###### temperature \{#operation-agents_api_v1_conversations_restart_stream_request_completion_args_completionargs_temperature\}

###### tool_choice \{#operation-agents_api_v1_conversations_restart_stream_request_completion_args_completionargs_tool_choice\}

###### top_p \{#operation-agents_api_v1_conversations_restart_stream_request_completion_args_completionargs_top_p\}

###### from_entry_id \{#operation-agents_api_v1_conversations_restart_stream_request_from_entry_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### guardrails \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails\}

##### GuardrailConfig \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig\}

###### block_on_error \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_block_on_error\}

If true, return HTTP 403 and block request in the event of a server-side error

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v1 \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v1\}

##### ModerationLLMV1Config \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config\}

###### action \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds\}

##### ModerationLLMV1CategoryThresholds \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds\}

###### dangerous_and_criminal_content \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_dangerous_and_criminal_content\}

###### financial \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_health\}

###### law \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_law\}

###### pii \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_pii\}

###### selfharm \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_selfharm\}

###### sexual \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2411"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v2 \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v2\}

##### ModerationLLMV2Config \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config\}

###### action \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds\}

##### ModerationLLMV2CategoryThresholds \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds\}

###### criminal \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_criminal\}

###### dangerous \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_dangerous\}

###### financial \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_health\}

###### jailbreaking \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_jailbreaking\}

###### law \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_law\}

###### pii \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_pii\}

###### selfharm \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_selfharm\}

###### sexual \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_api_v1_conversations_restart_stream_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2603"`

###### handoff_execution \{#operation-agents_api_v1_conversations_restart_stream_request_handoff_execution\}

_Default Value:_ `"server"`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### inputs \{#operation-agents_api_v1_conversations_restart_stream_request_inputs\}

##### MessageInputEntry \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry\}

Representation of an input message inside the conversation.

###### completed_at \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_completed_at\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content\}

##### TextChunk \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_textchunk\}

###### text \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### ToolFileChunk \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_toolfilechunk\}

###### file_id \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_toolfilechunk_file_id\}

###### file_name \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_toolfilechunk_file_name\}

###### file_type \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_toolfilechunk_file_type\}

###### tool \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_toolfilechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_toolfilechunk_type\}

_Default Value:_ `"tool_file"`

##### DocumentURLChunk \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_documenturlchunk\}

###### document_name \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_documenturlchunk_document_url\}

###### type \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ThinkChunk \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_thinkchunk\}

###### closed \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_thinkchunk_thinking\}

##### TextChunk \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

###### created_at \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_id\}

###### object \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_object\}

_Default Value:_ `"entry"`

###### prefix \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_prefix\}

_Default Value:_ `false`

###### role \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_role\}

###### type \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageinputentry_type\}

_Default Value:_ `"message.input"`

##### MessageOutputEntry \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry\}

###### agent_id \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_agent_id\}

###### completed_at \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_completed_at\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content\}

##### TextChunk \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_textchunk\}

###### text \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### ToolFileChunk \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_toolfilechunk\}

###### file_id \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_toolfilechunk_file_id\}

###### file_name \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_toolfilechunk_file_name\}

###### file_type \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_toolfilechunk_file_type\}

###### tool \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_toolfilechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_toolfilechunk_type\}

_Default Value:_ `"tool_file"`

##### DocumentURLChunk \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_documenturlchunk\}

###### document_name \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_documenturlchunk_document_url\}

###### type \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ThinkChunk \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_thinkchunk\}

###### closed \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking\}

##### TextChunk \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_content_toolreferencechunk_url\}

###### created_at \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_id\}

###### model \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_model\}

###### object \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_object\}

_Default Value:_ `"entry"`

###### role \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_role\}

_Default Value:_ `"assistant"`

###### type \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_messageoutputentry_type\}

_Default Value:_ `"message.output"`

##### FunctionResultEntry \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_functionresultentry\}

###### completed_at \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_functionresultentry_completed_at\}

###### created_at \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_functionresultentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_functionresultentry_id\}

###### object \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_functionresultentry_object\}

_Default Value:_ `"entry"`

###### result \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_functionresultentry_result\}

###### tool_call_id \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_functionresultentry_tool_call_id\}

###### type \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_functionresultentry_type\}

_Default Value:_ `"function.result"`

##### FunctionCallEntry \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_functioncallentry\}

###### agent_id \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_functioncallentry_agent_id\}

###### arguments \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_functioncallentry_arguments\}

###### completed_at \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_functioncallentry_completed_at\}

###### confirmation_status \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_functioncallentry_confirmation_status\}

###### created_at \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_functioncallentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_functioncallentry_id\}

###### model \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_functioncallentry_model\}

###### name \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_functioncallentry_name\}

###### object \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_functioncallentry_object\}

_Default Value:_ `"entry"`

###### tool_call_id \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_functioncallentry_tool_call_id\}

###### type \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_functioncallentry_type\}

_Default Value:_ `"function.call"`

##### ToolExecutionEntry \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_toolexecutionentry\}

###### agent_id \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_toolexecutionentry_agent_id\}

###### arguments \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_toolexecutionentry_arguments\}

###### completed_at \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_toolexecutionentry_completed_at\}

###### created_at \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_toolexecutionentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_toolexecutionentry_id\}

###### info \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_toolexecutionentry_info\}

###### model \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_toolexecutionentry_model\}

###### name \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_toolexecutionentry_name\}

###### object \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_toolexecutionentry_object\}

_Default Value:_ `"entry"`

###### type \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_toolexecutionentry_type\}

_Default Value:_ `"tool.execution"`

##### AgentHandoffEntry \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_agenthandoffentry\}

###### completed_at \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_agenthandoffentry_completed_at\}

###### created_at \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_agenthandoffentry_created_at\}

###### id \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_agenthandoffentry_id\}

###### next_agent_id \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_agenthandoffentry_next_agent_id\}

###### next_agent_name \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_agenthandoffentry_next_agent_name\}

###### object \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_agenthandoffentry_object\}

_Default Value:_ `"entry"`

###### previous_agent_id \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_agenthandoffentry_previous_agent_id\}

###### previous_agent_name \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_agenthandoffentry_previous_agent_name\}

###### type \{#operation-agents_api_v1_conversations_restart_stream_request_inputs_agenthandoffentry_type\}

_Default Value:_ `"agent.handoff"`

###### metadata \{#operation-agents_api_v1_conversations_restart_stream_request_metadata\}

Custom metadata for the conversation.

###### store \{#operation-agents_api_v1_conversations_restart_stream_request_store\}

Whether to store the results into our servers or not.

_Default Value:_ `true`

###### stream \{#operation-agents_api_v1_conversations_restart_stream_request_stream\}

_Default Value:_ `true`

#### Responses Examples \{#operation-agents_api_v1_conversations_restart_stream_responses-examples\}

200

```json
null
```

#### Server-Side Events \{#operation-agents_api_v1_conversations_restart_stream_responses\}

200

<FrontMatterDisplayType
/>

Successful Response

##### ConversationEvents \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data\}

##### ResponseStartedEvent \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_responsestartedevent\}

###### conversation_id \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_responsestartedevent_conversation_id\}

###### created_at \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_responsestartedevent_created_at\}

###### type \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_responsestartedevent_type\}

_Default Value:_ `"conversation.response.started"`

##### ResponseDoneEvent \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_responsedoneevent\}

###### created_at \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_responsedoneevent_created_at\}

###### type \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_responsedoneevent_type\}

_Default Value:_ `"conversation.response.done"`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### usage \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_responsedoneevent_usage\}

##### ConversationUsageInfo \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_responsedoneevent_usage_conversationusageinfo\}

###### completion_tokens \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_responsedoneevent_usage_conversationusageinfo_completion_tokens\}

_Default Value:_ `0`

###### connector_tokens \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_responsedoneevent_usage_conversationusageinfo_connector_tokens\}

###### connectors \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_responsedoneevent_usage_conversationusageinfo_connectors\}

###### prompt_tokens \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_responsedoneevent_usage_conversationusageinfo_prompt_tokens\}

_Default Value:_ `0`

###### total_tokens \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_responsedoneevent_usage_conversationusageinfo_total_tokens\}

_Default Value:_ `0`

##### ResponseErrorEvent \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_responseerrorevent\}

###### code \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_responseerrorevent_code\}

###### created_at \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_responseerrorevent_created_at\}

###### message \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_responseerrorevent_message\}

###### type \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_responseerrorevent_type\}

_Default Value:_ `"conversation.response.error"`

##### ToolExecutionStartedEvent \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_toolexecutionstartedevent\}

###### agent_id \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_toolexecutionstartedevent_agent_id\}

###### arguments \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_toolexecutionstartedevent_arguments\}

###### created_at \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_toolexecutionstartedevent_created_at\}

###### id \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_toolexecutionstartedevent_id\}

###### model \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_toolexecutionstartedevent_model\}

###### name \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_toolexecutionstartedevent_name\}

###### output_index \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_toolexecutionstartedevent_output_index\}

_Default Value:_ `0`

###### type \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_toolexecutionstartedevent_type\}

_Default Value:_ `"tool.execution.started"`

##### ToolExecutionDeltaEvent \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondeltaevent\}

###### arguments \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondeltaevent_arguments\}

###### created_at \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondeltaevent_created_at\}

###### id \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondeltaevent_id\}

###### name \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondeltaevent_name\}

###### output_index \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondeltaevent_output_index\}

_Default Value:_ `0`

###### type \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondeltaevent_type\}

_Default Value:_ `"tool.execution.delta"`

##### ToolExecutionDoneEvent \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondoneevent\}

###### created_at \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondoneevent_created_at\}

###### id \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondoneevent_id\}

###### info \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondoneevent_info\}

###### name \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondoneevent_name\}

###### output_index \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondoneevent_output_index\}

_Default Value:_ `0`

###### type \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_toolexecutiondoneevent_type\}

_Default Value:_ `"tool.execution.done"`

##### MessageOutputEvent \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent\}

###### agent_id \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_agent_id\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content\}

##### TextChunk \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_textchunk\}

###### text \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### ToolFileChunk \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolfilechunk\}

###### file_id \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolfilechunk_file_id\}

###### file_name \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolfilechunk_file_name\}

###### file_type \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolfilechunk_file_type\}

###### tool \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolfilechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolfilechunk_type\}

_Default Value:_ `"tool_file"`

##### DocumentURLChunk \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_documenturlchunk\}

###### document_name \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_documenturlchunk_document_url\}

###### type \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ThinkChunk \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk\}

###### closed \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking\}

##### TextChunk \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### ToolReferenceChunk \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolreferencechunk\}

###### description \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolreferencechunk_description\}

###### favicon \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolreferencechunk_favicon\}

###### title \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolreferencechunk_title\}

###### tool \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolreferencechunk_tool\}

###### type \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_toolreferencechunk_url\}

###### content_index \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_content_index\}

_Default Value:_ `0`

###### created_at \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_created_at\}

###### id \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_id\}

###### model \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_model\}

###### output_index \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_output_index\}

_Default Value:_ `0`

###### role \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_role\}

_Default Value:_ `"assistant"`

###### type \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_messageoutputevent_type\}

_Default Value:_ `"message.output.delta"`

##### FunctionCallEvent \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_functioncallevent\}

###### agent_id \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_functioncallevent_agent_id\}

###### arguments \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_functioncallevent_arguments\}

###### confirmation_status \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_functioncallevent_confirmation_status\}

###### created_at \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_functioncallevent_created_at\}

###### id \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_functioncallevent_id\}

###### model \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_functioncallevent_model\}

###### name \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_functioncallevent_name\}

###### output_index \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_functioncallevent_output_index\}

_Default Value:_ `0`

###### tool_call_id \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_functioncallevent_tool_call_id\}

###### type \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_functioncallevent_type\}

_Default Value:_ `"function.call.delta"`

##### AgentHandoffStartedEvent \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffstartedevent\}

###### created_at \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffstartedevent_created_at\}

###### id \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffstartedevent_id\}

###### output_index \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffstartedevent_output_index\}

_Default Value:_ `0`

###### previous_agent_id \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffstartedevent_previous_agent_id\}

###### previous_agent_name \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffstartedevent_previous_agent_name\}

###### type \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffstartedevent_type\}

_Default Value:_ `"agent.handoff.started"`

##### AgentHandoffDoneEvent \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffdoneevent\}

###### created_at \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffdoneevent_created_at\}

###### id \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffdoneevent_id\}

###### next_agent_id \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffdoneevent_next_agent_id\}

###### next_agent_name \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffdoneevent_next_agent_name\}

###### output_index \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffdoneevent_output_index\}

_Default Value:_ `0`

###### type \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_data_agenthandoffdoneevent_type\}

_Default Value:_ `"agent.handoff.done"`

###### event \{#operation-agents_api_v1_conversations_restart_stream_responses_200_text-event-stream_conversationevents_event\}

Server side events sent when streaming a conversation response.
