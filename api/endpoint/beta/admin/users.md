# Beta Admin Users

Source: /api/endpoint/beta/admin/users

> (beta) Admin API - manage users. Requires an admin API key.

## Beta Admin Users Endpoints

(beta) Admin API - manage users. Requires an admin API key.

### <b>GET</b> /v1/admin/users \{#operation-users_api_admin_users_get_users\}

_Get Users_

List Organization members and pending invitations.

**Collecting the full list.** Call the endpoint once, then pass the `next_cursor` of each response
as `cursor` on the next request until `next_cursor` is `null`. Keep the same `page_size` and
`include_inactive` on every request.

**Guarantees with a cursor.**
- Members are ordered by their membership ID, invitations by their invitation ID. Both IDs are
unique and never change, so the order is the same on every request.
- Each membership and each pending invitation is returned at most once, even if members are
added, removed or deactivated while you page.
- A member or invitation removed, deactivated, accepted or cancelled before the walk reaches it
is not returned.
- A member removed and added back during the walk gets a new membership, so it can appear again
under the same `uuid`. Key your export on `uuid` and ignore repeats.
- A member or invitation created during the collection is returned if you reach the end of the
list after it was created.
- `total` is not computed (`null`), so it cannot change between pages.
- Each page holds up to `page_size` members and up to `page_size` invitations. Once one list is
exhausted, later pages return it empty while the other continues.
- A page can contain fewer than `page_size` members without being the last one: only a `null`
`next_cursor` marks the end.

**Offset pagination is deprecated.** `page` still works, together with `page_size`, and still
returns `total`, but it will be removed in a future version. Page windows shift when the
organization changes between requests, so use the cursor to read a complete list. The
`next_cursor` of an offset response continues from that page without gaps, so you can switch to
the cursor at any point.

An invalid `cursor` returns a 400.

cURL

