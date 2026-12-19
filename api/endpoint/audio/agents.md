# Audio Agents

Source: /api/endpoint/audio/agents

> API for audio agents.

## Audio Agents Endpoints

API for audio agents.

### <b>GET</b> /v1/audio/agents \{#operation-list_agents_v1_audio_agents_get\}

_List audio agents_

List audio agents

cURL

```curl
curl https://api.mistral.ai/v1/audio/agents \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-list_agents_v1_audio_agents_get_parameters\}

###### page_size \{#operation-list_agents_v1_audio_agents_get_parameters_page_size\}

Maximum number of agents to return

###### page_token \{#operation-list_agents_v1_audio_agents_get_parameters_page_token\}

Cursor returned as next_page_token by the previous page

###### search \{#operation-list_agents_v1_audio_agents_get_parameters_search\}

Substring match on the agent name

#### Responses Examples \{#operation-list_agents_v1_audio_agents_get_responses-examples\}

200

```json
{
  "data": [
    {
      "created_at": "2025-10-07T20:56:01.974Z",
      "id": "ipsum eiusmod",
      "owner_id": "consequat do",
      "updated_at": "2025-10-07T20:56:01.974Z"
    }
  ]
}
```

#### Responses \{#operation-list_agents_v1_audio_agents_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data\}

##### AudioAgentResponse \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### configuration \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration\}

##### AudioAgentConfigurationResponseConfig \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig\}

###### instructions \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_instructions\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### llm \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_llm\}

##### AudioLLMConfig \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_llm_audiollmconfig\}

###### model \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_llm_audiollmconfig_model\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### stt \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_stt\}

##### AudioSTTConfig \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig\}

###### context_bias \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_context_bias\}

###### language \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_language\}

###### model \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_model\}

###### target_streaming_delay_ms \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_target_streaming_delay_ms\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### turn_detection \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection\}

##### AudioTurnDetectionConfig \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection_audioturndetectionconfig\}

###### eager_end_threshold \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection_audioturndetectionconfig_eager_end_threshold\}

###### end_threshold \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection_audioturndetectionconfig_end_threshold\}

###### end_timeout_ms \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection_audioturndetectionconfig_end_timeout_ms\}

###### min_silence_ms \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection_audioturndetectionconfig_min_silence_ms\}

###### start_threshold \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection_audioturndetectionconfig_start_threshold\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tools \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools\}

##### VoiceAgentWebSearchTool \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler\}

##### StaticToolFiller \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_statictoolfiller\}

###### text \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_statictoolfiller_text\}

###### type \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_tool_configuration\}

##### ToolConfiguration \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_type\}

_Default Value:_ `"web_search"`

##### VoiceAgentDocumentLibraryTool \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler\}

##### StaticToolFiller \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_statictoolfiller\}

###### text \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_statictoolfiller_text\}

###### type \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

###### library_ids \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_library_ids\}

Ids of the library in which to search.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_tool_configuration\}

##### ToolConfiguration \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_type\}

_Default Value:_ `"document_library"`

##### VoiceAgentCustomConnector \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### authorization \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization\}

Deprecated: per-request connector credentials will be removed. Authenticate the connector through the Connectors API instead.

##### OAuth2TokenAuth \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization_oauth2tokenauth\}

###### type \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization_oauth2tokenauth_type\}

_Default Value:_ `"oauth2-token"`

###### value \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization_oauth2tokenauth_value\}

##### APIKeyAuth \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization_apikeyauth\}

###### type \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization_apikeyauth_type\}

_Default Value:_ `"api-key"`

###### value \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization_apikeyauth_value\}

###### connector_id \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_connector_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler\}

##### StaticToolFiller \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_statictoolfiller\}

###### text \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_statictoolfiller_text\}

###### type \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller_instructions\}

###### type \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_tool_configuration\}

##### ToolConfiguration \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration\}

###### exclude \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_type\}

_Default Value:_ `"connector"`

##### VoiceAgentFunctionTool \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler\}

##### StaticToolFiller \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_statictoolfiller\}

###### text \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_statictoolfiller_text\}

###### type \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### function \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_function\}

##### Function \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_function_function\}

###### description \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_function_function_description\}

_Default Value:_ `""`

###### name \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_function_function_name\}

###### parameters \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_function_function_parameters\}

###### strict \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_function_function_strict\}

_Default Value:_ `false`

###### timeout_ms \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_timeout_ms\}

###### type \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_type\}

_Default Value:_ `"function"`

##### TransferCallTool \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"},{"title":"Min Items: 1","variant":"warning"},{"title":"Max Items: 10","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### destinations \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations\}

##### TransferTarget \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget\}

One allowed hand-off, chosen by the model through `id` alone.

The address never reaches the model: it only sees `id` and `condition`, so it
cannot dial a near-miss of a real number.

###### condition \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_condition\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### destination \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination\}

##### PhoneDestination \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_phonedestination\}

###### number \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_phonedestination_number\}

###### type \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_phonedestination_type\}

_Default Value:_ `"phone"`

##### SipDestination \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_sipdestination\}

###### type \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_sipdestination_type\}

_Default Value:_ `"sip"`

###### uri \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_sipdestination_uri\}

##### AmazonConnectDestination \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_amazonconnectdestination\}

Hand the contact back to Amazon Connect with FINISH(ESCALATE).

###### type \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_amazonconnectdestination_type\}

_Default Value:_ `"amazon_connect"`

###### id \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_id\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### filler \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler\}

##### StaticToolFiller \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_statictoolfiller\}

###### text \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_statictoolfiller_text\}

###### type \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

###### type \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_type\}

_Default Value:_ `"transfer_call"`

##### HangUpTool \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_hanguptool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler\}

##### StaticToolFiller \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_statictoolfiller\}

###### text \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_statictoolfiller_text\}

###### type \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

###### type \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_type\}

_Default Value:_ `"hang_up"`

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tts \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tts\}

##### AudioTTSConfig \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tts_audiottsconfig\}

###### expressiveness \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tts_audiottsconfig_expressiveness\}

###### model \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tts_audiottsconfig_model\}

###### phoneme_hints \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tts_audiottsconfig_phoneme_hints\}

###### voice_id \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tts_audiottsconfig_voice_id\}

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### turn \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_turn\}

##### AudioTurnConfig \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig\}

###### allow_interruptions \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig_allow_interruptions\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### inactivity \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig_inactivity\}

##### AudioInactivityConfig \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig_inactivity_audioinactivityconfig\}

###### max_reminders \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig_inactivity_audioinactivityconfig_max_reminders\}

###### messages \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig_inactivity_audioinactivityconfig_messages\}

###### timeout_ms \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig_inactivity_audioinactivityconfig_timeout_ms\}

###### welcome_message \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_welcome_message\}

###### created_at \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_created_at\}

###### description \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_description\}

###### id \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_id\}

###### name \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_name\}

###### owner_id \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_owner_id\}

###### updated_at \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_updated_at\}

###### version \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_data_audioagentresponse_version\}

###### next_page_token \{#operation-list_agents_v1_audio_agents_get_responses_200_application-json_next_page_token\}

Cursor for the next page, null on the last page

### <b>POST</b> /v1/audio/agents \{#operation-create_agent_v1_audio_agents_post\}

_Create an audio agent_

Create an audio agent

cURL

```curl
curl https://api.mistral.ai/v1/audio/agents \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "configuration": {},
  "name": "ipsum eiusmod"
}'
```

#### Request Example \{#operation-create_agent_v1_audio_agents_post_request-examples\}

```json
{
  "configuration": {},
  "name": "ipsum eiusmod"
}
```

#### Request Body \{#operation-create_agent_v1_audio_agents_post_request\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### configuration \{#operation-create_agent_v1_audio_agents_post_request_configuration\}

##### AudioAgentConfigurationRequest \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest\}

###### instructions \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_instructions\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### llm \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_llm\}

##### AudioLLMConfig \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_llm_audiollmconfig\}

###### model \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_llm_audiollmconfig_model\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### stt \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_stt\}

##### AudioSTTConfig \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_stt_audiosttconfig\}

###### context_bias \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_stt_audiosttconfig_context_bias\}

###### language \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_stt_audiosttconfig_language\}

###### model \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_stt_audiosttconfig_model\}

###### target_streaming_delay_ms \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_stt_audiosttconfig_target_streaming_delay_ms\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### turn_detection \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_stt_audiosttconfig_turn_detection\}

##### AudioTurnDetectionConfig \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_stt_audiosttconfig_turn_detection_audioturndetectionconfig\}

###### eager_end_threshold \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_stt_audiosttconfig_turn_detection_audioturndetectionconfig_eager_end_threshold\}

###### end_threshold \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_stt_audiosttconfig_turn_detection_audioturndetectionconfig_end_threshold\}

###### end_timeout_ms \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_stt_audiosttconfig_turn_detection_audioturndetectionconfig_end_timeout_ms\}

###### min_silence_ms \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_stt_audiosttconfig_turn_detection_audioturndetectionconfig_min_silence_ms\}

###### start_threshold \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_stt_audiosttconfig_turn_detection_audioturndetectionconfig_start_threshold\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tools \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools\}

##### VoiceAgentWebSearchTool \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_filler\}

##### StaticToolFiller \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_filler_statictoolfiller\}

###### text \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_filler_statictoolfiller_text\}

###### type \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_tool_configuration\}

##### ToolConfiguration \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_type\}

_Default Value:_ `"web_search"`

##### VoiceAgentDocumentLibraryTool \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_filler\}

##### StaticToolFiller \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_filler_statictoolfiller\}

###### text \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_filler_statictoolfiller_text\}

###### type \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

###### library_ids \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_library_ids\}

Ids of the library in which to search.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_tool_configuration\}

##### ToolConfiguration \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_type\}

_Default Value:_ `"document_library"`

##### VoiceAgentCustomConnector \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### authorization \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_authorization\}

Deprecated: per-request connector credentials will be removed. Authenticate the connector through the Connectors API instead.

##### OAuth2TokenAuth \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_authorization_oauth2tokenauth\}

###### type \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_authorization_oauth2tokenauth_type\}

_Default Value:_ `"oauth2-token"`

###### value \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_authorization_oauth2tokenauth_value\}

##### APIKeyAuth \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_authorization_apikeyauth\}

###### type \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_authorization_apikeyauth_type\}

_Default Value:_ `"api-key"`

###### value \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_authorization_apikeyauth_value\}

###### connector_id \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_connector_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_filler\}

##### StaticToolFiller \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_filler_statictoolfiller\}

###### text \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_filler_statictoolfiller_text\}

###### type \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_filler_generatedtoolfiller_instructions\}

###### type \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tool_configuration \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_tool_configuration\}

##### ToolConfiguration \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration\}

###### exclude \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_type\}

_Default Value:_ `"connector"`

##### VoiceAgentFunctionToolRequest \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_filler\}

##### StaticToolFiller \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_filler_statictoolfiller\}

###### text \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_filler_statictoolfiller_text\}

###### type \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_filler_generatedtoolfiller_instructions\}

###### type \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### function \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_function\}

##### FunctionRequest \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_function_functionrequest\}

###### description \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_function_functionrequest_description\}

_Default Value:_ `""`

###### name \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_function_functionrequest_name\}

###### parameters \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_function_functionrequest_parameters\}

###### strict \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_function_functionrequest_strict\}

_Default Value:_ `false`

###### timeout_ms \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_timeout_ms\}

###### type \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_type\}

_Default Value:_ `"function"`

##### TransferCallTool \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_transfercalltool\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"},{"title":"Min Items: 1","variant":"warning"},{"title":"Max Items: 10","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### destinations \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_destinations\}

##### TransferTarget \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_destinations_transfertarget\}

One allowed hand-off, chosen by the model through `id` alone.

The address never reaches the model: it only sees `id` and `condition`, so it
cannot dial a near-miss of a real number.

###### condition \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_destinations_transfertarget_condition\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### destination \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_destinations_transfertarget_destination\}

##### PhoneDestination \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_destinations_transfertarget_destination_phonedestination\}

###### number \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_destinations_transfertarget_destination_phonedestination_number\}

###### type \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_destinations_transfertarget_destination_phonedestination_type\}

_Default Value:_ `"phone"`

##### SipDestination \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_destinations_transfertarget_destination_sipdestination\}

###### type \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_destinations_transfertarget_destination_sipdestination_type\}

_Default Value:_ `"sip"`

###### uri \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_destinations_transfertarget_destination_sipdestination_uri\}

##### AmazonConnectDestination \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_destinations_transfertarget_destination_amazonconnectdestination\}

Hand the contact back to Amazon Connect with FINISH(ESCALATE).

###### type \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_destinations_transfertarget_destination_amazonconnectdestination_type\}

_Default Value:_ `"amazon_connect"`

###### id \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_destinations_transfertarget_id\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### filler \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_filler\}

##### StaticToolFiller \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_filler_statictoolfiller\}

###### text \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_filler_statictoolfiller_text\}

###### type \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

###### type \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_type\}

_Default Value:_ `"transfer_call"`

##### HangUpTool \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_hanguptool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_hanguptool_filler\}

##### StaticToolFiller \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_hanguptool_filler_statictoolfiller\}

###### text \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_hanguptool_filler_statictoolfiller_text\}

###### type \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_hanguptool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_hanguptool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_hanguptool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_hanguptool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_hanguptool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_hanguptool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_hanguptool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_hanguptool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

###### type \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tools_hanguptool_type\}

_Default Value:_ `"hang_up"`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tts \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tts\}

##### AudioTTSConfig \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tts_audiottsconfig\}

###### expressiveness \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tts_audiottsconfig_expressiveness\}

###### model \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tts_audiottsconfig_model\}

###### phoneme_hints \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tts_audiottsconfig_phoneme_hints\}

###### voice_id \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_tts_audiottsconfig_voice_id\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### turn \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_turn\}

##### AudioTurnConfig \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_turn_audioturnconfig\}

###### allow_interruptions \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_turn_audioturnconfig_allow_interruptions\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### inactivity \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_turn_audioturnconfig_inactivity\}

##### AudioInactivityConfig \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_turn_audioturnconfig_inactivity_audioinactivityconfig\}

###### max_reminders \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_turn_audioturnconfig_inactivity_audioinactivityconfig_max_reminders\}

###### messages \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_turn_audioturnconfig_inactivity_audioinactivityconfig_messages\}

###### timeout_ms \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_turn_audioturnconfig_inactivity_audioinactivityconfig_timeout_ms\}

###### welcome_message \{#operation-create_agent_v1_audio_agents_post_request_configuration_audioagentconfigurationrequest_welcome_message\}

###### description \{#operation-create_agent_v1_audio_agents_post_request_description\}

###### name \{#operation-create_agent_v1_audio_agents_post_request_name\}

#### Responses Examples \{#operation-create_agent_v1_audio_agents_post_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "id": "ipsum eiusmod",
  "owner_id": "consequat do",
  "updated_at": "2025-10-07T20:56:01.974Z"
}
```

