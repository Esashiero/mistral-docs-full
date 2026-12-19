# Beta Users

Source: /api/endpoint/beta/users

> (beta) Users API.

## Beta Users Endpoints

(beta) Users API.

### <b>GET</b> /v1/users/me \{#operation-users_api_get_identity\}

_Get Identity_

Get Identity

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral();

async function run() {
  const result = await mistral.beta.users.getIdentity({
    dashboardUserContextAuth: "MISTRAL_DASHBOARD_USER_CONTEXT_AUTH",
  });

  console.log(result);
}

run();

```

Python

```python
from mistralai.client import Mistral, models
import os

with Mistral() as mistral:

    res = mistral.beta.users.get_identity(security=models.UsersAPIGetIdentitySecurity(
        dashboard_user_context_auth=os.getenv("MISTRAL_DASHBOARD_USER_CONTEXT_AUTH", ""),
    ))

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/users/me \
 -X GET \
 -H 'DashboardUserContextAuth: YOUR_DASHBOARDUSERCONTEXTAUTH_HERE' \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-users_api_get_identity_security\}

###### DashboardUserContextAuth \{#operation-users_api_get_identity_security_dashboardusercontextauth\}

###### BearerUserContextAuth \{#operation-users_api_get_identity_security_bearerusercontextauth\}

#### Responses Examples \{#operation-users_api_get_identity_responses-examples\}

200

```json
{
  "email": null,
  "first_name": null,
  "id": "ipsum eiusmod",
  "last_name": null
}
```

#### Responses \{#operation-users_api_get_identity_responses\}

200

OK

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### api_key \{#operation-users_api_get_identity_responses_200_application-json_api_key\}

##### UserIdentityApiKey \{#operation-users_api_get_identity_responses_200_application-json_api_key_useridentityapikey\}

###### id \{#operation-users_api_get_identity_responses_200_application-json_api_key_useridentityapikey_id\}

###### name \{#operation-users_api_get_identity_responses_200_application-json_api_key_useridentityapikey_name\}

###### email \{#operation-users_api_get_identity_responses_200_application-json_email\}

###### first_name \{#operation-users_api_get_identity_responses_200_application-json_first_name\}

###### id \{#operation-users_api_get_identity_responses_200_application-json_id\}

###### last_name \{#operation-users_api_get_identity_responses_200_application-json_last_name\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### organization \{#operation-users_api_get_identity_responses_200_application-json_organization\}

##### UserIdentityOrganization \{#operation-users_api_get_identity_responses_200_application-json_organization_useridentityorganization\}

###### id \{#operation-users_api_get_identity_responses_200_application-json_organization_useridentityorganization_id\}

###### name \{#operation-users_api_get_identity_responses_200_application-json_organization_useridentityorganization_name\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### workspace \{#operation-users_api_get_identity_responses_200_application-json_workspace\}

##### UserIdentityWorkspace \{#operation-users_api_get_identity_responses_200_application-json_workspace_useridentityworkspace\}

###### id \{#operation-users_api_get_identity_responses_200_application-json_workspace_useridentityworkspace_id\}

###### name \{#operation-users_api_get_identity_responses_200_application-json_workspace_useridentityworkspace_name\}

### <b>GET</b> /v1/users/me/organizations \{#operation-users_api_list_organizations\}

_List Organizations_

List every organization the authenticated user is a member of.

Identity-only: the caller need not have selected an organization, so this
reads only the user and never scopes by the active org.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral();

async function run() {
  const result = await mistral.beta.users.listOrganizations({
    dashboardUserContextAuth: "MISTRAL_DASHBOARD_USER_CONTEXT_AUTH",
  }, {});

  for await (const page of result) {
    console.log(page);
  }
}

run();

```

Python

```python
from mistralai.client import Mistral, models
import os

