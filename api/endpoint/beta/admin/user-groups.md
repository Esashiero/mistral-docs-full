# Beta Admin User Groups

Source: /api/endpoint/beta/admin/user-groups

> (beta) Admin API - manage user groups. Requires an admin API key.

## Beta Admin User Groups Endpoints

(beta) Admin API - manage user groups. Requires an admin API key.

### <b>GET</b> /v1/admin/user-groups \{#operation-users_api_admin_user_groups_get_user_groups\}

_Get User Groups_

Get all user groups across the organization.

cURL

```curl
curl https://api.mistral.ai/v1/admin/user-groups \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-users_api_admin_user_groups_get_user_groups_security\}

###### AdminApiKey \{#operation-users_api_admin_user_groups_get_user_groups_security_adminapikey\}

#### Parameters \{#operation-users_api_admin_user_groups_get_user_groups_parameters\}

###### page \{#operation-users_api_admin_user_groups_get_user_groups_parameters_page\}

Page number to return.

###### page_size \{#operation-users_api_admin_user_groups_get_user_groups_parameters_page_size\}

Maximum number of results per page.

###### search \{#operation-users_api_admin_user_groups_get_user_groups_parameters_search\}

Search term used to filter user groups by name.

###### workspace_uuid \{#operation-users_api_admin_user_groups_get_user_groups_parameters_workspace_uuid\}

Filter groups to those assigned to this Workspace. Assignments to archived Workspaces never match.

###### role \{#operation-users_api_admin_user_groups_get_user_groups_parameters_role\}

Filter groups to those holding this role on a Workspace. When combined with workspace_uuid, the role must be held on that Workspace. Assignments to archived Workspaces never match.

#### Responses Examples \{#operation-users_api_admin_user_groups_get_user_groups_responses-examples\}

200

```json
{
  "items": [
    {
      "description": null,
      "name": "Engineering Team",
      "uuid": "consequat do"
    }
  ],
  "page": "1",
  "page_size": "25",
  "total": "4"
}
```

#### Responses \{#operation-users_api_admin_user_groups_get_user_groups_responses\}

200

OK

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### items \{#operation-users_api_admin_user_groups_get_user_groups_responses_200_application-json_items\}

User groups on this page.

##### AdminUserGroupOut \{#operation-users_api_admin_user_groups_get_user_groups_responses_200_application-json_items_adminusergroupout\}

###### description \{#operation-users_api_admin_user_groups_get_user_groups_responses_200_application-json_items_adminusergroupout_description\}

Optional description of the user group.

_Example:_

```
Members of the platform engineering team
```

###### externally_managed \{#operation-users_api_admin_user_groups_get_user_groups_responses_200_application-json_items_adminusergroupout_externally_managed\}

Whether the group is managed by an external system.

###### name \{#operation-users_api_admin_user_groups_get_user_groups_responses_200_application-json_items_adminusergroupout_name\}

Name of the user group.

_Example:_

```
Engineering Team
```

###### organization_role \{#operation-users_api_admin_user_groups_get_user_groups_responses_200_application-json_items_adminusergroupout_organization_role\}

Organization role assigned to the group.

###### uuid \{#operation-users_api_admin_user_groups_get_user_groups_responses_200_application-json_items_adminusergroupout_uuid\}

User group ID.

###### page \{#operation-users_api_admin_user_groups_get_user_groups_responses_200_application-json_page\}

Page number returned.

_Example:_

```
1
```

###### page_size \{#operation-users_api_admin_user_groups_get_user_groups_responses_200_application-json_page_size\}

Maximum number of results per page.

_Example:_

```
25
```

###### total \{#operation-users_api_admin_user_groups_get_user_groups_responses_200_application-json_total\}

Total number of user groups that match the request.

_Example:_

```
4
```

### <b>POST</b> /v1/admin/user-groups \{#operation-users_api_admin_user_groups_create_user_group\}

_Create User Group_

Create a new user group.

cURL

```curl
curl https://api.mistral.ai/v1/admin/user-groups \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "name": "Engineering Team"
}'
```

#### Security \{#operation-users_api_admin_user_groups_create_user_group_security\}

###### AdminApiKey \{#operation-users_api_admin_user_groups_create_user_group_security_adminapikey\}

#### Request Example \{#operation-users_api_admin_user_groups_create_user_group_request-examples\}

```json
{
  "name": "Engineering Team"
}
```

#### Request Body \{#operation-users_api_admin_user_groups_create_user_group_request\}

###### description \{#operation-users_api_admin_user_groups_create_user_group_request_description\}

Optional description of the user group.

_Example:_

```
Members of the platform engineering team
```

###### name \{#operation-users_api_admin_user_groups_create_user_group_request_name\}

Name of the user group.

_Example:_

```
Engineering Team
```

#### Responses Examples \{#operation-users_api_admin_user_groups_create_user_group_responses-examples\}

200

```json
{
  "description": null,
  "name": "Engineering Team",
  "uuid": "consequat do"
}
```

#### Responses \{#operation-users_api_admin_user_groups_create_user_group_responses\}

200

OK

###### description \{#operation-users_api_admin_user_groups_create_user_group_responses_200_application-json_description\}

Optional description of the user group.

_Example:_

```
Members of the platform engineering team
```

###### externally_managed \{#operation-users_api_admin_user_groups_create_user_group_responses_200_application-json_externally_managed\}

Whether the group is managed by an external system.

###### name \{#operation-users_api_admin_user_groups_create_user_group_responses_200_application-json_name\}

Name of the user group.

_Example:_

```
Engineering Team
```

###### organization_role \{#operation-users_api_admin_user_groups_create_user_group_responses_200_application-json_organization_role\}

Organization role assigned to the group.

###### uuid \{#operation-users_api_admin_user_groups_create_user_group_responses_200_application-json_uuid\}

User group ID.

### <b>POST</b> /v1/admin/user-groups/provision-workspace \{#operation-users_api_admin_user_groups_provision_group_to_workspace\}

_Provision Group To Workspace_

Deprecated: provision all users from a user group to a workspace with a specific role.

Use `POST /user-groups/\{group_uuid\}/workspaces` with `role_names` to assign the group to a workspace, and
`PATCH /user-groups/\{group_uuid\}/workspaces/\{workspace_uuid\}` to change the roles of an existing assignment.

cURL

```curl
curl https://api.mistral.ai/v1/admin/user-groups/provision-workspace \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "user_group_uuid": "ipsum eiusmod",
  "workspace_uuid": "consequat do"
}'
```

#### Security \{#operation-users_api_admin_user_groups_provision_group_to_workspace_security\}

###### AdminApiKey \{#operation-users_api_admin_user_groups_provision_group_to_workspace_security_adminapikey\}

#### Request Example \{#operation-users_api_admin_user_groups_provision_group_to_workspace_request-examples\}

```json
{
  "user_group_uuid": "ipsum eiusmod",
  "workspace_uuid": "consequat do"
}
```

#### Request Body \{#operation-users_api_admin_user_groups_provision_group_to_workspace_request\}

###### user_group_uuid \{#operation-users_api_admin_user_groups_provision_group_to_workspace_request_user_group_uuid\}

User group ID to provision.

###### workspace_role \{#operation-users_api_admin_user_groups_provision_group_to_workspace_request_workspace_role\}

Workspace role value to assign to the group. Mutually exclusive with 'workspace_role_name'.

###### workspace_role_name \{#operation-users_api_admin_user_groups_provision_group_to_workspace_request_workspace_role_name\}

Workspace role name to assign to the group. Mutually exclusive with 'workspace_role'.

###### workspace_uuid \{#operation-users_api_admin_user_groups_provision_group_to_workspace_request_workspace_uuid\}

Workspace ID where the group is provisioned.

### <b>GET</b> /v1/admin/user-groups/\{group\_uuid\} \{#operation-users_api_admin_user_groups_get_user_group\}

_Get User Group_

Get a specific user group.

cURL

```curl
curl https://api.mistral.ai/v1/admin/user-groups/{group_uuid} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-users_api_admin_user_groups_get_user_group_security\}