#### Responses \{#operation-create_agent_v1_audio_agents_post_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### configuration \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration\}

##### AudioAgentConfigurationResponseConfig \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig\}

###### instructions \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_instructions\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### llm \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_llm\}

##### AudioLLMConfig \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_llm_audiollmconfig\}

###### model \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_llm_audiollmconfig_model\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### stt \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt\}

##### AudioSTTConfig \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig\}

###### context_bias \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_context_bias\}

###### language \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_language\}

###### model \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_model\}

###### target_streaming_delay_ms \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_target_streaming_delay_ms\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### turn_detection \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection\}

##### AudioTurnDetectionConfig \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection_audioturndetectionconfig\}

###### eager_end_threshold \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection_audioturndetectionconfig_eager_end_threshold\}

###### end_threshold \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection_audioturndetectionconfig_end_threshold\}

###### end_timeout_ms \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection_audioturndetectionconfig_end_timeout_ms\}

###### min_silence_ms \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection_audioturndetectionconfig_min_silence_ms\}

###### start_threshold \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection_audioturndetectionconfig_start_threshold\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tools \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools\}

##### VoiceAgentWebSearchTool \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler\}

##### StaticToolFiller \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_statictoolfiller\}

###### text \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_statictoolfiller_text\}

