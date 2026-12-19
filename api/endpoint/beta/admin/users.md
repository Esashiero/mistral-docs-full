# Beta Admin Users Endpoints

(beta) Admin API - manage users. Requires an admin API key.

### Examples

Real world code examples

_Get Users_

**GET** /v1/admin/users

---

List Organization members and pending invitations.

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

##### email

string|null

Email address to filter users and invitations.

200

OK

##### invites

\*[array](https://docs.mistral.ai/api/endpoint/beta/admin/users#operation-users_api_admin_users_get_users_responses_200_application-json_invites_organizationinviteout)
<[OrganizationInviteOUT](https://docs.mistral.ai/api/endpoint/beta/admin/users#operation-users_api_admin_users_get_users_responses_200_application-json_invites_organizationinviteout)
\>

Pending Organization invitations on this page.

##### members

\*[array](https://docs.mistral.ai/api/endpoint/beta/admin/users#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout)
<[AdminOrganizationMemberOUT](https://docs.mistral.ai/api/endpoint/beta/admin/users#operation-users_api_admin_users_get_users_responses_200_application-json_members_adminorganizationmemberout)
\>

Organization members on this page.

##### page

\*integer|null

Page number returned.

##### page\_size

\*integer|null

Maximum number of results per page.

##### total

\*integer|null

Total number of users and invitations that match the request.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/users \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/admin/users \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "invites": [\
        {\
          "created_at": "2025-12-17T10:25:07.818693Z",\
          "email": "alice.martin@example.com",\
          "expired": false,\
          "raw_role": "A",\
          "raw_roles": [\
            "A"\
          ],\
          "uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ],
      "members": [\
        {\
          "created_at": "2025-12-17T10:25:07.818693Z",\
          "email": null,\
          "name": null,\
          "oid_id": null,\
          "raw_role": "A",\
          "raw_roles": [\
            "A"\
          ],\
          "uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ],
      "page": null,
      "page_size": null,
      "total": null
    }

    {
      "invites": [\
        {\
          "created_at": "2025-12-17T10:25:07.818693Z",\
          "email": "alice.martin@example.com",\
          "expired": false,\
          "raw_role": "A",\
          "raw_roles": [\
            "A"\
          ],\
          "uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ],
      "members": [\
        {\
          "created_at": "2025-12-17T10:25:07.818693Z",\
          "email": null,\
          "name": null,\
          "oid_id": null,\
          "raw_role": "A",\
          "raw_roles": [\
            "A"\
          ],\
          "uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ],
      "page": null,
      "page_size": null,
      "total": null
    }

_Create Users_

**POST** /v1/admin/users

---

Create Organization members.

### Security

application/json

##### AdminApiKey

### Request Body

application/json

[array](https://docs.mistral.ai/api/endpoint/beta/admin/users#operation-users_api_admin_users_create_users_organizationmembercreate)
<[OrganizationMemberCreate](https://docs.mistral.ai/api/endpoint/beta/admin/users#operation-users_api_admin_users_create_users_organizationmembercreate)
\>

#### OrganizationMemberCreate

{object}

200

OK

##### email\_to\_user\_id

\*map<string\>

Mapping from created user email to user identifier.

##### invalid\_emails

\*array<string\>

Email addresses that could not be created.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/users \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '[\
      {\
        "email": "alice.martin@example.com",\
        "first_name": "Alice",\
        "last_name": "Martin"\
      }\
    ]'

    curl https://api.mistral.ai/v1/admin/users \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '[\
      {\
        "email": "alice.martin@example.com",\
        "first_name": "Alice",\
        "last_name": "Martin"\
      }\
    ]'

200

    {
      "email_to_user_id": [\
        "ipsum eiusmod"\
      ],
      "invalid_emails": [\
        "consequat do"\
      ]
    }

    {
      "email_to_user_id": [\
        "ipsum eiusmod"\
      ],
      "invalid_emails": [\
        "consequat do"\
      ]
    }

_Get Invite_

**GET** /v1/admin/users-invite

---

List pending Organization invitations.

### Security

application/json

##### AdminApiKey

200

Response Type

[array](https://docs.mistral.ai/api/endpoint/beta/admin/users#operation-users_api_admin_users_get_invite_responses_organizationuserinviteout)
<[OrganizationUserInviteOUT](https://docs.mistral.ai/api/endpoint/beta/admin/users#operation-users_api_admin_users_get_invite_responses_organizationuserinviteout)
\>

OK

#### OrganizationUserInviteOUT

{object}

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/users-invite \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/admin/users-invite \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    [\
      {\
        "email": null,\
        "invite_uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
        "role": "A",\
        "roles": [\
          "A"\
        ]\
      }\
    ]

    [\
      {\
        "email": null,\
        "invite_uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
        "role": "A",\
        "roles": [\
          "A"\
        ]\
      }\
    ]

_Invite Users_

**POST** /v1/admin/users-invite

---

Invite users to the Organization.

### Security

application/json

##### AdminApiKey

### Request Body

application/json

##### email

\*string

Email address, comma-separated emails, or newline-separated emails to invite.

##### email\_language

"en"|"fr"|"es"|"de"|"it"|"pt\_br"|"pl"|"ar"|"nl"|"ko"

Language used for invitation emails.

##### role

"A"|"M"|"B"|"0d48f530-095c-43fe-8aea-6673bcacabe6"|"c955f4e1-9477-43f0-8349-6fbc629fccc9"|"7bde5959-d676-47d2-b779-35b64323d278"|null

Deprecated legacy single role value, kept for backward compatibility. Mutually exclusive with 'role\_name'.

##### role\_name

"member"|"billing\_manager"|"organization\_admin"

Deprecated single role name, kept for backward compatibility. Mutually exclusive with 'role'.

##### role\_names

array<"member"|"billing\_manager"|"organization\_admin"\>|null

Simplified role names to assign. Mutually exclusive with 'roles'.

##### roles

array<"A"|"M"|"B"\>|array<"0d48f530-095c-43fe-8aea-6673bcacabe6"|"c955f4e1-9477-43f0-8349-6fbc629fccc9"|"7bde5959-d676-47d2-b779-35b64323d278"\>|null

Role values to assign. Mutually exclusive with 'role\_names'.

##### subscription\_seat\_automatic\_granting

boolean

_Default Value:_ `false`

Whether to grant subscription seats automatically.

##### subscription\_type

"API"|"CHAT"|"ON\_PREMISE"|"LICENSE"|"MISTRAL\_CODE"

Deprecated single product seat to assign.

##### subscription\_types

array<"API"|"CHAT"|"ON\_PREMISE"|"LICENSE"|"MISTRAL\_CODE"\>|null

Product seats to assign to the user.

##### workspace\_uuids

array<string\>|null

Workspace IDs the invited users should join.

200

OK

##### already\_members

\*array<string\>

Email addresses that already belong to the Organization.

##### invalid\_emails

\*array<string\>

Email addresses that could not be invited.

##### invited\_members\_count

integer|null

Number of invitations successfully created.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/users-invite \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "email": "alice.martin@example.com, bob.smith@example.com"
    }'

    curl https://api.mistral.ai/v1/admin/users-invite \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "email": "alice.martin@example.com, bob.smith@example.com"
    }'

200

    {
      "already_members": [\
        "ipsum eiusmod"\
      ],
      "invalid_emails": [\
        "consequat do"\
      ]
    }

    {
      "already_members": [\
        "ipsum eiusmod"\
      ],
      "invalid_emails": [\
        "consequat do"\
      ]
    }

_Delete Invite_

**DELETE** /v1/admin/users-invite/{invite\_uuid}

---

Delete Invite

### Security

application/json

##### AdminApiKey

### Parameters

application/json

##### invite\_uuid

\*string

Organization invitation ID.

200

OK

##### message

\*string

Deletion result message.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/users-invite/{invite_uuid} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/admin/users-invite/{invite_uuid} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

200

    {
      "message": "Organization member deleted successfully"
    }

    {
      "message": "Organization member deleted successfully"
    }

_Get User_

**GET** /v1/admin/users/{user\_id}

---

Get details for an Organization member.

### Security

application/json

##### AdminApiKey

### Parameters

application/json

##### user\_id

\*string

User ID.

200

OK

##### created\_at

\*date-time

Date the member was added to the Organization.

##### email

\*string|null

Email address of the Organization member.

##### first\_name

\*string|null

User first name.

##### is\_sso\_outsider

boolean|null

Whether the member is outside the SSO domain.

##### last\_name

\*string|null

User last name.

##### name

\*string|null

Name of the Organization member.

##### oid\_id

\*string|null

Identity provider ID for the member.

##### raw\_role

\*"A"|"M"|"B"|"0d48f530-095c-43fe-8aea-6673bcacabe6"|"c955f4e1-9477-43f0-8349-6fbc629fccc9"|"7bde5959-d676-47d2-b779-35b64323d278"

Deprecated single organization role. Use 'raw\_roles' instead.

##### raw\_roles

\*array<"A"|"M"|"B"\>|array<"0d48f530-095c-43fe-8aea-6673bcacabe6"|"c955f4e1-9477-43f0-8349-6fbc629fccc9"|"7bde5959-d676-47d2-b779-35b64323d278"\>

Organization roles assigned to the member.

##### subscription\_types

array<"CHAT"|"MISTRAL\_CODE"\>|null

Product seats assigned to the member.

##### subscriptions

[array](https://docs.mistral.ai/api/endpoint/beta/admin/users#operation-users_api_admin_users_get_user_responses_200_application-json_subscriptions_membersubscriptionout)
<[MemberSubscriptionOUT](https://docs.mistral.ai/api/endpoint/beta/admin/users#operation-users_api_admin_users_get_user_responses_200_application-json_subscriptions_membersubscriptionout)
\>

Subscriptions assigned to the member.

##### uuid

\*string

Organization member ID.

##### workspaces

[array](https://docs.mistral.ai/api/endpoint/beta/admin/users#operation-users_api_admin_users_get_user_responses_200_application-json_workspaces_memberworkspaceinfo)
<[MemberWorkspaceInfo](https://docs.mistral.ai/api/endpoint/beta/admin/users#operation-users_api_admin_users_get_user_responses_200_application-json_workspaces_memberworkspaceinfo)
\>|null

Workspaces the member belongs to.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/users/{user_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/admin/users/{user_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "email": null,
      "first_name": null,
      "last_name": null,
      "name": null,
      "oid_id": null,
      "raw_role": "A",
      "raw_roles": [\
        "A"\
      ],
      "uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "email": null,
      "first_name": null,
      "last_name": null,
      "name": null,
      "oid_id": null,
      "raw_role": "A",
      "raw_roles": [\
        "A"\
      ],
      "uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

_Delete User_

**DELETE** /v1/admin/users/{user\_id}

---

Remove a member from the Organization.

### Security

application/json

##### AdminApiKey

### Parameters

application/json

##### user\_id

\*string

User ID.

200

OK

##### message

\*string

Deletion result message.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/users/{user_id} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/admin/users/{user_id} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

200

    {
      "message": "Organization member deleted successfully"
    }

    {
      "message": "Organization member deleted successfully"
    }

_Update User_

**PATCH** /v1/admin/users/{user\_id}

---

Update an Organization member's roles and product seats.

### Security

application/json

##### AdminApiKey

### Parameters

application/json

##### user\_id

\*string

User ID.

### Request Body

application/json

##### role

"A"|"M"|"B"|"0d48f530-095c-43fe-8aea-6673bcacabe6"|"c955f4e1-9477-43f0-8349-6fbc629fccc9"|"7bde5959-d676-47d2-b779-35b64323d278"|null

Deprecated legacy single role value, kept for backward compatibility. Mutually exclusive with 'role\_name'.

##### role\_name

"member"|"billing\_manager"|"organization\_admin"

Deprecated single role name, kept for backward compatibility. Mutually exclusive with 'role'.

##### role\_names

array<"member"|"billing\_manager"|"organization\_admin"\>|null

Simplified role names to assign. Mutually exclusive with 'roles'.

##### roles

array<"A"|"M"|"B"\>|array<"0d48f530-095c-43fe-8aea-6673bcacabe6"|"c955f4e1-9477-43f0-8349-6fbc629fccc9"|"7bde5959-d676-47d2-b779-35b64323d278"\>|null

Role values to assign. Mutually exclusive with 'role\_names'.

##### subscription\_types

array<"CHAT"|"MISTRAL\_CODE"\>|null

Product seats to assign to the member.

200

OK

##### created\_at

\*date-time

Date the member was added to the Organization.

##### email

\*string|null

Email address of the Organization member.

##### is\_sso\_outsider

boolean|null

Whether the member is outside the SSO domain.

##### name

\*string|null

Name of the Organization member.

##### oid\_id

\*string|null

Identity provider ID for the member.

##### raw\_role

\*"A"|"M"|"B"|"0d48f530-095c-43fe-8aea-6673bcacabe6"|"c955f4e1-9477-43f0-8349-6fbc629fccc9"|"7bde5959-d676-47d2-b779-35b64323d278"

Deprecated single organization role. Use 'raw\_roles' instead.

##### raw\_roles

\*array<"A"|"M"|"B"\>|array<"0d48f530-095c-43fe-8aea-6673bcacabe6"|"c955f4e1-9477-43f0-8349-6fbc629fccc9"|"7bde5959-d676-47d2-b779-35b64323d278"\>

Organization roles assigned to the member.

##### subscription\_types

array<"CHAT"|"MISTRAL\_CODE"\>|null

Product seats assigned to the member.

##### subscriptions

[array](https://docs.mistral.ai/api/endpoint/beta/admin/users#operation-users_api_admin_users_update_user_responses_200_application-json_subscriptions_membersubscriptionout)
<[MemberSubscriptionOUT](https://docs.mistral.ai/api/endpoint/beta/admin/users#operation-users_api_admin_users_update_user_responses_200_application-json_subscriptions_membersubscriptionout)
\>

Subscriptions assigned to the member.

##### uuid

\*string

Organization member ID.

##### workspaces

[array](https://docs.mistral.ai/api/endpoint/beta/admin/users#operation-users_api_admin_users_update_user_responses_200_application-json_workspaces_memberworkspaceinfo)
<[MemberWorkspaceInfo](https://docs.mistral.ai/api/endpoint/beta/admin/users#operation-users_api_admin_users_update_user_responses_200_application-json_workspaces_memberworkspaceinfo)
\>|null

Workspaces the member belongs to.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/users/{user_id} \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

    curl https://api.mistral.ai/v1/admin/users/{user_id} \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

200

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "email": null,
      "name": null,
      "oid_id": null,
      "raw_role": "A",
      "raw_roles": [\
        "A"\
      ],
      "uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "email": null,
      "name": null,
      "oid_id": null,
      "raw_role": "A",
      "raw_roles": [\
        "A"\
      ],
      "uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

_Deactivate User_

**POST** /v1/admin/users/{user\_id}/deactivate

---

Deactivate a user whose email address is on one of the Organization's verified domains: remove them from every organization they belong to, which revokes their API keys, and end their sessions.

### Security

application/json

##### AdminApiKey

### Parameters

application/json

##### user\_id

\*string

User ID.

200

OK

##### message

\*string

Deactivation result message.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/users/{user_id}/deactivate \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/admin/users/{user_id}/deactivate \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

200

    {
      "message": "User deactivated successfully"
    }

    {
      "message": "User deactivated successfully"
    }

_Get Roles_

**GET** /v1/admin/roles

---

List Organization and Workspace roles.

### Security

application/json

##### AdminApiKey

200

OK

##### organization\_roles

\*[array](https://docs.mistral.ai/api/endpoint/beta/admin/users#operation-users_api_admin_roles_get_roles_responses_200_application-json_organization_roles_roleout)
<[RoleOut](https://docs.mistral.ai/api/endpoint/beta/admin/users#operation-users_api_admin_roles_get_roles_responses_200_application-json_organization_roles_roleout)
\>

Workspace roles available to the Organization.

##### workspace\_roles

\*[array](https://docs.mistral.ai/api/endpoint/beta/admin/users#operation-users_api_admin_roles_get_roles_responses_200_application-json_workspace_roles_roleout)
<[RoleOut](https://docs.mistral.ai/api/endpoint/beta/admin/users#operation-users_api_admin_roles_get_roles_responses_200_application-json_workspace_roles_roleout)
\>

Workspace roles available to the Organization.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/roles \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/admin/roles \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "organization_roles": [\
        {\
          "description": "Can manage workspace members and settings",\
          "is_custom_role": false,\
          "name": "workspace_admin",\
          "uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ],
      "workspace_roles": [\
        {\
          "description": "Can manage workspace members and settings",\
          "is_custom_role": false,\
          "name": "workspace_admin",\
          "uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ]
    }

    {
      "organization_roles": [\
        {\
          "description": "Can manage workspace members and settings",\
          "is_custom_role": false,\
          "name": "workspace_admin",\
          "uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ],
      "workspace_roles": [\
        {\
          "description": "Can manage workspace members and settings",\
          "is_custom_role": false,\
          "name": "workspace_admin",\
          "uuid": "019b2bd7-96e7-7219-8c0b-45a73da50088"\
        }\
      ]
    }