###### AdminApiKey \{#operation-users_api_admin_user_groups_get_user_group_security_adminapikey\}

#### Parameters \{#operation-users_api_admin_user_groups_get_user_group_parameters\}

###### group_uuid \{#operation-users_api_admin_user_groups_get_user_group_parameters_group_uuid\}

User group ID.

#### Responses Examples \{#operation-users_api_admin_user_groups_get_user_group_responses-examples\}

200

```json
{
  "description": null,
  "name": "Engineering Team",
  "uuid": "consequat do"
}
```

#### Responses \{#operation-users_api_admin_user_groups_get_user_group_responses\}

200

OK

###### description \{#operation-users_api_admin_user_groups_get_user_group_responses_200_application-json_description\}

Optional description of the user group.

_Example:_

```
Members of the platform engineering team
```

###### externally_managed \{#operation-users_api_admin_user_groups_get_user_group_responses_200_application-json_externally_managed\}

Whether the group is managed by an external system.

###### name \{#operation-users_api_admin_user_groups_get_user_group_responses_200_application-json_name\}

Name of the user group.

_Example:_

```
Engineering Team
```

###### organization_role \{#operation-users_api_admin_user_groups_get_user_group_responses_200_application-json_organization_role\}

Organization role assigned to the group.

###### uuid \{#operation-users_api_admin_user_groups_get_user_group_responses_200_application-json_uuid\}