###### type \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_tool_configuration\}

##### ToolConfiguration \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_type\}

_Default Value:_ `"web_search"`

##### VoiceAgentDocumentLibraryTool \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler\}

##### StaticToolFiller \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_statictoolfiller\}

###### text \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_statictoolfiller_text\}

###### type \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

###### library_ids \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_library_ids\}

Ids of the library in which to search.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_tool_configuration\}

##### ToolConfiguration \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_type\}

_Default Value:_ `"document_library"`

##### VoiceAgentCustomConnector \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### authorization \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization\}

Deprecated: per-request connector credentials will be removed. Authenticate the connector through the Connectors API instead.

##### OAuth2TokenAuth \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization_oauth2tokenauth\}

###### type \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization_oauth2tokenauth_type\}

_Default Value:_ `"oauth2-token"`

###### value \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization_oauth2tokenauth_value\}

##### APIKeyAuth \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization_apikeyauth\}

###### type \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization_apikeyauth_type\}

_Default Value:_ `"api-key"`

###### value \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization_apikeyauth_value\}

###### connector_id \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_connector_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler\}

##### StaticToolFiller \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_statictoolfiller\}

###### text \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_statictoolfiller_text\}

###### type \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller_instructions\}

###### type \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tool_configuration \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_tool_configuration\}

##### ToolConfiguration \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration\}

###### exclude \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_type\}

_Default Value:_ `"connector"`

##### VoiceAgentFunctionTool \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler\}

##### StaticToolFiller \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_statictoolfiller\}

###### text \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_statictoolfiller_text\}

###### type \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### function \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_function\}

##### Function \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_function_function\}

###### description \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_function_function_description\}

_Default Value:_ `""`

###### name \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_function_function_name\}

###### parameters \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_function_function_parameters\}

###### strict \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_function_function_strict\}

_Default Value:_ `false`

###### timeout_ms \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_timeout_ms\}

###### type \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_type\}

_Default Value:_ `"function"`

##### TransferCallTool \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"},{"title":"Min Items: 1","variant":"warning"},{"title":"Max Items: 10","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### destinations \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations\}

##### TransferTarget \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget\}

One allowed hand-off, chosen by the model through `id` alone.

The address never reaches the model: it only sees `id` and `condition`, so it
cannot dial a near-miss of a real number.

###### condition \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_condition\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### destination \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination\}

##### PhoneDestination \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_phonedestination\}

###### number \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_phonedestination_number\}

###### type \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_phonedestination_type\}

_Default Value:_ `"phone"`

##### SipDestination \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_sipdestination\}

###### type \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_sipdestination_type\}

_Default Value:_ `"sip"`

###### uri \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_sipdestination_uri\}

##### AmazonConnectDestination \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_amazonconnectdestination\}

Hand the contact back to Amazon Connect with FINISH(ESCALATE).

###### type \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_amazonconnectdestination_type\}

_Default Value:_ `"amazon_connect"`

###### id \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_id\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### filler \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler\}

##### StaticToolFiller \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_statictoolfiller\}

###### text \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_statictoolfiller_text\}

###### type \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

###### type \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_type\}

_Default Value:_ `"transfer_call"`

##### HangUpTool \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler\}

##### StaticToolFiller \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_statictoolfiller\}

###### text \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_statictoolfiller_text\}

###### type \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

###### type \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_type\}

_Default Value:_ `"hang_up"`

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tts \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tts\}

##### AudioTTSConfig \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tts_audiottsconfig\}

###### expressiveness \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tts_audiottsconfig_expressiveness\}

###### model \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tts_audiottsconfig_model\}

###### phoneme_hints \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tts_audiottsconfig_phoneme_hints\}

###### voice_id \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tts_audiottsconfig_voice_id\}

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### turn \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_turn\}

##### AudioTurnConfig \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig\}

###### allow_interruptions \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig_allow_interruptions\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### inactivity \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig_inactivity\}

