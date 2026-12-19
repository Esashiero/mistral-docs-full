# Beta Triggers

Source: /api/endpoint/beta/triggers

> (beta) Triggers API.

## Beta Triggers Endpoints

(beta) Triggers API.

### <b>GET</b> /v1/triggers \{#operation-list_triggers_v1_triggers_get\}

_List Triggers_

List Triggers

cURL

```curl
curl https://api.mistral.ai/v1/triggers \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-list_triggers_v1_triggers_get_parameters\}

###### handler \{#operation-list_triggers_v1_triggers_get_parameters_handler\}

Filter by handler type

###### primitive_id \{#operation-list_triggers_v1_triggers_get_parameters_primitive_id\}

Filter by primitive ID (workflow, agent, or app)

###### event_source_id \{#operation-list_triggers_v1_triggers_get_parameters_event_source_id\}

Filter by event source ID (webhook id)

#### Responses Examples \{#operation-list_triggers_v1_triggers_get_responses-examples\}

200

```json
[
  {
    "action": {
      "primitive_id": "ipsum eiusmod",
      "type": "start_workflow"
    },
    "creator_id": "consequat do",
    "customer_id": "reprehenderit ut dolore",
    "event_source": {
      "created_at": "2025-10-07T20:56:01.974Z",
      "creator_id": "occaecat dolor sit",
      "expires_at": null,
      "http_method": "nostrud",
      "id": "aute aliqua aute commodo",
      "name": "irure",
      "organization_id": "dolor",
      "owner_type": "workspace",
      "provider": "slack",
      "signature_encoding": "hex",
      "signature_extractor_regex": null,
      "signature_hash_algorithm": "sha256",
      "signature_header_name": null,
      "signature_payload_pattern": null,
      "success_status_code": null,
      "timestamp_extractor_regex": null,
      "updated_at": "2025-10-07T20:56:01.974Z",
      "url": "sunt",
      "url_verified": null,
      "validity_period_second": null,
      "workspace_id": "nisi minim commodo irure minim"
    },
    "filters": null,
    "handler": "workflows",
    "id": "do do sint mollit",
    "organization_id": "occaecat",
    "owner_type": "workspace",
    "title": "fugiat",
    "workspace_id": "non nisi proident Lorem"
  }
]
```

#### Responses \{#operation-list_triggers_v1_triggers_get_responses\}

200

<FrontMatterDisplayType
/>

Successful Response

##### Trigger \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### action \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_action\}

##### TriggerAction \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_action_triggeraction\}

###### primitive_id \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_action_triggeraction_primitive_id\}

###### type \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_action_triggeraction_type\}

###### creator_id \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_creator_id\}

###### customer_id \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_customer_id\}

###### deactivated_at \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_deactivated_at\}

When the trigger was deactivated. Null while it is active

###### description \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_description\}

What this trigger is for. Null when not set

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### event_source \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_event_source\}

##### Webhook \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_event_source_webhook\}

###### created_at \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_event_source_webhook_created_at\}

###### creator_id \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_event_source_webhook_creator_id\}

###### description \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_event_source_webhook_description\}

###### event_id_pattern \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_event_source_webhook_event_id_pattern\}

###### event_type_path \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_event_source_webhook_event_type_path\}

###### event_type_pattern \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_event_source_webhook_event_type_pattern\}

###### expires_at \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_event_source_webhook_expires_at\}

###### http_method \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_event_source_webhook_http_method\}

###### id \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_event_source_webhook_id\}

###### name \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_event_source_webhook_name\}

###### organization_id \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_event_source_webhook_organization_id\}

###### owner_type \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_event_source_webhook_owner_type\}

###### provider \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_event_source_webhook_provider\}

###### signature_encoding \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_event_source_webhook_signature_encoding\}

###### signature_extractor_regex \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_event_source_webhook_signature_extractor_regex\}

###### signature_hash_algorithm \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_event_source_webhook_signature_hash_algorithm\}

###### signature_header_name \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_event_source_webhook_signature_header_name\}

###### signature_payload_pattern \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_event_source_webhook_signature_payload_pattern\}

###### success_status_code \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_event_source_webhook_success_status_code\}

###### timestamp_extractor_regex \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_event_source_webhook_timestamp_extractor_regex\}

###### timestamp_pattern \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_event_source_webhook_timestamp_pattern\}

###### updated_at \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_event_source_webhook_updated_at\}

###### url \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_event_source_webhook_url\}

###### url_verification_token \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_event_source_webhook_url_verification_token\}

Token the provider echoes back when verifying the URL (WhatsApp: the Verify token)

###### url_verified \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_event_source_webhook_url_verified\}

###### validity_period_second \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_event_source_webhook_validity_period_second\}

###### workspace_id \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_event_source_webhook_workspace_id\}

###### filters \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_filters\}

###### handler \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_handler\}

###### id \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_id\}

###### metadata \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_metadata\}

Optional key-value metadata for this trigger, at most 16 KiB as JSON.

###### organization_id \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_organization_id\}

###### owner_type \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_owner_type\}

###### state \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_state\}

###### title \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_title\}

###### workspace_id \{#operation-list_triggers_v1_triggers_get_responses_200_application-json_trigger_workspace_id\}

### <b>POST</b> /v1/triggers \{#operation-create_trigger_v1_triggers_post\}

_Create Trigger_

Create Trigger

cURL

```curl
curl https://api.mistral.ai/v1/triggers \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "action": {
    "primitive_id": "ipsum eiusmod",
    "type": "start_workflow"
  },
  "event_source_id": "consequat do",
  "handler": "workflows",
  "owner_type": "workspace",
  "title": "reprehenderit ut dolore"
}'
```

#### Request Example \{#operation-create_trigger_v1_triggers_post_request-examples\}

```json
{
  "action": {
    "primitive_id": "ipsum eiusmod",
    "type": "start_workflow"
  },
  "event_source_id": "consequat do",
  "handler": "workflows",
  "owner_type": "workspace",
  "title": "reprehenderit ut dolore"
}
```

#### Request Body \{#operation-create_trigger_v1_triggers_post_request\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### action \{#operation-create_trigger_v1_triggers_post_request_action\}

##### CreateTriggerAction \{#operation-create_trigger_v1_triggers_post_request_action_createtriggeraction\}

###### primitive_id \{#operation-create_trigger_v1_triggers_post_request_action_createtriggeraction_primitive_id\}

ID of the target primitive (workflow, agent, or app)

###### type \{#operation-create_trigger_v1_triggers_post_request_action_createtriggeraction_type\}

###### description \{#operation-create_trigger_v1_triggers_post_request_description\}

What this trigger is for. Surrounding whitespace is trimmed; a blank value is stored as null.

###### event_source_id \{#operation-create_trigger_v1_triggers_post_request_event_source_id\}

ID of the event source that fires this trigger

###### filters \{#operation-create_trigger_v1_triggers_post_request_filters\}

jmespath expression to filter events, e.g. event_type == 'push' && repository.name == 'dashboard'

###### handler \{#operation-create_trigger_v1_triggers_post_request_handler\}

###### metadata \{#operation-create_trigger_v1_triggers_post_request_metadata\}

Optional key-value metadata for this trigger, at most 16 KiB as JSON.

###### owner_type \{#operation-create_trigger_v1_triggers_post_request_owner_type\}

###### title \{#operation-create_trigger_v1_triggers_post_request_title\}

Human-readable title of the trigger

#### Responses Examples \{#operation-create_trigger_v1_triggers_post_responses-examples\}

201

```json
{
  "action": {
    "primitive_id": "ipsum eiusmod",
    "type": "start_workflow"
  },
  "creator_id": "consequat do",
  "customer_id": "reprehenderit ut dolore",
  "event_source": {
    "created_at": "2025-10-07T20:56:01.974Z",
    "creator_id": "occaecat dolor sit",
    "expires_at": null,
    "http_method": "nostrud",
    "id": "aute aliqua aute commodo",
    "name": "irure",
    "organization_id": "dolor",
    "owner_type": "workspace",
    "provider": "slack",
    "signature_encoding": "hex",
    "signature_extractor_regex": null,
    "signature_hash_algorithm": "sha256",
    "signature_header_name": null,
    "signature_payload_pattern": null,
    "success_status_code": null,
    "timestamp_extractor_regex": null,
    "updated_at": "2025-10-07T20:56:01.974Z",
    "url": "sunt",
    "url_verified": null,
    "validity_period_second": null,
    "workspace_id": "nisi minim commodo irure minim"
  },
  "filters": null,
  "handler": "workflows",
  "id": "do do sint mollit",
  "organization_id": "occaecat",
  "owner_type": "workspace",
  "title": "fugiat",
  "workspace_id": "non nisi proident Lorem"
}
```

#### Server-Side Events \{#operation-create_trigger_v1_triggers_post_responses\}

201

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### action \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_action\}

##### TriggerAction \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_action_triggeraction\}

###### primitive_id \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_action_triggeraction_primitive_id\}

###### type \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_action_triggeraction_type\}

###### creator_id \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_creator_id\}

###### customer_id \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_customer_id\}

###### deactivated_at \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_deactivated_at\}

When the trigger was deactivated. Null while it is active

###### description \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_description\}

What this trigger is for. Null when not set

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### event_source \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_event_source\}

##### Webhook \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_event_source_webhook\}

###### created_at \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_event_source_webhook_created_at\}

###### creator_id \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_event_source_webhook_creator_id\}

###### description \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_event_source_webhook_description\}

###### event_id_pattern \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_event_source_webhook_event_id_pattern\}

###### event_type_path \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_event_source_webhook_event_type_path\}

###### event_type_pattern \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_event_source_webhook_event_type_pattern\}

###### expires_at \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_event_source_webhook_expires_at\}

###### http_method \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_event_source_webhook_http_method\}

###### id \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_event_source_webhook_id\}

###### name \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_event_source_webhook_name\}

###### organization_id \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_event_source_webhook_organization_id\}

###### owner_type \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_event_source_webhook_owner_type\}

###### provider \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_event_source_webhook_provider\}

###### signature_encoding \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_event_source_webhook_signature_encoding\}

###### signature_extractor_regex \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_event_source_webhook_signature_extractor_regex\}

###### signature_hash_algorithm \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_event_source_webhook_signature_hash_algorithm\}

###### signature_header_name \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_event_source_webhook_signature_header_name\}

###### signature_payload_pattern \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_event_source_webhook_signature_payload_pattern\}

###### success_status_code \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_event_source_webhook_success_status_code\}

###### timestamp_extractor_regex \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_event_source_webhook_timestamp_extractor_regex\}

###### timestamp_pattern \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_event_source_webhook_timestamp_pattern\}

###### updated_at \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_event_source_webhook_updated_at\}

###### url \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_event_source_webhook_url\}

###### url_verification_token \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_event_source_webhook_url_verification_token\}

Token the provider echoes back when verifying the URL (WhatsApp: the Verify token)

###### url_verified \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_event_source_webhook_url_verified\}

###### validity_period_second \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_event_source_webhook_validity_period_second\}

###### workspace_id \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_event_source_webhook_workspace_id\}

###### filters \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_filters\}

###### handler \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_handler\}

###### id \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_id\}

###### metadata \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_metadata\}

Optional key-value metadata for this trigger, at most 16 KiB as JSON.

###### organization_id \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_organization_id\}

###### owner_type \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_owner_type\}

###### state \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_state\}

###### title \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_title\}

###### workspace_id \{#operation-create_trigger_v1_triggers_post_responses_201_application-json_workspace_id\}

### <b>GET</b> /v1/triggers/\{trigger\_id\} \{#operation-get_trigger_v1_triggers_trigger_id_get\}

_Get Trigger_

Get Trigger

cURL

```curl
curl https://api.mistral.ai/v1/triggers/{trigger_id} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_trigger_v1_triggers_trigger_id_get_parameters\}

###### trigger_id \{#operation-get_trigger_v1_triggers_trigger_id_get_parameters_trigger_id\}

#### Responses Examples \{#operation-get_trigger_v1_triggers_trigger_id_get_responses-examples\}

200

```json
{
  "action": {
    "primitive_id": "ipsum eiusmod",
    "type": "start_workflow"
  },
  "creator_id": "consequat do",
  "customer_id": "reprehenderit ut dolore",
  "event_source": {
    "created_at": "2025-10-07T20:56:01.974Z",
    "creator_id": "occaecat dolor sit",
    "expires_at": null,
    "http_method": "nostrud",
    "id": "aute aliqua aute commodo",
    "name": "irure",
    "organization_id": "dolor",
    "owner_type": "workspace",
    "provider": "slack",
    "signature_encoding": "hex",
    "signature_extractor_regex": null,
    "signature_hash_algorithm": "sha256",
    "signature_header_name": null,
    "signature_payload_pattern": null,
    "success_status_code": null,
    "timestamp_extractor_regex": null,
    "updated_at": "2025-10-07T20:56:01.974Z",
    "url": "sunt",
    "url_verified": null,
    "validity_period_second": null,
    "workspace_id": "nisi minim commodo irure minim"
  },
  "filters": null,
  "handler": "workflows",
  "id": "do do sint mollit",
  "organization_id": "occaecat",
  "owner_type": "workspace",
  "title": "fugiat",
  "workspace_id": "non nisi proident Lorem"
}
```

