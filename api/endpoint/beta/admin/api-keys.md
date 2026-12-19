# Beta Admin Api Keys Endpoints

(beta) Admin API - manage API keys. Requires an admin API key.

### Examples

Real world code examples

_Get Api Keys_

**GET** /v1/admin/api-keys

---

List API keys for the Organization.

### Security

application/json

##### AdminApiKey

### Parameters

application/json

##### limit

integer

Maximum number of results to return.

##### offset

integer

Number of results to skip before returning results.

##### name

string|null

Filter API keys by name substring or the last 4 characters of the key. Matching is case-insensitive and accent-insensitive.

200

OK

##### keys

\*[array](https://docs.mistral.ai/api/endpoint/beta/admin/api-keys#operation-users_api_admin_api_keys_get_api_keys_responses_200_application-json_keys_apikeyextendedout)
<[APIKeyExtendedOUT](https://docs.mistral.ai/api/endpoint/beta/admin/api-keys#operation-users_api_admin_api_keys_get_api_keys_responses_200_application-json_keys_apikeyextendedout)
\>

API keys for the Organization.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/api-keys \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/admin/api-keys \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "keys": [\
        {\
          "actions": {},\
          "can_delete": null,\
          "created_at": null,\
          "created_by": null,\
          "expiration_date": null,\
          "hidden_key": "HQSx...Ug6Y",\
          "key": null,\
          "key_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "last_used": null,\
          "name": null,\
          "product": "API",\
          "workspace_id": null,\
          "workspace_name": null\
        }\
      ]
    }

    {
      "keys": [\
        {\
          "actions": {},\
          "can_delete": null,\
          "created_at": null,\
          "created_by": null,\
          "expiration_date": null,\
          "hidden_key": "HQSx...Ug6Y",\
          "key": null,\
          "key_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "last_used": null,\
          "name": null,\
          "product": "API",\
          "workspace_id": null,\
          "workspace_name": null\
        }\
      ]
    }

_Create Api Key_

**POST** /v1/admin/api-keys

---

Create a Workspace API key.

### Security

application/json

##### AdminApiKey

### Request Body

application/json

##### expiration

date|null

Date when the API key should expire.

##### name

string|null

Optional name for the API key.

##### user\_id

\*string

ID of the user the API key is created for.

##### workspace\_uuid

\*string

Workspace ID for the API key.

200

OK

##### actions

\*[APIKeyActions](https://docs.mistral.ai/api/endpoint/beta/admin/api-keys#operation-users_api_admin_api_keys_create_api_key_responses_200_application-json_actions_apikeyactions)

Per-action availability for an API key, keyed by action name.

This is the generic, reusable shape for surfacing what a viewer may do with a resource on get/list endpoints: each action maps to a value that is either available or unavailable with an optional reason code. Add fields here as more actions are exposed.

Every action is opt-in: fields default to `None` (the action is absent), and an absent action means "unavailable, with no specified reason". An action is only available when a producer explicitly sets it to `ActionAvailable`. This keeps permissions opt-in rather than opt-out, so forgetting to populate an action can never accidentally expose it.

##### created\_at

\*date-time|null

Time when the API key was created.

##### expiration\_date

\*date|null

Date when the API key expires.

##### hidden\_key

\*string

Masked API key value for display.

##### key

\*string|null

Plaintext API key value. Only returned at creation time.

##### key\_id

\*string

API key ID.

##### name

\*string|null

Name of the API key.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/api-keys \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "user_id": "9c0ab39f-0cd0-46cd-bd30-8bf2d50be5ce",
      "workspace_uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }'

    curl https://api.mistral.ai/v1/admin/api-keys \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "user_id": "9c0ab39f-0cd0-46cd-bd30-8bf2d50be5ce",
      "workspace_uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }'

200

    {
      "actions": {},
      "created_at": null,
      "expiration_date": null,
      "hidden_key": "HQSx...Ug6Y",
      "key": null,
      "key_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": null
    }

    {
      "actions": {},
      "created_at": null,
      "expiration_date": null,
      "hidden_key": "HQSx...Ug6Y",
      "key": null,
      "key_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": null
    }

_Delete Api Key_

**DELETE** /v1/admin/api-keys/{key\_id}

---

Delete an API key.

### Security

application/json

##### AdminApiKey

### Parameters

application/json

##### key\_id

\*string

API key ID.

200

OK

##### detail

\*string

API key deletion result message.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/api-keys/{key_id} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/admin/api-keys/{key_id} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

200

    {
      "detail": "API key deleted successfully"
    }

    {
      "detail": "API key deleted successfully"
    }