##### AudioInactivityConfig \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig_inactivity_audioinactivityconfig\}

###### max_reminders \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig_inactivity_audioinactivityconfig_max_reminders\}

###### messages \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig_inactivity_audioinactivityconfig_messages\}

###### timeout_ms \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig_inactivity_audioinactivityconfig_timeout_ms\}

###### welcome_message \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_welcome_message\}

###### created_at \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_created_at\}

###### description \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_description\}

###### id \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_id\}

###### name \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_name\}

###### owner_id \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_owner_id\}

###### updated_at \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_updated_at\}

###### version \{#operation-create_agent_v1_audio_agents_post_responses_200_application-json_version\}

### <b>GET</b> /v1/audio/agents/\{agent\_id\} \{#operation-get_agent_v1_audio_agents_agent_id_get\}

_Get an audio agent_

Get an audio agent

cURL

```curl
curl https://api.mistral.ai/v1/audio/agents/{agent_id} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_agent_v1_audio_agents_agent_id_get_parameters\}

###### agent_id \{#operation-get_agent_v1_audio_agents_agent_id_get_parameters_agent_id\}

###### version \{#operation-get_agent_v1_audio_agents_agent_id_get_parameters_version\}

Version to return. Defaults to the latest version.

#### Responses Examples \{#operation-get_agent_v1_audio_agents_agent_id_get_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "id": "ipsum eiusmod",
  "owner_id": "consequat do",
  "updated_at": "2025-10-07T20:56:01.974Z"
}
```

#### Responses \{#operation-get_agent_v1_audio_agents_agent_id_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### configuration \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration\}

##### AudioAgentConfigurationResponseConfig \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig\}

###### instructions \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_instructions\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### llm \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_llm\}

##### AudioLLMConfig \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_llm_audiollmconfig\}

###### model \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_llm_audiollmconfig_model\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### stt \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt\}

##### AudioSTTConfig \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig\}

###### context_bias \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_context_bias\}

###### language \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_language\}

###### model \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_model\}

###### target_streaming_delay_ms \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_target_streaming_delay_ms\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### turn_detection \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection\}

##### AudioTurnDetectionConfig \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection_audioturndetectionconfig\}

###### eager_end_threshold \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection_audioturndetectionconfig_eager_end_threshold\}

###### end_threshold \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection_audioturndetectionconfig_end_threshold\}

###### end_timeout_ms \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection_audioturndetectionconfig_end_timeout_ms\}

###### min_silence_ms \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection_audioturndetectionconfig_min_silence_ms\}

###### start_threshold \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection_audioturndetectionconfig_start_threshold\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tools \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools\}

##### VoiceAgentWebSearchTool \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler\}

##### StaticToolFiller \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_statictoolfiller\}

###### text \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_statictoolfiller_text\}

###### type \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_tool_configuration\}

##### ToolConfiguration \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_type\}

_Default Value:_ `"web_search"`

##### VoiceAgentDocumentLibraryTool \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler\}

##### StaticToolFiller \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_statictoolfiller\}

###### text \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_statictoolfiller_text\}

###### type \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

###### library_ids \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_library_ids\}

Ids of the library in which to search.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_tool_configuration\}

##### ToolConfiguration \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_type\}

_Default Value:_ `"document_library"`

##### VoiceAgentCustomConnector \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### authorization \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization\}

Deprecated: per-request connector credentials will be removed. Authenticate the connector through the Connectors API instead.

##### OAuth2TokenAuth \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization_oauth2tokenauth\}

###### type \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization_oauth2tokenauth_type\}

_Default Value:_ `"oauth2-token"`

###### value \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization_oauth2tokenauth_value\}

##### APIKeyAuth \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization_apikeyauth\}

###### type \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization_apikeyauth_type\}

_Default Value:_ `"api-key"`

###### value \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization_apikeyauth_value\}

###### connector_id \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_connector_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler\}

##### StaticToolFiller \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_statictoolfiller\}

###### text \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_statictoolfiller_text\}

###### type \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller_instructions\}

###### type \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tool_configuration \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_tool_configuration\}

##### ToolConfiguration \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration\}

###### exclude \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_type\}

_Default Value:_ `"connector"`

##### VoiceAgentFunctionTool \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler\}

##### StaticToolFiller \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_statictoolfiller\}

###### text \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_statictoolfiller_text\}

###### type \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### function \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_function\}

##### Function \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_function_function\}

###### description \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_function_function_description\}

_Default Value:_ `""`

###### name \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_function_function_name\}

###### parameters \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_function_function_parameters\}

###### strict \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_function_function_strict\}

_Default Value:_ `false`

###### timeout_ms \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_timeout_ms\}

###### type \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_type\}

_Default Value:_ `"function"`

##### TransferCallTool \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"},{"title":"Min Items: 1","variant":"warning"},{"title":"Max Items: 10","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### destinations \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations\}

##### TransferTarget \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget\}

One allowed hand-off, chosen by the model through `id` alone.

The address never reaches the model: it only sees `id` and `condition`, so it
cannot dial a near-miss of a real number.

###### condition \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_condition\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### destination \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination\}

##### PhoneDestination \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_phonedestination\}

###### number \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_phonedestination_number\}

###### type \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_phonedestination_type\}

_Default Value:_ `"phone"`

##### SipDestination \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_sipdestination\}

###### type \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_sipdestination_type\}

_Default Value:_ `"sip"`

###### uri \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_sipdestination_uri\}

##### AmazonConnectDestination \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_amazonconnectdestination\}

Hand the contact back to Amazon Connect with FINISH(ESCALATE).

###### type \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_amazonconnectdestination_type\}

_Default Value:_ `"amazon_connect"`

###### id \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_id\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### filler \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler\}

##### StaticToolFiller \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_statictoolfiller\}

###### text \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_statictoolfiller_text\}

###### type \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

###### type \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_type\}

_Default Value:_ `"transfer_call"`

##### HangUpTool \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler\}

##### StaticToolFiller \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_statictoolfiller\}

###### text \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_statictoolfiller_text\}

###### type \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

###### type \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_type\}

_Default Value:_ `"hang_up"`

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tts \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tts\}

##### AudioTTSConfig \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tts_audiottsconfig\}

###### expressiveness \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tts_audiottsconfig_expressiveness\}

###### model \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tts_audiottsconfig_model\}

###### phoneme_hints \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tts_audiottsconfig_phoneme_hints\}

###### voice_id \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tts_audiottsconfig_voice_id\}

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### turn \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_turn\}

##### AudioTurnConfig \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig\}

###### allow_interruptions \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig_allow_interruptions\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### inactivity \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig_inactivity\}

##### AudioInactivityConfig \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig_inactivity_audioinactivityconfig\}