```curl
curl https://api.mistral.ai/v1/admin/users \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-users_api_admin_users_get_users_security\}

###### AdminApiKey \{#operation-users_api_admin_users_get_users_security_adminapikey\}

#### Parameters \{#operation-users_api_admin_users_get_users_parameters\}

###### page \{#operation-users_api_admin_users_get_users_parameters_page\}

Deprecated: use `cursor` instead. Page number to return. Page windows shift when members change between requests, so a full list read with `page` can miss or repeat rows.

###### page_size \{#operation-users_api_admin_users_get_users_parameters_page_size\}

Maximum number of results per page.

###### cursor \{#operation-users_api_admin_users_get_users_parameters_cursor\}

Continuation token from the `next_cursor` of a previous response. When set, the deprecated `page` is ignored and the response has no `total`. Prefer it over `page` to read a full, consistent list.

###### email \{#operation-users_api_admin_users_get_users_parameters_email\}

Email address to filter users and invitations.

###### include_inactive \{#operation-users_api_admin_users_get_users_parameters_include_inactive\}

Also return deactivated and blocked members.

#### Responses Examples \{#operation-users_api_admin_users_get_users_responses-examples\}

200

```json
{
  "invites": [
    {
      "created_at": "2025-10-07T20:56:01.974Z",
      "email": "alice.martin@example.com",
      "expired": false,
      "raw_role": "0d48f530-095c-43fe-8aea-6673bcacabe6",
      "raw_roles": [
        "0d48f530-095c-43fe-8aea-6673bcacabe6"
      ],
      "role": "consequat do",
      "uuid": "reprehenderit ut dolore"
    }
  ],
  "members": [
    {
      "created_at": "2025-10-07T20:56:01.974Z",
      "email": null,
      "name": null,
      "oid_id": null,
      "raw_role": "0d48f530-095c-43fe-8aea-6673bcacabe6",
      "raw_roles": [
        "0d48f530-095c-43fe-8aea-6673bcacabe6"
      ],
      "role": "occaecat dolor sit",
      "role_names": [
        "nostrud"
      ],
      "roles": [
        "aute aliqua aute commodo"
      ],
      "uuid": "irure"
    }
  ],
  "page": null,
  "page_size": null,
  "total": null
}
```

#### Responses \{#operation-users_api_admin_users_get_users_responses\}

200

OK

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### invites \{#operation-users_api_admin_users_get_users_responses_200_application-json_invites\}

Pending Organization invitations on this page.

##### AdminOrganizationInviteOUT \{#operation-users_api_admin_users_get_users_responses_200_application-json_invites_adminorganizationinviteout\}

###### created_at \{#operation-users_api_admin_users_get_users_responses_200_application-json_invites_adminorganizationinviteout_created_at\}

Time when the invitation was created.

###### email \{#operation-users_api_admin_users_get_users_responses_200_application-json_invites_adminorganizationinviteout_email\}

Email address invited to the Organization.

_Example:_

```
alice.martin@example.com
```

###### expired \{#operation-users_api_admin_users_get_users_responses_200_application-json_invites_adminorganizationinviteout_expired\}

Whether the invitation has expired.

###### raw_role \{#operation-users_api_admin_users_get_users_responses_200_application-json_invites_adminorganizationinviteout_raw_role\}

###### raw_roles \{#operation-users_api_admin_users_get_users_responses_200_application-json_invites_adminorganizationinviteout_raw_roles\}

Organization roles assigned to the member.

###### role \{#operation-users_api_admin_users_get_users_responses_200_application-json_invites_adminorganizationinviteout_role\}

Deprecated name of the first role of 'raw_roles'. Use 'raw_roles' instead.

###### uuid \{#operation-users_api_admin_users_get_users_responses_200_application-json_invites_adminorganizationinviteout_uuid\}

Organization invitation ID.

###### workspace_uuids \{#operation-users_api_admin_users_get_users_responses_200_application-json_invites_adminorganizationinviteout_workspace_uuids\}

Workspace IDs the invited user will join.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### members \{#operation-users_api_admin_users_get_users_responses_200_application-json_members\}

Organization members on this page.

##### AdminOrganizationMemberOUT \{#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout\}

###### created_at \{#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout_created_at\}

Date the member was added to the Organization.

###### email \{#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout_email\}

Email address of the Organization member.

_Example:_

```
alice.martin@example.com
```

###### is_sso_outsider \{#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout_is_sso_outsider\}

Whether the member is outside the SSO domain.

###### last_login_at \{#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout_last_login_at\}

Last time the member signed in to the Organization, accurate to about 30 minutes. Null if they never signed in.

_Example:_

```
2026-11-04T09:12:00Z
```

###### name \{#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout_name\}

Name of the Organization member.

_Example:_

```
Alice Martin
```

###### oid_id \{#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout_oid_id\}

Identity provider ID for the member.

###### raw_role \{#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout_raw_role\}

###### raw_roles \{#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout_raw_roles\}

Organization roles assigned to the member.

###### role \{#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout_role\}

Deprecated name of the first role of 'raw_roles'. Use 'raw_roles' instead.

###### role_names \{#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout_role_names\}

Names of the Organization roles assigned to the member, in the form 'role_names' accepts.

###### roles \{#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout_roles\}

Names of the Organization roles assigned to the member.

###### status \{#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout_status\}

Account status of the member. Deactivated and blocked members cannot access the Organization.

_Example:_

```
active
```

_Default Value:_ `"active"`

###### subscription_types \{#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout_subscription_types\}

Product seats assigned to the member.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### subscriptions \{#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout_subscriptions\}

Subscriptions assigned to the member.

##### MemberSubscriptionOUT \{#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout_subscriptions_membersubscriptionout\}

###### member_has_access \{#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout_subscriptions_membersubscriptionout_member_has_access\}

Whether the member currently has access to the plan.

###### plan \{#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout_subscriptions_membersubscriptionout_plan\}

Plan assigned to the member.

###### self_service \{#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout_subscriptions_membersubscriptionout_self_service\}

Whether the subscription was created through self-service.

###### status \{#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout_subscriptions_membersubscriptionout_status\}

Current status of the member subscription.

###### type \{#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout_subscriptions_membersubscriptionout_type\}

###### user \{#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout_subscriptions_membersubscriptionout_user\}

User ID associated with the subscription.

###### uuid \{#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout_uuid\}

Organization member ID.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### workspaces \{#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout_workspaces\}

Deprecated: limited to the first 100 Workspaces the member belongs to, ordered by name. Use GET /users/\{user_id\}/workspaces instead.

##### AdminMemberWorkspaceInfo \{#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout_workspaces_adminmemberworkspaceinfo\}

###### is_default \{#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout_workspaces_adminmemberworkspaceinfo_is_default\}

Whether this is the default Workspace for the Organization.

###### name \{#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout_workspaces_adminmemberworkspaceinfo_name\}

Workspace name.

_Example:_

```
Product Team
```

###### raw_role \{#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout_workspaces_adminmemberworkspaceinfo_raw_role\}

###### raw_roles \{#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout_workspaces_adminmemberworkspaceinfo_raw_roles\}

Workspace roles assigned to the member.

###### role \{#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout_workspaces_adminmemberworkspaceinfo_role\}

Deprecated name of the first role of 'raw_roles'. Use 'raw_roles' instead.

###### uuid \{#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout_workspaces_adminmemberworkspaceinfo_uuid\}

Workspace ID.

###### workspaces_total \{#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout_workspaces_total\}

Total number of Workspaces the member belongs to, including those not returned in 'workspaces'.

_Example:_

```
3
```

###### next_cursor \{#operation-users_api_admin_users_get_users_responses_200_application-json_next_cursor\}

Opaque token to pass as `cursor` to get the next page. `null` when there are no more members and invitations. Members and invitations are each ordered by a stable, unique key, so following the cursor returns each membership and each invitation at most once even if the organization changes between requests. Rows removed before the walk reaches them are not returned, and a member removed and added back during the walk can appear again under the same `uuid`: key on `uuid` and ignore repeats.

_Example:_

```
eyJtIjo0MiwiaSI6bnVsbH0
```

###### page \{#operation-users_api_admin_users_get_users_responses_200_application-json_page\}

Page number returned. `null` when paginating with a cursor.

###### page_size \{#operation-users_api_admin_users_get_users_responses_200_application-json_page_size\}

Maximum number of results per page.

###### total \{#operation-users_api_admin_users_get_users_responses_200_application-json_total\}

Total number of Organization members that match the request. Pending invitations are not counted. `null` when paginating with a cursor.

### <b>POST</b> /v1/admin/users \{#operation-users_api_admin_users_create_users\}

_Create Users_

Create Organization members.

cURL

```curl
curl https://api.mistral.ai/v1/admin/users \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '[
  {
    "email": "alice.martin@example.com",
    "first_name": "Alice",
    "last_name": "Martin"
  }
]'
```

#### Security \{#operation-users_api_admin_users_create_users_security\}

###### AdminApiKey \{#operation-users_api_admin_users_create_users_security_adminapikey\}

#### Request Example \{#operation-users_api_admin_users_create_users_request-examples\}

```json
[
  {
    "email": "alice.martin@example.com",
    "first_name": "Alice",
    "last_name": "Martin"
  }
]
```

#### Request Body \{#operation-users_api_admin_users_create_users_request\}

<FrontMatterDisplayType
/>

##### OrganizationMemberCreate \{#operation-users_api_admin_users_create_users_request_organizationmembercreate\}

###### email \{#operation-users_api_admin_users_create_users_request_organizationmembercreate_email\}

Email address of the user to create.

_Example:_

```
alice.martin@example.com
```

###### first_name \{#operation-users_api_admin_users_create_users_request_organizationmembercreate_first_name\}

First name of the user to create.

_Example:_

```
Alice
```

###### last_name \{#operation-users_api_admin_users_create_users_request_organizationmembercreate_last_name\}

Last name of the user to create.

_Example:_

```
Martin
```

###### role \{#operation-users_api_admin_users_create_users_request_organizationmembercreate_role\}

Deprecated legacy single role value, kept for backward compatibility. Mutually exclusive with 'role_name'.

###### role_name \{#operation-users_api_admin_users_create_users_request_organizationmembercreate_role_name\}

Deprecated single role name, kept for backward compatibility. Mutually exclusive with 'role'.

###### role_names \{#operation-users_api_admin_users_create_users_request_organizationmembercreate_role_names\}

Simplified role names to assign. Mutually exclusive with 'roles'.

###### roles \{#operation-users_api_admin_users_create_users_request_organizationmembercreate_roles\}

Role values to assign. Mutually exclusive with 'role_names'.

###### subscription_types \{#operation-users_api_admin_users_create_users_request_organizationmembercreate_subscription_types\}

Product seats to assign to the user.

#### Responses Examples \{#operation-users_api_admin_users_create_users_responses-examples\}

200

```json
{
  "email_to_user_id": [
    "ipsum eiusmod"
  ],
  "invalid_emails": [
    "consequat do"
  ]
}
```

#### Responses \{#operation-users_api_admin_users_create_users_responses\}

200

OK

###### email_to_user_id \{#operation-users_api_admin_users_create_users_responses_200_application-json_email_to_user_id\}

Mapping from created user email to user identifier.

###### invalid_emails \{#operation-users_api_admin_users_create_users_responses_200_application-json_invalid_emails\}

Email addresses that could not be created.

### <b>POST</b> /v1/admin/users/single \{#operation-users_api_admin_users_create_user\}

_Create User_

Create one Organization member and return it.

cURL

```curl
curl https://api.mistral.ai/v1/admin/users/single \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "email": "alice.martin@example.com",
  "first_name": "Alice",
  "last_name": "Martin"
}'
```

#### Security \{#operation-users_api_admin_users_create_user_security\}

###### AdminApiKey \{#operation-users_api_admin_users_create_user_security_adminapikey\}

#### Request Example \{#operation-users_api_admin_users_create_user_request-examples\}

```json
{
  "email": "alice.martin@example.com",
  "first_name": "Alice",
  "last_name": "Martin"
}
```

#### Request Body \{#operation-users_api_admin_users_create_user_request\}

Body of the single-user create, which Terraform maps to unordered sets.

###### email \{#operation-users_api_admin_users_create_user_request_email\}

Email address of the user to create.

_Example:_

```
alice.martin@example.com
```

###### first_name \{#operation-users_api_admin_users_create_user_request_first_name\}

First name of the user to create.

_Example:_

```
Alice
```

###### last_name \{#operation-users_api_admin_users_create_user_request_last_name\}

Last name of the user to create.

_Example:_

```
Martin
```

###### role \{#operation-users_api_admin_users_create_user_request_role\}

Deprecated legacy single role value, kept for backward compatibility. Mutually exclusive with 'role_name'.

###### role_name \{#operation-users_api_admin_users_create_user_request_role_name\}

Deprecated single role name, kept for backward compatibility. Mutually exclusive with 'role'.

###### role_names \{#operation-users_api_admin_users_create_user_request_role_names\}

Simplified role names to assign. Mutually exclusive with 'roles'.

###### roles \{#operation-users_api_admin_users_create_user_request_roles\}

Role values to assign. Mutually exclusive with 'role_names'.

###### subscription_types \{#operation-users_api_admin_users_create_user_request_subscription_types\}

Product seats to assign to the user.

#### Responses Examples \{#operation-users_api_admin_users_create_user_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "email": null,
  "first_name": null,
  "last_name": null,
  "name": null,
  "oid_id": null,
  "raw_role": "0d48f530-095c-43fe-8aea-6673bcacabe6",
  "raw_roles": [
    "0d48f530-095c-43fe-8aea-6673bcacabe6"
  ],
  "role": "ipsum eiusmod",
  "role_names": [
    "consequat do"
  ],
  "roles": [
    "reprehenderit ut dolore"
  ],
  "uuid": "occaecat dolor sit"
}
```

