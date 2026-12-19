# Audio Sessions

Source: /api/endpoint/audio/sessions

> API for real-time audio agent sessions.

## Audio Sessions Endpoints

API for real-time audio agent sessions.

### <b>POST</b> /v1/audio/sessions \{#operation-create_session_v1_audio_sessions_post\}

_Create an agent session_

Create a real-time audio agent session.

cURL

```curl
curl https://api.mistral.ai/v1/audio/sessions \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Request Example \{#operation-create_session_v1_audio_sessions_post_request-examples\}

```json
{}
```

#### Request Body \{#operation-create_session_v1_audio_sessions_post_request\}

###### agent_id \{#operation-create_session_v1_audio_sessions_post_request_agent_id\}

###### agent_version \{#operation-create_session_v1_audio_sessions_post_request_agent_version\}

###### instructions \{#operation-create_session_v1_audio_sessions_post_request_instructions\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### llm \{#operation-create_session_v1_audio_sessions_post_request_llm\}

##### AudioLLMConfig \{#operation-create_session_v1_audio_sessions_post_request_llm_audiollmconfig\}

###### model \{#operation-create_session_v1_audio_sessions_post_request_llm_audiollmconfig_model\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### stt \{#operation-create_session_v1_audio_sessions_post_request_stt\}

##### AudioSTTConfig \{#operation-create_session_v1_audio_sessions_post_request_stt_audiosttconfig\}

###### context_bias \{#operation-create_session_v1_audio_sessions_post_request_stt_audiosttconfig_context_bias\}

###### language \{#operation-create_session_v1_audio_sessions_post_request_stt_audiosttconfig_language\}

###### model \{#operation-create_session_v1_audio_sessions_post_request_stt_audiosttconfig_model\}

###### target_streaming_delay_ms \{#operation-create_session_v1_audio_sessions_post_request_stt_audiosttconfig_target_streaming_delay_ms\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### turn_detection \{#operation-create_session_v1_audio_sessions_post_request_stt_audiosttconfig_turn_detection\}

##### AudioTurnDetectionConfig \{#operation-create_session_v1_audio_sessions_post_request_stt_audiosttconfig_turn_detection_audioturndetectionconfig\}

###### eager_end_threshold \{#operation-create_session_v1_audio_sessions_post_request_stt_audiosttconfig_turn_detection_audioturndetectionconfig_eager_end_threshold\}

###### end_threshold \{#operation-create_session_v1_audio_sessions_post_request_stt_audiosttconfig_turn_detection_audioturndetectionconfig_end_threshold\}

###### end_timeout_ms \{#operation-create_session_v1_audio_sessions_post_request_stt_audiosttconfig_turn_detection_audioturndetectionconfig_end_timeout_ms\}

###### min_silence_ms \{#operation-create_session_v1_audio_sessions_post_request_stt_audiosttconfig_turn_detection_audioturndetectionconfig_min_silence_ms\}

###### start_threshold \{#operation-create_session_v1_audio_sessions_post_request_stt_audiosttconfig_turn_detection_audioturndetectionconfig_start_threshold\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tools \{#operation-create_session_v1_audio_sessions_post_request_tools\}

##### VoiceAgentWebSearchTool \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentwebsearchtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentwebsearchtool_filler\}

##### StaticToolFiller \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentwebsearchtool_filler_statictoolfiller\}

###### text \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentwebsearchtool_filler_statictoolfiller_text\}

###### type \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentwebsearchtool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentwebsearchtool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentwebsearchtool_tool_configuration\}

##### ToolConfiguration \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentwebsearchtool_type\}

_Default Value:_ `"web_search"`

##### VoiceAgentDocumentLibraryTool \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentdocumentlibrarytool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentdocumentlibrarytool_filler\}

##### StaticToolFiller \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentdocumentlibrarytool_filler_statictoolfiller\}

###### text \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentdocumentlibrarytool_filler_statictoolfiller_text\}

###### type \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentdocumentlibrarytool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

###### library_ids \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentdocumentlibrarytool_library_ids\}

Ids of the library in which to search.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tool_configuration \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentdocumentlibrarytool_tool_configuration\}

##### ToolConfiguration \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentdocumentlibrarytool_type\}

_Default Value:_ `"document_library"`

##### VoiceAgentCustomConnector \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentcustomconnector\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### authorization \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentcustomconnector_authorization\}

Deprecated: per-request connector credentials will be removed. Authenticate the connector through the Connectors API instead.

##### OAuth2TokenAuth \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentcustomconnector_authorization_oauth2tokenauth\}

###### type \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentcustomconnector_authorization_oauth2tokenauth_type\}

_Default Value:_ `"oauth2-token"`

###### value \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentcustomconnector_authorization_oauth2tokenauth_value\}

##### APIKeyAuth \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentcustomconnector_authorization_apikeyauth\}

###### type \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentcustomconnector_authorization_apikeyauth_type\}

_Default Value:_ `"api-key"`

###### value \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentcustomconnector_authorization_apikeyauth_value\}

###### connector_id \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentcustomconnector_connector_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentcustomconnector_filler\}

##### StaticToolFiller \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentcustomconnector_filler_statictoolfiller\}

###### text \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentcustomconnector_filler_statictoolfiller_text\}

###### type \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentcustomconnector_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentcustomconnector_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentcustomconnector_filler_generatedtoolfiller_instructions\}

###### type \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentcustomconnector_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tool_configuration \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentcustomconnector_tool_configuration\}

##### ToolConfiguration \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration\}

###### exclude \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentcustomconnector_type\}

_Default Value:_ `"connector"`

##### VoiceAgentFunctionToolRequest \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentfunctiontoolrequest\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentfunctiontoolrequest_filler\}

##### StaticToolFiller \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentfunctiontoolrequest_filler_statictoolfiller\}

###### text \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentfunctiontoolrequest_filler_statictoolfiller_text\}

###### type \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentfunctiontoolrequest_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentfunctiontoolrequest_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentfunctiontoolrequest_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentfunctiontoolrequest_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentfunctiontoolrequest_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentfunctiontoolrequest_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentfunctiontoolrequest_filler_generatedtoolfiller_instructions\}

###### type \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentfunctiontoolrequest_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### function \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentfunctiontoolrequest_function\}

##### FunctionRequest \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentfunctiontoolrequest_function_functionrequest\}

###### description \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentfunctiontoolrequest_function_functionrequest_description\}

_Default Value:_ `""`

###### name \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentfunctiontoolrequest_function_functionrequest_name\}

###### parameters \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentfunctiontoolrequest_function_functionrequest_parameters\}

###### strict \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentfunctiontoolrequest_function_functionrequest_strict\}

_Default Value:_ `false`

###### timeout_ms \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentfunctiontoolrequest_timeout_ms\}

###### type \{#operation-create_session_v1_audio_sessions_post_request_tools_voiceagentfunctiontoolrequest_type\}

_Default Value:_ `"function"`

##### TransferCallTool \{#operation-create_session_v1_audio_sessions_post_request_tools_transfercalltool\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"},{"title":"Min Items: 1","variant":"warning"},{"title":"Max Items: 10","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### destinations \{#operation-create_session_v1_audio_sessions_post_request_tools_transfercalltool_destinations\}

##### TransferTarget \{#operation-create_session_v1_audio_sessions_post_request_tools_transfercalltool_destinations_transfertarget\}

One allowed hand-off, chosen by the model through `id` alone.

The address never reaches the model: it only sees `id` and `condition`, so it
cannot dial a near-miss of a real number.

###### condition \{#operation-create_session_v1_audio_sessions_post_request_tools_transfercalltool_destinations_transfertarget_condition\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### destination \{#operation-create_session_v1_audio_sessions_post_request_tools_transfercalltool_destinations_transfertarget_destination\}

##### PhoneDestination \{#operation-create_session_v1_audio_sessions_post_request_tools_transfercalltool_destinations_transfertarget_destination_phonedestination\}

###### number \{#operation-create_session_v1_audio_sessions_post_request_tools_transfercalltool_destinations_transfertarget_destination_phonedestination_number\}

###### type \{#operation-create_session_v1_audio_sessions_post_request_tools_transfercalltool_destinations_transfertarget_destination_phonedestination_type\}

_Default Value:_ `"phone"`

##### SipDestination \{#operation-create_session_v1_audio_sessions_post_request_tools_transfercalltool_destinations_transfertarget_destination_sipdestination\}

###### type \{#operation-create_session_v1_audio_sessions_post_request_tools_transfercalltool_destinations_transfertarget_destination_sipdestination_type\}

_Default Value:_ `"sip"`

###### uri \{#operation-create_session_v1_audio_sessions_post_request_tools_transfercalltool_destinations_transfertarget_destination_sipdestination_uri\}

##### AmazonConnectDestination \{#operation-create_session_v1_audio_sessions_post_request_tools_transfercalltool_destinations_transfertarget_destination_amazonconnectdestination\}

Hand the contact back to Amazon Connect with FINISH(ESCALATE).

###### type \{#operation-create_session_v1_audio_sessions_post_request_tools_transfercalltool_destinations_transfertarget_destination_amazonconnectdestination_type\}

_Default Value:_ `"amazon_connect"`

###### id \{#operation-create_session_v1_audio_sessions_post_request_tools_transfercalltool_destinations_transfertarget_id\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### filler \{#operation-create_session_v1_audio_sessions_post_request_tools_transfercalltool_filler\}

##### StaticToolFiller \{#operation-create_session_v1_audio_sessions_post_request_tools_transfercalltool_filler_statictoolfiller\}

###### text \{#operation-create_session_v1_audio_sessions_post_request_tools_transfercalltool_filler_statictoolfiller_text\}

###### type \{#operation-create_session_v1_audio_sessions_post_request_tools_transfercalltool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-create_session_v1_audio_sessions_post_request_tools_transfercalltool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-create_session_v1_audio_sessions_post_request_tools_transfercalltool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-create_session_v1_audio_sessions_post_request_tools_transfercalltool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-create_session_v1_audio_sessions_post_request_tools_transfercalltool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-create_session_v1_audio_sessions_post_request_tools_transfercalltool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-create_session_v1_audio_sessions_post_request_tools_transfercalltool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-create_session_v1_audio_sessions_post_request_tools_transfercalltool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

###### type \{#operation-create_session_v1_audio_sessions_post_request_tools_transfercalltool_type\}

_Default Value:_ `"transfer_call"`

##### HangUpTool \{#operation-create_session_v1_audio_sessions_post_request_tools_hanguptool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-create_session_v1_audio_sessions_post_request_tools_hanguptool_filler\}

##### StaticToolFiller \{#operation-create_session_v1_audio_sessions_post_request_tools_hanguptool_filler_statictoolfiller\}

###### text \{#operation-create_session_v1_audio_sessions_post_request_tools_hanguptool_filler_statictoolfiller_text\}

###### type \{#operation-create_session_v1_audio_sessions_post_request_tools_hanguptool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-create_session_v1_audio_sessions_post_request_tools_hanguptool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-create_session_v1_audio_sessions_post_request_tools_hanguptool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-create_session_v1_audio_sessions_post_request_tools_hanguptool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-create_session_v1_audio_sessions_post_request_tools_hanguptool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-create_session_v1_audio_sessions_post_request_tools_hanguptool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-create_session_v1_audio_sessions_post_request_tools_hanguptool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-create_session_v1_audio_sessions_post_request_tools_hanguptool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

###### type \{#operation-create_session_v1_audio_sessions_post_request_tools_hanguptool_type\}

_Default Value:_ `"hang_up"`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tts \{#operation-create_session_v1_audio_sessions_post_request_tts\}

##### AudioTTSConfig \{#operation-create_session_v1_audio_sessions_post_request_tts_audiottsconfig\}

###### expressiveness \{#operation-create_session_v1_audio_sessions_post_request_tts_audiottsconfig_expressiveness\}

###### model \{#operation-create_session_v1_audio_sessions_post_request_tts_audiottsconfig_model\}

###### phoneme_hints \{#operation-create_session_v1_audio_sessions_post_request_tts_audiottsconfig_phoneme_hints\}

###### voice_id \{#operation-create_session_v1_audio_sessions_post_request_tts_audiottsconfig_voice_id\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### turn \{#operation-create_session_v1_audio_sessions_post_request_turn\}

##### AudioTurnConfig \{#operation-create_session_v1_audio_sessions_post_request_turn_audioturnconfig\}

###### allow_interruptions \{#operation-create_session_v1_audio_sessions_post_request_turn_audioturnconfig_allow_interruptions\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### inactivity \{#operation-create_session_v1_audio_sessions_post_request_turn_audioturnconfig_inactivity\}

##### AudioInactivityConfig \{#operation-create_session_v1_audio_sessions_post_request_turn_audioturnconfig_inactivity_audioinactivityconfig\}

###### max_reminders \{#operation-create_session_v1_audio_sessions_post_request_turn_audioturnconfig_inactivity_audioinactivityconfig_max_reminders\}

###### messages \{#operation-create_session_v1_audio_sessions_post_request_turn_audioturnconfig_inactivity_audioinactivityconfig_messages\}

###### timeout_ms \{#operation-create_session_v1_audio_sessions_post_request_turn_audioturnconfig_inactivity_audioinactivityconfig_timeout_ms\}

###### welcome_message \{#operation-create_session_v1_audio_sessions_post_request_welcome_message\}

###### worker_name \{#operation-create_session_v1_audio_sessions_post_request_worker_name\}

Custom worker to dispatch to: omit it for the managed worker, send an empty string for the workspace's default custom worker, or the name a worker registered with. Custom workers must be enabled for the workspace.

#### Responses Examples \{#operation-create_session_v1_audio_sessions_post_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "expires_at": "2025-10-07T20:56:01.974Z",
  "id": "ipsum eiusmod",
  "participant_token": "consequat do",
  "server_url": "reprehenderit ut dolore"
}
```