with Mistral() as mistral:

    res = mistral.beta.users.list_organizations(security=models.UsersAPIListOrganizationsSecurity(
        dashboard_user_context_auth=os.getenv("MISTRAL_DASHBOARD_USER_CONTEXT_AUTH", ""),
    ), offset=0, limit=100)

    while res is not None:
        # Handle items

        res = res.next()

```

cURL

```curl
curl https://api.mistral.ai/v1/users/me/organizations \
 -X GET \
 -H 'DashboardUserContextAuth: YOUR_DASHBOARDUSERCONTEXTAUTH_HERE' \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-users_api_list_organizations_security\}

###### DashboardUserContextAuth \{#operation-users_api_list_organizations_security_dashboardusercontextauth\}

###### BearerUserContextAuth \{#operation-users_api_list_organizations_security_bearerusercontextauth\}

#### Parameters \{#operation-users_api_list_organizations_parameters\}

###### offset \{#operation-users_api_list_organizations_parameters_offset\}

Number of organizations to skip before returning results.

###### limit \{#operation-users_api_list_organizations_parameters_limit\}

Maximum number of organizations to return.

#### Responses Examples \{#operation-users_api_list_organizations_responses-examples\}

200

```json
{
  "organizations": [
    {
      "id": "1a2b3c4d-5e6f-4a8b-9c0d-1e2f3a4b5c6d",
      "name": "Acme Corp"
    }
  ]
}
```

#### Responses \{#operation-users_api_list_organizations_responses\}

200

OK

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### organizations \{#operation-users_api_list_organizations_responses_200_application-json_organizations\}

The organizations the authenticated user is a member of.

##### UserOrganization \{#operation-users_api_list_organizations_responses_200_application-json_organizations_userorganization\}

###### id \{#operation-users_api_list_organizations_responses_200_application-json_organizations_userorganization_id\}

The organization's unique identifier.

_Example:_

```
1a2b3c4d-5e6f-4a8b-9c0d-1e2f3a4b5c6d
```

###### name \{#operation-users_api_list_organizations_responses_200_application-json_organizations_userorganization_name\}

The organization's display name.

_Example:_

```
Acme Corp
```

### <b>GET</b> /v1/users/me/workspaces \{#operation-users_api_list_workspaces\}

_List Workspaces_

List every workspace the authenticated user can act in, across all their
organizations, each tagged with the organization it belongs to.

Access is the same rule the auth middleware enforces on a request that
names a workspace: an organization admin reaches every workspace in that
organization, anyone else reaches the ones held directly or through a
group, including grants inherited from an ancestor group.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral();

async function run() {
  const result = await mistral.beta.users.listWorkspaces({
    dashboardUserContextAuth: "MISTRAL_DASHBOARD_USER_CONTEXT_AUTH",
  }, {
    organizationId: "1a2b3c4d-5e6f-4a8b-9c0d-1e2f3a4b5c6d",
  });

  for await (const page of result) {
    console.log(page);
  }
}

run();

```

Python

```python
from mistralai.client import Mistral, models
import os

with Mistral() as mistral:

    res = mistral.beta.users.list_workspaces(security=models.UsersAPIListWorkspacesSecurity(
        dashboard_user_context_auth=os.getenv("MISTRAL_DASHBOARD_USER_CONTEXT_AUTH", ""),
    ), organization_id="1a2b3c4d-5e6f-4a8b-9c0d-1e2f3a4b5c6d", offset=0, limit=100)

    while res is not None:
        # Handle items

        res = res.next()

```

cURL

```curl
curl https://api.mistral.ai/v1/users/me/workspaces \
 -X GET \
 -H 'DashboardUserContextAuth: YOUR_DASHBOARDUSERCONTEXTAUTH_HERE' \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-users_api_list_workspaces_security\}

###### DashboardUserContextAuth \{#operation-users_api_list_workspaces_security_dashboardusercontextauth\}

###### BearerUserContextAuth \{#operation-users_api_list_workspaces_security_bearerusercontextauth\}

#### Parameters \{#operation-users_api_list_workspaces_parameters\}

