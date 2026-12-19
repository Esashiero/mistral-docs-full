# Beta Admin Workspaces

Source: /api/endpoint/beta/admin/workspaces

> (beta) Admin API - manage workspaces. Requires an admin API key.

## Beta Admin Workspaces Endpoints

(beta) Admin API - manage workspaces. Requires an admin API key.

### <b>GET</b> /v1/admin/workspaces \{#operation-users_api_admin_workspaces_get_workspaces\}

_Get Workspaces_

List Workspaces in the Organization.

cURL

```curl
curl https://api.mistral.ai/v1/admin/workspaces \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-users_api_admin_workspaces_get_workspaces_security\}

###### AdminApiKey \{#operation-users_api_admin_workspaces_get_workspaces_security_adminapikey\}

#### Parameters \{#operation-users_api_admin_workspaces_get_workspaces_parameters\}

###### page \{#operation-users_api_admin_workspaces_get_workspaces_parameters_page\}

Page number to return.

###### page_size \{#operation-users_api_admin_workspaces_get_workspaces_parameters_page_size\}

Maximum number of results per page.

###### is_archived \{#operation-users_api_admin_workspaces_get_workspaces_parameters_is_archived\}

Whether to include archived Workspaces.

###### search \{#operation-users_api_admin_workspaces_get_workspaces_parameters_search\}

Search term to filter Workspaces by name.

#### Responses Examples \{#operation-users_api_admin_workspaces_get_workspaces_responses-examples\}

200

```json
{
  "items": [
    {
      "description": null,
      "icon": null,
      "is_default": false,
      "name": "Product Team",
      "uuid": "consequat do"
    }
  ],
  "page": "1",
  "page_size": "25",
  "total": "3"
}
```

#### Responses \{#operation-users_api_admin_workspaces_get_workspaces_responses\}

200

OK

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### items \{#operation-users_api_admin_workspaces_get_workspaces_responses_200_application-json_items\}

Workspaces on this page.

##### WorkspaceOUT \{#operation-users_api_admin_workspaces_get_workspaces_responses_200_application-json_items_workspaceout\}

###### description \{#operation-users_api_admin_workspaces_get_workspaces_responses_200_application-json_items_workspaceout_description\}

Workspace description.

_Example:_

```
Workspace for product and design teams
```

###### groups_count \{#operation-users_api_admin_workspaces_get_workspaces_responses_200_application-json_items_workspaceout_groups_count\}

Number of groups assigned to the Workspace.

_Example:_

```
3
```

###### icon \{#operation-users_api_admin_workspaces_get_workspaces_responses_200_application-json_items_workspaceout_icon\}

Workspace icon.

_Example:_

```
★
```

###### is_default \{#operation-users_api_admin_workspaces_get_workspaces_responses_200_application-json_items_workspaceout_is_default\}

Whether this is the default Workspace for the Organization.

###### members_count \{#operation-users_api_admin_workspaces_get_workspaces_responses_200_application-json_items_workspaceout_members_count\}

Number of members in the Workspace.

###### name \{#operation-users_api_admin_workspaces_get_workspaces_responses_200_application-json_items_workspaceout_name\}

Workspace name.

_Example:_

```
Product Team
```

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### spend_limit \{#operation-users_api_admin_workspaces_get_workspaces_responses_200_application-json_items_workspaceout_spend_limit\}

Workspace spending limit.

##### WorkspaceSpendLimitOUT \{#operation-users_api_admin_workspaces_get_workspaces_responses_200_application-json_items_workspaceout_spend_limit_workspacespendlimitout\}

Workspace spending limit.

###### currency \{#operation-users_api_admin_workspaces_get_workspaces_responses_200_application-json_items_workspaceout_spend_limit_workspacespendlimitout_currency\}

Currency used for the Workspace spending limit.

_Example:_

```
USD
```

###### no_monthly_limit \{#operation-users_api_admin_workspaces_get_workspaces_responses_200_application-json_items_workspaceout_spend_limit_workspacespendlimitout_no_monthly_limit\}

Whether the Workspace has no monthly spending limit.

###### value \{#operation-users_api_admin_workspaces_get_workspaces_responses_200_application-json_items_workspaceout_spend_limit_workspacespendlimitout_value\}

Monthly spending limit for the Workspace.

###### uuid \{#operation-users_api_admin_workspaces_get_workspaces_responses_200_application-json_items_workspaceout_uuid\}

Workspace ID.

###### object \{#operation-users_api_admin_workspaces_get_workspaces_responses_200_application-json_object\}

Type of paginated API object.

_Default Value:_ `"list"`

###### page \{#operation-users_api_admin_workspaces_get_workspaces_responses_200_application-json_page\}

Page number returned.

_Example:_

```
1
```

###### page_size \{#operation-users_api_admin_workspaces_get_workspaces_responses_200_application-json_page_size\}

Maximum number of results per page.

_Example:_

```
25
```

###### total \{#operation-users_api_admin_workspaces_get_workspaces_responses_200_application-json_total\}

Total number of Workspaces that match the request.

_Example:_

```
3
```

### <b>POST</b> /v1/admin/workspaces \{#operation-users_api_admin_workspaces_create_workspace\}

_Create Workspace_

Create a Workspace.

cURL

```curl
curl https://api.mistral.ai/v1/admin/workspaces \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "admin_user_id": "ipsum eiusmod",
  "name": "Product Team"
}'
```

#### Security \{#operation-users_api_admin_workspaces_create_workspace_security\}

###### AdminApiKey \{#operation-users_api_admin_workspaces_create_workspace_security_adminapikey\}

#### Request Example \{#operation-users_api_admin_workspaces_create_workspace_request-examples\}

```json
{
  "admin_user_id": "ipsum eiusmod",
  "name": "Product Team"
}
```

#### Request Body \{#operation-users_api_admin_workspaces_create_workspace_request\}

###### add_all_org_members \{#operation-users_api_admin_workspaces_create_workspace_request_add_all_org_members\}

Whether to add all Organization members to the Workspace.

_Default Value:_ `false`

###### admin_user_id \{#operation-users_api_admin_workspaces_create_workspace_request_admin_user_id\}

User ID to grant the Workspace Admin role to.

###### description \{#operation-users_api_admin_workspaces_create_workspace_request_description\}

Workspace description.

_Example:_

```
Workspace for product and design teams
```

_Default Value:_ `""`

###### icon \{#operation-users_api_admin_workspaces_create_workspace_request_icon\}

Workspace icon.

_Example:_

```
★
```

_Default Value:_ `""`

###### name \{#operation-users_api_admin_workspaces_create_workspace_request_name\}

Workspace name.

_Example:_

```
Product Team
```

#### Responses Examples \{#operation-users_api_admin_workspaces_create_workspace_responses-examples\}

200

```json
{
  "description": null,
  "icon": null,
  "is_default": false,
  "name": "Product Team",
  "raw_role": "48436751-ee56-44bd-8a2d-712233977821",
  "raw_roles": [
    "48436751-ee56-44bd-8a2d-712233977821"
  ],
  "role": "consequat do",
  "uuid": "reprehenderit ut dolore"
}
```

#### Responses \{#operation-users_api_admin_workspaces_create_workspace_responses\}

200

OK

###### description \{#operation-users_api_admin_workspaces_create_workspace_responses_200_application-json_description\}

Workspace description.

_Example:_

```
Workspace for product and design teams
```

###### groups_count \{#operation-users_api_admin_workspaces_create_workspace_responses_200_application-json_groups_count\}

Number of groups assigned to the Workspace.

_Example:_

```
3
```

###### icon \{#operation-users_api_admin_workspaces_create_workspace_responses_200_application-json_icon\}

Workspace icon.

_Example:_

```
★
```

###### is_default \{#operation-users_api_admin_workspaces_create_workspace_responses_200_application-json_is_default\}

Whether this is the default Workspace for the Organization.

###### members_count \{#operation-users_api_admin_workspaces_create_workspace_responses_200_application-json_members_count\}

Number of members in the Workspace.

###### name \{#operation-users_api_admin_workspaces_create_workspace_responses_200_application-json_name\}

Workspace name.

_Example:_

```
Product Team
```

###### raw_role \{#operation-users_api_admin_workspaces_create_workspace_responses_200_application-json_raw_role\}

Deprecated first role of 'raw_roles'. Use 'raw_roles' instead.

###### raw_roles \{#operation-users_api_admin_workspaces_create_workspace_responses_200_application-json_raw_roles\}

Roles granted for the Workspace.

###### role \{#operation-users_api_admin_workspaces_create_workspace_responses_200_application-json_role\}

Deprecated name of the first role of 'raw_roles'. Use 'raw_roles' instead.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### spend_limit \{#operation-users_api_admin_workspaces_create_workspace_responses_200_application-json_spend_limit\}

Workspace spending limit.

##### WorkspaceSpendLimitOUT \{#operation-users_api_admin_workspaces_create_workspace_responses_200_application-json_spend_limit_workspacespendlimitout\}

Workspace spending limit.

###### currency \{#operation-users_api_admin_workspaces_create_workspace_responses_200_application-json_spend_limit_workspacespendlimitout_currency\}

Currency used for the Workspace spending limit.

_Example:_

```
USD
```

###### no_monthly_limit \{#operation-users_api_admin_workspaces_create_workspace_responses_200_application-json_spend_limit_workspacespendlimitout_no_monthly_limit\}

Whether the Workspace has no monthly spending limit.

###### value \{#operation-users_api_admin_workspaces_create_workspace_responses_200_application-json_spend_limit_workspacespendlimitout_value\}

Monthly spending limit for the Workspace.

###### uuid \{#operation-users_api_admin_workspaces_create_workspace_responses_200_application-json_uuid\}

Workspace ID.

### <b>DELETE</b> /v1/admin/workspaces/\{workspace\_uuid\} \{#operation-users_api_admin_workspaces_delete_workspaces\}

_Delete Workspace_

Archive a Workspace.

cURL

```curl
curl https://api.mistral.ai/v1/admin/workspaces/{workspace_uuid} \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Security \{#operation-users_api_admin_workspaces_delete_workspaces_security\}