#### Responses \{#operation-users_api_admin_users_create_user_responses\}

200

OK

###### created_at \{#operation-users_api_admin_users_create_user_responses_200_application-json_created_at\}

Date the member was added to the Organization.

###### email \{#operation-users_api_admin_users_create_user_responses_200_application-json_email\}

Email address of the Organization member.

_Example:_

```
alice.martin@example.com
```

###### first_name \{#operation-users_api_admin_users_create_user_responses_200_application-json_first_name\}

User first name.

_Example:_

```
Alice
```

###### is_sso_outsider \{#operation-users_api_admin_users_create_user_responses_200_application-json_is_sso_outsider\}

Whether the member is outside the SSO domain.

###### last_login_at \{#operation-users_api_admin_users_create_user_responses_200_application-json_last_login_at\}

Last time the member signed in to the Organization, accurate to about 30 minutes. Null if they never signed in.

_Example:_

```
2026-11-04T09:12:00Z
```

###### last_name \{#operation-users_api_admin_users_create_user_responses_200_application-json_last_name\}

User last name.

_Example:_

```
Martin
```

###### name \{#operation-users_api_admin_users_create_user_responses_200_application-json_name\}

Name of the Organization member.

_Example:_

```
Alice Martin
```

###### oid_id \{#operation-users_api_admin_users_create_user_responses_200_application-json_oid_id\}

Identity provider ID for the member.

###### raw_role \{#operation-users_api_admin_users_create_user_responses_200_application-json_raw_role\}

###### raw_roles \{#operation-users_api_admin_users_create_user_responses_200_application-json_raw_roles\}

Organization roles assigned to the member.

###### role \{#operation-users_api_admin_users_create_user_responses_200_application-json_role\}

Deprecated name of the first role of 'raw_roles'. Use 'raw_roles' instead.

###### role_names \{#operation-users_api_admin_users_create_user_responses_200_application-json_role_names\}

Names of the Organization roles assigned to the member, in the form 'role_names' accepts.

###### roles \{#operation-users_api_admin_users_create_user_responses_200_application-json_roles\}

Names of the Organization roles assigned to the member.

###### status \{#operation-users_api_admin_users_create_user_responses_200_application-json_status\}

Account status of the member. Deactivated and blocked members cannot access the Organization.

_Example:_

```
active
```

_Default Value:_ `"active"`

###### subscription_types \{#operation-users_api_admin_users_create_user_responses_200_application-json_subscription_types\}

Product seats assigned to the member.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### subscriptions \{#operation-users_api_admin_users_create_user_responses_200_application-json_subscriptions\}

Subscriptions assigned to the member.

##### MemberSubscriptionOUT \{#operation-users_api_admin_users_create_user_responses_200_application-json_subscriptions_membersubscriptionout\}

###### member_has_access \{#operation-users_api_admin_users_create_user_responses_200_application-json_subscriptions_membersubscriptionout_member_has_access\}

Whether the member currently has access to the plan.

###### plan \{#operation-users_api_admin_users_create_user_responses_200_application-json_subscriptions_membersubscriptionout_plan\}

Plan assigned to the member.

###### self_service \{#operation-users_api_admin_users_create_user_responses_200_application-json_subscriptions_membersubscriptionout_self_service\}

Whether the subscription was created through self-service.

###### status \{#operation-users_api_admin_users_create_user_responses_200_application-json_subscriptions_membersubscriptionout_status\}

Current status of the member subscription.

###### type \{#operation-users_api_admin_users_create_user_responses_200_application-json_subscriptions_membersubscriptionout_type\}

###### user \{#operation-users_api_admin_users_create_user_responses_200_application-json_subscriptions_membersubscriptionout_user\}

User ID associated with the subscription.

###### uuid \{#operation-users_api_admin_users_create_user_responses_200_application-json_uuid\}