###### organization_id \{#operation-users_api_list_workspaces_parameters_organization_id\}

Return only workspaces belonging to this organization.

###### offset \{#operation-users_api_list_workspaces_parameters_offset\}

Number of workspaces to skip before returning results.

###### limit \{#operation-users_api_list_workspaces_parameters_limit\}

Maximum number of workspaces to return.

#### Responses Examples \{#operation-users_api_list_workspaces_responses-examples\}

200

```json
{
  "workspaces": [
    {
      "id": "7f8e9d0c-1b2a-4c3d-8e9f-0a1b2c3d4e5f",
      "name": "production",
      "organization_id": "1a2b3c4d-5e6f-4a8b-9c0d-1e2f3a4b5c6d"
    }
  ]
}
```

#### Responses \{#operation-users_api_list_workspaces_responses\}

200

OK

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### workspaces \{#operation-users_api_list_workspaces_responses_200_application-json_workspaces\}

The workspaces the authenticated user is a member of, each tagged with the organization it belongs to.

##### UserWorkspace \{#operation-users_api_list_workspaces_responses_200_application-json_workspaces_userworkspace\}

###### id \{#operation-users_api_list_workspaces_responses_200_application-json_workspaces_userworkspace_id\}

The workspace's unique identifier.

_Example:_

```
7f8e9d0c-1b2a-4c3d-8e9f-0a1b2c3d4e5f
```

###### name \{#operation-users_api_list_workspaces_responses_200_application-json_workspaces_userworkspace_name\}

The workspace's display name.

_Example:_

```
production
```

###### organization_id \{#operation-users_api_list_workspaces_responses_200_application-json_workspaces_userworkspace_organization_id\}

The identifier of the organization this workspace belongs to.

_Example:_

```
1a2b3c4d-5e6f-4a8b-9c0d-1e2f3a4b5c6d
```

### <b>GET</b> /v1/whoami \{#operation-users_api_whoami\}

_Whoami_

Return the authenticated caller's identity.

Principal-agnostic: resolves both users and service accounts.

Python

```python
from mistralai.client import Mistral, models
import os

with Mistral() as mistral:

    res = mistral.beta.users.whoami(security=models.UsersAPIWhoamiSecurity(
        dashboard_user_or_service_account_context_auth=os.getenv("MISTRAL_DASHBOARD_USER_OR_SERVICE_ACCOUNT_CONTEXT_AUTH", ""),
    ))

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/whoami \
 -X GET \
 -H 'DashboardUserOrServiceAccountContextAuth: YOUR_DASHBOARDUSERORSERVICEACCOUNTCONTEXTAUTH_HERE' \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-users_api_whoami_security\}

###### DashboardUserOrServiceAccountContextAuth \{#operation-users_api_whoami_security_dashboarduserorserviceaccountcontextauth\}

###### BearerUserContextAuth \{#operation-users_api_whoami_security_bearerusercontextauth\}

#### Responses Examples \{#operation-users_api_whoami_responses-examples\}

200

```json
{
  "principal": {
    "id": "8f14e45f-ceea-4e0a-9b0e-8f7d3c2a1b4e"
  }
}
```

#### Responses \{#operation-users_api_whoami_responses\}

200

OK

###### customer_id \{#operation-users_api_whoami_responses_200_application-json_customer_id\}

The billing customer identifier from the authenticated session. Identifies the billing account, not the organization (organization.id); the IDs are not interchangeable. Null when no customer is selected.

_Examples:_

```
3b241101-e2bb-4255-8caf-4136c566a962
```

```
null
```

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### organization \{#operation-users_api_whoami_responses_200_application-json_organization\}

Organization identity and context for the authenticated caller.

##### WhoamiOrganization \{#operation-users_api_whoami_responses_200_application-json_organization_whoamiorganization\}

Organization identity and context for the authenticated caller.

###### id \{#operation-users_api_whoami_responses_200_application-json_organization_whoamiorganization_id\}

The organization's unique identifier.

_Example:_

```
1a2b3c4d-5e6f-4a8b-9c0d-1e2f3a4b5c6d
```

###### internal \{#operation-users_api_whoami_responses_200_application-json_organization_whoamiorganization_internal\}

Whether this is a Mistral-internal organization.

_Examples:_

```
false
```

```
true
```

_Default Value:_ `false`

###### kind \{#operation-users_api_whoami_responses_200_application-json_organization_whoamiorganization_kind\}

The organization kind (e.g. 'S' standard, 'C' company internal, 'D' dogfooding).

_Examples:_

```
S
```

```
C
```

_Default Value:_ `"S"`

###### name \{#operation-users_api_whoami_responses_200_application-json_organization_whoamiorganization_name\}

The organization's display name.

_Example:_

```
Acme Corp
```

###### org_tier \{#operation-users_api_whoami_responses_200_application-json_organization_whoamiorganization_org_tier\}

The organization's billing tier (e.g. 'E' for Enterprise). Null when not set.

_Examples:_

```
E
```

```
null
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### principal \{#operation-users_api_whoami_responses_200_application-json_principal\}

