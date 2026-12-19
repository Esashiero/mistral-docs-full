# Beta Webhooks

Source: /api/endpoint/beta/webhooks

> (beta) Webhooks API.

## Beta Webhooks Endpoints

(beta) Webhooks API.

### <b>GET</b> /v1/webhooks \{#operation-list_webhooks_v1_webhooks_get\}

_List Webhooks_

List Webhooks

cURL

```curl
curl https://api.mistral.ai/v1/webhooks \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Responses Examples \{#operation-list_webhooks_v1_webhooks_get_responses-examples\}

200

```json
[
  {
    "created_at": "2025-10-07T20:56:01.974Z",
    "creator_id": "ipsum eiusmod",
    "expires_at": null,
    "http_method": "consequat do",
    "id": "reprehenderit ut dolore",
    "name": "occaecat dolor sit",
    "organization_id": "nostrud",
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
    "url": "aute aliqua aute commodo",
    "url_verified": null,
    "validity_period_second": null,
    "workspace_id": "irure"
  }
]
```

#### Responses \{#operation-list_webhooks_v1_webhooks_get_responses\}

200

<FrontMatterDisplayType
/>

Successful Response

##### Webhook \{#operation-list_webhooks_v1_webhooks_get_responses_200_application-json_webhook\}

###### created_at \{#operation-list_webhooks_v1_webhooks_get_responses_200_application-json_webhook_created_at\}

###### creator_id \{#operation-list_webhooks_v1_webhooks_get_responses_200_application-json_webhook_creator_id\}

###### description \{#operation-list_webhooks_v1_webhooks_get_responses_200_application-json_webhook_description\}

###### event_id_pattern \{#operation-list_webhooks_v1_webhooks_get_responses_200_application-json_webhook_event_id_pattern\}

###### event_type_path \{#operation-list_webhooks_v1_webhooks_get_responses_200_application-json_webhook_event_type_path\}

###### event_type_pattern \{#operation-list_webhooks_v1_webhooks_get_responses_200_application-json_webhook_event_type_pattern\}

###### expires_at \{#operation-list_webhooks_v1_webhooks_get_responses_200_application-json_webhook_expires_at\}

###### http_method \{#operation-list_webhooks_v1_webhooks_get_responses_200_application-json_webhook_http_method\}

###### id \{#operation-list_webhooks_v1_webhooks_get_responses_200_application-json_webhook_id\}

###### name \{#operation-list_webhooks_v1_webhooks_get_responses_200_application-json_webhook_name\}

###### organization_id \{#operation-list_webhooks_v1_webhooks_get_responses_200_application-json_webhook_organization_id\}

###### owner_type \{#operation-list_webhooks_v1_webhooks_get_responses_200_application-json_webhook_owner_type\}

###### provider \{#operation-list_webhooks_v1_webhooks_get_responses_200_application-json_webhook_provider\}

###### signature_encoding \{#operation-list_webhooks_v1_webhooks_get_responses_200_application-json_webhook_signature_encoding\}

###### signature_extractor_regex \{#operation-list_webhooks_v1_webhooks_get_responses_200_application-json_webhook_signature_extractor_regex\}

###### signature_hash_algorithm \{#operation-list_webhooks_v1_webhooks_get_responses_200_application-json_webhook_signature_hash_algorithm\}

###### signature_header_name \{#operation-list_webhooks_v1_webhooks_get_responses_200_application-json_webhook_signature_header_name\}

###### signature_payload_pattern \{#operation-list_webhooks_v1_webhooks_get_responses_200_application-json_webhook_signature_payload_pattern\}

###### success_status_code \{#operation-list_webhooks_v1_webhooks_get_responses_200_application-json_webhook_success_status_code\}

###### timestamp_extractor_regex \{#operation-list_webhooks_v1_webhooks_get_responses_200_application-json_webhook_timestamp_extractor_regex\}

###### timestamp_pattern \{#operation-list_webhooks_v1_webhooks_get_responses_200_application-json_webhook_timestamp_pattern\}

###### updated_at \{#operation-list_webhooks_v1_webhooks_get_responses_200_application-json_webhook_updated_at\}

###### url \{#operation-list_webhooks_v1_webhooks_get_responses_200_application-json_webhook_url\}

###### url_verification_token \{#operation-list_webhooks_v1_webhooks_get_responses_200_application-json_webhook_url_verification_token\}

Token the provider echoes back when verifying the URL (WhatsApp: the Verify token)

###### url_verified \{#operation-list_webhooks_v1_webhooks_get_responses_200_application-json_webhook_url_verified\}

###### validity_period_second \{#operation-list_webhooks_v1_webhooks_get_responses_200_application-json_webhook_validity_period_second\}

###### workspace_id \{#operation-list_webhooks_v1_webhooks_get_responses_200_application-json_webhook_workspace_id\}

### <b>POST</b> /v1/webhooks \{#operation-create_webhook_v1_webhooks_post\}

_Create Webhook_

Create Webhook

cURL

```curl
curl https://api.mistral.ai/v1/webhooks \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "name": "ipsum eiusmod",
  "provider": "slack"
}'
```

#### Request Example \{#operation-create_webhook_v1_webhooks_post_request-examples\}

```json
{
  "name": "ipsum eiusmod",
  "provider": "slack"
}
```

#### Request Body \{#operation-create_webhook_v1_webhooks_post_request\}

###### description \{#operation-create_webhook_v1_webhooks_post_request_description\}

What this webhook is used for. Surrounding whitespace is trimmed; a blank value is stored as null.

###### encryption_key \{#operation-create_webhook_v1_webhooks_post_request_encryption_key\}

Encryption key used to decrypt webhook payloads

###### event_id_pattern \{#operation-create_webhook_v1_webhooks_post_request_event_id_pattern\}

Pattern for a unique event identifier used to deduplicate deliveries, with \{body.&lt;path&gt;\} and \{headers.&lt;Header-Name&gt;\} placeholders, eg \{body.id\} or \{body.event_id\}.\{headers.X-Delivery-Id\}. Defaults to a hash of the request body

###### event_type_pattern \{#operation-create_webhook_v1_webhooks_post_request_event_type_pattern\}

Pattern for the event type, with \{body.&lt;path&gt;\} and \{headers.&lt;Header-Name&gt;\} placeholders, eg \{body.type\} or \{headers.X-GitHub-Event\}

###### expires_at \{#operation-create_webhook_v1_webhooks_post_request_expires_at\}

###### name \{#operation-create_webhook_v1_webhooks_post_request_name\}

Human-readable name for this webhook

###### owner_type \{#operation-create_webhook_v1_webhooks_post_request_owner_type\}

###### provider \{#operation-create_webhook_v1_webhooks_post_request_provider\}

###### secret \{#operation-create_webhook_v1_webhooks_post_request_secret\}

Signing secret provided by the third-party provider

###### signature_encoding \{#operation-create_webhook_v1_webhooks_post_request_signature_encoding\}

###### signature_extractor_regex \{#operation-create_webhook_v1_webhooks_post_request_signature_extractor_regex\}

Regex to extract signature, eg sha256=(.*)

###### signature_hash_algorithm \{#operation-create_webhook_v1_webhooks_post_request_signature_hash_algorithm\}

###### signature_header_name \{#operation-create_webhook_v1_webhooks_post_request_signature_header_name\}

###### signature_payload_pattern \{#operation-create_webhook_v1_webhooks_post_request_signature_payload_pattern\}

Pattern for signature payload, eg \{body\} or \{timestamp\}.\{body\}

###### success_status_code \{#operation-create_webhook_v1_webhooks_post_request_success_status_code\}

HTTP status code returned for accepted deliveries, eg 200

###### timestamp_extractor_regex \{#operation-create_webhook_v1_webhooks_post_request_timestamp_extractor_regex\}

Regex to extract the timestamp from the rendered timestamp_pattern (the signature header by default), used as \{timestamp\}, eg t=([^,]+). Defaults to the whole value when timestamp_pattern is set

###### timestamp_pattern \{#operation-create_webhook_v1_webhooks_post_request_timestamp_pattern\}

Pattern for the timestamp used as \{timestamp\}, with \{body.&lt;path&gt;\} and \{headers.&lt;Header-Name&gt;\} placeholders, eg \{headers.X-Slack-Request-Timestamp\} or \{body.webhookTimestamp\}. Defaults to the signature header when timestamp_extractor_regex is set

###### url_verification_token \{#operation-create_webhook_v1_webhooks_post_request_url_verification_token\}

Token the provider echoes back when verifying the URL. Required for WhatsApp (paste the same value in the Verify token field of the Meta App Dashboard), forbidden for other providers

###### validity_period_second \{#operation-create_webhook_v1_webhooks_post_request_validity_period_second\}

Maximum allowed drift in seconds between the signed timestamp and reception time, eg 300

#### Responses Examples \{#operation-create_webhook_v1_webhooks_post_responses-examples\}

201

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "creator_id": "ipsum eiusmod",
  "expires_at": null,
  "http_method": "consequat do",
  "id": "reprehenderit ut dolore",
  "name": "occaecat dolor sit",
  "organization_id": "nostrud",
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
  "url": "aute aliqua aute commodo",
  "url_verified": null,
  "validity_period_second": null,
  "workspace_id": "irure"
}
```