###### max_reminders \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig_inactivity_audioinactivityconfig_max_reminders\}

###### messages \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig_inactivity_audioinactivityconfig_messages\}

###### timeout_ms \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig_inactivity_audioinactivityconfig_timeout_ms\}

###### welcome_message \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_welcome_message\}

###### created_at \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_created_at\}

###### description \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_description\}

###### id \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_id\}

###### name \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_name\}

###### owner_id \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_owner_id\}

###### updated_at \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_updated_at\}

###### version \{#operation-get_agent_v1_audio_agents_agent_id_get_responses_200_application-json_version\}

### <b>PUT</b> /v1/audio/agents/\{agent\_id\} \{#operation-update_agent_v1_audio_agents_agent_id_put\}

_Update an audio agent_

Update an audio agent

cURL

```curl
curl https://api.mistral.ai/v1/audio/agents/{agent_id} \
 -X PUT \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "configuration": {},
  "name": "ipsum eiusmod"
}'
```

#### Parameters \{#operation-update_agent_v1_audio_agents_agent_id_put_parameters\}

###### agent_id \{#operation-update_agent_v1_audio_agents_agent_id_put_parameters_agent_id\}

#### Request Example \{#operation-update_agent_v1_audio_agents_agent_id_put_request-examples\}

```json
{
  "configuration": {},
  "name": "ipsum eiusmod"
}
```

#### Request Body \{#operation-update_agent_v1_audio_agents_agent_id_put_request\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### configuration \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration\}

##### AudioAgentConfigurationRequest \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest\}

###### instructions \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_instructions\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### llm \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_llm\}

##### AudioLLMConfig \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_llm_audiollmconfig\}

###### model \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_llm_audiollmconfig_model\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### stt \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_stt\}

##### AudioSTTConfig \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_stt_audiosttconfig\}

###### context_bias \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_stt_audiosttconfig_context_bias\}

###### language \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_stt_audiosttconfig_language\}

###### model \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_stt_audiosttconfig_model\}

###### target_streaming_delay_ms \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_stt_audiosttconfig_target_streaming_delay_ms\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### turn_detection \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_stt_audiosttconfig_turn_detection\}

##### AudioTurnDetectionConfig \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_stt_audiosttconfig_turn_detection_audioturndetectionconfig\}

###### eager_end_threshold \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_stt_audiosttconfig_turn_detection_audioturndetectionconfig_eager_end_threshold\}

###### end_threshold \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_stt_audiosttconfig_turn_detection_audioturndetectionconfig_end_threshold\}

###### end_timeout_ms \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_stt_audiosttconfig_turn_detection_audioturndetectionconfig_end_timeout_ms\}

###### min_silence_ms \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_stt_audiosttconfig_turn_detection_audioturndetectionconfig_min_silence_ms\}

###### start_threshold \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_stt_audiosttconfig_turn_detection_audioturndetectionconfig_start_threshold\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tools \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools\}

##### VoiceAgentWebSearchTool \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_filler\}

##### StaticToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_filler_statictoolfiller\}

###### text \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_filler_statictoolfiller_text\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_tool_configuration\}

##### ToolConfiguration \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentwebsearchtool_type\}

_Default Value:_ `"web_search"`

##### VoiceAgentDocumentLibraryTool \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_filler\}

##### StaticToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_filler_statictoolfiller\}

###### text \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_filler_statictoolfiller_text\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

###### library_ids \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_library_ids\}

Ids of the library in which to search.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_tool_configuration\}

##### ToolConfiguration \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentdocumentlibrarytool_type\}

_Default Value:_ `"document_library"`

##### VoiceAgentCustomConnector \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### authorization \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_authorization\}

Deprecated: per-request connector credentials will be removed. Authenticate the connector through the Connectors API instead.

##### OAuth2TokenAuth \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_authorization_oauth2tokenauth\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_authorization_oauth2tokenauth_type\}

_Default Value:_ `"oauth2-token"`

###### value \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_authorization_oauth2tokenauth_value\}

##### APIKeyAuth \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_authorization_apikeyauth\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_authorization_apikeyauth_type\}

_Default Value:_ `"api-key"`

###### value \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_authorization_apikeyauth_value\}

###### connector_id \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_connector_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_filler\}

##### StaticToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_filler_statictoolfiller\}

###### text \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_filler_statictoolfiller_text\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_filler_generatedtoolfiller_instructions\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tool_configuration \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_tool_configuration\}

##### ToolConfiguration \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration\}

###### exclude \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentcustomconnector_type\}

_Default Value:_ `"connector"`

##### VoiceAgentFunctionToolRequest \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_filler\}

##### StaticToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_filler_statictoolfiller\}

###### text \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_filler_statictoolfiller_text\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_filler_generatedtoolfiller_instructions\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### function \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_function\}

##### FunctionRequest \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_function_functionrequest\}

###### description \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_function_functionrequest_description\}

_Default Value:_ `""`

###### name \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_function_functionrequest_name\}

###### parameters \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_function_functionrequest_parameters\}

###### strict \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_function_functionrequest_strict\}

_Default Value:_ `false`

###### timeout_ms \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_timeout_ms\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_voiceagentfunctiontoolrequest_type\}

_Default Value:_ `"function"`

##### TransferCallTool \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_transfercalltool\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"},{"title":"Min Items: 1","variant":"warning"},{"title":"Max Items: 10","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### destinations \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_destinations\}

##### TransferTarget \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_destinations_transfertarget\}

One allowed hand-off, chosen by the model through `id` alone.

The address never reaches the model: it only sees `id` and `condition`, so it
cannot dial a near-miss of a real number.

###### condition \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_destinations_transfertarget_condition\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### destination \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_destinations_transfertarget_destination\}

##### PhoneDestination \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_destinations_transfertarget_destination_phonedestination\}

###### number \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_destinations_transfertarget_destination_phonedestination_number\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_destinations_transfertarget_destination_phonedestination_type\}

_Default Value:_ `"phone"`

##### SipDestination \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_destinations_transfertarget_destination_sipdestination\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_destinations_transfertarget_destination_sipdestination_type\}

_Default Value:_ `"sip"`

###### uri \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_destinations_transfertarget_destination_sipdestination_uri\}

##### AmazonConnectDestination \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_destinations_transfertarget_destination_amazonconnectdestination\}

Hand the contact back to Amazon Connect with FINISH(ESCALATE).

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_destinations_transfertarget_destination_amazonconnectdestination_type\}

_Default Value:_ `"amazon_connect"`

###### id \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_destinations_transfertarget_id\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### filler \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_filler\}

##### StaticToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_filler_statictoolfiller\}

###### text \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_filler_statictoolfiller_text\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_transfercalltool_type\}

_Default Value:_ `"transfer_call"`

##### HangUpTool \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_hanguptool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_hanguptool_filler\}

##### StaticToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_hanguptool_filler_statictoolfiller\}

###### text \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_hanguptool_filler_statictoolfiller_text\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_hanguptool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_hanguptool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_hanguptool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_hanguptool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_hanguptool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_hanguptool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_hanguptool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_hanguptool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tools_hanguptool_type\}

_Default Value:_ `"hang_up"`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tts \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tts\}

##### AudioTTSConfig \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tts_audiottsconfig\}

###### expressiveness \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tts_audiottsconfig_expressiveness\}

###### model \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tts_audiottsconfig_model\}

###### phoneme_hints \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tts_audiottsconfig_phoneme_hints\}

###### voice_id \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_tts_audiottsconfig_voice_id\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### turn \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_turn\}

##### AudioTurnConfig \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_turn_audioturnconfig\}

###### allow_interruptions \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_turn_audioturnconfig_allow_interruptions\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### inactivity \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_turn_audioturnconfig_inactivity\}

##### AudioInactivityConfig \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_turn_audioturnconfig_inactivity_audioinactivityconfig\}

###### max_reminders \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_turn_audioturnconfig_inactivity_audioinactivityconfig_max_reminders\}

###### messages \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_turn_audioturnconfig_inactivity_audioinactivityconfig_messages\}

###### timeout_ms \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_turn_audioturnconfig_inactivity_audioinactivityconfig_timeout_ms\}

###### welcome_message \{#operation-update_agent_v1_audio_agents_agent_id_put_request_configuration_audioagentconfigurationrequest_welcome_message\}

###### description \{#operation-update_agent_v1_audio_agents_agent_id_put_request_description\}

###### name \{#operation-update_agent_v1_audio_agents_agent_id_put_request_name\}

#### Responses Examples \{#operation-update_agent_v1_audio_agents_agent_id_put_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "id": "ipsum eiusmod",
  "owner_id": "consequat do",
  "updated_at": "2025-10-07T20:56:01.974Z"
}
```

#### Responses \{#operation-update_agent_v1_audio_agents_agent_id_put_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### configuration \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration\}

##### AudioAgentConfigurationResponseConfig \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig\}

###### instructions \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_instructions\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### llm \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_llm\}

##### AudioLLMConfig \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_llm_audiollmconfig\}

###### model \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_llm_audiollmconfig_model\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### stt \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt\}

##### AudioSTTConfig \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig\}

###### context_bias \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_context_bias\}

###### language \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_language\}

###### model \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_model\}

###### target_streaming_delay_ms \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_target_streaming_delay_ms\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### turn_detection \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection\}

##### AudioTurnDetectionConfig \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection_audioturndetectionconfig\}

###### eager_end_threshold \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection_audioturndetectionconfig_eager_end_threshold\}

###### end_threshold \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection_audioturndetectionconfig_end_threshold\}

###### end_timeout_ms \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection_audioturndetectionconfig_end_timeout_ms\}

###### min_silence_ms \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection_audioturndetectionconfig_min_silence_ms\}

###### start_threshold \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection_audioturndetectionconfig_start_threshold\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tools \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools\}

##### VoiceAgentWebSearchTool \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler\}

##### StaticToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_statictoolfiller\}

###### text \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_statictoolfiller_text\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_tool_configuration\}

##### ToolConfiguration \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_type\}

_Default Value:_ `"web_search"`

##### VoiceAgentDocumentLibraryTool \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler\}

##### StaticToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_statictoolfiller\}

###### text \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_statictoolfiller_text\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

###### library_ids \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_library_ids\}

Ids of the library in which to search.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_tool_configuration\}

##### ToolConfiguration \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_type\}

_Default Value:_ `"document_library"`

##### VoiceAgentCustomConnector \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### authorization \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization\}

Deprecated: per-request connector credentials will be removed. Authenticate the connector through the Connectors API instead.

##### OAuth2TokenAuth \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization_oauth2tokenauth\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization_oauth2tokenauth_type\}

_Default Value:_ `"oauth2-token"`

###### value \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization_oauth2tokenauth_value\}

##### APIKeyAuth \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization_apikeyauth\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization_apikeyauth_type\}

_Default Value:_ `"api-key"`

###### value \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization_apikeyauth_value\}

###### connector_id \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_connector_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler\}

##### StaticToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_statictoolfiller\}

###### text \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_statictoolfiller_text\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller_instructions\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tool_configuration \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_tool_configuration\}

##### ToolConfiguration \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration\}

###### exclude \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_type\}

_Default Value:_ `"connector"`

##### VoiceAgentFunctionTool \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler\}

##### StaticToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_statictoolfiller\}

###### text \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_statictoolfiller_text\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### function \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_function\}

##### Function \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_function_function\}

###### description \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_function_function_description\}

_Default Value:_ `""`

###### name \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_function_function_name\}

###### parameters \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_function_function_parameters\}

###### strict \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_function_function_strict\}

_Default Value:_ `false`

###### timeout_ms \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_timeout_ms\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_type\}

_Default Value:_ `"function"`

##### TransferCallTool \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"},{"title":"Min Items: 1","variant":"warning"},{"title":"Max Items: 10","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### destinations \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations\}

##### TransferTarget \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget\}

One allowed hand-off, chosen by the model through `id` alone.

The address never reaches the model: it only sees `id` and `condition`, so it
cannot dial a near-miss of a real number.

###### condition \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_condition\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### destination \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination\}

##### PhoneDestination \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_phonedestination\}

###### number \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_phonedestination_number\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_phonedestination_type\}

_Default Value:_ `"phone"`

##### SipDestination \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_sipdestination\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_sipdestination_type\}

_Default Value:_ `"sip"`

###### uri \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_sipdestination_uri\}

##### AmazonConnectDestination \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_amazonconnectdestination\}

Hand the contact back to Amazon Connect with FINISH(ESCALATE).

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_amazonconnectdestination_type\}

_Default Value:_ `"amazon_connect"`

###### id \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_id\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### filler \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler\}

##### StaticToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_statictoolfiller\}

###### text \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_statictoolfiller_text\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_type\}

_Default Value:_ `"transfer_call"`

##### HangUpTool \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler\}

##### StaticToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_statictoolfiller\}

###### text \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_statictoolfiller_text\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

###### type \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_type\}

_Default Value:_ `"hang_up"`

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tts \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tts\}

##### AudioTTSConfig \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tts_audiottsconfig\}

###### expressiveness \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tts_audiottsconfig_expressiveness\}

###### model \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tts_audiottsconfig_model\}

###### phoneme_hints \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tts_audiottsconfig_phoneme_hints\}

###### voice_id \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_tts_audiottsconfig_voice_id\}

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### turn \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_turn\}

##### AudioTurnConfig \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig\}

###### allow_interruptions \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig_allow_interruptions\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### inactivity \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig_inactivity\}

##### AudioInactivityConfig \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig_inactivity_audioinactivityconfig\}

###### max_reminders \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig_inactivity_audioinactivityconfig_max_reminders\}

###### messages \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig_inactivity_audioinactivityconfig_messages\}

###### timeout_ms \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig_inactivity_audioinactivityconfig_timeout_ms\}

###### welcome_message \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_configuration_audioagentconfigurationresponseconfig_welcome_message\}

###### created_at \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_created_at\}

###### description \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_description\}

###### id \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_id\}

###### name \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_name\}

###### owner_id \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_owner_id\}

###### updated_at \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_updated_at\}

###### version \{#operation-update_agent_v1_audio_agents_agent_id_put_responses_200_application-json_version\}

### <b>DELETE</b> /v1/audio/agents/\{agent\_id\} \{#operation-delete_agent_v1_audio_agents_agent_id_delete\}

_Delete an audio agent_

Delete an audio agent

cURL

```curl
curl https://api.mistral.ai/v1/audio/agents/{agent_id} \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-delete_agent_v1_audio_agents_agent_id_delete_parameters\}