#### Responses \{#operation-create_session_v1_audio_sessions_post_responses\}

200

Successful Response

###### created_at \{#operation-create_session_v1_audio_sessions_post_responses_200_application-json_created_at\}

###### expires_at \{#operation-create_session_v1_audio_sessions_post_responses_200_application-json_expires_at\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### function_tools \{#operation-create_session_v1_audio_sessions_post_responses_200_application-json_function_tools\}

Effective function declarations after saved-agent and session overrides are merged. Connected SDKs can compare them with their local handlers.

##### VoiceAgentFunctionTool \{#operation-create_session_v1_audio_sessions_post_responses_200_application-json_function_tools_voiceagentfunctiontool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-create_session_v1_audio_sessions_post_responses_200_application-json_function_tools_voiceagentfunctiontool_filler\}

##### StaticToolFiller \{#operation-create_session_v1_audio_sessions_post_responses_200_application-json_function_tools_voiceagentfunctiontool_filler_statictoolfiller\}

###### text \{#operation-create_session_v1_audio_sessions_post_responses_200_application-json_function_tools_voiceagentfunctiontool_filler_statictoolfiller_text\}

###### type \{#operation-create_session_v1_audio_sessions_post_responses_200_application-json_function_tools_voiceagentfunctiontool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-create_session_v1_audio_sessions_post_responses_200_application-json_function_tools_voiceagentfunctiontool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-create_session_v1_audio_sessions_post_responses_200_application-json_function_tools_voiceagentfunctiontool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-create_session_v1_audio_sessions_post_responses_200_application-json_function_tools_voiceagentfunctiontool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-create_session_v1_audio_sessions_post_responses_200_application-json_function_tools_voiceagentfunctiontool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-create_session_v1_audio_sessions_post_responses_200_application-json_function_tools_voiceagentfunctiontool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-create_session_v1_audio_sessions_post_responses_200_application-json_function_tools_voiceagentfunctiontool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-create_session_v1_audio_sessions_post_responses_200_application-json_function_tools_voiceagentfunctiontool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### function \{#operation-create_session_v1_audio_sessions_post_responses_200_application-json_function_tools_voiceagentfunctiontool_function\}