#### Server-Side Events \{#operation-create_webhook_v1_webhooks_post_responses\}

201

Successful Response

###### created_at \{#operation-create_webhook_v1_webhooks_post_responses_201_application-json_created_at\}

###### creator_id \{#operation-create_webhook_v1_webhooks_post_responses_201_application-json_creator_id\}

###### description \{#operation-create_webhook_v1_webhooks_post_responses_201_application-json_description\}

###### event_id_pattern \{#operation-create_webhook_v1_webhooks_post_responses_201_application-json_event_id_pattern\}

###### event_type_path \{#operation-create_webhook_v1_webhooks_post_responses_201_application-json_event_type_path\}

###### event_type_pattern \{#operation-create_webhook_v1_webhooks_post_responses_201_application-json_event_type_pattern\}

###### expires_at \{#operation-create_webhook_v1_webhooks_post_responses_201_application-json_expires_at\}

###### http_method \{#operation-create_webhook_v1_webhooks_post_responses_201_application-json_http_method\}

###### id \{#operation-create_webhook_v1_webhooks_post_responses_201_application-json_id\}

###### name \{#operation-create_webhook_v1_webhooks_post_responses_201_application-json_name\}

###### organization_id \{#operation-create_webhook_v1_webhooks_post_responses_201_application-json_organization_id\}

