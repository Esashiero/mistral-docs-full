# Verify your domain

Domain verification proves that you control one or more email domains. It is required before enabling [Email domain authentication](/admin/set-up-organization/sign-in-method/email-domain-authentication), [SAML SSO](/admin/set-up-organization/sign-in-method/saml-sso), and other enterprise access features.

## Verify a domain

1. Open <AppLink href="https://admin.mistral.ai/organization/access" path={["Admin Panel", "Administration", "Access"]} />.
2. Click **Add Domain** in the **Domain Ownership** section.
3. Enter your domain (for example, `yourcompany.com`) and click **Add domain**.
4. Click **Verify domain** and copy the DNS TXT record provided.
5. In your DNS provider or domain registrar, add a new TXT record:
   - **Type**: `TXT`
   - **Host/Name**: `@` or your domain (exact format depends on your provider).
   - **Value**: paste the verification code (e.g., `mistral-domain-verification=xxxxxx`)
6. Save the record and wait for DNS propagation. This usually takes 10 minutes to 24 hours.

Mistral checks the record automatically about every 20 minutes (no button to click) and updates the domain status to `Verified` once it finds it. You can add and verify more domains from the same **Domain Ownership** section. To check propagation manually:

```bash
nslookup -type=TXT yourcompany.com
```

:::caution
- Keep every verified domain's DNS TXT record active. If Mistral can't find the record, a 10-day grace period starts and admins receive an email. After the grace period, the domain is removed and Email Domain Authentication, SSO, and other enterprise access features stop working for that domain.
- Removing and re-adding a domain generates a new token and resets the domain to unverified. Update the TXT record with the new value.
:::

{/* SCIM is available in private preview from the Access settings page. Keep SCIM endpoint URL, on-demand sync, sync history, and automatic seat assignment details out of this public article until the feature is in scope for this release. */}

## Next steps

Once your domain is verified:

- Enable [Email domain authentication](/admin/set-up-organization/sign-in-method/email-domain-authentication) to automatically add users with matching email addresses.
- Set up [SAML SSO](/admin/set-up-organization/sign-in-method/saml-sso) to authenticate through your identity provider (Enterprise plans).