###### AdminApiKey \{#operation-users_api_admin_workspaces_delete_workspaces_security_adminapikey\}

#### Parameters \{#operation-users_api_admin_workspaces_delete_workspaces_parameters\}

###### workspace_uuid \{#operation-users_api_admin_workspaces_delete_workspaces_parameters_workspace_uuid\}

Workspace ID.

### <b>PATCH</b> /v1/admin/workspaces/\{workspace\_uuid\} \{#operation-users_api_admin_workspaces_update_workspaces\}

_Update Workspace_

Update a Workspace.

cURL

```curl
curl https://api.mistral.ai/v1/admin/workspaces/{workspace_uuid} \
 -X PATCH \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Security \{#operation-users_api_admin_workspaces_update_workspaces_security\}

###### AdminApiKey \{#operation-users_api_admin_workspaces_update_workspaces_security_adminapikey\}

#### Parameters \{#operation-users_api_admin_workspaces_update_workspaces_parameters\}

###### workspace_uuid \{#operation-users_api_admin_workspaces_update_workspaces_parameters_workspace_uuid\}

Workspace ID.

#### Request Example \{#operation-users_api_admin_workspaces_update_workspaces_request-examples\}

```json
{}
```

#### Request Body \{#operation-users_api_admin_workspaces_update_workspaces_request\}

###### description \{#operation-users_api_admin_workspaces_update_workspaces_request_description\}

Updated Workspace description.

_Example:_

```
Workspace for product and design teams
```

###### icon \{#operation-users_api_admin_workspaces_update_workspaces_request_icon\}

Updated Workspace icon.

_Example:_

```
★
```

###### name \{#operation-users_api_admin_workspaces_update_workspaces_request_name\}

Updated Workspace name.

_Example:_

```
Product Team
```

#### Responses Examples \{#operation-users_api_admin_workspaces_update_workspaces_responses-examples\}

200

```json
{
  "description": null,
  "icon": null,
  "is_default": false,
  "name": "Product Team",
  "uuid": "consequat do"
}
```

#### Responses \{#operation-users_api_admin_workspaces_update_workspaces_responses\}

200

OK

###### description \{#operation-users_api_admin_workspaces_update_workspaces_responses_200_application-json_description\}

Workspace description.

_Example:_

```
Workspace for product and design teams
```

###### groups_count \{#operation-users_api_admin_workspaces_update_workspaces_responses_200_application-json_groups_count\}

Number of groups assigned to the Workspace.

_Example:_

```
3
```

###### icon \{#operation-users_api_admin_workspaces_update_workspaces_responses_200_application-json_icon\}

Workspace icon.

_Example:_

```
★
```

###### is_default \{#operation-users_api_admin_workspaces_update_workspaces_responses_200_application-json_is_default\}

Whether this is the default Workspace for the Organization.

###### members_count \{#operation-users_api_admin_workspaces_update_workspaces_responses_200_application-json_members_count\}

Number of members in the Workspace.

###### name \{#operation-users_api_admin_workspaces_update_workspaces_responses_200_application-json_name\}

Workspace name.

_Example:_

```
Product Team
```

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### spend_limit \{#operation-users_api_admin_workspaces_update_workspaces_responses_200_application-json_spend_limit\}

Workspace spending limit.

##### WorkspaceSpendLimitOUT \{#operation-users_api_admin_workspaces_update_workspaces_responses_200_application-json_spend_limit_workspacespendlimitout\}

Workspace spending limit.

###### currency \{#operation-users_api_admin_workspaces_update_workspaces_responses_200_application-json_spend_limit_workspacespendlimitout_currency\}

Currency used for the Workspace spending limit.

_Example:_

```
USD
```

###### no_monthly_limit \{#operation-users_api_admin_workspaces_update_workspaces_responses_200_application-json_spend_limit_workspacespendlimitout_no_monthly_limit\}

Whether the Workspace has no monthly spending limit.

###### value \{#operation-users_api_admin_workspaces_update_workspaces_responses_200_application-json_spend_limit_workspacespendlimitout_value\}

Monthly spending limit for the Workspace.

###### uuid \{#operation-users_api_admin_workspaces_update_workspaces_responses_200_application-json_uuid\}

Workspace ID.

### <b>GET</b> /v1/admin/workspaces/\{workspace\_uuid\}/users \{#operation-users_api_admin_workspaces_list_workspace_users\}

_List Workspace Users_

List the members of a Workspace, direct or through a group, with their roles.

cURL

```curl
curl https://api.mistral.ai/v1/admin/workspaces/{workspace_uuid}/users \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-users_api_admin_workspaces_list_workspace_users_security\}

