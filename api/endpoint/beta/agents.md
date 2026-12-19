# Beta Agents

Source: /api/endpoint/beta/agents

> (beta) Agents API

## Beta Agents Endpoints

(beta) Agents API

### <b>GET</b> /v1/agents \{#operation-agents_api_v1_agents_list\}

_List agent entities._

Retrieve a list of agent entities sorted by creation time. Deprecated: some features such as agent sharing are not supported by this endpoint. Use the cursor-paginated `GET /v1/agents/pages` instead.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.agents.list({});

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

    res = mistral.beta.agents.list(page=0, page_size=20)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/agents \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-agents_api_v1_agents_list_parameters\}

###### page \{#operation-agents_api_v1_agents_list_parameters_page\}

Page number (0-indexed)

###### page_size \{#operation-agents_api_v1_agents_list_parameters_page_size\}

Number of agents per page

###### deployment_chat \{#operation-agents_api_v1_agents_list_parameters_deployment_chat\}

###### sources \{#operation-agents_api_v1_agents_list_parameters_sources\}

###### name \{#operation-agents_api_v1_agents_list_parameters_name\}

Filter by agent name

###### search \{#operation-agents_api_v1_agents_list_parameters_search\}

Search agents by name or ID

###### id \{#operation-agents_api_v1_agents_list_parameters_id\}

###### metadata \{#operation-agents_api_v1_agents_list_parameters_metadata\}

#### Responses Examples \{#operation-agents_api_v1_agents_list_responses-examples\}

200

```json
[
  {
    "created_at": "2025-10-07T20:56:01.974Z",
    "deployment_chat": false,
    "id": "ipsum eiusmod",
    "model": "consequat do",
    "name": "reprehenderit ut dolore",
    "source": "occaecat dolor sit",
    "updated_at": "2025-10-07T20:56:01.974Z",
    "version": 87,
    "versions": [
      14
    ]
  }
]
```

#### Responses \{#operation-agents_api_v1_agents_list_responses\}

200

<FrontMatterDisplayType
/>

Successful Response

##### Agent \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### completion_args \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_completion_args\}

White-listed arguments from the completion API

##### CompletionArgs \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_completion_args_completionargs\}

White-listed arguments from the completion API

###### frequency_penalty \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_completion_args_completionargs_frequency_penalty\}

###### max_tokens \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_completion_args_completionargs_max_tokens\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prediction \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_completion_args_completionargs_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

##### Prediction \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_completion_args_completionargs_prediction_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

###### content \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_completion_args_completionargs_prediction_prediction_content\}

_Default Value:_ `""`

###### type \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_completion_args_completionargs_prediction_prediction_type\}

_Default Value:_ `"content"`

###### presence_penalty \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_completion_args_completionargs_presence_penalty\}

###### random_seed \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_completion_args_completionargs_random_seed\}

###### reasoning_effort \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_completion_args_completionargs_reasoning_effort\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### response_format \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_completion_args_completionargs_response_format\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

##### ResponseFormat \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_completion_args_completionargs_response_format_responseformat\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### json_schema \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_completion_args_completionargs_response_format_responseformat_json_schema\}

##### JsonSchema \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema\}

###### description \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_description\}

###### name \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_name\}

###### schema_definition \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_schema_definition\}

###### strict \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_completion_args_completionargs_response_format_responseformat_type\}

###### stop \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_completion_args_completionargs_stop\}

###### temperature \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_completion_args_completionargs_temperature\}

###### tool_choice \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_completion_args_completionargs_tool_choice\}

###### top_p \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_completion_args_completionargs_top_p\}

###### created_at \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_created_at\}

###### deployment_chat \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_deployment_chat\}

###### description \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_description\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### guardrails \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails\}

##### GuardrailConfig \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig\}

###### block_on_error \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_block_on_error\}

If true, return HTTP 403 and block request in the event of a server-side error

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v1 \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v1\}

##### ModerationLLMV1Config \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config\}

###### action \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds\}

##### ModerationLLMV1CategoryThresholds \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds\}

###### dangerous_and_criminal_content \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_dangerous_and_criminal_content\}

###### financial \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_health\}

###### law \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_law\}

###### pii \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_pii\}

###### selfharm \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_selfharm\}

###### sexual \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2411"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v2 \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2\}

##### ModerationLLMV2Config \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config\}

###### action \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds\}

##### ModerationLLMV2CategoryThresholds \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds\}

###### criminal \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_criminal\}

###### dangerous \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_dangerous\}

###### financial \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_health\}

###### jailbreaking \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_jailbreaking\}

###### law \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_law\}

###### pii \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_pii\}

###### selfharm \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_selfharm\}

###### sexual \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2603"`

###### handoffs \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_handoffs\}

###### id \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_id\}

###### instructions \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_instructions\}

Instruction prompt the model will follow during the conversation.

###### metadata \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_metadata\}

###### model \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_model\}

###### name \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_name\}

###### object \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_object\}

_Default Value:_ `"agent"`

###### owner_id \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_owner_id\}

###### source \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_source\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools\}

List of tools which are available to the model during the conversation.

##### FunctionTool \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_functiontool\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### function \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_functiontool_function\}

##### Function \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_functiontool_function_function\}

###### description \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_functiontool_function_function_description\}

_Default Value:_ `""`

###### name \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_functiontool_function_function_name\}

###### parameters \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_functiontool_function_function_parameters\}

###### strict \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_functiontool_function_function_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_functiontool_type\}

_Default Value:_ `"function"`

##### WebSearchTool \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_websearchtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_websearchtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_websearchtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_websearchtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_websearchtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_websearchtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_websearchtool_type\}

_Default Value:_ `"web_search"`

##### WebSearchPremiumTool \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_websearchpremiumtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_websearchpremiumtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_websearchpremiumtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_websearchpremiumtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_websearchpremiumtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_websearchpremiumtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_websearchpremiumtool_type\}

_Default Value:_ `"web_search_premium"`

##### CodeInterpreterTool \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_codeinterpretertool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_codeinterpretertool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_codeinterpretertool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_codeinterpretertool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_codeinterpretertool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_codeinterpretertool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_codeinterpretertool_type\}

_Default Value:_ `"code_interpreter"`

##### ImageGenerationTool \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_imagegenerationtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_imagegenerationtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_imagegenerationtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_imagegenerationtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_imagegenerationtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_imagegenerationtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_imagegenerationtool_type\}

_Default Value:_ `"image_generation"`

##### DocumentLibraryTool \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_documentlibrarytool\}

###### library_ids \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_documentlibrarytool_library_ids\}

Ids of the library in which to search.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_documentlibrarytool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_documentlibrarytool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_documentlibrarytool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_documentlibrarytool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_documentlibrarytool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_documentlibrarytool_type\}

_Default Value:_ `"document_library"`

##### CustomConnector \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_customconnector\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### authorization \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_customconnector_authorization\}

Deprecated: per-request connector credentials will be removed. Authenticate the connector through the Connectors API instead.

##### OAuth2TokenAuth \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_customconnector_authorization_oauth2tokenauth\}

###### type \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_customconnector_authorization_oauth2tokenauth_type\}

_Default Value:_ `"oauth2-token"`

###### value \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_customconnector_authorization_oauth2tokenauth_value\}

##### APIKeyAuth \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_customconnector_authorization_apikeyauth\}

###### type \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_customconnector_authorization_apikeyauth_type\}

_Default Value:_ `"api-key"`

###### value \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_customconnector_authorization_apikeyauth_value\}

###### connector_id \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_customconnector_connector_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_customconnector_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_customconnector_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_customconnector_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_customconnector_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_customconnector_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_tools_customconnector_type\}

_Default Value:_ `"connector"`

###### updated_at \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_updated_at\}

###### version \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_version\}

###### version_message \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_version_message\}

###### versions \{#operation-agents_api_v1_agents_list_responses_200_application-json_agent_versions\}

### <b>POST</b> /v1/agents \{#operation-agents_api_v1_agents_create\}

_Create a agent that can be used within a conversation._

Create a new agent giving it instructions, tools, description. The agent is then available to be used as a regular assistant in a conversation or as part of an agent pool from which it can be used.

TypeScript

```typescript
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

```

Python

```python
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

```

cURL

```curl
curl https://api.mistral.ai/v1/agents \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "model": "ipsum eiusmod",
  "name": "consequat do"
}'
```

#### Request Example \{#operation-agents_api_v1_agents_create_request-examples\}

```json
{
  "model": "ipsum eiusmod",
  "name": "consequat do"
}
```

#### Request Body \{#operation-agents_api_v1_agents_create_request\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### completion_args \{#operation-agents_api_v1_agents_create_request_completion_args\}

White-listed arguments from the completion API

##### CompletionArgs \{#operation-agents_api_v1_agents_create_request_completion_args_completionargs\}

White-listed arguments from the completion API

###### frequency_penalty \{#operation-agents_api_v1_agents_create_request_completion_args_completionargs_frequency_penalty\}

###### max_tokens \{#operation-agents_api_v1_agents_create_request_completion_args_completionargs_max_tokens\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prediction \{#operation-agents_api_v1_agents_create_request_completion_args_completionargs_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

##### Prediction \{#operation-agents_api_v1_agents_create_request_completion_args_completionargs_prediction_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

###### content \{#operation-agents_api_v1_agents_create_request_completion_args_completionargs_prediction_prediction_content\}

_Default Value:_ `""`

###### type \{#operation-agents_api_v1_agents_create_request_completion_args_completionargs_prediction_prediction_type\}

_Default Value:_ `"content"`

###### presence_penalty \{#operation-agents_api_v1_agents_create_request_completion_args_completionargs_presence_penalty\}

###### random_seed \{#operation-agents_api_v1_agents_create_request_completion_args_completionargs_random_seed\}

###### reasoning_effort \{#operation-agents_api_v1_agents_create_request_completion_args_completionargs_reasoning_effort\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### response_format \{#operation-agents_api_v1_agents_create_request_completion_args_completionargs_response_format\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

##### ResponseFormat \{#operation-agents_api_v1_agents_create_request_completion_args_completionargs_response_format_responseformat\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### json_schema \{#operation-agents_api_v1_agents_create_request_completion_args_completionargs_response_format_responseformat_json_schema\}

##### JsonSchema \{#operation-agents_api_v1_agents_create_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema\}

###### description \{#operation-agents_api_v1_agents_create_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_description\}

###### name \{#operation-agents_api_v1_agents_create_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_name\}

###### schema_definition \{#operation-agents_api_v1_agents_create_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_schema_definition\}

###### strict \{#operation-agents_api_v1_agents_create_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_api_v1_agents_create_request_completion_args_completionargs_response_format_responseformat_type\}

###### stop \{#operation-agents_api_v1_agents_create_request_completion_args_completionargs_stop\}

###### temperature \{#operation-agents_api_v1_agents_create_request_completion_args_completionargs_temperature\}

###### tool_choice \{#operation-agents_api_v1_agents_create_request_completion_args_completionargs_tool_choice\}

###### top_p \{#operation-agents_api_v1_agents_create_request_completion_args_completionargs_top_p\}

###### description \{#operation-agents_api_v1_agents_create_request_description\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### guardrails \{#operation-agents_api_v1_agents_create_request_guardrails\}

##### GuardrailConfig \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig\}

###### block_on_error \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_block_on_error\}

If true, return HTTP 403 and block request in the event of a server-side error

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v1 \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v1\}

##### ModerationLLMV1Config \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config\}

###### action \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds\}

##### ModerationLLMV1CategoryThresholds \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds\}

###### dangerous_and_criminal_content \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_dangerous_and_criminal_content\}

###### financial \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_health\}

###### law \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_law\}

###### pii \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_pii\}

###### selfharm \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_selfharm\}

###### sexual \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2411"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v2 \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v2\}

##### ModerationLLMV2Config \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config\}

###### action \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds\}

##### ModerationLLMV2CategoryThresholds \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds\}

###### criminal \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_criminal\}

###### dangerous \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_dangerous\}

###### financial \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_health\}

###### jailbreaking \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_jailbreaking\}

###### law \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_law\}

###### pii \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_pii\}

###### selfharm \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_selfharm\}

###### sexual \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_api_v1_agents_create_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2603"`

###### handoffs \{#operation-agents_api_v1_agents_create_request_handoffs\}

###### instructions \{#operation-agents_api_v1_agents_create_request_instructions\}

Instruction prompt the model will follow during the conversation.

###### metadata \{#operation-agents_api_v1_agents_create_request_metadata\}

###### model \{#operation-agents_api_v1_agents_create_request_model\}

###### name \{#operation-agents_api_v1_agents_create_request_name\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-agents_api_v1_agents_create_request_tools\}

List of tools which are available to the model during the conversation.

##### FunctionTool \{#operation-agents_api_v1_agents_create_request_tools_functiontool\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### function \{#operation-agents_api_v1_agents_create_request_tools_functiontool_function\}

##### Function \{#operation-agents_api_v1_agents_create_request_tools_functiontool_function_function\}

###### description \{#operation-agents_api_v1_agents_create_request_tools_functiontool_function_function_description\}

_Default Value:_ `""`

###### name \{#operation-agents_api_v1_agents_create_request_tools_functiontool_function_function_name\}

###### parameters \{#operation-agents_api_v1_agents_create_request_tools_functiontool_function_function_parameters\}

###### strict \{#operation-agents_api_v1_agents_create_request_tools_functiontool_function_function_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_api_v1_agents_create_request_tools_functiontool_type\}

_Default Value:_ `"function"`

##### WebSearchTool \{#operation-agents_api_v1_agents_create_request_tools_websearchtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_create_request_tools_websearchtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_create_request_tools_websearchtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_create_request_tools_websearchtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_create_request_tools_websearchtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_create_request_tools_websearchtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_create_request_tools_websearchtool_type\}

_Default Value:_ `"web_search"`

##### WebSearchPremiumTool \{#operation-agents_api_v1_agents_create_request_tools_websearchpremiumtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_create_request_tools_websearchpremiumtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_create_request_tools_websearchpremiumtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_create_request_tools_websearchpremiumtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_create_request_tools_websearchpremiumtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_create_request_tools_websearchpremiumtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_create_request_tools_websearchpremiumtool_type\}

_Default Value:_ `"web_search_premium"`

##### CodeInterpreterTool \{#operation-agents_api_v1_agents_create_request_tools_codeinterpretertool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_create_request_tools_codeinterpretertool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_create_request_tools_codeinterpretertool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_create_request_tools_codeinterpretertool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_create_request_tools_codeinterpretertool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_create_request_tools_codeinterpretertool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_create_request_tools_codeinterpretertool_type\}

_Default Value:_ `"code_interpreter"`

##### ImageGenerationTool \{#operation-agents_api_v1_agents_create_request_tools_imagegenerationtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_create_request_tools_imagegenerationtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_create_request_tools_imagegenerationtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_create_request_tools_imagegenerationtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_create_request_tools_imagegenerationtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_create_request_tools_imagegenerationtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_create_request_tools_imagegenerationtool_type\}

_Default Value:_ `"image_generation"`

##### DocumentLibraryTool \{#operation-agents_api_v1_agents_create_request_tools_documentlibrarytool\}

###### library_ids \{#operation-agents_api_v1_agents_create_request_tools_documentlibrarytool_library_ids\}

Ids of the library in which to search.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_create_request_tools_documentlibrarytool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_create_request_tools_documentlibrarytool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_create_request_tools_documentlibrarytool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_create_request_tools_documentlibrarytool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_create_request_tools_documentlibrarytool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_create_request_tools_documentlibrarytool_type\}

_Default Value:_ `"document_library"`

##### CustomConnector \{#operation-agents_api_v1_agents_create_request_tools_customconnector\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### authorization \{#operation-agents_api_v1_agents_create_request_tools_customconnector_authorization\}

Deprecated: per-request connector credentials will be removed. Authenticate the connector through the Connectors API instead.

##### OAuth2TokenAuth \{#operation-agents_api_v1_agents_create_request_tools_customconnector_authorization_oauth2tokenauth\}

###### type \{#operation-agents_api_v1_agents_create_request_tools_customconnector_authorization_oauth2tokenauth_type\}

_Default Value:_ `"oauth2-token"`

###### value \{#operation-agents_api_v1_agents_create_request_tools_customconnector_authorization_oauth2tokenauth_value\}

##### APIKeyAuth \{#operation-agents_api_v1_agents_create_request_tools_customconnector_authorization_apikeyauth\}

###### type \{#operation-agents_api_v1_agents_create_request_tools_customconnector_authorization_apikeyauth_type\}

_Default Value:_ `"api-key"`

###### value \{#operation-agents_api_v1_agents_create_request_tools_customconnector_authorization_apikeyauth_value\}

###### connector_id \{#operation-agents_api_v1_agents_create_request_tools_customconnector_connector_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_create_request_tools_customconnector_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_create_request_tools_customconnector_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_create_request_tools_customconnector_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_create_request_tools_customconnector_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_create_request_tools_customconnector_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_create_request_tools_customconnector_type\}

_Default Value:_ `"connector"`

###### version_message \{#operation-agents_api_v1_agents_create_request_version_message\}

#### Responses Examples \{#operation-agents_api_v1_agents_create_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "deployment_chat": false,
  "id": "ipsum eiusmod",
  "model": "consequat do",
  "name": "reprehenderit ut dolore",
  "source": "occaecat dolor sit",
  "updated_at": "2025-10-07T20:56:01.974Z",
  "version": 87,
  "versions": [
    14
  ]
}
```

#### Responses \{#operation-agents_api_v1_agents_create_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### completion_args \{#operation-agents_api_v1_agents_create_responses_200_application-json_completion_args\}

White-listed arguments from the completion API

##### CompletionArgs \{#operation-agents_api_v1_agents_create_responses_200_application-json_completion_args_completionargs\}

White-listed arguments from the completion API

###### frequency_penalty \{#operation-agents_api_v1_agents_create_responses_200_application-json_completion_args_completionargs_frequency_penalty\}

###### max_tokens \{#operation-agents_api_v1_agents_create_responses_200_application-json_completion_args_completionargs_max_tokens\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prediction \{#operation-agents_api_v1_agents_create_responses_200_application-json_completion_args_completionargs_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

##### Prediction \{#operation-agents_api_v1_agents_create_responses_200_application-json_completion_args_completionargs_prediction_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

###### content \{#operation-agents_api_v1_agents_create_responses_200_application-json_completion_args_completionargs_prediction_prediction_content\}

_Default Value:_ `""`

###### type \{#operation-agents_api_v1_agents_create_responses_200_application-json_completion_args_completionargs_prediction_prediction_type\}

_Default Value:_ `"content"`

###### presence_penalty \{#operation-agents_api_v1_agents_create_responses_200_application-json_completion_args_completionargs_presence_penalty\}

###### random_seed \{#operation-agents_api_v1_agents_create_responses_200_application-json_completion_args_completionargs_random_seed\}

###### reasoning_effort \{#operation-agents_api_v1_agents_create_responses_200_application-json_completion_args_completionargs_reasoning_effort\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### response_format \{#operation-agents_api_v1_agents_create_responses_200_application-json_completion_args_completionargs_response_format\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

##### ResponseFormat \{#operation-agents_api_v1_agents_create_responses_200_application-json_completion_args_completionargs_response_format_responseformat\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### json_schema \{#operation-agents_api_v1_agents_create_responses_200_application-json_completion_args_completionargs_response_format_responseformat_json_schema\}

##### JsonSchema \{#operation-agents_api_v1_agents_create_responses_200_application-json_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema\}

###### description \{#operation-agents_api_v1_agents_create_responses_200_application-json_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_description\}

###### name \{#operation-agents_api_v1_agents_create_responses_200_application-json_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_name\}

###### schema_definition \{#operation-agents_api_v1_agents_create_responses_200_application-json_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_schema_definition\}

###### strict \{#operation-agents_api_v1_agents_create_responses_200_application-json_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_api_v1_agents_create_responses_200_application-json_completion_args_completionargs_response_format_responseformat_type\}

###### stop \{#operation-agents_api_v1_agents_create_responses_200_application-json_completion_args_completionargs_stop\}

###### temperature \{#operation-agents_api_v1_agents_create_responses_200_application-json_completion_args_completionargs_temperature\}

###### tool_choice \{#operation-agents_api_v1_agents_create_responses_200_application-json_completion_args_completionargs_tool_choice\}

###### top_p \{#operation-agents_api_v1_agents_create_responses_200_application-json_completion_args_completionargs_top_p\}

###### created_at \{#operation-agents_api_v1_agents_create_responses_200_application-json_created_at\}

###### deployment_chat \{#operation-agents_api_v1_agents_create_responses_200_application-json_deployment_chat\}

###### description \{#operation-agents_api_v1_agents_create_responses_200_application-json_description\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### guardrails \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails\}

##### GuardrailConfig \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig\}

###### block_on_error \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_block_on_error\}

If true, return HTTP 403 and block request in the event of a server-side error

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v1 \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1\}

##### ModerationLLMV1Config \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config\}

###### action \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds\}

##### ModerationLLMV1CategoryThresholds \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds\}

###### dangerous_and_criminal_content \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_dangerous_and_criminal_content\}

###### financial \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_health\}

###### law \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_law\}

###### pii \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_pii\}

###### selfharm \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_selfharm\}

###### sexual \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2411"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v2 \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2\}

##### ModerationLLMV2Config \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config\}

###### action \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds\}

##### ModerationLLMV2CategoryThresholds \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds\}

###### criminal \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_criminal\}

###### dangerous \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_dangerous\}

###### financial \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_health\}

###### jailbreaking \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_jailbreaking\}

###### law \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_law\}

###### pii \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_pii\}

###### selfharm \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_selfharm\}

###### sexual \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_api_v1_agents_create_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2603"`

###### handoffs \{#operation-agents_api_v1_agents_create_responses_200_application-json_handoffs\}

###### id \{#operation-agents_api_v1_agents_create_responses_200_application-json_id\}

###### instructions \{#operation-agents_api_v1_agents_create_responses_200_application-json_instructions\}

Instruction prompt the model will follow during the conversation.

###### metadata \{#operation-agents_api_v1_agents_create_responses_200_application-json_metadata\}

###### model \{#operation-agents_api_v1_agents_create_responses_200_application-json_model\}

###### name \{#operation-agents_api_v1_agents_create_responses_200_application-json_name\}

###### object \{#operation-agents_api_v1_agents_create_responses_200_application-json_object\}

_Default Value:_ `"agent"`

###### owner_id \{#operation-agents_api_v1_agents_create_responses_200_application-json_owner_id\}

###### source \{#operation-agents_api_v1_agents_create_responses_200_application-json_source\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools\}

List of tools which are available to the model during the conversation.

##### FunctionTool \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_functiontool\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### function \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_functiontool_function\}

##### Function \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_functiontool_function_function\}

###### description \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_functiontool_function_function_description\}

_Default Value:_ `""`

###### name \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_functiontool_function_function_name\}

###### parameters \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_functiontool_function_function_parameters\}

###### strict \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_functiontool_function_function_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_functiontool_type\}

_Default Value:_ `"function"`

##### WebSearchTool \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_websearchtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_websearchtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_websearchtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_websearchtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_websearchtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_websearchtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_websearchtool_type\}

_Default Value:_ `"web_search"`

##### WebSearchPremiumTool \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_websearchpremiumtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_websearchpremiumtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_websearchpremiumtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_websearchpremiumtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_websearchpremiumtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_websearchpremiumtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_websearchpremiumtool_type\}

_Default Value:_ `"web_search_premium"`

##### CodeInterpreterTool \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_codeinterpretertool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_codeinterpretertool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_codeinterpretertool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_codeinterpretertool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_codeinterpretertool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_codeinterpretertool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_codeinterpretertool_type\}

_Default Value:_ `"code_interpreter"`

##### ImageGenerationTool \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_imagegenerationtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_imagegenerationtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_imagegenerationtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_imagegenerationtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_imagegenerationtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_imagegenerationtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_imagegenerationtool_type\}

_Default Value:_ `"image_generation"`

##### DocumentLibraryTool \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_documentlibrarytool\}

###### library_ids \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_documentlibrarytool_library_ids\}

Ids of the library in which to search.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_documentlibrarytool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_documentlibrarytool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_documentlibrarytool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_documentlibrarytool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_documentlibrarytool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_documentlibrarytool_type\}

_Default Value:_ `"document_library"`

##### CustomConnector \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_customconnector\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### authorization \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_customconnector_authorization\}

Deprecated: per-request connector credentials will be removed. Authenticate the connector through the Connectors API instead.

##### OAuth2TokenAuth \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_customconnector_authorization_oauth2tokenauth\}

###### type \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_customconnector_authorization_oauth2tokenauth_type\}

_Default Value:_ `"oauth2-token"`

###### value \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_customconnector_authorization_oauth2tokenauth_value\}

##### APIKeyAuth \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_customconnector_authorization_apikeyauth\}

###### type \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_customconnector_authorization_apikeyauth_type\}

_Default Value:_ `"api-key"`

###### value \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_customconnector_authorization_apikeyauth_value\}

###### connector_id \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_customconnector_connector_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_customconnector_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_customconnector_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_customconnector_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_customconnector_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_customconnector_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_create_responses_200_application-json_tools_customconnector_type\}

_Default Value:_ `"connector"`

###### updated_at \{#operation-agents_api_v1_agents_create_responses_200_application-json_updated_at\}

###### version \{#operation-agents_api_v1_agents_create_responses_200_application-json_version\}

###### version_message \{#operation-agents_api_v1_agents_create_responses_200_application-json_version_message\}

###### versions \{#operation-agents_api_v1_agents_create_responses_200_application-json_versions\}

### <b>GET</b> /v1/agents/pages \{#operation-agents_api_v1_agents_list_pages\}

_List agent entities, cursor-paginated._

Retrieve a page of agent entities. Unlike the deprecated `GET /v1/agents`, this endpoint paginates by opaque cursor and honors per-agent sharing, returning only agents the caller is authorized to see.

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.beta.agents.list_pages(page_size=20)

    while res is not None:
        # Handle items

        res = res.next()

```

cURL

```curl
curl https://api.mistral.ai/v1/agents/pages \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-agents_api_v1_agents_list_pages_parameters\}

###### page_size \{#operation-agents_api_v1_agents_list_pages_parameters_page_size\}

Number of agents per page

###### deployment_chat \{#operation-agents_api_v1_agents_list_pages_parameters_deployment_chat\}

###### sources \{#operation-agents_api_v1_agents_list_pages_parameters_sources\}

###### name \{#operation-agents_api_v1_agents_list_pages_parameters_name\}

Filter by agent name

###### search \{#operation-agents_api_v1_agents_list_pages_parameters_search\}

Search agents by name or ID

###### id \{#operation-agents_api_v1_agents_list_pages_parameters_id\}

###### metadata \{#operation-agents_api_v1_agents_list_pages_parameters_metadata\}

###### page_token \{#operation-agents_api_v1_agents_list_pages_parameters_page_token\}

Opaque cursor from a previous response's next_page_token. When set, results page forward from the cursor.

#### Responses Examples \{#operation-agents_api_v1_agents_list_pages_responses-examples\}

200

```json
{
  "data": [
    {
      "created_at": "2025-10-07T20:56:01.974Z",
      "deployment_chat": false,
      "id": "ipsum eiusmod",
      "model": "consequat do",
      "name": "reprehenderit ut dolore",
      "source": "occaecat dolor sit",
      "updated_at": "2025-10-07T20:56:01.974Z",
      "version": 87,
      "versions": [
        14
      ]
    }
  ]
}
```

#### Responses \{#operation-agents_api_v1_agents_list_pages_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data\}

Successful Response

##### Agent \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### completion_args \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_completion_args\}

White-listed arguments from the completion API

##### CompletionArgs \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_completion_args_completionargs\}

White-listed arguments from the completion API

###### frequency_penalty \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_completion_args_completionargs_frequency_penalty\}

###### max_tokens \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_completion_args_completionargs_max_tokens\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prediction \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_completion_args_completionargs_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

##### Prediction \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_completion_args_completionargs_prediction_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

###### content \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_completion_args_completionargs_prediction_prediction_content\}

_Default Value:_ `""`

###### type \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_completion_args_completionargs_prediction_prediction_type\}

_Default Value:_ `"content"`

###### presence_penalty \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_completion_args_completionargs_presence_penalty\}

###### random_seed \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_completion_args_completionargs_random_seed\}

###### reasoning_effort \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_completion_args_completionargs_reasoning_effort\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### response_format \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_completion_args_completionargs_response_format\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

##### ResponseFormat \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_completion_args_completionargs_response_format_responseformat\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### json_schema \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_completion_args_completionargs_response_format_responseformat_json_schema\}

##### JsonSchema \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema\}

###### description \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_description\}

###### name \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_name\}

###### schema_definition \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_schema_definition\}

###### strict \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_completion_args_completionargs_response_format_responseformat_type\}

###### stop \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_completion_args_completionargs_stop\}

###### temperature \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_completion_args_completionargs_temperature\}

###### tool_choice \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_completion_args_completionargs_tool_choice\}

###### top_p \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_completion_args_completionargs_top_p\}

###### created_at \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_created_at\}

###### deployment_chat \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_deployment_chat\}

###### description \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_description\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### guardrails \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails\}

##### GuardrailConfig \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig\}

###### block_on_error \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_block_on_error\}

If true, return HTTP 403 and block request in the event of a server-side error

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v1 \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v1\}

##### ModerationLLMV1Config \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config\}

###### action \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds\}

##### ModerationLLMV1CategoryThresholds \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds\}

###### dangerous_and_criminal_content \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_dangerous_and_criminal_content\}

###### financial \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_health\}

###### law \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_law\}

###### pii \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_pii\}

###### selfharm \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_selfharm\}

###### sexual \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2411"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v2 \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v2\}

##### ModerationLLMV2Config \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config\}

###### action \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds\}

##### ModerationLLMV2CategoryThresholds \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds\}

###### criminal \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_criminal\}

###### dangerous \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_dangerous\}

###### financial \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_health\}

###### jailbreaking \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_jailbreaking\}

###### law \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_law\}

###### pii \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_pii\}

###### selfharm \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_selfharm\}

###### sexual \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2603"`

###### handoffs \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_handoffs\}

###### id \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_id\}

###### instructions \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_instructions\}

Instruction prompt the model will follow during the conversation.

###### metadata \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_metadata\}

###### model \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_model\}

###### name \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_name\}

###### object \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_object\}

_Default Value:_ `"agent"`

###### owner_id \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_owner_id\}

###### source \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_source\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools\}

List of tools which are available to the model during the conversation.

##### FunctionTool \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_functiontool\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### function \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_functiontool_function\}

##### Function \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_functiontool_function_function\}

###### description \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_functiontool_function_function_description\}

_Default Value:_ `""`

###### name \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_functiontool_function_function_name\}

###### parameters \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_functiontool_function_function_parameters\}

###### strict \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_functiontool_function_function_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_functiontool_type\}

_Default Value:_ `"function"`

##### WebSearchTool \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_websearchtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_websearchtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_websearchtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_websearchtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_websearchtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_websearchtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_websearchtool_type\}

_Default Value:_ `"web_search"`

##### WebSearchPremiumTool \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_websearchpremiumtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_websearchpremiumtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_websearchpremiumtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_websearchpremiumtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_websearchpremiumtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_websearchpremiumtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_websearchpremiumtool_type\}

_Default Value:_ `"web_search_premium"`

##### CodeInterpreterTool \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_codeinterpretertool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_codeinterpretertool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_codeinterpretertool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_codeinterpretertool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_codeinterpretertool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_codeinterpretertool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_codeinterpretertool_type\}

_Default Value:_ `"code_interpreter"`

##### ImageGenerationTool \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_imagegenerationtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_imagegenerationtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_imagegenerationtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_imagegenerationtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_imagegenerationtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_imagegenerationtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_imagegenerationtool_type\}

_Default Value:_ `"image_generation"`

##### DocumentLibraryTool \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_documentlibrarytool\}

###### library_ids \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_documentlibrarytool_library_ids\}

Ids of the library in which to search.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_documentlibrarytool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_documentlibrarytool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_documentlibrarytool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_documentlibrarytool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_documentlibrarytool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_documentlibrarytool_type\}

_Default Value:_ `"document_library"`

##### CustomConnector \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_customconnector\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### authorization \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_customconnector_authorization\}

Deprecated: per-request connector credentials will be removed. Authenticate the connector through the Connectors API instead.

##### OAuth2TokenAuth \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_customconnector_authorization_oauth2tokenauth\}

###### type \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_customconnector_authorization_oauth2tokenauth_type\}

_Default Value:_ `"oauth2-token"`

###### value \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_customconnector_authorization_oauth2tokenauth_value\}

##### APIKeyAuth \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_customconnector_authorization_apikeyauth\}

###### type \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_customconnector_authorization_apikeyauth_type\}

_Default Value:_ `"api-key"`

###### value \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_customconnector_authorization_apikeyauth_value\}

###### connector_id \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_customconnector_connector_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_customconnector_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_customconnector_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_customconnector_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_customconnector_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_customconnector_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_tools_customconnector_type\}

_Default Value:_ `"connector"`

###### updated_at \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_updated_at\}

###### version \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_version\}

###### version_message \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_version_message\}

###### versions \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_data_agent_versions\}

###### next_page_token \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_next_page_token\}

###### object \{#operation-agents_api_v1_agents_list_pages_responses_200_application-json_object\}

_Default Value:_ `"list"`

### <b>GET</b> /v1/agents/\{agent\_id\} \{#operation-agents_api_v1_agents_get\}

_Retrieve an agent entity._

Given an agent, retrieve an agent entity with its attributes. The agent_version parameter can be an integer version number or a string alias.

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.beta.agents.get(agent_id="<id>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/agents/{agent_id} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-agents_api_v1_agents_get_parameters\}

###### agent_id \{#operation-agents_api_v1_agents_get_parameters_agent_id\}

###### agent_version \{#operation-agents_api_v1_agents_get_parameters_agent_version\}

#### Responses Examples \{#operation-agents_api_v1_agents_get_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "deployment_chat": false,
  "id": "ipsum eiusmod",
  "model": "consequat do",
  "name": "reprehenderit ut dolore",
  "source": "occaecat dolor sit",
  "updated_at": "2025-10-07T20:56:01.974Z",
  "version": 87,
  "versions": [
    14
  ]
}
```

#### Responses \{#operation-agents_api_v1_agents_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### completion_args \{#operation-agents_api_v1_agents_get_responses_200_application-json_completion_args\}

White-listed arguments from the completion API

##### CompletionArgs \{#operation-agents_api_v1_agents_get_responses_200_application-json_completion_args_completionargs\}

White-listed arguments from the completion API

###### frequency_penalty \{#operation-agents_api_v1_agents_get_responses_200_application-json_completion_args_completionargs_frequency_penalty\}

###### max_tokens \{#operation-agents_api_v1_agents_get_responses_200_application-json_completion_args_completionargs_max_tokens\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prediction \{#operation-agents_api_v1_agents_get_responses_200_application-json_completion_args_completionargs_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

##### Prediction \{#operation-agents_api_v1_agents_get_responses_200_application-json_completion_args_completionargs_prediction_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

###### content \{#operation-agents_api_v1_agents_get_responses_200_application-json_completion_args_completionargs_prediction_prediction_content\}

_Default Value:_ `""`

###### type \{#operation-agents_api_v1_agents_get_responses_200_application-json_completion_args_completionargs_prediction_prediction_type\}

_Default Value:_ `"content"`

###### presence_penalty \{#operation-agents_api_v1_agents_get_responses_200_application-json_completion_args_completionargs_presence_penalty\}

###### random_seed \{#operation-agents_api_v1_agents_get_responses_200_application-json_completion_args_completionargs_random_seed\}

###### reasoning_effort \{#operation-agents_api_v1_agents_get_responses_200_application-json_completion_args_completionargs_reasoning_effort\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### response_format \{#operation-agents_api_v1_agents_get_responses_200_application-json_completion_args_completionargs_response_format\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

##### ResponseFormat \{#operation-agents_api_v1_agents_get_responses_200_application-json_completion_args_completionargs_response_format_responseformat\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### json_schema \{#operation-agents_api_v1_agents_get_responses_200_application-json_completion_args_completionargs_response_format_responseformat_json_schema\}

##### JsonSchema \{#operation-agents_api_v1_agents_get_responses_200_application-json_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema\}

###### description \{#operation-agents_api_v1_agents_get_responses_200_application-json_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_description\}

###### name \{#operation-agents_api_v1_agents_get_responses_200_application-json_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_name\}

###### schema_definition \{#operation-agents_api_v1_agents_get_responses_200_application-json_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_schema_definition\}

###### strict \{#operation-agents_api_v1_agents_get_responses_200_application-json_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_api_v1_agents_get_responses_200_application-json_completion_args_completionargs_response_format_responseformat_type\}

###### stop \{#operation-agents_api_v1_agents_get_responses_200_application-json_completion_args_completionargs_stop\}

###### temperature \{#operation-agents_api_v1_agents_get_responses_200_application-json_completion_args_completionargs_temperature\}

###### tool_choice \{#operation-agents_api_v1_agents_get_responses_200_application-json_completion_args_completionargs_tool_choice\}

###### top_p \{#operation-agents_api_v1_agents_get_responses_200_application-json_completion_args_completionargs_top_p\}

###### created_at \{#operation-agents_api_v1_agents_get_responses_200_application-json_created_at\}

###### deployment_chat \{#operation-agents_api_v1_agents_get_responses_200_application-json_deployment_chat\}

###### description \{#operation-agents_api_v1_agents_get_responses_200_application-json_description\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### guardrails \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails\}

##### GuardrailConfig \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig\}

###### block_on_error \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_block_on_error\}

If true, return HTTP 403 and block request in the event of a server-side error

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v1 \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1\}

##### ModerationLLMV1Config \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config\}

###### action \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds\}

##### ModerationLLMV1CategoryThresholds \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds\}

###### dangerous_and_criminal_content \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_dangerous_and_criminal_content\}

###### financial \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_health\}

###### law \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_law\}

###### pii \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_pii\}

###### selfharm \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_selfharm\}

###### sexual \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2411"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v2 \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2\}

##### ModerationLLMV2Config \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config\}

###### action \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds\}

##### ModerationLLMV2CategoryThresholds \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds\}

###### criminal \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_criminal\}

###### dangerous \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_dangerous\}

###### financial \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_health\}

###### jailbreaking \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_jailbreaking\}

###### law \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_law\}

###### pii \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_pii\}

###### selfharm \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_selfharm\}

###### sexual \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_api_v1_agents_get_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2603"`

###### handoffs \{#operation-agents_api_v1_agents_get_responses_200_application-json_handoffs\}

###### id \{#operation-agents_api_v1_agents_get_responses_200_application-json_id\}

###### instructions \{#operation-agents_api_v1_agents_get_responses_200_application-json_instructions\}

Instruction prompt the model will follow during the conversation.

###### metadata \{#operation-agents_api_v1_agents_get_responses_200_application-json_metadata\}

###### model \{#operation-agents_api_v1_agents_get_responses_200_application-json_model\}

###### name \{#operation-agents_api_v1_agents_get_responses_200_application-json_name\}

###### object \{#operation-agents_api_v1_agents_get_responses_200_application-json_object\}

_Default Value:_ `"agent"`

###### owner_id \{#operation-agents_api_v1_agents_get_responses_200_application-json_owner_id\}

###### source \{#operation-agents_api_v1_agents_get_responses_200_application-json_source\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools\}

List of tools which are available to the model during the conversation.

##### FunctionTool \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_functiontool\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### function \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_functiontool_function\}

##### Function \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_functiontool_function_function\}

###### description \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_functiontool_function_function_description\}

_Default Value:_ `""`

###### name \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_functiontool_function_function_name\}

###### parameters \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_functiontool_function_function_parameters\}

###### strict \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_functiontool_function_function_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_functiontool_type\}

_Default Value:_ `"function"`

##### WebSearchTool \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_websearchtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_websearchtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_websearchtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_websearchtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_websearchtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_websearchtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_websearchtool_type\}

_Default Value:_ `"web_search"`

##### WebSearchPremiumTool \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_websearchpremiumtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_websearchpremiumtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_websearchpremiumtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_websearchpremiumtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_websearchpremiumtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_websearchpremiumtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_websearchpremiumtool_type\}

_Default Value:_ `"web_search_premium"`

##### CodeInterpreterTool \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_codeinterpretertool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_codeinterpretertool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_codeinterpretertool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_codeinterpretertool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_codeinterpretertool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_codeinterpretertool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_codeinterpretertool_type\}

_Default Value:_ `"code_interpreter"`

##### ImageGenerationTool \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_imagegenerationtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_imagegenerationtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_imagegenerationtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_imagegenerationtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_imagegenerationtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_imagegenerationtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_imagegenerationtool_type\}

_Default Value:_ `"image_generation"`

##### DocumentLibraryTool \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_documentlibrarytool\}

###### library_ids \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_documentlibrarytool_library_ids\}

Ids of the library in which to search.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_documentlibrarytool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_documentlibrarytool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_documentlibrarytool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_documentlibrarytool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_documentlibrarytool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_documentlibrarytool_type\}

_Default Value:_ `"document_library"`

##### CustomConnector \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_customconnector\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### authorization \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_customconnector_authorization\}

Deprecated: per-request connector credentials will be removed. Authenticate the connector through the Connectors API instead.

##### OAuth2TokenAuth \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_customconnector_authorization_oauth2tokenauth\}

###### type \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_customconnector_authorization_oauth2tokenauth_type\}

_Default Value:_ `"oauth2-token"`

###### value \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_customconnector_authorization_oauth2tokenauth_value\}

##### APIKeyAuth \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_customconnector_authorization_apikeyauth\}

###### type \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_customconnector_authorization_apikeyauth_type\}

_Default Value:_ `"api-key"`

###### value \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_customconnector_authorization_apikeyauth_value\}

###### connector_id \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_customconnector_connector_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_customconnector_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_customconnector_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_customconnector_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_customconnector_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_customconnector_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_get_responses_200_application-json_tools_customconnector_type\}

_Default Value:_ `"connector"`

###### updated_at \{#operation-agents_api_v1_agents_get_responses_200_application-json_updated_at\}

###### version \{#operation-agents_api_v1_agents_get_responses_200_application-json_version\}

###### version_message \{#operation-agents_api_v1_agents_get_responses_200_application-json_version_message\}

###### versions \{#operation-agents_api_v1_agents_get_responses_200_application-json_versions\}

### <b>DELETE</b> /v1/agents/\{agent\_id\} \{#operation-agents_api_v1_agents_delete\}

_Delete an agent entity._

Delete an agent entity.

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    mistral.beta.agents.delete(agent_id="<id>")

    # Use the SDK ...

```

cURL

```curl
curl https://api.mistral.ai/v1/agents/{agent_id} \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-agents_api_v1_agents_delete_parameters\}

###### agent_id \{#operation-agents_api_v1_agents_delete_parameters_agent_id\}

### <b>PATCH</b> /v1/agents/\{agent\_id\} \{#operation-agents_api_v1_agents_update\}

_Update an agent entity._

Update an agent attributes and create a new version.

TypeScript

```typescript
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

```

Python

```python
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

```

cURL

```curl
curl https://api.mistral.ai/v1/agents/{agent_id} \
 -X PATCH \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Parameters \{#operation-agents_api_v1_agents_update_parameters\}

###### agent_id \{#operation-agents_api_v1_agents_update_parameters_agent_id\}

#### Request Example \{#operation-agents_api_v1_agents_update_request-examples\}

```json
{}
```

#### Request Body \{#operation-agents_api_v1_agents_update_request\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### completion_args \{#operation-agents_api_v1_agents_update_request_completion_args\}

White-listed arguments from the completion API

##### CompletionArgs \{#operation-agents_api_v1_agents_update_request_completion_args_completionargs\}

White-listed arguments from the completion API

###### frequency_penalty \{#operation-agents_api_v1_agents_update_request_completion_args_completionargs_frequency_penalty\}

###### max_tokens \{#operation-agents_api_v1_agents_update_request_completion_args_completionargs_max_tokens\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prediction \{#operation-agents_api_v1_agents_update_request_completion_args_completionargs_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

##### Prediction \{#operation-agents_api_v1_agents_update_request_completion_args_completionargs_prediction_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

###### content \{#operation-agents_api_v1_agents_update_request_completion_args_completionargs_prediction_prediction_content\}

_Default Value:_ `""`

###### type \{#operation-agents_api_v1_agents_update_request_completion_args_completionargs_prediction_prediction_type\}

_Default Value:_ `"content"`

###### presence_penalty \{#operation-agents_api_v1_agents_update_request_completion_args_completionargs_presence_penalty\}

###### random_seed \{#operation-agents_api_v1_agents_update_request_completion_args_completionargs_random_seed\}

###### reasoning_effort \{#operation-agents_api_v1_agents_update_request_completion_args_completionargs_reasoning_effort\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### response_format \{#operation-agents_api_v1_agents_update_request_completion_args_completionargs_response_format\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

##### ResponseFormat \{#operation-agents_api_v1_agents_update_request_completion_args_completionargs_response_format_responseformat\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### json_schema \{#operation-agents_api_v1_agents_update_request_completion_args_completionargs_response_format_responseformat_json_schema\}

##### JsonSchema \{#operation-agents_api_v1_agents_update_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema\}

###### description \{#operation-agents_api_v1_agents_update_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_description\}

###### name \{#operation-agents_api_v1_agents_update_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_name\}

###### schema_definition \{#operation-agents_api_v1_agents_update_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_schema_definition\}

###### strict \{#operation-agents_api_v1_agents_update_request_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_api_v1_agents_update_request_completion_args_completionargs_response_format_responseformat_type\}

###### stop \{#operation-agents_api_v1_agents_update_request_completion_args_completionargs_stop\}

###### temperature \{#operation-agents_api_v1_agents_update_request_completion_args_completionargs_temperature\}

###### tool_choice \{#operation-agents_api_v1_agents_update_request_completion_args_completionargs_tool_choice\}

###### top_p \{#operation-agents_api_v1_agents_update_request_completion_args_completionargs_top_p\}

###### deployment_chat \{#operation-agents_api_v1_agents_update_request_deployment_chat\}

###### description \{#operation-agents_api_v1_agents_update_request_description\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### guardrails \{#operation-agents_api_v1_agents_update_request_guardrails\}

##### GuardrailConfig \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig\}

###### block_on_error \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_block_on_error\}

If true, return HTTP 403 and block request in the event of a server-side error

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v1 \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v1\}

##### ModerationLLMV1Config \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config\}

###### action \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds\}

##### ModerationLLMV1CategoryThresholds \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds\}

###### dangerous_and_criminal_content \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_dangerous_and_criminal_content\}

###### financial \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_health\}

###### law \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_law\}

###### pii \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_pii\}

###### selfharm \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_selfharm\}

###### sexual \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2411"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v2 \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v2\}

##### ModerationLLMV2Config \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config\}

###### action \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds\}

##### ModerationLLMV2CategoryThresholds \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds\}

###### criminal \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_criminal\}

###### dangerous \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_dangerous\}

###### financial \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_health\}

###### jailbreaking \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_jailbreaking\}

###### law \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_law\}

###### pii \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_pii\}

###### selfharm \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_selfharm\}

###### sexual \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_api_v1_agents_update_request_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2603"`

###### handoffs \{#operation-agents_api_v1_agents_update_request_handoffs\}

###### instructions \{#operation-agents_api_v1_agents_update_request_instructions\}

Instruction prompt the model will follow during the conversation.

###### metadata \{#operation-agents_api_v1_agents_update_request_metadata\}

###### model \{#operation-agents_api_v1_agents_update_request_model\}

###### name \{#operation-agents_api_v1_agents_update_request_name\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-agents_api_v1_agents_update_request_tools\}

List of tools which are available to the model during the conversation.

##### FunctionTool \{#operation-agents_api_v1_agents_update_request_tools_functiontool\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### function \{#operation-agents_api_v1_agents_update_request_tools_functiontool_function\}

##### Function \{#operation-agents_api_v1_agents_update_request_tools_functiontool_function_function\}

###### description \{#operation-agents_api_v1_agents_update_request_tools_functiontool_function_function_description\}

_Default Value:_ `""`

###### name \{#operation-agents_api_v1_agents_update_request_tools_functiontool_function_function_name\}

###### parameters \{#operation-agents_api_v1_agents_update_request_tools_functiontool_function_function_parameters\}

###### strict \{#operation-agents_api_v1_agents_update_request_tools_functiontool_function_function_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_api_v1_agents_update_request_tools_functiontool_type\}

_Default Value:_ `"function"`

##### WebSearchTool \{#operation-agents_api_v1_agents_update_request_tools_websearchtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_update_request_tools_websearchtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_update_request_tools_websearchtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_update_request_tools_websearchtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_update_request_tools_websearchtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_update_request_tools_websearchtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_update_request_tools_websearchtool_type\}

_Default Value:_ `"web_search"`

##### WebSearchPremiumTool \{#operation-agents_api_v1_agents_update_request_tools_websearchpremiumtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_update_request_tools_websearchpremiumtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_update_request_tools_websearchpremiumtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_update_request_tools_websearchpremiumtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_update_request_tools_websearchpremiumtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_update_request_tools_websearchpremiumtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_update_request_tools_websearchpremiumtool_type\}

_Default Value:_ `"web_search_premium"`

##### CodeInterpreterTool \{#operation-agents_api_v1_agents_update_request_tools_codeinterpretertool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_update_request_tools_codeinterpretertool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_update_request_tools_codeinterpretertool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_update_request_tools_codeinterpretertool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_update_request_tools_codeinterpretertool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_update_request_tools_codeinterpretertool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_update_request_tools_codeinterpretertool_type\}

_Default Value:_ `"code_interpreter"`

##### ImageGenerationTool \{#operation-agents_api_v1_agents_update_request_tools_imagegenerationtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_update_request_tools_imagegenerationtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_update_request_tools_imagegenerationtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_update_request_tools_imagegenerationtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_update_request_tools_imagegenerationtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_update_request_tools_imagegenerationtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_update_request_tools_imagegenerationtool_type\}

_Default Value:_ `"image_generation"`

##### DocumentLibraryTool \{#operation-agents_api_v1_agents_update_request_tools_documentlibrarytool\}

###### library_ids \{#operation-agents_api_v1_agents_update_request_tools_documentlibrarytool_library_ids\}

Ids of the library in which to search.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_update_request_tools_documentlibrarytool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_update_request_tools_documentlibrarytool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_update_request_tools_documentlibrarytool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_update_request_tools_documentlibrarytool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_update_request_tools_documentlibrarytool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_update_request_tools_documentlibrarytool_type\}

_Default Value:_ `"document_library"`

##### CustomConnector \{#operation-agents_api_v1_agents_update_request_tools_customconnector\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### authorization \{#operation-agents_api_v1_agents_update_request_tools_customconnector_authorization\}

Deprecated: per-request connector credentials will be removed. Authenticate the connector through the Connectors API instead.

##### OAuth2TokenAuth \{#operation-agents_api_v1_agents_update_request_tools_customconnector_authorization_oauth2tokenauth\}

###### type \{#operation-agents_api_v1_agents_update_request_tools_customconnector_authorization_oauth2tokenauth_type\}

_Default Value:_ `"oauth2-token"`

###### value \{#operation-agents_api_v1_agents_update_request_tools_customconnector_authorization_oauth2tokenauth_value\}

##### APIKeyAuth \{#operation-agents_api_v1_agents_update_request_tools_customconnector_authorization_apikeyauth\}

###### type \{#operation-agents_api_v1_agents_update_request_tools_customconnector_authorization_apikeyauth_type\}

_Default Value:_ `"api-key"`

###### value \{#operation-agents_api_v1_agents_update_request_tools_customconnector_authorization_apikeyauth_value\}

###### connector_id \{#operation-agents_api_v1_agents_update_request_tools_customconnector_connector_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_update_request_tools_customconnector_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_update_request_tools_customconnector_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_update_request_tools_customconnector_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_update_request_tools_customconnector_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_update_request_tools_customconnector_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_update_request_tools_customconnector_type\}

_Default Value:_ `"connector"`

###### version_message \{#operation-agents_api_v1_agents_update_request_version_message\}

#### Responses Examples \{#operation-agents_api_v1_agents_update_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "deployment_chat": false,
  "id": "ipsum eiusmod",
  "model": "consequat do",
  "name": "reprehenderit ut dolore",
  "source": "occaecat dolor sit",
  "updated_at": "2025-10-07T20:56:01.974Z",
  "version": 87,
  "versions": [
    14
  ]
}
```

#### Responses \{#operation-agents_api_v1_agents_update_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### completion_args \{#operation-agents_api_v1_agents_update_responses_200_application-json_completion_args\}

White-listed arguments from the completion API

##### CompletionArgs \{#operation-agents_api_v1_agents_update_responses_200_application-json_completion_args_completionargs\}

White-listed arguments from the completion API

###### frequency_penalty \{#operation-agents_api_v1_agents_update_responses_200_application-json_completion_args_completionargs_frequency_penalty\}

###### max_tokens \{#operation-agents_api_v1_agents_update_responses_200_application-json_completion_args_completionargs_max_tokens\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prediction \{#operation-agents_api_v1_agents_update_responses_200_application-json_completion_args_completionargs_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

##### Prediction \{#operation-agents_api_v1_agents_update_responses_200_application-json_completion_args_completionargs_prediction_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

###### content \{#operation-agents_api_v1_agents_update_responses_200_application-json_completion_args_completionargs_prediction_prediction_content\}

_Default Value:_ `""`

###### type \{#operation-agents_api_v1_agents_update_responses_200_application-json_completion_args_completionargs_prediction_prediction_type\}

_Default Value:_ `"content"`

###### presence_penalty \{#operation-agents_api_v1_agents_update_responses_200_application-json_completion_args_completionargs_presence_penalty\}

###### random_seed \{#operation-agents_api_v1_agents_update_responses_200_application-json_completion_args_completionargs_random_seed\}

###### reasoning_effort \{#operation-agents_api_v1_agents_update_responses_200_application-json_completion_args_completionargs_reasoning_effort\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### response_format \{#operation-agents_api_v1_agents_update_responses_200_application-json_completion_args_completionargs_response_format\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

##### ResponseFormat \{#operation-agents_api_v1_agents_update_responses_200_application-json_completion_args_completionargs_response_format_responseformat\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### json_schema \{#operation-agents_api_v1_agents_update_responses_200_application-json_completion_args_completionargs_response_format_responseformat_json_schema\}

##### JsonSchema \{#operation-agents_api_v1_agents_update_responses_200_application-json_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema\}

###### description \{#operation-agents_api_v1_agents_update_responses_200_application-json_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_description\}

###### name \{#operation-agents_api_v1_agents_update_responses_200_application-json_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_name\}

###### schema_definition \{#operation-agents_api_v1_agents_update_responses_200_application-json_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_schema_definition\}

###### strict \{#operation-agents_api_v1_agents_update_responses_200_application-json_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_api_v1_agents_update_responses_200_application-json_completion_args_completionargs_response_format_responseformat_type\}

###### stop \{#operation-agents_api_v1_agents_update_responses_200_application-json_completion_args_completionargs_stop\}

###### temperature \{#operation-agents_api_v1_agents_update_responses_200_application-json_completion_args_completionargs_temperature\}

###### tool_choice \{#operation-agents_api_v1_agents_update_responses_200_application-json_completion_args_completionargs_tool_choice\}

###### top_p \{#operation-agents_api_v1_agents_update_responses_200_application-json_completion_args_completionargs_top_p\}

###### created_at \{#operation-agents_api_v1_agents_update_responses_200_application-json_created_at\}

###### deployment_chat \{#operation-agents_api_v1_agents_update_responses_200_application-json_deployment_chat\}

###### description \{#operation-agents_api_v1_agents_update_responses_200_application-json_description\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### guardrails \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails\}

##### GuardrailConfig \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig\}

###### block_on_error \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_block_on_error\}

If true, return HTTP 403 and block request in the event of a server-side error

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v1 \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1\}

##### ModerationLLMV1Config \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config\}

###### action \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds\}

##### ModerationLLMV1CategoryThresholds \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds\}

###### dangerous_and_criminal_content \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_dangerous_and_criminal_content\}

###### financial \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_health\}

###### law \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_law\}

###### pii \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_pii\}

###### selfharm \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_selfharm\}

###### sexual \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2411"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v2 \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2\}

##### ModerationLLMV2Config \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config\}

###### action \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds\}

##### ModerationLLMV2CategoryThresholds \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds\}

###### criminal \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_criminal\}

###### dangerous \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_dangerous\}

###### financial \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_health\}

###### jailbreaking \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_jailbreaking\}

###### law \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_law\}

###### pii \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_pii\}

###### selfharm \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_selfharm\}

###### sexual \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_api_v1_agents_update_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2603"`

###### handoffs \{#operation-agents_api_v1_agents_update_responses_200_application-json_handoffs\}

###### id \{#operation-agents_api_v1_agents_update_responses_200_application-json_id\}

###### instructions \{#operation-agents_api_v1_agents_update_responses_200_application-json_instructions\}

Instruction prompt the model will follow during the conversation.

###### metadata \{#operation-agents_api_v1_agents_update_responses_200_application-json_metadata\}

###### model \{#operation-agents_api_v1_agents_update_responses_200_application-json_model\}

###### name \{#operation-agents_api_v1_agents_update_responses_200_application-json_name\}

###### object \{#operation-agents_api_v1_agents_update_responses_200_application-json_object\}

_Default Value:_ `"agent"`

###### owner_id \{#operation-agents_api_v1_agents_update_responses_200_application-json_owner_id\}

###### source \{#operation-agents_api_v1_agents_update_responses_200_application-json_source\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools\}

List of tools which are available to the model during the conversation.

##### FunctionTool \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_functiontool\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### function \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_functiontool_function\}

##### Function \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_functiontool_function_function\}

###### description \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_functiontool_function_function_description\}

_Default Value:_ `""`

###### name \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_functiontool_function_function_name\}

###### parameters \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_functiontool_function_function_parameters\}

###### strict \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_functiontool_function_function_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_functiontool_type\}

_Default Value:_ `"function"`

##### WebSearchTool \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_websearchtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_websearchtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_websearchtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_websearchtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_websearchtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_websearchtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_websearchtool_type\}

_Default Value:_ `"web_search"`

##### WebSearchPremiumTool \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_websearchpremiumtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_websearchpremiumtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_websearchpremiumtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_websearchpremiumtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_websearchpremiumtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_websearchpremiumtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_websearchpremiumtool_type\}

_Default Value:_ `"web_search_premium"`

##### CodeInterpreterTool \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_codeinterpretertool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_codeinterpretertool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_codeinterpretertool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_codeinterpretertool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_codeinterpretertool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_codeinterpretertool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_codeinterpretertool_type\}

_Default Value:_ `"code_interpreter"`

##### ImageGenerationTool \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_imagegenerationtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_imagegenerationtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_imagegenerationtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_imagegenerationtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_imagegenerationtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_imagegenerationtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_imagegenerationtool_type\}

_Default Value:_ `"image_generation"`

##### DocumentLibraryTool \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_documentlibrarytool\}

###### library_ids \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_documentlibrarytool_library_ids\}

Ids of the library in which to search.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_documentlibrarytool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_documentlibrarytool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_documentlibrarytool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_documentlibrarytool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_documentlibrarytool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_documentlibrarytool_type\}

_Default Value:_ `"document_library"`

##### CustomConnector \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_customconnector\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### authorization \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_customconnector_authorization\}

Deprecated: per-request connector credentials will be removed. Authenticate the connector through the Connectors API instead.

##### OAuth2TokenAuth \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_customconnector_authorization_oauth2tokenauth\}

###### type \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_customconnector_authorization_oauth2tokenauth_type\}

_Default Value:_ `"oauth2-token"`

###### value \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_customconnector_authorization_oauth2tokenauth_value\}

##### APIKeyAuth \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_customconnector_authorization_apikeyauth\}

###### type \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_customconnector_authorization_apikeyauth_type\}

_Default Value:_ `"api-key"`

###### value \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_customconnector_authorization_apikeyauth_value\}

###### connector_id \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_customconnector_connector_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_customconnector_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_customconnector_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_customconnector_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_customconnector_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_customconnector_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_update_responses_200_application-json_tools_customconnector_type\}

_Default Value:_ `"connector"`

###### updated_at \{#operation-agents_api_v1_agents_update_responses_200_application-json_updated_at\}

###### version \{#operation-agents_api_v1_agents_update_responses_200_application-json_version\}

###### version_message \{#operation-agents_api_v1_agents_update_responses_200_application-json_version_message\}

###### versions \{#operation-agents_api_v1_agents_update_responses_200_application-json_versions\}

### <b>PATCH</b> /v1/agents/\{agent\_id\}/version \{#operation-agents_api_v1_agents_update_version\}

_Update an agent version._

Switch the version of an agent.

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.beta.agents.update_version(agent_id="<id>", version=157995)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/agents/{agent_id}/version \
 -X PATCH \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-agents_api_v1_agents_update_version_parameters\}

###### agent_id \{#operation-agents_api_v1_agents_update_version_parameters_agent_id\}

###### version \{#operation-agents_api_v1_agents_update_version_parameters_version\}

#### Responses Examples \{#operation-agents_api_v1_agents_update_version_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "deployment_chat": false,
  "id": "ipsum eiusmod",
  "model": "consequat do",
  "name": "reprehenderit ut dolore",
  "source": "occaecat dolor sit",
  "updated_at": "2025-10-07T20:56:01.974Z",
  "version": 87,
  "versions": [
    14
  ]
}
```

#### Responses \{#operation-agents_api_v1_agents_update_version_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### completion_args \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_completion_args\}

White-listed arguments from the completion API

##### CompletionArgs \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_completion_args_completionargs\}

White-listed arguments from the completion API

###### frequency_penalty \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_completion_args_completionargs_frequency_penalty\}

###### max_tokens \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_completion_args_completionargs_max_tokens\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prediction \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_completion_args_completionargs_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

##### Prediction \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_completion_args_completionargs_prediction_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

###### content \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_completion_args_completionargs_prediction_prediction_content\}

_Default Value:_ `""`

###### type \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_completion_args_completionargs_prediction_prediction_type\}

_Default Value:_ `"content"`

###### presence_penalty \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_completion_args_completionargs_presence_penalty\}

###### random_seed \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_completion_args_completionargs_random_seed\}

###### reasoning_effort \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_completion_args_completionargs_reasoning_effort\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### response_format \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_completion_args_completionargs_response_format\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

##### ResponseFormat \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_completion_args_completionargs_response_format_responseformat\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### json_schema \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_completion_args_completionargs_response_format_responseformat_json_schema\}

##### JsonSchema \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema\}

###### description \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_description\}

###### name \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_name\}

###### schema_definition \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_schema_definition\}

###### strict \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_completion_args_completionargs_response_format_responseformat_type\}

###### stop \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_completion_args_completionargs_stop\}

###### temperature \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_completion_args_completionargs_temperature\}

###### tool_choice \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_completion_args_completionargs_tool_choice\}

###### top_p \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_completion_args_completionargs_top_p\}

###### created_at \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_created_at\}

###### deployment_chat \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_deployment_chat\}

###### description \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_description\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### guardrails \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails\}

##### GuardrailConfig \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig\}

###### block_on_error \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_block_on_error\}

If true, return HTTP 403 and block request in the event of a server-side error

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v1 \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1\}

##### ModerationLLMV1Config \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config\}

###### action \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds\}

##### ModerationLLMV1CategoryThresholds \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds\}

###### dangerous_and_criminal_content \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_dangerous_and_criminal_content\}

###### financial \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_health\}

###### law \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_law\}

###### pii \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_pii\}

###### selfharm \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_selfharm\}

###### sexual \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2411"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v2 \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2\}

##### ModerationLLMV2Config \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config\}

###### action \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds\}

##### ModerationLLMV2CategoryThresholds \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds\}

###### criminal \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_criminal\}

###### dangerous \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_dangerous\}

###### financial \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_health\}

###### jailbreaking \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_jailbreaking\}

###### law \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_law\}

###### pii \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_pii\}

###### selfharm \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_selfharm\}

###### sexual \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2603"`

###### handoffs \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_handoffs\}

###### id \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_id\}

###### instructions \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_instructions\}

Instruction prompt the model will follow during the conversation.

###### metadata \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_metadata\}

###### model \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_model\}

###### name \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_name\}

###### object \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_object\}

_Default Value:_ `"agent"`

###### owner_id \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_owner_id\}

###### source \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_source\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools\}

List of tools which are available to the model during the conversation.

##### FunctionTool \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_functiontool\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### function \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_functiontool_function\}

##### Function \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_functiontool_function_function\}

###### description \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_functiontool_function_function_description\}

_Default Value:_ `""`

###### name \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_functiontool_function_function_name\}

###### parameters \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_functiontool_function_function_parameters\}

###### strict \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_functiontool_function_function_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_functiontool_type\}

_Default Value:_ `"function"`

##### WebSearchTool \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_websearchtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_websearchtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_websearchtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_websearchtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_websearchtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_websearchtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_websearchtool_type\}

_Default Value:_ `"web_search"`

##### WebSearchPremiumTool \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_websearchpremiumtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_websearchpremiumtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_websearchpremiumtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_websearchpremiumtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_websearchpremiumtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_websearchpremiumtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_websearchpremiumtool_type\}

_Default Value:_ `"web_search_premium"`

##### CodeInterpreterTool \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_codeinterpretertool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_codeinterpretertool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_codeinterpretertool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_codeinterpretertool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_codeinterpretertool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_codeinterpretertool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_codeinterpretertool_type\}

_Default Value:_ `"code_interpreter"`

##### ImageGenerationTool \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_imagegenerationtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_imagegenerationtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_imagegenerationtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_imagegenerationtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_imagegenerationtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_imagegenerationtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_imagegenerationtool_type\}

_Default Value:_ `"image_generation"`

##### DocumentLibraryTool \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_documentlibrarytool\}

###### library_ids \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_documentlibrarytool_library_ids\}

Ids of the library in which to search.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_documentlibrarytool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_documentlibrarytool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_documentlibrarytool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_documentlibrarytool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_documentlibrarytool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_documentlibrarytool_type\}

_Default Value:_ `"document_library"`

##### CustomConnector \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_customconnector\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### authorization \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_customconnector_authorization\}

Deprecated: per-request connector credentials will be removed. Authenticate the connector through the Connectors API instead.

##### OAuth2TokenAuth \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_customconnector_authorization_oauth2tokenauth\}

###### type \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_customconnector_authorization_oauth2tokenauth_type\}

_Default Value:_ `"oauth2-token"`

###### value \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_customconnector_authorization_oauth2tokenauth_value\}

##### APIKeyAuth \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_customconnector_authorization_apikeyauth\}

###### type \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_customconnector_authorization_apikeyauth_type\}

_Default Value:_ `"api-key"`

###### value \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_customconnector_authorization_apikeyauth_value\}

###### connector_id \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_customconnector_connector_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_customconnector_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_customconnector_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_customconnector_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_customconnector_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_customconnector_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_tools_customconnector_type\}

_Default Value:_ `"connector"`

###### updated_at \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_updated_at\}

###### version \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_version\}

###### version_message \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_version_message\}

###### versions \{#operation-agents_api_v1_agents_update_version_responses_200_application-json_versions\}

### <b>GET</b> /v1/agents/\{agent\_id\}/versions \{#operation-agents_api_v1_agents_list_versions\}

_List all versions of an agent._

Retrieve all versions for a specific agent with full agent context. Supports pagination.

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.beta.agents.list_versions(agent_id="<id>", page=0, page_size=20)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/agents/{agent_id}/versions \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-agents_api_v1_agents_list_versions_parameters\}

###### agent_id \{#operation-agents_api_v1_agents_list_versions_parameters_agent_id\}

###### page \{#operation-agents_api_v1_agents_list_versions_parameters_page\}

Page number (0-indexed)

###### page_size \{#operation-agents_api_v1_agents_list_versions_parameters_page_size\}

Number of versions per page

#### Responses Examples \{#operation-agents_api_v1_agents_list_versions_responses-examples\}

200

```json
[
  {
    "created_at": "2025-10-07T20:56:01.974Z",
    "deployment_chat": false,
    "id": "ipsum eiusmod",
    "model": "consequat do",
    "name": "reprehenderit ut dolore",
    "source": "occaecat dolor sit",
    "updated_at": "2025-10-07T20:56:01.974Z",
    "version": 87,
    "versions": [
      14
    ]
  }
]
```

#### Responses \{#operation-agents_api_v1_agents_list_versions_responses\}

200

<FrontMatterDisplayType
/>

Successful Response

##### Agent \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### completion_args \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_completion_args\}

White-listed arguments from the completion API

##### CompletionArgs \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_completion_args_completionargs\}

White-listed arguments from the completion API

###### frequency_penalty \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_completion_args_completionargs_frequency_penalty\}

###### max_tokens \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_completion_args_completionargs_max_tokens\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prediction \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_completion_args_completionargs_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

##### Prediction \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_completion_args_completionargs_prediction_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

###### content \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_completion_args_completionargs_prediction_prediction_content\}

_Default Value:_ `""`

###### type \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_completion_args_completionargs_prediction_prediction_type\}

_Default Value:_ `"content"`

###### presence_penalty \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_completion_args_completionargs_presence_penalty\}

###### random_seed \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_completion_args_completionargs_random_seed\}

###### reasoning_effort \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_completion_args_completionargs_reasoning_effort\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### response_format \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_completion_args_completionargs_response_format\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

##### ResponseFormat \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_completion_args_completionargs_response_format_responseformat\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### json_schema \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_completion_args_completionargs_response_format_responseformat_json_schema\}

##### JsonSchema \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema\}

###### description \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_description\}

###### name \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_name\}

###### schema_definition \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_schema_definition\}

###### strict \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_completion_args_completionargs_response_format_responseformat_type\}

###### stop \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_completion_args_completionargs_stop\}

###### temperature \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_completion_args_completionargs_temperature\}

###### tool_choice \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_completion_args_completionargs_tool_choice\}

###### top_p \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_completion_args_completionargs_top_p\}

###### created_at \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_created_at\}

###### deployment_chat \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_deployment_chat\}

###### description \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_description\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### guardrails \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails\}

##### GuardrailConfig \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig\}

###### block_on_error \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_block_on_error\}

If true, return HTTP 403 and block request in the event of a server-side error

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v1 \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v1\}

##### ModerationLLMV1Config \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config\}

###### action \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds\}

##### ModerationLLMV1CategoryThresholds \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds\}

###### dangerous_and_criminal_content \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_dangerous_and_criminal_content\}

###### financial \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_health\}

###### law \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_law\}

###### pii \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_pii\}

###### selfharm \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_selfharm\}

###### sexual \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2411"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v2 \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2\}

##### ModerationLLMV2Config \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config\}

###### action \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds\}

##### ModerationLLMV2CategoryThresholds \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds\}

###### criminal \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_criminal\}

###### dangerous \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_dangerous\}

###### financial \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_health\}

###### jailbreaking \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_jailbreaking\}

###### law \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_law\}

###### pii \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_pii\}

###### selfharm \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_selfharm\}

###### sexual \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2603"`

###### handoffs \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_handoffs\}

###### id \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_id\}

###### instructions \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_instructions\}

Instruction prompt the model will follow during the conversation.

###### metadata \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_metadata\}

###### model \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_model\}

###### name \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_name\}

###### object \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_object\}

_Default Value:_ `"agent"`

###### owner_id \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_owner_id\}

###### source \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_source\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools\}

List of tools which are available to the model during the conversation.

##### FunctionTool \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_functiontool\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### function \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_functiontool_function\}

##### Function \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_functiontool_function_function\}

###### description \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_functiontool_function_function_description\}

_Default Value:_ `""`

###### name \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_functiontool_function_function_name\}

###### parameters \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_functiontool_function_function_parameters\}

###### strict \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_functiontool_function_function_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_functiontool_type\}

_Default Value:_ `"function"`

##### WebSearchTool \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_websearchtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_websearchtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_websearchtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_websearchtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_websearchtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_websearchtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_websearchtool_type\}

_Default Value:_ `"web_search"`

##### WebSearchPremiumTool \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_websearchpremiumtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_websearchpremiumtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_websearchpremiumtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_websearchpremiumtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_websearchpremiumtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_websearchpremiumtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_websearchpremiumtool_type\}

_Default Value:_ `"web_search_premium"`

##### CodeInterpreterTool \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_codeinterpretertool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_codeinterpretertool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_codeinterpretertool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_codeinterpretertool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_codeinterpretertool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_codeinterpretertool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_codeinterpretertool_type\}

_Default Value:_ `"code_interpreter"`

##### ImageGenerationTool \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_imagegenerationtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_imagegenerationtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_imagegenerationtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_imagegenerationtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_imagegenerationtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_imagegenerationtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_imagegenerationtool_type\}

_Default Value:_ `"image_generation"`

##### DocumentLibraryTool \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_documentlibrarytool\}

###### library_ids \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_documentlibrarytool_library_ids\}

Ids of the library in which to search.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_documentlibrarytool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_documentlibrarytool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_documentlibrarytool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_documentlibrarytool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_documentlibrarytool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_documentlibrarytool_type\}

_Default Value:_ `"document_library"`

##### CustomConnector \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_customconnector\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### authorization \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_customconnector_authorization\}

Deprecated: per-request connector credentials will be removed. Authenticate the connector through the Connectors API instead.

##### OAuth2TokenAuth \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_customconnector_authorization_oauth2tokenauth\}

###### type \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_customconnector_authorization_oauth2tokenauth_type\}

_Default Value:_ `"oauth2-token"`

###### value \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_customconnector_authorization_oauth2tokenauth_value\}

##### APIKeyAuth \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_customconnector_authorization_apikeyauth\}

###### type \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_customconnector_authorization_apikeyauth_type\}

_Default Value:_ `"api-key"`

###### value \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_customconnector_authorization_apikeyauth_value\}

###### connector_id \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_customconnector_connector_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_customconnector_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_customconnector_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_customconnector_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_customconnector_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_customconnector_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_tools_customconnector_type\}

_Default Value:_ `"connector"`

###### updated_at \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_updated_at\}

###### version \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_version\}

###### version_message \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_version_message\}

###### versions \{#operation-agents_api_v1_agents_list_versions_responses_200_application-json_agent_versions\}

### <b>GET</b> /v1/agents/\{agent\_id\}/versions/\{version\} \{#operation-agents_api_v1_agents_get_version\}

_Retrieve a specific version of an agent._

Get a specific agent version by version number.

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.beta.agents.get_version(agent_id="<id>", version="788393")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/agents/{agent_id}/versions/{version} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-agents_api_v1_agents_get_version_parameters\}

###### agent_id \{#operation-agents_api_v1_agents_get_version_parameters_agent_id\}

###### version \{#operation-agents_api_v1_agents_get_version_parameters_version\}

#### Responses Examples \{#operation-agents_api_v1_agents_get_version_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "deployment_chat": false,
  "id": "ipsum eiusmod",
  "model": "consequat do",
  "name": "reprehenderit ut dolore",
  "source": "occaecat dolor sit",
  "updated_at": "2025-10-07T20:56:01.974Z",
  "version": 87,
  "versions": [
    14
  ]
}
```

#### Responses \{#operation-agents_api_v1_agents_get_version_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### completion_args \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_completion_args\}

White-listed arguments from the completion API

##### CompletionArgs \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_completion_args_completionargs\}

White-listed arguments from the completion API

###### frequency_penalty \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_completion_args_completionargs_frequency_penalty\}

###### max_tokens \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_completion_args_completionargs_max_tokens\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prediction \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_completion_args_completionargs_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

##### Prediction \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_completion_args_completionargs_prediction_prediction\}

Enable users to specify an expected completion, optimizing response times by leveraging known or predictable content.

###### content \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_completion_args_completionargs_prediction_prediction_content\}

_Default Value:_ `""`

###### type \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_completion_args_completionargs_prediction_prediction_type\}

_Default Value:_ `"content"`

###### presence_penalty \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_completion_args_completionargs_presence_penalty\}

###### random_seed \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_completion_args_completionargs_random_seed\}

###### reasoning_effort \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_completion_args_completionargs_reasoning_effort\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### response_format \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_completion_args_completionargs_response_format\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

##### ResponseFormat \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_completion_args_completionargs_response_format_responseformat\}

Specify the format that the model must output. By default it will use `\{ "type": "text" \}`. Setting to `\{ "type": "json_object" \}` enables JSON mode, which guarantees the message the model generates is in JSON. When using JSON mode you MUST also instruct the model to produce JSON yourself with a system or a user message. Setting to `\{ "type": "json_schema" \}` enables JSON schema mode, which guarantees the message the model generates is in JSON and follows the schema you provide. Note: on third-party models (for example GLM), the schema is still enforced, but field descriptions may not influence the output; put field-level requirements in the prompt.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### json_schema \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_completion_args_completionargs_response_format_responseformat_json_schema\}

##### JsonSchema \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema\}

###### description \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_description\}

###### name \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_name\}

###### schema_definition \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_schema_definition\}

###### strict \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_completion_args_completionargs_response_format_responseformat_json_schema_jsonschema_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_completion_args_completionargs_response_format_responseformat_type\}

###### stop \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_completion_args_completionargs_stop\}

###### temperature \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_completion_args_completionargs_temperature\}

###### tool_choice \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_completion_args_completionargs_tool_choice\}

###### top_p \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_completion_args_completionargs_top_p\}

###### created_at \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_created_at\}

###### deployment_chat \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_deployment_chat\}

###### description \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_description\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### guardrails \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails\}

##### GuardrailConfig \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig\}

###### block_on_error \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_block_on_error\}

If true, return HTTP 403 and block request in the event of a server-side error

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v1 \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1\}

##### ModerationLLMV1Config \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config\}

###### action \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds\}

##### ModerationLLMV1CategoryThresholds \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds\}

###### dangerous_and_criminal_content \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_dangerous_and_criminal_content\}

###### financial \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_health\}

###### law \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_law\}

###### pii \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_pii\}

###### selfharm \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_selfharm\}

###### sexual \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_custom_category_thresholds_moderationllmv1categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v1_moderationllmv1config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2411"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### moderation_llm_v2 \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2\}

##### ModerationLLMV2Config \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config\}

###### action \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_action\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### custom_category_thresholds \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds\}

##### ModerationLLMV2CategoryThresholds \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds\}

###### criminal \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_criminal\}

###### dangerous \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_dangerous\}

###### financial \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_financial\}

###### hate_and_discrimination \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_hate_and_discrimination\}

###### health \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_health\}

###### jailbreaking \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_jailbreaking\}

###### law \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_law\}

###### pii \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_pii\}

###### selfharm \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_selfharm\}

###### sexual \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_sexual\}

###### violence_and_threats \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_custom_category_thresholds_moderationllmv2categorythresholds_violence_and_threats\}

###### ignore_other_categories \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_ignore_other_categories\}

If true, only evaluate categories in custom_category_thresholds; others are ignored.

_Default Value:_ `false`

###### model_name \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_guardrails_guardrailconfig_moderation_llm_v2_moderationllmv2config_model_name\}

Override model name. Should be omitted in general.

_Default Value:_ `"mistral-moderation-2603"`

###### handoffs \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_handoffs\}

###### id \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_id\}

###### instructions \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_instructions\}

Instruction prompt the model will follow during the conversation.

###### metadata \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_metadata\}

###### model \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_model\}

###### name \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_name\}

###### object \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_object\}

_Default Value:_ `"agent"`

###### owner_id \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_owner_id\}

###### source \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_source\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools\}

List of tools which are available to the model during the conversation.

##### FunctionTool \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_functiontool\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### function \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_functiontool_function\}

##### Function \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_functiontool_function_function\}

###### description \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_functiontool_function_function_description\}

_Default Value:_ `""`

###### name \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_functiontool_function_function_name\}

###### parameters \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_functiontool_function_function_parameters\}

###### strict \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_functiontool_function_function_strict\}

_Default Value:_ `false`

###### type \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_functiontool_type\}

_Default Value:_ `"function"`

##### WebSearchTool \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_websearchtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_websearchtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_websearchtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_websearchtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_websearchtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_websearchtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_websearchtool_type\}

_Default Value:_ `"web_search"`

##### WebSearchPremiumTool \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_websearchpremiumtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_websearchpremiumtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_websearchpremiumtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_websearchpremiumtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_websearchpremiumtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_websearchpremiumtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_websearchpremiumtool_type\}

_Default Value:_ `"web_search_premium"`

##### CodeInterpreterTool \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_codeinterpretertool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_codeinterpretertool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_codeinterpretertool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_codeinterpretertool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_codeinterpretertool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_codeinterpretertool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_codeinterpretertool_type\}

_Default Value:_ `"code_interpreter"`

##### ImageGenerationTool \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_imagegenerationtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_imagegenerationtool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_imagegenerationtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_imagegenerationtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_imagegenerationtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_imagegenerationtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_imagegenerationtool_type\}

_Default Value:_ `"image_generation"`

##### DocumentLibraryTool \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_documentlibrarytool\}

###### library_ids \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_documentlibrarytool_library_ids\}

Ids of the library in which to search.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_documentlibrarytool_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_documentlibrarytool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_documentlibrarytool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_documentlibrarytool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_documentlibrarytool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_documentlibrarytool_type\}

_Default Value:_ `"document_library"`

##### CustomConnector \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_customconnector\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### authorization \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_customconnector_authorization\}

Deprecated: per-request connector credentials will be removed. Authenticate the connector through the Connectors API instead.

##### OAuth2TokenAuth \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_customconnector_authorization_oauth2tokenauth\}

###### type \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_customconnector_authorization_oauth2tokenauth_type\}

_Default Value:_ `"oauth2-token"`

###### value \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_customconnector_authorization_oauth2tokenauth_value\}

##### APIKeyAuth \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_customconnector_authorization_apikeyauth\}

###### type \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_customconnector_authorization_apikeyauth_type\}

_Default Value:_ `"api-key"`

###### value \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_customconnector_authorization_apikeyauth_value\}

###### connector_id \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_customconnector_connector_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_customconnector_tool_configuration\}

##### ToolConfiguration \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_customconnector_tool_configuration_toolconfiguration\}

###### exclude \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_customconnector_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_customconnector_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_customconnector_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_tools_customconnector_type\}

_Default Value:_ `"connector"`

###### updated_at \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_updated_at\}

###### version \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_version\}

###### version_message \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_version_message\}

###### versions \{#operation-agents_api_v1_agents_get_version_responses_200_application-json_versions\}

### <b>GET</b> /v1/agents/\{agent\_id\}/aliases \{#operation-agents_api_v1_agents_list_version_aliases\}

_List all aliases for an agent._

Retrieve all version aliases for a specific agent.

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.beta.agents.list_version_aliases(agent_id="<id>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/agents/{agent_id}/aliases \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-agents_api_v1_agents_list_version_aliases_parameters\}

###### agent_id \{#operation-agents_api_v1_agents_list_version_aliases_parameters_agent_id\}

#### Responses Examples \{#operation-agents_api_v1_agents_list_version_aliases_responses-examples\}

200

```json
[
  {
    "alias": "ipsum eiusmod",
    "created_at": "2025-10-07T20:56:01.974Z",
    "updated_at": "2025-10-07T20:56:01.974Z",
    "version": 87
  }
]
```

#### Responses \{#operation-agents_api_v1_agents_list_version_aliases_responses\}

200

<FrontMatterDisplayType
/>

Successful Response

##### AgentAliasResponse \{#operation-agents_api_v1_agents_list_version_aliases_responses_200_application-json_agentaliasresponse\}

###### alias \{#operation-agents_api_v1_agents_list_version_aliases_responses_200_application-json_agentaliasresponse_alias\}

###### created_at \{#operation-agents_api_v1_agents_list_version_aliases_responses_200_application-json_agentaliasresponse_created_at\}

###### updated_at \{#operation-agents_api_v1_agents_list_version_aliases_responses_200_application-json_agentaliasresponse_updated_at\}

###### version \{#operation-agents_api_v1_agents_list_version_aliases_responses_200_application-json_agentaliasresponse_version\}

### <b>PUT</b> /v1/agents/\{agent\_id\}/aliases \{#operation-agents_api_v1_agents_create_or_update_alias\}

_Create or update an agent version alias._

Create a new alias or update an existing alias to point to a specific version. Aliases are unique per agent and can be reassigned to different versions.

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.beta.agents.create_version_alias(agent_id="<id>", alias="<value>", version=595141)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/agents/{agent_id}/aliases \
 -X PUT \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-agents_api_v1_agents_create_or_update_alias_parameters\}

###### agent_id \{#operation-agents_api_v1_agents_create_or_update_alias_parameters_agent_id\}

###### alias \{#operation-agents_api_v1_agents_create_or_update_alias_parameters_alias\}

###### version \{#operation-agents_api_v1_agents_create_or_update_alias_parameters_version\}

#### Responses Examples \{#operation-agents_api_v1_agents_create_or_update_alias_responses-examples\}

200

```json
{
  "alias": "ipsum eiusmod",
  "created_at": "2025-10-07T20:56:01.974Z",
  "updated_at": "2025-10-07T20:56:01.974Z",
  "version": 87
}
```

#### Responses \{#operation-agents_api_v1_agents_create_or_update_alias_responses\}

200

Successful Response

###### alias \{#operation-agents_api_v1_agents_create_or_update_alias_responses_200_application-json_alias\}

###### created_at \{#operation-agents_api_v1_agents_create_or_update_alias_responses_200_application-json_created_at\}

###### updated_at \{#operation-agents_api_v1_agents_create_or_update_alias_responses_200_application-json_updated_at\}

###### version \{#operation-agents_api_v1_agents_create_or_update_alias_responses_200_application-json_version\}

### <b>DELETE</b> /v1/agents/\{agent\_id\}/aliases \{#operation-agents_api_v1_agents_delete_alias\}

_Delete an agent version alias._

Delete an existing alias for an agent.

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    mistral.beta.agents.delete_version_alias(agent_id="<id>", alias="<value>")

    # Use the SDK ...

```

cURL

```curl
curl https://api.mistral.ai/v1/agents/{agent_id}/aliases \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-agents_api_v1_agents_delete_alias_parameters\}

###### agent_id \{#operation-agents_api_v1_agents_delete_alias_parameters_agent_id\}

###### alias \{#operation-agents_api_v1_agents_delete_alias_parameters_alias\}