#### Responses \{#operation-get_trigger_v1_triggers_trigger_id_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### action \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_action\}

##### TriggerAction \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_action_triggeraction\}

###### primitive_id \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_action_triggeraction_primitive_id\}

###### type \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_action_triggeraction_type\}

###### creator_id \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_creator_id\}

###### customer_id \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_customer_id\}

###### deactivated_at \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_deactivated_at\}

When the trigger was deactivated. Null while it is active

###### description \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_description\}

What this trigger is for. Null when not set

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### event_source \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_event_source\}

##### Webhook \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_event_source_webhook\}

###### created_at \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_event_source_webhook_created_at\}

###### creator_id \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_event_source_webhook_creator_id\}

###### description \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_event_source_webhook_description\}

###### event_id_pattern \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_event_source_webhook_event_id_pattern\}

###### event_type_path \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_event_source_webhook_event_type_path\}

###### event_type_pattern \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_event_source_webhook_event_type_pattern\}

###### expires_at \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_event_source_webhook_expires_at\}

###### http_method \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_event_source_webhook_http_method\}

###### id \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_event_source_webhook_id\}

###### name \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_event_source_webhook_name\}

###### organization_id \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_event_source_webhook_organization_id\}

###### owner_type \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_event_source_webhook_owner_type\}