Organization member ID.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### workspaces \{#operation-users_api_admin_users_create_user_responses_200_application-json_workspaces\}

Deprecated: limited to the first 100 Workspaces the member belongs to, ordered by name. Use GET /users/\{user_id\}/workspaces instead.

##### AdminMemberWorkspaceInfo \{#operation-users_api_admin_users_create_user_responses_200_application-json_workspaces_adminmemberworkspaceinfo\}

###### is_default \{#operation-users_api_admin_users_create_user_responses_200_application-json_workspaces_adminmemberworkspaceinfo_is_default\}

Whether this is the default Workspace for the Organization.

###### name \{#operation-users_api_admin_users_create_user_responses_200_application-json_workspaces_adminmemberworkspaceinfo_name\}

Workspace name.

_Example:_

```
Product Team
```

###### raw_role \{#operation-users_api_admin_users_create_user_responses_200_application-json_workspaces_adminmemberworkspaceinfo_raw_role\}

###### raw_roles \{#operation-users_api_admin_users_create_user_responses_200_application-json_workspaces_adminmemberworkspaceinfo_raw_roles\}

Workspace roles assigned to the member.

###### role \{#operation-users_api_admin_users_create_user_responses_200_application-json_workspaces_adminmemberworkspaceinfo_role\}

Deprecated name of the first role of 'raw_roles'. Use 'raw_roles' instead.

###### uuid \{#operation-users_api_admin_users_create_user_responses_200_application-json_workspaces_adminmemberworkspaceinfo_uuid\}

Workspace ID.

###### workspaces_total \{#operation-users_api_admin_users_create_user_responses_200_application-json_workspaces_total\}

Total number of Workspaces the member belongs to, including those not returned in 'workspaces'.

_Example:_

```
3
```

### <b>GET</b> /v1/admin/users-invite \{#operation-users_api_admin_users_get_invite\}

_List Invites_

List pending Organization invitations.

cURL

```curl
curl https://api.mistral.ai/v1/admin/users-invite \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-users_api_admin_users_get_invite_security\}

###### AdminApiKey \{#operation-users_api_admin_users_get_invite_security_adminapikey\}

#### Responses Examples \{#operation-users_api_admin_users_get_invite_responses-examples\}

200

```json
[
  {
    "email": null,
    "invite_uuid": "ipsum eiusmod",
    "role": "0d48f530-095c-43fe-8aea-6673bcacabe6",
    "roles": [
      "0d48f530-095c-43fe-8aea-6673bcacabe6"
    ]
  }
]
```

#### Responses \{#operation-users_api_admin_users_get_invite_responses\}

200

<FrontMatterDisplayType
/>

OK

##### OrganizationUserInviteOUT \{#operation-users_api_admin_users_get_invite_responses_200_application-json_organizationuserinviteout\}

###### email \{#operation-users_api_admin_users_get_invite_responses_200_application-json_organizationuserinviteout_email\}

Email address invited to the Organization.

_Example:_

```
alice.martin@example.com
```

###### invite_uuid \{#operation-users_api_admin_users_get_invite_responses_200_application-json_organizationuserinviteout_invite_uuid\}

Organization invitation ID.

###### role \{#operation-users_api_admin_users_get_invite_responses_200_application-json_organizationuserinviteout_role\}

###### roles \{#operation-users_api_admin_users_get_invite_responses_200_application-json_organizationuserinviteout_roles\}

Organization roles assigned to the member.

### <b>POST</b> /v1/admin/users-invite \{#operation-users_api_admin_users_invite_users\}

_Invite Users_

Invite users to the Organization.

cURL

```curl
curl https://api.mistral.ai/v1/admin/users-invite \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "email": "alice.martin@example.com, bob.smith@example.com"
}'
```

#### Security \{#operation-users_api_admin_users_invite_users_security\}

###### AdminApiKey \{#operation-users_api_admin_users_invite_users_security_adminapikey\}

#### Request Example \{#operation-users_api_admin_users_invite_users_request-examples\}

```json
{
  "email": "alice.martin@example.com, bob.smith@example.com"
}
```

#### Request Body \{#operation-users_api_admin_users_invite_users_request\}

###### email \{#operation-users_api_admin_users_invite_users_request_email\}

Email address, comma-separated emails, or newline-separated emails to invite.

_Example:_

```
alice.martin@example.com, bob.smith@example.com
```

###### email_language \{#operation-users_api_admin_users_invite_users_request_email_language\}

Language used for invitation emails.

###### role \{#operation-users_api_admin_users_invite_users_request_role\}

Deprecated legacy single role value, kept for backward compatibility. Mutually exclusive with 'role_name'.

###### role_name \{#operation-users_api_admin_users_invite_users_request_role_name\}

Deprecated single role name, kept for backward compatibility. Mutually exclusive with 'role'.

###### role_names \{#operation-users_api_admin_users_invite_users_request_role_names\}

Simplified role names to assign. Mutually exclusive with 'roles'.

###### roles \{#operation-users_api_admin_users_invite_users_request_roles\}

Role values to assign. Mutually exclusive with 'role_names'.

###### subscription_seat_automatic_granting \{#operation-users_api_admin_users_invite_users_request_subscription_seat_automatic_granting\}

Whether to grant subscription seats automatically.

_Default Value:_ `false`

###### subscription_type \{#operation-users_api_admin_users_invite_users_request_subscription_type\}

Deprecated single product seat to assign.

###### subscription_types \{#operation-users_api_admin_users_invite_users_request_subscription_types\}

Product seats to assign to the user.

###### workspace_uuids \{#operation-users_api_admin_users_invite_users_request_workspace_uuids\}

Workspace IDs the invited users should join.

#### Responses Examples \{#operation-users_api_admin_users_invite_users_responses-examples\}

200

```json
{
  "already_members": [
    "ipsum eiusmod"
  ],
  "invalid_emails": [
    "consequat do"
  ]
}
```

#### Responses \{#operation-users_api_admin_users_invite_users_responses\}

200

OK

###### already_members \{#operation-users_api_admin_users_invite_users_responses_200_application-json_already_members\}

Email addresses that already belong to the Organization.

###### invalid_emails \{#operation-users_api_admin_users_invite_users_responses_200_application-json_invalid_emails\}

Email addresses that could not be invited.

###### invited_members_count \{#operation-users_api_admin_users_invite_users_responses_200_application-json_invited_members_count\}

Number of invitations successfully created.

### <b>DELETE</b> /v1/admin/users-invite/\{invite\_uuid\} \{#operation-users_api_admin_users_delete_invite\}

_Delete Invite_

Delete a pending Organization invitation.

cURL

```curl
curl https://api.mistral.ai/v1/admin/users-invite/{invite_uuid} \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Security \{#operation-users_api_admin_users_delete_invite_security\}

