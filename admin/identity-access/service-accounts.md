# Service accounts

Source: /admin/identity-access/service-accounts

> Give a workload its own non-human identity in a workspace, with its own roles and its own credentials.

A service account is a workspace-scoped non-human identity that a workload, such as a workflow worker, uses to authenticate to the Mistral platform. It is a principal in its own right: it has a name, roles, and its own credentials, and it is not tied to any person.

Running a workload under a service account rather than a team member's API key has two advantages:

- the workload keeps working when that person's key is rotated, or when they leave;
- audit logs and hardened deployments name the workload, not a person.

> **Note:**
>
> Use a service account for **machine-to-machine** authentication, such as a workflow worker running in your cluster. Use a [personal API key](/admin/identity-access/api-keys) for interactive use, scripts, and development.

### How a workload authenticates

A service account on its own cannot authenticate. It needs at least one credential, and there are two kinds.

| Credential | How it works | When to use it |
| --- | --- | --- |
| **Workload identity federation** | The workload presents a short-lived token signed by a trusted issuer. The platform verifies it using the issuer's public key. No stored secret. | A workload running in a Kubernetes cluster or behind another OIDC issuer. |
| **API key** | A long-lived key owned by the service account. | A worker running outside of Kubernetes. |

Both are managed from the same place: open the service account and click **Add new authentication**. Workload identity federation has its own setup, covered in [Workload identity federation](/admin/identity-access/workload-identity). Adding an API key is covered in [Add an API key](#add-an-api-key).

### Create a service account

A workspace admin creates the service account.

1. Open [Admin Console › Workspace › Service accounts](https://admin.mistral.ai).
2. Click **Create service account**.
3. Enter a **Name** (unique within the workspace) and an optional **Description**.
4. Click **Create**.

| Field | Required | Notes |
| --- | --- | --- |
| **Name** | Yes | A slug, unique within the workspace: a lowercase letter followed by lowercase letters, digits, or hyphens, 2–63 characters (for example `prod-worker`). Mixed-case input is lowercased. It cannot be changed after creation. |
| **Description** | No | Free text to record what the service account is for. Up to 4096 characters. |

### Roles

A service account created without roles, which is always the case from the Admin Console, holds the Workspace role `member` (**Member**). This role grants no permissions of its own, but the account is still a Workspace member and can reach resources shared with the whole Workspace. Holding only `member` therefore means "no role-granted permissions", not "no access". A workspace admin grants additional roles after creating the account, or passes them in `role_ids` when creating it with the API.

**In the Admin Console**

Open the service account, go to its **Roles** section, and select one or more roles. Changes are saved automatically. You cannot clear the last role: to remove the permissions granted by other roles, select **Member** first, then deselect the others.

**With the API**

Creation and role replacement treat `role_ids` differently:

| Request | `role_ids` omitted | `role_ids: []` | `role_ids: [<member UUID>]` |
| --- | --- | --- | --- |
| [Create a service account](/api/endpoint/beta/service_accounts#operation-create_service_account_v1_service_accounts_post) | Assigns `member`. | Assigns `member`. | Assigns `member`. |
| [Set service account roles](/api/endpoint/beta/service_accounts#operation-set_service_account_roles_v1_service_accounts_service_account_id_roles_put) | Returns `422`. Roles are unchanged. | Returns `422`. Roles are unchanged. | Replaces every current role with `member`. |

Set service account roles fully replaces the account's roles: any role absent from `role_ids` is revoked. The list must contain at least one role UUID, so to remove every role-granted permission, send only the `member` UUID:

```bash
curl --fail-with-body -X PUT "https://api.mistral.ai/v1/service-accounts/$SERVICE_ACCOUNT_ID/roles" \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"role_ids": ["7e69e493-caf6-4671-af60-84951754d9fc"]}'
```

To get the UUIDs of the roles you can assign, use the [List assignable service account roles](/api/endpoint/beta/service_accounts#operation-list_assignable_service_account_roles_v1_service_accounts_assignable_roles_get) endpoint with the account's `workspace_id`. Each item has a `name` (for example `member`, `dev`, or `workflow_executor`) and a `uuid`: pass the `uuid` values in `role_ids`. If you look a role up by name and it is not in the list, stop rather than sending an empty list.

> **Warning:**
>
> Changing roles does not revoke credentials. An account reduced to `member` still authenticates and keeps its Workspace membership. To stop a workload from authenticating, see [Stop a workload from authenticating](#stop-a-workload-from-authenticating).

See [Roles and permissions](/admin/identity-access/roles-permissions).

### Add an API key

An API key owned by a service account authenticates as that service account, and inherits its roles.

1. Open the service account and click **Add new authentication**.
2. In the **Add credential** dialog, choose **API key**.
3. Optionally enter a **Name** to help you identify the key later.
4. Optionally set an **Expiration**. Leave it empty for a key that never expires.
5. Click **Create API key**.

The key is displayed once, on creation. Copy it and store it in your secret manager. You cannot retrieve it afterwards.

| Field | Required | Notes |
| --- | --- | --- |
| **Name** | No | A label to identify the key later. |
| **Expiration** | No | The last day the key is valid. Your organization can enforce a maximum lifetime. |

> **Note:**
>
> The key is scoped to the service account's workspace and to shared connectors only. You cannot move it to another workspace.

> **Warning:**
>
> An API key is a standing secret: anyone holding it can act as the service account until the key is deleted or expires. Prefer [workload identity federation](/admin/identity-access/workload-identity) when your workload can present an issuer-signed token.

### Manage credentials

The two credential types are listed in different places.

- **Workload identity credentials** appear in the **Credentials** list on the service account, with their subject, trusted issuer, and expiry. See [Manage and rotate](/admin/identity-access/workload-identity#manage-and-rotate).
- **API keys** appear in the [API keys](/admin/identity-access/api-keys) section for the workspace, alongside keys owned by people. The **Principal** column shows the owning service account and a **Service account** badge.

### Stop a workload from authenticating

To stop a workload from authenticating while keeping the service account, revoke the credentials it uses:

- **API keys:** delete the service account's keys from the [API keys](/admin/identity-access/api-keys#manage-api-keys) list.
- **Workload identity credentials:** delete them from the service account. See [Manage and rotate](/admin/identity-access/workload-identity#manage-and-rotate).

Revoke every credential the account holds, including any kept during a rotation: a single remaining credential still authenticates.

To retire the identity, delete the service account from the Admin Console or with the [Delete service account](/api/endpoint/beta/service_accounts#operation-delete_service_account_v1_service_accounts_service_account_id_delete) endpoint. Deleting the account revokes all its API keys and workload identity credentials, so they can no longer be used to authenticate.

Revocation does not guarantee that requests already authenticated stop immediately: existing sessions and cached authentication state may remain usable until they expire or are revalidated.

### Service accounts and hardened deployments

A [hardened deployment](/studio/deployments/self-hosted/hardened-workflows) restricts which principals can register workflows. You can associate a service account with one, and rotating that service account's workload identity credentials then needs no change to the deployment.

An API key is associated separately, as an API key. If your worker authenticates with a service account's API key, add that key to the hardened deployment as well.

### Related