###### provider \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_event_source_webhook_provider\}

###### signature_encoding \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_event_source_webhook_signature_encoding\}

###### signature_extractor_regex \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_event_source_webhook_signature_extractor_regex\}

###### signature_hash_algorithm \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_event_source_webhook_signature_hash_algorithm\}

###### signature_header_name \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_event_source_webhook_signature_header_name\}

###### signature_payload_pattern \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_event_source_webhook_signature_payload_pattern\}

###### success_status_code \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_event_source_webhook_success_status_code\}

###### timestamp_extractor_regex \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_event_source_webhook_timestamp_extractor_regex\}

###### timestamp_pattern \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_event_source_webhook_timestamp_pattern\}

###### updated_at \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_event_source_webhook_updated_at\}

###### url \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_event_source_webhook_url\}

###### url_verification_token \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_event_source_webhook_url_verification_token\}

Token the provider echoes back when verifying the URL (WhatsApp: the Verify token)

###### url_verified \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_event_source_webhook_url_verified\}

###### validity_period_second \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_event_source_webhook_validity_period_second\}

###### workspace_id \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_event_source_webhook_workspace_id\}

###### filters \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_filters\}

###### handler \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_handler\}

###### id \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_id\}

###### metadata \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_metadata\}

Optional key-value metadata for this trigger, at most 16 KiB as JSON.

###### organization_id \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_organization_id\}

###### owner_type \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_owner_type\}

###### state \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_state\}

###### title \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_title\}

###### workspace_id \{#operation-get_trigger_v1_triggers_trigger_id_get_responses_200_application-json_workspace_id\}

### <b>DELETE</b> /v1/triggers/\{trigger\_id\} \{#operation-delete_trigger_v1_triggers_trigger_id_delete\}

_Delete Trigger_

Delete Trigger

cURL