User group ID.

### <b>DELETE</b> /v1/admin/user-groups/\{group\_uuid\} \{#operation-users_api_admin_user_groups_delete_user_group\}

_Delete User Group_

Delete a user group.

cURL

```curl
curl https://api.mistral.ai/v1/admin/user-groups/{group_uuid} \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Security \{#operation-users_api_admin_user_groups_delete_user_group_security\}

###### AdminApiKey \{#operation-users_api_admin_user_groups_delete_user_group_security_adminapikey\}

#### Parameters \{#operation-users_api_admin_user_groups_delete_user_group_parameters\}

###### group_uuid \{#operation-users_api_admin_user_groups_delete_user_group_parameters_group_uuid\}

User group ID.

### <b>PATCH</b> /v1/admin/user-groups/\{group\_uuid\} \{#operation-users_api_admin_user_groups_update_user_group\}

_Update User Group_

Update User Group

cURL

```curl
curl https://api.mistral.ai/v1/admin/user-groups/{group_uuid} \
 -X PATCH \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Security \{#operation-users_api_admin_user_groups_update_user_group_security\}

###### AdminApiKey \{#operation-users_api_admin_user_groups_update_user_group_security_adminapikey\}

#### Parameters \{#operation-users_api_admin_user_groups_update_user_group_parameters\}

###### group_uuid \{#operation-users_api_admin_user_groups_update_user_group_parameters_group_uuid\}

#### Request Example \{#operation-users_api_admin_user_groups_update_user_group_request-examples\}

```json
{}
```

#### Request Body \{#operation-users_api_admin_user_groups_update_user_group_request\}

###### description \{#operation-users_api_admin_user_groups_update_user_group_request_description\}

Updated description of the user group. Pass an empty string to clear it; omit the field or pass null to leave it unchanged.

_Example:_

```
Members of the platform engineering team
```

###### name \{#operation-users_api_admin_user_groups_update_user_group_request_name\}

Updated name of the user group.

_Example:_

```
Engineering Team
```

#### Responses Examples \{#operation-users_api_admin_user_groups_update_user_group_responses-examples\}

200

```json
{
  "description": null,
  "name": "Engineering Team",
  "uuid": "consequat do"
}
```

#### Responses \{#operation-users_api_admin_user_groups_update_user_group_responses\}

200

OK

###### description \{#operation-users_api_admin_user_groups_update_user_group_responses_200_application-json_description\}

Optional description of the user group.

_Example:_

```
Members of the platform engineering team
```

###### externally_managed \{#operation-users_api_admin_user_groups_update_user_group_responses_200_application-json_externally_managed\}

Whether the group is managed by an external system.

###### name \{#operation-users_api_admin_user_groups_update_user_group_responses_200_application-json_name\}

Name of the user group.

_Example:_

```
Engineering Team
```

###### organization_role \{#operation-users_api_admin_user_groups_update_user_group_responses_200_application-json_organization_role\}

Organization role assigned to the group.

###### uuid \{#operation-users_api_admin_user_groups_update_user_group_responses_200_application-json_uuid\}

User group ID.

### <b>GET</b> /v1/admin/user-groups/\{group\_uuid\}/members \{#operation-users_api_admin_user_groups_get_user_group_members\}

_Get User Group Members_

Get members of a user group.

cURL

```curl
curl https://api.mistral.ai/v1/admin/user-groups/{group_uuid}/members \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-users_api_admin_user_groups_get_user_group_members_security\}

###### AdminApiKey \{#operation-users_api_admin_user_groups_get_user_group_members_security_adminapikey\}

#### Parameters \{#operation-users_api_admin_user_groups_get_user_group_members_parameters\}

###### group_uuid \{#operation-users_api_admin_user_groups_get_user_group_members_parameters_group_uuid\}

User group ID.

###### page \{#operation-users_api_admin_user_groups_get_user_group_members_parameters_page\}

Page number to return.

###### page_size \{#operation-users_api_admin_user_groups_get_user_group_members_parameters_page_size\}

Maximum number of results per page.

#### Responses Examples \{#operation-users_api_admin_user_groups_get_user_group_members_responses-examples\}

200

```json
{
  "members": [
    {
      "email": null,
      "name": null,
      "user_uuid": "ipsum eiusmod"
    }
  ],
  "page": "1",
  "page_size": "25",
  "total": "12"
}
```

#### Responses \{#operation-users_api_admin_user_groups_get_user_group_members_responses\}

200

OK

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### members \{#operation-users_api_admin_user_groups_get_user_group_members_responses_200_application-json_members\}

Group members on this page.

##### AdminUserGroupMemberOut \{#operation-users_api_admin_user_groups_get_user_group_members_responses_200_application-json_members_adminusergroupmemberout\}

###### email \{#operation-users_api_admin_user_groups_get_user_group_members_responses_200_application-json_members_adminusergroupmemberout_email\}

Email address of the group member.

_Example:_

```
alice.martin@example.com
```

###### name \{#operation-users_api_admin_user_groups_get_user_group_members_responses_200_application-json_members_adminusergroupmemberout_name\}

Name of the group member.

_Example:_

```
Alice Martin
```

###### user_uuid \{#operation-users_api_admin_user_groups_get_user_group_members_responses_200_application-json_members_adminusergroupmemberout_user_uuid\}

User ID of the group member.

###### page \{#operation-users_api_admin_user_groups_get_user_group_members_responses_200_application-json_page\}

Page number returned.

_Example:_

```
1
```

###### page_size \{#operation-users_api_admin_user_groups_get_user_group_members_responses_200_application-json_page_size\}

Maximum number of results per page.

_Example:_

```
25
```

###### total \{#operation-users_api_admin_user_groups_get_user_group_members_responses_200_application-json_total\}

Total number of group members that match the request.

_Example:_

```
12
```

### <b>POST</b> /v1/admin/user-groups/\{group\_uuid\}/members \{#operation-users_api_admin_user_groups_assign_users_to_group\}

_Assign Users To Group_

Assign users to a user group.

cURL

```curl
curl https://api.mistral.ai/v1/admin/user-groups/{group_uuid}/members \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "user_uuids": [
    "ipsum eiusmod"
  ]
}'
```

#### Security \{#operation-users_api_admin_user_groups_assign_users_to_group_security\}

###### AdminApiKey \{#operation-users_api_admin_user_groups_assign_users_to_group_security_adminapikey\}

#### Parameters \{#operation-users_api_admin_user_groups_assign_users_to_group_parameters\}

###### group_uuid \{#operation-users_api_admin_user_groups_assign_users_to_group_parameters_group_uuid\}

#### Request Example \{#operation-users_api_admin_user_groups_assign_users_to_group_request-examples\}

```json
{
  "user_uuids": [
    "ipsum eiusmod"
  ]
}
```

#### Request Body \{#operation-users_api_admin_user_groups_assign_users_to_group_request\}

###### user_uuids \{#operation-users_api_admin_user_groups_assign_users_to_group_request_user_uuids\}

User IDs to add to the group.

### <b>DELETE</b> /v1/admin/user-groups/\{group\_uuid\}/members \{#operation-users_api_admin_user_groups_remove_users_from_group\}

_Remove Users From Group_

Remove users from a user group.

cURL

```curl
curl https://api.mistral.ai/v1/admin/user-groups/{group_uuid}/members \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "user_uuids": [
    "ipsum eiusmod"
  ]
}'
```

#### Security \{#operation-users_api_admin_user_groups_remove_users_from_group_security\}

###### AdminApiKey \{#operation-users_api_admin_user_groups_remove_users_from_group_security_adminapikey\}

#### Parameters \{#operation-users_api_admin_user_groups_remove_users_from_group_parameters\}

###### group_uuid \{#operation-users_api_admin_user_groups_remove_users_from_group_parameters_group_uuid\}

#### Request Example \{#operation-users_api_admin_user_groups_remove_users_from_group_request-examples\}

```json
{
  "user_uuids": [
    "ipsum eiusmod"
  ]
}
```

#### Request Body \{#operation-users_api_admin_user_groups_remove_users_from_group_request\}

###### user_uuids \{#operation-users_api_admin_user_groups_remove_users_from_group_request_user_uuids\}

User IDs to add to the group.

### <b>GET</b> /v1/admin/user-groups/\{group\_uuid\}/workspaces \{#operation-users_admin_user_groups_get_group_workspace_assignments\}

_Get Group Workspace Assignments_

List workspace assignments for a user group.

cURL

```curl
curl https://api.mistral.ai/v1/admin/user-groups/{group_uuid}/workspaces \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-users_admin_user_groups_get_group_workspace_assignments_security\}

