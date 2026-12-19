# Beta Admin User Groups Endpoints

(beta) Admin API - manage user groups. Requires an admin API key.

### Examples

Real world code examples

_Get User Groups_

**GET** /v1/admin/user-groups

---

Get all user groups across the organization.

### Security

application/json

##### AdminApiKey

### Parameters

application/json

##### page

integer

Page number to return.

##### page\_size

integer

Maximum number of results per page.

##### search

string|null

Search term used to filter user groups by name.

200

OK

##### page

\*integer

Page number returned.

##### page\_size

\*integer

Maximum number of results per page.

##### total

\*integer

Total number of user groups that match the request.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/user-groups \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/admin/user-groups \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "items": [\
        {\
          "description": null,\
          "name": "Engineering Team",\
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
          "name": "Engineering Team",\
          "uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ],
      "page": "1",
      "page_size": "1000",
      "total": 56
    }

_Create User Group_

**POST** /v1/admin/user-groups

---

Create a new user group.

### Security

application/json

##### AdminApiKey

### Request Body

application/json

##### description

string|null

Optional description of the user group.

##### name

\*string

Name of the user group.

200

OK

##### description

\*string|null

Optional description of the user group.

##### externally\_managed

boolean|null

Whether the group is managed by an external system.

##### name

\*string

Name of the user group.

##### organization\_role

string|null

Organization role assigned to the group.

##### uuid

\*string

User group ID.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/user-groups \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "name": "Engineering Team"
    }'

    curl https://api.mistral.ai/v1/admin/user-groups \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "name": "Engineering Team"
    }'