```curl
curl https://api.mistral.ai/v1/triggers/{trigger_id} \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-delete_trigger_v1_triggers_trigger_id_delete_parameters\}

###### trigger_id \{#operation-delete_trigger_v1_triggers_trigger_id_delete_parameters_trigger_id\}

### <b>GET</b> /v1/triggers/\{trigger\_id\}/events \{#operation-list_trigger_events_v1_triggers_trigger_id_events_get\}

_List Trigger Events_

List Trigger Events

cURL

```curl
curl https://api.mistral.ai/v1/triggers/{trigger_id}/events \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-list_trigger_events_v1_triggers_trigger_id_events_get_parameters\}

###### trigger_id \{#operation-list_trigger_events_v1_triggers_trigger_id_events_get_parameters_trigger_id\}

###### limit \{#operation-list_trigger_events_v1_triggers_trigger_id_events_get_parameters_limit\}

Maximum number of events to return

#### Responses Examples \{#operation-list_trigger_events_v1_triggers_trigger_id_events_get_responses-examples\}

200

```json
{
  "data": [
    {
      "detail": null,
      "event_id": "ipsum eiusmod",
      "received_at": "2025-10-07T20:56:01.974Z",
      "source_id": "consequat do",
      "status": "SUBMITTED",
      "submitted_at": null,
      "trigger_id": "reprehenderit ut dolore",
      "triggered_at": null,
      "url": null
    }
  ]
}
```

#### Responses \{#operation-list_trigger_events_v1_triggers_trigger_id_events_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-list_trigger_events_v1_triggers_trigger_id_events_get_responses_200_application-json_data\}

##### TriggerEvent \{#operation-list_trigger_events_v1_triggers_trigger_id_events_get_responses_200_application-json_data_triggerevent\}

###### detail \{#operation-list_trigger_events_v1_triggers_trigger_id_events_get_responses_200_application-json_data_triggerevent_detail\}

###### event_id \{#operation-list_trigger_events_v1_triggers_trigger_id_events_get_responses_200_application-json_data_triggerevent_event_id\}

###### received_at \{#operation-list_trigger_events_v1_triggers_trigger_id_events_get_responses_200_application-json_data_triggerevent_received_at\}

###### source_id \{#operation-list_trigger_events_v1_triggers_trigger_id_events_get_responses_200_application-json_data_triggerevent_source_id\}

###### status \{#operation-list_trigger_events_v1_triggers_trigger_id_events_get_responses_200_application-json_data_triggerevent_status\}

###### submitted_at \{#operation-list_trigger_events_v1_triggers_trigger_id_events_get_responses_200_application-json_data_triggerevent_submitted_at\}

###### trigger_id \{#operation-list_trigger_events_v1_triggers_trigger_id_events_get_responses_200_application-json_data_triggerevent_trigger_id\}

###### triggered_at \{#operation-list_trigger_events_v1_triggers_trigger_id_events_get_responses_200_application-json_data_triggerevent_triggered_at\}

###### url \{#operation-list_trigger_events_v1_triggers_trigger_id_events_get_responses_200_application-json_data_triggerevent_url\}

### <b>POST</b> /v1/triggers/\{trigger\_id\}/deactivate \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post\}

_Deactivate Trigger_

Deactivate a trigger: its events don't run its action, and its schedule doesn't run, until it is activated again.

Any workspace member who sees the trigger may deactivate it. A trigger already deactivated is returned unchanged,
including one deactivated after repeated failures.

cURL