###### AdminApiKey \{#operation-users_admin_user_groups_get_group_workspace_assignments_security_adminapikey\}

#### Parameters \{#operation-users_admin_user_groups_get_group_workspace_assignments_parameters\}

###### group_uuid \{#operation-users_admin_user_groups_get_group_workspace_assignments_parameters_group_uuid\}

User group ID.

###### page \{#operation-users_admin_user_groups_get_group_workspace_assignments_parameters_page\}

Page number to return.

###### page_size \{#operation-users_admin_user_groups_get_group_workspace_assignments_parameters_page_size\}

Maximum number of results per page.

#### Responses Examples \{#operation-users_admin_user_groups_get_group_workspace_assignments_responses-examples\}

200

```json
{
  "items": [
    {
      "created": "2025-10-07T20:56:01.974Z",
      "roles": [
        {
          "name": "ipsum eiusmod",
          "uuid": "consequat do"
        }
      ],
      "workspace_name": "Product Team",
      "workspace_uuid": "occaecat dolor sit"
    }
  ],
  "page": "1",
  "page_size": "25",
  "total": "2"
}
```

#### Responses \{#operation-users_admin_user_groups_get_group_workspace_assignments_responses\}

200

OK

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### items \{#operation-users_admin_user_groups_get_group_workspace_assignments_responses_200_application-json_items\}