##### Function \{#operation-create_session_v1_audio_sessions_post_responses_200_application-json_function_tools_voiceagentfunctiontool_function_function\}

###### description \{#operation-create_session_v1_audio_sessions_post_responses_200_application-json_function_tools_voiceagentfunctiontool_function_function_description\}

_Default Value:_ `""`

###### name \{#operation-create_session_v1_audio_sessions_post_responses_200_application-json_function_tools_voiceagentfunctiontool_function_function_name\}

###### parameters \{#operation-create_session_v1_audio_sessions_post_responses_200_application-json_function_tools_voiceagentfunctiontool_function_function_parameters\}

###### strict \{#operation-create_session_v1_audio_sessions_post_responses_200_application-json_function_tools_voiceagentfunctiontool_function_function_strict\}

_Default Value:_ `false`

###### timeout_ms \{#operation-create_session_v1_audio_sessions_post_responses_200_application-json_function_tools_voiceagentfunctiontool_timeout_ms\}

###### type \{#operation-create_session_v1_audio_sessions_post_responses_200_application-json_function_tools_voiceagentfunctiontool_type\}

_Default Value:_ `"function"`

###### id \{#operation-create_session_v1_audio_sessions_post_responses_200_application-json_id\}

###### participant_token \{#operation-create_session_v1_audio_sessions_post_responses_200_application-json_participant_token\}