```curl
curl https://api.mistral.ai/v1/triggers/{trigger_id}/deactivate \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_parameters\}

###### trigger_id \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_parameters_trigger_id\}

#### Responses Examples \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses-examples\}

200

```json
{
  "action": {
    "primitive_id": "ipsum eiusmod",
    "type": "start_workflow"
  },
  "creator_id": "consequat do",
  "customer_id": "reprehenderit ut dolore",
  "event_source": {
    "created_at": "2025-10-07T20:56:01.974Z",
    "creator_id": "occaecat dolor sit",
    "expires_at": null,
    "http_method": "nostrud",
    "id": "aute aliqua aute commodo",
    "name": "irure",
    "organization_id": "dolor",
    "owner_type": "workspace",
    "provider": "slack",
    "signature_encoding": "hex",
    "signature_extractor_regex": null,
    "signature_hash_algorithm": "sha256",
    "signature_header_name": null,
    "signature_payload_pattern": null,
    "success_status_code": null,
    "timestamp_extractor_regex": null,
    "updated_at": "2025-10-07T20:56:01.974Z",
    "url": "sunt",
    "url_verified": null,
    "validity_period_second": null,
    "workspace_id": "nisi minim commodo irure minim"
  },
  "filters": null,
  "handler": "workflows",
  "id": "do do sint mollit",
  "organization_id": "occaecat",
  "owner_type": "workspace",
  "title": "fugiat",
  "workspace_id": "non nisi proident Lorem"
}
```

#### Responses \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### action \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_action\}

##### TriggerAction \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_action_triggeraction\}

###### primitive_id \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_action_triggeraction_primitive_id\}

###### type \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_action_triggeraction_type\}

###### creator_id \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_creator_id\}

###### customer_id \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_customer_id\}

###### deactivated_at \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_deactivated_at\}

When the trigger was deactivated. Null while it is active

###### description \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_description\}

What this trigger is for. Null when not set

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### event_source \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_event_source\}

##### Webhook \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_event_source_webhook\}

###### created_at \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_event_source_webhook_created_at\}

###### creator_id \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_event_source_webhook_creator_id\}

###### description \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_event_source_webhook_description\}

###### event_id_pattern \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_event_source_webhook_event_id_pattern\}

###### event_type_path \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_event_source_webhook_event_type_path\}

###### event_type_pattern \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_event_source_webhook_event_type_pattern\}

###### expires_at \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_event_source_webhook_expires_at\}

###### http_method \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_event_source_webhook_http_method\}

###### id \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_event_source_webhook_id\}

###### name \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_event_source_webhook_name\}

###### organization_id \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_event_source_webhook_organization_id\}

###### owner_type \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_event_source_webhook_owner_type\}

###### provider \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_event_source_webhook_provider\}

###### signature_encoding \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_event_source_webhook_signature_encoding\}

###### signature_extractor_regex \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_event_source_webhook_signature_extractor_regex\}

###### signature_hash_algorithm \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_event_source_webhook_signature_hash_algorithm\}

###### signature_header_name \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_event_source_webhook_signature_header_name\}

###### signature_payload_pattern \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_event_source_webhook_signature_payload_pattern\}

###### success_status_code \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_event_source_webhook_success_status_code\}

###### timestamp_extractor_regex \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_event_source_webhook_timestamp_extractor_regex\}

###### timestamp_pattern \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_event_source_webhook_timestamp_pattern\}

###### updated_at \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_event_source_webhook_updated_at\}

###### url \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_event_source_webhook_url\}

###### url_verification_token \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_event_source_webhook_url_verification_token\}

Token the provider echoes back when verifying the URL (WhatsApp: the Verify token)

###### url_verified \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_event_source_webhook_url_verified\}

###### validity_period_second \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_event_source_webhook_validity_period_second\}

###### workspace_id \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_event_source_webhook_workspace_id\}

###### filters \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_filters\}

###### handler \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_handler\}

###### id \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_id\}

###### metadata \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_metadata\}

Optional key-value metadata for this trigger, at most 16 KiB as JSON.

###### organization_id \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_organization_id\}

###### owner_type \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_owner_type\}

###### state \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_state\}

###### title \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_title\}

###### workspace_id \{#operation-deactivate_trigger_v1_triggers_trigger_id_deactivate_post_responses_200_application-json_workspace_id\}

### <b>POST</b> /v1/triggers/\{trigger\_id\}/activate \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post\}

_Activate Trigger_

Activate a trigger, whether a user deactivated it or it was deactivated after repeated failures. Creator only.

Its runs act as its creator, so only the creator restarts them.
A deactivated scheduled trigger is scheduled again from now: runs missed while it was deactivated don't run. An
active trigger is returned unchanged.

cURL

```curl
curl https://api.mistral.ai/v1/triggers/{trigger_id}/activate \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_parameters\}

###### trigger_id \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_parameters_trigger_id\}