Workspace assignments on this page.

##### GroupWorkspaceAssignmentOut \{#operation-users_admin_user_groups_get_group_workspace_assignments_responses_200_application-json_items_groupworkspaceassignmentout\}

###### created \{#operation-users_admin_user_groups_get_group_workspace_assignments_responses_200_application-json_items_groupworkspaceassignmentout_created\}

###### role_name \{#operation-users_admin_user_groups_get_group_workspace_assignments_responses_200_application-json_items_groupworkspaceassignmentout_role_name\}

Deprecated: Workspace assignments now support multiple roles. This field only contains the name of the first entry in `roles`; use `roles` instead.

###### role_uuid \{#operation-users_admin_user_groups_get_group_workspace_assignments_responses_200_application-json_items_groupworkspaceassignmentout_role_uuid\}

Deprecated: Workspace assignments now support multiple roles. This field only contains the UUID of the first entry in `roles`; use `roles` instead.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### roles \{#operation-users_admin_user_groups_get_group_workspace_assignments_responses_200_application-json_items_groupworkspaceassignmentout_roles\}

##### WorkspaceRoleRef \{#operation-users_admin_user_groups_get_group_workspace_assignments_responses_200_application-json_items_groupworkspaceassignmentout_roles_workspaceroleref\}

###### name \{#operation-users_admin_user_groups_get_group_workspace_assignments_responses_200_application-json_items_groupworkspaceassignmentout_roles_workspaceroleref_name\}

