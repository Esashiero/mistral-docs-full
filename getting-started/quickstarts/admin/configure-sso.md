Table,
  TableHeader,
  TableBody,
  TableRow,
  TableHead,
  TableCell,
} from '@/components/ui/table';

# Configure SSO and domain verification

Verify your company domain and connect your corporate identity provider to your Mistral organization.

- Add a DNS record to prove domain ownership
- Enable email-domain authentication for automatic team onboarding
- Configure SAML SSO with your IdP (Okta, Azure AD, or similar)

Once complete, team members sign in with their corporate credentials instead of separate passwords.

**Time to complete:** ~20 minutes

## Prerequisites

- An **Enterprise plan** (SAML SSO requires Enterprise; domain verification works on Team+)
- Admin role in your Mistral organization
- Access to your company's DNS records (for domain verification)
- Access to your identity provider admin console (Okta, Azure AD, Ping Identity, or similar)

## Step 1: Verify your domain

Domain verification proves you own your company's email domain. This enables email-domain authentication and SSO.

1. Navigate to **Administration › Access** in the <AppLink href="https://admin.mistral.ai" app="admin">Admin panel</AppLink>.
2. In the **Domain Ownership** section, click **Add Domain**.
3. Enter your domain: for example, `acme.com`.
4. We generate a DNS TXT record. Copy the record value.
5. Add the TXT record at the root of your domain:

```
Type:  TXT
Name:  @ (or acme.com, depending on your DNS provider)
Value: mistral-domain-verification=<token>
```

6. Wait for verification. Mistral checks the record automatically about every 20 minutes (no button to click) and sets the domain status to **Verified**. DNS propagation usually takes 10 minutes to 24 hours.

To confirm the TXT record is live, run: `dig TXT acme.com`

:::caution
- Removing and re-adding a domain in the Admin Panel generates a new token and resets the domain to unverified. Update the TXT record with the new value.
- Keep the TXT record after verification. If Mistral can't find it, a 10-day grace period starts and admins receive an email. After the grace period, the domain is removed and the features that depend on it stop working.
:::

## Step 2: Enable email-domain authentication (optional)

Once your domain is verified, you can allow anyone with a matching email address to automatically join your organization: no individual invitations needed.

1. Navigate to **Administration › Access** in the <AppLink href="https://admin.mistral.ai" app="admin">Admin panel</AppLink>.
2. Under **Email domain authentication**, toggle it **on**.
3. Select the default role for auto-joined users: **Member** (recommended).

When enabled, any user who signs up with an `@acme.com` email is automatically added to your organization as a Member.

Only enable this if you want all employees with your domain email to have automatic access. If you prefer manual control, skip this step and invite users individually.

## Step 3: Configure SAML SSO

SAML SSO lets team members sign in through your corporate identity provider instead of a separate password.

1. Navigate to **Administration › Access** in the <AppLink href="https://admin.mistral.ai" app="admin">Admin panel</AppLink>.
2. Under **SAML SSO**, click **Configure**.
3. We provide two values to enter in your IdP:

<Table className="mt-4 mb-6">
  <TableHeader>
    <TableRow>
      <TableHead>Field</TableHead>
      <TableHead>Value</TableHead>
    </TableRow>
  </TableHeader>
  <TableBody>
    <TableRow>
      <TableCell>**ACS URL** (Assertion Consumer Service)</TableCell>
      <TableCell>Provided by Mistral: copy from the settings page</TableCell>
    </TableRow>
    <TableRow>
      <TableCell>**Entity ID** (Audience URI)</TableCell>
      <TableCell>Provided by Mistral: copy from the settings page</TableCell>
    </TableRow>
  </TableBody>
</Table>

4. In your IdP (Okta, Azure AD, etc.), create a new SAML application and paste the ACS URL and Entity ID.
5. Configure attribute mapping in your IdP:

<Table className="mt-4 mb-6">
  <TableHeader>
    <TableRow>
      <TableHead>IdP attribute</TableHead>
      <TableHead>Mistral attribute</TableHead>
    </TableRow>
  </TableHeader>
  <TableBody>
    <TableRow>
      <TableCell>Email</TableCell>
      <TableCell>Name ID (email format)</TableCell>
    </TableRow>
    <TableRow>
      <TableCell>First name</TableCell>
      <TableCell>`firstName`</TableCell>
    </TableRow>
    <TableRow>
      <TableCell>Last name</TableCell>
      <TableCell>`lastName`</TableCell>
    </TableRow>
  </TableBody>
</Table>

6. Copy the **IdP metadata URL** (or download the metadata XML) from your IdP.
7. Back in the settings page, paste the metadata URL and click **Save**.

## Step 4: Test SSO login

1. Open a private/incognito browser window.
2. Open <AppLink href="https://chat.mistral.ai">Vibe</AppLink> or <AppLink href="https://console.mistral.ai">Studio</AppLink>.
3. Click **Sign in with SSO** and enter your company email.
4. Your IdP login page opens.
5. After authenticating, you land in your Mistral dashboard with your organization selected.

If the login fails, verify the ACS URL and Entity ID match exactly between Mistral and your IdP. Check that the Name ID format is set to **email**.

## Verify

Your SSO is configured correctly if:

- The domain shows **Verified** in the **Domain Ownership** section
- Team members can sign in via your IdP without a separate Mistral password
- New users who sign in via SSO are automatically added to your organization
- User names (first and last) appear correctly from the IdP attribute mapping

## What's next

<UsefullLinkContainer>
  <LinkCard href="/getting-started/quickstarts/admin/manage-workspaces" title="Manage workspaces and API keys" />
  <LinkCard href="/#quickstarts" title="All admin quickstarts" />
</UsefullLinkContainer>