#### Responses Examples \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses-examples\}

200

```json
{
  "action": {
    "primitive_id": "ipsum eiusmod",
    "type": "start_workflow"
  },
  "creator_id": "consequat do",
  "customer_id": "reprehenderit ut dolore",
  "event_source": {
    "created_at": "2025-10-07T20:56:01.974Z",
    "creator_id": "occaecat dolor sit",
    "expires_at": null,
    "http_method": "nostrud",
    "id": "aute aliqua aute commodo",
    "name": "irure",
    "organization_id": "dolor",
    "owner_type": "workspace",
    "provider": "slack",
    "signature_encoding": "hex",
    "signature_extractor_regex": null,
    "signature_hash_algorithm": "sha256",
    "signature_header_name": null,
    "signature_payload_pattern": null,
    "success_status_code": null,
    "timestamp_extractor_regex": null,
    "updated_at": "2025-10-07T20:56:01.974Z",
    "url": "sunt",
    "url_verified": null,
    "validity_period_second": null,
    "workspace_id": "nisi minim commodo irure minim"
  },
  "filters": null,
  "handler": "workflows",
  "id": "do do sint mollit",
  "organization_id": "occaecat",
  "owner_type": "workspace",
  "title": "fugiat",
  "workspace_id": "non nisi proident Lorem"
}
```

#### Responses \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### action \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_action\}

##### TriggerAction \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_action_triggeraction\}

###### primitive_id \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_action_triggeraction_primitive_id\}

###### type \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_action_triggeraction_type\}

###### creator_id \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_creator_id\}

###### customer_id \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_customer_id\}

###### deactivated_at \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_deactivated_at\}

When the trigger was deactivated. Null while it is active

###### description \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_description\}

What this trigger is for. Null when not set

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### event_source \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_event_source\}

##### Webhook \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_event_source_webhook\}

###### created_at \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_event_source_webhook_created_at\}

###### creator_id \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_event_source_webhook_creator_id\}

###### description \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_event_source_webhook_description\}

###### event_id_pattern \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_event_source_webhook_event_id_pattern\}

###### event_type_path \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_event_source_webhook_event_type_path\}

###### event_type_pattern \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_event_source_webhook_event_type_pattern\}

###### expires_at \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_event_source_webhook_expires_at\}

###### http_method \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_event_source_webhook_http_method\}

###### id \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_event_source_webhook_id\}

###### name \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_event_source_webhook_name\}

###### organization_id \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_event_source_webhook_organization_id\}

###### owner_type \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_event_source_webhook_owner_type\}

###### provider \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_event_source_webhook_provider\}

###### signature_encoding \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_event_source_webhook_signature_encoding\}

###### signature_extractor_regex \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_event_source_webhook_signature_extractor_regex\}

###### signature_hash_algorithm \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_event_source_webhook_signature_hash_algorithm\}

###### signature_header_name \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_event_source_webhook_signature_header_name\}

###### signature_payload_pattern \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_event_source_webhook_signature_payload_pattern\}

###### success_status_code \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_event_source_webhook_success_status_code\}

###### timestamp_extractor_regex \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_event_source_webhook_timestamp_extractor_regex\}

###### timestamp_pattern \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_event_source_webhook_timestamp_pattern\}

###### updated_at \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_event_source_webhook_updated_at\}

###### url \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_event_source_webhook_url\}

###### url_verification_token \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_event_source_webhook_url_verification_token\}

Token the provider echoes back when verifying the URL (WhatsApp: the Verify token)

###### url_verified \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_event_source_webhook_url_verified\}

###### validity_period_second \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_event_source_webhook_validity_period_second\}

###### workspace_id \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_event_source_webhook_workspace_id\}

###### filters \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_filters\}

###### handler \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_handler\}

###### id \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_id\}

###### metadata \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_metadata\}

Optional key-value metadata for this trigger, at most 16 KiB as JSON.

###### organization_id \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_organization_id\}

###### owner_type \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_owner_type\}

###### state \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_state\}

###### title \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_title\}

###### workspace_id \{#operation-activate_trigger_v1_triggers_trigger_id_activate_post_responses_200_application-json_workspace_id\}