###### agent_id \{#operation-delete_agent_v1_audio_agents_agent_id_delete_parameters_agent_id\}

### <b>GET</b> /v1/audio/agents/\{agent\_id\}/versions \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get\}

_List audio agent versions_

List audio agent versions

cURL

```curl
curl https://api.mistral.ai/v1/audio/agents/{agent_id}/versions \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_parameters\}

###### agent_id \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_parameters_agent_id\}

###### page_size \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_parameters_page_size\}

Maximum number of versions to return

###### page_token \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_parameters_page_token\}

Cursor returned as next_page_token by the previous page

#### Responses Examples \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses-examples\}

200

```json
{
  "data": [
    {
      "created_at": "2025-10-07T20:56:01.974Z",
      "id": "ipsum eiusmod",
      "owner_id": "consequat do",
      "updated_at": "2025-10-07T20:56:01.974Z"
    }
  ]
}
```

#### Responses \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data\}

##### AudioAgentResponse \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### configuration \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration\}

##### AudioAgentConfigurationResponseConfig \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig\}

###### instructions \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_instructions\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### llm \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_llm\}

##### AudioLLMConfig \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_llm_audiollmconfig\}

###### model \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_llm_audiollmconfig_model\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### stt \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_stt\}

##### AudioSTTConfig \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig\}

###### context_bias \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_context_bias\}

###### language \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_language\}

###### model \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_model\}

###### target_streaming_delay_ms \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_target_streaming_delay_ms\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### turn_detection \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection\}

##### AudioTurnDetectionConfig \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection_audioturndetectionconfig\}

###### eager_end_threshold \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection_audioturndetectionconfig_eager_end_threshold\}

###### end_threshold \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection_audioturndetectionconfig_end_threshold\}

###### end_timeout_ms \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection_audioturndetectionconfig_end_timeout_ms\}

###### min_silence_ms \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection_audioturndetectionconfig_min_silence_ms\}

###### start_threshold \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_stt_audiosttconfig_turn_detection_audioturndetectionconfig_start_threshold\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tools \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools\}

##### VoiceAgentWebSearchTool \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler\}

##### StaticToolFiller \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_statictoolfiller\}

###### text \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_statictoolfiller_text\}

###### type \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_tool_configuration\}

##### ToolConfiguration \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentwebsearchtool_type\}

_Default Value:_ `"web_search"`

##### VoiceAgentDocumentLibraryTool \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler\}

##### StaticToolFiller \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_statictoolfiller\}

###### text \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_statictoolfiller_text\}

###### type \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

###### library_ids \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_library_ids\}

Ids of the library in which to search.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_tool_configuration\}

##### ToolConfiguration \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentdocumentlibrarytool_type\}

_Default Value:_ `"document_library"`

##### VoiceAgentCustomConnector \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### authorization \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization\}

Deprecated: per-request connector credentials will be removed. Authenticate the connector through the Connectors API instead.

##### OAuth2TokenAuth \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization_oauth2tokenauth\}

###### type \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization_oauth2tokenauth_type\}

_Default Value:_ `"oauth2-token"`

###### value \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization_oauth2tokenauth_value\}

##### APIKeyAuth \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization_apikeyauth\}

###### type \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization_apikeyauth_type\}

_Default Value:_ `"api-key"`

###### value \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_authorization_apikeyauth_value\}

###### connector_id \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_connector_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler\}

##### StaticToolFiller \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_statictoolfiller\}

###### text \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_statictoolfiller_text\}

###### type \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller_instructions\}

###### type \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_tool_configuration\}

##### ToolConfiguration \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration\}

###### exclude \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentcustomconnector_type\}

_Default Value:_ `"connector"`

##### VoiceAgentFunctionTool \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler\}

##### StaticToolFiller \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_statictoolfiller\}

###### text \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_statictoolfiller_text\}

###### type \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### function \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_function\}

##### Function \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_function_function\}

###### description \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_function_function_description\}

_Default Value:_ `""`

###### name \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_function_function_name\}

###### parameters \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_function_function_parameters\}

###### strict \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_function_function_strict\}

_Default Value:_ `false`

###### timeout_ms \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_timeout_ms\}

###### type \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_voiceagentfunctiontool_type\}

_Default Value:_ `"function"`

##### TransferCallTool \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"},{"title":"Min Items: 1","variant":"warning"},{"title":"Max Items: 10","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### destinations \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations\}

##### TransferTarget \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget\}

One allowed hand-off, chosen by the model through `id` alone.

The address never reaches the model: it only sees `id` and `condition`, so it
cannot dial a near-miss of a real number.

###### condition \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_condition\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### destination \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination\}

##### PhoneDestination \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_phonedestination\}

###### number \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_phonedestination_number\}

###### type \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_phonedestination_type\}

_Default Value:_ `"phone"`

##### SipDestination \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_sipdestination\}

###### type \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_sipdestination_type\}

_Default Value:_ `"sip"`

###### uri \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_sipdestination_uri\}

##### AmazonConnectDestination \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_amazonconnectdestination\}

Hand the contact back to Amazon Connect with FINISH(ESCALATE).

###### type \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_destination_amazonconnectdestination_type\}

_Default Value:_ `"amazon_connect"`

###### id \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_destinations_transfertarget_id\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### filler \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler\}

##### StaticToolFiller \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_statictoolfiller\}

###### text \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_statictoolfiller_text\}

###### type \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

###### type \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_transfercalltool_type\}

_Default Value:_ `"transfer_call"`

##### HangUpTool \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_hanguptool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler\}

##### StaticToolFiller \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_statictoolfiller\}

###### text \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_statictoolfiller_text\}

###### type \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

###### type \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tools_hanguptool_type\}

_Default Value:_ `"hang_up"`

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tts \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tts\}

##### AudioTTSConfig \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tts_audiottsconfig\}

###### expressiveness \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tts_audiottsconfig_expressiveness\}

###### model \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tts_audiottsconfig_model\}

###### phoneme_hints \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tts_audiottsconfig_phoneme_hints\}

###### voice_id \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_tts_audiottsconfig_voice_id\}

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### turn \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_turn\}

##### AudioTurnConfig \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig\}

###### allow_interruptions \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig_allow_interruptions\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### inactivity \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig_inactivity\}

##### AudioInactivityConfig \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig_inactivity_audioinactivityconfig\}

###### max_reminders \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig_inactivity_audioinactivityconfig_max_reminders\}

###### messages \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig_inactivity_audioinactivityconfig_messages\}

###### timeout_ms \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_turn_audioturnconfig_inactivity_audioinactivityconfig_timeout_ms\}

###### welcome_message \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_configuration_audioagentconfigurationresponseconfig_welcome_message\}

###### created_at \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_created_at\}

###### description \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_description\}

###### id \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_id\}

###### name \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_name\}

###### owner_id \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_owner_id\}

###### updated_at \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_updated_at\}

###### version \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_data_audioagentresponse_version\}

###### next_page_token \{#operation-list_agent_versions_v1_audio_agents_agent_id_versions_get_responses_200_application-json_next_page_token\}

Cursor for the next page, null on the last page

### <b>GET</b> /v1/audio/agents/\{agent\_id\}/sessions \{#operation-list_agent_sessions_v1_audio_agents_agent_id_sessions_get\}

_List audio agent sessions_

List audio agent sessions

cURL

```curl
curl https://api.mistral.ai/v1/audio/agents/{agent_id}/sessions \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-list_agent_sessions_v1_audio_agents_agent_id_sessions_get_parameters\}