###### server_url \{#operation-create_session_v1_audio_sessions_post_responses_200_application-json_server_url\}

### <b>GET</b> /v1/audio/sessions/\{session\_id\} \{#operation-get_session_v1_audio_sessions_session_id_get\}

_Get session status_

Retrieve an audio agent session with the transcript of its conversation.

cURL

```curl
curl https://api.mistral.ai/v1/audio/sessions/{session_id} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_session_v1_audio_sessions_session_id_get_parameters\}

###### session_id \{#operation-get_session_v1_audio_sessions_session_id_get_parameters_session_id\}

#### Responses Examples \{#operation-get_session_v1_audio_sessions_session_id_get_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "id": "ipsum eiusmod",
  "num_participants": 87,
  "status": "active"
}
```

#### Responses \{#operation-get_session_v1_audio_sessions_session_id_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### bridge_metadata \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_bridge_metadata\}

Contact metadata recorded when Amazon Connect starts a session.

##### AmazonConnectContact \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_bridge_metadata_amazonconnectcontact\}

Contact metadata recorded when Amazon Connect starts a session.

###### called_number \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_bridge_metadata_amazonconnectcontact_called_number\}

###### caller_number \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_bridge_metadata_amazonconnectcontact_caller_number\}

###### channel \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_bridge_metadata_amazonconnectcontact_channel\}

###### contact_arn \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_bridge_metadata_amazonconnectcontact_contact_arn\}

###### contact_id \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_bridge_metadata_amazonconnectcontact_contact_id\}

###### context_id \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_bridge_metadata_amazonconnectcontact_context_id\}

Amazon Connect session context ID.

###### instance_arn \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_bridge_metadata_amazonconnectcontact_instance_arn\}

###### instance_id \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_bridge_metadata_amazonconnectcontact_instance_id\}

###### type \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_bridge_metadata_amazonconnectcontact_type\}

###### created_at \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_created_at\}

###### id \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_id\}

###### num_participants \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_num_participants\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### phone_call \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_phone_call\}

The phone line a session is attached to.

Present only when the caller reached the agent over telephony, `null` for a
session started from a browser or the API.

##### AudioSessionPhoneCall \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_phone_call_audiosessionphonecall\}

The phone line a session is attached to.

Present only when the caller reached the agent over telephony, `null` for a
session started from a browser or the API.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### phone_number \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_phone_call_audiosessionphonecall_phone_number\}

The line the call came in on, as it stands now.

##### AudioSessionPhoneNumber \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_phone_call_audiosessionphonecall_phone_number_audiosessionphonenumber\}