###### uuid \{#operation-users_admin_user_groups_get_group_workspace_assignments_responses_200_application-json_items_groupworkspaceassignmentout_roles_workspaceroleref_uuid\}

###### workspace_name \{#operation-users_admin_user_groups_get_group_workspace_assignments_responses_200_application-json_items_groupworkspaceassignmentout_workspace_name\}

Name of the Workspace.

_Example:_

```
Product Team
```

###### workspace_uuid \{#operation-users_admin_user_groups_get_group_workspace_assignments_responses_200_application-json_items_groupworkspaceassignmentout_workspace_uuid\}

###### page \{#operation-users_admin_user_groups_get_group_workspace_assignments_responses_200_application-json_page\}

Page number returned.

_Example:_

```
1
```

###### page_size \{#operation-users_admin_user_groups_get_group_workspace_assignments_responses_200_application-json_page_size\}

Maximum number of results per page.

_Example:_

```
25
```

###### total \{#operation-users_admin_user_groups_get_group_workspace_assignments_responses_200_application-json_total\}

Total number of Workspace assignments that match the request.

_Example:_

```
2
```

### <b>POST</b> /v1/admin/user-groups/\{group\_uuid\}/workspaces \{#operation-users_api_admin_user_groups_assign_group_to_workspace\}

_Assign Group To Workspace_

Assign a user group to a workspace.

cURL

```curl
curl https://api.mistral.ai/v1/admin/user-groups/{group_uuid}/workspaces \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "workspace_uuid": "ipsum eiusmod"
}'
```

#### Security \{#operation-users_api_admin_user_groups_assign_group_to_workspace_security\}

###### AdminApiKey \{#operation-users_api_admin_user_groups_assign_group_to_workspace_security_adminapikey\}

#### Parameters \{#operation-users_api_admin_user_groups_assign_group_to_workspace_parameters\}

###### group_uuid \{#operation-users_api_admin_user_groups_assign_group_to_workspace_parameters_group_uuid\}

User group ID.

#### Request Example \{#operation-users_api_admin_user_groups_assign_group_to_workspace_request-examples\}

```json
{
  "workspace_uuid": "ipsum eiusmod"
}
```

#### Request Body \{#operation-users_api_admin_user_groups_assign_group_to_workspace_request\}

###### role \{#operation-users_api_admin_user_groups_assign_group_to_workspace_request_role\}

###### role_names \{#operation-users_api_admin_user_groups_assign_group_to_workspace_request_role_names\}

Simplified role names to assign. Mutually exclusive with 'roles'.

###### roles \{#operation-users_api_admin_user_groups_assign_group_to_workspace_request_roles\}

Role values to assign. Mutually exclusive with 'role_names'.

###### workspace_uuid \{#operation-users_api_admin_user_groups_assign_group_to_workspace_request_workspace_uuid\}

### <b>DELETE</b> /v1/admin/user-groups/\{group\_uuid\}/workspaces/\{workspace\_uuid\} \{#operation-users_admin_user_groups_remove_group_from_workspace\}

_Remove Group From Workspace_

Remove a user group from a workspace.

cURL