###### AdminApiKey \{#operation-users_api_admin_users_delete_invite_security_adminapikey\}

#### Parameters \{#operation-users_api_admin_users_delete_invite_parameters\}

###### invite_uuid \{#operation-users_api_admin_users_delete_invite_parameters_invite_uuid\}

Organization invitation ID.

#### Responses Examples \{#operation-users_api_admin_users_delete_invite_responses-examples\}

200

```json
{
  "message": "User invite deleted successfully"
}
```

#### Responses \{#operation-users_api_admin_users_delete_invite_responses\}

200

OK

###### message \{#operation-users_api_admin_users_delete_invite_responses_200_application-json_message\}

Deletion result message.

_Example:_

```
User invite deleted successfully
```

### <b>GET</b> /v1/admin/users/\{user\_id\} \{#operation-users_api_admin_users_get_user\}

_Get User_

Get details for an Organization member, including deactivated and blocked members.

cURL

```curl
curl https://api.mistral.ai/v1/admin/users/{user_id} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-users_api_admin_users_get_user_security\}

###### AdminApiKey \{#operation-users_api_admin_users_get_user_security_adminapikey\}

#### Parameters \{#operation-users_api_admin_users_get_user_parameters\}

###### user_id \{#operation-users_api_admin_users_get_user_parameters_user_id\}

User ID.

#### Responses Examples \{#operation-users_api_admin_users_get_user_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "email": null,
  "first_name": null,
  "last_name": null,
  "name": null,
  "oid_id": null,
  "raw_role": "0d48f530-095c-43fe-8aea-6673bcacabe6",
  "raw_roles": [
    "0d48f530-095c-43fe-8aea-6673bcacabe6"
  ],
  "role": "ipsum eiusmod",
  "role_names": [
    "consequat do"
  ],
  "roles": [
    "reprehenderit ut dolore"
  ],
  "uuid": "occaecat dolor sit"
}
```

#### Responses \{#operation-users_api_admin_users_get_user_responses\}

200

OK

###### created_at \{#operation-users_api_admin_users_get_user_responses_200_application-json_created_at\}

Date the member was added to the Organization.

###### email \{#operation-users_api_admin_users_get_user_responses_200_application-json_email\}

Email address of the Organization member.

_Example:_

```
alice.martin@example.com
```

###### first_name \{#operation-users_api_admin_users_get_user_responses_200_application-json_first_name\}

User first name.

_Example:_

```
Alice
```

###### is_sso_outsider \{#operation-users_api_admin_users_get_user_responses_200_application-json_is_sso_outsider\}

Whether the member is outside the SSO domain.

###### last_login_at \{#operation-users_api_admin_users_get_user_responses_200_application-json_last_login_at\}

Last time the member signed in to the Organization, accurate to about 30 minutes. Null if they never signed in.

_Example:_

```
2026-11-04T09:12:00Z
```

###### last_name \{#operation-users_api_admin_users_get_user_responses_200_application-json_last_name\}

User last name.

_Example:_

```
Martin
```

###### name \{#operation-users_api_admin_users_get_user_responses_200_application-json_name\}

Name of the Organization member.

_Example:_

```
Alice Martin
```

###### oid_id \{#operation-users_api_admin_users_get_user_responses_200_application-json_oid_id\}

Identity provider ID for the member.

###### raw_role \{#operation-users_api_admin_users_get_user_responses_200_application-json_raw_role\}

###### raw_roles \{#operation-users_api_admin_users_get_user_responses_200_application-json_raw_roles\}

Organization roles assigned to the member.

###### role \{#operation-users_api_admin_users_get_user_responses_200_application-json_role\}

Deprecated name of the first role of 'raw_roles'. Use 'raw_roles' instead.

###### role_names \{#operation-users_api_admin_users_get_user_responses_200_application-json_role_names\}

Names of the Organization roles assigned to the member, in the form 'role_names' accepts.

###### roles \{#operation-users_api_admin_users_get_user_responses_200_application-json_roles\}

Names of the Organization roles assigned to the member.

###### status \{#operation-users_api_admin_users_get_user_responses_200_application-json_status\}

Account status of the member. Deactivated and blocked members cannot access the Organization.

_Example:_

```
active
```

_Default Value:_ `"active"`

###### subscription_types \{#operation-users_api_admin_users_get_user_responses_200_application-json_subscription_types\}

Product seats assigned to the member.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### subscriptions \{#operation-users_api_admin_users_get_user_responses_200_application-json_subscriptions\}

Subscriptions assigned to the member.

##### MemberSubscriptionOUT \{#operation-users_api_admin_users_get_user_responses_200_application-json_subscriptions_membersubscriptionout\}

###### member_has_access \{#operation-users_api_admin_users_get_user_responses_200_application-json_subscriptions_membersubscriptionout_member_has_access\}

Whether the member currently has access to the plan.

###### plan \{#operation-users_api_admin_users_get_user_responses_200_application-json_subscriptions_membersubscriptionout_plan\}

Plan assigned to the member.

###### self_service \{#operation-users_api_admin_users_get_user_responses_200_application-json_subscriptions_membersubscriptionout_self_service\}

Whether the subscription was created through self-service.

###### status \{#operation-users_api_admin_users_get_user_responses_200_application-json_subscriptions_membersubscriptionout_status\}

Current status of the member subscription.

###### type \{#operation-users_api_admin_users_get_user_responses_200_application-json_subscriptions_membersubscriptionout_type\}

###### user \{#operation-users_api_admin_users_get_user_responses_200_application-json_subscriptions_membersubscriptionout_user\}

User ID associated with the subscription.

###### uuid \{#operation-users_api_admin_users_get_user_responses_200_application-json_uuid\}

Organization member ID.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### workspaces \{#operation-users_api_admin_users_get_user_responses_200_application-json_workspaces\}

Deprecated: limited to the first 100 Workspaces the member belongs to, ordered by name. Use GET /users/\{user_id\}/workspaces instead.

##### AdminMemberWorkspaceInfo \{#operation-users_api_admin_users_get_user_responses_200_application-json_workspaces_adminmemberworkspaceinfo\}

###### is_default \{#operation-users_api_admin_users_get_user_responses_200_application-json_workspaces_adminmemberworkspaceinfo_is_default\}

Whether this is the default Workspace for the Organization.