The line the call came in on, as it stands now.

###### id \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_phone_call_audiosessionphonecall_phone_number_audiosessionphonenumber_id\}

###### identifier \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_phone_call_audiosessionphonecall_phone_number_audiosessionphonenumber_identifier\}

What the caller dialed to reach this number.

###### name \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_phone_call_audiosessionphonecall_phone_number_audiosessionphonenumber_name\}

###### phone_number_id \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_phone_call_audiosessionphonecall_phone_number_id\}

###### status \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_status\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### transcripts \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts\}

The turns of the conversation, or null while no transcript has been recorded for this session yet.

##### AudioUserTranscriptTurn \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audiousertranscriptturn\}

###### content \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audiousertranscriptturn_content\}

Text as delivered in the conversation: the recognized transcript for user turns, and the audio actually played to the caller for assistant turns. Null only as a fallback for incomplete data.

###### duration_ms \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audiousertranscriptturn_duration_ms\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### latency \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audiousertranscriptturn_latency\}

##### AudioLatencyBreakdownUser \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audiousertranscriptturn_latency_audiolatencybreakdownuser\}

###### end_of_turn_delay_ms \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audiousertranscriptturn_latency_audiolatencybreakdownuser_end_of_turn_delay_ms\}

###### transcription_delay_ms \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audiousertranscriptturn_latency_audiolatencybreakdownuser_transcription_delay_ms\}

###### role \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audiousertranscriptturn_role\}

###### timestamp \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audiousertranscriptturn_timestamp\}

##### AudioAssistantTranscriptTurn \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audioassistanttranscriptturn\}

###### content \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audioassistanttranscriptturn_content\}

Text as delivered in the conversation: the recognized transcript for user turns, and the audio actually played to the caller for assistant turns. Null only as a fallback for incomplete data.

###### duration_ms \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audioassistanttranscriptturn_duration_ms\}

###### is_interruption \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audioassistanttranscriptturn_is_interruption\}

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### latency \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audioassistanttranscriptturn_latency\}

##### AudioLatencyBreakdownAssistant \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audioassistanttranscriptturn_latency_audiolatencybreakdownassistant\}

###### e2e_latency_ms \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audioassistanttranscriptturn_latency_audiolatencybreakdownassistant_e2e_latency_ms\}

###### llm_duration_ms \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audioassistanttranscriptturn_latency_audiolatencybreakdownassistant_llm_duration_ms\}

###### llm_ttft_ms \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audioassistanttranscriptturn_latency_audiolatencybreakdownassistant_llm_ttft_ms\}

###### tts_duration_ms \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audioassistanttranscriptturn_latency_audiolatencybreakdownassistant_tts_duration_ms\}

###### tts_ttfb_ms \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audioassistanttranscriptturn_latency_audiolatencybreakdownassistant_tts_ttfb_ms\}

###### role \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audioassistanttranscriptturn_role\}

###### timestamp \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audioassistanttranscriptturn_timestamp\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_calls \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audioassistanttranscriptturn_tool_calls\}

Tools the model requested in this step. Each result follows as a `tool` turn with the same id.

##### AudioToolCall \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audioassistanttranscriptturn_tool_calls_audiotoolcall\}

###### arguments \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audioassistanttranscriptturn_tool_calls_audiotoolcall_arguments\}

JSON text, or null when unavailable or withheld.

###### id \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audioassistanttranscriptturn_tool_calls_audiotoolcall_id\}

###### name \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audioassistanttranscriptturn_tool_calls_audiotoolcall_name\}

##### AudioToolTranscriptTurn \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audiotooltranscriptturn\}

###### duration_ms \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audiotooltranscriptturn_duration_ms\}

###### name \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audiotooltranscriptturn_name\}

###### result \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audiotooltranscriptturn_result\}

Decoded JSON or plain text; null when unavailable or withheld.

###### role \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audiotooltranscriptturn_role\}

###### status \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audiotooltranscriptturn_status\}

###### timestamp \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audiotooltranscriptturn_timestamp\}

When the tool started executing.

###### tool_call_id \{#operation-get_session_v1_audio_sessions_session_id_get_responses_200_application-json_transcripts_audiotooltranscriptturn_tool_call_id\}

### <b>DELETE</b> /v1/audio/sessions/\{session\_id\} \{#operation-delete_session_v1_audio_sessions_session_id_delete\}

_Stop an agent session_

Use POST /v1/audio/sessions/\{session_id\}/close instead.

cURL

