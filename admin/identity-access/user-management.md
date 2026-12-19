# User management

Source: /admin/identity-access/user-management

> Manage members, invitations, Organization roles, seats, Workspaces, groups, and user API keys, and deactivate or remove members.

Use the Members page to manage who belongs to your Organization, which Organization role they have, which product seats they use, and which Workspaces and groups they belong to.

> **Info:**
>
> To invite members, your Organization needs either a Team or Enterprise plan, or pay-as-you-go enabled. You need an Organization admin role to manage members.

### Open the Members page

Open [Admin Panel › Administration › Members](https://admin.mistral.ai/organization/members).

The Members page has two lists:

- **Active Users**: members who already belong to the Organization.
- **Invited Users**: pending invitations, including expired invitations.

Use search to find members by last name or email. In **Active Users**, filter by Organization role: **Admin**, **Member**, or **Billing**.

### Invite members

Invite members manually when your Organization **does not use SSO**.

> **Info:**
>
> If [SAML SSO](/admin/set-up-organization/sign-in-method/saml-sso) is enabled, users join through your configured identity provider instead. When [SCIM provisioning](/admin/identity-access/scim) is enabled, new users must be provisioned through SCIM before they can join.

To invite members:

1. Open [Admin Panel › Administration › Members](https://admin.mistral.ai/organization/members).
2. Click **Invite members**.
3. Enter one or more email addresses.
4. Choose the Organization role for the invitees.
5. Assign product seats if needed.
6. Send the invitations.

Invitees receive an email with instructions to join. Use **Invited Users** to track pending and expired invitations.

For each invitation, you can:

- resend the invitation if it expired;
- revoke the invitation to prevent the invitee from joining.

### Manage members

Use **Active Users** for quick member changes. From the member list, you can:

- change the member's Organization role;
- turn Vibe seats on or off;
- turn Mistral Code seats on or off.

For more settings, click a member in **Active Users** to open **User Details**. The details panel lets you review the member profile, subscriptions, Workspaces, groups, and API keys.

#### Review the profile

The **Profile** tab shows:

- email address;
- first name and last name;
- user ID;
- whether the profile is externally managed by SSO or SCIM.

> **Note:**
>
> If a profile is externally managed, name and email are synced from your identity provider and cannot be edited in the Admin Panel.

#### Manage Organization roles

Organization roles control what a member can do at the Organization level.

| Role | Access |
| --- | --- |
| **Admin** | Full Organization administration. |
| **Billing** | Billing, subscriptions, invoices, payment methods, and usage information. |
| **Member** | Product access and personal profile settings. |

For the complete role model, see [Roles and permissions](/admin/identity-access/roles-permissions).

#### Manage seats and subscriptions

Use **Subscriptions** in **User Details** to review and manage the member's product seats.

Seats can include:

- Vibe;
- Mistral Code;
- other plan-specific product access.

When SAML SSO is enabled, Organization admins can turn on **automatic seat assignment** from [Admin Panel › Administration › Access](https://admin.mistral.ai/organization/access).

> **Info:**
>
> With automatic seat assignment, users who first sign in through SSO receive a seat when they have access to the Organization and seats are available.

With [SCIM provisioning](/admin/identity-access/scim), automatic seat assignment happens when users are provisioned, while seats remain. Provisioning does not buy extra seats.

#### Manage Workspace access

The **Workspaces** tab in **User Details** lists the Workspaces the member belongs to and their Workspace role in each one.

From this tab, you can:

- add the member to an existing Workspace;
- change the member's Workspace role;
- remove the member from a Workspace;
- review Workspace membership.

> **Note:**
>
> You can add a member only to a Workspace that already exists. You cannot remove a member from the default Workspace.

Workspace roles are separate from Organization roles. For example, an Organization **Billing** member can still be a **Workspace Contributor** in a Workspace. See [Roles and permissions](/admin/identity-access/roles-permissions) for Workspace role details.

#### Manage groups

The **Groups** tab in **User Details** shows the groups the member belongs to.

Use it to add the member to groups or review group membership. Groups help you assign Workspace access and roles to multiple users at once. See [Groups](/admin/identity-access/groups).

#### Review member API keys

The **API Keys** tab in **User Details** shows the member's API keys and the Workspace each key belongs to.

API keys are Workspace-scoped. See [API keys](/admin/identity-access/api-keys) for key management details.

### Deactivate a member

Deactivate a member to end their access while keeping their setup, for example when they leave your company or go on extended leave. You can reactivate them later.

1. Open [Admin Panel › Administration › Members](https://admin.mistral.ai/organization/members).
2. Find the member in **Active Users**.
3. Click **Deactivate member** in the member row or in **User Details**, and confirm.

You can deactivate members whose email address is on one of your Organization's [verified domains](/admin/set-up-organization/verify-domain). You cannot deactivate yourself. If your Organization uses [SCIM provisioning](/admin/identity-access/scim), deactivate users in your identity provider instead.

#### What deactivation does

Deactivation applies to the user's Mistral account, in every Organization they belong to, not only yours:

- They are signed out and can no longer sign in.
- Every API key they own is deleted. Automations and scheduled tasks that use those keys stop working.
- Their seats are released.
- An Organization's own API keys are deleted once it has no active member left.

Their Organization roles, Workspace memberships and roles, and group memberships are kept. Content they created, such as conversations, files, and agents, stays in place.

Deactivated members stay in **Active Users** with a **Deactivated** badge. Their details are read-only: you cannot change their role, seats, Workspaces, or groups until you reactivate them. Mistral does not notify the user, and the deactivation is recorded in your audit log as `user.deactivate`.

#### Reactivate a member

1. Find the deactivated member in **Active Users**.
2. Click **Reactivate member** in the member row or in **User Details**, and confirm.

The member can sign in again, with the roles, Workspaces, and groups they had. Each seat they held is given back while the Organization has a free one. API keys are not restored: the member creates new ones and updates the automations that used the old keys.

The reactivation is recorded in your audit log as `user.reactivate`.

### Remove a member

Remove a member when they no longer need access to the Organization.

1. Open [Admin Panel › Administration › Members](https://admin.mistral.ai/organization/members).
2. Find the member in **Active Users**.
3. Open the member row or user details.
4. Click **Remove user** and confirm.

Removing a member removes their Organization access and Workspace memberships. Resources they created can remain available to other Organization members.

> **Warning:**
>
> You cannot remove the last Organization admin. At least one Organization admin must remain.

#### Deactivate, remove, or delete

| Action | When to use it | Effect | Can it be undone? |
| --- | --- | --- | --- |
| **Deactivate** | A member on your verified domains leaves or pauses their work. | Ends their access to every Organization, keeps their memberships. | Yes, reactivate them. |
| **Remove** | Someone no longer belongs in your Organization, such as an external collaborator. | Removes them from your Organization only. They keep their account and their other Organizations. | No. Invite them again and reassign their access. |
| **Delete** | A user must be permanently erased, through a SCIM `DELETE` from your identity provider. | Deletes their account and removes them from every Organization. | No. |

Prefer deactivation for members on your verified domains. A removed member who can still sign in through your SSO provider may join your Organization again.