###### name \{#operation-users_api_admin_users_get_user_responses_200_application-json_workspaces_adminmemberworkspaceinfo_name\}

Workspace name.

_Example:_

```
Product Team
```

###### raw_role \{#operation-users_api_admin_users_get_user_responses_200_application-json_workspaces_adminmemberworkspaceinfo_raw_role\}

###### raw_roles \{#operation-users_api_admin_users_get_user_responses_200_application-json_workspaces_adminmemberworkspaceinfo_raw_roles\}

Workspace roles assigned to the member.

###### role \{#operation-users_api_admin_users_get_user_responses_200_application-json_workspaces_adminmemberworkspaceinfo_role\}

Deprecated name of the first role of 'raw_roles'. Use 'raw_roles' instead.

###### uuid \{#operation-users_api_admin_users_get_user_responses_200_application-json_workspaces_adminmemberworkspaceinfo_uuid\}

Workspace ID.

###### workspaces_total \{#operation-users_api_admin_users_get_user_responses_200_application-json_workspaces_total\}

Total number of Workspaces the member belongs to, including those not returned in 'workspaces'.

_Example:_

```
3
```

### <b>DELETE</b> /v1/admin/users/\{user\_id\} \{#operation-users_api_admin_users_delete_user\}

_Delete User_

Remove a member from the Organization, whatever their account status.

Members whose email is on one of the Organization's verified domains cannot be removed: deactivate them instead.

cURL

```curl
curl https://api.mistral.ai/v1/admin/users/{user_id} \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Security \{#operation-users_api_admin_users_delete_user_security\}

###### AdminApiKey \{#operation-users_api_admin_users_delete_user_security_adminapikey\}

#### Parameters \{#operation-users_api_admin_users_delete_user_parameters\}

###### user_id \{#operation-users_api_admin_users_delete_user_parameters_user_id\}

User ID.

#### Responses Examples \{#operation-users_api_admin_users_delete_user_responses-examples\}

200

```json
{
  "message": "Organization member deleted successfully"
}
```

#### Responses \{#operation-users_api_admin_users_delete_user_responses\}

200

OK

###### message \{#operation-users_api_admin_users_delete_user_responses_200_application-json_message\}

Deletion result message.

_Example:_

```
Organization member deleted successfully
```

### <b>PATCH</b> /v1/admin/users/\{user\_id\} \{#operation-users_api_admin_users_update_user\}

_Update User_

Update an Organization member's roles and product seats.

cURL

```curl
curl https://api.mistral.ai/v1/admin/users/{user_id} \
 -X PATCH \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Security \{#operation-users_api_admin_users_update_user_security\}

###### AdminApiKey \{#operation-users_api_admin_users_update_user_security_adminapikey\}

#### Parameters \{#operation-users_api_admin_users_update_user_parameters\}

###### user_id \{#operation-users_api_admin_users_update_user_parameters_user_id\}

User ID.

#### Request Example \{#operation-users_api_admin_users_update_user_request-examples\}

```json
{}
```

#### Request Body \{#operation-users_api_admin_users_update_user_request\}

###### role \{#operation-users_api_admin_users_update_user_request_role\}

Deprecated legacy single role value, kept for backward compatibility. Mutually exclusive with 'role_name'.

###### role_name \{#operation-users_api_admin_users_update_user_request_role_name\}

Deprecated single role name, kept for backward compatibility. Mutually exclusive with 'role'.

###### role_names \{#operation-users_api_admin_users_update_user_request_role_names\}

Simplified role names to assign. Mutually exclusive with 'roles'.

###### roles \{#operation-users_api_admin_users_update_user_request_roles\}

Role values to assign. Mutually exclusive with 'role_names'.

###### subscription_types \{#operation-users_api_admin_users_update_user_request_subscription_types\}

Product seats to assign to the member.

#### Responses Examples \{#operation-users_api_admin_users_update_user_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "email": null,
  "name": null,
  "oid_id": null,
  "raw_role": "0d48f530-095c-43fe-8aea-6673bcacabe6",
  "raw_roles": [
    "0d48f530-095c-43fe-8aea-6673bcacabe6"
  ],
  "role": "ipsum eiusmod",
  "role_names": [
    "consequat do"
  ],
  "roles": [
    "reprehenderit ut dolore"
  ],
  "uuid": "occaecat dolor sit"
}
```

#### Responses \{#operation-users_api_admin_users_update_user_responses\}

200

OK

###### created_at \{#operation-users_api_admin_users_update_user_responses_200_application-json_created_at\}

Date the member was added to the Organization.

###### email \{#operation-users_api_admin_users_update_user_responses_200_application-json_email\}

Email address of the Organization member.

_Example:_

```
alice.martin@example.com
```

###### is_sso_outsider \{#operation-users_api_admin_users_update_user_responses_200_application-json_is_sso_outsider\}

Whether the member is outside the SSO domain.

###### last_login_at \{#operation-users_api_admin_users_update_user_responses_200_application-json_last_login_at\}

Last time the member signed in to the Organization, accurate to about 30 minutes. Null if they never signed in.

_Example:_

```
2026-11-04T09:12:00Z
```

###### name \{#operation-users_api_admin_users_update_user_responses_200_application-json_name\}

Name of the Organization member.

_Example:_

```
Alice Martin
```

###### oid_id \{#operation-users_api_admin_users_update_user_responses_200_application-json_oid_id\}

Identity provider ID for the member.

###### raw_role \{#operation-users_api_admin_users_update_user_responses_200_application-json_raw_role\}

###### raw_roles \{#operation-users_api_admin_users_update_user_responses_200_application-json_raw_roles\}

Organization roles assigned to the member.

###### role \{#operation-users_api_admin_users_update_user_responses_200_application-json_role\}

Deprecated name of the first role of 'raw_roles'. Use 'raw_roles' instead.

###### role_names \{#operation-users_api_admin_users_update_user_responses_200_application-json_role_names\}

Names of the Organization roles assigned to the member, in the form 'role_names' accepts.

###### roles \{#operation-users_api_admin_users_update_user_responses_200_application-json_roles\}

Names of the Organization roles assigned to the member.

###### status \{#operation-users_api_admin_users_update_user_responses_200_application-json_status\}

Account status of the member. Deactivated and blocked members cannot access the Organization.

_Example:_

```
active
```

_Default Value:_ `"active"`

###### subscription_types \{#operation-users_api_admin_users_update_user_responses_200_application-json_subscription_types\}

Product seats assigned to the member.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### subscriptions \{#operation-users_api_admin_users_update_user_responses_200_application-json_subscriptions\}

Subscriptions assigned to the member.

##### MemberSubscriptionOUT \{#operation-users_api_admin_users_update_user_responses_200_application-json_subscriptions_membersubscriptionout\}

###### member_has_access \{#operation-users_api_admin_users_update_user_responses_200_application-json_subscriptions_membersubscriptionout_member_has_access\}

Whether the member currently has access to the plan.

###### plan \{#operation-users_api_admin_users_update_user_responses_200_application-json_subscriptions_membersubscriptionout_plan\}

Plan assigned to the member.

###### self_service \{#operation-users_api_admin_users_update_user_responses_200_application-json_subscriptions_membersubscriptionout_self_service\}

Whether the subscription was created through self-service.

###### status \{#operation-users_api_admin_users_update_user_responses_200_application-json_subscriptions_membersubscriptionout_status\}

Current status of the member subscription.

###### type \{#operation-users_api_admin_users_update_user_responses_200_application-json_subscriptions_membersubscriptionout_type\}

###### user \{#operation-users_api_admin_users_update_user_responses_200_application-json_subscriptions_membersubscriptionout_user\}

User ID associated with the subscription.

###### uuid \{#operation-users_api_admin_users_update_user_responses_200_application-json_uuid\}

Organization member ID.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### workspaces \{#operation-users_api_admin_users_update_user_responses_200_application-json_workspaces\}

Deprecated: limited to the first 100 Workspaces the member belongs to, ordered by name. Use GET /users/\{user_id\}/workspaces instead.

##### AdminMemberWorkspaceInfo \{#operation-users_api_admin_users_update_user_responses_200_application-json_workspaces_adminmemberworkspaceinfo\}

###### is_default \{#operation-users_api_admin_users_update_user_responses_200_application-json_workspaces_adminmemberworkspaceinfo_is_default\}

Whether this is the default Workspace for the Organization.

###### name \{#operation-users_api_admin_users_update_user_responses_200_application-json_workspaces_adminmemberworkspaceinfo_name\}

Workspace name.

_Example:_

```
Product Team
```

###### raw_role \{#operation-users_api_admin_users_update_user_responses_200_application-json_workspaces_adminmemberworkspaceinfo_raw_role\}

###### raw_roles \{#operation-users_api_admin_users_update_user_responses_200_application-json_workspaces_adminmemberworkspaceinfo_raw_roles\}

Workspace roles assigned to the member.

###### role \{#operation-users_api_admin_users_update_user_responses_200_application-json_workspaces_adminmemberworkspaceinfo_role\}

Deprecated name of the first role of 'raw_roles'. Use 'raw_roles' instead.

###### uuid \{#operation-users_api_admin_users_update_user_responses_200_application-json_workspaces_adminmemberworkspaceinfo_uuid\}

Workspace ID.

###### workspaces_total \{#operation-users_api_admin_users_update_user_responses_200_application-json_workspaces_total\}

Total number of Workspaces the member belongs to, including those not returned in 'workspaces'.

_Example:_

```
3
```

### <b>POST</b> /v1/admin/users/\{user\_id\}/deactivate \{#operation-users_api_admin_users_deactivate_user\}

_Deactivate User_

Deactivate a user whose email address is on one of the Organization's verified domains: end their sessions,
delete their API keys and release their seats. Their memberships, groups and roles are kept, so that
`POST /users/\{user_id\}/reactivate` can give their access back.

cURL

```curl
curl https://api.mistral.ai/v1/admin/users/{user_id}/deactivate \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Security \{#operation-users_api_admin_users_deactivate_user_security\}