###### owner_type \{#operation-create_webhook_v1_webhooks_post_responses_201_application-json_owner_type\}

###### provider \{#operation-create_webhook_v1_webhooks_post_responses_201_application-json_provider\}

###### signature_encoding \{#operation-create_webhook_v1_webhooks_post_responses_201_application-json_signature_encoding\}

###### signature_extractor_regex \{#operation-create_webhook_v1_webhooks_post_responses_201_application-json_signature_extractor_regex\}

###### signature_hash_algorithm \{#operation-create_webhook_v1_webhooks_post_responses_201_application-json_signature_hash_algorithm\}

###### signature_header_name \{#operation-create_webhook_v1_webhooks_post_responses_201_application-json_signature_header_name\}

###### signature_payload_pattern \{#operation-create_webhook_v1_webhooks_post_responses_201_application-json_signature_payload_pattern\}

###### success_status_code \{#operation-create_webhook_v1_webhooks_post_responses_201_application-json_success_status_code\}

###### timestamp_extractor_regex \{#operation-create_webhook_v1_webhooks_post_responses_201_application-json_timestamp_extractor_regex\}

###### timestamp_pattern \{#operation-create_webhook_v1_webhooks_post_responses_201_application-json_timestamp_pattern\}

###### updated_at \{#operation-create_webhook_v1_webhooks_post_responses_201_application-json_updated_at\}

###### url \{#operation-create_webhook_v1_webhooks_post_responses_201_application-json_url\}

###### url_verification_token \{#operation-create_webhook_v1_webhooks_post_responses_201_application-json_url_verification_token\}

Token the provider echoes back when verifying the URL (WhatsApp: the Verify token)

###### url_verified \{#operation-create_webhook_v1_webhooks_post_responses_201_application-json_url_verified\}

###### validity_period_second \{#operation-create_webhook_v1_webhooks_post_responses_201_application-json_validity_period_second\}

###### workspace_id \{#operation-create_webhook_v1_webhooks_post_responses_201_application-json_workspace_id\}

### <b>GET</b> /v1/webhooks/\{webhook\_id\} \{#operation-get_webhook_v1_webhooks_webhook_id_get\}

_Get Webhook_

Get Webhook

cURL

```curl
curl https://api.mistral.ai/v1/webhooks/{webhook_id} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_webhook_v1_webhooks_webhook_id_get_parameters\}

###### webhook_id \{#operation-get_webhook_v1_webhooks_webhook_id_get_parameters_webhook_id\}

#### Responses Examples \{#operation-get_webhook_v1_webhooks_webhook_id_get_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "creator_id": "ipsum eiusmod",
  "expires_at": null,
  "http_method": "consequat do",
  "id": "reprehenderit ut dolore",
  "name": "occaecat dolor sit",
  "organization_id": "nostrud",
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
  "url": "aute aliqua aute commodo",
  "url_verified": null,
  "validity_period_second": null,
  "workspace_id": "irure"
}
```

#### Responses \{#operation-get_webhook_v1_webhooks_webhook_id_get_responses\}

200

Successful Response

###### created_at \{#operation-get_webhook_v1_webhooks_webhook_id_get_responses_200_application-json_created_at\}

###### creator_id \{#operation-get_webhook_v1_webhooks_webhook_id_get_responses_200_application-json_creator_id\}

###### description \{#operation-get_webhook_v1_webhooks_webhook_id_get_responses_200_application-json_description\}

###### event_id_pattern \{#operation-get_webhook_v1_webhooks_webhook_id_get_responses_200_application-json_event_id_pattern\}