200

    {
      "description": null,
      "name": "Engineering Team",
      "uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

    {
      "description": null,
      "name": "Engineering Team",
      "uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

_Provision Group To Workspace_

**POST** /v1/admin/user-groups/provision-workspace

---

Deprecated: provision all users from a user group to a workspace with a specific role.

Use `POST /user-groups/{group_uuid}/workspaces` with `role_names` to assign the group to a workspace, and `PATCH /user-groups/{group_uuid}/workspaces/{workspace_uuid}` to change the roles of an existing assignment.

### Security

application/json

##### AdminApiKey

### Request Body

application/json

##### user\_group\_uuid

\*string

User group ID to provision.

##### workspace\_role

"A"|"M"|"d7ea77c5-9260-41d0-ab26-52b5add3ee56"|"48436751-ee56-44bd-8a2d-712233977821"|"375cd0db-3bbe-4b79-80f3-954ccf04f3d1"|"578584f1-4319-4c88-9948-38a5184483b6"|"d79b3027-4eb2-4521-8722-825acfee7d8b"|"252a0825-40b9-4b98-be80-7658956f13e9"|"17aa61c5-1c61-477e-a40a-e52c8ccd74b9"|"348fc8da-f6da-4464-ad3e-af7bc137e221"|"b23cd6e0-91cd-4a8a-9869-b30366bf3966"|"731eb2be-a74f-4070-b797-35bf7009e553"|"ff86d432-7f27-47f8-b02f-b5c102ef6a55"|"0f9acbf6-93b5-42c7-a227-fc7652755f65"|"94ef59cf-56bf-4383-9dd6-1fee77d370af"|"7e69e493-caf6-4671-af60-84951754d9fc"|null

Workspace role value to assign to the group. Mutually exclusive with 'workspace\_role\_name'.

##### workspace\_role\_name

"billing"|"user"|"contributor"|"dev"|"dev\_contributor"|"mistral\_code\_user"|"cloud\_user"|"mistral\_cloud\_admin"|"workspace\_contributor"|"workspace\_admin"|"observability\_viewer"|"workflow\_executor"|"secret\_revealer"|"member"

Workspace role name to assign to the group. Mutually exclusive with 'workspace\_role'.

##### workspace\_uuid

\*string

Workspace ID where the group is provisioned.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/user-groups/provision-workspace \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "user_group_uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "workspace_uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }'

    curl https://api.mistral.ai/v1/admin/user-groups/provision-workspace \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "user_group_uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "workspace_uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }'

_Get User Group_

**GET** /v1/admin/user-groups/{group\_uuid}

---

Get a specific user group.

### Security

application/json

##### AdminApiKey

### Parameters

application/json

##### group\_uuid

\*string

User group ID.

200

OK

##### description

\*string|null

Optional description of the user group.

##### externally\_managed

boolean|null

Whether the group is managed by an external system.

##### name

\*string

Name of the user group.

##### organization\_role

string|null

Organization role assigned to the group.

##### uuid

\*string

User group ID.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/user-groups/{group_uuid} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/admin/user-groups/{group_uuid} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "description": null,
      "name": "Engineering Team",
      "uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

    {
      "description": null,
      "name": "Engineering Team",
      "uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

_Delete User Group_

**DELETE** /v1/admin/user-groups/{group\_uuid}

---

Delete a user group.

### Security

application/json

##### AdminApiKey

### Parameters

application/json

##### group\_uuid

\*string

User group ID.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/user-groups/{group_uuid} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/admin/user-groups/{group_uuid} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

_Update User Group_

**PATCH** /v1/admin/user-groups/{group\_uuid}

---

Update User Group

### Security

application/json

##### AdminApiKey

### Parameters

application/json

##### group\_uuid

\*string

### Request Body

application/json

##### description

string|null

Updated description of the user group. Pass an empty string to clear it; omit the field or pass null to leave it unchanged.

##### name

string|null

Updated name of the user group.

200

OK

##### description

\*string|null

Optional description of the user group.

##### externally\_managed

boolean|null

Whether the group is managed by an external system.

##### name

\*string

Name of the user group.

##### organization\_role

string|null

Organization role assigned to the group.

##### uuid

\*string

User group ID.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/user-groups/{group_uuid} \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

    curl https://api.mistral.ai/v1/admin/user-groups/{group_uuid} \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

200

    {
      "description": null,
      "name": "Engineering Team",
      "uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

    {
      "description": null,
      "name": "Engineering Team",
      "uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

_Get User Group Members_

**GET** /v1/admin/user-groups/{group\_uuid}/members

---

Get members of a user group.

### Security

application/json

##### AdminApiKey

### Parameters

application/json

##### group\_uuid

\*string

User group ID.

##### page

integer

Page number to return.

##### page\_size

integer

Maximum number of results per page.

200

OK

##### members

\*[array](https://docs.mistral.ai/api/endpoint/beta/admin/user-groups#operation-users_api_admin_user_groups_get_user_group_members_responses_200_application-json_members_adminusergroupmemberout)
<[AdminUserGroupMemberOut](https://docs.mistral.ai/api/endpoint/beta/admin/user-groups#operation-users_api_admin_user_groups_get_user_group_members_responses_200_application-json_members_adminusergroupmemberout)
\>

Group members on this page.

##### page

\*integer

Page number returned.

##### page\_size

\*integer

Maximum number of results per page.

##### total

\*integer

Total number of group members that match the request.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/user-groups/{group_uuid}/members \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/admin/user-groups/{group_uuid}/members \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "members": [\
        {\
          "email": null,\
          "name": null,\
          "user_uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ],
      "page": "1",
      "page_size": "1000",
      "total": 56
    }

    {
      "members": [\
        {\
          "email": null,\
          "name": null,\
          "user_uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ],
      "page": "1",
      "page_size": "1000",
      "total": 56
    }

_Assign Users To Group_

**POST** /v1/admin/user-groups/{group\_uuid}/members

---

Assign users to a user group.

### Security

application/json

##### AdminApiKey

### Parameters

application/json

##### group\_uuid

\*string

### Request Body

application/json

##### user\_uuids

\*array<string\>

User IDs to add to the group.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/user-groups/{group_uuid}/members \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "user_uuids": [\
        "019b2bd7-96e7-7219-8c0b-45a73da50088"\
      ]
    }'

    curl https://api.mistral.ai/v1/admin/user-groups/{group_uuid}/members \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "user_uuids": [\
        "019b2bd7-96e7-7219-8c0b-45a73da50088"\
      ]
    }'

_Remove Users From Group_

**DELETE** /v1/admin/user-groups/{group\_uuid}/members

---

Remove users from a user group.

### Security

application/json

##### AdminApiKey

### Parameters

application/json

##### group\_uuid

\*string

### Request Body

application/json

##### user\_uuids

\*array<string\>

User IDs to add to the group.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/user-groups/{group_uuid}/members \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "user_uuids": [\
        "019b2bd7-96e7-7219-8c0b-45a73da50088"\
      ]
    }'

    curl https://api.mistral.ai/v1/admin/user-groups/{group_uuid}/members \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "user_uuids": [\
        "019b2bd7-96e7-7219-8c0b-45a73da50088"\
      ]
    }'

_Get Group Workspace Assignments_

**GET** /v1/admin/user-groups/{group\_uuid}/workspaces

---

List workspace assignments for a user group.

### Security

application/json

##### AdminApiKey

### Parameters

application/json

##### group\_uuid

\*string

User group ID.

##### page

integer

Page number to return.

##### page\_size

integer

Maximum number of results per page.

200

OK

##### items

\*[array](https://docs.mistral.ai/api/endpoint/beta/admin/user-groups#operation-users_admin_user_groups_get_group_workspace_assignments_responses_200_application-json_items_groupworkspaceassignmentout)
<[GroupWorkspaceAssignmentOut](https://docs.mistral.ai/api/endpoint/beta/admin/user-groups#operation-users_admin_user_groups_get_group_workspace_assignments_responses_200_application-json_items_groupworkspaceassignmentout)
\>

Workspace assignments on this page.

##### page

\*integer

Page number returned.

##### page\_size

\*integer

Maximum number of results per page.

##### total

\*integer

Total number of Workspace assignments that match the request.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/user-groups/{group_uuid}/workspaces \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/admin/user-groups/{group_uuid}/workspaces \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "items": [\
        {\
          "created": "2025-10-07T20:56:01.974Z",\
          "roles": [\
            {\
              "name": "My resource",\
              "uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
            }\
          ],\
          "workspace_name": "Product Team",\
          "workspace_uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ],
      "page": "1",
      "page_size": "1000",
      "total": 56
    }

    {
      "items": [\
        {\
          "created": "2025-10-07T20:56:01.974Z",\
          "roles": [\
            {\
              "name": "My resource",\
              "uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
            }\
          ],\
          "workspace_name": "Product Team",\
          "workspace_uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ],
      "page": "1",
      "page_size": "1000",
      "total": 56
    }

_Assign Group To Workspace_

**POST** /v1/admin/user-groups/{group\_uuid}/workspaces

---

Assign a user group to a workspace.

### Security

application/json

##### AdminApiKey

### Parameters

application/json

##### group\_uuid

\*string

User group ID.

### Request Body

application/json

##### role

"A"|"M"|"d7ea77c5-9260-41d0-ab26-52b5add3ee56"|"48436751-ee56-44bd-8a2d-712233977821"|"375cd0db-3bbe-4b79-80f3-954ccf04f3d1"|"578584f1-4319-4c88-9948-38a5184483b6"|"d79b3027-4eb2-4521-8722-825acfee7d8b"|"252a0825-40b9-4b98-be80-7658956f13e9"|"17aa61c5-1c61-477e-a40a-e52c8ccd74b9"|"348fc8da-f6da-4464-ad3e-af7bc137e221"|"b23cd6e0-91cd-4a8a-9869-b30366bf3966"|"731eb2be-a74f-4070-b797-35bf7009e553"|"ff86d432-7f27-47f8-b02f-b5c102ef6a55"|"0f9acbf6-93b5-42c7-a227-fc7652755f65"|"94ef59cf-56bf-4383-9dd6-1fee77d370af"|"7e69e493-caf6-4671-af60-84951754d9fc"|null

Deprecated single role value. Use 'role\_names' instead.

##### role\_names

array<"billing"|"user"|"contributor"|"dev"|"dev\_contributor"|"mistral\_code\_user"|"cloud\_user"|"workspace\_contributor"|"workspace\_admin"|"observability\_viewer"|"workflow\_executor"|"member"\>|null

Simplified role names to assign. Mutually exclusive with 'roles'.

##### roles

array<"A"|"M"|"d7ea77c5-9260-41d0-ab26-52b5add3ee56"|"48436751-ee56-44bd-8a2d-712233977821"|"375cd0db-3bbe-4b79-80f3-954ccf04f3d1"|"578584f1-4319-4c88-9948-38a5184483b6"|"d79b3027-4eb2-4521-8722-825acfee7d8b"|"252a0825-40b9-4b98-be80-7658956f13e9"|"17aa61c5-1c61-477e-a40a-e52c8ccd74b9"|"348fc8da-f6da-4464-ad3e-af7bc137e221"|"b23cd6e0-91cd-4a8a-9869-b30366bf3966"|"731eb2be-a74f-4070-b797-35bf7009e553"|"ff86d432-7f27-47f8-b02f-b5c102ef6a55"|"0f9acbf6-93b5-42c7-a227-fc7652755f65"|"94ef59cf-56bf-4383-9dd6-1fee77d370af"|"7e69e493-caf6-4671-af60-84951754d9fc"\>|null

Role values to assign. Mutually exclusive with 'role\_names'.

##### workspace\_uuid

\*string

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/user-groups/{group_uuid}/workspaces \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "workspace_uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }'

    curl https://api.mistral.ai/v1/admin/user-groups/{group_uuid}/workspaces \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "workspace_uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }'

_Remove Group From Workspace_

**DELETE** /v1/admin/user-groups/{group\_uuid}/workspaces/{workspace\_uuid}

---

Remove a user group from a workspace.

### Security

application/json

##### AdminApiKey

### Parameters

application/json

##### group\_uuid

\*string

User group ID.

##### workspace\_uuid

\*string

Workspace ID.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/user-groups/{group_uuid}/workspaces/{workspace_uuid} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/admin/user-groups/{group_uuid}/workspaces/{workspace_uuid} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

_Update Group Workspace Assignment_

**PATCH** /v1/admin/user-groups/{group\_uuid}/workspaces/{workspace\_uuid}

---

Update the workspace role assignment for a user group.

### Security

application/json

##### AdminApiKey

### Parameters

application/json

##### group\_uuid

\*string

User group ID.

##### workspace\_uuid

\*string

Workspace ID.

### Request Body

application/json

##### role

"A"|"M"|"d7ea77c5-9260-41d0-ab26-52b5add3ee56"|"48436751-ee56-44bd-8a2d-712233977821"|"375cd0db-3bbe-4b79-80f3-954ccf04f3d1"|"578584f1-4319-4c88-9948-38a5184483b6"|"d79b3027-4eb2-4521-8722-825acfee7d8b"|"252a0825-40b9-4b98-be80-7658956f13e9"|"17aa61c5-1c61-477e-a40a-e52c8ccd74b9"|"348fc8da-f6da-4464-ad3e-af7bc137e221"|"b23cd6e0-91cd-4a8a-9869-b30366bf3966"|"731eb2be-a74f-4070-b797-35bf7009e553"|"ff86d432-7f27-47f8-b02f-b5c102ef6a55"|"0f9acbf6-93b5-42c7-a227-fc7652755f65"|"94ef59cf-56bf-4383-9dd6-1fee77d370af"|"7e69e493-caf6-4671-af60-84951754d9fc"|null

Deprecated single role value. Use 'role\_names' instead.

##### role\_names

array<"billing"|"user"|"contributor"|"dev"|"dev\_contributor"|"mistral\_code\_user"|"cloud\_user"|"workspace\_contributor"|"workspace\_admin"|"observability\_viewer"|"workflow\_executor"|"member"\>|null

Simplified role names to assign. Mutually exclusive with 'roles'.

##### roles

array<"A"|"M"|"d7ea77c5-9260-41d0-ab26-52b5add3ee56"|"48436751-ee56-44bd-8a2d-712233977821"|"375cd0db-3bbe-4b79-80f3-954ccf04f3d1"|"578584f1-4319-4c88-9948-38a5184483b6"|"d79b3027-4eb2-4521-8722-825acfee7d8b"|"252a0825-40b9-4b98-be80-7658956f13e9"|"17aa61c5-1c61-477e-a40a-e52c8ccd74b9"|"348fc8da-f6da-4464-ad3e-af7bc137e221"|"b23cd6e0-91cd-4a8a-9869-b30366bf3966"|"731eb2be-a74f-4070-b797-35bf7009e553"|"ff86d432-7f27-47f8-b02f-b5c102ef6a55"|"0f9acbf6-93b5-42c7-a227-fc7652755f65"|"94ef59cf-56bf-4383-9dd6-1fee77d370af"|"7e69e493-caf6-4671-af60-84951754d9fc"\>|null

Role values to assign. Mutually exclusive with 'role\_names'.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/user-groups/{group_uuid}/workspaces/{workspace_uuid} \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

    curl https://api.mistral.ai/v1/admin/user-groups/{group_uuid}/workspaces/{workspace_uuid} \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

_Update User Group Organization Role_

**PATCH** /v1/admin/user-groups/{group\_uuid}/organization-role

---

Update the organization role for a user group.

### Security

application/json

##### AdminApiKey

### Parameters

application/json

##### group\_uuid

\*string

User group ID.

### Request Body

application/json

##### organization\_role

\*"member"|"billing\_manager"|"organization\_admin"|"A"|"M"|"B"|"0d48f530-095c-43fe-8aea-6673bcacabe6"|"c955f4e1-9477-43f0-8349-6fbc629fccc9"|"7bde5959-d676-47d2-b779-35b64323d278"

Organization role to assign to the group: a role name (`member`, `billing_manager`, `organization_admin`) or a role UUID.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/user-groups/{group_uuid}/organization-role \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "organization_role": "member"
    }'

    curl https://api.mistral.ai/v1/admin/user-groups/{group_uuid}/organization-role \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "organization_role": "member"
    }'