###### agent_id \{#operation-list_agent_sessions_v1_audio_agents_agent_id_sessions_get_parameters_agent_id\}

###### page_size \{#operation-list_agent_sessions_v1_audio_agents_agent_id_sessions_get_parameters_page_size\}

Maximum number of sessions to return

###### page_token \{#operation-list_agent_sessions_v1_audio_agents_agent_id_sessions_get_parameters_page_token\}

Cursor returned as next_page_token by the previous page

#### Responses Examples \{#operation-list_agent_sessions_v1_audio_agents_agent_id_sessions_get_responses-examples\}

200

```json
{
  "data": [
    {
      "agent_id": "ipsum eiusmod",
      "id": "consequat do"
    }
  ]
}
```

#### Responses \{#operation-list_agent_sessions_v1_audio_agents_agent_id_sessions_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-list_agent_sessions_v1_audio_agents_agent_id_sessions_get_responses_200_application-json_data\}

##### AudioAgentSessionSummary \{#operation-list_agent_sessions_v1_audio_agents_agent_id_sessions_get_responses_200_application-json_data_audioagentsessionsummary\}

A session of a saved agent, without its transcript.

###### agent_id \{#operation-list_agent_sessions_v1_audio_agents_agent_id_sessions_get_responses_200_application-json_data_audioagentsessionsummary_agent_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### bridge_metadata \{#operation-list_agent_sessions_v1_audio_agents_agent_id_sessions_get_responses_200_application-json_data_audioagentsessionsummary_bridge_metadata\}

Contact metadata recorded when Amazon Connect starts a session.

##### AmazonConnectContact \{#operation-list_agent_sessions_v1_audio_agents_agent_id_sessions_get_responses_200_application-json_data_audioagentsessionsummary_bridge_metadata_amazonconnectcontact\}

Contact metadata recorded when Amazon Connect starts a session.

###### called_number \{#operation-list_agent_sessions_v1_audio_agents_agent_id_sessions_get_responses_200_application-json_data_audioagentsessionsummary_bridge_metadata_amazonconnectcontact_called_number\}

###### caller_number \{#operation-list_agent_sessions_v1_audio_agents_agent_id_sessions_get_responses_200_application-json_data_audioagentsessionsummary_bridge_metadata_amazonconnectcontact_caller_number\}

###### channel \{#operation-list_agent_sessions_v1_audio_agents_agent_id_sessions_get_responses_200_application-json_data_audioagentsessionsummary_bridge_metadata_amazonconnectcontact_channel\}

###### contact_arn \{#operation-list_agent_sessions_v1_audio_agents_agent_id_sessions_get_responses_200_application-json_data_audioagentsessionsummary_bridge_metadata_amazonconnectcontact_contact_arn\}

###### contact_id \{#operation-list_agent_sessions_v1_audio_agents_agent_id_sessions_get_responses_200_application-json_data_audioagentsessionsummary_bridge_metadata_amazonconnectcontact_contact_id\}

###### context_id \{#operation-list_agent_sessions_v1_audio_agents_agent_id_sessions_get_responses_200_application-json_data_audioagentsessionsummary_bridge_metadata_amazonconnectcontact_context_id\}

Amazon Connect session context ID.

###### instance_arn \{#operation-list_agent_sessions_v1_audio_agents_agent_id_sessions_get_responses_200_application-json_data_audioagentsessionsummary_bridge_metadata_amazonconnectcontact_instance_arn\}

###### instance_id \{#operation-list_agent_sessions_v1_audio_agents_agent_id_sessions_get_responses_200_application-json_data_audioagentsessionsummary_bridge_metadata_amazonconnectcontact_instance_id\}

###### type \{#operation-list_agent_sessions_v1_audio_agents_agent_id_sessions_get_responses_200_application-json_data_audioagentsessionsummary_bridge_metadata_amazonconnectcontact_type\}

###### duration \{#operation-list_agent_sessions_v1_audio_agents_agent_id_sessions_get_responses_200_application-json_data_audioagentsessionsummary_duration\}

Seconds from the first participant joining to the session ending, null if nobody joined or it is still running.

###### id \{#operation-list_agent_sessions_v1_audio_agents_agent_id_sessions_get_responses_200_application-json_data_audioagentsessionsummary_id\}

###### phone_number_id \{#operation-list_agent_sessions_v1_audio_agents_agent_id_sessions_get_responses_200_application-json_data_audioagentsessionsummary_phone_number_id\}

Set when the session came in over telephony.

###### started_at \{#operation-list_agent_sessions_v1_audio_agents_agent_id_sessions_get_responses_200_application-json_data_audioagentsessionsummary_started_at\}

When the first participant joined, null if nobody ever did.

###### next_page_token \{#operation-list_agent_sessions_v1_audio_agents_agent_id_sessions_get_responses_200_application-json_next_page_token\}

Cursor for the next page, null on the last page