###### AdminApiKey \{#operation-users_api_admin_users_deactivate_user_security_adminapikey\}

#### Parameters \{#operation-users_api_admin_users_deactivate_user_parameters\}

###### user_id \{#operation-users_api_admin_users_deactivate_user_parameters_user_id\}

User ID.

#### Responses Examples \{#operation-users_api_admin_users_deactivate_user_responses-examples\}

200

```json
{
  "message": "User deactivated successfully"
}
```

#### Responses \{#operation-users_api_admin_users_deactivate_user_responses\}

200

OK

###### message \{#operation-users_api_admin_users_deactivate_user_responses_200_application-json_message\}

Deactivation result message.

_Example:_

```
User deactivated successfully
```

### <b>POST</b> /v1/admin/users/\{user\_id\}/reactivate \{#operation-users_api_admin_users_reactivate_user\}

_Reactivate User_

Reactivate a deactivated user whose email address is on one of the Organization's verified domains: give
them their access back, with their seats when free ones remain.

cURL

```curl
curl https://api.mistral.ai/v1/admin/users/{user_id}/reactivate \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Security \{#operation-users_api_admin_users_reactivate_user_security\}

###### AdminApiKey \{#operation-users_api_admin_users_reactivate_user_security_adminapikey\}

#### Parameters \{#operation-users_api_admin_users_reactivate_user_parameters\}

###### user_id \{#operation-users_api_admin_users_reactivate_user_parameters_user_id\}

User ID.

#### Responses Examples \{#operation-users_api_admin_users_reactivate_user_responses-examples\}

200

```json
{
  "message": "User reactivated successfully"
}
```

#### Responses \{#operation-users_api_admin_users_reactivate_user_responses\}

200

OK

###### message \{#operation-users_api_admin_users_reactivate_user_responses_200_application-json_message\}

Reactivation result message.

_Example:_

```
User reactivated successfully
```

### <b>GET</b> /v1/admin/users/\{user\_id\}/workspaces \{#operation-users_api_admin_users_get_user_workspaces\}

_Get User Workspaces_

List the Workspaces an Organization member belongs to, with their roles.

cURL

```curl
curl https://api.mistral.ai/v1/admin/users/{user_id}/workspaces \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-users_api_admin_users_get_user_workspaces_security\}

###### AdminApiKey \{#operation-users_api_admin_users_get_user_workspaces_security_adminapikey\}

#### Parameters \{#operation-users_api_admin_users_get_user_workspaces_parameters\}

###### user_id \{#operation-users_api_admin_users_get_user_workspaces_parameters_user_id\}

User ID.

###### page \{#operation-users_api_admin_users_get_user_workspaces_parameters_page\}

Page number to return.

###### page_size \{#operation-users_api_admin_users_get_user_workspaces_parameters_page_size\}

Maximum number of results per page.

#### Responses Examples \{#operation-users_api_admin_users_get_user_workspaces_responses-examples\}

200

```json
{
  "items": null,
  "page": "1",
  "page_size": "25",
  "total": "3"
}
```

