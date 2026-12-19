# Create your Organization

Source: /admin/set-up-organization/create-organization

> Create your Mistral Organization and add your first members.

When you sign up for Mistral, an Organization is created automatically. This is your personal Organization, and it is the only one that can use Free mode. To create another Organization, for example to separate a personal account from a company account, follow these steps.

> **Note:**
>
> Any Organization you create after sign-up needs a paid plan or [pay-as-you-go](/admin/billing-usage/subscriptions#pay-as-you-go) before its members can use Vibe, Studio, or the API.

### Create an Organization

1. Click your Organization name in the top-left corner of Studio.
2. Click **Add** in the Organizations section.
3. Enter a name for the Organization.
4. Accept the terms of service.
5. Click **Create Organization**.

The new Organization starts with you as the sole Admin and a default Workspace.

After creation, you are redirected to choose a plan for the Organization. Until it has a paid plan or pay-as-you-go, the Organization can't use Free mode:

- Members with the **Admin** or **Billing** Organization role are sent to the plan selection page.
- Other members are asked to contact an administrator.
- API requests fail with HTTP status `402` (code `2306`).

To choose a plan later, open [Admin Panel › Billing › Subscription › Upgrade](https://admin.mistral.ai/subscription/upgrade).

### View Organization details

After your Organization exists, use the **Your Organization** page to check the Organization name, Organization ID, and number of active members.

1. Open [Admin Panel › Administration › Organization](https://admin.mistral.ai/Organization).
2. Review **Active members** to see how many active members belong to the Organization.
3. Check your **Organization ID**.
4. Review or update the **Organization name**.

> **Tip:**
>
> Keep your Organization ID handy. You need it to automate administration with the [Admin API](/admin/admin-api) on Enterprise plans, or to help [support](https://help.mistral.ai/en/articles/347458-how-do-i-contact-support) identify your Organization.

### Delete an Organization

The **Danger zone** in the Organization settings lets you permanently delete an Organization.

> **Important:**
>
> Deleting an Organization is permanent. It deletes the Organization and its resources, data, Workspaces, API keys, settings, usage history, and other Organization-scoped content. It **does not delete the user accounts** that were members of the Organization.

> **Important:**
>
> If you delete your personal Organization, you don't get a new Free mode Organization. Any Organization you create afterwards needs a paid plan or pay-as-you-go.

1. Open [Admin Panel › Administration › Organization](https://admin.mistral.ai/organization).
2. Go to the **Danger zone** section.
3. Click **Delete Organization**.
4. Confirm the deletion.

### Next steps

After creating your Organization, you can:
