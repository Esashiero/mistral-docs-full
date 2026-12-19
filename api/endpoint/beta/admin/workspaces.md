# Beta Admin Workspaces Endpoints

(beta) Admin API - manage workspaces. Requires an admin API key.

### Examples

Real world code examples

_Get Workspaces_

**GET** /v1/admin/workspaces

---

List Workspaces in the Organization.

### Security

application/json

##### AdminApiKey

### Parameters

application/json

##### is\_archived

boolean

Whether to include archived Workspaces.

##### page

integer

Page number to return.

##### page\_size

integer

Maximum number of results per page.

##### search

string|null

Search term to filter Workspaces by name.

200

OK

##### items

\*[array](https://docs.mistral.ai/api/endpoint/beta/admin/workspaces#operation-users_api_admin_workspaces_get_workspaces_responses_200_application-json_items_workspaceout)
<[WorkspaceOUT](https://docs.mistral.ai/api/endpoint/beta/admin/workspaces#operation-users_api_admin_workspaces_get_workspaces_responses_200_application-json_items_workspaceout)
\>

Workspaces on this page.

##### object

"list"

_Default Value:_ `"list"`

Type of paginated API object.

##### page

\*integer

Page number returned.

##### page\_size

\*integer

Maximum number of results per page.

##### total

\*integer

Total number of Workspaces that match the request.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/workspaces \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/admin/workspaces \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "items": [\
        {\
          "description": null,\
          "icon": null,\
          "is_default": false,\
          "name": "Product Team",\
          "uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ],
      "page": "1",
      "page_size": "1000",
      "total": 56
    }

    {
      "items": [\
        {\
          "description": null,\
          "icon": null,\
          "is_default": false,\
          "name": "Product Team",\
          "uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ],
      "page": "1",
      "page_size": "1000",
      "total": 56
    }

_Create Workspace_

**POST** /v1/admin/workspaces

---

Create a Workspace.

### Security

application/json

##### AdminApiKey

### Request Body

application/json

##### add\_all\_org\_members

boolean

_Default Value:_ `false`

Whether to add all Organization members to the Workspace.

##### admin\_user\_id

\*string

User ID to grant the Workspace Admin role to.

##### description

string

_Default Value:_ `""`

Workspace description.

##### icon

string

_Default Value:_ `""`

Workspace icon.

##### name

\*string

Workspace name.

200

OK

##### description

\*string|null

Workspace description.

##### groups\_count

integer|null

Number of groups assigned to the Workspace.

##### icon

\*string|null

Workspace icon.

##### is\_default

\*boolean

Whether this is the default Workspace for the Organization.

##### members\_count

integer|null

Number of members in the Workspace.

##### name

\*string

Workspace name.

##### raw\_role

\*"A"|"M"|"d7ea77c5-9260-41d0-ab26-52b5add3ee56"|"48436751-ee56-44bd-8a2d-712233977821"|"375cd0db-3bbe-4b79-80f3-954ccf04f3d1"|"578584f1-4319-4c88-9948-38a5184483b6"|"d79b3027-4eb2-4521-8722-825acfee7d8b"|"252a0825-40b9-4b98-be80-7658956f13e9"|"17aa61c5-1c61-477e-a40a-e52c8ccd74b9"|"348fc8da-f6da-4464-ad3e-af7bc137e221"|"b23cd6e0-91cd-4a8a-9869-b30366bf3966"|"731eb2be-a74f-4070-b797-35bf7009e553"|"ff86d432-7f27-47f8-b02f-b5c102ef6a55"|"0f9acbf6-93b5-42c7-a227-fc7652755f65"|"94ef59cf-56bf-4383-9dd6-1fee77d370af"|"7e69e493-caf6-4671-af60-84951754d9fc"|"0d48f530-095c-43fe-8aea-6673bcacabe6"|"c955f4e1-9477-43f0-8349-6fbc629fccc9"|"7bde5959-d676-47d2-b779-35b64323d278"

Deprecated single role for the Workspace. Use 'raw\_roles' instead.

##### raw\_roles

\*array<"A"|"M"|"d7ea77c5-9260-41d0-ab26-52b5add3ee56"|"48436751-ee56-44bd-8a2d-712233977821"|"375cd0db-3bbe-4b79-80f3-954ccf04f3d1"|"578584f1-4319-4c88-9948-38a5184483b6"|"d79b3027-4eb2-4521-8722-825acfee7d8b"|"252a0825-40b9-4b98-be80-7658956f13e9"|"17aa61c5-1c61-477e-a40a-e52c8ccd74b9"|"348fc8da-f6da-4464-ad3e-af7bc137e221"|"b23cd6e0-91cd-4a8a-9869-b30366bf3966"|"731eb2be-a74f-4070-b797-35bf7009e553"|"ff86d432-7f27-47f8-b02f-b5c102ef6a55"|"0f9acbf6-93b5-42c7-a227-fc7652755f65"|"94ef59cf-56bf-4383-9dd6-1fee77d370af"|"7e69e493-caf6-4671-af60-84951754d9fc"|"0d48f530-095c-43fe-8aea-6673bcacabe6"|"c955f4e1-9477-43f0-8349-6fbc629fccc9"|"7bde5959-d676-47d2-b779-35b64323d278"\>

Roles granted for the Workspace.

##### spend\_limit

[WorkspaceSpendLimitOUT](https://docs.mistral.ai/api/endpoint/beta/admin/workspaces#operation-users_api_admin_workspaces_create_workspace_responses_200_application-json_spend_limit_workspacespendlimitout)
|null

Workspace spending limit.

##### uuid

\*string

Workspace ID.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/workspaces \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "admin_user_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "Product Team"
    }'

    curl https://api.mistral.ai/v1/admin/workspaces \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "admin_user_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "Product Team"
    }'

200

    {
      "description": null,
      "icon": null,
      "is_default": false,
      "name": "Product Team",
      "raw_role": "A",
      "raw_roles": [\
        "A"\
      ],
      "uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

    {
      "description": null,
      "icon": null,
      "is_default": false,
      "name": "Product Team",
      "raw_role": "A",
      "raw_roles": [\
        "A"\
      ],
      "uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

_Delete Workspaces_

**DELETE** /v1/admin/workspaces/{workspace\_uuid}

---

Archive a Workspace.

### Security

application/json

##### AdminApiKey

### Parameters

application/json

##### workspace\_uuid

\*string

Workspace ID.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/workspaces/{workspace_uuid} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/admin/workspaces/{workspace_uuid} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

_Update Workspaces_

**PATCH** /v1/admin/workspaces/{workspace\_uuid}

---

Update a Workspace.

### Security

application/json

##### AdminApiKey

### Parameters

application/json

##### workspace\_uuid

\*string

Workspace ID.

### Request Body

application/json

##### description

string|null

Updated Workspace description.

##### icon

string|null

Updated Workspace icon.

##### name

string|null

Updated Workspace name.

200

OK

##### description

\*string|null

Workspace description.

##### groups\_count

integer|null

Number of groups assigned to the Workspace.

##### icon

\*string|null

Workspace icon.

##### is\_default

\*boolean

Whether this is the default Workspace for the Organization.

##### members\_count

integer|null

Number of members in the Workspace.

##### name

\*string

Workspace name.

##### spend\_limit

[WorkspaceSpendLimitOUT](https://docs.mistral.ai/api/endpoint/beta/admin/workspaces#operation-users_api_admin_workspaces_update_workspaces_responses_200_application-json_spend_limit_workspacespendlimitout)
|null

Workspace spending limit.

##### uuid

\*string

Workspace ID.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/workspaces/{workspace_uuid} \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

    curl https://api.mistral.ai/v1/admin/workspaces/{workspace_uuid} \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

200

    {
      "description": null,
      "icon": null,
      "is_default": false,
      "name": "Product Team",
      "uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

    {
      "description": null,
      "icon": null,
      "is_default": false,
      "name": "Product Team",
      "uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

_Add Users Workspaces_

**POST** /v1/admin/workspaces/{workspace\_uuid}/add-users

---

Add members to a Workspace.

### Security

application/json

##### AdminApiKey

### Parameters

application/json

##### workspace\_uuid

\*string

Workspace ID.

### Request Body

application/json

##### members

[array](https://docs.mistral.ai/api/endpoint/beta/admin/workspaces#operation-users_api_admin_workspaces_add_users_workspaces_request_members_adminworkspacemembersinglein)
<[AdminWorkspaceMemberSingleIN](https://docs.mistral.ai/api/endpoint/beta/admin/workspaces#operation-users_api_admin_workspaces_add_users_workspaces_request_members_adminworkspacemembersinglein)
\>|null

Workspace members to add or update.

200

OK

##### added\_members\_count

\*integer

Number of users added to the Workspace.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/workspaces/{workspace_uuid}/add-users \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

    curl https://api.mistral.ai/v1/admin/workspaces/{workspace_uuid}/add-users \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

200

    {
      "added_members_count": 87
    }

    {
      "added_members_count": 87
    }

_Add Or Update Users Workspaces_

**PATCH** /v1/admin/workspaces/{workspace\_uuid}/users

---

Add or update Workspace members.

### Security

application/json

##### AdminApiKey

### Parameters

application/json

##### workspace\_uuid

\*string

Workspace ID.

### Request Body

application/json

##### members

[array](https://docs.mistral.ai/api/endpoint/beta/admin/workspaces#operation-users_api_admin_workspaces_add_or_update_users_workspaces_request_members_adminworkspacemembersinglein)
<[AdminWorkspaceMemberSingleIN](https://docs.mistral.ai/api/endpoint/beta/admin/workspaces#operation-users_api_admin_workspaces_add_or_update_users_workspaces_request_members_adminworkspacemembersinglein)
\>|null

Workspace members to add or update.

200

OK

##### added\_members\_count

\*integer

Number of users added to the Workspace.

##### updated\_members\_count

\*integer

Number of Workspace members updated.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/workspaces/{workspace_uuid}/users \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

    curl https://api.mistral.ai/v1/admin/workspaces/{workspace_uuid}/users \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

200

    {
      "added_members_count": 87,
      "updated_members_count": 14
    }

    {
      "added_members_count": 87,
      "updated_members_count": 14
    }

_Remove Users Workspaces_

**DELETE** /v1/admin/workspaces/{workspace\_uuid}/remove-users

---

Remove members from a Workspace.

### Security

application/json

##### AdminApiKey

### Parameters

application/json

##### workspace\_uuid

\*string

Workspace ID.

### Request Body

application/json

##### members

\*[array](https://docs.mistral.ai/api/endpoint/beta/admin/workspaces#operation-users_api_admin_workspaces_remove_users_workspaces_request_members_baseworkspacememberin)
<[BaseWorkspaceMemberIN](https://docs.mistral.ai/api/endpoint/beta/admin/workspaces#operation-users_api_admin_workspaces_remove_users_workspaces_request_members_baseworkspacememberin)
\>

Workspace members to remove.

200

OK

##### deleted\_members\_count

\*integer

Number of Workspace members removed.

##### not\_deleted\_members

array<string\>|null

Users that could not be removed.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/workspaces/{workspace_uuid}/remove-users \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "members": [\
        {\
          "user_uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ]
    }'

    curl https://api.mistral.ai/v1/admin/workspaces/{workspace_uuid}/remove-users \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "members": [\
        {\
          "user_uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ]
    }'

200

    {
      "deleted_members_count": 87
    }

    {
      "deleted_members_count": 87
    }