```curl
curl https://api.mistral.ai/v1/audio/sessions/{session_id} \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-delete_session_v1_audio_sessions_session_id_delete_parameters\}

###### session_id \{#operation-delete_session_v1_audio_sessions_session_id_delete_parameters_session_id\}

### <b>PATCH</b> /v1/audio/sessions/\{session\_id\} \{#operation-update_session_v1_audio_sessions_session_id_patch\}

_Update a live agent session_

Update the instructions, tools or turn handling of a live session.

The agent applies the update at its next turn boundary, so it is not yet
applied when this returns.
The agent's `session_updated` and `session_update_failed` webhooks report
the outcome to your server.

cURL

```curl
curl https://api.mistral.ai/v1/audio/sessions/{session_id} \
 -X PATCH \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Parameters \{#operation-update_session_v1_audio_sessions_session_id_patch_parameters\}

###### session_id \{#operation-update_session_v1_audio_sessions_session_id_patch_parameters_session_id\}

#### Request Example \{#operation-update_session_v1_audio_sessions_session_id_patch_request-examples\}

```json
{}
```

#### Request Body \{#operation-update_session_v1_audio_sessions_session_id_patch_request\}

###### instructions \{#operation-update_session_v1_audio_sessions_session_id_patch_request_instructions\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### stt \{#operation-update_session_v1_audio_sessions_session_id_patch_request_stt\}

##### AudioSessionSTTUpdate \{#operation-update_session_v1_audio_sessions_session_id_patch_request_stt_audiosessionsttupdate\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### turn_detection \{#operation-update_session_v1_audio_sessions_session_id_patch_request_stt_audiosessionsttupdate_turn_detection\}

##### AudioTurnDetectionConfig \{#operation-update_session_v1_audio_sessions_session_id_patch_request_stt_audiosessionsttupdate_turn_detection_audioturndetectionconfig\}

###### eager_end_threshold \{#operation-update_session_v1_audio_sessions_session_id_patch_request_stt_audiosessionsttupdate_turn_detection_audioturndetectionconfig_eager_end_threshold\}

###### end_threshold \{#operation-update_session_v1_audio_sessions_session_id_patch_request_stt_audiosessionsttupdate_turn_detection_audioturndetectionconfig_end_threshold\}

###### end_timeout_ms \{#operation-update_session_v1_audio_sessions_session_id_patch_request_stt_audiosessionsttupdate_turn_detection_audioturndetectionconfig_end_timeout_ms\}

###### min_silence_ms \{#operation-update_session_v1_audio_sessions_session_id_patch_request_stt_audiosessionsttupdate_turn_detection_audioturndetectionconfig_min_silence_ms\}

###### start_threshold \{#operation-update_session_v1_audio_sessions_session_id_patch_request_stt_audiosessionsttupdate_turn_detection_audioturndetectionconfig_start_threshold\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tools \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools\}

##### VoiceAgentWebSearchTool \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentwebsearchtool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentwebsearchtool_filler\}

##### StaticToolFiller \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentwebsearchtool_filler_statictoolfiller\}

###### text \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentwebsearchtool_filler_statictoolfiller_text\}

###### type \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentwebsearchtool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentwebsearchtool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentwebsearchtool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentwebsearchtool_tool_configuration\}

##### ToolConfiguration \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentwebsearchtool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentwebsearchtool_type\}

_Default Value:_ `"web_search"`

##### VoiceAgentDocumentLibraryTool \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentdocumentlibrarytool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentdocumentlibrarytool_filler\}

##### StaticToolFiller \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentdocumentlibrarytool_filler_statictoolfiller\}

###### text \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentdocumentlibrarytool_filler_statictoolfiller_text\}

###### type \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentdocumentlibrarytool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentdocumentlibrarytool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

###### library_ids \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentdocumentlibrarytool_library_ids\}

Ids of the library in which to search.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentdocumentlibrarytool_tool_configuration\}

##### ToolConfiguration \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration\}

###### exclude \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentdocumentlibrarytool_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentdocumentlibrarytool_type\}

_Default Value:_ `"document_library"`

##### VoiceAgentCustomConnector \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentcustomconnector\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### authorization \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentcustomconnector_authorization\}

Deprecated: per-request connector credentials will be removed. Authenticate the connector through the Connectors API instead.

##### OAuth2TokenAuth \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentcustomconnector_authorization_oauth2tokenauth\}

###### type \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentcustomconnector_authorization_oauth2tokenauth_type\}

_Default Value:_ `"oauth2-token"`

###### value \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentcustomconnector_authorization_oauth2tokenauth_value\}

##### APIKeyAuth \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentcustomconnector_authorization_apikeyauth\}

###### type \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentcustomconnector_authorization_apikeyauth_type\}

_Default Value:_ `"api-key"`

###### value \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentcustomconnector_authorization_apikeyauth_value\}

###### connector_id \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentcustomconnector_connector_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentcustomconnector_filler\}

##### StaticToolFiller \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentcustomconnector_filler_statictoolfiller\}

###### text \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentcustomconnector_filler_statictoolfiller_text\}

###### type \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentcustomconnector_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentcustomconnector_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentcustomconnector_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentcustomconnector_filler_generatedtoolfiller_instructions\}

###### type \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentcustomconnector_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tool_configuration \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentcustomconnector_tool_configuration\}

##### ToolConfiguration \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration\}

###### exclude \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration_exclude\}

###### include \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration_include\}

###### requires_confirmation \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentcustomconnector_tool_configuration_toolconfiguration_requires_confirmation\}

###### type \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentcustomconnector_type\}