#### Responses \{#operation-users_api_admin_users_get_user_workspaces_responses\}

200

OK

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### items \{#operation-users_api_admin_users_get_user_workspaces_responses_200_application-json_items\}

Deprecated: limited to the first 100 Workspaces the member belongs to, ordered by name. Use GET /users/\{user_id\}/workspaces instead.

##### AdminMemberWorkspaceInfo \{#operation-users_api_admin_users_get_user_workspaces_responses_200_application-json_items_adminmemberworkspaceinfo\}

###### is_default \{#operation-users_api_admin_users_get_user_workspaces_responses_200_application-json_items_adminmemberworkspaceinfo_is_default\}

Whether this is the default Workspace for the Organization.

###### name \{#operation-users_api_admin_users_get_user_workspaces_responses_200_application-json_items_adminmemberworkspaceinfo_name\}

Workspace name.

_Example:_

```
Product Team
```

###### raw_role \{#operation-users_api_admin_users_get_user_workspaces_responses_200_application-json_items_adminmemberworkspaceinfo_raw_role\}

###### raw_roles \{#operation-users_api_admin_users_get_user_workspaces_responses_200_application-json_items_adminmemberworkspaceinfo_raw_roles\}

Workspace roles assigned to the member.

###### role \{#operation-users_api_admin_users_get_user_workspaces_responses_200_application-json_items_adminmemberworkspaceinfo_role\}

Deprecated name of the first role of 'raw_roles'. Use 'raw_roles' instead.

###### uuid \{#operation-users_api_admin_users_get_user_workspaces_responses_200_application-json_items_adminmemberworkspaceinfo_uuid\}

Workspace ID.

###### page \{#operation-users_api_admin_users_get_user_workspaces_responses_200_application-json_page\}

Page number returned.

_Example:_

```
1
```

###### page_size \{#operation-users_api_admin_users_get_user_workspaces_responses_200_application-json_page_size\}

Maximum number of results per page.

_Example:_

```
25
```

###### total \{#operation-users_api_admin_users_get_user_workspaces_responses_200_application-json_total\}

Total number of Workspaces the member belongs to.

_Example:_

```
3
```

### <b>GET</b> /v1/admin/roles \{#operation-users_api_admin_roles_get_roles\}

_Get Roles_

List Organization and Workspace roles.

cURL

```curl
curl https://api.mistral.ai/v1/admin/roles \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-users_api_admin_roles_get_roles_security\}

###### AdminApiKey \{#operation-users_api_admin_roles_get_roles_security_adminapikey\}

#### Responses Examples \{#operation-users_api_admin_roles_get_roles_responses-examples\}

200

```json
{
  "workspace_roles": [
    {
      "name": "user",
      "uuid": "48436751-ee56-44bd-8a2d-712233977821",
      "description": "Basic access to Le Chat",
      "is_custom_role": false
    },
    {
      "name": "dev",
      "uuid": "578584f1-4319-4c88-9948-38a5184483b6",
      "description": "Basic access to AI Studio",
      "is_custom_role": false
    },
    {
      "name": "mistral_code_user",
      "uuid": "252a0825-40b9-4b98-be80-7658956f13e9",
      "description": "Basic access to Mistral Vibe Code",
      "is_custom_role": false
    },
    {
      "name": "cloud_user",
      "uuid": "17aa61c5-1c61-477e-a40a-e52c8ccd74b9",
      "description": "Basic access to Mistral Cloud",
      "is_custom_role": false
    },
    {
      "name": "workspace_contributor",
      "uuid": "b23cd6e0-91cd-4a8a-9869-b30366bf3966",
      "description": "Basic access to Le Chat & AI Studio & ability to share primitives to workspaces",
      "is_custom_role": false
    },
    {
      "name": "workspace_admin",
      "uuid": "731eb2be-a74f-4070-b797-35bf7009e553",
      "description": "Basic access to Le Chat & AI Studio & ability to share primitives to workspaces & admin right on the workspace",
      "is_custom_role": false
    }
  ],
  "organization_roles": [
    {
      "name": "member",
      "uuid": "0d48f530-095c-43fe-8aea-6673bcacabe6",
      "description": "No permissions",
      "is_custom_role": false
    },
    {
      "name": "billing_manager",
      "uuid": "c955f4e1-9477-43f0-8349-6fbc629fccc9",
      "description": "Access to all billing features",
      "is_custom_role": false
    },
    {
      "name": "organization_admin",
      "uuid": "7bde5959-d676-47d2-b779-35b64323d278",
      "description": "Full admin rights on the org",
      "is_custom_role": false
    }
  ]
}
```

#### Responses \{#operation-users_api_admin_roles_get_roles_responses\}

200

OK

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### organization_roles \{#operation-users_api_admin_roles_get_roles_responses_200_application-json_organization_roles\}

Workspace roles available to the Organization.

##### RoleOut \{#operation-users_api_admin_roles_get_roles_responses_200_application-json_organization_roles_roleout\}

###### description \{#operation-users_api_admin_roles_get_roles_responses_200_application-json_organization_roles_roleout_description\}

Short description of the role.

_Example:_

```
Can manage workspace members and settings
```

###### is_custom_role \{#operation-users_api_admin_roles_get_roles_responses_200_application-json_organization_roles_roleout_is_custom_role\}

Whether this role is custom-defined.

###### name \{#operation-users_api_admin_roles_get_roles_responses_200_application-json_organization_roles_roleout_name\}

Role name.

_Example:_

```
workspace_admin
```

###### uuid \{#operation-users_api_admin_roles_get_roles_responses_200_application-json_organization_roles_roleout_uuid\}

Role UUID.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### workspace_roles \{#operation-users_api_admin_roles_get_roles_responses_200_application-json_workspace_roles\}

Workspace roles available to the Organization.

##### RoleOut \{#operation-users_api_admin_roles_get_roles_responses_200_application-json_workspace_roles_roleout\}

###### description \{#operation-users_api_admin_roles_get_roles_responses_200_application-json_workspace_roles_roleout_description\}

Short description of the role.

_Example:_

```
Can manage workspace members and settings
```

###### is_custom_role \{#operation-users_api_admin_roles_get_roles_responses_200_application-json_workspace_roles_roleout_is_custom_role\}

Whether this role is custom-defined.

###### name \{#operation-users_api_admin_roles_get_roles_responses_200_application-json_workspace_roles_roleout_name\}

Role name.

_Example:_

```
workspace_admin
```

###### uuid \{#operation-users_api_admin_roles_get_roles_responses_200_application-json_workspace_roles_roleout_uuid\}

Role UUID.