###### event_type_path \{#operation-get_webhook_v1_webhooks_webhook_id_get_responses_200_application-json_event_type_path\}

###### event_type_pattern \{#operation-get_webhook_v1_webhooks_webhook_id_get_responses_200_application-json_event_type_pattern\}

###### expires_at \{#operation-get_webhook_v1_webhooks_webhook_id_get_responses_200_application-json_expires_at\}

###### http_method \{#operation-get_webhook_v1_webhooks_webhook_id_get_responses_200_application-json_http_method\}

###### id \{#operation-get_webhook_v1_webhooks_webhook_id_get_responses_200_application-json_id\}

###### name \{#operation-get_webhook_v1_webhooks_webhook_id_get_responses_200_application-json_name\}

###### organization_id \{#operation-get_webhook_v1_webhooks_webhook_id_get_responses_200_application-json_organization_id\}

###### owner_type \{#operation-get_webhook_v1_webhooks_webhook_id_get_responses_200_application-json_owner_type\}

###### provider \{#operation-get_webhook_v1_webhooks_webhook_id_get_responses_200_application-json_provider\}

###### signature_encoding \{#operation-get_webhook_v1_webhooks_webhook_id_get_responses_200_application-json_signature_encoding\}

###### signature_extractor_regex \{#operation-get_webhook_v1_webhooks_webhook_id_get_responses_200_application-json_signature_extractor_regex\}

###### signature_hash_algorithm \{#operation-get_webhook_v1_webhooks_webhook_id_get_responses_200_application-json_signature_hash_algorithm\}

###### signature_header_name \{#operation-get_webhook_v1_webhooks_webhook_id_get_responses_200_application-json_signature_header_name\}

###### signature_payload_pattern \{#operation-get_webhook_v1_webhooks_webhook_id_get_responses_200_application-json_signature_payload_pattern\}

###### success_status_code \{#operation-get_webhook_v1_webhooks_webhook_id_get_responses_200_application-json_success_status_code\}

###### timestamp_extractor_regex \{#operation-get_webhook_v1_webhooks_webhook_id_get_responses_200_application-json_timestamp_extractor_regex\}

###### timestamp_pattern \{#operation-get_webhook_v1_webhooks_webhook_id_get_responses_200_application-json_timestamp_pattern\}

###### updated_at \{#operation-get_webhook_v1_webhooks_webhook_id_get_responses_200_application-json_updated_at\}

###### url \{#operation-get_webhook_v1_webhooks_webhook_id_get_responses_200_application-json_url\}

###### url_verification_token \{#operation-get_webhook_v1_webhooks_webhook_id_get_responses_200_application-json_url_verification_token\}

Token the provider echoes back when verifying the URL (WhatsApp: the Verify token)

###### url_verified \{#operation-get_webhook_v1_webhooks_webhook_id_get_responses_200_application-json_url_verified\}

###### validity_period_second \{#operation-get_webhook_v1_webhooks_webhook_id_get_responses_200_application-json_validity_period_second\}

###### workspace_id \{#operation-get_webhook_v1_webhooks_webhook_id_get_responses_200_application-json_workspace_id\}

### <b>DELETE</b> /v1/webhooks/\{webhook\_id\} \{#operation-delete_webhook_v1_webhooks_webhook_id_delete\}

_Delete Webhook_

Delete Webhook

cURL

```curl
curl https://api.mistral.ai/v1/webhooks/{webhook_id} \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-delete_webhook_v1_webhooks_webhook_id_delete_parameters\}

###### webhook_id \{#operation-delete_webhook_v1_webhooks_webhook_id_delete_parameters_webhook_id\}

### <b>GET</b> /v1/webhooks/\{webhook\_id\}/signing-secret \{#operation-get_webhook_signing_secret_v1_webhooks_webhook_id_signing_secret_get\}

_Get Webhook Signing Secret_

Get Webhook Signing Secret

cURL

```curl
curl https://api.mistral.ai/v1/webhooks/{webhook_id}/signing-secret \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_webhook_signing_secret_v1_webhooks_webhook_id_signing_secret_get_parameters\}

###### webhook_id \{#operation-get_webhook_signing_secret_v1_webhooks_webhook_id_signing_secret_get_parameters_webhook_id\}

#### Responses Examples \{#operation-get_webhook_signing_secret_v1_webhooks_webhook_id_signing_secret_get_responses-examples\}

200

```json
{
  "signing_secret": "ipsum eiusmod"
}
```

#### Responses \{#operation-get_webhook_signing_secret_v1_webhooks_webhook_id_signing_secret_get_responses\}

200

Successful Response

###### signing_secret \{#operation-get_webhook_signing_secret_v1_webhooks_webhook_id_signing_secret_get_responses_200_application-json_signing_secret\}