###### AdminApiKey \{#operation-users_api_admin_workspaces_list_workspace_users_security_adminapikey\}

#### Parameters \{#operation-users_api_admin_workspaces_list_workspace_users_parameters\}

###### workspace_uuid \{#operation-users_api_admin_workspaces_list_workspace_users_parameters_workspace_uuid\}

Workspace ID.

###### page \{#operation-users_api_admin_workspaces_list_workspace_users_parameters_page\}

Page number to return.

###### page_size \{#operation-users_api_admin_workspaces_list_workspace_users_parameters_page_size\}

Maximum number of results per page.

###### include_inactive \{#operation-users_api_admin_workspaces_list_workspace_users_parameters_include_inactive\}

Whether to include deactivated and blocked members.

#### Responses Examples \{#operation-users_api_admin_workspaces_list_workspace_users_responses-examples\}

200

```json
{
  "items": [
    {
      "direct_member": "true",
      "email": null,
      "externally_managed": "false",
      "group_grants": [
        {
          "group_id": "ipsum eiusmod",
          "group_name": "Engineering",
          "roles": [
            "user"
          ]
        }
      ],
      "name": null,
      "roles": [
        "user"
      ],
      "status": "active",
      "user_id": "reprehenderit ut dolore"
    }
  ],
  "page": "1",
  "page_size": "25",
  "total": "42"
}
```