_Default Value:_ `"connector"`

##### VoiceAgentFunctionToolRequest \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentfunctiontoolrequest\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentfunctiontoolrequest_filler\}

##### StaticToolFiller \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentfunctiontoolrequest_filler_statictoolfiller\}

###### text \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentfunctiontoolrequest_filler_statictoolfiller_text\}

###### type \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentfunctiontoolrequest_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentfunctiontoolrequest_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentfunctiontoolrequest_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentfunctiontoolrequest_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentfunctiontoolrequest_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentfunctiontoolrequest_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentfunctiontoolrequest_filler_generatedtoolfiller_instructions\}

###### type \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentfunctiontoolrequest_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### function \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentfunctiontoolrequest_function\}

##### FunctionRequest \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentfunctiontoolrequest_function_functionrequest\}

###### description \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentfunctiontoolrequest_function_functionrequest_description\}

_Default Value:_ `""`

###### name \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentfunctiontoolrequest_function_functionrequest_name\}

###### parameters \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentfunctiontoolrequest_function_functionrequest_parameters\}

###### strict \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentfunctiontoolrequest_function_functionrequest_strict\}

_Default Value:_ `false`

###### timeout_ms \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentfunctiontoolrequest_timeout_ms\}

###### type \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_voiceagentfunctiontoolrequest_type\}

_Default Value:_ `"function"`

##### TransferCallTool \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_transfercalltool\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"},{"title":"Min Items: 1","variant":"warning"},{"title":"Max Items: 10","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### destinations \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_transfercalltool_destinations\}

##### TransferTarget \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_transfercalltool_destinations_transfertarget\}

One allowed hand-off, chosen by the model through `id` alone.

The address never reaches the model: it only sees `id` and `condition`, so it
cannot dial a near-miss of a real number.

###### condition \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_transfercalltool_destinations_transfertarget_condition\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### destination \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_transfercalltool_destinations_transfertarget_destination\}

##### PhoneDestination \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_transfercalltool_destinations_transfertarget_destination_phonedestination\}

###### number \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_transfercalltool_destinations_transfertarget_destination_phonedestination_number\}

###### type \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_transfercalltool_destinations_transfertarget_destination_phonedestination_type\}

_Default Value:_ `"phone"`

##### SipDestination \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_transfercalltool_destinations_transfertarget_destination_sipdestination\}

###### type \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_transfercalltool_destinations_transfertarget_destination_sipdestination_type\}

_Default Value:_ `"sip"`

###### uri \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_transfercalltool_destinations_transfertarget_destination_sipdestination_uri\}

##### AmazonConnectDestination \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_transfercalltool_destinations_transfertarget_destination_amazonconnectdestination\}

Hand the contact back to Amazon Connect with FINISH(ESCALATE).

###### type \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_transfercalltool_destinations_transfertarget_destination_amazonconnectdestination_type\}

_Default Value:_ `"amazon_connect"`

###### id \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_transfercalltool_destinations_transfertarget_id\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### filler \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_transfercalltool_filler\}

##### StaticToolFiller \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_transfercalltool_filler_statictoolfiller\}

###### text \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_transfercalltool_filler_statictoolfiller_text\}

###### type \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_transfercalltool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_transfercalltool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_transfercalltool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_transfercalltool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_transfercalltool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_transfercalltool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_transfercalltool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_transfercalltool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

###### type \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_transfercalltool_type\}

_Default Value:_ `"transfer_call"`

##### HangUpTool \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_hanguptool\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filler \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_hanguptool_filler\}

##### StaticToolFiller \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_hanguptool_filler_statictoolfiller\}

###### text \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_hanguptool_filler_statictoolfiller_text\}

###### type \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_hanguptool_filler_statictoolfiller_type\}

_Default Value:_ `"static"`

##### GeneratedToolFiller \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_hanguptool_filler_generatedtoolfiller\}

A filler the model writes for each call, in the user's language.

`instructions` guide what it says. `fallback` is spoken when it writes none;
without one, the call is silent.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### fallback \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_hanguptool_filler_generatedtoolfiller_fallback\}

##### StaticToolFiller \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_hanguptool_filler_generatedtoolfiller_fallback_statictoolfiller\}

###### text \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_hanguptool_filler_generatedtoolfiller_fallback_statictoolfiller_text\}

###### type \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_hanguptool_filler_generatedtoolfiller_fallback_statictoolfiller_type\}

_Default Value:_ `"static"`

###### instructions \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_hanguptool_filler_generatedtoolfiller_instructions\}

###### type \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_hanguptool_filler_generatedtoolfiller_type\}

_Default Value:_ `"generated"`

###### type \{#operation-update_session_v1_audio_sessions_session_id_patch_request_tools_hanguptool_type\}

_Default Value:_ `"hang_up"`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### turn \{#operation-update_session_v1_audio_sessions_session_id_patch_request_turn\}

##### AudioSessionTurnUpdate \{#operation-update_session_v1_audio_sessions_session_id_patch_request_turn_audiosessionturnupdate\}

