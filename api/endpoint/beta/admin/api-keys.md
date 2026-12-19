# Beta Admin API Keys

Source: /api/endpoint/beta/admin/api-keys

> (beta) Admin API - manage API keys. Requires an admin API key.

## Beta Admin API Keys Endpoints

(beta) Admin API - manage API keys. Requires an admin API key.

### <b>GET</b> /v1/admin/api-keys \{#operation-users_api_admin_api_keys_get_api_keys\}

_Get Api Keys_

List API keys for the Organization.

cURL

```curl
curl https://api.mistral.ai/v1/admin/api-keys \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-users_api_admin_api_keys_get_api_keys_security\}

###### AdminApiKey \{#operation-users_api_admin_api_keys_get_api_keys_security_adminapikey\}

#### Parameters \{#operation-users_api_admin_api_keys_get_api_keys_parameters\}

###### limit \{#operation-users_api_admin_api_keys_get_api_keys_parameters_limit\}

Maximum number of results to return.

###### offset \{#operation-users_api_admin_api_keys_get_api_keys_parameters_offset\}

Number of results to skip before returning results.

###### name \{#operation-users_api_admin_api_keys_get_api_keys_parameters_name\}

Filter API keys by name substring or the last 4 characters of the key. Matching is case-insensitive and accent-insensitive.

#### Responses Examples \{#operation-users_api_admin_api_keys_get_api_keys_responses-examples\}

200

```json
{
  "keys": [
    {
      "created_at": null,
      "created_by": null,
      "expiration_date": null,
      "hidden_key": "HQSx...Ug6Y",
      "key_id": "9b2d6f4e-1c3a-4e8b-a5f7-2d0c8e6b4a1f",
      "last_used": null,
      "name": null,
      "product": "Vibe",
      "service_account_id": null,
      "user_id": null,
      "workspace_id": null,
      "workspace_name": null
    }
  ]
}
```

#### Responses \{#operation-users_api_admin_api_keys_get_api_keys_responses\}

200

OK

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### keys \{#operation-users_api_admin_api_keys_get_api_keys_responses_200_application-json_keys\}

API keys for the Organization.

##### AdminAPIKeyOut \{#operation-users_api_admin_api_keys_get_api_keys_responses_200_application-json_keys_adminapikeyout\}

###### created_at \{#operation-users_api_admin_api_keys_get_api_keys_responses_200_application-json_keys_adminapikeyout_created_at\}

Time when the API key was created.

###### created_by \{#operation-users_api_admin_api_keys_get_api_keys_responses_200_application-json_keys_adminapikeyout_created_by\}

Display name of the user who owns the API key. Null for keys not owned by a user.

_Example:_

```
Alice Martin
```

###### expiration_date \{#operation-users_api_admin_api_keys_get_api_keys_responses_200_application-json_keys_adminapikeyout_expiration_date\}

Date when the API key expires. Null if it never expires.

###### hidden_key \{#operation-users_api_admin_api_keys_get_api_keys_responses_200_application-json_keys_adminapikeyout_hidden_key\}

Masked API key value for display.

_Example:_

```
HQSx...Ug6Y
```

###### key \{#operation-users_api_admin_api_keys_get_api_keys_responses_200_application-json_keys_adminapikeyout_key\}

Deprecated: always null. The plaintext API key value is only returned when the key is created.

_Example:_

```
null
```

###### key_id \{#operation-users_api_admin_api_keys_get_api_keys_responses_200_application-json_keys_adminapikeyout_key_id\}

API key ID.

_Example:_

```
9b2d6f4e-1c3a-4e8b-a5f7-2d0c8e6b4a1f
```

###### last_used \{#operation-users_api_admin_api_keys_get_api_keys_responses_200_application-json_keys_adminapikeyout_last_used\}

Date when the API key was last used. Null if it was never used.

###### name \{#operation-users_api_admin_api_keys_get_api_keys_responses_200_application-json_keys_adminapikeyout_name\}

Name of the API key.

_Example:_

```
Production API Key
```

###### product \{#operation-users_api_admin_api_keys_get_api_keys_responses_200_application-json_keys_adminapikeyout_product\}

Product the API key is restricted to. Null for general API keys.

_Example:_

```
Vibe
```

###### service_account_id \{#operation-users_api_admin_api_keys_get_api_keys_responses_200_application-json_keys_adminapikeyout_service_account_id\}

ID of the service account that owns the API key. Null for keys not owned by a service account.

_Example:_

```
6d3f9a1c-2b7e-4c8a-9f10-1a2b3c4d5e6f
```

###### user_id \{#operation-users_api_admin_api_keys_get_api_keys_responses_200_application-json_keys_adminapikeyout_user_id\}

ID of the user who owns the API key. Null for keys not owned by a user.

_Example:_

```
3fa85f64-5717-4562-b3fc-2c963f66afa6
```

###### workspace_id \{#operation-users_api_admin_api_keys_get_api_keys_responses_200_application-json_keys_adminapikeyout_workspace_id\}

ID of the Workspace the API key belongs to.

_Example:_

```
7c1e5a9d-3f2b-4d6e-8a0c-5b9f1e3d7a2c
```

###### workspace_name \{#operation-users_api_admin_api_keys_get_api_keys_responses_200_application-json_keys_adminapikeyout_workspace_name\}

Name of the Workspace the API key belongs to.

_Example:_

```
Product Team
```

### <b>POST</b> /v1/admin/api-keys \{#operation-users_api_admin_api_keys_create_api_key\}

_Create Api Key_

Create a Workspace API key.

cURL

```curl
curl https://api.mistral.ai/v1/admin/api-keys \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "user_id": "ipsum eiusmod",
  "workspace_uuid": "3f8a2c1e-5b7d-4e9f-a1c3-6d2b8e4f0a7c"
}'
```

#### Security \{#operation-users_api_admin_api_keys_create_api_key_security\}

###### AdminApiKey \{#operation-users_api_admin_api_keys_create_api_key_security_adminapikey\}

#### Request Example \{#operation-users_api_admin_api_keys_create_api_key_request-examples\}

```json
{
  "user_id": "ipsum eiusmod",
  "workspace_uuid": "3f8a2c1e-5b7d-4e9f-a1c3-6d2b8e4f0a7c"
}
```

#### Request Body \{#operation-users_api_admin_api_keys_create_api_key_request\}

###### expiration \{#operation-users_api_admin_api_keys_create_api_key_request_expiration\}

Date when the API key should expire.

_Example:_

```
2027-12-31
```

###### name \{#operation-users_api_admin_api_keys_create_api_key_request_name\}

Optional name for the API key.

_Example:_

```
Production API Key
```

###### user_id \{#operation-users_api_admin_api_keys_create_api_key_request_user_id\}

ID of the user the API key is created for.

###### workspace_uuid \{#operation-users_api_admin_api_keys_create_api_key_request_workspace_uuid\}

Workspace ID for the API key.

_Example:_

```
3f8a2c1e-5b7d-4e9f-a1c3-6d2b8e4f0a7c
```

#### Responses Examples \{#operation-users_api_admin_api_keys_create_api_key_responses-examples\}

200

```json
{
  "key_id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
  "key": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
  "name": "Production API Key",
  "hidden_key": "xxxx...xxxx",
  "created_at": "2026-11-27T09:00:00Z",
  "expiration_date": "2027-11-27"
}
```

#### Responses \{#operation-users_api_admin_api_keys_create_api_key_responses\}

200

OK

###### created_at \{#operation-users_api_admin_api_keys_create_api_key_responses_200_application-json_created_at\}

Time when the API key was created.

###### expiration_date \{#operation-users_api_admin_api_keys_create_api_key_responses_200_application-json_expiration_date\}

Date when the API key expires. Null if it never expires.

###### hidden_key \{#operation-users_api_admin_api_keys_create_api_key_responses_200_application-json_hidden_key\}

Masked API key value for display.

_Example:_

```
HQSx...Ug6Y
```

###### key \{#operation-users_api_admin_api_keys_create_api_key_responses_200_application-json_key\}

Plaintext API key value. It is only returned in this response: store it securely.

_Example:_

```
HQSxfB7IaJRKNHRv0e5OAYJNO1h2Ug6Y
```

###### key_id \{#operation-users_api_admin_api_keys_create_api_key_responses_200_application-json_key_id\}

API key ID.

_Example:_

```
9b2d6f4e-1c3a-4e8b-a5f7-2d0c8e6b4a1f
```

###### name \{#operation-users_api_admin_api_keys_create_api_key_responses_200_application-json_name\}

Name of the API key.

_Example:_

```
Production API Key
```

### <b>DELETE</b> /v1/admin/api-keys/\{key\_id\} \{#operation-users_api_admin_api_keys_delete_api_key\}

_Delete Api Key_

Delete an API key.

cURL

```curl
curl https://api.mistral.ai/v1/admin/api-keys/{key_id} \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Security \{#operation-users_api_admin_api_keys_delete_api_key_security\}

###### AdminApiKey \{#operation-users_api_admin_api_keys_delete_api_key_security_adminapikey\}

#### Parameters \{#operation-users_api_admin_api_keys_delete_api_key_parameters\}

###### key_id \{#operation-users_api_admin_api_keys_delete_api_key_parameters_key_id\}

API key ID.

#### Responses Examples \{#operation-users_api_admin_api_keys_delete_api_key_responses-examples\}

200

```json
{
  "detail": "API key deleted successfully"
}
```

#### Responses \{#operation-users_api_admin_api_keys_delete_api_key_responses\}

200

OK

###### detail \{#operation-users_api_admin_api_keys_delete_api_key_responses_200_application-json_detail\}

API key deletion result message.

_Example:_

```
API key deleted successfully
```
