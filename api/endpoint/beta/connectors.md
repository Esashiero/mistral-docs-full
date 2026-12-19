# Beta Connectors

Source: /api/endpoint/beta/connectors

> (beta) Connectors API - manage your connectors

## Beta Connectors Endpoints

(beta) Connectors API - manage your connectors

### <b>GET</b> /v1/connectors \{#operation-connector_list_v1\}

_List all connectors._

List all your custom connectors with keyset pagination and filters.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.connectors.list({});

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

    res = mistral.beta.connectors.list(page_size=100)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/connectors \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-connector_list_v1_parameters\}

<ExpandableProperty
typeAnnotations={[{"title":"query","variant":"info"}]}
hasExpandableContent={false}
expandByDefault={false}

###### query_filters \{#operation-connector_list_v1_parameters_query_filters\}

###### supports_mcp \{#operation-connector_list_v1_parameters_query_filters_supports_mcp\}

Filter connectors by whether they expose an MCP-compatible tool interface.

###### cursor \{#operation-connector_list_v1_parameters_cursor\}

###### page_size \{#operation-connector_list_v1_parameters_page_size\}

#### Responses Examples \{#operation-connector_list_v1_responses-examples\}

200

```json
{
  "items": [
    {
      "created_at": "2025-10-07T20:56:01.974Z",
      "description": "ipsum eiusmod",
      "id": "consequat do",
      "modified_at": "2025-10-07T20:56:01.974Z",
      "name": "reprehenderit ut dolore",
      "owner_type": "user",
      "private_tool_execution": false,
      "protocol": "occaecat dolor sit",
      "supports_mcp": false,
      "visibility": "shared_global"
    }
  ],
  "pagination": {
    "page_size": 87
  }
}
```

#### Responses \{#operation-connector_list_v1_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### items \{#operation-connector_list_v1_responses_200_application-json_items\}

##### MCPConnector \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector\}

###### blocked_by \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_blocked_by\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### connection_credentials \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_credentials\}

##### AuthenticationConfiguration \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_credentials_authenticationconfiguration\}

###### authentication_type \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_credentials_authenticationconfiguration_authentication_type\}

###### creator_id \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_credentials_authenticationconfiguration_creator_id\}

###### is_default \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_credentials_authenticationconfiguration_is_default\}

_Default Value:_ `false`

###### name \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_credentials_authenticationconfiguration_name\}

###### scope \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_credentials_authenticationconfiguration_scope\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### status \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_credentials_authenticationconfiguration_status\}

##### CredentialsStatus \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus\}

###### error_http_code \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus_error_http_code\}

HTTP status codes and reason phrases

Status codes from the following RFCs are all observed:

* RFC 7231: Hypertext Transfer Protocol (HTTP/1.1), obsoletes 2616
* RFC 6585: Additional HTTP Status Codes
* RFC 3229: Delta encoding in HTTP
* RFC 4918: HTTP Extensions for WebDAV, obsoletes 2518
* RFC 5842: Binding Extensions to WebDAV
* RFC 7238: Permanent Redirect
* RFC 2295: Transparent Content Negotiation in HTTP
* RFC 2774: An HTTP Extension Framework
* RFC 7725: An HTTP Status Code to Report Legal Obstacles
* RFC 7540: Hypertext Transfer Protocol Version 2 (HTTP/2)
* RFC 2324: Hyper Text Coffee Pot Control Protocol (HTCPCP/1.0)
* RFC 8297: An HTTP Status Code for Indicating Hints
* RFC 8470: Using Early Data in HTTP

###### error_message \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus_error_message\}

###### last_checked_at \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus_last_checked_at\}

###### status_type \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus_status_type\}

###### title \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_credentials_authenticationconfiguration_title\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### connection_preferences \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_preferences\}

##### ConnectionPreference \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_preferences_connectionpreference\}

###### consumer_type \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_preferences_connectionpreference_consumer_type\}

###### http_proxy_enabled \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_preferences_connectionpreference_http_proxy_enabled\}

Whether raw HTTP calls through this connector are allowed at this level. Only applies to HTTP connectors: null when the level has no opinion, always the case for other connectors. False at any level switches them off for this level and the ones below.

###### is_default \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_preferences_connectionpreference_is_default\}

Deprecated: always `true`.

###### name \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_preferences_connectionpreference_name\}

Deprecated: always `default`, a connection holds a single preference.

_Default Value:_ `"default"`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_preferences_connectionpreference_tool_configuration\}

##### ToolExecutionConfiguration \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration\}

###### exclude \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_exclude\}

###### include \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_include\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### requires_confirmation \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation\}

##### LogicalExpression \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### expressions \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression_expressions\}

##### ToolProperties \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression_expressions_toolproperties\}

###### read_only \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression_expressions_toolproperties_read_only\}

###### type \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression_type\}

##### ToolProperties \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_toolproperties\}

###### read_only \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_toolproperties_read_only\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### skip_confirmation \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation\}

##### LogicalExpression \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### expressions \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression_expressions\}

##### ToolProperties \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression_expressions_toolproperties\}

###### read_only \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression_expressions_toolproperties_read_only\}

###### type \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression_type\}

##### ToolProperties \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_toolproperties\}

###### read_only \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_toolproperties_read_only\}

###### created_at \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_created_at\}

###### creator_id \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_creator_id\}

###### description \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_description\}

###### icon_url \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_icon_url\}

###### id \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_id\}

###### is_authenticated \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_is_authenticated\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### locale \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_locale\}

##### ConnectorLocale \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_locale_connectorlocale\}

###### description \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_locale_connectorlocale_description\}

###### name \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_locale_connectorlocale_name\}

###### usage_sentence \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_locale_connectorlocale_usage_sentence\}

###### mistral \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_mistral\}

_Default Value:_ `false`

###### modified_at \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_modified_at\}

###### name \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_name\}

###### owner_id \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_owner_id\}

###### owner_type \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_owner_type\}

###### private_tool_execution \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_private_tool_execution\}

###### protocol \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_protocol\}

###### server \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### server_card \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card\}

##### MCPServerCard \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard\}

###### $schema \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_$schema\}

URL to the JSON schema definition

###### AdditionalProperties \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### _meta \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard__meta\}

Typed _meta for MCP server cards.

Only the 'turbine' field is typed. Other fields are allowed via extra="allow".

##### MCPServerCardMeta \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta\}

Typed _meta for MCP server cards.

Only the 'turbine' field is typed. Other fields are allowed via extra="allow".

###### AdditionalProperties \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### ai.mistral/turbine \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine\}

##### TurbineMeta \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### locale \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale\}

##### ServerLocale \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale\}

###### description \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_description\}

###### done_description \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_done_description\}

###### name \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_name\}

###### usage_sentence \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_usage_sentence\}

###### working_description \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_working_description\}

###### system_prompt_name \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_system_prompt_name\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### capabilities \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_capabilities\}

Capabilities that a server may support. Not a closed set.

##### ServerCapabilities \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities\}

Capabilities that a server may support. Not a closed set.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### completions \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_completions\}

Capability for completions operations.

##### CompletionsCapability \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_completions_completionscapability\}

Capability for completions operations.

###### experimental \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_experimental\}

###### extensions \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_extensions\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### logging \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_logging\}

Capability for logging operations.

##### LoggingCapability \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_logging_loggingcapability\}

Capability for logging operations.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompts \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_prompts\}

Capability for prompts operations.

##### PromptsCapability \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_prompts_promptscapability\}

Capability for prompts operations.

###### listChanged \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_prompts_promptscapability_listchanged\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### resources \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_resources\}

Capability for resources operations.

##### ResourcesCapability \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_resources_resourcescapability\}

Capability for resources operations.

###### listChanged \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_resources_resourcescapability_listchanged\}

###### subscribe \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_resources_resourcescapability_subscribe\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tasks \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks\}

Capability for server tasks operations (2025-11-25 only).

##### ServerTasksCapability \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability\}

Capability for server tasks operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### cancel \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_cancel\}

Capability for tasks cancel operations (2025-11-25 only).

##### TasksCancelCapability \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_cancel_taskscancelcapability\}

Capability for tasks cancel operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### list \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_list\}

Capability for tasks listing operations (2025-11-25 only).

##### TasksListCapability \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_list_taskslistcapability\}

Capability for tasks listing operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### requests \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests\}

Specifies which request types the server can augment with tasks (2025-11-25 only).

##### ServerTasksRequestsCapability \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability\}

Specifies which request types the server can augment with tasks (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tools \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability_tools\}

Capability for task-augmented tool operations (2025-11-25 only).

##### TasksToolsCapability \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability_tools_taskstoolscapability\}

Capability for task-augmented tool operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### call \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability_tools_taskstoolscapability_call\}

Capability for task-augmented tools/call requests (2025-11-25 only).

##### TasksCallCapability \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability_tools_taskstoolscapability_call_taskscallcapability\}

Capability for task-augmented tools/call requests (2025-11-25 only).

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tools\}

Capability for tools operations.

##### ToolsCapability \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tools_toolscapability\}

Capability for tools operations.

###### listChanged \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tools_toolscapability_listchanged\}

###### description \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_description\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### icons \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_icons\}

##### MCPServerIcon \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_icons_mcpservericon_sizes\}

###### src \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_icons_mcpservericon_src\}

###### theme \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_icons_mcpservericon_theme\}

###### name \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_name\}

Server identifier in reverse-DNS format with exactly one /

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### prompts \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_prompts\}

##### MCPPrompt \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_prompts_mcpprompt\}

###### AdditionalProperties \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_additionalproperties\}

###### _meta \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_prompts_mcpprompt__meta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### arguments \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments\}

##### PromptArgument \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument\}

Describes an argument that a prompt can accept.

###### description \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument_description\}

###### name \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument_name\}

###### required \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument_required\}

###### title \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument_title\}

###### description \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_description\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### icons \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_icons\}

##### MCPServerIcon \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon_sizes\}

###### src \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon_src\}

###### theme \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon_theme\}

###### name \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_name\}

###### title \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_title\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### remotes \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_remotes\}

##### MCPServerRemote \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote\}

Remote transport endpoint (SEP-2127).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### authentication \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_authentication\}

Authentication requirements for a remote transport (SEP-2127).

##### MCPServerAuthenticationRequirement \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_authentication_mcpserverauthenticationrequirement\}

Authentication requirements for a remote transport (SEP-2127).

###### required \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_authentication_mcpserverauthenticationrequirement_required\}

Whether authentication is mandatory

###### schemes \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_authentication_mcpserverauthenticationrequirement_schemes\}

Supported schemes (e.g. ['bearer', 'oauth2'])

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers\}

##### MCPServerRemoteHeader \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader\}

Header definition for a remote transport (SEP-2127).

###### choices \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_choices\}

###### default \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_default\}

###### description \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_description\}

Human-readable description of the header

###### isRequired \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_isrequired\}

###### isSecret \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_issecret\}

###### name \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_name\}

Header name

###### supportedProtocolVersions \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_supportedprotocolversions\}

###### type \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_type\}

Transport type

###### url \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_url\}

Transport endpoint URL

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### repository \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_repository\}

Source repository information (SEP-2127).

##### MCPServerRepository \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_repository_mcpserverrepository\}

Source repository information (SEP-2127).

###### source \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_repository_mcpserverrepository_source\}

Source identifier (e.g. 'github')

###### subfolder \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_repository_mcpserverrepository_subfolder\}

###### url \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_repository_mcpserverrepository_url\}

Repository URL

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### requires \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires\}

Capabilities a client may support.

Not a closed set: any client can define additional capabilities. Sent once in
`initialize` through 2025-11-25; per-request in `_meta` on 2026-07-28.

##### ClientCapabilities \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities\}

Capabilities a client may support.

Not a closed set: any client can define additional capabilities. Sent once in
`initialize` through 2025-11-25; per-request in `_meta` on 2026-07-28.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### elicitation \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation\}

Capability for elicitation operations.

Clients must support at least one mode (form or url).

##### ElicitationCapability \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability\}

Capability for elicitation operations.

Clients must support at least one mode (form or url).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### form \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability_form\}

Capability for form mode elicitation.

##### FormElicitationCapability \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability_form_formelicitationcapability\}

Capability for form mode elicitation.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### url \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability_url\}

Capability for URL mode elicitation (2025-11-25+).

##### UrlElicitationCapability \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability_url_urlelicitationcapability\}

Capability for URL mode elicitation (2025-11-25+).

###### experimental \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_experimental\}

###### extensions \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_extensions\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### roots \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_roots\}

Capability for root operations.

Deprecated in protocol 2026-07-28 (SEP-2577) but still carried there as an
empty object (`list_changed` exists only through 2025-11-25).

##### RootsCapability \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_roots_rootscapability\}

Capability for root operations.

Deprecated in protocol 2026-07-28 (SEP-2577) but still carried there as an
empty object (`list_changed` exists only through 2025-11-25).

###### listChanged \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_roots_rootscapability_listchanged\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### sampling \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling\}

Sampling capability structure. Deprecated in 2026-07-28 (SEP-2577); shape unchanged.

##### SamplingCapability \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability\}

Sampling capability structure. Deprecated in 2026-07-28 (SEP-2577); shape unchanged.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### context \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability_context\}

Capability for context inclusion during sampling.

Indicates support for non-'none' values in the includeContext parameter.
SOFT-DEPRECATED: New implementations should use tools parameter instead.

##### SamplingContextCapability \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability_context_samplingcontextcapability\}

Capability for context inclusion during sampling.

Indicates support for non-'none' values in the includeContext parameter.
SOFT-DEPRECATED: New implementations should use tools parameter instead.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tools \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability_tools\}

Capability indicating support for tool calling during sampling.

When present in ClientCapabilities.sampling, indicates that the client
supports the tools and toolChoice parameters in sampling requests.

##### SamplingToolsCapability \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability_tools_samplingtoolscapability\}

Capability indicating support for tool calling during sampling.

When present in ClientCapabilities.sampling, indicates that the client
supports the tools and toolChoice parameters in sampling requests.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tasks \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks\}

Capability for client tasks operations (2025-11-25 only).

##### ClientTasksCapability \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability\}

Capability for client tasks operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### cancel \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_cancel\}

Capability for tasks cancel operations (2025-11-25 only).

##### TasksCancelCapability \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_cancel_taskscancelcapability\}

Capability for tasks cancel operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### list \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_list\}

Capability for tasks listing operations (2025-11-25 only).

##### TasksListCapability \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_list_taskslistcapability\}

Capability for tasks listing operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### requests \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests\}

Specifies which request types the client can augment with tasks (2025-11-25 only).

##### ClientTasksRequestsCapability \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability\}

Specifies which request types the client can augment with tasks (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### elicitation \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_elicitation\}

Capability for task-augmented elicitation operations (2025-11-25 only).

##### TasksElicitationCapability \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_elicitation_taskselicitationcapability\}

Capability for task-augmented elicitation operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### create \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_elicitation_taskselicitationcapability_create\}

Capability for task-augmented elicitation/create requests (2025-11-25 only).

##### TasksCreateElicitationCapability \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_elicitation_taskselicitationcapability_create_taskscreateelicitationcapability\}

Capability for task-augmented elicitation/create requests (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### sampling \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_sampling\}

Capability for task-augmented sampling operations (2025-11-25 only).

##### TasksSamplingCapability \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_sampling_taskssamplingcapability\}

Capability for task-augmented sampling operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### createMessage \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_sampling_taskssamplingcapability_createmessage\}

Capability for task-augmented sampling/createMessage requests (2025-11-25 only).

##### TasksCreateMessageCapability \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_sampling_taskssamplingcapability_createmessage_taskscreatemessagecapability\}

Capability for task-augmented sampling/createMessage requests (2025-11-25 only).

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### resources \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_resources\}

##### MCPResource \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_resources_mcpresource\}

###### AdditionalProperties \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_resources_mcpresource_additionalproperties\}

###### _meta \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_resources_mcpresource__meta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### annotations \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_resources_mcpresource_annotations\}

Optional annotations the client can use to inform how objects are used or displayed.

##### Annotations \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_resources_mcpresource_annotations_annotations\}

Optional annotations the client can use to inform how objects are used or displayed.

###### audience \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_resources_mcpresource_annotations_annotations_audience\}

###### lastModified \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_resources_mcpresource_annotations_annotations_lastmodified\}

###### priority \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_resources_mcpresource_annotations_annotations_priority\}

###### description \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_resources_mcpresource_description\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### icons \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_resources_mcpresource_icons\}

##### MCPServerIcon \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon_sizes\}

###### src \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon_src\}

###### theme \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon_theme\}

###### mimeType \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_resources_mcpresource_mimetype\}

###### name \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_resources_mcpresource_name\}

###### size \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_resources_mcpresource_size\}

###### title \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_resources_mcpresource_title\}

###### uri \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_resources_mcpresource_uri\}

###### title \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_title\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools\}

##### MCPServerCardTool \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool\}

###### AdditionalProperties \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### _meta \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta\}

Typed _meta for MCP tools.

Only the 'ui' field is typed. Other fields are allowed via extra="allow".

##### MCPToolMeta \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta\}

Typed _meta for MCP tools.

Only the 'ui' field is typed. Other fields are allowed via extra="allow".

###### AdditionalProperties \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### ai.mistral/turbine \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine\}

##### TurbineToolMeta \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### locale \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale\}

##### TurbineToolLocale \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale\}

###### description \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_description\}

###### done_description \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_done_description\}

###### name \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_name\}

###### usage_sentence \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_usage_sentence\}

###### working_description \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_working_description\}

###### private_execution \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_private_execution\}

###### timeout \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_timeout\}

###### tool_type \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_tool_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### ui \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui\}

UI metadata for tools that reference UI resources.

##### MCPUIToolMeta \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui_mcpuitoolmeta\}

UI metadata for tools that reference UI resources.

###### AdditionalProperties \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui_mcpuitoolmeta_additionalproperties\}

###### resourceUri \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui_mcpuitoolmeta_resourceuri\}

###### visibility \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui_mcpuitoolmeta_visibility\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### annotations \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations\}

Additional properties describing a Tool to clients.

NOTE: all properties in ToolAnnotations are **hints**.
They are not guaranteed to provide a faithful description of
tool behavior (including descriptive properties like `title`).

Clients should never make tool use decisions based on ToolAnnotations
received from untrusted servers.

##### ToolAnnotations \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations\}

Additional properties describing a Tool to clients.

NOTE: all properties in ToolAnnotations are **hints**.
They are not guaranteed to provide a faithful description of
tool behavior (including descriptive properties like `title`).

Clients should never make tool use decisions based on ToolAnnotations
received from untrusted servers.

###### destructiveHint \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_destructivehint\}

###### idempotentHint \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_idempotenthint\}

###### openWorldHint \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_openworldhint\}

###### readOnlyHint \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_readonlyhint\}

###### title \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_title\}

###### description \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_description\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### execution \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_execution\}

Execution-related properties for a tool (2025-11-25 only).

##### ToolExecution \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_execution_toolexecution\}

Execution-related properties for a tool (2025-11-25 only).

###### taskSupport \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_execution_toolexecution_tasksupport\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### icons \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons\}

##### MCPServerIcon \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon_sizes\}

###### src \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon_src\}

###### theme \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon_theme\}

###### inputSchema \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_inputschema\}

###### name \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_name\}

###### outputSchema \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_outputschema\}

###### title \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_title\}

###### version \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_version\}

Server version (semantic versioning preferred)

###### websiteUrl \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_server_card_mcpservercard_websiteurl\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### supported_auth_methods \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods\}

##### PublicAuthenticationMethod \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod\}

Public view of an authentication method, without secrets.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### global_headers \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_global_headers\}

##### GlobalHeaderValue \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_global_headers_globalheadervalue\}

Value of a connector-wide header. ``value`` is plaintext in memory so create
round-trips and encryption-at-rest keep the real value; secrets are redacted only
on JSON serialization (API responses).

###### is_secret \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_global_headers_globalheadervalue_is_secret\}

_Default Value:_ `true`

###### value \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_global_headers_globalheadervalue_value\}

###### grant_type \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_grant_type\}

###### has_default_credentials \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_has_default_credentials\}

Deprecated: we removed the concept of connector level default credentials. Always false.

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_headers\}

##### ConnectorAuthenticationHeader \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_headers_connectorauthenticationheader\}

###### is_required \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_headers_connectorauthenticationheader_is_required\}

_Default Value:_ `true`

###### is_secret \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_headers_connectorauthenticationheader_is_secret\}

_Default Value:_ `true`

###### name \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_headers_connectorauthenticationheader_name\}

###### method_type \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_method_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### oauth2_server_metadata \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

##### ExtendedOAuthServerMetadata \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

###### authorization_endpoint \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_endpoint\}

###### authorization_grant_profiles_supported \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_grant_profiles_supported\}

###### authorization_response_iss_parameter_supported \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_response_iss_parameter_supported\}

###### client_id_metadata_document_supported \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_client_id_metadata_document_supported\}

###### code_challenge_methods_supported \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_code_challenge_methods_supported\}

###### grant_types_supported \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_grant_types_supported\}

###### introspection_endpoint \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint\}

###### introspection_endpoint_auth_methods_supported \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_methods_supported\}

###### introspection_endpoint_auth_signing_alg_values_supported \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_signing_alg_values_supported\}

###### issuer \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_issuer\}

###### op_policy_uri \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_op_policy_uri\}

###### op_tos_uri \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_op_tos_uri\}

###### registration_endpoint \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_registration_endpoint\}

###### response_modes_supported \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_response_modes_supported\}

###### response_types_supported \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_response_types_supported\}

###### revocation_endpoint \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint\}

###### revocation_endpoint_auth_methods_supported \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_methods_supported\}

###### revocation_endpoint_auth_signing_alg_values_supported \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_signing_alg_values_supported\}

###### scopes_supported \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_scopes_supported\}

###### service_documentation \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_service_documentation\}

###### token_endpoint \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint\}

###### token_endpoint_auth_methods_supported \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_methods_supported\}

###### token_endpoint_auth_signing_alg_values_supported \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_signing_alg_values_supported\}

###### ui_locales_supported \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_ui_locales_supported\}

###### x_resource_url \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_x_resource_url\}

###### x_scope \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_x_scope\}

###### x_source \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_x_source\}

How a connector's OAuth server metadata was obtained.

###### token_endpoint_auth_method \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supported_auth_methods_publicauthenticationmethod_token_endpoint_auth_method\}

###### supports_mcp \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_supports_mcp\}

Whether this connector exposes an MCP-compatible tool interface.

###### system_prompt \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_system_prompt\}

###### title \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_title\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_tools\}

##### ConnectorTool \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_tools_connectortool\}

###### active \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_tools_connectortool_active\}

###### created_at \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_tools_connectortool_created_at\}

###### description \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_tools_connectortool_description\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### execution_config \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_tools_connectortool_execution_config\}

Not typed since mcp config can changed / not stable
we allow all extra fields and this is a dict
TODO: once mcp is stable, we need to type this

##### ExecutionConfig \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_tools_connectortool_execution_config_executionconfig\}

Not typed since mcp config can changed / not stable
we allow all extra fields and this is a dict
TODO: once mcp is stable, we need to type this

###### AdditionalProperties \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_tools_connectortool_execution_config_executionconfig_additionalproperties\}

###### type \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_tools_connectortool_execution_config_executionconfig_type\}

###### id \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_tools_connectortool_id\}

###### jsonschema \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_tools_connectortool_jsonschema\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### locale \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_tools_connectortool_locale\}

##### ConnectorToolLocale \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_tools_connectortool_locale_connectortoollocale\}

###### description \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_tools_connectortool_locale_connectortoollocale_description\}

###### name \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_tools_connectortool_locale_connectortoollocale_name\}

###### usage_sentence \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_tools_connectortool_locale_connectortoollocale_usage_sentence\}

###### modified_at \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_tools_connectortool_modified_at\}

###### name \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_tools_connectortool_name\}

###### system_prompt \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_tools_connectortool_system_prompt\}

###### visibility \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_tools_connectortool_visibility\}

###### visibility \{#operation-connector_list_v1_responses_200_application-json_items_mcpconnector_visibility\}

##### HTTPConnector \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector\}

###### blocked_by \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_blocked_by\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### connection_credentials \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_credentials\}

##### AuthenticationConfiguration \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_credentials_authenticationconfiguration\}

###### authentication_type \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_credentials_authenticationconfiguration_authentication_type\}

###### creator_id \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_credentials_authenticationconfiguration_creator_id\}

###### is_default \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_credentials_authenticationconfiguration_is_default\}

_Default Value:_ `false`

###### name \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_credentials_authenticationconfiguration_name\}

###### scope \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_credentials_authenticationconfiguration_scope\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### status \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_credentials_authenticationconfiguration_status\}

##### CredentialsStatus \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus\}

###### error_http_code \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus_error_http_code\}

HTTP status codes and reason phrases

Status codes from the following RFCs are all observed:

* RFC 7231: Hypertext Transfer Protocol (HTTP/1.1), obsoletes 2616
* RFC 6585: Additional HTTP Status Codes
* RFC 3229: Delta encoding in HTTP
* RFC 4918: HTTP Extensions for WebDAV, obsoletes 2518
* RFC 5842: Binding Extensions to WebDAV
* RFC 7238: Permanent Redirect
* RFC 2295: Transparent Content Negotiation in HTTP
* RFC 2774: An HTTP Extension Framework
* RFC 7725: An HTTP Status Code to Report Legal Obstacles
* RFC 7540: Hypertext Transfer Protocol Version 2 (HTTP/2)
* RFC 2324: Hyper Text Coffee Pot Control Protocol (HTCPCP/1.0)
* RFC 8297: An HTTP Status Code for Indicating Hints
* RFC 8470: Using Early Data in HTTP

###### error_message \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus_error_message\}

###### last_checked_at \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus_last_checked_at\}

###### status_type \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus_status_type\}

###### title \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_credentials_authenticationconfiguration_title\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### connection_preferences \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_preferences\}

##### ConnectionPreference \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_preferences_connectionpreference\}

###### consumer_type \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_preferences_connectionpreference_consumer_type\}

###### http_proxy_enabled \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_preferences_connectionpreference_http_proxy_enabled\}

Whether raw HTTP calls through this connector are allowed at this level. Only applies to HTTP connectors: null when the level has no opinion, always the case for other connectors. False at any level switches them off for this level and the ones below.

###### is_default \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_preferences_connectionpreference_is_default\}

Deprecated: always `true`.

###### name \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_preferences_connectionpreference_name\}

Deprecated: always `default`, a connection holds a single preference.

_Default Value:_ `"default"`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_preferences_connectionpreference_tool_configuration\}

##### ToolExecutionConfiguration \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration\}

###### exclude \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_exclude\}

###### include \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_include\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### requires_confirmation \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation\}

##### LogicalExpression \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### expressions \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression_expressions\}

##### ToolProperties \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression_expressions_toolproperties\}

###### read_only \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression_expressions_toolproperties_read_only\}

###### type \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression_type\}

##### ToolProperties \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_toolproperties\}

###### read_only \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_toolproperties_read_only\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### skip_confirmation \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation\}

##### LogicalExpression \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### expressions \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression_expressions\}

##### ToolProperties \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression_expressions_toolproperties\}

###### read_only \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression_expressions_toolproperties_read_only\}

###### type \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression_type\}

##### ToolProperties \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_toolproperties\}

###### read_only \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_toolproperties_read_only\}

###### created_at \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_created_at\}

###### creator_id \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_creator_id\}

###### description \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_description\}

###### icon_url \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_icon_url\}

###### id \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_id\}

###### is_authenticated \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_is_authenticated\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### locale \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_locale\}

##### ConnectorLocale \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_locale_connectorlocale\}

###### description \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_locale_connectorlocale_description\}

###### name \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_locale_connectorlocale_name\}

###### usage_sentence \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_locale_connectorlocale_usage_sentence\}

###### mistral \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_mistral\}

_Default Value:_ `false`

###### modified_at \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_modified_at\}

###### name \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_name\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### openapi_spec \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_openapi_spec\}

The OpenAPI spec the connector tools are converted from. Null when it has none.

##### ConnectorOpenApiSpec \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_openapi_spec_connectoropenapispec\}

The OpenAPI spec the connector tools are converted from. Null when it has none.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### source \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_openapi_spec_connectoropenapispec_source\}

Where the spec came from. Null when unknown, e.g. a file uploaded without a name, or hidden, e.g. on Mistral connectors.

##### OpenApiUrlSource \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_openapi_spec_connectoropenapispec_source_openapiurlsource\}

###### type \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_openapi_spec_connectoropenapispec_source_openapiurlsource_type\}

_Default Value:_ `"url"`

###### url \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_openapi_spec_connectoropenapispec_source_openapiurlsource_url\}

The URL the spec was downloaded from, without its userinfo, query string and fragment.

##### OpenApiFileSource \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_openapi_spec_connectoropenapispec_source_openapifilesource\}

###### filename \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_openapi_spec_connectoropenapispec_source_openapifilesource_filename\}

The name of the uploaded file.

###### type \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_openapi_spec_connectoropenapispec_source_openapifilesource_type\}

_Default Value:_ `"file"`

###### owner_id \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_owner_id\}

###### owner_type \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_owner_type\}

###### private_tool_execution \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_private_tool_execution\}

###### protocol \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_protocol\}

###### server \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### server_card \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card\}

##### MCPServerCard \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard\}

###### $schema \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_$schema\}

URL to the JSON schema definition

###### AdditionalProperties \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### _meta \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard__meta\}

Typed _meta for MCP server cards.

Only the 'turbine' field is typed. Other fields are allowed via extra="allow".

##### MCPServerCardMeta \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta\}

Typed _meta for MCP server cards.

Only the 'turbine' field is typed. Other fields are allowed via extra="allow".

###### AdditionalProperties \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### ai.mistral/turbine \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine\}

##### TurbineMeta \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### locale \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale\}

##### ServerLocale \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale\}

###### description \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_description\}

###### done_description \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_done_description\}

###### name \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_name\}

###### usage_sentence \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_usage_sentence\}

###### working_description \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_working_description\}

###### system_prompt_name \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_system_prompt_name\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### capabilities \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_capabilities\}

Capabilities that a server may support. Not a closed set.

##### ServerCapabilities \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_capabilities_servercapabilities\}

Capabilities that a server may support. Not a closed set.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### completions \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_completions\}

Capability for completions operations.

##### CompletionsCapability \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_completions_completionscapability\}

Capability for completions operations.

###### experimental \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_experimental\}

###### extensions \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_extensions\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### logging \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_logging\}

Capability for logging operations.

##### LoggingCapability \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_logging_loggingcapability\}

Capability for logging operations.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompts \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_prompts\}

Capability for prompts operations.

##### PromptsCapability \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_prompts_promptscapability\}

Capability for prompts operations.

###### listChanged \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_prompts_promptscapability_listchanged\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### resources \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_resources\}

Capability for resources operations.

##### ResourcesCapability \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_resources_resourcescapability\}

Capability for resources operations.

###### listChanged \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_resources_resourcescapability_listchanged\}

###### subscribe \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_resources_resourcescapability_subscribe\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tasks \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks\}

Capability for server tasks operations (2025-11-25 only).

##### ServerTasksCapability \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability\}

Capability for server tasks operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### cancel \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_cancel\}

Capability for tasks cancel operations (2025-11-25 only).

##### TasksCancelCapability \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_cancel_taskscancelcapability\}

Capability for tasks cancel operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### list \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_list\}

Capability for tasks listing operations (2025-11-25 only).

##### TasksListCapability \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_list_taskslistcapability\}

Capability for tasks listing operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### requests \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests\}

Specifies which request types the server can augment with tasks (2025-11-25 only).

##### ServerTasksRequestsCapability \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability\}

Specifies which request types the server can augment with tasks (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tools \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability_tools\}

Capability for task-augmented tool operations (2025-11-25 only).

##### TasksToolsCapability \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability_tools_taskstoolscapability\}

Capability for task-augmented tool operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### call \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability_tools_taskstoolscapability_call\}

Capability for task-augmented tools/call requests (2025-11-25 only).

##### TasksCallCapability \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability_tools_taskstoolscapability_call_taskscallcapability\}

Capability for task-augmented tools/call requests (2025-11-25 only).

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tools\}

Capability for tools operations.

##### ToolsCapability \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tools_toolscapability\}

Capability for tools operations.

###### listChanged \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tools_toolscapability_listchanged\}

###### description \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_description\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### icons \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_icons\}

##### MCPServerIcon \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_icons_mcpservericon_sizes\}

###### src \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_icons_mcpservericon_src\}

###### theme \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_icons_mcpservericon_theme\}

###### name \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_name\}

Server identifier in reverse-DNS format with exactly one /

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### prompts \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_prompts\}

##### MCPPrompt \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_prompts_mcpprompt\}

###### AdditionalProperties \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_prompts_mcpprompt_additionalproperties\}

###### _meta \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_prompts_mcpprompt__meta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### arguments \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments\}

##### PromptArgument \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument\}

Describes an argument that a prompt can accept.

###### description \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument_description\}

###### name \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument_name\}

###### required \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument_required\}

###### title \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument_title\}

###### description \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_prompts_mcpprompt_description\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### icons \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_prompts_mcpprompt_icons\}

##### MCPServerIcon \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon_sizes\}

###### src \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon_src\}

###### theme \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon_theme\}

###### name \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_prompts_mcpprompt_name\}

###### title \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_prompts_mcpprompt_title\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### remotes \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_remotes\}

##### MCPServerRemote \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_remotes_mcpserverremote\}

Remote transport endpoint (SEP-2127).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### authentication \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_authentication\}

Authentication requirements for a remote transport (SEP-2127).

##### MCPServerAuthenticationRequirement \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_authentication_mcpserverauthenticationrequirement\}

Authentication requirements for a remote transport (SEP-2127).

###### required \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_authentication_mcpserverauthenticationrequirement_required\}

Whether authentication is mandatory

###### schemes \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_authentication_mcpserverauthenticationrequirement_schemes\}

Supported schemes (e.g. ['bearer', 'oauth2'])

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers\}

##### MCPServerRemoteHeader \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader\}

Header definition for a remote transport (SEP-2127).

###### choices \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_choices\}

###### default \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_default\}

###### description \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_description\}

Human-readable description of the header

###### isRequired \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_isrequired\}

###### isSecret \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_issecret\}

###### name \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_name\}

Header name

###### supportedProtocolVersions \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_supportedprotocolversions\}

###### type \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_type\}

Transport type

###### url \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_url\}

Transport endpoint URL

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### repository \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_repository\}

Source repository information (SEP-2127).

##### MCPServerRepository \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_repository_mcpserverrepository\}

Source repository information (SEP-2127).

###### source \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_repository_mcpserverrepository_source\}

Source identifier (e.g. 'github')

###### subfolder \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_repository_mcpserverrepository_subfolder\}

###### url \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_repository_mcpserverrepository_url\}

Repository URL

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### requires \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires\}

Capabilities a client may support.

Not a closed set: any client can define additional capabilities. Sent once in
`initialize` through 2025-11-25; per-request in `_meta` on 2026-07-28.

##### ClientCapabilities \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities\}

Capabilities a client may support.

Not a closed set: any client can define additional capabilities. Sent once in
`initialize` through 2025-11-25; per-request in `_meta` on 2026-07-28.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### elicitation \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation\}

Capability for elicitation operations.

Clients must support at least one mode (form or url).

##### ElicitationCapability \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability\}

Capability for elicitation operations.

Clients must support at least one mode (form or url).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### form \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability_form\}

Capability for form mode elicitation.

##### FormElicitationCapability \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability_form_formelicitationcapability\}

Capability for form mode elicitation.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### url \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability_url\}

Capability for URL mode elicitation (2025-11-25+).

##### UrlElicitationCapability \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability_url_urlelicitationcapability\}

Capability for URL mode elicitation (2025-11-25+).

###### experimental \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities_experimental\}

###### extensions \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities_extensions\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### roots \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities_roots\}

Capability for root operations.

Deprecated in protocol 2026-07-28 (SEP-2577) but still carried there as an
empty object (`list_changed` exists only through 2025-11-25).

##### RootsCapability \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities_roots_rootscapability\}

Capability for root operations.

Deprecated in protocol 2026-07-28 (SEP-2577) but still carried there as an
empty object (`list_changed` exists only through 2025-11-25).

###### listChanged \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities_roots_rootscapability_listchanged\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### sampling \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling\}

Sampling capability structure. Deprecated in 2026-07-28 (SEP-2577); shape unchanged.

##### SamplingCapability \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability\}