The authenticated principal: either a user or a service account.

##### WhoamiUserPrincipal \{#operation-users_api_whoami_responses_200_application-json_principal_whoamiuserprincipal\}

Identity of a human user principal.

Carries user-only fields. The ``principal_type`` discriminator makes this
variant mutually exclusive with the service-account variant, so a payload can
never carry both a user id and a service-account id.

###### email \{#operation-users_api_whoami_responses_200_application-json_principal_whoamiuserprincipal_email\}

The user's email address, when known.

_Example:_

```
ada@example.com
```

###### first_name \{#operation-users_api_whoami_responses_200_application-json_principal_whoamiuserprincipal_first_name\}

The user's first name, when known.

_Example:_

```
Ada
```

###### id \{#operation-users_api_whoami_responses_200_application-json_principal_whoamiuserprincipal_id\}

The user's unique identifier.

_Example:_

```
8f14e45f-ceea-4e0a-9b0e-8f7d3c2a1b4e
```

###### last_name \{#operation-users_api_whoami_responses_200_application-json_principal_whoamiuserprincipal_last_name\}

The user's last name, when known.

_Example:_

```
Lovelace
```

###### principal_type \{#operation-users_api_whoami_responses_200_application-json_principal_whoamiuserprincipal_principal_type\}

Discriminator identifying a human user principal.

_Example:_

```
user
```

_Default Value:_ `"user"`

##### WhoamiServiceAccountPrincipal \{#operation-users_api_whoami_responses_200_application-json_principal_whoamiserviceaccountprincipal\}

Identity of a service-account principal.

Carries service-account-only fields. Service accounts have no user profile
(no email or name of a person); ``name`` is the service account's own display
name. Resolved independently of the authentication mechanism.

###### name \{#operation-users_api_whoami_responses_200_application-json_principal_whoamiserviceaccountprincipal_name\}

The service account's display name, when known.

_Example:_

```
ci-deploy-bot
```

###### principal_type \{#operation-users_api_whoami_responses_200_application-json_principal_whoamiserviceaccountprincipal_principal_type\}

Discriminator identifying a service-account principal.

_Example:_

```
service_account
```

_Default Value:_ `"service_account"`

###### service_account_id \{#operation-users_api_whoami_responses_200_application-json_principal_whoamiserviceaccountprincipal_service_account_id\}

The service account's unique identifier.

_Example:_

```
3b241101-e2bb-4255-8caf-4136c566a962
```

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### workspace \{#operation-users_api_whoami_responses_200_application-json_workspace\}

##### UserIdentityWorkspace \{#operation-users_api_whoami_responses_200_application-json_workspace_useridentityworkspace\}

###### id \{#operation-users_api_whoami_responses_200_application-json_workspace_useridentityworkspace_id\}

###### name \{#operation-users_api_whoami_responses_200_application-json_workspace_useridentityworkspace_name\}