###### allow_interruptions \{#operation-update_session_v1_audio_sessions_session_id_patch_request_turn_audiosessionturnupdate_allow_interruptions\}

#### Responses Examples \{#operation-update_session_v1_audio_sessions_session_id_patch_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "id": "ipsum eiusmod",
  "num_participants": 87,
  "status": "active"
}
```

#### Responses \{#operation-update_session_v1_audio_sessions_session_id_patch_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### bridge_metadata \{#operation-update_session_v1_audio_sessions_session_id_patch_responses_200_application-json_bridge_metadata\}

Contact metadata recorded when Amazon Connect starts a session.

##### AmazonConnectContact \{#operation-update_session_v1_audio_sessions_session_id_patch_responses_200_application-json_bridge_metadata_amazonconnectcontact\}

Contact metadata recorded when Amazon Connect starts a session.

###### called_number \{#operation-update_session_v1_audio_sessions_session_id_patch_responses_200_application-json_bridge_metadata_amazonconnectcontact_called_number\}

###### caller_number \{#operation-update_session_v1_audio_sessions_session_id_patch_responses_200_application-json_bridge_metadata_amazonconnectcontact_caller_number\}

###### channel \{#operation-update_session_v1_audio_sessions_session_id_patch_responses_200_application-json_bridge_metadata_amazonconnectcontact_channel\}

###### contact_arn \{#operation-update_session_v1_audio_sessions_session_id_patch_responses_200_application-json_bridge_metadata_amazonconnectcontact_contact_arn\}

###### contact_id \{#operation-update_session_v1_audio_sessions_session_id_patch_responses_200_application-json_bridge_metadata_amazonconnectcontact_contact_id\}

###### context_id \{#operation-update_session_v1_audio_sessions_session_id_patch_responses_200_application-json_bridge_metadata_amazonconnectcontact_context_id\}

Amazon Connect session context ID.

###### instance_arn \{#operation-update_session_v1_audio_sessions_session_id_patch_responses_200_application-json_bridge_metadata_amazonconnectcontact_instance_arn\}

###### instance_id \{#operation-update_session_v1_audio_sessions_session_id_patch_responses_200_application-json_bridge_metadata_amazonconnectcontact_instance_id\}

###### type \{#operation-update_session_v1_audio_sessions_session_id_patch_responses_200_application-json_bridge_metadata_amazonconnectcontact_type\}

###### created_at \{#operation-update_session_v1_audio_sessions_session_id_patch_responses_200_application-json_created_at\}

###### id \{#operation-update_session_v1_audio_sessions_session_id_patch_responses_200_application-json_id\}

###### num_participants \{#operation-update_session_v1_audio_sessions_session_id_patch_responses_200_application-json_num_participants\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### phone_call \{#operation-update_session_v1_audio_sessions_session_id_patch_responses_200_application-json_phone_call\}

The phone line a session is attached to.

Present only when the caller reached the agent over telephony, `null` for a
session started from a browser or the API.

##### AudioSessionPhoneCall \{#operation-update_session_v1_audio_sessions_session_id_patch_responses_200_application-json_phone_call_audiosessionphonecall\}

The phone line a session is attached to.

Present only when the caller reached the agent over telephony, `null` for a
session started from a browser or the API.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### phone_number \{#operation-update_session_v1_audio_sessions_session_id_patch_responses_200_application-json_phone_call_audiosessionphonecall_phone_number\}

The line the call came in on, as it stands now.

##### AudioSessionPhoneNumber \{#operation-update_session_v1_audio_sessions_session_id_patch_responses_200_application-json_phone_call_audiosessionphonecall_phone_number_audiosessionphonenumber\}

The line the call came in on, as it stands now.

###### id \{#operation-update_session_v1_audio_sessions_session_id_patch_responses_200_application-json_phone_call_audiosessionphonecall_phone_number_audiosessionphonenumber_id\}

###### identifier \{#operation-update_session_v1_audio_sessions_session_id_patch_responses_200_application-json_phone_call_audiosessionphonecall_phone_number_audiosessionphonenumber_identifier\}

What the caller dialed to reach this number.

###### name \{#operation-update_session_v1_audio_sessions_session_id_patch_responses_200_application-json_phone_call_audiosessionphonecall_phone_number_audiosessionphonenumber_name\}

###### phone_number_id \{#operation-update_session_v1_audio_sessions_session_id_patch_responses_200_application-json_phone_call_audiosessionphonecall_phone_number_id\}

###### status \{#operation-update_session_v1_audio_sessions_session_id_patch_responses_200_application-json_status\}

### <b>POST</b> /v1/audio/sessions/\{session\_id\}/close \{#operation-audio_v1_sessions_close\}

_Close an agent session_

Close an audio agent session: the agent leaves and a phone call hangs up.

The session stays readable. Closing a closed session succeeds.

cURL

```curl
curl https://api.mistral.ai/v1/audio/sessions/{session_id}/close \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-audio_v1_sessions_close_parameters\}

###### session_id \{#operation-audio_v1_sessions_close_parameters_session_id\}