Sampling capability structure. Deprecated in 2026-07-28 (SEP-2577); shape unchanged.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### context \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability_context\}

Capability for context inclusion during sampling.

Indicates support for non-'none' values in the includeContext parameter.
SOFT-DEPRECATED: New implementations should use tools parameter instead.

##### SamplingContextCapability \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability_context_samplingcontextcapability\}

Capability for context inclusion during sampling.

Indicates support for non-'none' values in the includeContext parameter.
SOFT-DEPRECATED: New implementations should use tools parameter instead.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tools \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability_tools\}

Capability indicating support for tool calling during sampling.

When present in ClientCapabilities.sampling, indicates that the client
supports the tools and toolChoice parameters in sampling requests.

##### SamplingToolsCapability \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability_tools_samplingtoolscapability\}

Capability indicating support for tool calling during sampling.

When present in ClientCapabilities.sampling, indicates that the client
supports the tools and toolChoice parameters in sampling requests.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tasks \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks\}

Capability for client tasks operations (2025-11-25 only).

##### ClientTasksCapability \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability\}

Capability for client tasks operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### cancel \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_cancel\}

Capability for tasks cancel operations (2025-11-25 only).

##### TasksCancelCapability \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_cancel_taskscancelcapability\}

Capability for tasks cancel operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### list \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_list\}

Capability for tasks listing operations (2025-11-25 only).

##### TasksListCapability \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_list_taskslistcapability\}

Capability for tasks listing operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### requests \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests\}

Specifies which request types the client can augment with tasks (2025-11-25 only).

##### ClientTasksRequestsCapability \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability\}

Specifies which request types the client can augment with tasks (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### elicitation \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_elicitation\}

Capability for task-augmented elicitation operations (2025-11-25 only).

##### TasksElicitationCapability \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_elicitation_taskselicitationcapability\}

Capability for task-augmented elicitation operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### create \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_elicitation_taskselicitationcapability_create\}

Capability for task-augmented elicitation/create requests (2025-11-25 only).

##### TasksCreateElicitationCapability \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_elicitation_taskselicitationcapability_create_taskscreateelicitationcapability\}

Capability for task-augmented elicitation/create requests (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### sampling \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_sampling\}

Capability for task-augmented sampling operations (2025-11-25 only).

##### TasksSamplingCapability \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_sampling_taskssamplingcapability\}

Capability for task-augmented sampling operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### createMessage \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_sampling_taskssamplingcapability_createmessage\}

Capability for task-augmented sampling/createMessage requests (2025-11-25 only).

##### TasksCreateMessageCapability \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_sampling_taskssamplingcapability_createmessage_taskscreatemessagecapability\}

Capability for task-augmented sampling/createMessage requests (2025-11-25 only).

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### resources \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_resources\}

##### MCPResource \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_resources_mcpresource\}

###### AdditionalProperties \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_resources_mcpresource_additionalproperties\}

###### _meta \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_resources_mcpresource__meta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### annotations \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_resources_mcpresource_annotations\}

Optional annotations the client can use to inform how objects are used or displayed.

##### Annotations \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_resources_mcpresource_annotations_annotations\}

Optional annotations the client can use to inform how objects are used or displayed.

###### audience \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_resources_mcpresource_annotations_annotations_audience\}

###### lastModified \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_resources_mcpresource_annotations_annotations_lastmodified\}

###### priority \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_resources_mcpresource_annotations_annotations_priority\}

###### description \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_resources_mcpresource_description\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### icons \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_resources_mcpresource_icons\}

##### MCPServerIcon \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon_sizes\}

###### src \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon_src\}

###### theme \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon_theme\}

###### mimeType \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_resources_mcpresource_mimetype\}

###### name \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_resources_mcpresource_name\}

###### size \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_resources_mcpresource_size\}

###### title \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_resources_mcpresource_title\}

###### uri \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_resources_mcpresource_uri\}

###### title \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_title\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools\}

##### MCPServerCardTool \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool\}

###### AdditionalProperties \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### _meta \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta\}

Typed _meta for MCP tools.

Only the 'ui' field is typed. Other fields are allowed via extra="allow".

##### MCPToolMeta \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta\}

Typed _meta for MCP tools.

Only the 'ui' field is typed. Other fields are allowed via extra="allow".

###### AdditionalProperties \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### ai.mistral/turbine \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine\}

##### TurbineToolMeta \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### locale \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale\}

##### TurbineToolLocale \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale\}

###### description \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_description\}

###### done_description \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_done_description\}

###### name \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_name\}

###### usage_sentence \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_usage_sentence\}

###### working_description \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_working_description\}

###### private_execution \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_private_execution\}

###### timeout \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_timeout\}

###### tool_type \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_tool_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### ui \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui\}

UI metadata for tools that reference UI resources.

##### MCPUIToolMeta \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui_mcpuitoolmeta\}

UI metadata for tools that reference UI resources.

###### AdditionalProperties \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui_mcpuitoolmeta_additionalproperties\}

###### resourceUri \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui_mcpuitoolmeta_resourceuri\}

###### visibility \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui_mcpuitoolmeta_visibility\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### annotations \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations\}

Additional properties describing a Tool to clients.

NOTE: all properties in ToolAnnotations are **hints**.
They are not guaranteed to provide a faithful description of
tool behavior (including descriptive properties like `title`).

Clients should never make tool use decisions based on ToolAnnotations
received from untrusted servers.

##### ToolAnnotations \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations\}

Additional properties describing a Tool to clients.

NOTE: all properties in ToolAnnotations are **hints**.
They are not guaranteed to provide a faithful description of
tool behavior (including descriptive properties like `title`).

Clients should never make tool use decisions based on ToolAnnotations
received from untrusted servers.

###### destructiveHint \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_destructivehint\}

###### idempotentHint \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_idempotenthint\}

###### openWorldHint \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_openworldhint\}

###### readOnlyHint \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_readonlyhint\}

###### title \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_title\}

###### description \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_description\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### execution \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_execution\}

Execution-related properties for a tool (2025-11-25 only).

##### ToolExecution \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_execution_toolexecution\}

Execution-related properties for a tool (2025-11-25 only).

###### taskSupport \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_execution_toolexecution_tasksupport\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### icons \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons\}

##### MCPServerIcon \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon_sizes\}

###### src \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon_src\}

###### theme \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon_theme\}

###### inputSchema \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_inputschema\}

###### name \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_name\}

###### outputSchema \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_outputschema\}

###### title \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_title\}

###### version \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_version\}

Server version (semantic versioning preferred)

###### websiteUrl \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_server_card_mcpservercard_websiteurl\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### supported_auth_methods \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods\}

##### PublicAuthenticationMethod \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod\}

Public view of an authentication method, without secrets.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### global_headers \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_global_headers\}

##### GlobalHeaderValue \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_global_headers_globalheadervalue\}

Value of a connector-wide header. ``value`` is plaintext in memory so create
round-trips and encryption-at-rest keep the real value; secrets are redacted only
on JSON serialization (API responses).

###### is_secret \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_global_headers_globalheadervalue_is_secret\}

_Default Value:_ `true`

###### value \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_global_headers_globalheadervalue_value\}

###### grant_type \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_grant_type\}

###### has_default_credentials \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_has_default_credentials\}

Deprecated: we removed the concept of connector level default credentials. Always false.

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_headers\}

##### ConnectorAuthenticationHeader \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_headers_connectorauthenticationheader\}

###### is_required \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_headers_connectorauthenticationheader_is_required\}

_Default Value:_ `true`

###### is_secret \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_headers_connectorauthenticationheader_is_secret\}

_Default Value:_ `true`

###### name \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_headers_connectorauthenticationheader_name\}

###### method_type \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_method_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### oauth2_server_metadata \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

##### ExtendedOAuthServerMetadata \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

###### authorization_endpoint \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_endpoint\}

###### authorization_grant_profiles_supported \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_grant_profiles_supported\}

###### authorization_response_iss_parameter_supported \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_response_iss_parameter_supported\}

###### client_id_metadata_document_supported \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_client_id_metadata_document_supported\}

###### code_challenge_methods_supported \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_code_challenge_methods_supported\}

###### grant_types_supported \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_grant_types_supported\}

###### introspection_endpoint \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint\}

###### introspection_endpoint_auth_methods_supported \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_methods_supported\}

###### introspection_endpoint_auth_signing_alg_values_supported \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_signing_alg_values_supported\}

###### issuer \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_issuer\}

###### op_policy_uri \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_op_policy_uri\}

###### op_tos_uri \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_op_tos_uri\}

###### registration_endpoint \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_registration_endpoint\}

###### response_modes_supported \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_response_modes_supported\}

###### response_types_supported \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_response_types_supported\}

###### revocation_endpoint \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint\}

###### revocation_endpoint_auth_methods_supported \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_methods_supported\}

###### revocation_endpoint_auth_signing_alg_values_supported \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_signing_alg_values_supported\}

###### scopes_supported \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_scopes_supported\}

###### service_documentation \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_service_documentation\}

###### token_endpoint \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint\}

###### token_endpoint_auth_methods_supported \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_methods_supported\}

###### token_endpoint_auth_signing_alg_values_supported \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_signing_alg_values_supported\}

###### ui_locales_supported \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_ui_locales_supported\}

###### x_resource_url \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_x_resource_url\}

###### x_scope \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_x_scope\}

###### x_source \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_x_source\}

How a connector's OAuth server metadata was obtained.

###### token_endpoint_auth_method \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supported_auth_methods_publicauthenticationmethod_token_endpoint_auth_method\}

###### supports_mcp \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_supports_mcp\}

Whether this connector exposes an MCP-compatible tool interface.

###### system_prompt \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_system_prompt\}

###### title \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_title\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_tools\}

##### ConnectorTool \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_tools_connectortool\}

###### active \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_tools_connectortool_active\}

###### created_at \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_tools_connectortool_created_at\}

###### description \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_tools_connectortool_description\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### execution_config \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_tools_connectortool_execution_config\}

Not typed since mcp config can changed / not stable
we allow all extra fields and this is a dict
TODO: once mcp is stable, we need to type this

##### ExecutionConfig \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_tools_connectortool_execution_config_executionconfig\}

Not typed since mcp config can changed / not stable
we allow all extra fields and this is a dict
TODO: once mcp is stable, we need to type this

###### AdditionalProperties \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_tools_connectortool_execution_config_executionconfig_additionalproperties\}

###### type \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_tools_connectortool_execution_config_executionconfig_type\}

###### id \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_tools_connectortool_id\}

###### jsonschema \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_tools_connectortool_jsonschema\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### locale \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_tools_connectortool_locale\}

##### ConnectorToolLocale \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_tools_connectortool_locale_connectortoollocale\}

###### description \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_tools_connectortool_locale_connectortoollocale_description\}

###### name \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_tools_connectortool_locale_connectortoollocale_name\}

###### usage_sentence \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_tools_connectortool_locale_connectortoollocale_usage_sentence\}

###### modified_at \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_tools_connectortool_modified_at\}

###### name \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_tools_connectortool_name\}

###### system_prompt \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_tools_connectortool_system_prompt\}

###### visibility \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_tools_connectortool_visibility\}

###### visibility \{#operation-connector_list_v1_responses_200_application-json_items_httpconnector_visibility\}

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### pagination \{#operation-connector_list_v1_responses_200_application-json_pagination\}

##### PaginationResponse \{#operation-connector_list_v1_responses_200_application-json_pagination_paginationresponse\}

###### next_cursor \{#operation-connector_list_v1_responses_200_application-json_pagination_paginationresponse_next_cursor\}

###### page_size \{#operation-connector_list_v1_responses_200_application-json_pagination_paginationresponse_page_size\}

### <b>POST</b> /v1/connectors \{#operation-connector_create_v1\}

_Create a new connector._

Create a new MCP or HTTP connector. You can customize its visibility, URL, and auth type.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.connectors.create({
    name: "<value>",
    description: "unibody usually despite slushy wherever reward stingy from",
    server: "https://royal-majority.net/",
    protocol: "mcp",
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

    res = mistral.beta.connectors.create(request={
        "name": "<value>",
        "description": "unibody usually despite slushy wherever reward stingy from",
        "server": "https://royal-majority.net/",
        "protocol": "mcp",
    })

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/connectors \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "description": "ipsum eiusmod",
  "name": "consequat do",
  "server": "reprehenderit ut dolore"
}'
```

#### Request Example \{#operation-connector_create_v1_request-examples\}

```json
{
  "description": "ipsum eiusmod",
  "name": "consequat do",
  "server": "reprehenderit ut dolore"
}
```

#### Request Body \{#operation-connector_create_v1_request\}

<FrontMatterDisplayType
/>

##### CreateConnectorRequest \{#operation-connector_create_v1_request_createconnectorrequest\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### auth_methods \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods\}

Authentication methods supported by the connector.

##### OAuth2AuthorizationCodeAuthMethod \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### auth_data \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_auth_data\}

##### AuthData \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_auth_data_authdata\}

###### client_id \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_auth_data_authdata_client_id\}

###### client_scopes \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_auth_data_authdata_client_scopes\}

###### client_secret \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_auth_data_authdata_client_secret\}

###### grant_type \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_grant_type\}

_Default Value:_ `"authorization_code"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_headers\}

##### ConnectorAuthenticationHeader \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_headers_connectorauthenticationheader\}

###### is_required \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_headers_connectorauthenticationheader_is_required\}

_Default Value:_ `true`

###### is_secret \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_headers_connectorauthenticationheader_is_secret\}

_Default Value:_ `true`

###### name \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_headers_connectorauthenticationheader_name\}

###### method_type \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_method_type\}

_Default Value:_ `"oauth2"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### oauth2_server_metadata \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

##### ExtendedOAuthServerMetadata \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

###### authorization_endpoint \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_endpoint\}

###### authorization_grant_profiles_supported \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_grant_profiles_supported\}

###### authorization_response_iss_parameter_supported \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_response_iss_parameter_supported\}

###### client_id_metadata_document_supported \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_client_id_metadata_document_supported\}

###### code_challenge_methods_supported \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_code_challenge_methods_supported\}

###### grant_types_supported \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_grant_types_supported\}

###### introspection_endpoint \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint\}

###### introspection_endpoint_auth_methods_supported \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_methods_supported\}

###### introspection_endpoint_auth_signing_alg_values_supported \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_signing_alg_values_supported\}

###### issuer \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_issuer\}

###### op_policy_uri \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_op_policy_uri\}

###### op_tos_uri \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_op_tos_uri\}

###### registration_endpoint \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_registration_endpoint\}

###### response_modes_supported \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_response_modes_supported\}

###### response_types_supported \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_response_types_supported\}

###### revocation_endpoint \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint\}

###### revocation_endpoint_auth_methods_supported \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_methods_supported\}

###### revocation_endpoint_auth_signing_alg_values_supported \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_signing_alg_values_supported\}

###### scopes_supported \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_scopes_supported\}

###### service_documentation \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_service_documentation\}

###### token_endpoint \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint\}

###### token_endpoint_auth_methods_supported \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_methods_supported\}

###### token_endpoint_auth_signing_alg_values_supported \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_signing_alg_values_supported\}

###### ui_locales_supported \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_ui_locales_supported\}

###### x_resource_url \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_x_resource_url\}

###### x_scope \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_x_scope\}

###### x_source \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_x_source\}

How a connector's OAuth server metadata was obtained.

###### token_endpoint_auth_method \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_token_endpoint_auth_method\}

How the client secret is sent to the token endpoint: in the request body (client_secret_post) or in an HTTP Basic header (client_secret_basic). Defaults to client_secret_post.

##### OAuth2ClientCredentialsAuthMethod \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod\}

###### grant_type \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_grant_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_headers\}

##### ConnectorAuthenticationHeader \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_headers_connectorauthenticationheader\}

###### is_required \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_headers_connectorauthenticationheader_is_required\}

_Default Value:_ `true`

###### is_secret \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_headers_connectorauthenticationheader_is_secret\}

_Default Value:_ `true`

###### name \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_headers_connectorauthenticationheader_name\}

###### method_type \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_method_type\}

_Default Value:_ `"oauth2"`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### oauth2_server_metadata \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

##### ExtendedOAuthServerMetadata \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

###### authorization_endpoint \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_endpoint\}

###### authorization_grant_profiles_supported \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_grant_profiles_supported\}

###### authorization_response_iss_parameter_supported \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_response_iss_parameter_supported\}

###### client_id_metadata_document_supported \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_client_id_metadata_document_supported\}

###### code_challenge_methods_supported \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_code_challenge_methods_supported\}

###### grant_types_supported \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_grant_types_supported\}

###### introspection_endpoint \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint\}

###### introspection_endpoint_auth_methods_supported \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_methods_supported\}

###### introspection_endpoint_auth_signing_alg_values_supported \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_signing_alg_values_supported\}

###### issuer \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_issuer\}

###### op_policy_uri \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_op_policy_uri\}

###### op_tos_uri \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_op_tos_uri\}

###### registration_endpoint \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_registration_endpoint\}

###### response_modes_supported \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_response_modes_supported\}

###### response_types_supported \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_response_types_supported\}

###### revocation_endpoint \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint\}

###### revocation_endpoint_auth_methods_supported \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_methods_supported\}

###### revocation_endpoint_auth_signing_alg_values_supported \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_signing_alg_values_supported\}

###### scopes_supported \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_scopes_supported\}

###### service_documentation \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_service_documentation\}

###### token_endpoint \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint\}

###### token_endpoint_auth_methods_supported \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_methods_supported\}

###### token_endpoint_auth_signing_alg_values_supported \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_signing_alg_values_supported\}

###### ui_locales_supported \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_ui_locales_supported\}

###### x_resource_url \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_x_resource_url\}

###### x_scope \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_x_scope\}

###### x_source \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_x_source\}

How a connector's OAuth server metadata was obtained.

###### token_endpoint_auth_method \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_token_endpoint_auth_method\}

##### BearerAuthMethod \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_bearerauthmethod\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_bearerauthmethod_headers\}

##### ConnectorAuthenticationHeader \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_bearerauthmethod_headers_connectorauthenticationheader\}

###### is_required \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_bearerauthmethod_headers_connectorauthenticationheader_is_required\}

_Default Value:_ `true`

###### is_secret \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_bearerauthmethod_headers_connectorauthenticationheader_is_secret\}

_Default Value:_ `true`

###### name \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_bearerauthmethod_headers_connectorauthenticationheader_name\}

###### method_type \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_bearerauthmethod_method_type\}

_Default Value:_ `"bearer"`

##### NoneAuthMethod \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_noneauthmethod\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_noneauthmethod_headers\}

##### ConnectorAuthenticationHeader \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_noneauthmethod_headers_connectorauthenticationheader\}

###### is_required \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_noneauthmethod_headers_connectorauthenticationheader_is_required\}

_Default Value:_ `true`

###### is_secret \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_noneauthmethod_headers_connectorauthenticationheader_is_secret\}

_Default Value:_ `true`

###### name \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_noneauthmethod_headers_connectorauthenticationheader_name\}

###### method_type \{#operation-connector_create_v1_request_createconnectorrequest_auth_methods_noneauthmethod_method_type\}

_Default Value:_ `"none"`

###### description \{#operation-connector_create_v1_request_createconnectorrequest_description\}

The description of the connector.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### global_headers \{#operation-connector_create_v1_request_createconnectorrequest_global_headers\}

##### GlobalHeaderValue \{#operation-connector_create_v1_request_createconnectorrequest_global_headers_globalheadervalue\}

Value of a connector-wide header. ``value`` is plaintext in memory so create
round-trips and encryption-at-rest keep the real value; secrets are redacted only
on JSON serialization (API responses).

###### is_secret \{#operation-connector_create_v1_request_createconnectorrequest_global_headers_globalheadervalue_is_secret\}

_Default Value:_ `true`

###### value \{#operation-connector_create_v1_request_createconnectorrequest_global_headers_globalheadervalue_value\}

###### headers \{#operation-connector_create_v1_request_createconnectorrequest_headers\}

Optional scoped credentials to be sent with connector requests.

###### icon_url \{#operation-connector_create_v1_request_createconnectorrequest_icon_url\}

The optional url of the icon you want to associate to the connector.

###### name \{#operation-connector_create_v1_request_createconnectorrequest_name\}

The name of the connector. Should be 64 char length maximum, alphanumeric, only underscores/dashes.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### oauth2_server_metadata \{#operation-connector_create_v1_request_createconnectorrequest_oauth2_server_metadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

##### ExtendedOAuthServerMetadata \{#operation-connector_create_v1_request_createconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

###### authorization_endpoint \{#operation-connector_create_v1_request_createconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_authorization_endpoint\}

###### authorization_grant_profiles_supported \{#operation-connector_create_v1_request_createconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_authorization_grant_profiles_supported\}

###### authorization_response_iss_parameter_supported \{#operation-connector_create_v1_request_createconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_authorization_response_iss_parameter_supported\}

###### client_id_metadata_document_supported \{#operation-connector_create_v1_request_createconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_client_id_metadata_document_supported\}

###### code_challenge_methods_supported \{#operation-connector_create_v1_request_createconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_code_challenge_methods_supported\}

###### grant_types_supported \{#operation-connector_create_v1_request_createconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_grant_types_supported\}

###### introspection_endpoint \{#operation-connector_create_v1_request_createconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint\}

###### introspection_endpoint_auth_methods_supported \{#operation-connector_create_v1_request_createconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_methods_supported\}

###### introspection_endpoint_auth_signing_alg_values_supported \{#operation-connector_create_v1_request_createconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_signing_alg_values_supported\}

###### issuer \{#operation-connector_create_v1_request_createconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_issuer\}

###### op_policy_uri \{#operation-connector_create_v1_request_createconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_op_policy_uri\}

###### op_tos_uri \{#operation-connector_create_v1_request_createconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_op_tos_uri\}

###### registration_endpoint \{#operation-connector_create_v1_request_createconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_registration_endpoint\}

###### response_modes_supported \{#operation-connector_create_v1_request_createconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_response_modes_supported\}

###### response_types_supported \{#operation-connector_create_v1_request_createconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_response_types_supported\}

###### revocation_endpoint \{#operation-connector_create_v1_request_createconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint\}

###### revocation_endpoint_auth_methods_supported \{#operation-connector_create_v1_request_createconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_methods_supported\}

###### revocation_endpoint_auth_signing_alg_values_supported \{#operation-connector_create_v1_request_createconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_signing_alg_values_supported\}

###### scopes_supported \{#operation-connector_create_v1_request_createconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_scopes_supported\}

###### service_documentation \{#operation-connector_create_v1_request_createconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_service_documentation\}

###### token_endpoint \{#operation-connector_create_v1_request_createconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint\}

###### token_endpoint_auth_methods_supported \{#operation-connector_create_v1_request_createconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_methods_supported\}

###### token_endpoint_auth_signing_alg_values_supported \{#operation-connector_create_v1_request_createconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_signing_alg_values_supported\}

###### ui_locales_supported \{#operation-connector_create_v1_request_createconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_ui_locales_supported\}

###### x_resource_url \{#operation-connector_create_v1_request_createconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_x_resource_url\}

###### x_scope \{#operation-connector_create_v1_request_createconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_x_scope\}

###### x_source \{#operation-connector_create_v1_request_createconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_x_source\}

How a connector's OAuth server metadata was obtained.

###### oauth2_server_metadata_url \{#operation-connector_create_v1_request_createconnectorrequest_oauth2_server_metadata_url\}

Optional URL to fetch OAuth2 authorization server metadata from (RFC 8414). When provided, the metadata is fetched from this URL and used instead of .well-known discovery. Mutually exclusive with oauth2_server_metadata.

###### protocol \{#operation-connector_create_v1_request_createconnectorrequest_protocol\}

Protocol of the connector. Use 'mcp' for MCP connectors.

_Default Value:_ `"mcp"`

###### server \{#operation-connector_create_v1_request_createconnectorrequest_server\}

The URL of the connector server.

###### system_prompt \{#operation-connector_create_v1_request_createconnectorrequest_system_prompt\}

Optional system prompt for the connector.

###### title \{#operation-connector_create_v1_request_createconnectorrequest_title\}

Optional human-readable title for the connector.

###### visibility \{#operation-connector_create_v1_request_createconnectorrequest_visibility\}

Connector visibility options.

##### CreateHTTPConnectorRequest \{#operation-connector_create_v1_request_createhttpconnectorrequest\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### auth_methods \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods\}

Authentication methods supported by the connector.

##### OAuth2AuthorizationCodeAuthMethod \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### auth_data \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_auth_data\}

##### AuthData \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_auth_data_authdata\}

###### client_id \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_auth_data_authdata_client_id\}

###### client_scopes \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_auth_data_authdata_client_scopes\}

###### client_secret \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_auth_data_authdata_client_secret\}

###### grant_type \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_grant_type\}

_Default Value:_ `"authorization_code"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_headers\}

##### ConnectorAuthenticationHeader \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_headers_connectorauthenticationheader\}

###### is_required \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_headers_connectorauthenticationheader_is_required\}

_Default Value:_ `true`

###### is_secret \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_headers_connectorauthenticationheader_is_secret\}

_Default Value:_ `true`

###### name \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_headers_connectorauthenticationheader_name\}

###### method_type \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_method_type\}

_Default Value:_ `"oauth2"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### oauth2_server_metadata \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

##### ExtendedOAuthServerMetadata \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

###### authorization_endpoint \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_endpoint\}

###### authorization_grant_profiles_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_grant_profiles_supported\}

###### authorization_response_iss_parameter_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_response_iss_parameter_supported\}

###### client_id_metadata_document_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_client_id_metadata_document_supported\}

###### code_challenge_methods_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_code_challenge_methods_supported\}

###### grant_types_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_grant_types_supported\}

###### introspection_endpoint \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint\}

###### introspection_endpoint_auth_methods_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_methods_supported\}

###### introspection_endpoint_auth_signing_alg_values_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_signing_alg_values_supported\}

###### issuer \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_issuer\}

###### op_policy_uri \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_op_policy_uri\}

###### op_tos_uri \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_op_tos_uri\}

###### registration_endpoint \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_registration_endpoint\}

###### response_modes_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_response_modes_supported\}

###### response_types_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_response_types_supported\}

###### revocation_endpoint \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint\}

###### revocation_endpoint_auth_methods_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_methods_supported\}

###### revocation_endpoint_auth_signing_alg_values_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_signing_alg_values_supported\}

###### scopes_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_scopes_supported\}

###### service_documentation \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_service_documentation\}

###### token_endpoint \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint\}

###### token_endpoint_auth_methods_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_methods_supported\}

###### token_endpoint_auth_signing_alg_values_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_signing_alg_values_supported\}

###### ui_locales_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_ui_locales_supported\}

###### x_resource_url \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_x_resource_url\}

###### x_scope \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_x_scope\}

###### x_source \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_x_source\}

How a connector's OAuth server metadata was obtained.

###### token_endpoint_auth_method \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_token_endpoint_auth_method\}

How the client secret is sent to the token endpoint: in the request body (client_secret_post) or in an HTTP Basic header (client_secret_basic). Defaults to client_secret_post.

##### OAuth2ClientCredentialsAuthMethod \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod\}

###### grant_type \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_grant_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_headers\}

##### ConnectorAuthenticationHeader \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_headers_connectorauthenticationheader\}

###### is_required \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_headers_connectorauthenticationheader_is_required\}

_Default Value:_ `true`

###### is_secret \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_headers_connectorauthenticationheader_is_secret\}

_Default Value:_ `true`

###### name \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_headers_connectorauthenticationheader_name\}

###### method_type \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_method_type\}

_Default Value:_ `"oauth2"`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### oauth2_server_metadata \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

##### ExtendedOAuthServerMetadata \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

###### authorization_endpoint \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_endpoint\}

###### authorization_grant_profiles_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_grant_profiles_supported\}

###### authorization_response_iss_parameter_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_response_iss_parameter_supported\}

###### client_id_metadata_document_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_client_id_metadata_document_supported\}

###### code_challenge_methods_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_code_challenge_methods_supported\}

###### grant_types_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_grant_types_supported\}

###### introspection_endpoint \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint\}

###### introspection_endpoint_auth_methods_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_methods_supported\}

###### introspection_endpoint_auth_signing_alg_values_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_signing_alg_values_supported\}

###### issuer \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_issuer\}

###### op_policy_uri \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_op_policy_uri\}

###### op_tos_uri \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_op_tos_uri\}

###### registration_endpoint \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_registration_endpoint\}

###### response_modes_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_response_modes_supported\}

###### response_types_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_response_types_supported\}

###### revocation_endpoint \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint\}

###### revocation_endpoint_auth_methods_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_methods_supported\}

###### revocation_endpoint_auth_signing_alg_values_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_signing_alg_values_supported\}

###### scopes_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_scopes_supported\}

###### service_documentation \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_service_documentation\}

###### token_endpoint \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint\}

###### token_endpoint_auth_methods_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_methods_supported\}

###### token_endpoint_auth_signing_alg_values_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_signing_alg_values_supported\}

###### ui_locales_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_ui_locales_supported\}

###### x_resource_url \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_x_resource_url\}

###### x_scope \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_x_scope\}

###### x_source \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_x_source\}

How a connector's OAuth server metadata was obtained.

###### token_endpoint_auth_method \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_token_endpoint_auth_method\}

##### BearerAuthMethod \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_bearerauthmethod\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_bearerauthmethod_headers\}

##### ConnectorAuthenticationHeader \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_bearerauthmethod_headers_connectorauthenticationheader\}

###### is_required \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_bearerauthmethod_headers_connectorauthenticationheader_is_required\}

_Default Value:_ `true`

###### is_secret \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_bearerauthmethod_headers_connectorauthenticationheader_is_secret\}

_Default Value:_ `true`

###### name \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_bearerauthmethod_headers_connectorauthenticationheader_name\}

###### method_type \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_bearerauthmethod_method_type\}

_Default Value:_ `"bearer"`

##### NoneAuthMethod \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_noneauthmethod\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_noneauthmethod_headers\}

##### ConnectorAuthenticationHeader \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_noneauthmethod_headers_connectorauthenticationheader\}

###### is_required \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_noneauthmethod_headers_connectorauthenticationheader_is_required\}

_Default Value:_ `true`

###### is_secret \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_noneauthmethod_headers_connectorauthenticationheader_is_secret\}

_Default Value:_ `true`

###### name \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_noneauthmethod_headers_connectorauthenticationheader_name\}

###### method_type \{#operation-connector_create_v1_request_createhttpconnectorrequest_auth_methods_noneauthmethod_method_type\}

_Default Value:_ `"none"`

###### description \{#operation-connector_create_v1_request_createhttpconnectorrequest_description\}

The description of the connector.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### global_headers \{#operation-connector_create_v1_request_createhttpconnectorrequest_global_headers\}

##### GlobalHeaderValue \{#operation-connector_create_v1_request_createhttpconnectorrequest_global_headers_globalheadervalue\}

Value of a connector-wide header. ``value`` is plaintext in memory so create
round-trips and encryption-at-rest keep the real value; secrets are redacted only
on JSON serialization (API responses).

###### is_secret \{#operation-connector_create_v1_request_createhttpconnectorrequest_global_headers_globalheadervalue_is_secret\}

_Default Value:_ `true`

###### value \{#operation-connector_create_v1_request_createhttpconnectorrequest_global_headers_globalheadervalue_value\}

###### headers \{#operation-connector_create_v1_request_createhttpconnectorrequest_headers\}

Optional scoped credentials to be sent with connector requests.

###### icon_url \{#operation-connector_create_v1_request_createhttpconnectorrequest_icon_url\}

The optional url of the icon you want to associate to the connector.

###### name \{#operation-connector_create_v1_request_createhttpconnectorrequest_name\}

The name of the connector. Should be 64 char length maximum, alphanumeric, only underscores/dashes.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### oauth2_server_metadata \{#operation-connector_create_v1_request_createhttpconnectorrequest_oauth2_server_metadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

##### ExtendedOAuthServerMetadata \{#operation-connector_create_v1_request_createhttpconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

###### authorization_endpoint \{#operation-connector_create_v1_request_createhttpconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_authorization_endpoint\}

###### authorization_grant_profiles_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_authorization_grant_profiles_supported\}

###### authorization_response_iss_parameter_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_authorization_response_iss_parameter_supported\}

###### client_id_metadata_document_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_client_id_metadata_document_supported\}

###### code_challenge_methods_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_code_challenge_methods_supported\}

###### grant_types_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_grant_types_supported\}

###### introspection_endpoint \{#operation-connector_create_v1_request_createhttpconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint\}

###### introspection_endpoint_auth_methods_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_methods_supported\}

###### introspection_endpoint_auth_signing_alg_values_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_signing_alg_values_supported\}

###### issuer \{#operation-connector_create_v1_request_createhttpconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_issuer\}

###### op_policy_uri \{#operation-connector_create_v1_request_createhttpconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_op_policy_uri\}

###### op_tos_uri \{#operation-connector_create_v1_request_createhttpconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_op_tos_uri\}

###### registration_endpoint \{#operation-connector_create_v1_request_createhttpconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_registration_endpoint\}

###### response_modes_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_response_modes_supported\}

###### response_types_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_response_types_supported\}

###### revocation_endpoint \{#operation-connector_create_v1_request_createhttpconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint\}

###### revocation_endpoint_auth_methods_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_methods_supported\}

###### revocation_endpoint_auth_signing_alg_values_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_signing_alg_values_supported\}

###### scopes_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_scopes_supported\}

###### service_documentation \{#operation-connector_create_v1_request_createhttpconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_service_documentation\}

###### token_endpoint \{#operation-connector_create_v1_request_createhttpconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint\}

###### token_endpoint_auth_methods_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_methods_supported\}

###### token_endpoint_auth_signing_alg_values_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_signing_alg_values_supported\}

###### ui_locales_supported \{#operation-connector_create_v1_request_createhttpconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_ui_locales_supported\}

###### x_resource_url \{#operation-connector_create_v1_request_createhttpconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_x_resource_url\}

###### x_scope \{#operation-connector_create_v1_request_createhttpconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_x_scope\}

###### x_source \{#operation-connector_create_v1_request_createhttpconnectorrequest_oauth2_server_metadata_extendedoauthservermetadata_x_source\}

How a connector's OAuth server metadata was obtained.

###### oauth2_server_metadata_url \{#operation-connector_create_v1_request_createhttpconnectorrequest_oauth2_server_metadata_url\}

Optional URL to fetch OAuth2 authorization server metadata from (RFC 8414). When provided, the metadata is fetched from this URL and used instead of .well-known discovery. Mutually exclusive with oauth2_server_metadata.

###### protocol \{#operation-connector_create_v1_request_createhttpconnectorrequest_protocol\}

###### server \{#operation-connector_create_v1_request_createhttpconnectorrequest_server\}

The URL of the connector server.

###### system_prompt \{#operation-connector_create_v1_request_createhttpconnectorrequest_system_prompt\}

Optional system prompt for the connector.

###### title \{#operation-connector_create_v1_request_createhttpconnectorrequest_title\}

Optional human-readable title for the connector.

###### visibility \{#operation-connector_create_v1_request_createhttpconnectorrequest_visibility\}

Connector visibility options.

#### Responses Examples \{#operation-connector_create_v1_responses-examples\}

201

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "description": "ipsum eiusmod",
  "id": "consequat do",
  "modified_at": "2025-10-07T20:56:01.974Z",
  "name": "reprehenderit ut dolore",
  "owner_type": "user",
  "private_tool_execution": false,
  "protocol": "occaecat dolor sit",
  "supports_mcp": false,
  "visibility": "shared_global"
}
```

#### Server-Side Events \{#operation-connector_create_v1_responses\}

201

<FrontMatterDisplayType
/>

Successful Response

##### MCPConnector \{#operation-connector_create_v1_responses_201_application-json_mcpconnector\}

###### blocked_by \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_blocked_by\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### connection_credentials \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_credentials\}

##### AuthenticationConfiguration \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_credentials_authenticationconfiguration\}

###### authentication_type \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_credentials_authenticationconfiguration_authentication_type\}

###### creator_id \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_credentials_authenticationconfiguration_creator_id\}

###### is_default \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_credentials_authenticationconfiguration_is_default\}

_Default Value:_ `false`

###### name \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_credentials_authenticationconfiguration_name\}

###### scope \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_credentials_authenticationconfiguration_scope\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### status \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_credentials_authenticationconfiguration_status\}

##### CredentialsStatus \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus\}

###### error_http_code \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus_error_http_code\}

HTTP status codes and reason phrases

Status codes from the following RFCs are all observed:

* RFC 7231: Hypertext Transfer Protocol (HTTP/1.1), obsoletes 2616
* RFC 6585: Additional HTTP Status Codes
* RFC 3229: Delta encoding in HTTP
* RFC 4918: HTTP Extensions for WebDAV, obsoletes 2518
* RFC 5842: Binding Extensions to WebDAV
* RFC 7238: Permanent Redirect
* RFC 2295: Transparent Content Negotiation in HTTP
* RFC 2774: An HTTP Extension Framework
* RFC 7725: An HTTP Status Code to Report Legal Obstacles
* RFC 7540: Hypertext Transfer Protocol Version 2 (HTTP/2)
* RFC 2324: Hyper Text Coffee Pot Control Protocol (HTCPCP/1.0)
* RFC 8297: An HTTP Status Code for Indicating Hints
* RFC 8470: Using Early Data in HTTP

###### error_message \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus_error_message\}

###### last_checked_at \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus_last_checked_at\}

###### status_type \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus_status_type\}

###### title \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_credentials_authenticationconfiguration_title\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### connection_preferences \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_preferences\}

##### ConnectionPreference \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_preferences_connectionpreference\}

###### consumer_type \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_preferences_connectionpreference_consumer_type\}

###### http_proxy_enabled \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_preferences_connectionpreference_http_proxy_enabled\}

Whether raw HTTP calls through this connector are allowed at this level. Only applies to HTTP connectors: null when the level has no opinion, always the case for other connectors. False at any level switches them off for this level and the ones below.

###### is_default \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_preferences_connectionpreference_is_default\}

Deprecated: always `true`.

###### name \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_preferences_connectionpreference_name\}

Deprecated: always `default`, a connection holds a single preference.

_Default Value:_ `"default"`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration\}

##### ToolExecutionConfiguration \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration\}

###### exclude \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_exclude\}

###### include \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_include\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### requires_confirmation \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation\}

##### LogicalExpression \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### expressions \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression_expressions\}

##### ToolProperties \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression_expressions_toolproperties\}

###### read_only \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression_expressions_toolproperties_read_only\}

###### type \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression_type\}

##### ToolProperties \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_toolproperties\}

###### read_only \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_toolproperties_read_only\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### skip_confirmation \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation\}

##### LogicalExpression \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### expressions \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression_expressions\}

##### ToolProperties \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression_expressions_toolproperties\}

###### read_only \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression_expressions_toolproperties_read_only\}

###### type \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression_type\}

##### ToolProperties \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_toolproperties\}

###### read_only \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_toolproperties_read_only\}

###### created_at \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_created_at\}

###### creator_id \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_creator_id\}

###### description \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_description\}

###### icon_url \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_icon_url\}

###### id \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_id\}

###### is_authenticated \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_is_authenticated\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### locale \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_locale\}

##### ConnectorLocale \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_locale_connectorlocale\}

###### description \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_locale_connectorlocale_description\}

###### name \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_locale_connectorlocale_name\}

###### usage_sentence \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_locale_connectorlocale_usage_sentence\}

###### mistral \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_mistral\}

_Default Value:_ `false`

###### modified_at \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_modified_at\}

###### name \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_name\}

###### owner_id \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_owner_id\}

###### owner_type \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_owner_type\}

###### private_tool_execution \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_private_tool_execution\}

###### protocol \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_protocol\}

###### server \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### server_card \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card\}

##### MCPServerCard \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard\}

###### $schema \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_$schema\}

URL to the JSON schema definition

###### AdditionalProperties \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### _meta \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard__meta\}

Typed _meta for MCP server cards.

Only the 'turbine' field is typed. Other fields are allowed via extra="allow".

##### MCPServerCardMeta \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta\}

Typed _meta for MCP server cards.

Only the 'turbine' field is typed. Other fields are allowed via extra="allow".

###### AdditionalProperties \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### ai.mistral/turbine \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine\}

##### TurbineMeta \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### locale \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale\}

##### ServerLocale \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale\}

###### description \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_description\}

###### done_description \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_done_description\}

###### name \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_name\}

###### usage_sentence \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_usage_sentence\}

###### working_description \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_working_description\}

###### system_prompt_name \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_system_prompt_name\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### capabilities \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_capabilities\}

Capabilities that a server may support. Not a closed set.

##### ServerCapabilities \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities\}

Capabilities that a server may support. Not a closed set.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### completions \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_completions\}

Capability for completions operations.

##### CompletionsCapability \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_completions_completionscapability\}

Capability for completions operations.

###### experimental \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_experimental\}

###### extensions \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_extensions\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### logging \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_logging\}

Capability for logging operations.

##### LoggingCapability \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_logging_loggingcapability\}

Capability for logging operations.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompts \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_prompts\}

Capability for prompts operations.

##### PromptsCapability \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_prompts_promptscapability\}

Capability for prompts operations.

###### listChanged \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_prompts_promptscapability_listchanged\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### resources \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_resources\}

Capability for resources operations.

##### ResourcesCapability \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_resources_resourcescapability\}

Capability for resources operations.

###### listChanged \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_resources_resourcescapability_listchanged\}

###### subscribe \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_resources_resourcescapability_subscribe\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tasks \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks\}

Capability for server tasks operations (2025-11-25 only).

##### ServerTasksCapability \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability\}

Capability for server tasks operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### cancel \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_cancel\}

Capability for tasks cancel operations (2025-11-25 only).

##### TasksCancelCapability \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_cancel_taskscancelcapability\}

Capability for tasks cancel operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### list \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_list\}

Capability for tasks listing operations (2025-11-25 only).

##### TasksListCapability \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_list_taskslistcapability\}

Capability for tasks listing operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### requests \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests\}

Specifies which request types the server can augment with tasks (2025-11-25 only).

##### ServerTasksRequestsCapability \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability\}

Specifies which request types the server can augment with tasks (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tools \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability_tools\}

Capability for task-augmented tool operations (2025-11-25 only).

##### TasksToolsCapability \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability_tools_taskstoolscapability\}

Capability for task-augmented tool operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### call \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability_tools_taskstoolscapability_call\}

Capability for task-augmented tools/call requests (2025-11-25 only).

##### TasksCallCapability \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability_tools_taskstoolscapability_call_taskscallcapability\}

Capability for task-augmented tools/call requests (2025-11-25 only).

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tools\}

Capability for tools operations.

##### ToolsCapability \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tools_toolscapability\}

Capability for tools operations.

###### listChanged \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tools_toolscapability_listchanged\}

###### description \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_description\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### icons \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_icons\}

##### MCPServerIcon \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_icons_mcpservericon_sizes\}

###### src \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_icons_mcpservericon_src\}

###### theme \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_icons_mcpservericon_theme\}

###### name \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_name\}

Server identifier in reverse-DNS format with exactly one /

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### prompts \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_prompts\}

##### MCPPrompt \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt\}

###### AdditionalProperties \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_additionalproperties\}

###### _meta \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt__meta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### arguments \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments\}

##### PromptArgument \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument\}

Describes an argument that a prompt can accept.

###### description \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument_description\}

###### name \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument_name\}

###### required \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument_required\}

###### title \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument_title\}

###### description \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_description\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### icons \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_icons\}

##### MCPServerIcon \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon_sizes\}

###### src \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon_src\}

###### theme \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon_theme\}

###### name \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_name\}

###### title \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_title\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### remotes \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_remotes\}

##### MCPServerRemote \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote\}

Remote transport endpoint (SEP-2127).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### authentication \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_authentication\}

Authentication requirements for a remote transport (SEP-2127).

##### MCPServerAuthenticationRequirement \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_authentication_mcpserverauthenticationrequirement\}

Authentication requirements for a remote transport (SEP-2127).

###### required \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_authentication_mcpserverauthenticationrequirement_required\}

Whether authentication is mandatory

###### schemes \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_authentication_mcpserverauthenticationrequirement_schemes\}

Supported schemes (e.g. ['bearer', 'oauth2'])

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers\}

##### MCPServerRemoteHeader \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader\}

Header definition for a remote transport (SEP-2127).

###### choices \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_choices\}

###### default \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_default\}

###### description \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_description\}

Human-readable description of the header

###### isRequired \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_isrequired\}

###### isSecret \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_issecret\}

###### name \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_name\}

Header name

###### supportedProtocolVersions \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_supportedprotocolversions\}

###### type \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_type\}

Transport type

###### url \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_url\}

Transport endpoint URL

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### repository \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_repository\}

Source repository information (SEP-2127).

##### MCPServerRepository \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_repository_mcpserverrepository\}

Source repository information (SEP-2127).

###### source \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_repository_mcpserverrepository_source\}

Source identifier (e.g. 'github')

###### subfolder \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_repository_mcpserverrepository_subfolder\}

###### url \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_repository_mcpserverrepository_url\}

Repository URL

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### requires \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires\}

Capabilities a client may support.

Not a closed set: any client can define additional capabilities. Sent once in
`initialize` through 2025-11-25; per-request in `_meta` on 2026-07-28.

##### ClientCapabilities \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities\}

Capabilities a client may support.

Not a closed set: any client can define additional capabilities. Sent once in
`initialize` through 2025-11-25; per-request in `_meta` on 2026-07-28.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### elicitation \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation\}

Capability for elicitation operations.

Clients must support at least one mode (form or url).

##### ElicitationCapability \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability\}

Capability for elicitation operations.

Clients must support at least one mode (form or url).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### form \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability_form\}

Capability for form mode elicitation.

##### FormElicitationCapability \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability_form_formelicitationcapability\}

Capability for form mode elicitation.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### url \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability_url\}

Capability for URL mode elicitation (2025-11-25+).

##### UrlElicitationCapability \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability_url_urlelicitationcapability\}

Capability for URL mode elicitation (2025-11-25+).

###### experimental \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_experimental\}

###### extensions \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_extensions\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### roots \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_roots\}

Capability for root operations.

Deprecated in protocol 2026-07-28 (SEP-2577) but still carried there as an
empty object (`list_changed` exists only through 2025-11-25).

##### RootsCapability \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_roots_rootscapability\}

Capability for root operations.

Deprecated in protocol 2026-07-28 (SEP-2577) but still carried there as an
empty object (`list_changed` exists only through 2025-11-25).

###### listChanged \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_roots_rootscapability_listchanged\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### sampling \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling\}

Sampling capability structure. Deprecated in 2026-07-28 (SEP-2577); shape unchanged.

##### SamplingCapability \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability\}

Sampling capability structure. Deprecated in 2026-07-28 (SEP-2577); shape unchanged.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### context \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability_context\}

Capability for context inclusion during sampling.

Indicates support for non-'none' values in the includeContext parameter.
SOFT-DEPRECATED: New implementations should use tools parameter instead.

##### SamplingContextCapability \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability_context_samplingcontextcapability\}

Capability for context inclusion during sampling.

Indicates support for non-'none' values in the includeContext parameter.
SOFT-DEPRECATED: New implementations should use tools parameter instead.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tools \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability_tools\}

Capability indicating support for tool calling during sampling.

When present in ClientCapabilities.sampling, indicates that the client
supports the tools and toolChoice parameters in sampling requests.

##### SamplingToolsCapability \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability_tools_samplingtoolscapability\}

Capability indicating support for tool calling during sampling.

When present in ClientCapabilities.sampling, indicates that the client
supports the tools and toolChoice parameters in sampling requests.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tasks \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks\}

Capability for client tasks operations (2025-11-25 only).

##### ClientTasksCapability \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability\}

Capability for client tasks operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### cancel \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_cancel\}

Capability for tasks cancel operations (2025-11-25 only).

##### TasksCancelCapability \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_cancel_taskscancelcapability\}

Capability for tasks cancel operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### list \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_list\}

Capability for tasks listing operations (2025-11-25 only).

##### TasksListCapability \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_list_taskslistcapability\}

Capability for tasks listing operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### requests \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests\}

Specifies which request types the client can augment with tasks (2025-11-25 only).

##### ClientTasksRequestsCapability \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability\}

Specifies which request types the client can augment with tasks (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### elicitation \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_elicitation\}

Capability for task-augmented elicitation operations (2025-11-25 only).

##### TasksElicitationCapability \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_elicitation_taskselicitationcapability\}

Capability for task-augmented elicitation operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### create \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_elicitation_taskselicitationcapability_create\}

Capability for task-augmented elicitation/create requests (2025-11-25 only).

##### TasksCreateElicitationCapability \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_elicitation_taskselicitationcapability_create_taskscreateelicitationcapability\}

Capability for task-augmented elicitation/create requests (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### sampling \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_sampling\}

Capability for task-augmented sampling operations (2025-11-25 only).

##### TasksSamplingCapability \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_sampling_taskssamplingcapability\}

Capability for task-augmented sampling operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### createMessage \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_sampling_taskssamplingcapability_createmessage\}

Capability for task-augmented sampling/createMessage requests (2025-11-25 only).

##### TasksCreateMessageCapability \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_sampling_taskssamplingcapability_createmessage_taskscreatemessagecapability\}

Capability for task-augmented sampling/createMessage requests (2025-11-25 only).

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### resources \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_resources\}

##### MCPResource \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource\}

###### AdditionalProperties \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_additionalproperties\}

###### _meta \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource__meta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### annotations \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_annotations\}

Optional annotations the client can use to inform how objects are used or displayed.

##### Annotations \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_annotations_annotations\}

Optional annotations the client can use to inform how objects are used or displayed.

###### audience \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_annotations_annotations_audience\}

###### lastModified \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_annotations_annotations_lastmodified\}

###### priority \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_annotations_annotations_priority\}

###### description \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_description\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### icons \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_icons\}

##### MCPServerIcon \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon_sizes\}

###### src \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon_src\}

###### theme \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon_theme\}

###### mimeType \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_mimetype\}

###### name \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_name\}

###### size \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_size\}

###### title \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_title\}

###### uri \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_uri\}

###### title \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_title\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools\}

##### MCPServerCardTool \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool\}

###### AdditionalProperties \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### _meta \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta\}

Typed _meta for MCP tools.

Only the 'ui' field is typed. Other fields are allowed via extra="allow".

##### MCPToolMeta \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta\}

Typed _meta for MCP tools.

Only the 'ui' field is typed. Other fields are allowed via extra="allow".

###### AdditionalProperties \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### ai.mistral/turbine \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine\}

##### TurbineToolMeta \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### locale \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale\}

##### TurbineToolLocale \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale\}

###### description \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_description\}

###### done_description \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_done_description\}

###### name \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_name\}

###### usage_sentence \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_usage_sentence\}

###### working_description \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_working_description\}

###### private_execution \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_private_execution\}

###### timeout \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_timeout\}

###### tool_type \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_tool_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### ui \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui\}

UI metadata for tools that reference UI resources.

##### MCPUIToolMeta \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui_mcpuitoolmeta\}

UI metadata for tools that reference UI resources.

###### AdditionalProperties \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui_mcpuitoolmeta_additionalproperties\}

###### resourceUri \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui_mcpuitoolmeta_resourceuri\}

###### visibility \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui_mcpuitoolmeta_visibility\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### annotations \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations\}

Additional properties describing a Tool to clients.

NOTE: all properties in ToolAnnotations are **hints**.
They are not guaranteed to provide a faithful description of
tool behavior (including descriptive properties like `title`).

Clients should never make tool use decisions based on ToolAnnotations
received from untrusted servers.

##### ToolAnnotations \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations\}

Additional properties describing a Tool to clients.

NOTE: all properties in ToolAnnotations are **hints**.
They are not guaranteed to provide a faithful description of
tool behavior (including descriptive properties like `title`).

Clients should never make tool use decisions based on ToolAnnotations
received from untrusted servers.

###### destructiveHint \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_destructivehint\}

###### idempotentHint \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_idempotenthint\}

###### openWorldHint \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_openworldhint\}

###### readOnlyHint \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_readonlyhint\}

###### title \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_title\}

###### description \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_description\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### execution \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_execution\}

Execution-related properties for a tool (2025-11-25 only).

##### ToolExecution \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_execution_toolexecution\}

Execution-related properties for a tool (2025-11-25 only).

###### taskSupport \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_execution_toolexecution_tasksupport\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### icons \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons\}

##### MCPServerIcon \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon_sizes\}

###### src \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon_src\}

###### theme \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon_theme\}

###### inputSchema \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_inputschema\}

###### name \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_name\}

###### outputSchema \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_outputschema\}

###### title \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_title\}

###### version \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_version\}

Server version (semantic versioning preferred)

###### websiteUrl \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_server_card_mcpservercard_websiteurl\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### supported_auth_methods \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods\}

##### PublicAuthenticationMethod \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod\}

Public view of an authentication method, without secrets.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### global_headers \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_global_headers\}

##### GlobalHeaderValue \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_global_headers_globalheadervalue\}

Value of a connector-wide header. ``value`` is plaintext in memory so create
round-trips and encryption-at-rest keep the real value; secrets are redacted only
on JSON serialization (API responses).

###### is_secret \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_global_headers_globalheadervalue_is_secret\}

_Default Value:_ `true`

###### value \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_global_headers_globalheadervalue_value\}

###### grant_type \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_grant_type\}

###### has_default_credentials \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_has_default_credentials\}

Deprecated: we removed the concept of connector level default credentials. Always false.

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_headers\}

##### ConnectorAuthenticationHeader \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_headers_connectorauthenticationheader\}

###### is_required \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_headers_connectorauthenticationheader_is_required\}

_Default Value:_ `true`

###### is_secret \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_headers_connectorauthenticationheader_is_secret\}

_Default Value:_ `true`

###### name \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_headers_connectorauthenticationheader_name\}

###### method_type \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_method_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### oauth2_server_metadata \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

##### ExtendedOAuthServerMetadata \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

###### authorization_endpoint \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_endpoint\}

###### authorization_grant_profiles_supported \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_grant_profiles_supported\}

###### authorization_response_iss_parameter_supported \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_response_iss_parameter_supported\}

###### client_id_metadata_document_supported \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_client_id_metadata_document_supported\}

###### code_challenge_methods_supported \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_code_challenge_methods_supported\}

###### grant_types_supported \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_grant_types_supported\}

###### introspection_endpoint \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint\}

###### introspection_endpoint_auth_methods_supported \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_methods_supported\}

###### introspection_endpoint_auth_signing_alg_values_supported \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_signing_alg_values_supported\}

###### issuer \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_issuer\}

###### op_policy_uri \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_op_policy_uri\}

###### op_tos_uri \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_op_tos_uri\}

###### registration_endpoint \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_registration_endpoint\}

###### response_modes_supported \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_response_modes_supported\}

###### response_types_supported \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_response_types_supported\}

###### revocation_endpoint \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint\}

###### revocation_endpoint_auth_methods_supported \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_methods_supported\}

###### revocation_endpoint_auth_signing_alg_values_supported \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_signing_alg_values_supported\}

###### scopes_supported \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_scopes_supported\}

###### service_documentation \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_service_documentation\}

###### token_endpoint \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint\}

###### token_endpoint_auth_methods_supported \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_methods_supported\}

###### token_endpoint_auth_signing_alg_values_supported \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_signing_alg_values_supported\}

###### ui_locales_supported \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_ui_locales_supported\}

###### x_resource_url \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_x_resource_url\}

###### x_scope \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_x_scope\}

###### x_source \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_x_source\}

How a connector's OAuth server metadata was obtained.

###### token_endpoint_auth_method \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_token_endpoint_auth_method\}

###### supports_mcp \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_supports_mcp\}

Whether this connector exposes an MCP-compatible tool interface.

###### system_prompt \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_system_prompt\}

###### title \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_title\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_tools\}

##### ConnectorTool \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_tools_connectortool\}

###### active \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_tools_connectortool_active\}

###### created_at \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_tools_connectortool_created_at\}

###### description \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_tools_connectortool_description\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### execution_config \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_tools_connectortool_execution_config\}

Not typed since mcp config can changed / not stable
we allow all extra fields and this is a dict
TODO: once mcp is stable, we need to type this

##### ExecutionConfig \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_tools_connectortool_execution_config_executionconfig\}

Not typed since mcp config can changed / not stable
we allow all extra fields and this is a dict
TODO: once mcp is stable, we need to type this

###### AdditionalProperties \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_tools_connectortool_execution_config_executionconfig_additionalproperties\}

###### type \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_tools_connectortool_execution_config_executionconfig_type\}

###### id \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_tools_connectortool_id\}

###### jsonschema \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_tools_connectortool_jsonschema\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### locale \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_tools_connectortool_locale\}

##### ConnectorToolLocale \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_tools_connectortool_locale_connectortoollocale\}

###### description \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_tools_connectortool_locale_connectortoollocale_description\}

###### name \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_tools_connectortool_locale_connectortoollocale_name\}

###### usage_sentence \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_tools_connectortool_locale_connectortoollocale_usage_sentence\}

###### modified_at \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_tools_connectortool_modified_at\}

###### name \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_tools_connectortool_name\}

###### system_prompt \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_tools_connectortool_system_prompt\}

###### visibility \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_tools_connectortool_visibility\}

###### visibility \{#operation-connector_create_v1_responses_201_application-json_mcpconnector_visibility\}

##### HTTPConnector \{#operation-connector_create_v1_responses_201_application-json_httpconnector\}

###### blocked_by \{#operation-connector_create_v1_responses_201_application-json_httpconnector_blocked_by\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### connection_credentials \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_credentials\}

##### AuthenticationConfiguration \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_credentials_authenticationconfiguration\}

###### authentication_type \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_credentials_authenticationconfiguration_authentication_type\}

###### creator_id \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_credentials_authenticationconfiguration_creator_id\}

###### is_default \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_credentials_authenticationconfiguration_is_default\}

_Default Value:_ `false`

###### name \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_credentials_authenticationconfiguration_name\}

###### scope \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_credentials_authenticationconfiguration_scope\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### status \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_credentials_authenticationconfiguration_status\}

##### CredentialsStatus \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus\}

###### error_http_code \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus_error_http_code\}

HTTP status codes and reason phrases

Status codes from the following RFCs are all observed:

* RFC 7231: Hypertext Transfer Protocol (HTTP/1.1), obsoletes 2616
* RFC 6585: Additional HTTP Status Codes
* RFC 3229: Delta encoding in HTTP
* RFC 4918: HTTP Extensions for WebDAV, obsoletes 2518
* RFC 5842: Binding Extensions to WebDAV
* RFC 7238: Permanent Redirect
* RFC 2295: Transparent Content Negotiation in HTTP
* RFC 2774: An HTTP Extension Framework
* RFC 7725: An HTTP Status Code to Report Legal Obstacles
* RFC 7540: Hypertext Transfer Protocol Version 2 (HTTP/2)
* RFC 2324: Hyper Text Coffee Pot Control Protocol (HTCPCP/1.0)
* RFC 8297: An HTTP Status Code for Indicating Hints
* RFC 8470: Using Early Data in HTTP

###### error_message \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus_error_message\}

###### last_checked_at \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus_last_checked_at\}

###### status_type \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus_status_type\}

###### title \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_credentials_authenticationconfiguration_title\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### connection_preferences \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_preferences\}

##### ConnectionPreference \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_preferences_connectionpreference\}

###### consumer_type \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_preferences_connectionpreference_consumer_type\}

###### http_proxy_enabled \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_preferences_connectionpreference_http_proxy_enabled\}

Whether raw HTTP calls through this connector are allowed at this level. Only applies to HTTP connectors: null when the level has no opinion, always the case for other connectors. False at any level switches them off for this level and the ones below.

###### is_default \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_preferences_connectionpreference_is_default\}

Deprecated: always `true`.

###### name \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_preferences_connectionpreference_name\}

Deprecated: always `default`, a connection holds a single preference.

_Default Value:_ `"default"`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration\}

##### ToolExecutionConfiguration \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration\}

###### exclude \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_exclude\}

###### include \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_include\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### requires_confirmation \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation\}

##### LogicalExpression \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### expressions \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression_expressions\}

##### ToolProperties \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression_expressions_toolproperties\}

###### read_only \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression_expressions_toolproperties_read_only\}

###### type \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression_type\}

##### ToolProperties \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_toolproperties\}

###### read_only \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_toolproperties_read_only\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### skip_confirmation \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation\}

##### LogicalExpression \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### expressions \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression_expressions\}

##### ToolProperties \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression_expressions_toolproperties\}

###### read_only \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression_expressions_toolproperties_read_only\}

###### type \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression_type\}

##### ToolProperties \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_toolproperties\}

###### read_only \{#operation-connector_create_v1_responses_201_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_toolproperties_read_only\}

###### created_at \{#operation-connector_create_v1_responses_201_application-json_httpconnector_created_at\}

###### creator_id \{#operation-connector_create_v1_responses_201_application-json_httpconnector_creator_id\}

###### description \{#operation-connector_create_v1_responses_201_application-json_httpconnector_description\}

###### icon_url \{#operation-connector_create_v1_responses_201_application-json_httpconnector_icon_url\}

###### id \{#operation-connector_create_v1_responses_201_application-json_httpconnector_id\}

###### is_authenticated \{#operation-connector_create_v1_responses_201_application-json_httpconnector_is_authenticated\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### locale \{#operation-connector_create_v1_responses_201_application-json_httpconnector_locale\}

##### ConnectorLocale \{#operation-connector_create_v1_responses_201_application-json_httpconnector_locale_connectorlocale\}

###### description \{#operation-connector_create_v1_responses_201_application-json_httpconnector_locale_connectorlocale_description\}

###### name \{#operation-connector_create_v1_responses_201_application-json_httpconnector_locale_connectorlocale_name\}

###### usage_sentence \{#operation-connector_create_v1_responses_201_application-json_httpconnector_locale_connectorlocale_usage_sentence\}

###### mistral \{#operation-connector_create_v1_responses_201_application-json_httpconnector_mistral\}

_Default Value:_ `false`

###### modified_at \{#operation-connector_create_v1_responses_201_application-json_httpconnector_modified_at\}

###### name \{#operation-connector_create_v1_responses_201_application-json_httpconnector_name\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### openapi_spec \{#operation-connector_create_v1_responses_201_application-json_httpconnector_openapi_spec\}

The OpenAPI spec the connector tools are converted from. Null when it has none.

##### ConnectorOpenApiSpec \{#operation-connector_create_v1_responses_201_application-json_httpconnector_openapi_spec_connectoropenapispec\}

The OpenAPI spec the connector tools are converted from. Null when it has none.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### source \{#operation-connector_create_v1_responses_201_application-json_httpconnector_openapi_spec_connectoropenapispec_source\}

Where the spec came from. Null when unknown, e.g. a file uploaded without a name, or hidden, e.g. on Mistral connectors.

##### OpenApiUrlSource \{#operation-connector_create_v1_responses_201_application-json_httpconnector_openapi_spec_connectoropenapispec_source_openapiurlsource\}

###### type \{#operation-connector_create_v1_responses_201_application-json_httpconnector_openapi_spec_connectoropenapispec_source_openapiurlsource_type\}

_Default Value:_ `"url"`

###### url \{#operation-connector_create_v1_responses_201_application-json_httpconnector_openapi_spec_connectoropenapispec_source_openapiurlsource_url\}

The URL the spec was downloaded from, without its userinfo, query string and fragment.

##### OpenApiFileSource \{#operation-connector_create_v1_responses_201_application-json_httpconnector_openapi_spec_connectoropenapispec_source_openapifilesource\}

###### filename \{#operation-connector_create_v1_responses_201_application-json_httpconnector_openapi_spec_connectoropenapispec_source_openapifilesource_filename\}

The name of the uploaded file.

###### type \{#operation-connector_create_v1_responses_201_application-json_httpconnector_openapi_spec_connectoropenapispec_source_openapifilesource_type\}

_Default Value:_ `"file"`

###### owner_id \{#operation-connector_create_v1_responses_201_application-json_httpconnector_owner_id\}

###### owner_type \{#operation-connector_create_v1_responses_201_application-json_httpconnector_owner_type\}

###### private_tool_execution \{#operation-connector_create_v1_responses_201_application-json_httpconnector_private_tool_execution\}

###### protocol \{#operation-connector_create_v1_responses_201_application-json_httpconnector_protocol\}

###### server \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### server_card \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card\}

##### MCPServerCard \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard\}

###### $schema \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_$schema\}

URL to the JSON schema definition

###### AdditionalProperties \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### _meta \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard__meta\}

Typed _meta for MCP server cards.

Only the 'turbine' field is typed. Other fields are allowed via extra="allow".

##### MCPServerCardMeta \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta\}

Typed _meta for MCP server cards.

Only the 'turbine' field is typed. Other fields are allowed via extra="allow".

###### AdditionalProperties \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### ai.mistral/turbine \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine\}

##### TurbineMeta \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### locale \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale\}

##### ServerLocale \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale\}

###### description \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_description\}

###### done_description \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_done_description\}

###### name \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_name\}

###### usage_sentence \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_usage_sentence\}

###### working_description \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_working_description\}

###### system_prompt_name \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_system_prompt_name\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### capabilities \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_capabilities\}

Capabilities that a server may support. Not a closed set.

##### ServerCapabilities \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities\}

Capabilities that a server may support. Not a closed set.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### completions \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_completions\}

Capability for completions operations.

##### CompletionsCapability \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_completions_completionscapability\}

Capability for completions operations.

###### experimental \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_experimental\}

###### extensions \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_extensions\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### logging \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_logging\}

Capability for logging operations.

##### LoggingCapability \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_logging_loggingcapability\}

Capability for logging operations.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompts \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_prompts\}

Capability for prompts operations.

##### PromptsCapability \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_prompts_promptscapability\}

Capability for prompts operations.

###### listChanged \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_prompts_promptscapability_listchanged\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### resources \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_resources\}

Capability for resources operations.

##### ResourcesCapability \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_resources_resourcescapability\}

Capability for resources operations.

###### listChanged \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_resources_resourcescapability_listchanged\}

###### subscribe \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_resources_resourcescapability_subscribe\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tasks \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks\}

Capability for server tasks operations (2025-11-25 only).

##### ServerTasksCapability \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability\}

Capability for server tasks operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### cancel \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_cancel\}

Capability for tasks cancel operations (2025-11-25 only).

##### TasksCancelCapability \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_cancel_taskscancelcapability\}

Capability for tasks cancel operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### list \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_list\}

Capability for tasks listing operations (2025-11-25 only).

##### TasksListCapability \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_list_taskslistcapability\}

Capability for tasks listing operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### requests \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests\}

Specifies which request types the server can augment with tasks (2025-11-25 only).

##### ServerTasksRequestsCapability \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability\}

Specifies which request types the server can augment with tasks (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tools \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability_tools\}

Capability for task-augmented tool operations (2025-11-25 only).

##### TasksToolsCapability \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability_tools_taskstoolscapability\}

Capability for task-augmented tool operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### call \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability_tools_taskstoolscapability_call\}

Capability for task-augmented tools/call requests (2025-11-25 only).

##### TasksCallCapability \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability_tools_taskstoolscapability_call_taskscallcapability\}

Capability for task-augmented tools/call requests (2025-11-25 only).

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tools\}

Capability for tools operations.

##### ToolsCapability \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tools_toolscapability\}

Capability for tools operations.

###### listChanged \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tools_toolscapability_listchanged\}

###### description \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_description\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### icons \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_icons\}

##### MCPServerIcon \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_icons_mcpservericon_sizes\}

###### src \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_icons_mcpservericon_src\}

###### theme \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_icons_mcpservericon_theme\}

###### name \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_name\}

Server identifier in reverse-DNS format with exactly one /

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### prompts \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_prompts\}

##### MCPPrompt \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt\}

###### AdditionalProperties \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_additionalproperties\}

###### _meta \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt__meta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### arguments \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments\}

##### PromptArgument \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument\}

Describes an argument that a prompt can accept.

###### description \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument_description\}

###### name \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument_name\}

###### required \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument_required\}

###### title \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument_title\}

###### description \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_description\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### icons \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_icons\}

##### MCPServerIcon \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon_sizes\}

###### src \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon_src\}

###### theme \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon_theme\}

###### name \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_name\}

###### title \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_title\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### remotes \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_remotes\}

##### MCPServerRemote \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote\}

Remote transport endpoint (SEP-2127).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### authentication \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_authentication\}

Authentication requirements for a remote transport (SEP-2127).

##### MCPServerAuthenticationRequirement \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_authentication_mcpserverauthenticationrequirement\}

Authentication requirements for a remote transport (SEP-2127).

###### required \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_authentication_mcpserverauthenticationrequirement_required\}

Whether authentication is mandatory

###### schemes \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_authentication_mcpserverauthenticationrequirement_schemes\}

Supported schemes (e.g. ['bearer', 'oauth2'])

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers\}

##### MCPServerRemoteHeader \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader\}

Header definition for a remote transport (SEP-2127).

###### choices \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_choices\}

###### default \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_default\}

###### description \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_description\}

Human-readable description of the header

###### isRequired \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_isrequired\}

###### isSecret \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_issecret\}

###### name \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_name\}

Header name

###### supportedProtocolVersions \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_supportedprotocolversions\}

###### type \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_type\}

Transport type

###### url \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_url\}

Transport endpoint URL

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### repository \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_repository\}

Source repository information (SEP-2127).

##### MCPServerRepository \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_repository_mcpserverrepository\}

Source repository information (SEP-2127).

###### source \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_repository_mcpserverrepository_source\}

Source identifier (e.g. 'github')

###### subfolder \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_repository_mcpserverrepository_subfolder\}

###### url \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_repository_mcpserverrepository_url\}

Repository URL

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### requires \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires\}

Capabilities a client may support.

Not a closed set: any client can define additional capabilities. Sent once in
`initialize` through 2025-11-25; per-request in `_meta` on 2026-07-28.

##### ClientCapabilities \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities\}

Capabilities a client may support.

Not a closed set: any client can define additional capabilities. Sent once in
`initialize` through 2025-11-25; per-request in `_meta` on 2026-07-28.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### elicitation \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation\}

Capability for elicitation operations.

Clients must support at least one mode (form or url).

##### ElicitationCapability \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability\}

Capability for elicitation operations.

Clients must support at least one mode (form or url).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### form \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability_form\}

Capability for form mode elicitation.

##### FormElicitationCapability \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability_form_formelicitationcapability\}

Capability for form mode elicitation.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### url \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability_url\}

Capability for URL mode elicitation (2025-11-25+).

##### UrlElicitationCapability \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability_url_urlelicitationcapability\}

Capability for URL mode elicitation (2025-11-25+).

###### experimental \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_experimental\}

###### extensions \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_extensions\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### roots \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_roots\}

Capability for root operations.

Deprecated in protocol 2026-07-28 (SEP-2577) but still carried there as an
empty object (`list_changed` exists only through 2025-11-25).

##### RootsCapability \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_roots_rootscapability\}

Capability for root operations.

Deprecated in protocol 2026-07-28 (SEP-2577) but still carried there as an
empty object (`list_changed` exists only through 2025-11-25).

###### listChanged \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_roots_rootscapability_listchanged\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### sampling \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling\}

Sampling capability structure. Deprecated in 2026-07-28 (SEP-2577); shape unchanged.

##### SamplingCapability \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability\}

Sampling capability structure. Deprecated in 2026-07-28 (SEP-2577); shape unchanged.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### context \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability_context\}

Capability for context inclusion during sampling.

Indicates support for non-'none' values in the includeContext parameter.
SOFT-DEPRECATED: New implementations should use tools parameter instead.

##### SamplingContextCapability \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability_context_samplingcontextcapability\}

Capability for context inclusion during sampling.

Indicates support for non-'none' values in the includeContext parameter.
SOFT-DEPRECATED: New implementations should use tools parameter instead.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tools \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability_tools\}

Capability indicating support for tool calling during sampling.

When present in ClientCapabilities.sampling, indicates that the client
supports the tools and toolChoice parameters in sampling requests.

##### SamplingToolsCapability \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability_tools_samplingtoolscapability\}

Capability indicating support for tool calling during sampling.

When present in ClientCapabilities.sampling, indicates that the client
supports the tools and toolChoice parameters in sampling requests.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tasks \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks\}

Capability for client tasks operations (2025-11-25 only).

##### ClientTasksCapability \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability\}

Capability for client tasks operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### cancel \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_cancel\}

Capability for tasks cancel operations (2025-11-25 only).

##### TasksCancelCapability \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_cancel_taskscancelcapability\}

Capability for tasks cancel operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### list \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_list\}

Capability for tasks listing operations (2025-11-25 only).

##### TasksListCapability \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_list_taskslistcapability\}

Capability for tasks listing operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### requests \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests\}

Specifies which request types the client can augment with tasks (2025-11-25 only).

##### ClientTasksRequestsCapability \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability\}

Specifies which request types the client can augment with tasks (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### elicitation \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_elicitation\}

Capability for task-augmented elicitation operations (2025-11-25 only).

##### TasksElicitationCapability \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_elicitation_taskselicitationcapability\}

Capability for task-augmented elicitation operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### create \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_elicitation_taskselicitationcapability_create\}

Capability for task-augmented elicitation/create requests (2025-11-25 only).

##### TasksCreateElicitationCapability \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_elicitation_taskselicitationcapability_create_taskscreateelicitationcapability\}

Capability for task-augmented elicitation/create requests (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### sampling \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_sampling\}

Capability for task-augmented sampling operations (2025-11-25 only).

##### TasksSamplingCapability \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_sampling_taskssamplingcapability\}

Capability for task-augmented sampling operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### createMessage \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_sampling_taskssamplingcapability_createmessage\}

Capability for task-augmented sampling/createMessage requests (2025-11-25 only).

##### TasksCreateMessageCapability \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_sampling_taskssamplingcapability_createmessage_taskscreatemessagecapability\}

Capability for task-augmented sampling/createMessage requests (2025-11-25 only).

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### resources \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_resources\}

##### MCPResource \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource\}

###### AdditionalProperties \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_additionalproperties\}

###### _meta \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource__meta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### annotations \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_annotations\}

Optional annotations the client can use to inform how objects are used or displayed.

##### Annotations \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_annotations_annotations\}

Optional annotations the client can use to inform how objects are used or displayed.

###### audience \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_annotations_annotations_audience\}

###### lastModified \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_annotations_annotations_lastmodified\}

###### priority \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_annotations_annotations_priority\}

###### description \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_description\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### icons \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_icons\}

##### MCPServerIcon \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon_sizes\}

###### src \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon_src\}

###### theme \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon_theme\}

###### mimeType \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_mimetype\}

###### name \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_name\}

###### size \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_size\}

###### title \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_title\}

###### uri \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_uri\}

###### title \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_title\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools\}

##### MCPServerCardTool \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool\}

###### AdditionalProperties \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### _meta \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta\}

Typed _meta for MCP tools.

Only the 'ui' field is typed. Other fields are allowed via extra="allow".

##### MCPToolMeta \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta\}

Typed _meta for MCP tools.

Only the 'ui' field is typed. Other fields are allowed via extra="allow".

###### AdditionalProperties \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### ai.mistral/turbine \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine\}

##### TurbineToolMeta \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### locale \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale\}

##### TurbineToolLocale \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale\}

###### description \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_description\}

###### done_description \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_done_description\}

###### name \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_name\}

###### usage_sentence \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_usage_sentence\}

###### working_description \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_working_description\}

###### private_execution \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_private_execution\}

###### timeout \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_timeout\}

###### tool_type \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_tool_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### ui \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui\}

UI metadata for tools that reference UI resources.

##### MCPUIToolMeta \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui_mcpuitoolmeta\}

UI metadata for tools that reference UI resources.

###### AdditionalProperties \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui_mcpuitoolmeta_additionalproperties\}

###### resourceUri \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui_mcpuitoolmeta_resourceuri\}

###### visibility \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui_mcpuitoolmeta_visibility\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### annotations \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations\}

Additional properties describing a Tool to clients.

NOTE: all properties in ToolAnnotations are **hints**.
They are not guaranteed to provide a faithful description of
tool behavior (including descriptive properties like `title`).

Clients should never make tool use decisions based on ToolAnnotations
received from untrusted servers.

##### ToolAnnotations \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations\}

Additional properties describing a Tool to clients.

NOTE: all properties in ToolAnnotations are **hints**.
They are not guaranteed to provide a faithful description of
tool behavior (including descriptive properties like `title`).

Clients should never make tool use decisions based on ToolAnnotations
received from untrusted servers.

###### destructiveHint \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_destructivehint\}

###### idempotentHint \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_idempotenthint\}

###### openWorldHint \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_openworldhint\}

###### readOnlyHint \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_readonlyhint\}

###### title \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_title\}

###### description \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_description\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### execution \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_execution\}

Execution-related properties for a tool (2025-11-25 only).

##### ToolExecution \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_execution_toolexecution\}

Execution-related properties for a tool (2025-11-25 only).

###### taskSupport \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_execution_toolexecution_tasksupport\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### icons \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons\}

##### MCPServerIcon \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon_sizes\}

###### src \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon_src\}

###### theme \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon_theme\}

###### inputSchema \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_inputschema\}

###### name \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_name\}

###### outputSchema \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_outputschema\}

###### title \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_title\}

###### version \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_version\}

Server version (semantic versioning preferred)

###### websiteUrl \{#operation-connector_create_v1_responses_201_application-json_httpconnector_server_card_mcpservercard_websiteurl\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### supported_auth_methods \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods\}

##### PublicAuthenticationMethod \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod\}

Public view of an authentication method, without secrets.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### global_headers \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_global_headers\}

##### GlobalHeaderValue \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_global_headers_globalheadervalue\}

Value of a connector-wide header. ``value`` is plaintext in memory so create
round-trips and encryption-at-rest keep the real value; secrets are redacted only
on JSON serialization (API responses).

###### is_secret \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_global_headers_globalheadervalue_is_secret\}

_Default Value:_ `true`

###### value \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_global_headers_globalheadervalue_value\}

###### grant_type \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_grant_type\}

###### has_default_credentials \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_has_default_credentials\}

Deprecated: we removed the concept of connector level default credentials. Always false.

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_headers\}

##### ConnectorAuthenticationHeader \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_headers_connectorauthenticationheader\}

###### is_required \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_headers_connectorauthenticationheader_is_required\}

_Default Value:_ `true`

###### is_secret \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_headers_connectorauthenticationheader_is_secret\}

_Default Value:_ `true`

###### name \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_headers_connectorauthenticationheader_name\}

###### method_type \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_method_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### oauth2_server_metadata \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

##### ExtendedOAuthServerMetadata \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

###### authorization_endpoint \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_endpoint\}

###### authorization_grant_profiles_supported \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_grant_profiles_supported\}

###### authorization_response_iss_parameter_supported \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_response_iss_parameter_supported\}

###### client_id_metadata_document_supported \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_client_id_metadata_document_supported\}

###### code_challenge_methods_supported \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_code_challenge_methods_supported\}

###### grant_types_supported \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_grant_types_supported\}

###### introspection_endpoint \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint\}

###### introspection_endpoint_auth_methods_supported \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_methods_supported\}

###### introspection_endpoint_auth_signing_alg_values_supported \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_signing_alg_values_supported\}

###### issuer \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_issuer\}

###### op_policy_uri \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_op_policy_uri\}

###### op_tos_uri \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_op_tos_uri\}

###### registration_endpoint \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_registration_endpoint\}

###### response_modes_supported \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_response_modes_supported\}

###### response_types_supported \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_response_types_supported\}

###### revocation_endpoint \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint\}

###### revocation_endpoint_auth_methods_supported \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_methods_supported\}

###### revocation_endpoint_auth_signing_alg_values_supported \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_signing_alg_values_supported\}

###### scopes_supported \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_scopes_supported\}

###### service_documentation \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_service_documentation\}

###### token_endpoint \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint\}

###### token_endpoint_auth_methods_supported \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_methods_supported\}

###### token_endpoint_auth_signing_alg_values_supported \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_signing_alg_values_supported\}

###### ui_locales_supported \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_ui_locales_supported\}

###### x_resource_url \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_x_resource_url\}

###### x_scope \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_x_scope\}

###### x_source \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_x_source\}

How a connector's OAuth server metadata was obtained.

###### token_endpoint_auth_method \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_token_endpoint_auth_method\}

###### supports_mcp \{#operation-connector_create_v1_responses_201_application-json_httpconnector_supports_mcp\}

Whether this connector exposes an MCP-compatible tool interface.

###### system_prompt \{#operation-connector_create_v1_responses_201_application-json_httpconnector_system_prompt\}

###### title \{#operation-connector_create_v1_responses_201_application-json_httpconnector_title\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-connector_create_v1_responses_201_application-json_httpconnector_tools\}

##### ConnectorTool \{#operation-connector_create_v1_responses_201_application-json_httpconnector_tools_connectortool\}

###### active \{#operation-connector_create_v1_responses_201_application-json_httpconnector_tools_connectortool_active\}

###### created_at \{#operation-connector_create_v1_responses_201_application-json_httpconnector_tools_connectortool_created_at\}

###### description \{#operation-connector_create_v1_responses_201_application-json_httpconnector_tools_connectortool_description\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### execution_config \{#operation-connector_create_v1_responses_201_application-json_httpconnector_tools_connectortool_execution_config\}

Not typed since mcp config can changed / not stable
we allow all extra fields and this is a dict
TODO: once mcp is stable, we need to type this

##### ExecutionConfig \{#operation-connector_create_v1_responses_201_application-json_httpconnector_tools_connectortool_execution_config_executionconfig\}

Not typed since mcp config can changed / not stable
we allow all extra fields and this is a dict
TODO: once mcp is stable, we need to type this

###### AdditionalProperties \{#operation-connector_create_v1_responses_201_application-json_httpconnector_tools_connectortool_execution_config_executionconfig_additionalproperties\}

###### type \{#operation-connector_create_v1_responses_201_application-json_httpconnector_tools_connectortool_execution_config_executionconfig_type\}

###### id \{#operation-connector_create_v1_responses_201_application-json_httpconnector_tools_connectortool_id\}

###### jsonschema \{#operation-connector_create_v1_responses_201_application-json_httpconnector_tools_connectortool_jsonschema\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### locale \{#operation-connector_create_v1_responses_201_application-json_httpconnector_tools_connectortool_locale\}

##### ConnectorToolLocale \{#operation-connector_create_v1_responses_201_application-json_httpconnector_tools_connectortool_locale_connectortoollocale\}

###### description \{#operation-connector_create_v1_responses_201_application-json_httpconnector_tools_connectortool_locale_connectortoollocale_description\}

###### name \{#operation-connector_create_v1_responses_201_application-json_httpconnector_tools_connectortool_locale_connectortoollocale_name\}

###### usage_sentence \{#operation-connector_create_v1_responses_201_application-json_httpconnector_tools_connectortool_locale_connectortoollocale_usage_sentence\}

###### modified_at \{#operation-connector_create_v1_responses_201_application-json_httpconnector_tools_connectortool_modified_at\}

###### name \{#operation-connector_create_v1_responses_201_application-json_httpconnector_tools_connectortool_name\}

###### system_prompt \{#operation-connector_create_v1_responses_201_application-json_httpconnector_tools_connectortool_system_prompt\}

###### visibility \{#operation-connector_create_v1_responses_201_application-json_httpconnector_tools_connectortool_visibility\}

###### visibility \{#operation-connector_create_v1_responses_201_application-json_httpconnector_visibility\}

### <b>GET</b> /v1/connectors/\{connector\_id\_or\_name\}/auth\_url \{#operation-connector_get_auth_url_v1\}

_Get the auth URL for a connector._

Get the OAuth2 authorization URL for a connector to initiate user authentication.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.connectors.getAuthUrl({
    connectorIdOrName: "<value>",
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

    res = mistral.beta.connectors.get_auth_url(connector_id_or_name="<value>", github_installation_link=False)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}/auth_url \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-connector_get_auth_url_v1_parameters\}

###### connector_id_or_name \{#operation-connector_get_auth_url_v1_parameters_connector_id_or_name\}

###### app_return_url \{#operation-connector_get_auth_url_v1_parameters_app_return_url\}

###### method_type \{#operation-connector_get_auth_url_v1_parameters_method_type\}

Auth method type to use for the authorization URL. Required when the connector supports multiple interactive auth methods; otherwise the sole method is selected automatically. Use this to pick a specific method (e.g. 'oauth2' vs 'github_app').

###### credentials_name \{#operation-connector_get_auth_url_v1_parameters_credentials_name\}

###### credentials_title \{#operation-connector_get_auth_url_v1_parameters_credentials_title\}

###### github_installation_link \{#operation-connector_get_auth_url_v1_parameters_github_installation_link\}

Only valid with method_type=oauth2. When true, returns a GitHub App installation URL (https://github.com/apps/&lt;slug&gt;/installations/new) if the connector has the proper configuration The Github application needs to have 'Request user authorization (OAuth) during installation' enabled to perform the proper auth loop.

#### Responses Examples \{#operation-connector_get_auth_url_v1_responses-examples\}

200

```json
{
  "auth_url": "ipsum eiusmod",
  "ttl": 87
}
```

#### Responses \{#operation-connector_get_auth_url_v1_responses\}

200

Successful Response

###### auth_url \{#operation-connector_get_auth_url_v1_responses_200_application-json_auth_url\}

###### ttl \{#operation-connector_get_auth_url_v1_responses_200_application-json_ttl\}

### <b>PUT</b> /v1/connectors/\{connector\_id\}/share \{#operation-connector_share_v1\}

_Share a private connector to the current workspace._

Transfers ownership of a private user-owned connector to the current workspace, making it available to all workspace members. The creator can later revert this via the unshare endpoint. Any authentication flows that rely on the original owner's identity (e.g. OAuth on-behalf-of) will be affected and must be reconfigured after sharing. Only the connector's creator can call this endpoint. Requires the ShareConnectorToWorkspace workspace permission.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.connectors.share({
    connectorId: "cf748b50-632b-46d6-98c3-b015086cb194",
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

    res = mistral.beta.connectors.share(connector_id="cf748b50-632b-46d6-98c3-b015086cb194")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/connectors/{connector_id}/share \
 -X PUT \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-connector_share_v1_parameters\}

###### connector_id \{#operation-connector_share_v1_parameters_connector_id\}

#### Responses Examples \{#operation-connector_share_v1_responses-examples\}

200

```json
{
  "message": "ipsum eiusmod"
}
```

#### Responses \{#operation-connector_share_v1_responses\}

200

Successful Response

###### message \{#operation-connector_share_v1_responses_200_application-json_message\}

### <b>DELETE</b> /v1/connectors/\{connector\_id\}/share \{#operation-connector_unshare_v1\}

_Unshare a connector from the current workspace._

Reverts a workspace-shared connector back to a private, creator-owned connector. Workspace-scoped connections and other members' connections are removed; the creator's own connection is preserved. Only the connector's creator can call this endpoint. Requires the ShareConnectorToWorkspace workspace permission.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.connectors.unshare({
    connectorId: "d5bd99ac-c46d-43bb-835c-cb4833bf101d",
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

    res = mistral.beta.connectors.unshare(connector_id="d5bd99ac-c46d-43bb-835c-cb4833bf101d")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/connectors/{connector_id}/share \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-connector_unshare_v1_parameters\}

###### connector_id \{#operation-connector_unshare_v1_parameters_connector_id\}

#### Responses Examples \{#operation-connector_unshare_v1_responses-examples\}

200

```json
{
  "message": "ipsum eiusmod"
}
```

#### Responses \{#operation-connector_unshare_v1_responses\}

200

Successful Response

###### message \{#operation-connector_unshare_v1_responses_200_application-json_message\}

### <b>PUT</b> /v1/connectors/\{connector\_id\}/organization/share \{#operation-connector_share_to_organization_v1\}

_Share a connector to the current organization._

Transfers ownership of a private user-owned connector to the current organization, making it available to all organization members. The creator can later revert this via the unshare endpoint. Any authentication flows that rely on the original owner's identity (e.g. OAuth on-behalf-of) will be affected and must be reconfigured after sharing. Requires the ShareConnectorToOrg organization permission.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.connectors.shareToOrganization({
    connectorId: "9dc7017e-ae2f-451c-9b03-623aab4aecde",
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

    res = mistral.beta.connectors.share_to_organization(connector_id="9dc7017e-ae2f-451c-9b03-623aab4aecde")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/connectors/{connector_id}/organization/share \
 -X PUT \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-connector_share_to_organization_v1_parameters\}

###### connector_id \{#operation-connector_share_to_organization_v1_parameters_connector_id\}

#### Responses Examples \{#operation-connector_share_to_organization_v1_responses-examples\}

200

```json
{
  "message": "ipsum eiusmod"
}
```

#### Responses \{#operation-connector_share_to_organization_v1_responses\}

200

Successful Response

###### message \{#operation-connector_share_to_organization_v1_responses_200_application-json_message\}

### <b>DELETE</b> /v1/connectors/\{connector\_id\}/organization/share \{#operation-connector_unshare_from_organization_v1\}

_Unshare a connector from the current organization._

Reverts an organization-shared connector back to a private, creator-owned connector. Organization-scoped connections and other members' connections are removed; the creator's own connection is preserved. Requires the ShareConnectorToOrg organization permission.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.connectors.unshareFromOrganization({
    connectorId: "def26f6b-c03a-4deb-9726-3771c1dd3388",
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

    res = mistral.beta.connectors.unshare_from_organization(connector_id="def26f6b-c03a-4deb-9726-3771c1dd3388")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/connectors/{connector_id}/organization/share \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-connector_unshare_from_organization_v1_parameters\}

###### connector_id \{#operation-connector_unshare_from_organization_v1_parameters_connector_id\}

#### Responses Examples \{#operation-connector_unshare_from_organization_v1_responses-examples\}

200

```json
{
  "message": "ipsum eiusmod"
}
```

#### Responses \{#operation-connector_unshare_from_organization_v1_responses\}

200

Successful Response

###### message \{#operation-connector_unshare_from_organization_v1_responses_200_application-json_message\}

### <b>POST</b> /v1/connectors/\{connector\_id\}/\{consumer\_scope\}/activate \{#operation-connector_activate_for_consumer_v1\}

_Activate a connector for the given consumer (organization, workspace, user)._

Enable a connector for the consumer.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.connectors.activateForConsumer({
    connectorId: "1637d954-8ef0-4080-9228-89d4c05c915f",
    consumerScope: "workspace",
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

    res = mistral.beta.connectors.activate_for_consumer(connector_id="1637d954-8ef0-4080-9228-89d4c05c915f", consumer_scope="workspace")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/connectors/{connector_id}/{consumer_scope}/activate \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-connector_activate_for_consumer_v1_parameters\}

###### connector_id \{#operation-connector_activate_for_consumer_v1_parameters_connector_id\}

###### consumer_scope \{#operation-connector_activate_for_consumer_v1_parameters_consumer_scope\}

#### Responses Examples \{#operation-connector_activate_for_consumer_v1_responses-examples\}

200

```json
{
  "message": "ipsum eiusmod"
}
```

#### Responses \{#operation-connector_activate_for_consumer_v1_responses\}

200

Successful Response

###### message \{#operation-connector_activate_for_consumer_v1_responses_200_application-json_message\}

### <b>POST</b> /v1/connectors/\{connector\_id\}/\{consumer\_scope\}/deactivate \{#operation-connector_deactivate_for_consumer_v1\}

_Deactivate a connector for the current consumer (at organization, workspace or user level)._

Disable a connector for the calling consumer only.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.connectors.deactivateForConsumer({
    connectorId: "1266a170-0379-4b3f-9305-d10fd2a83d29",
    consumerScope: "workspace",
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

    res = mistral.beta.connectors.deactivate_for_consumer(connector_id="1266a170-0379-4b3f-9305-d10fd2a83d29", consumer_scope="workspace")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/connectors/{connector_id}/{consumer_scope}/deactivate \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-connector_deactivate_for_consumer_v1_parameters\}

###### connector_id \{#operation-connector_deactivate_for_consumer_v1_parameters_connector_id\}

###### consumer_scope \{#operation-connector_deactivate_for_consumer_v1_parameters_consumer_scope\}

#### Responses Examples \{#operation-connector_deactivate_for_consumer_v1_responses-examples\}

200

```json
{
  "message": "ipsum eiusmod"
}
```

#### Responses \{#operation-connector_deactivate_for_consumer_v1_responses\}

200

Successful Response

###### message \{#operation-connector_deactivate_for_consumer_v1_responses_200_application-json_message\}

### <b>POST</b> /v1/connectors/\{connector\_id\_or\_name\}/tools/\{tool\_name\}/call \{#operation-connector_call_tool_v1\}

_Call Connector Tool_

Call a tool on an MCP connector.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.connectors.callTool({
    toolName: "<value>",
    connectorIdOrName: "<value>",
    connectorCallToolRequest: {},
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

    res = mistral.beta.connectors.call_tool(tool_name="<value>", connector_id_or_name="<value>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}/tools/{tool_name}/call \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Parameters \{#operation-connector_call_tool_v1_parameters\}

###### tool_name \{#operation-connector_call_tool_v1_parameters_tool_name\}

###### connector_id_or_name \{#operation-connector_call_tool_v1_parameters_connector_id_or_name\}

###### credentials_name \{#operation-connector_call_tool_v1_parameters_credentials_name\}

#### Request Example \{#operation-connector_call_tool_v1_request-examples\}

```json
{}
```

#### Request Body \{#operation-connector_call_tool_v1_request\}

Request body for calling an MCP tool.

###### arguments \{#operation-connector_call_tool_v1_request_arguments\}

#### Responses Examples \{#operation-connector_call_tool_v1_responses-examples\}

200

```json
{
  "content": [
    {
      "text": "ipsum eiusmod"
    }
  ]
}
```

#### Responses \{#operation-connector_call_tool_v1_responses\}

200

Successful Response

###### AdditionalProperties \{#operation-connector_call_tool_v1_responses_200_application-json_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-connector_call_tool_v1_responses_200_application-json_content\}

##### TextContent \{#operation-connector_call_tool_v1_responses_200_application-json_content_textcontent\}

Text provided to or from an LLM.

###### _meta \{#operation-connector_call_tool_v1_responses_200_application-json_content_textcontent__meta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### annotations \{#operation-connector_call_tool_v1_responses_200_application-json_content_textcontent_annotations\}

Optional annotations the client can use to inform how objects are used or displayed.

##### Annotations \{#operation-connector_call_tool_v1_responses_200_application-json_content_textcontent_annotations_annotations\}

Optional annotations the client can use to inform how objects are used or displayed.

###### audience \{#operation-connector_call_tool_v1_responses_200_application-json_content_textcontent_annotations_annotations_audience\}

###### lastModified \{#operation-connector_call_tool_v1_responses_200_application-json_content_textcontent_annotations_annotations_lastmodified\}

###### priority \{#operation-connector_call_tool_v1_responses_200_application-json_content_textcontent_annotations_annotations_priority\}

###### text \{#operation-connector_call_tool_v1_responses_200_application-json_content_textcontent_text\}

###### type \{#operation-connector_call_tool_v1_responses_200_application-json_content_textcontent_type\}

_Default Value:_ `"text"`

##### ImageContent \{#operation-connector_call_tool_v1_responses_200_application-json_content_imagecontent\}

An image provided to or from an LLM.

###### _meta \{#operation-connector_call_tool_v1_responses_200_application-json_content_imagecontent__meta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### annotations \{#operation-connector_call_tool_v1_responses_200_application-json_content_imagecontent_annotations\}

Optional annotations the client can use to inform how objects are used or displayed.

##### Annotations \{#operation-connector_call_tool_v1_responses_200_application-json_content_imagecontent_annotations_annotations\}

Optional annotations the client can use to inform how objects are used or displayed.

###### audience \{#operation-connector_call_tool_v1_responses_200_application-json_content_imagecontent_annotations_annotations_audience\}

###### lastModified \{#operation-connector_call_tool_v1_responses_200_application-json_content_imagecontent_annotations_annotations_lastmodified\}

###### priority \{#operation-connector_call_tool_v1_responses_200_application-json_content_imagecontent_annotations_annotations_priority\}

###### data \{#operation-connector_call_tool_v1_responses_200_application-json_content_imagecontent_data\}

###### mimeType \{#operation-connector_call_tool_v1_responses_200_application-json_content_imagecontent_mimetype\}

###### type \{#operation-connector_call_tool_v1_responses_200_application-json_content_imagecontent_type\}

_Default Value:_ `"image"`

##### AudioContent \{#operation-connector_call_tool_v1_responses_200_application-json_content_audiocontent\}

Audio provided to or from an LLM.

###### _meta \{#operation-connector_call_tool_v1_responses_200_application-json_content_audiocontent__meta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### annotations \{#operation-connector_call_tool_v1_responses_200_application-json_content_audiocontent_annotations\}

Optional annotations the client can use to inform how objects are used or displayed.

##### Annotations \{#operation-connector_call_tool_v1_responses_200_application-json_content_audiocontent_annotations_annotations\}

Optional annotations the client can use to inform how objects are used or displayed.

###### audience \{#operation-connector_call_tool_v1_responses_200_application-json_content_audiocontent_annotations_annotations_audience\}

###### lastModified \{#operation-connector_call_tool_v1_responses_200_application-json_content_audiocontent_annotations_annotations_lastmodified\}

###### priority \{#operation-connector_call_tool_v1_responses_200_application-json_content_audiocontent_annotations_annotations_priority\}

###### data \{#operation-connector_call_tool_v1_responses_200_application-json_content_audiocontent_data\}

###### mimeType \{#operation-connector_call_tool_v1_responses_200_application-json_content_audiocontent_mimetype\}

###### type \{#operation-connector_call_tool_v1_responses_200_application-json_content_audiocontent_type\}

_Default Value:_ `"audio"`

##### ResourceLink \{#operation-connector_call_tool_v1_responses_200_application-json_content_resourcelink\}

A resource that the server is capable of reading, included in a prompt or tool call result.

Note: resource links returned by tools are not guaranteed to appear in the results of `resources/list` requests.

###### _meta \{#operation-connector_call_tool_v1_responses_200_application-json_content_resourcelink__meta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### annotations \{#operation-connector_call_tool_v1_responses_200_application-json_content_resourcelink_annotations\}

Optional annotations the client can use to inform how objects are used or displayed.

##### Annotations \{#operation-connector_call_tool_v1_responses_200_application-json_content_resourcelink_annotations_annotations\}

Optional annotations the client can use to inform how objects are used or displayed.

###### audience \{#operation-connector_call_tool_v1_responses_200_application-json_content_resourcelink_annotations_annotations_audience\}

###### lastModified \{#operation-connector_call_tool_v1_responses_200_application-json_content_resourcelink_annotations_annotations_lastmodified\}

###### priority \{#operation-connector_call_tool_v1_responses_200_application-json_content_resourcelink_annotations_annotations_priority\}

###### description \{#operation-connector_call_tool_v1_responses_200_application-json_content_resourcelink_description\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### icons \{#operation-connector_call_tool_v1_responses_200_application-json_content_resourcelink_icons\}

##### MCPServerIcon \{#operation-connector_call_tool_v1_responses_200_application-json_content_resourcelink_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_call_tool_v1_responses_200_application-json_content_resourcelink_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_call_tool_v1_responses_200_application-json_content_resourcelink_icons_mcpservericon_sizes\}

###### src \{#operation-connector_call_tool_v1_responses_200_application-json_content_resourcelink_icons_mcpservericon_src\}

###### theme \{#operation-connector_call_tool_v1_responses_200_application-json_content_resourcelink_icons_mcpservericon_theme\}

###### mimeType \{#operation-connector_call_tool_v1_responses_200_application-json_content_resourcelink_mimetype\}

###### name \{#operation-connector_call_tool_v1_responses_200_application-json_content_resourcelink_name\}

###### size \{#operation-connector_call_tool_v1_responses_200_application-json_content_resourcelink_size\}

###### title \{#operation-connector_call_tool_v1_responses_200_application-json_content_resourcelink_title\}

###### type \{#operation-connector_call_tool_v1_responses_200_application-json_content_resourcelink_type\}

_Default Value:_ `"resource_link"`

###### uri \{#operation-connector_call_tool_v1_responses_200_application-json_content_resourcelink_uri\}

##### EmbeddedResource \{#operation-connector_call_tool_v1_responses_200_application-json_content_embeddedresource\}

The contents of a resource, embedded into a prompt or tool call result.

It is up to the client how best to render embedded resources for the benefit
of the LLM and/or the user.

###### _meta \{#operation-connector_call_tool_v1_responses_200_application-json_content_embeddedresource__meta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### annotations \{#operation-connector_call_tool_v1_responses_200_application-json_content_embeddedresource_annotations\}

Optional annotations the client can use to inform how objects are used or displayed.

##### Annotations \{#operation-connector_call_tool_v1_responses_200_application-json_content_embeddedresource_annotations_annotations\}

Optional annotations the client can use to inform how objects are used or displayed.

###### audience \{#operation-connector_call_tool_v1_responses_200_application-json_content_embeddedresource_annotations_annotations_audience\}

###### lastModified \{#operation-connector_call_tool_v1_responses_200_application-json_content_embeddedresource_annotations_annotations_lastmodified\}

###### priority \{#operation-connector_call_tool_v1_responses_200_application-json_content_embeddedresource_annotations_annotations_priority\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### resource \{#operation-connector_call_tool_v1_responses_200_application-json_content_embeddedresource_resource\}

##### TextResourceContents \{#operation-connector_call_tool_v1_responses_200_application-json_content_embeddedresource_resource_textresourcecontents\}

Text contents of a resource.

###### _meta \{#operation-connector_call_tool_v1_responses_200_application-json_content_embeddedresource_resource_textresourcecontents__meta\}

###### mimeType \{#operation-connector_call_tool_v1_responses_200_application-json_content_embeddedresource_resource_textresourcecontents_mimetype\}

###### text \{#operation-connector_call_tool_v1_responses_200_application-json_content_embeddedresource_resource_textresourcecontents_text\}

###### uri \{#operation-connector_call_tool_v1_responses_200_application-json_content_embeddedresource_resource_textresourcecontents_uri\}

##### BlobResourceContents \{#operation-connector_call_tool_v1_responses_200_application-json_content_embeddedresource_resource_blobresourcecontents\}

Binary contents of a resource.

###### _meta \{#operation-connector_call_tool_v1_responses_200_application-json_content_embeddedresource_resource_blobresourcecontents__meta\}

###### blob \{#operation-connector_call_tool_v1_responses_200_application-json_content_embeddedresource_resource_blobresourcecontents_blob\}

###### mimeType \{#operation-connector_call_tool_v1_responses_200_application-json_content_embeddedresource_resource_blobresourcecontents_mimetype\}

###### uri \{#operation-connector_call_tool_v1_responses_200_application-json_content_embeddedresource_resource_blobresourcecontents_uri\}

###### type \{#operation-connector_call_tool_v1_responses_200_application-json_content_embeddedresource_type\}

_Default Value:_ `"resource"`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### metadata \{#operation-connector_call_tool_v1_responses_200_application-json_metadata\}

Metadata wrapper for MCP tool call responses.

Nests MCP-specific fields under `mcp_meta` to avoid collisions with other
metadata keys (e.g. `tool_call_result`) in Harmattan's streaming deltas.

##### ConnectorToolCallMetadata \{#operation-connector_call_tool_v1_responses_200_application-json_metadata_connectortoolcallmetadata\}

Metadata wrapper for MCP tool call responses.

Nests MCP-specific fields under `mcp_meta` to avoid collisions with other
metadata keys (e.g. `tool_call_result`) in Harmattan's streaming deltas.

###### AdditionalProperties \{#operation-connector_call_tool_v1_responses_200_application-json_metadata_connectortoolcallmetadata_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### mcp_meta \{#operation-connector_call_tool_v1_responses_200_application-json_metadata_connectortoolcallmetadata_mcp_meta\}

MCP-specific result metadata (isError, structuredContent, _meta).

##### ConnectorToolResultMetadata \{#operation-connector_call_tool_v1_responses_200_application-json_metadata_connectortoolcallmetadata_mcp_meta_connectortoolresultmetadata\}

MCP-specific result metadata (isError, structuredContent, _meta).

###### AdditionalProperties \{#operation-connector_call_tool_v1_responses_200_application-json_metadata_connectortoolcallmetadata_mcp_meta_connectortoolresultmetadata_additionalproperties\}

###### _meta \{#operation-connector_call_tool_v1_responses_200_application-json_metadata_connectortoolcallmetadata_mcp_meta_connectortoolresultmetadata__meta\}

###### isError \{#operation-connector_call_tool_v1_responses_200_application-json_metadata_connectortoolcallmetadata_mcp_meta_connectortoolresultmetadata_iserror\}

_Default Value:_ `false`

###### structuredContent \{#operation-connector_call_tool_v1_responses_200_application-json_metadata_connectortoolcallmetadata_mcp_meta_connectortoolresultmetadata_structuredcontent\}

### <b>GET</b> /v1/connectors/\{connector\_id\_or\_name\}/tools \{#operation-connector_list_tools_v1\}

_List tools for a connector._

List all tools available for an MCP connector.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.connectors.listTools({
    connectorIdOrName: "<value>",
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

    res = mistral.beta.connectors.list_tools(connector_id_or_name="<value>", page_size=100, refresh=False, pretty=False)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}/tools \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-connector_list_tools_v1_parameters\}

###### connector_id_or_name \{#operation-connector_list_tools_v1_parameters_connector_id_or_name\}

###### page_size \{#operation-connector_list_tools_v1_parameters_page_size\}

###### refresh \{#operation-connector_list_tools_v1_parameters_refresh\}

###### pretty \{#operation-connector_list_tools_v1_parameters_pretty\}

Return a simplified payload with only name, description, annotations, and a compact inputSchema.

###### credentials_name \{#operation-connector_list_tools_v1_parameters_credentials_name\}

#### Responses Examples \{#operation-connector_list_tools_v1_responses-examples\}

200

```json
[
  {
    "inputSchema": [
      null
    ],
    "name": "ipsum eiusmod"
  }
]
```

#### Responses \{#operation-connector_list_tools_v1_responses\}

200

<FrontMatterDisplayType
/>

Successful Response

##### MCPTool \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool\}

###### AdditionalProperties \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### _meta \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool__meta\}

Typed _meta for MCP tools.

Only the 'ui' field is typed. Other fields are allowed via extra="allow".

##### MCPToolMeta \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool__meta_mcptoolmeta\}

Typed _meta for MCP tools.

Only the 'ui' field is typed. Other fields are allowed via extra="allow".

###### AdditionalProperties \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool__meta_mcptoolmeta_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### ai.mistral/turbine \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool__meta_mcptoolmeta_ai.mistral/turbine\}

##### TurbineToolMeta \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### locale \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale\}

##### TurbineToolLocale \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale\}

###### description \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_description\}

###### done_description \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_done_description\}

###### name \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_name\}

###### usage_sentence \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_usage_sentence\}

###### working_description \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_working_description\}

###### private_execution \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_private_execution\}

###### timeout \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_timeout\}

###### tool_type \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_tool_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### ui \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool__meta_mcptoolmeta_ui\}

UI metadata for tools that reference UI resources.

##### MCPUIToolMeta \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool__meta_mcptoolmeta_ui_mcpuitoolmeta\}

UI metadata for tools that reference UI resources.

###### AdditionalProperties \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool__meta_mcptoolmeta_ui_mcpuitoolmeta_additionalproperties\}

###### resourceUri \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool__meta_mcptoolmeta_ui_mcpuitoolmeta_resourceuri\}

###### visibility \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool__meta_mcptoolmeta_ui_mcpuitoolmeta_visibility\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### annotations \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool_annotations\}

Additional properties describing a Tool to clients.

NOTE: all properties in ToolAnnotations are **hints**.
They are not guaranteed to provide a faithful description of
tool behavior (including descriptive properties like `title`).

Clients should never make tool use decisions based on ToolAnnotations
received from untrusted servers.

##### ToolAnnotations \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool_annotations_toolannotations\}

Additional properties describing a Tool to clients.

NOTE: all properties in ToolAnnotations are **hints**.
They are not guaranteed to provide a faithful description of
tool behavior (including descriptive properties like `title`).

Clients should never make tool use decisions based on ToolAnnotations
received from untrusted servers.

###### destructiveHint \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool_annotations_toolannotations_destructivehint\}

###### idempotentHint \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool_annotations_toolannotations_idempotenthint\}

###### openWorldHint \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool_annotations_toolannotations_openworldhint\}

###### readOnlyHint \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool_annotations_toolannotations_readonlyhint\}

###### title \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool_annotations_toolannotations_title\}

###### description \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool_description\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### execution \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool_execution\}

Execution-related properties for a tool (2025-11-25 only).

##### ToolExecution \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool_execution_toolexecution\}

Execution-related properties for a tool (2025-11-25 only).

###### taskSupport \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool_execution_toolexecution_tasksupport\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### icons \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool_icons\}

##### MCPServerIcon \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool_icons_mcpservericon_sizes\}

###### src \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool_icons_mcpservericon_src\}

###### theme \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool_icons_mcpservericon_theme\}

###### inputSchema \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool_inputschema\}

###### name \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool_name\}

###### outputSchema \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool_outputschema\}

###### title \{#operation-connector_list_tools_v1_responses_200_application-json_mcptool_title\}

### <b>GET</b> /v1/connectors/\{connector\_id\_or\_name\}/authentication\_methods \{#operation-connector_get_authentication_methods_v1\}

_Get authentication methods for a connector._

Get the authentication schema for a connector. Returns the list of supported authentication methods and their required headers.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.connectors.getAuthenticationMethods({
    connectorIdOrName: "<value>",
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

    res = mistral.beta.connectors.get_authentication_methods(connector_id_or_name="<value>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}/authentication_methods \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-connector_get_authentication_methods_v1_parameters\}

###### connector_id_or_name \{#operation-connector_get_authentication_methods_v1_parameters_connector_id_or_name\}

#### Responses Examples \{#operation-connector_get_authentication_methods_v1_responses-examples\}

200

```json
null
```

#### Responses \{#operation-connector_get_authentication_methods_v1_responses\}

200

<FrontMatterDisplayType
/>

Successful Response

##### PublicAuthenticationMethod \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod\}

Public view of an authentication method, without secrets.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### global_headers \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_global_headers\}

##### GlobalHeaderValue \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_global_headers_globalheadervalue\}

Value of a connector-wide header. ``value`` is plaintext in memory so create
round-trips and encryption-at-rest keep the real value; secrets are redacted only
on JSON serialization (API responses).

###### is_secret \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_global_headers_globalheadervalue_is_secret\}

_Default Value:_ `true`

###### value \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_global_headers_globalheadervalue_value\}

###### grant_type \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_grant_type\}

###### has_default_credentials \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_has_default_credentials\}

Deprecated: we removed the concept of connector level default credentials. Always false.

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_headers\}

##### ConnectorAuthenticationHeader \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_headers_connectorauthenticationheader\}

###### is_required \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_headers_connectorauthenticationheader_is_required\}

_Default Value:_ `true`

###### is_secret \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_headers_connectorauthenticationheader_is_secret\}

_Default Value:_ `true`

###### name \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_headers_connectorauthenticationheader_name\}

###### method_type \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_method_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### oauth2_server_metadata \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_oauth2_server_metadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

##### ExtendedOAuthServerMetadata \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

###### authorization_endpoint \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_endpoint\}

###### authorization_grant_profiles_supported \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_grant_profiles_supported\}

###### authorization_response_iss_parameter_supported \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_response_iss_parameter_supported\}

###### client_id_metadata_document_supported \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_client_id_metadata_document_supported\}

###### code_challenge_methods_supported \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_code_challenge_methods_supported\}

###### grant_types_supported \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_grant_types_supported\}

###### introspection_endpoint \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint\}

###### introspection_endpoint_auth_methods_supported \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_methods_supported\}

###### introspection_endpoint_auth_signing_alg_values_supported \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_signing_alg_values_supported\}

###### issuer \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_issuer\}

###### op_policy_uri \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_op_policy_uri\}

###### op_tos_uri \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_op_tos_uri\}

###### registration_endpoint \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_registration_endpoint\}

###### response_modes_supported \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_response_modes_supported\}

###### response_types_supported \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_response_types_supported\}

###### revocation_endpoint \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint\}

###### revocation_endpoint_auth_methods_supported \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_methods_supported\}

###### revocation_endpoint_auth_signing_alg_values_supported \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_signing_alg_values_supported\}

###### scopes_supported \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_scopes_supported\}

###### service_documentation \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_service_documentation\}

###### token_endpoint \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint\}

###### token_endpoint_auth_methods_supported \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_methods_supported\}

###### token_endpoint_auth_signing_alg_values_supported \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_signing_alg_values_supported\}

###### ui_locales_supported \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_ui_locales_supported\}

###### x_resource_url \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_x_resource_url\}

###### x_scope \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_x_scope\}

###### x_source \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_x_source\}

How a connector's OAuth server metadata was obtained.

###### token_endpoint_auth_method \{#operation-connector_get_authentication_methods_v1_responses_200_application-json_publicauthenticationmethod_token_endpoint_auth_method\}

### <b>GET</b> /v1/connectors/\{connector\_id\_or\_name\}/organization/credentials \{#operation-connector_list_organization_credentials_v1\}

_List organization credentials for a connector._

List all credentials configured at the organization level for a given connector.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.connectors.listOrganizationCredentials({
    connectorIdOrName: "<value>",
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

    res = mistral.beta.connectors.list_organization_credentials(connector_id_or_name="<value>", fetch_default=False)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}/organization/credentials \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-connector_list_organization_credentials_v1_parameters\}

###### connector_id_or_name \{#operation-connector_list_organization_credentials_v1_parameters_connector_id_or_name\}

###### auth_type \{#operation-connector_list_organization_credentials_v1_parameters_auth_type\}

###### fetch_default \{#operation-connector_list_organization_credentials_v1_parameters_fetch_default\}

#### Responses Examples \{#operation-connector_list_organization_credentials_v1_responses-examples\}

200

```json
{
  "credentials": null
}
```

#### Responses \{#operation-connector_list_organization_credentials_v1_responses\}

200

Successful Response

###### connector_preset_credentials_for_auth \{#operation-connector_list_organization_credentials_v1_responses_200_application-json_connector_preset_credentials_for_auth\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### credentials \{#operation-connector_list_organization_credentials_v1_responses_200_application-json_credentials\}

##### AuthenticationConfiguration \{#operation-connector_list_organization_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration\}

###### authentication_type \{#operation-connector_list_organization_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_authentication_type\}

###### creator_id \{#operation-connector_list_organization_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_creator_id\}

###### is_default \{#operation-connector_list_organization_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_is_default\}

_Default Value:_ `false`

###### name \{#operation-connector_list_organization_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_name\}

###### scope \{#operation-connector_list_organization_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_scope\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### status \{#operation-connector_list_organization_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_status\}

##### CredentialsStatus \{#operation-connector_list_organization_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_status_credentialsstatus\}

###### error_http_code \{#operation-connector_list_organization_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_status_credentialsstatus_error_http_code\}

HTTP status codes and reason phrases

Status codes from the following RFCs are all observed:

* RFC 7231: Hypertext Transfer Protocol (HTTP/1.1), obsoletes 2616
* RFC 6585: Additional HTTP Status Codes
* RFC 3229: Delta encoding in HTTP
* RFC 4918: HTTP Extensions for WebDAV, obsoletes 2518
* RFC 5842: Binding Extensions to WebDAV
* RFC 7238: Permanent Redirect
* RFC 2295: Transparent Content Negotiation in HTTP
* RFC 2774: An HTTP Extension Framework
* RFC 7725: An HTTP Status Code to Report Legal Obstacles
* RFC 7540: Hypertext Transfer Protocol Version 2 (HTTP/2)
* RFC 2324: Hyper Text Coffee Pot Control Protocol (HTCPCP/1.0)
* RFC 8297: An HTTP Status Code for Indicating Hints
* RFC 8470: Using Early Data in HTTP

###### error_message \{#operation-connector_list_organization_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_status_credentialsstatus_error_message\}

###### last_checked_at \{#operation-connector_list_organization_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_status_credentialsstatus_last_checked_at\}

###### status_type \{#operation-connector_list_organization_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_status_credentialsstatus_status_type\}

###### title \{#operation-connector_list_organization_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_title\}

### <b>GET</b> /v1/connectors/\{connector\_id\_or\_name\}/workspace/credentials \{#operation-connector_list_workspace_credentials_v1\}

_List workspace credentials for a connector._

List all credentials configured at the workspace level for a given connector.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.connectors.listWorkspaceCredentials({
    connectorIdOrName: "<value>",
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

    res = mistral.beta.connectors.list_workspace_credentials(connector_id_or_name="<value>", fetch_default=False)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}/workspace/credentials \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-connector_list_workspace_credentials_v1_parameters\}

###### connector_id_or_name \{#operation-connector_list_workspace_credentials_v1_parameters_connector_id_or_name\}

###### auth_type \{#operation-connector_list_workspace_credentials_v1_parameters_auth_type\}

###### fetch_default \{#operation-connector_list_workspace_credentials_v1_parameters_fetch_default\}

#### Responses Examples \{#operation-connector_list_workspace_credentials_v1_responses-examples\}

200

```json
{
  "credentials": null
}
```

#### Responses \{#operation-connector_list_workspace_credentials_v1_responses\}

200

Successful Response

###### connector_preset_credentials_for_auth \{#operation-connector_list_workspace_credentials_v1_responses_200_application-json_connector_preset_credentials_for_auth\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### credentials \{#operation-connector_list_workspace_credentials_v1_responses_200_application-json_credentials\}

##### AuthenticationConfiguration \{#operation-connector_list_workspace_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration\}

###### authentication_type \{#operation-connector_list_workspace_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_authentication_type\}

###### creator_id \{#operation-connector_list_workspace_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_creator_id\}

###### is_default \{#operation-connector_list_workspace_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_is_default\}

_Default Value:_ `false`

###### name \{#operation-connector_list_workspace_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_name\}

###### scope \{#operation-connector_list_workspace_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_scope\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### status \{#operation-connector_list_workspace_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_status\}

##### CredentialsStatus \{#operation-connector_list_workspace_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_status_credentialsstatus\}

###### error_http_code \{#operation-connector_list_workspace_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_status_credentialsstatus_error_http_code\}

HTTP status codes and reason phrases

Status codes from the following RFCs are all observed:

* RFC 7231: Hypertext Transfer Protocol (HTTP/1.1), obsoletes 2616
* RFC 6585: Additional HTTP Status Codes
* RFC 3229: Delta encoding in HTTP
* RFC 4918: HTTP Extensions for WebDAV, obsoletes 2518
* RFC 5842: Binding Extensions to WebDAV
* RFC 7238: Permanent Redirect
* RFC 2295: Transparent Content Negotiation in HTTP
* RFC 2774: An HTTP Extension Framework
* RFC 7725: An HTTP Status Code to Report Legal Obstacles
* RFC 7540: Hypertext Transfer Protocol Version 2 (HTTP/2)
* RFC 2324: Hyper Text Coffee Pot Control Protocol (HTCPCP/1.0)
* RFC 8297: An HTTP Status Code for Indicating Hints
* RFC 8470: Using Early Data in HTTP

###### error_message \{#operation-connector_list_workspace_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_status_credentialsstatus_error_message\}

###### last_checked_at \{#operation-connector_list_workspace_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_status_credentialsstatus_last_checked_at\}

###### status_type \{#operation-connector_list_workspace_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_status_credentialsstatus_status_type\}

###### title \{#operation-connector_list_workspace_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_title\}

### <b>GET</b> /v1/connectors/\{connector\_id\_or\_name\}/user/credentials \{#operation-connector_list_user_credentials_v1\}

_List user credentials for a connector._

List all credentials configured at the user level for a given connector.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.connectors.listUserCredentials({
    connectorIdOrName: "<value>",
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

    res = mistral.beta.connectors.list_user_credentials(connector_id_or_name="<value>", fetch_default=False)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}/user/credentials \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-connector_list_user_credentials_v1_parameters\}

###### connector_id_or_name \{#operation-connector_list_user_credentials_v1_parameters_connector_id_or_name\}

###### auth_type \{#operation-connector_list_user_credentials_v1_parameters_auth_type\}

###### fetch_default \{#operation-connector_list_user_credentials_v1_parameters_fetch_default\}

#### Responses Examples \{#operation-connector_list_user_credentials_v1_responses-examples\}

200

```json
{
  "credentials": null
}
```

#### Responses \{#operation-connector_list_user_credentials_v1_responses\}

200

Successful Response

###### connector_preset_credentials_for_auth \{#operation-connector_list_user_credentials_v1_responses_200_application-json_connector_preset_credentials_for_auth\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### credentials \{#operation-connector_list_user_credentials_v1_responses_200_application-json_credentials\}

##### AuthenticationConfiguration \{#operation-connector_list_user_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration\}

###### authentication_type \{#operation-connector_list_user_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_authentication_type\}

###### creator_id \{#operation-connector_list_user_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_creator_id\}

###### is_default \{#operation-connector_list_user_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_is_default\}

_Default Value:_ `false`

###### name \{#operation-connector_list_user_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_name\}

###### scope \{#operation-connector_list_user_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_scope\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### status \{#operation-connector_list_user_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_status\}

##### CredentialsStatus \{#operation-connector_list_user_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_status_credentialsstatus\}

###### error_http_code \{#operation-connector_list_user_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_status_credentialsstatus_error_http_code\}

HTTP status codes and reason phrases

Status codes from the following RFCs are all observed:

* RFC 7231: Hypertext Transfer Protocol (HTTP/1.1), obsoletes 2616
* RFC 6585: Additional HTTP Status Codes
* RFC 3229: Delta encoding in HTTP
* RFC 4918: HTTP Extensions for WebDAV, obsoletes 2518
* RFC 5842: Binding Extensions to WebDAV
* RFC 7238: Permanent Redirect
* RFC 2295: Transparent Content Negotiation in HTTP
* RFC 2774: An HTTP Extension Framework
* RFC 7725: An HTTP Status Code to Report Legal Obstacles
* RFC 7540: Hypertext Transfer Protocol Version 2 (HTTP/2)
* RFC 2324: Hyper Text Coffee Pot Control Protocol (HTCPCP/1.0)
* RFC 8297: An HTTP Status Code for Indicating Hints
* RFC 8470: Using Early Data in HTTP

###### error_message \{#operation-connector_list_user_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_status_credentialsstatus_error_message\}

###### last_checked_at \{#operation-connector_list_user_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_status_credentialsstatus_last_checked_at\}

###### status_type \{#operation-connector_list_user_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_status_credentialsstatus_status_type\}

###### title \{#operation-connector_list_user_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration_title\}

### <b>DELETE</b> /v1/connectors/\{connector\_id\_or\_name\}/user/credentials \{#operation-connector_delete_all_user_credentials_v1\}

_Delete all user credentials for a connector._

Delete all credentials configured at the user level for a given connector.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.connectors.deleteAllUserCredentials({
    connectorIdOrName: "5d332e4a-b496-4634-bfa5-8233e837b143",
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

    res = mistral.beta.connectors.delete_all_user_credentials(connector_id_or_name="5d332e4a-b496-4634-bfa5-8233e837b143")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}/user/credentials \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-connector_delete_all_user_credentials_v1_parameters\}

###### connector_id_or_name \{#operation-connector_delete_all_user_credentials_v1_parameters_connector_id_or_name\}

#### Responses Examples \{#operation-connector_delete_all_user_credentials_v1_responses-examples\}

200

```json
{
  "message": "ipsum eiusmod"
}
```

#### Responses \{#operation-connector_delete_all_user_credentials_v1_responses\}

200

Successful Response

###### message \{#operation-connector_delete_all_user_credentials_v1_responses_200_application-json_message\}

### <b>POST</b> /v1/connectors/\{connector\_id\_or\_name\}/\{consumer\_scope\}/credentials \{#operation-connector_create_credentials_v1\}

_Create consumer credentials for a connector._

Create consumer credentials for a given connector and consumer scope (workspace, user)

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.connectors.createCredentials({
    connectorIdOrName: "b7170011-bca4-40c2-8f3d-4f646a544062",
    consumerScope: "organization",
    credentialsCreateOrUpdate: {
      name: "<value>",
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

    res = mistral.beta.connectors.create_credentials(connector_id_or_name="b7170011-bca4-40c2-8f3d-4f646a544062", consumer_scope="organization", name="<value>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}/{consumer_scope}/credentials \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "name": "ipsum eiusmod"
}'
```

#### Parameters \{#operation-connector_create_credentials_v1_parameters\}

###### connector_id_or_name \{#operation-connector_create_credentials_v1_parameters_connector_id_or_name\}

###### consumer_scope \{#operation-connector_create_credentials_v1_parameters_consumer_scope\}

#### Request Example \{#operation-connector_create_credentials_v1_request-examples\}

```json
{
  "name": "ipsum eiusmod"
}
```

#### Request Body \{#operation-connector_create_credentials_v1_request\}

Request to create or update credentials for a connector.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### credentials \{#operation-connector_create_credentials_v1_request_credentials\}

The credential data (headers, query_params, bearer_token, or OAuth2 client credentials).

##### ConnectionCredentialsInput \{#operation-connector_create_credentials_v1_request_credentials_connectioncredentialsinput\}

The credential data (headers, query_params, bearer_token, or OAuth2 client credentials).

###### bearer_token \{#operation-connector_create_credentials_v1_request_credentials_connectioncredentialsinput_bearer_token\}

###### headers \{#operation-connector_create_credentials_v1_request_credentials_connectioncredentialsinput_headers\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### oauth \{#operation-connector_create_credentials_v1_request_credentials_connectioncredentialsinput_oauth\}

##### OAuth2ClientCredentialsInput \{#operation-connector_create_credentials_v1_request_credentials_connectioncredentialsinput_oauth_oauth2clientcredentialsinput\}

###### client_certificate \{#operation-connector_create_credentials_v1_request_credentials_connectioncredentialsinput_oauth_oauth2clientcredentialsinput_client_certificate\}

PEM X.509 certificate registered on the OAuth2 client, for private_key_jwt.

###### client_id \{#operation-connector_create_credentials_v1_request_credentials_connectioncredentialsinput_oauth_oauth2clientcredentialsinput_client_id\}

###### client_private_key \{#operation-connector_create_credentials_v1_request_credentials_connectioncredentialsinput_oauth_oauth2clientcredentialsinput_client_private_key\}

Unencrypted PEM RSA private key matching client_certificate, for private_key_jwt.

###### client_secret \{#operation-connector_create_credentials_v1_request_credentials_connectioncredentialsinput_oauth_oauth2clientcredentialsinput_client_secret\}

###### grant_type \{#operation-connector_create_credentials_v1_request_credentials_connectioncredentialsinput_oauth_oauth2clientcredentialsinput_grant_type\}

###### query_params \{#operation-connector_create_credentials_v1_request_credentials_connectioncredentialsinput_query_params\}

###### is_default \{#operation-connector_create_credentials_v1_request_is_default\}

Controls whether this credential is the default for its auth method. On creation: if no credential exists yet for this auth method, the credential is automatically set as default when is_default is true or omitted; setting is_default to false is rejected because a default must exist. If other credentials already exist, setting is_default to true promotes this credential (demoting the previous default); false or omitted creates it as non-default. On update: true promotes this credential, false is rejected if it is currently the default (promote another credential first), omitted leaves the default status unchanged.

###### name \{#operation-connector_create_credentials_v1_request_name\}

Name of the credentials. Use this name to access or modify your credentials.

###### title \{#operation-connector_create_credentials_v1_request_title\}

Human-readable title for the credentials.

#### Responses Examples \{#operation-connector_create_credentials_v1_responses-examples\}

200

```json
{
  "message": "ipsum eiusmod"
}
```

#### Responses \{#operation-connector_create_credentials_v1_responses\}

200

Successful Response

###### message \{#operation-connector_create_credentials_v1_responses_200_application-json_message\}

### <b>PATCH</b> /v1/connectors/\{connector\_id\_or\_name\}/\{consumer\_scope\}/credentials \{#operation-connector_update_credentials\}

_Create or update consumer credentials for a connector._

Create or update consumer credentials for a given connector.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.connectors.updateCredentials({
    connectorIdOrName: "7b7eceb1-b6c5-44e4-8382-f2bba1886c77",
    consumerScope: "workspace",
    credentialsCreateOrUpdate: {
      name: "<value>",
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

    res = mistral.beta.connectors.update_credentials(connector_id_or_name="7b7eceb1-b6c5-44e4-8382-f2bba1886c77", consumer_scope="workspace", name="<value>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}/{consumer_scope}/credentials \
 -X PATCH \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "name": "ipsum eiusmod"
}'
```

#### Parameters \{#operation-connector_update_credentials_parameters\}

###### connector_id_or_name \{#operation-connector_update_credentials_parameters_connector_id_or_name\}

###### consumer_scope \{#operation-connector_update_credentials_parameters_consumer_scope\}

#### Request Example \{#operation-connector_update_credentials_request-examples\}

```json
{
  "name": "ipsum eiusmod"
}
```

#### Request Body \{#operation-connector_update_credentials_request\}

Request to create or update credentials for a connector.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### credentials \{#operation-connector_update_credentials_request_credentials\}

The credential data (headers, query_params, bearer_token, or OAuth2 client credentials).

##### ConnectionCredentialsInput \{#operation-connector_update_credentials_request_credentials_connectioncredentialsinput\}

The credential data (headers, query_params, bearer_token, or OAuth2 client credentials).

###### bearer_token \{#operation-connector_update_credentials_request_credentials_connectioncredentialsinput_bearer_token\}

###### headers \{#operation-connector_update_credentials_request_credentials_connectioncredentialsinput_headers\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### oauth \{#operation-connector_update_credentials_request_credentials_connectioncredentialsinput_oauth\}

##### OAuth2ClientCredentialsInput \{#operation-connector_update_credentials_request_credentials_connectioncredentialsinput_oauth_oauth2clientcredentialsinput\}

###### client_certificate \{#operation-connector_update_credentials_request_credentials_connectioncredentialsinput_oauth_oauth2clientcredentialsinput_client_certificate\}

PEM X.509 certificate registered on the OAuth2 client, for private_key_jwt.

###### client_id \{#operation-connector_update_credentials_request_credentials_connectioncredentialsinput_oauth_oauth2clientcredentialsinput_client_id\}

###### client_private_key \{#operation-connector_update_credentials_request_credentials_connectioncredentialsinput_oauth_oauth2clientcredentialsinput_client_private_key\}

Unencrypted PEM RSA private key matching client_certificate, for private_key_jwt.

###### client_secret \{#operation-connector_update_credentials_request_credentials_connectioncredentialsinput_oauth_oauth2clientcredentialsinput_client_secret\}

###### grant_type \{#operation-connector_update_credentials_request_credentials_connectioncredentialsinput_oauth_oauth2clientcredentialsinput_grant_type\}

###### query_params \{#operation-connector_update_credentials_request_credentials_connectioncredentialsinput_query_params\}

###### is_default \{#operation-connector_update_credentials_request_is_default\}

Controls whether this credential is the default for its auth method. On creation: if no credential exists yet for this auth method, the credential is automatically set as default when is_default is true or omitted; setting is_default to false is rejected because a default must exist. If other credentials already exist, setting is_default to true promotes this credential (demoting the previous default); false or omitted creates it as non-default. On update: true promotes this credential, false is rejected if it is currently the default (promote another credential first), omitted leaves the default status unchanged.

###### name \{#operation-connector_update_credentials_request_name\}

Name of the credentials. Use this name to access or modify your credentials.

###### title \{#operation-connector_update_credentials_request_title\}

Human-readable title for the credentials.

#### Responses Examples \{#operation-connector_update_credentials_responses-examples\}

200

```json
{
  "message": "ipsum eiusmod"
}
```

#### Responses \{#operation-connector_update_credentials_responses\}

200

Successful Response

###### message \{#operation-connector_update_credentials_responses_200_application-json_message\}

### <b>DELETE</b> /v1/connectors/\{connector\_id\_or\_name\}/\{consumer\_scope\}/credentials/\{credentials\_name\} \{#operation-connector_delete_credentials\}

_Delete credentials for a consumer._

Delete connector credentials for a given consumer.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.connectors.deleteCredentials({
    credentialsName: "<value>",
    connectorIdOrName: "0f7c9a94-b4f7-44d9-aa77-e9f28f561e03",
    consumerScope: "user",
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

    res = mistral.beta.connectors.delete_credentials(credentials_name="<value>", connector_id_or_name="<value>", consumer_scope="user")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}/{consumer_scope}/credentials/{credentials_name} \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-connector_delete_credentials_parameters\}

###### credentials_name \{#operation-connector_delete_credentials_parameters_credentials_name\}

###### connector_id_or_name \{#operation-connector_delete_credentials_parameters_connector_id_or_name\}

###### consumer_scope \{#operation-connector_delete_credentials_parameters_consumer_scope\}

#### Responses Examples \{#operation-connector_delete_credentials_responses-examples\}

200

```json
{
  "message": "ipsum eiusmod"
}
```

#### Responses \{#operation-connector_delete_credentials_responses\}

200

Successful Response

###### message \{#operation-connector_delete_credentials_responses_200_application-json_message\}

### <b>GET</b> /v1/connectors/\{connector\_id\_or\_name\}\#idOrName \{#operation-connector_get_v1\}

_Get a connector._

Get a connector by its ID or name.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.connectors.get({
    connectorIdOrName: "<value>",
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

    res = mistral.beta.connectors.get(connector_id_or_name="<value>", fetch_user_data=False)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}#idOrName \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-connector_get_v1_parameters\}

###### connector_id_or_name \{#operation-connector_get_v1_parameters_connector_id_or_name\}

###### fetch_user_data \{#operation-connector_get_v1_parameters_fetch_user_data\}

Fetch the user-level data associated with the connector (e.g. connection credentials).

#### Responses Examples \{#operation-connector_get_v1_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "description": "ipsum eiusmod",
  "id": "consequat do",
  "modified_at": "2025-10-07T20:56:01.974Z",
  "name": "reprehenderit ut dolore",
  "owner_type": "user",
  "private_tool_execution": false,
  "protocol": "occaecat dolor sit",
  "supports_mcp": false,
  "visibility": "shared_global"
}
```

#### Responses \{#operation-connector_get_v1_responses\}

200

<FrontMatterDisplayType
/>

Successful Response

##### MCPConnector \{#operation-connector_get_v1_responses_200_application-json_mcpconnector\}

###### blocked_by \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_blocked_by\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### connection_credentials \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_credentials\}

##### AuthenticationConfiguration \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_credentials_authenticationconfiguration\}

###### authentication_type \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_credentials_authenticationconfiguration_authentication_type\}

###### creator_id \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_credentials_authenticationconfiguration_creator_id\}

###### is_default \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_credentials_authenticationconfiguration_is_default\}

_Default Value:_ `false`

###### name \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_credentials_authenticationconfiguration_name\}

###### scope \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_credentials_authenticationconfiguration_scope\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### status \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_credentials_authenticationconfiguration_status\}

##### CredentialsStatus \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus\}

###### error_http_code \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus_error_http_code\}

HTTP status codes and reason phrases

Status codes from the following RFCs are all observed:

* RFC 7231: Hypertext Transfer Protocol (HTTP/1.1), obsoletes 2616
* RFC 6585: Additional HTTP Status Codes
* RFC 3229: Delta encoding in HTTP
* RFC 4918: HTTP Extensions for WebDAV, obsoletes 2518
* RFC 5842: Binding Extensions to WebDAV
* RFC 7238: Permanent Redirect
* RFC 2295: Transparent Content Negotiation in HTTP
* RFC 2774: An HTTP Extension Framework
* RFC 7725: An HTTP Status Code to Report Legal Obstacles
* RFC 7540: Hypertext Transfer Protocol Version 2 (HTTP/2)
* RFC 2324: Hyper Text Coffee Pot Control Protocol (HTCPCP/1.0)
* RFC 8297: An HTTP Status Code for Indicating Hints
* RFC 8470: Using Early Data in HTTP

###### error_message \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus_error_message\}

###### last_checked_at \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus_last_checked_at\}

###### status_type \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus_status_type\}

###### title \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_credentials_authenticationconfiguration_title\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### connection_preferences \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_preferences\}

##### ConnectionPreference \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference\}

###### consumer_type \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_consumer_type\}

###### http_proxy_enabled \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_http_proxy_enabled\}

Whether raw HTTP calls through this connector are allowed at this level. Only applies to HTTP connectors: null when the level has no opinion, always the case for other connectors. False at any level switches them off for this level and the ones below.

###### is_default \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_is_default\}

Deprecated: always `true`.

###### name \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_name\}

Deprecated: always `default`, a connection holds a single preference.

_Default Value:_ `"default"`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration\}

##### ToolExecutionConfiguration \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration\}

###### exclude \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_exclude\}

###### include \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_include\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### requires_confirmation \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation\}

##### LogicalExpression \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### expressions \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression_expressions\}

##### ToolProperties \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression_expressions_toolproperties\}

###### read_only \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression_expressions_toolproperties_read_only\}

###### type \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression_type\}

##### ToolProperties \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_toolproperties\}

###### read_only \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_toolproperties_read_only\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### skip_confirmation \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation\}

##### LogicalExpression \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### expressions \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression_expressions\}

##### ToolProperties \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression_expressions_toolproperties\}

###### read_only \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression_expressions_toolproperties_read_only\}

###### type \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression_type\}

##### ToolProperties \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_toolproperties\}

###### read_only \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_toolproperties_read_only\}

###### created_at \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_created_at\}

###### creator_id \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_creator_id\}

###### description \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_description\}

###### icon_url \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_icon_url\}

###### id \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_id\}

###### is_authenticated \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_is_authenticated\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### locale \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_locale\}

##### ConnectorLocale \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_locale_connectorlocale\}

###### description \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_locale_connectorlocale_description\}

###### name \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_locale_connectorlocale_name\}

###### usage_sentence \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_locale_connectorlocale_usage_sentence\}

###### mistral \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_mistral\}

_Default Value:_ `false`

###### modified_at \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_modified_at\}

###### name \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_name\}

###### owner_id \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_owner_id\}

###### owner_type \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_owner_type\}

###### private_tool_execution \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_private_tool_execution\}

###### protocol \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_protocol\}

###### server \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### server_card \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card\}

##### MCPServerCard \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard\}

###### $schema \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_$schema\}

URL to the JSON schema definition

###### AdditionalProperties \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### _meta \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard__meta\}

Typed _meta for MCP server cards.

Only the 'turbine' field is typed. Other fields are allowed via extra="allow".

##### MCPServerCardMeta \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta\}

Typed _meta for MCP server cards.

Only the 'turbine' field is typed. Other fields are allowed via extra="allow".

###### AdditionalProperties \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### ai.mistral/turbine \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine\}

##### TurbineMeta \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### locale \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale\}

##### ServerLocale \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale\}

###### description \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_description\}

###### done_description \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_done_description\}

###### name \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_name\}

###### usage_sentence \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_usage_sentence\}

###### working_description \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_working_description\}

###### system_prompt_name \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_system_prompt_name\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### capabilities \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities\}

Capabilities that a server may support. Not a closed set.

##### ServerCapabilities \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities\}

Capabilities that a server may support. Not a closed set.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### completions \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_completions\}

Capability for completions operations.

##### CompletionsCapability \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_completions_completionscapability\}

Capability for completions operations.

###### experimental \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_experimental\}

###### extensions \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_extensions\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### logging \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_logging\}

Capability for logging operations.

##### LoggingCapability \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_logging_loggingcapability\}

Capability for logging operations.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompts \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_prompts\}

Capability for prompts operations.

##### PromptsCapability \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_prompts_promptscapability\}

Capability for prompts operations.

###### listChanged \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_prompts_promptscapability_listchanged\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### resources \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_resources\}

Capability for resources operations.

##### ResourcesCapability \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_resources_resourcescapability\}

Capability for resources operations.

###### listChanged \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_resources_resourcescapability_listchanged\}

###### subscribe \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_resources_resourcescapability_subscribe\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tasks \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks\}

Capability for server tasks operations (2025-11-25 only).

##### ServerTasksCapability \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability\}

Capability for server tasks operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### cancel \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_cancel\}

Capability for tasks cancel operations (2025-11-25 only).

##### TasksCancelCapability \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_cancel_taskscancelcapability\}

Capability for tasks cancel operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### list \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_list\}

Capability for tasks listing operations (2025-11-25 only).

##### TasksListCapability \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_list_taskslistcapability\}

Capability for tasks listing operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### requests \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests\}

Specifies which request types the server can augment with tasks (2025-11-25 only).

##### ServerTasksRequestsCapability \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability\}

Specifies which request types the server can augment with tasks (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tools \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability_tools\}

Capability for task-augmented tool operations (2025-11-25 only).

##### TasksToolsCapability \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability_tools_taskstoolscapability\}

Capability for task-augmented tool operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### call \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability_tools_taskstoolscapability_call\}

Capability for task-augmented tools/call requests (2025-11-25 only).

##### TasksCallCapability \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability_tools_taskstoolscapability_call_taskscallcapability\}

Capability for task-augmented tools/call requests (2025-11-25 only).

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tools\}

Capability for tools operations.

##### ToolsCapability \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tools_toolscapability\}

Capability for tools operations.

###### listChanged \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tools_toolscapability_listchanged\}

###### description \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_description\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### icons \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_icons\}

##### MCPServerIcon \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_icons_mcpservericon_sizes\}

###### src \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_icons_mcpservericon_src\}

###### theme \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_icons_mcpservericon_theme\}

###### name \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_name\}

Server identifier in reverse-DNS format with exactly one /

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### prompts \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts\}

##### MCPPrompt \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt\}

###### AdditionalProperties \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_additionalproperties\}

###### _meta \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt__meta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### arguments \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments\}

##### PromptArgument \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument\}

Describes an argument that a prompt can accept.

###### description \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument_description\}

###### name \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument_name\}

###### required \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument_required\}

###### title \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument_title\}

###### description \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_description\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### icons \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_icons\}

##### MCPServerIcon \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon_sizes\}

###### src \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon_src\}

###### theme \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon_theme\}

###### name \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_name\}

###### title \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_title\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### remotes \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes\}

##### MCPServerRemote \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote\}

Remote transport endpoint (SEP-2127).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### authentication \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_authentication\}

Authentication requirements for a remote transport (SEP-2127).

##### MCPServerAuthenticationRequirement \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_authentication_mcpserverauthenticationrequirement\}

Authentication requirements for a remote transport (SEP-2127).

###### required \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_authentication_mcpserverauthenticationrequirement_required\}

Whether authentication is mandatory

###### schemes \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_authentication_mcpserverauthenticationrequirement_schemes\}

Supported schemes (e.g. ['bearer', 'oauth2'])

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers\}

##### MCPServerRemoteHeader \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader\}

Header definition for a remote transport (SEP-2127).

###### choices \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_choices\}

###### default \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_default\}

###### description \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_description\}

Human-readable description of the header

###### isRequired \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_isrequired\}

###### isSecret \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_issecret\}

###### name \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_name\}

Header name

###### supportedProtocolVersions \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_supportedprotocolversions\}

###### type \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_type\}

Transport type

###### url \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_url\}

Transport endpoint URL

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### repository \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_repository\}

Source repository information (SEP-2127).

##### MCPServerRepository \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_repository_mcpserverrepository\}

Source repository information (SEP-2127).

###### source \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_repository_mcpserverrepository_source\}

Source identifier (e.g. 'github')

###### subfolder \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_repository_mcpserverrepository_subfolder\}

###### url \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_repository_mcpserverrepository_url\}

Repository URL

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### requires \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires\}

Capabilities a client may support.

Not a closed set: any client can define additional capabilities. Sent once in
`initialize` through 2025-11-25; per-request in `_meta` on 2026-07-28.

##### ClientCapabilities \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities\}

Capabilities a client may support.

Not a closed set: any client can define additional capabilities. Sent once in
`initialize` through 2025-11-25; per-request in `_meta` on 2026-07-28.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### elicitation \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation\}

Capability for elicitation operations.

Clients must support at least one mode (form or url).

##### ElicitationCapability \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability\}

Capability for elicitation operations.

Clients must support at least one mode (form or url).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### form \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability_form\}

Capability for form mode elicitation.

##### FormElicitationCapability \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability_form_formelicitationcapability\}

Capability for form mode elicitation.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### url \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability_url\}

Capability for URL mode elicitation (2025-11-25+).

##### UrlElicitationCapability \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability_url_urlelicitationcapability\}

Capability for URL mode elicitation (2025-11-25+).

###### experimental \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_experimental\}

###### extensions \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_extensions\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### roots \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_roots\}

Capability for root operations.

Deprecated in protocol 2026-07-28 (SEP-2577) but still carried there as an
empty object (`list_changed` exists only through 2025-11-25).

##### RootsCapability \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_roots_rootscapability\}

Capability for root operations.

Deprecated in protocol 2026-07-28 (SEP-2577) but still carried there as an
empty object (`list_changed` exists only through 2025-11-25).

###### listChanged \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_roots_rootscapability_listchanged\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### sampling \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling\}

Sampling capability structure. Deprecated in 2026-07-28 (SEP-2577); shape unchanged.

##### SamplingCapability \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability\}

Sampling capability structure. Deprecated in 2026-07-28 (SEP-2577); shape unchanged.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### context \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability_context\}

Capability for context inclusion during sampling.

Indicates support for non-'none' values in the includeContext parameter.
SOFT-DEPRECATED: New implementations should use tools parameter instead.

##### SamplingContextCapability \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability_context_samplingcontextcapability\}

Capability for context inclusion during sampling.

Indicates support for non-'none' values in the includeContext parameter.
SOFT-DEPRECATED: New implementations should use tools parameter instead.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tools \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability_tools\}

Capability indicating support for tool calling during sampling.

When present in ClientCapabilities.sampling, indicates that the client
supports the tools and toolChoice parameters in sampling requests.

##### SamplingToolsCapability \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability_tools_samplingtoolscapability\}

Capability indicating support for tool calling during sampling.

When present in ClientCapabilities.sampling, indicates that the client
supports the tools and toolChoice parameters in sampling requests.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tasks \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks\}

Capability for client tasks operations (2025-11-25 only).

##### ClientTasksCapability \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability\}

Capability for client tasks operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### cancel \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_cancel\}

Capability for tasks cancel operations (2025-11-25 only).

##### TasksCancelCapability \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_cancel_taskscancelcapability\}

Capability for tasks cancel operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### list \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_list\}

Capability for tasks listing operations (2025-11-25 only).

##### TasksListCapability \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_list_taskslistcapability\}

Capability for tasks listing operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### requests \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests\}

Specifies which request types the client can augment with tasks (2025-11-25 only).

##### ClientTasksRequestsCapability \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability\}

Specifies which request types the client can augment with tasks (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### elicitation \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_elicitation\}

Capability for task-augmented elicitation operations (2025-11-25 only).

##### TasksElicitationCapability \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_elicitation_taskselicitationcapability\}

Capability for task-augmented elicitation operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### create \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_elicitation_taskselicitationcapability_create\}

Capability for task-augmented elicitation/create requests (2025-11-25 only).

##### TasksCreateElicitationCapability \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_elicitation_taskselicitationcapability_create_taskscreateelicitationcapability\}

Capability for task-augmented elicitation/create requests (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### sampling \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_sampling\}

Capability for task-augmented sampling operations (2025-11-25 only).

##### TasksSamplingCapability \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_sampling_taskssamplingcapability\}

Capability for task-augmented sampling operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### createMessage \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_sampling_taskssamplingcapability_createmessage\}

Capability for task-augmented sampling/createMessage requests (2025-11-25 only).

##### TasksCreateMessageCapability \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_sampling_taskssamplingcapability_createmessage_taskscreatemessagecapability\}

Capability for task-augmented sampling/createMessage requests (2025-11-25 only).

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### resources \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources\}

##### MCPResource \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource\}

###### AdditionalProperties \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_additionalproperties\}

###### _meta \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource__meta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### annotations \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_annotations\}

Optional annotations the client can use to inform how objects are used or displayed.

##### Annotations \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_annotations_annotations\}

Optional annotations the client can use to inform how objects are used or displayed.

###### audience \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_annotations_annotations_audience\}

###### lastModified \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_annotations_annotations_lastmodified\}

###### priority \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_annotations_annotations_priority\}

###### description \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_description\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### icons \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_icons\}

##### MCPServerIcon \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon_sizes\}

###### src \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon_src\}

###### theme \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon_theme\}

###### mimeType \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_mimetype\}

###### name \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_name\}

###### size \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_size\}

###### title \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_title\}

###### uri \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_uri\}

###### title \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_title\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools\}

##### MCPServerCardTool \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool\}

###### AdditionalProperties \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### _meta \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta\}

Typed _meta for MCP tools.

Only the 'ui' field is typed. Other fields are allowed via extra="allow".

##### MCPToolMeta \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta\}

Typed _meta for MCP tools.

Only the 'ui' field is typed. Other fields are allowed via extra="allow".

###### AdditionalProperties \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### ai.mistral/turbine \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine\}

##### TurbineToolMeta \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### locale \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale\}

##### TurbineToolLocale \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale\}

###### description \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_description\}

###### done_description \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_done_description\}

###### name \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_name\}

###### usage_sentence \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_usage_sentence\}

###### working_description \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_working_description\}

###### private_execution \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_private_execution\}

###### timeout \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_timeout\}

###### tool_type \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_tool_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### ui \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui\}

UI metadata for tools that reference UI resources.

##### MCPUIToolMeta \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui_mcpuitoolmeta\}

UI metadata for tools that reference UI resources.

###### AdditionalProperties \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui_mcpuitoolmeta_additionalproperties\}

###### resourceUri \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui_mcpuitoolmeta_resourceuri\}

###### visibility \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui_mcpuitoolmeta_visibility\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### annotations \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations\}

Additional properties describing a Tool to clients.

NOTE: all properties in ToolAnnotations are **hints**.
They are not guaranteed to provide a faithful description of
tool behavior (including descriptive properties like `title`).

Clients should never make tool use decisions based on ToolAnnotations
received from untrusted servers.

##### ToolAnnotations \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations\}

Additional properties describing a Tool to clients.

NOTE: all properties in ToolAnnotations are **hints**.
They are not guaranteed to provide a faithful description of
tool behavior (including descriptive properties like `title`).

Clients should never make tool use decisions based on ToolAnnotations
received from untrusted servers.

###### destructiveHint \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_destructivehint\}

###### idempotentHint \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_idempotenthint\}

###### openWorldHint \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_openworldhint\}

###### readOnlyHint \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_readonlyhint\}

###### title \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_title\}

###### description \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_description\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### execution \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_execution\}

Execution-related properties for a tool (2025-11-25 only).

##### ToolExecution \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_execution_toolexecution\}

Execution-related properties for a tool (2025-11-25 only).

###### taskSupport \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_execution_toolexecution_tasksupport\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### icons \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons\}

##### MCPServerIcon \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon_sizes\}

###### src \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon_src\}

###### theme \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon_theme\}

###### inputSchema \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_inputschema\}

###### name \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_name\}

###### outputSchema \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_outputschema\}

###### title \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_title\}

###### version \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_version\}

Server version (semantic versioning preferred)

###### websiteUrl \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_websiteurl\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### supported_auth_methods \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods\}

##### PublicAuthenticationMethod \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod\}

Public view of an authentication method, without secrets.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### global_headers \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_global_headers\}

##### GlobalHeaderValue \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_global_headers_globalheadervalue\}

Value of a connector-wide header. ``value`` is plaintext in memory so create
round-trips and encryption-at-rest keep the real value; secrets are redacted only
on JSON serialization (API responses).

###### is_secret \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_global_headers_globalheadervalue_is_secret\}

_Default Value:_ `true`

###### value \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_global_headers_globalheadervalue_value\}

###### grant_type \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_grant_type\}

###### has_default_credentials \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_has_default_credentials\}

Deprecated: we removed the concept of connector level default credentials. Always false.

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_headers\}

##### ConnectorAuthenticationHeader \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_headers_connectorauthenticationheader\}

###### is_required \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_headers_connectorauthenticationheader_is_required\}

_Default Value:_ `true`

###### is_secret \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_headers_connectorauthenticationheader_is_secret\}

_Default Value:_ `true`

###### name \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_headers_connectorauthenticationheader_name\}

###### method_type \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_method_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### oauth2_server_metadata \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

##### ExtendedOAuthServerMetadata \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

###### authorization_endpoint \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_endpoint\}

###### authorization_grant_profiles_supported \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_grant_profiles_supported\}

###### authorization_response_iss_parameter_supported \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_response_iss_parameter_supported\}

###### client_id_metadata_document_supported \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_client_id_metadata_document_supported\}

###### code_challenge_methods_supported \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_code_challenge_methods_supported\}

###### grant_types_supported \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_grant_types_supported\}

###### introspection_endpoint \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint\}

###### introspection_endpoint_auth_methods_supported \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_methods_supported\}

###### introspection_endpoint_auth_signing_alg_values_supported \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_signing_alg_values_supported\}

###### issuer \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_issuer\}

###### op_policy_uri \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_op_policy_uri\}

###### op_tos_uri \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_op_tos_uri\}

###### registration_endpoint \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_registration_endpoint\}

###### response_modes_supported \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_response_modes_supported\}

###### response_types_supported \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_response_types_supported\}

###### revocation_endpoint \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint\}

###### revocation_endpoint_auth_methods_supported \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_methods_supported\}

###### revocation_endpoint_auth_signing_alg_values_supported \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_signing_alg_values_supported\}

###### scopes_supported \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_scopes_supported\}

###### service_documentation \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_service_documentation\}

###### token_endpoint \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint\}

###### token_endpoint_auth_methods_supported \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_methods_supported\}

###### token_endpoint_auth_signing_alg_values_supported \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_signing_alg_values_supported\}

###### ui_locales_supported \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_ui_locales_supported\}

###### x_resource_url \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_x_resource_url\}

###### x_scope \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_x_scope\}

###### x_source \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_x_source\}

How a connector's OAuth server metadata was obtained.

###### token_endpoint_auth_method \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_token_endpoint_auth_method\}

###### supports_mcp \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_supports_mcp\}

Whether this connector exposes an MCP-compatible tool interface.

###### system_prompt \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_system_prompt\}

###### title \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_title\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_tools\}

##### ConnectorTool \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_tools_connectortool\}

###### active \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_tools_connectortool_active\}

###### created_at \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_tools_connectortool_created_at\}

###### description \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_tools_connectortool_description\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### execution_config \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_tools_connectortool_execution_config\}

Not typed since mcp config can changed / not stable
we allow all extra fields and this is a dict
TODO: once mcp is stable, we need to type this

##### ExecutionConfig \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_tools_connectortool_execution_config_executionconfig\}

Not typed since mcp config can changed / not stable
we allow all extra fields and this is a dict
TODO: once mcp is stable, we need to type this

###### AdditionalProperties \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_tools_connectortool_execution_config_executionconfig_additionalproperties\}

###### type \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_tools_connectortool_execution_config_executionconfig_type\}

###### id \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_tools_connectortool_id\}

###### jsonschema \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_tools_connectortool_jsonschema\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### locale \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_tools_connectortool_locale\}

##### ConnectorToolLocale \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_tools_connectortool_locale_connectortoollocale\}

###### description \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_tools_connectortool_locale_connectortoollocale_description\}

###### name \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_tools_connectortool_locale_connectortoollocale_name\}

###### usage_sentence \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_tools_connectortool_locale_connectortoollocale_usage_sentence\}

###### modified_at \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_tools_connectortool_modified_at\}

###### name \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_tools_connectortool_name\}

###### system_prompt \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_tools_connectortool_system_prompt\}

###### visibility \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_tools_connectortool_visibility\}

###### visibility \{#operation-connector_get_v1_responses_200_application-json_mcpconnector_visibility\}

##### HTTPConnector \{#operation-connector_get_v1_responses_200_application-json_httpconnector\}

###### blocked_by \{#operation-connector_get_v1_responses_200_application-json_httpconnector_blocked_by\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### connection_credentials \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_credentials\}

##### AuthenticationConfiguration \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_credentials_authenticationconfiguration\}

###### authentication_type \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_credentials_authenticationconfiguration_authentication_type\}

###### creator_id \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_credentials_authenticationconfiguration_creator_id\}

###### is_default \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_credentials_authenticationconfiguration_is_default\}

_Default Value:_ `false`

###### name \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_credentials_authenticationconfiguration_name\}

###### scope \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_credentials_authenticationconfiguration_scope\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### status \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_credentials_authenticationconfiguration_status\}

##### CredentialsStatus \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus\}

###### error_http_code \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus_error_http_code\}

HTTP status codes and reason phrases

Status codes from the following RFCs are all observed:

* RFC 7231: Hypertext Transfer Protocol (HTTP/1.1), obsoletes 2616
* RFC 6585: Additional HTTP Status Codes
* RFC 3229: Delta encoding in HTTP
* RFC 4918: HTTP Extensions for WebDAV, obsoletes 2518
* RFC 5842: Binding Extensions to WebDAV
* RFC 7238: Permanent Redirect
* RFC 2295: Transparent Content Negotiation in HTTP
* RFC 2774: An HTTP Extension Framework
* RFC 7725: An HTTP Status Code to Report Legal Obstacles
* RFC 7540: Hypertext Transfer Protocol Version 2 (HTTP/2)
* RFC 2324: Hyper Text Coffee Pot Control Protocol (HTCPCP/1.0)
* RFC 8297: An HTTP Status Code for Indicating Hints
* RFC 8470: Using Early Data in HTTP

###### error_message \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus_error_message\}

###### last_checked_at \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus_last_checked_at\}

###### status_type \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus_status_type\}

###### title \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_credentials_authenticationconfiguration_title\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### connection_preferences \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_preferences\}

##### ConnectionPreference \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference\}

###### consumer_type \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_consumer_type\}

###### http_proxy_enabled \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_http_proxy_enabled\}

Whether raw HTTP calls through this connector are allowed at this level. Only applies to HTTP connectors: null when the level has no opinion, always the case for other connectors. False at any level switches them off for this level and the ones below.

###### is_default \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_is_default\}

Deprecated: always `true`.

###### name \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_name\}

Deprecated: always `default`, a connection holds a single preference.

_Default Value:_ `"default"`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration\}

##### ToolExecutionConfiguration \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration\}

###### exclude \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_exclude\}

###### include \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_include\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### requires_confirmation \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation\}

##### LogicalExpression \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### expressions \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression_expressions\}

##### ToolProperties \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression_expressions_toolproperties\}

###### read_only \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression_expressions_toolproperties_read_only\}

###### type \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression_type\}

##### ToolProperties \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_toolproperties\}

###### read_only \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_toolproperties_read_only\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### skip_confirmation \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation\}

##### LogicalExpression \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### expressions \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression_expressions\}

##### ToolProperties \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression_expressions_toolproperties\}

###### read_only \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression_expressions_toolproperties_read_only\}

###### type \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression_type\}

##### ToolProperties \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_toolproperties\}

###### read_only \{#operation-connector_get_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_toolproperties_read_only\}

###### created_at \{#operation-connector_get_v1_responses_200_application-json_httpconnector_created_at\}

###### creator_id \{#operation-connector_get_v1_responses_200_application-json_httpconnector_creator_id\}

###### description \{#operation-connector_get_v1_responses_200_application-json_httpconnector_description\}

###### icon_url \{#operation-connector_get_v1_responses_200_application-json_httpconnector_icon_url\}

###### id \{#operation-connector_get_v1_responses_200_application-json_httpconnector_id\}

###### is_authenticated \{#operation-connector_get_v1_responses_200_application-json_httpconnector_is_authenticated\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### locale \{#operation-connector_get_v1_responses_200_application-json_httpconnector_locale\}

##### ConnectorLocale \{#operation-connector_get_v1_responses_200_application-json_httpconnector_locale_connectorlocale\}

###### description \{#operation-connector_get_v1_responses_200_application-json_httpconnector_locale_connectorlocale_description\}

###### name \{#operation-connector_get_v1_responses_200_application-json_httpconnector_locale_connectorlocale_name\}

###### usage_sentence \{#operation-connector_get_v1_responses_200_application-json_httpconnector_locale_connectorlocale_usage_sentence\}

###### mistral \{#operation-connector_get_v1_responses_200_application-json_httpconnector_mistral\}

_Default Value:_ `false`

###### modified_at \{#operation-connector_get_v1_responses_200_application-json_httpconnector_modified_at\}

###### name \{#operation-connector_get_v1_responses_200_application-json_httpconnector_name\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### openapi_spec \{#operation-connector_get_v1_responses_200_application-json_httpconnector_openapi_spec\}

The OpenAPI spec the connector tools are converted from. Null when it has none.

##### ConnectorOpenApiSpec \{#operation-connector_get_v1_responses_200_application-json_httpconnector_openapi_spec_connectoropenapispec\}

The OpenAPI spec the connector tools are converted from. Null when it has none.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### source \{#operation-connector_get_v1_responses_200_application-json_httpconnector_openapi_spec_connectoropenapispec_source\}

Where the spec came from. Null when unknown, e.g. a file uploaded without a name, or hidden, e.g. on Mistral connectors.

##### OpenApiUrlSource \{#operation-connector_get_v1_responses_200_application-json_httpconnector_openapi_spec_connectoropenapispec_source_openapiurlsource\}

###### type \{#operation-connector_get_v1_responses_200_application-json_httpconnector_openapi_spec_connectoropenapispec_source_openapiurlsource_type\}

_Default Value:_ `"url"`

###### url \{#operation-connector_get_v1_responses_200_application-json_httpconnector_openapi_spec_connectoropenapispec_source_openapiurlsource_url\}

The URL the spec was downloaded from, without its userinfo, query string and fragment.

##### OpenApiFileSource \{#operation-connector_get_v1_responses_200_application-json_httpconnector_openapi_spec_connectoropenapispec_source_openapifilesource\}

###### filename \{#operation-connector_get_v1_responses_200_application-json_httpconnector_openapi_spec_connectoropenapispec_source_openapifilesource_filename\}

The name of the uploaded file.

###### type \{#operation-connector_get_v1_responses_200_application-json_httpconnector_openapi_spec_connectoropenapispec_source_openapifilesource_type\}

_Default Value:_ `"file"`

###### owner_id \{#operation-connector_get_v1_responses_200_application-json_httpconnector_owner_id\}

###### owner_type \{#operation-connector_get_v1_responses_200_application-json_httpconnector_owner_type\}

###### private_tool_execution \{#operation-connector_get_v1_responses_200_application-json_httpconnector_private_tool_execution\}

###### protocol \{#operation-connector_get_v1_responses_200_application-json_httpconnector_protocol\}

###### server \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### server_card \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card\}

##### MCPServerCard \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard\}

###### $schema \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_$schema\}

URL to the JSON schema definition

###### AdditionalProperties \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### _meta \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard__meta\}

Typed _meta for MCP server cards.

Only the 'turbine' field is typed. Other fields are allowed via extra="allow".

##### MCPServerCardMeta \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta\}

Typed _meta for MCP server cards.

Only the 'turbine' field is typed. Other fields are allowed via extra="allow".

###### AdditionalProperties \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### ai.mistral/turbine \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine\}

##### TurbineMeta \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### locale \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale\}

##### ServerLocale \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale\}

###### description \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_description\}

###### done_description \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_done_description\}

###### name \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_name\}

###### usage_sentence \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_usage_sentence\}

###### working_description \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_working_description\}

###### system_prompt_name \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_system_prompt_name\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### capabilities \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities\}

Capabilities that a server may support. Not a closed set.

##### ServerCapabilities \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities\}

Capabilities that a server may support. Not a closed set.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### completions \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_completions\}

Capability for completions operations.

##### CompletionsCapability \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_completions_completionscapability\}

Capability for completions operations.

###### experimental \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_experimental\}

###### extensions \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_extensions\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### logging \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_logging\}

Capability for logging operations.

##### LoggingCapability \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_logging_loggingcapability\}

Capability for logging operations.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompts \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_prompts\}

Capability for prompts operations.

##### PromptsCapability \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_prompts_promptscapability\}

Capability for prompts operations.

###### listChanged \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_prompts_promptscapability_listchanged\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### resources \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_resources\}

Capability for resources operations.

##### ResourcesCapability \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_resources_resourcescapability\}

Capability for resources operations.

###### listChanged \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_resources_resourcescapability_listchanged\}

###### subscribe \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_resources_resourcescapability_subscribe\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tasks \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks\}

Capability for server tasks operations (2025-11-25 only).

##### ServerTasksCapability \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability\}

Capability for server tasks operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### cancel \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_cancel\}

Capability for tasks cancel operations (2025-11-25 only).

##### TasksCancelCapability \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_cancel_taskscancelcapability\}

Capability for tasks cancel operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### list \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_list\}

Capability for tasks listing operations (2025-11-25 only).

##### TasksListCapability \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_list_taskslistcapability\}

Capability for tasks listing operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### requests \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests\}

Specifies which request types the server can augment with tasks (2025-11-25 only).

##### ServerTasksRequestsCapability \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability\}

Specifies which request types the server can augment with tasks (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tools \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability_tools\}

Capability for task-augmented tool operations (2025-11-25 only).

##### TasksToolsCapability \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability_tools_taskstoolscapability\}

Capability for task-augmented tool operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### call \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability_tools_taskstoolscapability_call\}

Capability for task-augmented tools/call requests (2025-11-25 only).

##### TasksCallCapability \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability_tools_taskstoolscapability_call_taskscallcapability\}

Capability for task-augmented tools/call requests (2025-11-25 only).

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tools\}

Capability for tools operations.

##### ToolsCapability \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tools_toolscapability\}

Capability for tools operations.

###### listChanged \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tools_toolscapability_listchanged\}

###### description \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_description\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### icons \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_icons\}

##### MCPServerIcon \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_icons_mcpservericon_sizes\}

###### src \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_icons_mcpservericon_src\}

###### theme \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_icons_mcpservericon_theme\}

###### name \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_name\}

Server identifier in reverse-DNS format with exactly one /

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### prompts \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts\}

##### MCPPrompt \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt\}

###### AdditionalProperties \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_additionalproperties\}

###### _meta \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt__meta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### arguments \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments\}

##### PromptArgument \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument\}

Describes an argument that a prompt can accept.

###### description \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument_description\}

###### name \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument_name\}

###### required \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument_required\}

###### title \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument_title\}

###### description \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_description\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### icons \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_icons\}

##### MCPServerIcon \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon_sizes\}

###### src \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon_src\}

###### theme \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon_theme\}

###### name \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_name\}

###### title \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_title\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### remotes \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes\}

##### MCPServerRemote \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote\}

Remote transport endpoint (SEP-2127).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### authentication \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_authentication\}

Authentication requirements for a remote transport (SEP-2127).

##### MCPServerAuthenticationRequirement \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_authentication_mcpserverauthenticationrequirement\}

Authentication requirements for a remote transport (SEP-2127).

###### required \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_authentication_mcpserverauthenticationrequirement_required\}

Whether authentication is mandatory

###### schemes \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_authentication_mcpserverauthenticationrequirement_schemes\}

Supported schemes (e.g. ['bearer', 'oauth2'])

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers\}

##### MCPServerRemoteHeader \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader\}

Header definition for a remote transport (SEP-2127).

###### choices \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_choices\}

###### default \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_default\}

###### description \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_description\}

Human-readable description of the header

###### isRequired \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_isrequired\}

###### isSecret \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_issecret\}

###### name \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_name\}

Header name

###### supportedProtocolVersions \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_supportedprotocolversions\}

###### type \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_type\}

Transport type

###### url \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_url\}

Transport endpoint URL

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### repository \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_repository\}

Source repository information (SEP-2127).

##### MCPServerRepository \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_repository_mcpserverrepository\}

Source repository information (SEP-2127).

###### source \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_repository_mcpserverrepository_source\}

Source identifier (e.g. 'github')

###### subfolder \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_repository_mcpserverrepository_subfolder\}

###### url \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_repository_mcpserverrepository_url\}

Repository URL

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### requires \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires\}

Capabilities a client may support.

Not a closed set: any client can define additional capabilities. Sent once in
`initialize` through 2025-11-25; per-request in `_meta` on 2026-07-28.

##### ClientCapabilities \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities\}

Capabilities a client may support.

Not a closed set: any client can define additional capabilities. Sent once in
`initialize` through 2025-11-25; per-request in `_meta` on 2026-07-28.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### elicitation \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation\}

Capability for elicitation operations.

Clients must support at least one mode (form or url).

##### ElicitationCapability \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability\}

Capability for elicitation operations.

Clients must support at least one mode (form or url).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### form \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability_form\}

Capability for form mode elicitation.

##### FormElicitationCapability \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability_form_formelicitationcapability\}

Capability for form mode elicitation.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### url \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability_url\}

Capability for URL mode elicitation (2025-11-25+).

##### UrlElicitationCapability \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability_url_urlelicitationcapability\}

Capability for URL mode elicitation (2025-11-25+).

###### experimental \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_experimental\}

###### extensions \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_extensions\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### roots \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_roots\}

Capability for root operations.

Deprecated in protocol 2026-07-28 (SEP-2577) but still carried there as an
empty object (`list_changed` exists only through 2025-11-25).

##### RootsCapability \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_roots_rootscapability\}

Capability for root operations.

Deprecated in protocol 2026-07-28 (SEP-2577) but still carried there as an
empty object (`list_changed` exists only through 2025-11-25).

###### listChanged \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_roots_rootscapability_listchanged\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### sampling \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling\}

Sampling capability structure. Deprecated in 2026-07-28 (SEP-2577); shape unchanged.

##### SamplingCapability \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability\}

Sampling capability structure. Deprecated in 2026-07-28 (SEP-2577); shape unchanged.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### context \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability_context\}

Capability for context inclusion during sampling.

Indicates support for non-'none' values in the includeContext parameter.
SOFT-DEPRECATED: New implementations should use tools parameter instead.

##### SamplingContextCapability \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability_context_samplingcontextcapability\}

Capability for context inclusion during sampling.

Indicates support for non-'none' values in the includeContext parameter.
SOFT-DEPRECATED: New implementations should use tools parameter instead.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tools \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability_tools\}

Capability indicating support for tool calling during sampling.

When present in ClientCapabilities.sampling, indicates that the client
supports the tools and toolChoice parameters in sampling requests.

##### SamplingToolsCapability \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability_tools_samplingtoolscapability\}

Capability indicating support for tool calling during sampling.

When present in ClientCapabilities.sampling, indicates that the client
supports the tools and toolChoice parameters in sampling requests.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tasks \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks\}

Capability for client tasks operations (2025-11-25 only).

##### ClientTasksCapability \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability\}

Capability for client tasks operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### cancel \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_cancel\}

Capability for tasks cancel operations (2025-11-25 only).

##### TasksCancelCapability \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_cancel_taskscancelcapability\}

Capability for tasks cancel operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### list \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_list\}

Capability for tasks listing operations (2025-11-25 only).

##### TasksListCapability \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_list_taskslistcapability\}

Capability for tasks listing operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### requests \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests\}

Specifies which request types the client can augment with tasks (2025-11-25 only).

##### ClientTasksRequestsCapability \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability\}

Specifies which request types the client can augment with tasks (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### elicitation \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_elicitation\}

Capability for task-augmented elicitation operations (2025-11-25 only).

##### TasksElicitationCapability \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_elicitation_taskselicitationcapability\}

Capability for task-augmented elicitation operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### create \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_elicitation_taskselicitationcapability_create\}

Capability for task-augmented elicitation/create requests (2025-11-25 only).

##### TasksCreateElicitationCapability \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_elicitation_taskselicitationcapability_create_taskscreateelicitationcapability\}

Capability for task-augmented elicitation/create requests (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### sampling \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_sampling\}

Capability for task-augmented sampling operations (2025-11-25 only).

##### TasksSamplingCapability \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_sampling_taskssamplingcapability\}

Capability for task-augmented sampling operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### createMessage \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_sampling_taskssamplingcapability_createmessage\}

Capability for task-augmented sampling/createMessage requests (2025-11-25 only).

##### TasksCreateMessageCapability \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_sampling_taskssamplingcapability_createmessage_taskscreatemessagecapability\}

Capability for task-augmented sampling/createMessage requests (2025-11-25 only).

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### resources \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources\}

##### MCPResource \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource\}

###### AdditionalProperties \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_additionalproperties\}

###### _meta \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource__meta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### annotations \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_annotations\}

Optional annotations the client can use to inform how objects are used or displayed.

##### Annotations \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_annotations_annotations\}

Optional annotations the client can use to inform how objects are used or displayed.

###### audience \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_annotations_annotations_audience\}

###### lastModified \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_annotations_annotations_lastmodified\}

###### priority \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_annotations_annotations_priority\}

###### description \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_description\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### icons \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_icons\}

##### MCPServerIcon \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon_sizes\}

###### src \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon_src\}

###### theme \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon_theme\}

###### mimeType \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_mimetype\}

###### name \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_name\}

###### size \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_size\}

###### title \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_title\}

###### uri \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_uri\}

###### title \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_title\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools\}

##### MCPServerCardTool \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool\}

###### AdditionalProperties \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### _meta \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta\}

Typed _meta for MCP tools.

Only the 'ui' field is typed. Other fields are allowed via extra="allow".

##### MCPToolMeta \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta\}

Typed _meta for MCP tools.

Only the 'ui' field is typed. Other fields are allowed via extra="allow".

###### AdditionalProperties \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### ai.mistral/turbine \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine\}

##### TurbineToolMeta \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### locale \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale\}

##### TurbineToolLocale \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale\}

###### description \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_description\}

###### done_description \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_done_description\}

###### name \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_name\}

###### usage_sentence \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_usage_sentence\}

###### working_description \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_working_description\}

###### private_execution \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_private_execution\}

###### timeout \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_timeout\}

###### tool_type \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_tool_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### ui \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui\}

UI metadata for tools that reference UI resources.

##### MCPUIToolMeta \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui_mcpuitoolmeta\}

UI metadata for tools that reference UI resources.

###### AdditionalProperties \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui_mcpuitoolmeta_additionalproperties\}

###### resourceUri \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui_mcpuitoolmeta_resourceuri\}

###### visibility \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui_mcpuitoolmeta_visibility\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### annotations \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations\}

Additional properties describing a Tool to clients.

NOTE: all properties in ToolAnnotations are **hints**.
They are not guaranteed to provide a faithful description of
tool behavior (including descriptive properties like `title`).

Clients should never make tool use decisions based on ToolAnnotations
received from untrusted servers.

##### ToolAnnotations \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations\}

Additional properties describing a Tool to clients.

NOTE: all properties in ToolAnnotations are **hints**.
They are not guaranteed to provide a faithful description of
tool behavior (including descriptive properties like `title`).

Clients should never make tool use decisions based on ToolAnnotations
received from untrusted servers.

###### destructiveHint \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_destructivehint\}

###### idempotentHint \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_idempotenthint\}

###### openWorldHint \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_openworldhint\}

###### readOnlyHint \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_readonlyhint\}

###### title \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_title\}

###### description \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_description\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### execution \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_execution\}

Execution-related properties for a tool (2025-11-25 only).

##### ToolExecution \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_execution_toolexecution\}

Execution-related properties for a tool (2025-11-25 only).

###### taskSupport \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_execution_toolexecution_tasksupport\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### icons \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons\}

##### MCPServerIcon \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon_sizes\}

###### src \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon_src\}

###### theme \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon_theme\}

###### inputSchema \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_inputschema\}

###### name \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_name\}

###### outputSchema \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_outputschema\}

###### title \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_title\}

###### version \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_version\}

Server version (semantic versioning preferred)

###### websiteUrl \{#operation-connector_get_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_websiteurl\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### supported_auth_methods \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods\}

##### PublicAuthenticationMethod \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod\}

Public view of an authentication method, without secrets.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### global_headers \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_global_headers\}

##### GlobalHeaderValue \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_global_headers_globalheadervalue\}

Value of a connector-wide header. ``value`` is plaintext in memory so create
round-trips and encryption-at-rest keep the real value; secrets are redacted only
on JSON serialization (API responses).

###### is_secret \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_global_headers_globalheadervalue_is_secret\}

_Default Value:_ `true`

###### value \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_global_headers_globalheadervalue_value\}

###### grant_type \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_grant_type\}

###### has_default_credentials \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_has_default_credentials\}

Deprecated: we removed the concept of connector level default credentials. Always false.

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_headers\}

##### ConnectorAuthenticationHeader \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_headers_connectorauthenticationheader\}

###### is_required \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_headers_connectorauthenticationheader_is_required\}

_Default Value:_ `true`

###### is_secret \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_headers_connectorauthenticationheader_is_secret\}

_Default Value:_ `true`

###### name \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_headers_connectorauthenticationheader_name\}

###### method_type \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_method_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### oauth2_server_metadata \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

##### ExtendedOAuthServerMetadata \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

###### authorization_endpoint \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_endpoint\}

###### authorization_grant_profiles_supported \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_grant_profiles_supported\}

###### authorization_response_iss_parameter_supported \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_response_iss_parameter_supported\}

###### client_id_metadata_document_supported \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_client_id_metadata_document_supported\}

###### code_challenge_methods_supported \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_code_challenge_methods_supported\}

###### grant_types_supported \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_grant_types_supported\}

###### introspection_endpoint \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint\}

###### introspection_endpoint_auth_methods_supported \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_methods_supported\}

###### introspection_endpoint_auth_signing_alg_values_supported \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_signing_alg_values_supported\}

###### issuer \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_issuer\}

###### op_policy_uri \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_op_policy_uri\}

###### op_tos_uri \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_op_tos_uri\}

###### registration_endpoint \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_registration_endpoint\}

###### response_modes_supported \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_response_modes_supported\}

###### response_types_supported \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_response_types_supported\}

###### revocation_endpoint \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint\}

###### revocation_endpoint_auth_methods_supported \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_methods_supported\}

###### revocation_endpoint_auth_signing_alg_values_supported \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_signing_alg_values_supported\}

###### scopes_supported \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_scopes_supported\}

###### service_documentation \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_service_documentation\}

###### token_endpoint \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint\}

###### token_endpoint_auth_methods_supported \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_methods_supported\}

###### token_endpoint_auth_signing_alg_values_supported \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_signing_alg_values_supported\}

###### ui_locales_supported \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_ui_locales_supported\}

###### x_resource_url \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_x_resource_url\}

###### x_scope \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_x_scope\}

###### x_source \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_x_source\}

How a connector's OAuth server metadata was obtained.

###### token_endpoint_auth_method \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_token_endpoint_auth_method\}

###### supports_mcp \{#operation-connector_get_v1_responses_200_application-json_httpconnector_supports_mcp\}

Whether this connector exposes an MCP-compatible tool interface.

###### system_prompt \{#operation-connector_get_v1_responses_200_application-json_httpconnector_system_prompt\}

###### title \{#operation-connector_get_v1_responses_200_application-json_httpconnector_title\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-connector_get_v1_responses_200_application-json_httpconnector_tools\}

##### ConnectorTool \{#operation-connector_get_v1_responses_200_application-json_httpconnector_tools_connectortool\}

###### active \{#operation-connector_get_v1_responses_200_application-json_httpconnector_tools_connectortool_active\}

###### created_at \{#operation-connector_get_v1_responses_200_application-json_httpconnector_tools_connectortool_created_at\}

###### description \{#operation-connector_get_v1_responses_200_application-json_httpconnector_tools_connectortool_description\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### execution_config \{#operation-connector_get_v1_responses_200_application-json_httpconnector_tools_connectortool_execution_config\}

Not typed since mcp config can changed / not stable
we allow all extra fields and this is a dict
TODO: once mcp is stable, we need to type this

##### ExecutionConfig \{#operation-connector_get_v1_responses_200_application-json_httpconnector_tools_connectortool_execution_config_executionconfig\}

Not typed since mcp config can changed / not stable
we allow all extra fields and this is a dict
TODO: once mcp is stable, we need to type this

###### AdditionalProperties \{#operation-connector_get_v1_responses_200_application-json_httpconnector_tools_connectortool_execution_config_executionconfig_additionalproperties\}

###### type \{#operation-connector_get_v1_responses_200_application-json_httpconnector_tools_connectortool_execution_config_executionconfig_type\}

###### id \{#operation-connector_get_v1_responses_200_application-json_httpconnector_tools_connectortool_id\}

###### jsonschema \{#operation-connector_get_v1_responses_200_application-json_httpconnector_tools_connectortool_jsonschema\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### locale \{#operation-connector_get_v1_responses_200_application-json_httpconnector_tools_connectortool_locale\}

##### ConnectorToolLocale \{#operation-connector_get_v1_responses_200_application-json_httpconnector_tools_connectortool_locale_connectortoollocale\}

###### description \{#operation-connector_get_v1_responses_200_application-json_httpconnector_tools_connectortool_locale_connectortoollocale_description\}

###### name \{#operation-connector_get_v1_responses_200_application-json_httpconnector_tools_connectortool_locale_connectortoollocale_name\}

###### usage_sentence \{#operation-connector_get_v1_responses_200_application-json_httpconnector_tools_connectortool_locale_connectortoollocale_usage_sentence\}

###### modified_at \{#operation-connector_get_v1_responses_200_application-json_httpconnector_tools_connectortool_modified_at\}

###### name \{#operation-connector_get_v1_responses_200_application-json_httpconnector_tools_connectortool_name\}

###### system_prompt \{#operation-connector_get_v1_responses_200_application-json_httpconnector_tools_connectortool_system_prompt\}

###### visibility \{#operation-connector_get_v1_responses_200_application-json_httpconnector_tools_connectortool_visibility\}

###### visibility \{#operation-connector_get_v1_responses_200_application-json_httpconnector_visibility\}

### <b>DELETE</b> /v1/connectors/\{connector\_id\}\#id \{#operation-connector_delete_v1\}

_Delete a connector._

Delete a connector by its ID.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.connectors.delete({
    connectorId: "5c3269fe-6a18-4216-b1fb-b093005874cd",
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

    res = mistral.beta.connectors.delete(connector_id="5c3269fe-6a18-4216-b1fb-b093005874cd")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/connectors/{connector_id}#id \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-connector_delete_v1_parameters\}

###### connector_id \{#operation-connector_delete_v1_parameters_connector_id\}

#### Responses Examples \{#operation-connector_delete_v1_responses-examples\}

200

```json
{
  "message": "ipsum eiusmod"
}
```

#### Responses \{#operation-connector_delete_v1_responses\}

200

Successful Response

###### message \{#operation-connector_delete_v1_responses_200_application-json_message\}

### <b>PATCH</b> /v1/connectors/\{connector\_id\}\#id \{#operation-connector_update_v1\}

_Update a connector._

Update a connector by its ID.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.connectors.update({
    connectorId: "81d30634-113f-4dce-a89e-7786be2d8693",
    requestBody: {
      protocol: "mcp",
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

    res = mistral.beta.connectors.update(connector_id="81d30634-113f-4dce-a89e-7786be2d8693", request_body={
        "protocol": "mcp",
    })

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/connectors/{connector_id}#id \
 -X PATCH \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Parameters \{#operation-connector_update_v1_parameters\}

###### connector_id \{#operation-connector_update_v1_parameters_connector_id\}

#### Request Example \{#operation-connector_update_v1_request-examples\}

```json
{}
```

#### Request Body \{#operation-connector_update_v1_request\}

<FrontMatterDisplayType
/>

##### ConnectorMCPPublicUpdate \{#operation-connector_update_v1_request_connectormcppublicupdate\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### auth_methods \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods\}

Authentication methods supported by the connector.

##### OAuth2AuthorizationCodeAuthMethod \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### auth_data \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_auth_data\}

##### AuthData \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_auth_data_authdata\}

###### client_id \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_auth_data_authdata_client_id\}

###### client_scopes \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_auth_data_authdata_client_scopes\}

###### client_secret \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_auth_data_authdata_client_secret\}

###### grant_type \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_grant_type\}

_Default Value:_ `"authorization_code"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_headers\}

##### ConnectorAuthenticationHeader \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_headers_connectorauthenticationheader\}

###### is_required \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_headers_connectorauthenticationheader_is_required\}

_Default Value:_ `true`

###### is_secret \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_headers_connectorauthenticationheader_is_secret\}

_Default Value:_ `true`

###### name \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_headers_connectorauthenticationheader_name\}

###### method_type \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_method_type\}

_Default Value:_ `"oauth2"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### oauth2_server_metadata \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

##### ExtendedOAuthServerMetadata \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

###### authorization_endpoint \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_endpoint\}

###### authorization_grant_profiles_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_grant_profiles_supported\}

###### authorization_response_iss_parameter_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_response_iss_parameter_supported\}

###### client_id_metadata_document_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_client_id_metadata_document_supported\}

###### code_challenge_methods_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_code_challenge_methods_supported\}

###### grant_types_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_grant_types_supported\}

###### introspection_endpoint \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint\}

###### introspection_endpoint_auth_methods_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_methods_supported\}

###### introspection_endpoint_auth_signing_alg_values_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_signing_alg_values_supported\}

###### issuer \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_issuer\}

###### op_policy_uri \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_op_policy_uri\}

###### op_tos_uri \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_op_tos_uri\}

###### registration_endpoint \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_registration_endpoint\}

###### response_modes_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_response_modes_supported\}

###### response_types_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_response_types_supported\}

###### revocation_endpoint \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint\}

###### revocation_endpoint_auth_methods_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_methods_supported\}

###### revocation_endpoint_auth_signing_alg_values_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_signing_alg_values_supported\}

###### scopes_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_scopes_supported\}

###### service_documentation \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_service_documentation\}

###### token_endpoint \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint\}

###### token_endpoint_auth_methods_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_methods_supported\}

###### token_endpoint_auth_signing_alg_values_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_signing_alg_values_supported\}

###### ui_locales_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_ui_locales_supported\}

###### x_resource_url \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_x_resource_url\}

###### x_scope \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_x_scope\}

###### x_source \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_x_source\}

How a connector's OAuth server metadata was obtained.

###### token_endpoint_auth_method \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2authorizationcodeauthmethod_token_endpoint_auth_method\}

How the client secret is sent to the token endpoint: in the request body (client_secret_post) or in an HTTP Basic header (client_secret_basic). Defaults to client_secret_post.

##### OAuth2ClientCredentialsAuthMethod \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod\}

###### grant_type \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_grant_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_headers\}

##### ConnectorAuthenticationHeader \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_headers_connectorauthenticationheader\}

###### is_required \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_headers_connectorauthenticationheader_is_required\}

_Default Value:_ `true`

###### is_secret \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_headers_connectorauthenticationheader_is_secret\}

_Default Value:_ `true`

###### name \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_headers_connectorauthenticationheader_name\}

###### method_type \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_method_type\}

_Default Value:_ `"oauth2"`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### oauth2_server_metadata \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

##### ExtendedOAuthServerMetadata \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

###### authorization_endpoint \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_endpoint\}

###### authorization_grant_profiles_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_grant_profiles_supported\}

###### authorization_response_iss_parameter_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_response_iss_parameter_supported\}

###### client_id_metadata_document_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_client_id_metadata_document_supported\}

###### code_challenge_methods_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_code_challenge_methods_supported\}

###### grant_types_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_grant_types_supported\}

###### introspection_endpoint \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint\}

###### introspection_endpoint_auth_methods_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_methods_supported\}

###### introspection_endpoint_auth_signing_alg_values_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_signing_alg_values_supported\}

###### issuer \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_issuer\}

###### op_policy_uri \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_op_policy_uri\}

###### op_tos_uri \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_op_tos_uri\}

###### registration_endpoint \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_registration_endpoint\}

###### response_modes_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_response_modes_supported\}

###### response_types_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_response_types_supported\}

###### revocation_endpoint \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint\}

###### revocation_endpoint_auth_methods_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_methods_supported\}

###### revocation_endpoint_auth_signing_alg_values_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_signing_alg_values_supported\}

###### scopes_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_scopes_supported\}

###### service_documentation \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_service_documentation\}

###### token_endpoint \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint\}

###### token_endpoint_auth_methods_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_methods_supported\}

###### token_endpoint_auth_signing_alg_values_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_signing_alg_values_supported\}

###### ui_locales_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_ui_locales_supported\}

###### x_resource_url \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_x_resource_url\}

###### x_scope \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_x_scope\}

###### x_source \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_x_source\}

How a connector's OAuth server metadata was obtained.

###### token_endpoint_auth_method \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_oauth2clientcredentialsauthmethod_token_endpoint_auth_method\}

##### BearerAuthMethod \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_bearerauthmethod\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_bearerauthmethod_headers\}

##### ConnectorAuthenticationHeader \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_bearerauthmethod_headers_connectorauthenticationheader\}

###### is_required \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_bearerauthmethod_headers_connectorauthenticationheader_is_required\}

_Default Value:_ `true`

###### is_secret \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_bearerauthmethod_headers_connectorauthenticationheader_is_secret\}

_Default Value:_ `true`

###### name \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_bearerauthmethod_headers_connectorauthenticationheader_name\}

###### method_type \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_bearerauthmethod_method_type\}

_Default Value:_ `"bearer"`

##### NoneAuthMethod \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_noneauthmethod\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_noneauthmethod_headers\}

##### ConnectorAuthenticationHeader \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_noneauthmethod_headers_connectorauthenticationheader\}

###### is_required \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_noneauthmethod_headers_connectorauthenticationheader_is_required\}

_Default Value:_ `true`

###### is_secret \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_noneauthmethod_headers_connectorauthenticationheader_is_secret\}

_Default Value:_ `true`

###### name \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_noneauthmethod_headers_connectorauthenticationheader_name\}

###### method_type \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_noneauthmethod_method_type\}

_Default Value:_ `"none"`

##### AuthenticationMethodCreateOrUpdateRequest \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### global_headers \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_global_headers\}

##### GlobalHeaderValue \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_global_headers_globalheadervalue\}

Value of a connector-wide header. ``value`` is plaintext in memory so create
round-trips and encryption-at-rest keep the real value; secrets are redacted only
on JSON serialization (API responses).

###### is_secret \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_global_headers_globalheadervalue_is_secret\}

_Default Value:_ `true`

###### value \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_global_headers_globalheadervalue_value\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_headers\}

##### ConnectorAuthenticationHeader \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_headers_connectorauthenticationheader\}

###### is_required \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_headers_connectorauthenticationheader_is_required\}

_Default Value:_ `true`

###### is_secret \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_headers_connectorauthenticationheader_is_secret\}

_Default Value:_ `true`

###### name \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_headers_connectorauthenticationheader_name\}

###### method_type \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_method_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### oauth2_metadata_secrets \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_metadata_secrets\}

OAuth2 client credentials stored alongside a connector's authentication method.

Used by OAuth2 and Slack App auth types for token exchange and refresh flows.
Contains the client credentials obtained during OAuth2 Dynamic Client Registration
or provided at connector creation time.

##### Oauth2MetadataSecrets \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_metadata_secrets_oauth2metadatasecrets\}

OAuth2 client credentials stored alongside a connector's authentication method.

Used by OAuth2 and Slack App auth types for token exchange and refresh flows.
Contains the client credentials obtained during OAuth2 Dynamic Client Registration
or provided at connector creation time.

###### client_id \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_metadata_secrets_oauth2metadatasecrets_client_id\}

###### client_id_issued_at \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_metadata_secrets_oauth2metadatasecrets_client_id_issued_at\}

###### client_secret \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_metadata_secrets_oauth2metadatasecrets_client_secret\}

###### client_secret_expires_at \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_metadata_secrets_oauth2metadatasecrets_client_secret_expires_at\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### oauth2_server_metadata \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

##### ExtendedOAuthServerMetadata \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

###### authorization_endpoint \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_authorization_endpoint\}

###### authorization_grant_profiles_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_authorization_grant_profiles_supported\}

###### authorization_response_iss_parameter_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_authorization_response_iss_parameter_supported\}

###### client_id_metadata_document_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_client_id_metadata_document_supported\}

###### code_challenge_methods_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_code_challenge_methods_supported\}

###### grant_types_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_grant_types_supported\}

###### introspection_endpoint \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint\}

###### introspection_endpoint_auth_methods_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_methods_supported\}

###### introspection_endpoint_auth_signing_alg_values_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_signing_alg_values_supported\}

###### issuer \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_issuer\}

###### op_policy_uri \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_op_policy_uri\}

###### op_tos_uri \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_op_tos_uri\}

###### registration_endpoint \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_registration_endpoint\}

###### response_modes_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_response_modes_supported\}

###### response_types_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_response_types_supported\}

###### revocation_endpoint \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint\}

###### revocation_endpoint_auth_methods_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_methods_supported\}

###### revocation_endpoint_auth_signing_alg_values_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_signing_alg_values_supported\}

###### scopes_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_scopes_supported\}

###### service_documentation \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_service_documentation\}

###### token_endpoint \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint\}

###### token_endpoint_auth_methods_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_methods_supported\}

###### token_endpoint_auth_signing_alg_values_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_signing_alg_values_supported\}

###### ui_locales_supported \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_ui_locales_supported\}

###### x_resource_url \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_x_resource_url\}

###### x_scope \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_x_scope\}

###### x_source \{#operation-connector_update_v1_request_connectormcppublicupdate_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_x_source\}

How a connector's OAuth server metadata was obtained.

###### description \{#operation-connector_update_v1_request_connectormcppublicupdate_description\}

The description of the connector.

###### icon_url \{#operation-connector_update_v1_request_connectormcppublicupdate_icon_url\}

The optional url of the icon you want to associate to the connector.

###### name \{#operation-connector_update_v1_request_connectormcppublicupdate_name\}

The name of the connector.

###### protocol \{#operation-connector_update_v1_request_connectormcppublicupdate_protocol\}

_Default Value:_ `"mcp"`

###### server \{#operation-connector_update_v1_request_connectormcppublicupdate_server\}

New connector server URL. Only private connectors can change it; for shared connectors, it must equal the current server URL.

###### system_prompt \{#operation-connector_update_v1_request_connectormcppublicupdate_system_prompt\}

Optional system prompt for the connector.

###### title \{#operation-connector_update_v1_request_connectormcppublicupdate_title\}

Optional human-readable title for the connector.

##### UpdateHTTPConnectorRequest \{#operation-connector_update_v1_request_updatehttpconnectorrequest\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### auth_methods \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods\}

Authentication methods supported by the connector.

##### OAuth2AuthorizationCodeAuthMethod \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### auth_data \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_auth_data\}

##### AuthData \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_auth_data_authdata\}

###### client_id \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_auth_data_authdata_client_id\}

###### client_scopes \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_auth_data_authdata_client_scopes\}

###### client_secret \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_auth_data_authdata_client_secret\}

###### grant_type \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_grant_type\}

_Default Value:_ `"authorization_code"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_headers\}

##### ConnectorAuthenticationHeader \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_headers_connectorauthenticationheader\}

###### is_required \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_headers_connectorauthenticationheader_is_required\}

_Default Value:_ `true`

###### is_secret \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_headers_connectorauthenticationheader_is_secret\}

_Default Value:_ `true`

###### name \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_headers_connectorauthenticationheader_name\}

###### method_type \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_method_type\}

_Default Value:_ `"oauth2"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### oauth2_server_metadata \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

##### ExtendedOAuthServerMetadata \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

###### authorization_endpoint \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_endpoint\}

###### authorization_grant_profiles_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_grant_profiles_supported\}

###### authorization_response_iss_parameter_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_response_iss_parameter_supported\}

###### client_id_metadata_document_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_client_id_metadata_document_supported\}

###### code_challenge_methods_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_code_challenge_methods_supported\}

###### grant_types_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_grant_types_supported\}

###### introspection_endpoint \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint\}

###### introspection_endpoint_auth_methods_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_methods_supported\}

###### introspection_endpoint_auth_signing_alg_values_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_signing_alg_values_supported\}

###### issuer \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_issuer\}

###### op_policy_uri \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_op_policy_uri\}

###### op_tos_uri \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_op_tos_uri\}

###### registration_endpoint \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_registration_endpoint\}

###### response_modes_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_response_modes_supported\}

###### response_types_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_response_types_supported\}

###### revocation_endpoint \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint\}

###### revocation_endpoint_auth_methods_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_methods_supported\}

###### revocation_endpoint_auth_signing_alg_values_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_signing_alg_values_supported\}

###### scopes_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_scopes_supported\}

###### service_documentation \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_service_documentation\}

###### token_endpoint \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint\}

###### token_endpoint_auth_methods_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_methods_supported\}

###### token_endpoint_auth_signing_alg_values_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_signing_alg_values_supported\}

###### ui_locales_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_ui_locales_supported\}

###### x_resource_url \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_x_resource_url\}

###### x_scope \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_x_scope\}

###### x_source \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_oauth2_server_metadata_extendedoauthservermetadata_x_source\}

How a connector's OAuth server metadata was obtained.

###### token_endpoint_auth_method \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2authorizationcodeauthmethod_token_endpoint_auth_method\}

How the client secret is sent to the token endpoint: in the request body (client_secret_post) or in an HTTP Basic header (client_secret_basic). Defaults to client_secret_post.

##### OAuth2ClientCredentialsAuthMethod \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod\}

###### grant_type \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_grant_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_headers\}

##### ConnectorAuthenticationHeader \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_headers_connectorauthenticationheader\}

###### is_required \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_headers_connectorauthenticationheader_is_required\}

_Default Value:_ `true`

###### is_secret \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_headers_connectorauthenticationheader_is_secret\}

_Default Value:_ `true`

###### name \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_headers_connectorauthenticationheader_name\}

###### method_type \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_method_type\}

_Default Value:_ `"oauth2"`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### oauth2_server_metadata \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

##### ExtendedOAuthServerMetadata \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

###### authorization_endpoint \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_endpoint\}

###### authorization_grant_profiles_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_grant_profiles_supported\}

###### authorization_response_iss_parameter_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_response_iss_parameter_supported\}

###### client_id_metadata_document_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_client_id_metadata_document_supported\}

###### code_challenge_methods_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_code_challenge_methods_supported\}

###### grant_types_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_grant_types_supported\}

###### introspection_endpoint \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint\}

###### introspection_endpoint_auth_methods_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_methods_supported\}

###### introspection_endpoint_auth_signing_alg_values_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_signing_alg_values_supported\}

###### issuer \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_issuer\}

###### op_policy_uri \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_op_policy_uri\}

###### op_tos_uri \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_op_tos_uri\}

###### registration_endpoint \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_registration_endpoint\}

###### response_modes_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_response_modes_supported\}

###### response_types_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_response_types_supported\}

###### revocation_endpoint \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint\}

###### revocation_endpoint_auth_methods_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_methods_supported\}

###### revocation_endpoint_auth_signing_alg_values_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_signing_alg_values_supported\}

###### scopes_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_scopes_supported\}

###### service_documentation \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_service_documentation\}

###### token_endpoint \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint\}

###### token_endpoint_auth_methods_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_methods_supported\}

###### token_endpoint_auth_signing_alg_values_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_signing_alg_values_supported\}

###### ui_locales_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_ui_locales_supported\}

###### x_resource_url \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_x_resource_url\}

###### x_scope \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_x_scope\}

###### x_source \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_oauth2_server_metadata_extendedoauthservermetadata_x_source\}

How a connector's OAuth server metadata was obtained.

###### token_endpoint_auth_method \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_oauth2clientcredentialsauthmethod_token_endpoint_auth_method\}

##### BearerAuthMethod \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_bearerauthmethod\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_bearerauthmethod_headers\}

##### ConnectorAuthenticationHeader \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_bearerauthmethod_headers_connectorauthenticationheader\}

###### is_required \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_bearerauthmethod_headers_connectorauthenticationheader_is_required\}

_Default Value:_ `true`

###### is_secret \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_bearerauthmethod_headers_connectorauthenticationheader_is_secret\}

_Default Value:_ `true`

###### name \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_bearerauthmethod_headers_connectorauthenticationheader_name\}

###### method_type \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_bearerauthmethod_method_type\}

_Default Value:_ `"bearer"`

##### NoneAuthMethod \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_noneauthmethod\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_noneauthmethod_headers\}

##### ConnectorAuthenticationHeader \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_noneauthmethod_headers_connectorauthenticationheader\}

###### is_required \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_noneauthmethod_headers_connectorauthenticationheader_is_required\}

_Default Value:_ `true`

###### is_secret \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_noneauthmethod_headers_connectorauthenticationheader_is_secret\}

_Default Value:_ `true`

###### name \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_noneauthmethod_headers_connectorauthenticationheader_name\}

###### method_type \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_noneauthmethod_method_type\}

_Default Value:_ `"none"`

##### AuthenticationMethodCreateOrUpdateRequest \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### global_headers \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_global_headers\}

##### GlobalHeaderValue \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_global_headers_globalheadervalue\}

Value of a connector-wide header. ``value`` is plaintext in memory so create
round-trips and encryption-at-rest keep the real value; secrets are redacted only
on JSON serialization (API responses).

###### is_secret \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_global_headers_globalheadervalue_is_secret\}

_Default Value:_ `true`

###### value \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_global_headers_globalheadervalue_value\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_headers\}

##### ConnectorAuthenticationHeader \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_headers_connectorauthenticationheader\}

###### is_required \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_headers_connectorauthenticationheader_is_required\}

_Default Value:_ `true`

###### is_secret \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_headers_connectorauthenticationheader_is_secret\}

_Default Value:_ `true`

###### name \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_headers_connectorauthenticationheader_name\}

###### method_type \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_method_type\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### oauth2_metadata_secrets \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_metadata_secrets\}

OAuth2 client credentials stored alongside a connector's authentication method.

Used by OAuth2 and Slack App auth types for token exchange and refresh flows.
Contains the client credentials obtained during OAuth2 Dynamic Client Registration
or provided at connector creation time.

##### Oauth2MetadataSecrets \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_metadata_secrets_oauth2metadatasecrets\}

OAuth2 client credentials stored alongside a connector's authentication method.

Used by OAuth2 and Slack App auth types for token exchange and refresh flows.
Contains the client credentials obtained during OAuth2 Dynamic Client Registration
or provided at connector creation time.

###### client_id \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_metadata_secrets_oauth2metadatasecrets_client_id\}

###### client_id_issued_at \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_metadata_secrets_oauth2metadatasecrets_client_id_issued_at\}

###### client_secret \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_metadata_secrets_oauth2metadatasecrets_client_secret\}

###### client_secret_expires_at \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_metadata_secrets_oauth2metadatasecrets_client_secret_expires_at\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### oauth2_server_metadata \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

##### ExtendedOAuthServerMetadata \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

###### authorization_endpoint \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_authorization_endpoint\}

###### authorization_grant_profiles_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_authorization_grant_profiles_supported\}

###### authorization_response_iss_parameter_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_authorization_response_iss_parameter_supported\}

###### client_id_metadata_document_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_client_id_metadata_document_supported\}

###### code_challenge_methods_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_code_challenge_methods_supported\}

###### grant_types_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_grant_types_supported\}

###### introspection_endpoint \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint\}

###### introspection_endpoint_auth_methods_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_methods_supported\}

###### introspection_endpoint_auth_signing_alg_values_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_signing_alg_values_supported\}

###### issuer \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_issuer\}

###### op_policy_uri \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_op_policy_uri\}

###### op_tos_uri \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_op_tos_uri\}

###### registration_endpoint \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_registration_endpoint\}

###### response_modes_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_response_modes_supported\}

###### response_types_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_response_types_supported\}

###### revocation_endpoint \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint\}

###### revocation_endpoint_auth_methods_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_methods_supported\}

###### revocation_endpoint_auth_signing_alg_values_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_signing_alg_values_supported\}

###### scopes_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_scopes_supported\}

###### service_documentation \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_service_documentation\}

###### token_endpoint \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint\}

###### token_endpoint_auth_methods_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_methods_supported\}

###### token_endpoint_auth_signing_alg_values_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_signing_alg_values_supported\}

###### ui_locales_supported \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_ui_locales_supported\}

###### x_resource_url \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_x_resource_url\}

###### x_scope \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_x_scope\}

###### x_source \{#operation-connector_update_v1_request_updatehttpconnectorrequest_auth_methods_authenticationmethodcreateorupdaterequest_oauth2_server_metadata_extendedoauthservermetadata_x_source\}

How a connector's OAuth server metadata was obtained.

###### description \{#operation-connector_update_v1_request_updatehttpconnectorrequest_description\}

The description of the connector.

###### icon_url \{#operation-connector_update_v1_request_updatehttpconnectorrequest_icon_url\}

The optional url of the icon you want to associate to the connector.

###### name \{#operation-connector_update_v1_request_updatehttpconnectorrequest_name\}

The name of the connector.

###### protocol \{#operation-connector_update_v1_request_updatehttpconnectorrequest_protocol\}

###### server \{#operation-connector_update_v1_request_updatehttpconnectorrequest_server\}

New connector server URL. Only private connectors can change it; for shared connectors, it must equal the current server URL.

###### title \{#operation-connector_update_v1_request_updatehttpconnectorrequest_title\}

Optional human-readable title for the connector.

#### Responses Examples \{#operation-connector_update_v1_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "description": "ipsum eiusmod",
  "id": "consequat do",
  "modified_at": "2025-10-07T20:56:01.974Z",
  "name": "reprehenderit ut dolore",
  "owner_type": "user",
  "private_tool_execution": false,
  "protocol": "occaecat dolor sit",
  "supports_mcp": false,
  "visibility": "shared_global"
}
```

#### Responses \{#operation-connector_update_v1_responses\}

200

<FrontMatterDisplayType
/>

Successful Response

##### MCPConnector \{#operation-connector_update_v1_responses_200_application-json_mcpconnector\}

###### blocked_by \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_blocked_by\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### connection_credentials \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_credentials\}

##### AuthenticationConfiguration \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_credentials_authenticationconfiguration\}

###### authentication_type \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_credentials_authenticationconfiguration_authentication_type\}

###### creator_id \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_credentials_authenticationconfiguration_creator_id\}

###### is_default \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_credentials_authenticationconfiguration_is_default\}

_Default Value:_ `false`

###### name \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_credentials_authenticationconfiguration_name\}

###### scope \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_credentials_authenticationconfiguration_scope\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### status \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_credentials_authenticationconfiguration_status\}

##### CredentialsStatus \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus\}

###### error_http_code \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus_error_http_code\}

HTTP status codes and reason phrases

Status codes from the following RFCs are all observed:

* RFC 7231: Hypertext Transfer Protocol (HTTP/1.1), obsoletes 2616
* RFC 6585: Additional HTTP Status Codes
* RFC 3229: Delta encoding in HTTP
* RFC 4918: HTTP Extensions for WebDAV, obsoletes 2518
* RFC 5842: Binding Extensions to WebDAV
* RFC 7238: Permanent Redirect
* RFC 2295: Transparent Content Negotiation in HTTP
* RFC 2774: An HTTP Extension Framework
* RFC 7725: An HTTP Status Code to Report Legal Obstacles
* RFC 7540: Hypertext Transfer Protocol Version 2 (HTTP/2)
* RFC 2324: Hyper Text Coffee Pot Control Protocol (HTCPCP/1.0)
* RFC 8297: An HTTP Status Code for Indicating Hints
* RFC 8470: Using Early Data in HTTP

###### error_message \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus_error_message\}

###### last_checked_at \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus_last_checked_at\}

###### status_type \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus_status_type\}

###### title \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_credentials_authenticationconfiguration_title\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### connection_preferences \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_preferences\}

##### ConnectionPreference \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference\}

###### consumer_type \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_consumer_type\}

###### http_proxy_enabled \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_http_proxy_enabled\}

Whether raw HTTP calls through this connector are allowed at this level. Only applies to HTTP connectors: null when the level has no opinion, always the case for other connectors. False at any level switches them off for this level and the ones below.

###### is_default \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_is_default\}

Deprecated: always `true`.

###### name \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_name\}

Deprecated: always `default`, a connection holds a single preference.

_Default Value:_ `"default"`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration\}

##### ToolExecutionConfiguration \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration\}

###### exclude \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_exclude\}

###### include \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_include\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### requires_confirmation \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation\}

##### LogicalExpression \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### expressions \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression_expressions\}

##### ToolProperties \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression_expressions_toolproperties\}

###### read_only \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression_expressions_toolproperties_read_only\}

###### type \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression_type\}

##### ToolProperties \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_toolproperties\}

###### read_only \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_toolproperties_read_only\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### skip_confirmation \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation\}

##### LogicalExpression \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### expressions \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression_expressions\}

##### ToolProperties \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression_expressions_toolproperties\}

###### read_only \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression_expressions_toolproperties_read_only\}

###### type \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression_type\}

##### ToolProperties \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_toolproperties\}

###### read_only \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_toolproperties_read_only\}

###### created_at \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_created_at\}

###### creator_id \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_creator_id\}

###### description \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_description\}

###### icon_url \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_icon_url\}

###### id \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_id\}

###### is_authenticated \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_is_authenticated\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### locale \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_locale\}

##### ConnectorLocale \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_locale_connectorlocale\}

###### description \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_locale_connectorlocale_description\}

###### name \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_locale_connectorlocale_name\}

###### usage_sentence \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_locale_connectorlocale_usage_sentence\}

###### mistral \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_mistral\}

_Default Value:_ `false`

###### modified_at \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_modified_at\}

###### name \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_name\}

###### owner_id \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_owner_id\}

###### owner_type \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_owner_type\}

###### private_tool_execution \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_private_tool_execution\}

###### protocol \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_protocol\}

###### server \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### server_card \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card\}

##### MCPServerCard \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard\}

###### $schema \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_$schema\}

URL to the JSON schema definition

###### AdditionalProperties \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### _meta \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard__meta\}

Typed _meta for MCP server cards.

Only the 'turbine' field is typed. Other fields are allowed via extra="allow".

##### MCPServerCardMeta \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta\}

Typed _meta for MCP server cards.

Only the 'turbine' field is typed. Other fields are allowed via extra="allow".

###### AdditionalProperties \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### ai.mistral/turbine \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine\}

##### TurbineMeta \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### locale \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale\}

##### ServerLocale \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale\}

###### description \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_description\}

###### done_description \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_done_description\}

###### name \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_name\}

###### usage_sentence \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_usage_sentence\}

###### working_description \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_working_description\}

###### system_prompt_name \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_system_prompt_name\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### capabilities \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities\}

Capabilities that a server may support. Not a closed set.

##### ServerCapabilities \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities\}

Capabilities that a server may support. Not a closed set.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### completions \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_completions\}

Capability for completions operations.

##### CompletionsCapability \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_completions_completionscapability\}

Capability for completions operations.

###### experimental \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_experimental\}

###### extensions \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_extensions\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### logging \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_logging\}

Capability for logging operations.

##### LoggingCapability \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_logging_loggingcapability\}

Capability for logging operations.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompts \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_prompts\}

Capability for prompts operations.

##### PromptsCapability \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_prompts_promptscapability\}

Capability for prompts operations.

###### listChanged \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_prompts_promptscapability_listchanged\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### resources \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_resources\}

Capability for resources operations.

##### ResourcesCapability \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_resources_resourcescapability\}

Capability for resources operations.

###### listChanged \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_resources_resourcescapability_listchanged\}

###### subscribe \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_resources_resourcescapability_subscribe\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tasks \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks\}

Capability for server tasks operations (2025-11-25 only).

##### ServerTasksCapability \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability\}

Capability for server tasks operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### cancel \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_cancel\}

Capability for tasks cancel operations (2025-11-25 only).

##### TasksCancelCapability \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_cancel_taskscancelcapability\}

Capability for tasks cancel operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### list \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_list\}

Capability for tasks listing operations (2025-11-25 only).

##### TasksListCapability \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_list_taskslistcapability\}

Capability for tasks listing operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### requests \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests\}

Specifies which request types the server can augment with tasks (2025-11-25 only).

##### ServerTasksRequestsCapability \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability\}

Specifies which request types the server can augment with tasks (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tools \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability_tools\}

Capability for task-augmented tool operations (2025-11-25 only).

##### TasksToolsCapability \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability_tools_taskstoolscapability\}

Capability for task-augmented tool operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### call \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability_tools_taskstoolscapability_call\}

Capability for task-augmented tools/call requests (2025-11-25 only).

##### TasksCallCapability \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability_tools_taskstoolscapability_call_taskscallcapability\}

Capability for task-augmented tools/call requests (2025-11-25 only).

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tools\}

Capability for tools operations.

##### ToolsCapability \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tools_toolscapability\}

Capability for tools operations.

###### listChanged \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_capabilities_servercapabilities_tools_toolscapability_listchanged\}

###### description \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_description\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### icons \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_icons\}

##### MCPServerIcon \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_icons_mcpservericon_sizes\}

###### src \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_icons_mcpservericon_src\}

###### theme \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_icons_mcpservericon_theme\}

###### name \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_name\}

Server identifier in reverse-DNS format with exactly one /

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### prompts \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts\}

##### MCPPrompt \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt\}

###### AdditionalProperties \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_additionalproperties\}

###### _meta \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt__meta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### arguments \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments\}

##### PromptArgument \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument\}

Describes an argument that a prompt can accept.

###### description \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument_description\}

###### name \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument_name\}

###### required \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument_required\}

###### title \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument_title\}

###### description \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_description\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### icons \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_icons\}

##### MCPServerIcon \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon_sizes\}

###### src \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon_src\}

###### theme \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon_theme\}

###### name \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_name\}

###### title \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_prompts_mcpprompt_title\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### remotes \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes\}

##### MCPServerRemote \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote\}

Remote transport endpoint (SEP-2127).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### authentication \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_authentication\}

Authentication requirements for a remote transport (SEP-2127).

##### MCPServerAuthenticationRequirement \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_authentication_mcpserverauthenticationrequirement\}

Authentication requirements for a remote transport (SEP-2127).

###### required \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_authentication_mcpserverauthenticationrequirement_required\}

Whether authentication is mandatory

###### schemes \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_authentication_mcpserverauthenticationrequirement_schemes\}

Supported schemes (e.g. ['bearer', 'oauth2'])

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers\}

##### MCPServerRemoteHeader \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader\}

Header definition for a remote transport (SEP-2127).

###### choices \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_choices\}

###### default \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_default\}

###### description \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_description\}

Human-readable description of the header

###### isRequired \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_isrequired\}

###### isSecret \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_issecret\}

###### name \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_name\}

Header name

###### supportedProtocolVersions \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_supportedprotocolversions\}

###### type \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_type\}

Transport type

###### url \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_remotes_mcpserverremote_url\}

Transport endpoint URL

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### repository \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_repository\}

Source repository information (SEP-2127).

##### MCPServerRepository \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_repository_mcpserverrepository\}

Source repository information (SEP-2127).

###### source \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_repository_mcpserverrepository_source\}

Source identifier (e.g. 'github')

###### subfolder \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_repository_mcpserverrepository_subfolder\}

###### url \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_repository_mcpserverrepository_url\}

Repository URL

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### requires \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires\}

Capabilities a client may support.

Not a closed set: any client can define additional capabilities. Sent once in
`initialize` through 2025-11-25; per-request in `_meta` on 2026-07-28.

##### ClientCapabilities \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities\}

Capabilities a client may support.

Not a closed set: any client can define additional capabilities. Sent once in
`initialize` through 2025-11-25; per-request in `_meta` on 2026-07-28.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### elicitation \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation\}

Capability for elicitation operations.

Clients must support at least one mode (form or url).

##### ElicitationCapability \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability\}

Capability for elicitation operations.

Clients must support at least one mode (form or url).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### form \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability_form\}

Capability for form mode elicitation.

##### FormElicitationCapability \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability_form_formelicitationcapability\}

Capability for form mode elicitation.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### url \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability_url\}

Capability for URL mode elicitation (2025-11-25+).

##### UrlElicitationCapability \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability_url_urlelicitationcapability\}

Capability for URL mode elicitation (2025-11-25+).

###### experimental \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_experimental\}

###### extensions \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_extensions\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### roots \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_roots\}

Capability for root operations.

Deprecated in protocol 2026-07-28 (SEP-2577) but still carried there as an
empty object (`list_changed` exists only through 2025-11-25).

##### RootsCapability \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_roots_rootscapability\}

Capability for root operations.

Deprecated in protocol 2026-07-28 (SEP-2577) but still carried there as an
empty object (`list_changed` exists only through 2025-11-25).

###### listChanged \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_roots_rootscapability_listchanged\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### sampling \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling\}

Sampling capability structure. Deprecated in 2026-07-28 (SEP-2577); shape unchanged.

##### SamplingCapability \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability\}

Sampling capability structure. Deprecated in 2026-07-28 (SEP-2577); shape unchanged.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### context \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability_context\}

Capability for context inclusion during sampling.

Indicates support for non-'none' values in the includeContext parameter.
SOFT-DEPRECATED: New implementations should use tools parameter instead.

##### SamplingContextCapability \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability_context_samplingcontextcapability\}

Capability for context inclusion during sampling.

Indicates support for non-'none' values in the includeContext parameter.
SOFT-DEPRECATED: New implementations should use tools parameter instead.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tools \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability_tools\}

Capability indicating support for tool calling during sampling.

When present in ClientCapabilities.sampling, indicates that the client
supports the tools and toolChoice parameters in sampling requests.

##### SamplingToolsCapability \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability_tools_samplingtoolscapability\}

Capability indicating support for tool calling during sampling.

When present in ClientCapabilities.sampling, indicates that the client
supports the tools and toolChoice parameters in sampling requests.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tasks \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks\}

Capability for client tasks operations (2025-11-25 only).

##### ClientTasksCapability \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability\}

Capability for client tasks operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### cancel \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_cancel\}

Capability for tasks cancel operations (2025-11-25 only).

##### TasksCancelCapability \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_cancel_taskscancelcapability\}

Capability for tasks cancel operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### list \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_list\}

Capability for tasks listing operations (2025-11-25 only).

##### TasksListCapability \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_list_taskslistcapability\}

Capability for tasks listing operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### requests \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests\}

Specifies which request types the client can augment with tasks (2025-11-25 only).

##### ClientTasksRequestsCapability \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability\}

Specifies which request types the client can augment with tasks (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### elicitation \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_elicitation\}

Capability for task-augmented elicitation operations (2025-11-25 only).

##### TasksElicitationCapability \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_elicitation_taskselicitationcapability\}

Capability for task-augmented elicitation operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### create \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_elicitation_taskselicitationcapability_create\}

Capability for task-augmented elicitation/create requests (2025-11-25 only).

##### TasksCreateElicitationCapability \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_elicitation_taskselicitationcapability_create_taskscreateelicitationcapability\}

Capability for task-augmented elicitation/create requests (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### sampling \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_sampling\}

Capability for task-augmented sampling operations (2025-11-25 only).

##### TasksSamplingCapability \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_sampling_taskssamplingcapability\}

Capability for task-augmented sampling operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### createMessage \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_sampling_taskssamplingcapability_createmessage\}

Capability for task-augmented sampling/createMessage requests (2025-11-25 only).

##### TasksCreateMessageCapability \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_sampling_taskssamplingcapability_createmessage_taskscreatemessagecapability\}

Capability for task-augmented sampling/createMessage requests (2025-11-25 only).

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### resources \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources\}

##### MCPResource \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource\}

###### AdditionalProperties \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_additionalproperties\}

###### _meta \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource__meta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### annotations \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_annotations\}

Optional annotations the client can use to inform how objects are used or displayed.

##### Annotations \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_annotations_annotations\}

Optional annotations the client can use to inform how objects are used or displayed.

###### audience \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_annotations_annotations_audience\}

###### lastModified \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_annotations_annotations_lastmodified\}

###### priority \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_annotations_annotations_priority\}

###### description \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_description\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### icons \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_icons\}

##### MCPServerIcon \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon_sizes\}

###### src \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon_src\}

###### theme \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon_theme\}

###### mimeType \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_mimetype\}

###### name \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_name\}

###### size \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_size\}

###### title \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_title\}

###### uri \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_resources_mcpresource_uri\}

###### title \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_title\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools\}

##### MCPServerCardTool \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool\}

###### AdditionalProperties \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### _meta \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta\}

Typed _meta for MCP tools.

Only the 'ui' field is typed. Other fields are allowed via extra="allow".

##### MCPToolMeta \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta\}

Typed _meta for MCP tools.

Only the 'ui' field is typed. Other fields are allowed via extra="allow".

###### AdditionalProperties \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### ai.mistral/turbine \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine\}

##### TurbineToolMeta \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### locale \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale\}

##### TurbineToolLocale \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale\}

###### description \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_description\}

###### done_description \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_done_description\}

###### name \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_name\}

###### usage_sentence \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_usage_sentence\}

###### working_description \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_working_description\}

###### private_execution \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_private_execution\}

###### timeout \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_timeout\}

###### tool_type \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_tool_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### ui \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui\}

UI metadata for tools that reference UI resources.

##### MCPUIToolMeta \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui_mcpuitoolmeta\}

UI metadata for tools that reference UI resources.

###### AdditionalProperties \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui_mcpuitoolmeta_additionalproperties\}

###### resourceUri \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui_mcpuitoolmeta_resourceuri\}

###### visibility \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui_mcpuitoolmeta_visibility\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### annotations \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations\}

Additional properties describing a Tool to clients.

NOTE: all properties in ToolAnnotations are **hints**.
They are not guaranteed to provide a faithful description of
tool behavior (including descriptive properties like `title`).

Clients should never make tool use decisions based on ToolAnnotations
received from untrusted servers.

##### ToolAnnotations \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations\}

Additional properties describing a Tool to clients.

NOTE: all properties in ToolAnnotations are **hints**.
They are not guaranteed to provide a faithful description of
tool behavior (including descriptive properties like `title`).

Clients should never make tool use decisions based on ToolAnnotations
received from untrusted servers.

###### destructiveHint \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_destructivehint\}

###### idempotentHint \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_idempotenthint\}

###### openWorldHint \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_openworldhint\}

###### readOnlyHint \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_readonlyhint\}

###### title \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_title\}

###### description \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_description\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### execution \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_execution\}

Execution-related properties for a tool (2025-11-25 only).

##### ToolExecution \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_execution_toolexecution\}

Execution-related properties for a tool (2025-11-25 only).

###### taskSupport \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_execution_toolexecution_tasksupport\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### icons \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons\}

##### MCPServerIcon \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon_sizes\}

###### src \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon_src\}

###### theme \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon_theme\}

###### inputSchema \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_inputschema\}

###### name \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_name\}

###### outputSchema \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_outputschema\}

###### title \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_tools_mcpservercardtool_title\}

###### version \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_version\}

Server version (semantic versioning preferred)

###### websiteUrl \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_server_card_mcpservercard_websiteurl\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### supported_auth_methods \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods\}

##### PublicAuthenticationMethod \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod\}

Public view of an authentication method, without secrets.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### global_headers \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_global_headers\}

##### GlobalHeaderValue \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_global_headers_globalheadervalue\}

Value of a connector-wide header. ``value`` is plaintext in memory so create
round-trips and encryption-at-rest keep the real value; secrets are redacted only
on JSON serialization (API responses).

###### is_secret \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_global_headers_globalheadervalue_is_secret\}

_Default Value:_ `true`

###### value \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_global_headers_globalheadervalue_value\}

###### grant_type \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_grant_type\}

###### has_default_credentials \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_has_default_credentials\}

Deprecated: we removed the concept of connector level default credentials. Always false.

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_headers\}

##### ConnectorAuthenticationHeader \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_headers_connectorauthenticationheader\}

###### is_required \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_headers_connectorauthenticationheader_is_required\}

_Default Value:_ `true`

###### is_secret \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_headers_connectorauthenticationheader_is_secret\}

_Default Value:_ `true`

###### name \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_headers_connectorauthenticationheader_name\}

###### method_type \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_method_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### oauth2_server_metadata \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

##### ExtendedOAuthServerMetadata \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

###### authorization_endpoint \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_endpoint\}

###### authorization_grant_profiles_supported \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_grant_profiles_supported\}

###### authorization_response_iss_parameter_supported \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_response_iss_parameter_supported\}

###### client_id_metadata_document_supported \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_client_id_metadata_document_supported\}

###### code_challenge_methods_supported \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_code_challenge_methods_supported\}

###### grant_types_supported \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_grant_types_supported\}

###### introspection_endpoint \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint\}

###### introspection_endpoint_auth_methods_supported \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_methods_supported\}

###### introspection_endpoint_auth_signing_alg_values_supported \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_signing_alg_values_supported\}

###### issuer \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_issuer\}

###### op_policy_uri \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_op_policy_uri\}

###### op_tos_uri \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_op_tos_uri\}

###### registration_endpoint \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_registration_endpoint\}

###### response_modes_supported \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_response_modes_supported\}

###### response_types_supported \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_response_types_supported\}

###### revocation_endpoint \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint\}

###### revocation_endpoint_auth_methods_supported \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_methods_supported\}

###### revocation_endpoint_auth_signing_alg_values_supported \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_signing_alg_values_supported\}

###### scopes_supported \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_scopes_supported\}

###### service_documentation \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_service_documentation\}

###### token_endpoint \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint\}

###### token_endpoint_auth_methods_supported \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_methods_supported\}

###### token_endpoint_auth_signing_alg_values_supported \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_signing_alg_values_supported\}

###### ui_locales_supported \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_ui_locales_supported\}

###### x_resource_url \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_x_resource_url\}

###### x_scope \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_x_scope\}

###### x_source \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_x_source\}

How a connector's OAuth server metadata was obtained.

###### token_endpoint_auth_method \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supported_auth_methods_publicauthenticationmethod_token_endpoint_auth_method\}

###### supports_mcp \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_supports_mcp\}

Whether this connector exposes an MCP-compatible tool interface.

###### system_prompt \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_system_prompt\}

###### title \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_title\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_tools\}

##### ConnectorTool \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_tools_connectortool\}

###### active \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_tools_connectortool_active\}

###### created_at \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_tools_connectortool_created_at\}

###### description \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_tools_connectortool_description\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### execution_config \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_tools_connectortool_execution_config\}

Not typed since mcp config can changed / not stable
we allow all extra fields and this is a dict
TODO: once mcp is stable, we need to type this

##### ExecutionConfig \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_tools_connectortool_execution_config_executionconfig\}

Not typed since mcp config can changed / not stable
we allow all extra fields and this is a dict
TODO: once mcp is stable, we need to type this

###### AdditionalProperties \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_tools_connectortool_execution_config_executionconfig_additionalproperties\}

###### type \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_tools_connectortool_execution_config_executionconfig_type\}

###### id \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_tools_connectortool_id\}

###### jsonschema \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_tools_connectortool_jsonschema\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### locale \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_tools_connectortool_locale\}

##### ConnectorToolLocale \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_tools_connectortool_locale_connectortoollocale\}

###### description \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_tools_connectortool_locale_connectortoollocale_description\}

###### name \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_tools_connectortool_locale_connectortoollocale_name\}

###### usage_sentence \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_tools_connectortool_locale_connectortoollocale_usage_sentence\}

###### modified_at \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_tools_connectortool_modified_at\}

###### name \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_tools_connectortool_name\}

###### system_prompt \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_tools_connectortool_system_prompt\}

###### visibility \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_tools_connectortool_visibility\}

###### visibility \{#operation-connector_update_v1_responses_200_application-json_mcpconnector_visibility\}

##### HTTPConnector \{#operation-connector_update_v1_responses_200_application-json_httpconnector\}

###### blocked_by \{#operation-connector_update_v1_responses_200_application-json_httpconnector_blocked_by\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### connection_credentials \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_credentials\}

##### AuthenticationConfiguration \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_credentials_authenticationconfiguration\}

###### authentication_type \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_credentials_authenticationconfiguration_authentication_type\}

###### creator_id \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_credentials_authenticationconfiguration_creator_id\}

###### is_default \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_credentials_authenticationconfiguration_is_default\}

_Default Value:_ `false`

###### name \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_credentials_authenticationconfiguration_name\}

###### scope \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_credentials_authenticationconfiguration_scope\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### status \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_credentials_authenticationconfiguration_status\}

##### CredentialsStatus \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus\}

###### error_http_code \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus_error_http_code\}

HTTP status codes and reason phrases

Status codes from the following RFCs are all observed:

* RFC 7231: Hypertext Transfer Protocol (HTTP/1.1), obsoletes 2616
* RFC 6585: Additional HTTP Status Codes
* RFC 3229: Delta encoding in HTTP
* RFC 4918: HTTP Extensions for WebDAV, obsoletes 2518
* RFC 5842: Binding Extensions to WebDAV
* RFC 7238: Permanent Redirect
* RFC 2295: Transparent Content Negotiation in HTTP
* RFC 2774: An HTTP Extension Framework
* RFC 7725: An HTTP Status Code to Report Legal Obstacles
* RFC 7540: Hypertext Transfer Protocol Version 2 (HTTP/2)
* RFC 2324: Hyper Text Coffee Pot Control Protocol (HTCPCP/1.0)
* RFC 8297: An HTTP Status Code for Indicating Hints
* RFC 8470: Using Early Data in HTTP

###### error_message \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus_error_message\}

###### last_checked_at \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus_last_checked_at\}

###### status_type \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_credentials_authenticationconfiguration_status_credentialsstatus_status_type\}

###### title \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_credentials_authenticationconfiguration_title\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### connection_preferences \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_preferences\}

##### ConnectionPreference \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference\}

###### consumer_type \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_consumer_type\}

###### http_proxy_enabled \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_http_proxy_enabled\}

Whether raw HTTP calls through this connector are allowed at this level. Only applies to HTTP connectors: null when the level has no opinion, always the case for other connectors. False at any level switches them off for this level and the ones below.

###### is_default \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_is_default\}

Deprecated: always `true`.

###### name \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_name\}

Deprecated: always `default`, a connection holds a single preference.

_Default Value:_ `"default"`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_configuration \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration\}

##### ToolExecutionConfiguration \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration\}

###### exclude \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_exclude\}

###### include \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_include\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### requires_confirmation \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation\}

##### LogicalExpression \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### expressions \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression_expressions\}

##### ToolProperties \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression_expressions_toolproperties\}

###### read_only \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression_expressions_toolproperties_read_only\}

###### type \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_logicalexpression_type\}

##### ToolProperties \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_toolproperties\}

###### read_only \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_requires_confirmation_toolproperties_read_only\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### skip_confirmation \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation\}

##### LogicalExpression \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### expressions \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression_expressions\}

##### ToolProperties \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression_expressions_toolproperties\}

###### read_only \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression_expressions_toolproperties_read_only\}

###### type \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_logicalexpression_type\}

##### ToolProperties \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_toolproperties\}

###### read_only \{#operation-connector_update_v1_responses_200_application-json_httpconnector_connection_preferences_connectionpreference_tool_configuration_toolexecutionconfiguration_skip_confirmation_toolproperties_read_only\}

###### created_at \{#operation-connector_update_v1_responses_200_application-json_httpconnector_created_at\}

###### creator_id \{#operation-connector_update_v1_responses_200_application-json_httpconnector_creator_id\}

###### description \{#operation-connector_update_v1_responses_200_application-json_httpconnector_description\}

###### icon_url \{#operation-connector_update_v1_responses_200_application-json_httpconnector_icon_url\}

###### id \{#operation-connector_update_v1_responses_200_application-json_httpconnector_id\}

###### is_authenticated \{#operation-connector_update_v1_responses_200_application-json_httpconnector_is_authenticated\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### locale \{#operation-connector_update_v1_responses_200_application-json_httpconnector_locale\}

##### ConnectorLocale \{#operation-connector_update_v1_responses_200_application-json_httpconnector_locale_connectorlocale\}

###### description \{#operation-connector_update_v1_responses_200_application-json_httpconnector_locale_connectorlocale_description\}

###### name \{#operation-connector_update_v1_responses_200_application-json_httpconnector_locale_connectorlocale_name\}

###### usage_sentence \{#operation-connector_update_v1_responses_200_application-json_httpconnector_locale_connectorlocale_usage_sentence\}

###### mistral \{#operation-connector_update_v1_responses_200_application-json_httpconnector_mistral\}

_Default Value:_ `false`

###### modified_at \{#operation-connector_update_v1_responses_200_application-json_httpconnector_modified_at\}

###### name \{#operation-connector_update_v1_responses_200_application-json_httpconnector_name\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### openapi_spec \{#operation-connector_update_v1_responses_200_application-json_httpconnector_openapi_spec\}

The OpenAPI spec the connector tools are converted from. Null when it has none.

##### ConnectorOpenApiSpec \{#operation-connector_update_v1_responses_200_application-json_httpconnector_openapi_spec_connectoropenapispec\}

The OpenAPI spec the connector tools are converted from. Null when it has none.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### source \{#operation-connector_update_v1_responses_200_application-json_httpconnector_openapi_spec_connectoropenapispec_source\}

Where the spec came from. Null when unknown, e.g. a file uploaded without a name, or hidden, e.g. on Mistral connectors.

##### OpenApiUrlSource \{#operation-connector_update_v1_responses_200_application-json_httpconnector_openapi_spec_connectoropenapispec_source_openapiurlsource\}

###### type \{#operation-connector_update_v1_responses_200_application-json_httpconnector_openapi_spec_connectoropenapispec_source_openapiurlsource_type\}

_Default Value:_ `"url"`

###### url \{#operation-connector_update_v1_responses_200_application-json_httpconnector_openapi_spec_connectoropenapispec_source_openapiurlsource_url\}

The URL the spec was downloaded from, without its userinfo, query string and fragment.

##### OpenApiFileSource \{#operation-connector_update_v1_responses_200_application-json_httpconnector_openapi_spec_connectoropenapispec_source_openapifilesource\}

###### filename \{#operation-connector_update_v1_responses_200_application-json_httpconnector_openapi_spec_connectoropenapispec_source_openapifilesource_filename\}

The name of the uploaded file.

###### type \{#operation-connector_update_v1_responses_200_application-json_httpconnector_openapi_spec_connectoropenapispec_source_openapifilesource_type\}

_Default Value:_ `"file"`

###### owner_id \{#operation-connector_update_v1_responses_200_application-json_httpconnector_owner_id\}

###### owner_type \{#operation-connector_update_v1_responses_200_application-json_httpconnector_owner_type\}

###### private_tool_execution \{#operation-connector_update_v1_responses_200_application-json_httpconnector_private_tool_execution\}

###### protocol \{#operation-connector_update_v1_responses_200_application-json_httpconnector_protocol\}

###### server \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### server_card \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card\}

##### MCPServerCard \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard\}

###### $schema \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_$schema\}

URL to the JSON schema definition

###### AdditionalProperties \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### _meta \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard__meta\}

Typed _meta for MCP server cards.

Only the 'turbine' field is typed. Other fields are allowed via extra="allow".

##### MCPServerCardMeta \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta\}

Typed _meta for MCP server cards.

Only the 'turbine' field is typed. Other fields are allowed via extra="allow".

###### AdditionalProperties \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### ai.mistral/turbine \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine\}

##### TurbineMeta \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### locale \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale\}

##### ServerLocale \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale\}

###### description \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_description\}

###### done_description \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_done_description\}

###### name \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_name\}

###### usage_sentence \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_usage_sentence\}

###### working_description \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_locale_serverlocale_working_description\}

###### system_prompt_name \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard__meta_mcpservercardmeta_ai.mistral/turbine_turbinemeta_system_prompt_name\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### capabilities \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities\}

Capabilities that a server may support. Not a closed set.

##### ServerCapabilities \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities\}

Capabilities that a server may support. Not a closed set.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### completions \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_completions\}

Capability for completions operations.

##### CompletionsCapability \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_completions_completionscapability\}

Capability for completions operations.

###### experimental \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_experimental\}

###### extensions \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_extensions\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### logging \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_logging\}

Capability for logging operations.

##### LoggingCapability \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_logging_loggingcapability\}

Capability for logging operations.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompts \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_prompts\}

Capability for prompts operations.

##### PromptsCapability \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_prompts_promptscapability\}

Capability for prompts operations.

###### listChanged \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_prompts_promptscapability_listchanged\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### resources \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_resources\}

Capability for resources operations.

##### ResourcesCapability \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_resources_resourcescapability\}

Capability for resources operations.

###### listChanged \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_resources_resourcescapability_listchanged\}

###### subscribe \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_resources_resourcescapability_subscribe\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tasks \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks\}

Capability for server tasks operations (2025-11-25 only).

##### ServerTasksCapability \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability\}

Capability for server tasks operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### cancel \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_cancel\}

Capability for tasks cancel operations (2025-11-25 only).

##### TasksCancelCapability \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_cancel_taskscancelcapability\}

Capability for tasks cancel operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### list \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_list\}

Capability for tasks listing operations (2025-11-25 only).

##### TasksListCapability \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_list_taskslistcapability\}

Capability for tasks listing operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### requests \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests\}

Specifies which request types the server can augment with tasks (2025-11-25 only).

##### ServerTasksRequestsCapability \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability\}

Specifies which request types the server can augment with tasks (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tools \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability_tools\}

Capability for task-augmented tool operations (2025-11-25 only).

##### TasksToolsCapability \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability_tools_taskstoolscapability\}

Capability for task-augmented tool operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### call \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability_tools_taskstoolscapability_call\}

Capability for task-augmented tools/call requests (2025-11-25 only).

##### TasksCallCapability \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tasks_servertaskscapability_requests_servertasksrequestscapability_tools_taskstoolscapability_call_taskscallcapability\}

Capability for task-augmented tools/call requests (2025-11-25 only).

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tools\}

Capability for tools operations.

##### ToolsCapability \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tools_toolscapability\}

Capability for tools operations.

###### listChanged \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_capabilities_servercapabilities_tools_toolscapability_listchanged\}

###### description \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_description\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### icons \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_icons\}

##### MCPServerIcon \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_icons_mcpservericon_sizes\}

###### src \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_icons_mcpservericon_src\}

###### theme \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_icons_mcpservericon_theme\}

###### name \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_name\}

Server identifier in reverse-DNS format with exactly one /

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### prompts \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts\}

##### MCPPrompt \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt\}

###### AdditionalProperties \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_additionalproperties\}

###### _meta \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt__meta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### arguments \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments\}

##### PromptArgument \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument\}

Describes an argument that a prompt can accept.

###### description \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument_description\}

###### name \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument_name\}

###### required \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument_required\}

###### title \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_arguments_promptargument_title\}

###### description \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_description\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### icons \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_icons\}

##### MCPServerIcon \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon_sizes\}

###### src \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon_src\}

###### theme \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_icons_mcpservericon_theme\}

###### name \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_name\}

###### title \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_prompts_mcpprompt_title\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### remotes \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes\}

##### MCPServerRemote \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote\}

Remote transport endpoint (SEP-2127).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### authentication \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_authentication\}

Authentication requirements for a remote transport (SEP-2127).

##### MCPServerAuthenticationRequirement \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_authentication_mcpserverauthenticationrequirement\}

Authentication requirements for a remote transport (SEP-2127).

###### required \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_authentication_mcpserverauthenticationrequirement_required\}

Whether authentication is mandatory

###### schemes \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_authentication_mcpserverauthenticationrequirement_schemes\}

Supported schemes (e.g. ['bearer', 'oauth2'])

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers\}

##### MCPServerRemoteHeader \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader\}

Header definition for a remote transport (SEP-2127).

###### choices \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_choices\}

###### default \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_default\}

###### description \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_description\}

Human-readable description of the header

###### isRequired \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_isrequired\}

###### isSecret \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_issecret\}

###### name \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_headers_mcpserverremoteheader_name\}

Header name

###### supportedProtocolVersions \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_supportedprotocolversions\}

###### type \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_type\}

Transport type

###### url \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_remotes_mcpserverremote_url\}

Transport endpoint URL

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### repository \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_repository\}

Source repository information (SEP-2127).

##### MCPServerRepository \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_repository_mcpserverrepository\}

Source repository information (SEP-2127).

###### source \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_repository_mcpserverrepository_source\}

Source identifier (e.g. 'github')

###### subfolder \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_repository_mcpserverrepository_subfolder\}

###### url \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_repository_mcpserverrepository_url\}

Repository URL

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### requires \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires\}

Capabilities a client may support.

Not a closed set: any client can define additional capabilities. Sent once in
`initialize` through 2025-11-25; per-request in `_meta` on 2026-07-28.

##### ClientCapabilities \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities\}

Capabilities a client may support.

Not a closed set: any client can define additional capabilities. Sent once in
`initialize` through 2025-11-25; per-request in `_meta` on 2026-07-28.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### elicitation \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation\}

Capability for elicitation operations.

Clients must support at least one mode (form or url).

##### ElicitationCapability \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability\}

Capability for elicitation operations.

Clients must support at least one mode (form or url).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### form \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability_form\}

Capability for form mode elicitation.

##### FormElicitationCapability \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability_form_formelicitationcapability\}

Capability for form mode elicitation.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### url \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability_url\}

Capability for URL mode elicitation (2025-11-25+).

##### UrlElicitationCapability \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_elicitation_elicitationcapability_url_urlelicitationcapability\}

Capability for URL mode elicitation (2025-11-25+).

###### experimental \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_experimental\}

###### extensions \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_extensions\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### roots \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_roots\}

Capability for root operations.

Deprecated in protocol 2026-07-28 (SEP-2577) but still carried there as an
empty object (`list_changed` exists only through 2025-11-25).

##### RootsCapability \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_roots_rootscapability\}

Capability for root operations.

Deprecated in protocol 2026-07-28 (SEP-2577) but still carried there as an
empty object (`list_changed` exists only through 2025-11-25).

###### listChanged \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_roots_rootscapability_listchanged\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### sampling \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling\}

Sampling capability structure. Deprecated in 2026-07-28 (SEP-2577); shape unchanged.

##### SamplingCapability \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability\}

Sampling capability structure. Deprecated in 2026-07-28 (SEP-2577); shape unchanged.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### context \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability_context\}

Capability for context inclusion during sampling.

Indicates support for non-'none' values in the includeContext parameter.
SOFT-DEPRECATED: New implementations should use tools parameter instead.

##### SamplingContextCapability \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability_context_samplingcontextcapability\}

Capability for context inclusion during sampling.

Indicates support for non-'none' values in the includeContext parameter.
SOFT-DEPRECATED: New implementations should use tools parameter instead.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tools \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability_tools\}