```curl
curl https://api.mistral.ai/v1/admin/user-groups/{group_uuid}/workspaces/{workspace_uuid} \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Security \{#operation-users_admin_user_groups_remove_group_from_workspace_security\}

###### AdminApiKey \{#operation-users_admin_user_groups_remove_group_from_workspace_security_adminapikey\}

#### Parameters \{#operation-users_admin_user_groups_remove_group_from_workspace_parameters\}

###### group_uuid \{#operation-users_admin_user_groups_remove_group_from_workspace_parameters_group_uuid\}

User group ID.

###### workspace_uuid \{#operation-users_admin_user_groups_remove_group_from_workspace_parameters_workspace_uuid\}

Workspace ID.

### <b>PATCH</b> /v1/admin/user-groups/\{group\_uuid\}/workspaces/\{workspace\_uuid\} \{#operation-users_admin_user_groups_update_group_workspace_assignment\}

_Update Group Workspace Assignment_

Update the workspace role assignment for a user group.

Either set the group's roles with `role_names` or `roles`, which replaces all the roles it has on the
Workspace, or change them with `add_role_names`/`add_roles` and `remove_role_names`/`remove_roles`, which
keeps its other roles.

cURL

```curl
curl https://api.mistral.ai/v1/admin/user-groups/{group_uuid}/workspaces/{workspace_uuid} \
 -X PATCH \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Security \{#operation-users_admin_user_groups_update_group_workspace_assignment_security\}

###### AdminApiKey \{#operation-users_admin_user_groups_update_group_workspace_assignment_security_adminapikey\}

#### Parameters \{#operation-users_admin_user_groups_update_group_workspace_assignment_parameters\}

###### group_uuid \{#operation-users_admin_user_groups_update_group_workspace_assignment_parameters_group_uuid\}

User group ID.

###### workspace_uuid \{#operation-users_admin_user_groups_update_group_workspace_assignment_parameters_workspace_uuid\}

Workspace ID.

#### Request Example \{#operation-users_admin_user_groups_update_group_workspace_assignment_request-examples\}

```json
{}
```

#### Request Body \{#operation-users_admin_user_groups_update_group_workspace_assignment_request\}

Either set the group's roles on the Workspace, or add and remove some of them.

###### add_role_names \{#operation-users_admin_user_groups_update_group_workspace_assignment_request_add_role_names\}

Simplified role names to add to the existing roles. Mutually exclusive with 'add_roles'.

###### add_roles \{#operation-users_admin_user_groups_update_group_workspace_assignment_request_add_roles\}

Workspace roles assigned to the member.

###### remove_role_names \{#operation-users_admin_user_groups_update_group_workspace_assignment_request_remove_role_names\}

Simplified role names to remove from the existing roles. Mutually exclusive with 'remove_roles'.

###### remove_roles \{#operation-users_admin_user_groups_update_group_workspace_assignment_request_remove_roles\}

Workspace roles assigned to the member.

###### role \{#operation-users_admin_user_groups_update_group_workspace_assignment_request_role\}

###### role_names \{#operation-users_admin_user_groups_update_group_workspace_assignment_request_role_names\}

Simplified role names to assign. Mutually exclusive with 'roles'.

###### roles \{#operation-users_admin_user_groups_update_group_workspace_assignment_request_roles\}

Role values to assign. Mutually exclusive with 'role_names'.

### <b>PATCH</b> /v1/admin/user-groups/\{group\_uuid\}/organization-role \{#operation-users_admin_user_groups_update_user_group_organization_role\}

_Update User Group Organization Role_

Update the organization role for a user group.

cURL

```curl
curl https://api.mistral.ai/v1/admin/user-groups/{group_uuid}/organization-role \
 -X PATCH \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "organization_role": "member"
}'
```

#### Security \{#operation-users_admin_user_groups_update_user_group_organization_role_security\}

###### AdminApiKey \{#operation-users_admin_user_groups_update_user_group_organization_role_security_adminapikey\}

#### Parameters \{#operation-users_admin_user_groups_update_user_group_organization_role_parameters\}

###### group_uuid \{#operation-users_admin_user_groups_update_user_group_organization_role_parameters_group_uuid\}

User group ID.

#### Request Example \{#operation-users_admin_user_groups_update_user_group_organization_role_request-examples\}

```json
{
  "organization_role": "member"
}
```

#### Request Body \{#operation-users_admin_user_groups_update_user_group_organization_role_request\}

###### organization_role \{#operation-users_admin_user_groups_update_user_group_organization_role_request_organization_role\}

Organization role to assign to the group: a role name (`member`, `billing_manager`, `organization_admin`) or a role UUID.