#### Responses \{#operation-users_api_admin_workspaces_list_workspace_users_responses\}

200

OK

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### items \{#operation-users_api_admin_workspaces_list_workspace_users_responses_200_application-json_items\}

Members of the Workspace on this page, direct or through a group.

##### AdminWorkspaceMemberOUT \{#operation-users_api_admin_workspaces_list_workspace_users_responses_200_application-json_items_adminworkspacememberout\}

###### direct_member \{#operation-users_api_admin_workspaces_list_workspace_users_responses_200_application-json_items_adminworkspacememberout_direct_member\}

Whether the user is a direct member of the Workspace. Members who only belong to it through a group are managed by changing the group.

_Example:_

```
true
```

###### email \{#operation-users_api_admin_workspaces_list_workspace_users_responses_200_application-json_items_adminworkspacememberout_email\}

Email address of the Workspace member.

_Example:_

```
alice.martin@example.com
```

###### externally_managed \{#operation-users_api_admin_workspaces_list_workspace_users_responses_200_application-json_items_adminworkspacememberout_externally_managed\}

Whether the member is managed by an external identity provider, through SSO or SCIM.

_Example:_

```
false
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### group_grants \{#operation-users_api_admin_workspaces_list_workspace_users_responses_200_application-json_items_adminworkspacememberout_group_grants\}

Groups assigned to the Workspace that grant the member roles, with the roles each one grants.

##### AdminWorkspaceGroupGrantOUT \{#operation-users_api_admin_workspaces_list_workspace_users_responses_200_application-json_items_adminworkspacememberout_group_grants_adminworkspacegroupgrantout\}

###### group_id \{#operation-users_api_admin_workspaces_list_workspace_users_responses_200_application-json_items_adminworkspacememberout_group_grants_adminworkspacegroupgrantout_group_id\}

ID of the group assigned to the Workspace.

###### group_name \{#operation-users_api_admin_workspaces_list_workspace_users_responses_200_application-json_items_adminworkspacememberout_group_grants_adminworkspacegroupgrantout_group_name\}

Name of the group assigned to the Workspace.

_Example:_

```
Engineering
```

###### roles \{#operation-users_api_admin_workspaces_list_workspace_users_responses_200_application-json_items_adminworkspacememberout_group_grants_adminworkspacegroupgrantout_roles\}

Names of the Workspace roles the group assignment grants.

###### name \{#operation-users_api_admin_workspaces_list_workspace_users_responses_200_application-json_items_adminworkspacememberout_name\}

Name of the Workspace member.

_Example:_

```
Alice Martin
```

###### roles \{#operation-users_api_admin_workspaces_list_workspace_users_responses_200_application-json_items_adminworkspacememberout_roles\}

Names of the Workspace roles assigned directly to the member.

###### status \{#operation-users_api_admin_workspaces_list_workspace_users_responses_200_application-json_items_adminworkspacememberout_status\}

###### user_id \{#operation-users_api_admin_workspaces_list_workspace_users_responses_200_application-json_items_adminworkspacememberout_user_id\}

User ID of the Workspace member.

###### page \{#operation-users_api_admin_workspaces_list_workspace_users_responses_200_application-json_page\}

Page number returned.

_Example:_

```
1
```

###### page_size \{#operation-users_api_admin_workspaces_list_workspace_users_responses_200_application-json_page_size\}

Maximum number of results per page.

_Example:_

```
25
```

###### total \{#operation-users_api_admin_workspaces_list_workspace_users_responses_200_application-json_total\}

Total number of members of the Workspace.

_Example:_

```
42
```

### <b>PATCH</b> /v1/admin/workspaces/\{workspace\_uuid\}/users \{#operation-users_api_admin_workspaces_add_or_update_users_workspaces\}

_Add Or Update Users Workspaces_

Add or update Workspace members.

For each member, either set its roles with `roles` or `role_names`, which replaces all the roles it has in
the Workspace, or change them with `add_roles`/`add_role_names` and `remove_roles`/`remove_role_names`,
which keeps its other roles. Users who are not yet members are added with the given roles.

cURL

```curl
curl https://api.mistral.ai/v1/admin/workspaces/{workspace_uuid}/users \
 -X PATCH \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Security \{#operation-users_api_admin_workspaces_add_or_update_users_workspaces_security\}

###### AdminApiKey \{#operation-users_api_admin_workspaces_add_or_update_users_workspaces_security_adminapikey\}

#### Parameters \{#operation-users_api_admin_workspaces_add_or_update_users_workspaces_parameters\}

###### workspace_uuid \{#operation-users_api_admin_workspaces_add_or_update_users_workspaces_parameters_workspace_uuid\}

Workspace ID.

#### Request Example \{#operation-users_api_admin_workspaces_add_or_update_users_workspaces_request-examples\}

```json
{}
```

#### Request Body \{#operation-users_api_admin_workspaces_add_or_update_users_workspaces_request\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### members \{#operation-users_api_admin_workspaces_add_or_update_users_workspaces_request_members\}

Workspace members to add or update. 'roles' or 'role_names' replace the member's roles; 'add_*' and 'remove_*' change them without touching the others.

##### AdminWorkspaceMemberUpsertSingleIN \{#operation-users_api_admin_workspaces_add_or_update_users_workspaces_request_members_adminworkspacememberupsertsinglein\}

Workspace member to add or update, either by setting its roles or by adding and removing some.

###### add_role_names \{#operation-users_api_admin_workspaces_add_or_update_users_workspaces_request_members_adminworkspacememberupsertsinglein_add_role_names\}

Simplified role names to add to the existing roles. Mutually exclusive with 'add_roles'.

###### add_roles \{#operation-users_api_admin_workspaces_add_or_update_users_workspaces_request_members_adminworkspacememberupsertsinglein_add_roles\}

Workspace roles assigned to the member.

###### remove_role_names \{#operation-users_api_admin_workspaces_add_or_update_users_workspaces_request_members_adminworkspacememberupsertsinglein_remove_role_names\}

Simplified role names to remove from the existing roles. Mutually exclusive with 'remove_roles'.

###### remove_roles \{#operation-users_api_admin_workspaces_add_or_update_users_workspaces_request_members_adminworkspacememberupsertsinglein_remove_roles\}

Workspace roles assigned to the member.

###### role \{#operation-users_api_admin_workspaces_add_or_update_users_workspaces_request_members_adminworkspacememberupsertsinglein_role\}

Deprecated legacy single role value, kept for backward compatibility. Mutually exclusive with 'role_name'.

###### role_name \{#operation-users_api_admin_workspaces_add_or_update_users_workspaces_request_members_adminworkspacememberupsertsinglein_role_name\}

Deprecated single role name, kept for backward compatibility. Mutually exclusive with 'role'.

###### role_names \{#operation-users_api_admin_workspaces_add_or_update_users_workspaces_request_members_adminworkspacememberupsertsinglein_role_names\}

Simplified role names to assign. Mutually exclusive with 'roles'.

###### roles \{#operation-users_api_admin_workspaces_add_or_update_users_workspaces_request_members_adminworkspacememberupsertsinglein_roles\}

Role values to assign. Mutually exclusive with 'role_names'.

###### user_uuid \{#operation-users_api_admin_workspaces_add_or_update_users_workspaces_request_members_adminworkspacememberupsertsinglein_user_uuid\}

User ID of the Workspace member.

#### Responses Examples \{#operation-users_api_admin_workspaces_add_or_update_users_workspaces_responses-examples\}

200

```json
{
  "added_members_count": "1",
  "updated_members_count": "0"
}
```

#### Responses \{#operation-users_api_admin_workspaces_add_or_update_users_workspaces_responses\}

200

OK

###### added_members_count \{#operation-users_api_admin_workspaces_add_or_update_users_workspaces_responses_200_application-json_added_members_count\}

Number of users added to the Workspace.

_Example:_

```
1
```

###### updated_members_count \{#operation-users_api_admin_workspaces_add_or_update_users_workspaces_responses_200_application-json_updated_members_count\}

Number of Workspace members updated.

_Example:_

```
0
```

### <b>POST</b> /v1/admin/workspaces/\{workspace\_uuid\}/add-users \{#operation-users_api_admin_workspaces_add_users_workspaces\}

_Add Users Workspaces_

Add members to a Workspace.

cURL

```curl
curl https://api.mistral.ai/v1/admin/workspaces/{workspace_uuid}/add-users \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Security \{#operation-users_api_admin_workspaces_add_users_workspaces_security\}

###### AdminApiKey \{#operation-users_api_admin_workspaces_add_users_workspaces_security_adminapikey\}

#### Parameters \{#operation-users_api_admin_workspaces_add_users_workspaces_parameters\}

###### workspace_uuid \{#operation-users_api_admin_workspaces_add_users_workspaces_parameters_workspace_uuid\}

Workspace ID.

#### Request Example \{#operation-users_api_admin_workspaces_add_users_workspaces_request-examples\}

```json
{}
```

#### Request Body \{#operation-users_api_admin_workspaces_add_users_workspaces_request\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### members \{#operation-users_api_admin_workspaces_add_users_workspaces_request_members\}

Workspace members to add or update.

##### AdminWorkspaceMemberSingleIN \{#operation-users_api_admin_workspaces_add_users_workspaces_request_members_adminworkspacemembersinglein\}

###### role \{#operation-users_api_admin_workspaces_add_users_workspaces_request_members_adminworkspacemembersinglein_role\}

Deprecated legacy single role value, kept for backward compatibility. Mutually exclusive with 'role_name'.

###### role_name \{#operation-users_api_admin_workspaces_add_users_workspaces_request_members_adminworkspacemembersinglein_role_name\}

Deprecated single role name, kept for backward compatibility. Mutually exclusive with 'role'.

###### role_names \{#operation-users_api_admin_workspaces_add_users_workspaces_request_members_adminworkspacemembersinglein_role_names\}

Simplified role names to assign. Mutually exclusive with 'roles'.

###### roles \{#operation-users_api_admin_workspaces_add_users_workspaces_request_members_adminworkspacemembersinglein_roles\}

Role values to assign. Mutually exclusive with 'role_names'.

###### user_uuid \{#operation-users_api_admin_workspaces_add_users_workspaces_request_members_adminworkspacemembersinglein_user_uuid\}

User ID of the Workspace member.

#### Responses Examples \{#operation-users_api_admin_workspaces_add_users_workspaces_responses-examples\}

200

```json
{
  "added_members_count": "1"
}
```

#### Responses \{#operation-users_api_admin_workspaces_add_users_workspaces_responses\}

200

OK

###### added_members_count \{#operation-users_api_admin_workspaces_add_users_workspaces_responses_200_application-json_added_members_count\}

Number of users added to the Workspace.

_Example:_

```
1
```

### <b>DELETE</b> /v1/admin/workspaces/\{workspace\_uuid\}/remove-users \{#operation-users_api_admin_workspaces_remove_users_workspaces\}

_Remove Users Workspaces_

Remove members from a Workspace.

cURL

```curl
curl https://api.mistral.ai/v1/admin/workspaces/{workspace_uuid}/remove-users \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "members": [
    {
      "user_uuid": "ipsum eiusmod"
    }
  ]
}'
```

#### Security \{#operation-users_api_admin_workspaces_remove_users_workspaces_security\}

###### AdminApiKey \{#operation-users_api_admin_workspaces_remove_users_workspaces_security_adminapikey\}

#### Parameters \{#operation-users_api_admin_workspaces_remove_users_workspaces_parameters\}

###### workspace_uuid \{#operation-users_api_admin_workspaces_remove_users_workspaces_parameters_workspace_uuid\}

Workspace ID.

#### Request Example \{#operation-users_api_admin_workspaces_remove_users_workspaces_request-examples\}

```json
{
  "members": [
    {
      "user_uuid": "ipsum eiusmod"
    }
  ]
}
```

#### Request Body \{#operation-users_api_admin_workspaces_remove_users_workspaces_request\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### members \{#operation-users_api_admin_workspaces_remove_users_workspaces_request_members\}

Workspace members to remove.

##### BaseWorkspaceMemberIN \{#operation-users_api_admin_workspaces_remove_users_workspaces_request_members_baseworkspacememberin\}

###### user_uuid \{#operation-users_api_admin_workspaces_remove_users_workspaces_request_members_baseworkspacememberin_user_uuid\}

User ID of the Workspace member.

#### Responses Examples \{#operation-users_api_admin_workspaces_remove_users_workspaces_responses-examples\}

200

```json
{
  "deleted_members_count": "1"
}
```

#### Responses \{#operation-users_api_admin_workspaces_remove_users_workspaces_responses\}

200

OK

###### deleted_members_count \{#operation-users_api_admin_workspaces_remove_users_workspaces_responses_200_application-json_deleted_members_count\}

Number of Workspace members removed.

_Example:_

```
1
```

###### not_deleted_members \{#operation-users_api_admin_workspaces_remove_users_workspaces_responses_200_application-json_not_deleted_members\}

Users that could not be removed.