Capability indicating support for tool calling during sampling.

When present in ClientCapabilities.sampling, indicates that the client
supports the tools and toolChoice parameters in sampling requests.

##### SamplingToolsCapability \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_sampling_samplingcapability_tools_samplingtoolscapability\}

Capability indicating support for tool calling during sampling.

When present in ClientCapabilities.sampling, indicates that the client
supports the tools and toolChoice parameters in sampling requests.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tasks \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks\}

Capability for client tasks operations (2025-11-25 only).

##### ClientTasksCapability \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability\}

Capability for client tasks operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### cancel \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_cancel\}

Capability for tasks cancel operations (2025-11-25 only).

##### TasksCancelCapability \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_cancel_taskscancelcapability\}

Capability for tasks cancel operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### list \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_list\}

Capability for tasks listing operations (2025-11-25 only).

##### TasksListCapability \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_list_taskslistcapability\}

Capability for tasks listing operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### requests \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests\}

Specifies which request types the client can augment with tasks (2025-11-25 only).

##### ClientTasksRequestsCapability \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability\}

Specifies which request types the client can augment with tasks (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### elicitation \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_elicitation\}

Capability for task-augmented elicitation operations (2025-11-25 only).

##### TasksElicitationCapability \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_elicitation_taskselicitationcapability\}

Capability for task-augmented elicitation operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### create \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_elicitation_taskselicitationcapability_create\}

Capability for task-augmented elicitation/create requests (2025-11-25 only).

##### TasksCreateElicitationCapability \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_elicitation_taskselicitationcapability_create_taskscreateelicitationcapability\}

Capability for task-augmented elicitation/create requests (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### sampling \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_sampling\}

Capability for task-augmented sampling operations (2025-11-25 only).

##### TasksSamplingCapability \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_sampling_taskssamplingcapability\}

Capability for task-augmented sampling operations (2025-11-25 only).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### createMessage \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_sampling_taskssamplingcapability_createmessage\}

Capability for task-augmented sampling/createMessage requests (2025-11-25 only).

##### TasksCreateMessageCapability \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_requires_clientcapabilities_tasks_clienttaskscapability_requests_clienttasksrequestscapability_sampling_taskssamplingcapability_createmessage_taskscreatemessagecapability\}

Capability for task-augmented sampling/createMessage requests (2025-11-25 only).

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### resources \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources\}

##### MCPResource \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource\}

###### AdditionalProperties \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_additionalproperties\}

###### _meta \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource__meta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### annotations \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_annotations\}

Optional annotations the client can use to inform how objects are used or displayed.

##### Annotations \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_annotations_annotations\}

Optional annotations the client can use to inform how objects are used or displayed.

###### audience \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_annotations_annotations_audience\}

###### lastModified \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_annotations_annotations_lastmodified\}

###### priority \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_annotations_annotations_priority\}

###### description \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_description\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### icons \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_icons\}

##### MCPServerIcon \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon_sizes\}

###### src \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon_src\}

###### theme \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_icons_mcpservericon_theme\}

###### mimeType \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_mimetype\}

###### name \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_name\}

###### size \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_size\}

###### title \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_title\}

###### uri \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_resources_mcpresource_uri\}

###### title \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_title\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools\}

##### MCPServerCardTool \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool\}

###### AdditionalProperties \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### _meta \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta\}

Typed _meta for MCP tools.

Only the 'ui' field is typed. Other fields are allowed via extra="allow".

##### MCPToolMeta \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta\}

Typed _meta for MCP tools.

Only the 'ui' field is typed. Other fields are allowed via extra="allow".

###### AdditionalProperties \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### ai.mistral/turbine \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine\}

##### TurbineToolMeta \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### locale \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale\}

##### TurbineToolLocale \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale\}

###### description \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_description\}

###### done_description \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_done_description\}

###### name \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_name\}

###### usage_sentence \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_usage_sentence\}

###### working_description \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_locale_turbinetoollocale_working_description\}

###### private_execution \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_private_execution\}

###### timeout \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_timeout\}

###### tool_type \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ai.mistral/turbine_turbinetoolmeta_tool_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### ui \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui\}

UI metadata for tools that reference UI resources.

##### MCPUIToolMeta \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui_mcpuitoolmeta\}

UI metadata for tools that reference UI resources.

###### AdditionalProperties \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui_mcpuitoolmeta_additionalproperties\}

###### resourceUri \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui_mcpuitoolmeta_resourceuri\}

###### visibility \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool__meta_mcptoolmeta_ui_mcpuitoolmeta_visibility\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### annotations \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations\}

Additional properties describing a Tool to clients.

NOTE: all properties in ToolAnnotations are **hints**.
They are not guaranteed to provide a faithful description of
tool behavior (including descriptive properties like `title`).

Clients should never make tool use decisions based on ToolAnnotations
received from untrusted servers.

##### ToolAnnotations \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations\}

Additional properties describing a Tool to clients.

NOTE: all properties in ToolAnnotations are **hints**.
They are not guaranteed to provide a faithful description of
tool behavior (including descriptive properties like `title`).

Clients should never make tool use decisions based on ToolAnnotations
received from untrusted servers.

###### destructiveHint \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_destructivehint\}

###### idempotentHint \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_idempotenthint\}

###### openWorldHint \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_openworldhint\}

###### readOnlyHint \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_readonlyhint\}

###### title \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_annotations_toolannotations_title\}

###### description \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_description\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### execution \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_execution\}

Execution-related properties for a tool (2025-11-25 only).

##### ToolExecution \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_execution_toolexecution\}

Execution-related properties for a tool (2025-11-25 only).

###### taskSupport \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_execution_toolexecution_tasksupport\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### icons \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons\}

##### MCPServerIcon \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon\}

An optionally-sized icon for display in a user interface (2025-11-25+).

###### mimeType \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon_mimetype\}

###### sizes \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon_sizes\}

###### src \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon_src\}

###### theme \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_icons_mcpservericon_theme\}

###### inputSchema \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_inputschema\}

###### name \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_name\}

###### outputSchema \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_outputschema\}

###### title \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_tools_mcpservercardtool_title\}

###### version \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_version\}

Server version (semantic versioning preferred)

###### websiteUrl \{#operation-connector_update_v1_responses_200_application-json_httpconnector_server_card_mcpservercard_websiteurl\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### supported_auth_methods \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods\}

##### PublicAuthenticationMethod \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod\}

Public view of an authentication method, without secrets.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### global_headers \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_global_headers\}

##### GlobalHeaderValue \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_global_headers_globalheadervalue\}

Value of a connector-wide header. ``value`` is plaintext in memory so create
round-trips and encryption-at-rest keep the real value; secrets are redacted only
on JSON serialization (API responses).

###### is_secret \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_global_headers_globalheadervalue_is_secret\}

_Default Value:_ `true`

###### value \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_global_headers_globalheadervalue_value\}

###### grant_type \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_grant_type\}

###### has_default_credentials \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_has_default_credentials\}

Deprecated: we removed the concept of connector level default credentials. Always false.

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_headers\}

##### ConnectorAuthenticationHeader \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_headers_connectorauthenticationheader\}

###### is_required \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_headers_connectorauthenticationheader_is_required\}

_Default Value:_ `true`

###### is_secret \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_headers_connectorauthenticationheader_is_secret\}

_Default Value:_ `true`

###### name \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_headers_connectorauthenticationheader_name\}

###### method_type \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_method_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### oauth2_server_metadata \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

##### ExtendedOAuthServerMetadata \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata\}

Custom superset of RFC 8414 OAuth 2.0 Authorization Server Metadata.

Stored at connector creation time (provided for HTTP connectors, discovered via .well-known for MCP).
Mirrors the shape of .well-known/oauth-authorization-server responses.

###### authorization_endpoint \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_endpoint\}

###### authorization_grant_profiles_supported \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_grant_profiles_supported\}

###### authorization_response_iss_parameter_supported \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_authorization_response_iss_parameter_supported\}

###### client_id_metadata_document_supported \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_client_id_metadata_document_supported\}

###### code_challenge_methods_supported \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_code_challenge_methods_supported\}

###### grant_types_supported \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_grant_types_supported\}

###### introspection_endpoint \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint\}

###### introspection_endpoint_auth_methods_supported \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_methods_supported\}

###### introspection_endpoint_auth_signing_alg_values_supported \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_introspection_endpoint_auth_signing_alg_values_supported\}

###### issuer \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_issuer\}

###### op_policy_uri \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_op_policy_uri\}

###### op_tos_uri \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_op_tos_uri\}

###### registration_endpoint \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_registration_endpoint\}

###### response_modes_supported \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_response_modes_supported\}

###### response_types_supported \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_response_types_supported\}

###### revocation_endpoint \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint\}

###### revocation_endpoint_auth_methods_supported \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_methods_supported\}

###### revocation_endpoint_auth_signing_alg_values_supported \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_revocation_endpoint_auth_signing_alg_values_supported\}

###### scopes_supported \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_scopes_supported\}

###### service_documentation \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_service_documentation\}

###### token_endpoint \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint\}

###### token_endpoint_auth_methods_supported \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_methods_supported\}

###### token_endpoint_auth_signing_alg_values_supported \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_token_endpoint_auth_signing_alg_values_supported\}

###### ui_locales_supported \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_ui_locales_supported\}

###### x_resource_url \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_x_resource_url\}

###### x_scope \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_x_scope\}

###### x_source \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_oauth2_server_metadata_extendedoauthservermetadata_x_source\}

How a connector's OAuth server metadata was obtained.

###### token_endpoint_auth_method \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supported_auth_methods_publicauthenticationmethod_token_endpoint_auth_method\}

###### supports_mcp \{#operation-connector_update_v1_responses_200_application-json_httpconnector_supports_mcp\}

Whether this connector exposes an MCP-compatible tool interface.

###### system_prompt \{#operation-connector_update_v1_responses_200_application-json_httpconnector_system_prompt\}

###### title \{#operation-connector_update_v1_responses_200_application-json_httpconnector_title\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-connector_update_v1_responses_200_application-json_httpconnector_tools\}

##### ConnectorTool \{#operation-connector_update_v1_responses_200_application-json_httpconnector_tools_connectortool\}

###### active \{#operation-connector_update_v1_responses_200_application-json_httpconnector_tools_connectortool_active\}

###### created_at \{#operation-connector_update_v1_responses_200_application-json_httpconnector_tools_connectortool_created_at\}

###### description \{#operation-connector_update_v1_responses_200_application-json_httpconnector_tools_connectortool_description\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### execution_config \{#operation-connector_update_v1_responses_200_application-json_httpconnector_tools_connectortool_execution_config\}

Not typed since mcp config can changed / not stable
we allow all extra fields and this is a dict
TODO: once mcp is stable, we need to type this

##### ExecutionConfig \{#operation-connector_update_v1_responses_200_application-json_httpconnector_tools_connectortool_execution_config_executionconfig\}

Not typed since mcp config can changed / not stable
we allow all extra fields and this is a dict
TODO: once mcp is stable, we need to type this

###### AdditionalProperties \{#operation-connector_update_v1_responses_200_application-json_httpconnector_tools_connectortool_execution_config_executionconfig_additionalproperties\}

###### type \{#operation-connector_update_v1_responses_200_application-json_httpconnector_tools_connectortool_execution_config_executionconfig_type\}

###### id \{#operation-connector_update_v1_responses_200_application-json_httpconnector_tools_connectortool_id\}

###### jsonschema \{#operation-connector_update_v1_responses_200_application-json_httpconnector_tools_connectortool_jsonschema\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### locale \{#operation-connector_update_v1_responses_200_application-json_httpconnector_tools_connectortool_locale\}

##### ConnectorToolLocale \{#operation-connector_update_v1_responses_200_application-json_httpconnector_tools_connectortool_locale_connectortoollocale\}

###### description \{#operation-connector_update_v1_responses_200_application-json_httpconnector_tools_connectortool_locale_connectortoollocale_description\}

###### name \{#operation-connector_update_v1_responses_200_application-json_httpconnector_tools_connectortool_locale_connectortoollocale_name\}

###### usage_sentence \{#operation-connector_update_v1_responses_200_application-json_httpconnector_tools_connectortool_locale_connectortoollocale_usage_sentence\}

###### modified_at \{#operation-connector_update_v1_responses_200_application-json_httpconnector_tools_connectortool_modified_at\}

###### name \{#operation-connector_update_v1_responses_200_application-json_httpconnector_tools_connectortool_name\}

###### system_prompt \{#operation-connector_update_v1_responses_200_application-json_httpconnector_tools_connectortool_system_prompt\}

###### visibility \{#operation-connector_update_v1_responses_200_application-json_httpconnector_tools_connectortool_visibility\}

###### visibility \{#operation-connector_update_v1_responses_200_application-json_httpconnector_visibility\}
