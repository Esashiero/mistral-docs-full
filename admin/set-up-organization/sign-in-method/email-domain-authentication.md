# Email domain authentication

Source: /admin/set-up-organization/sign-in-method/email-domain-authentication

> Let users with an email address on a verified domain join your Organization, and enable or disable this setting.

> **Info:**
>
> Email domain authentication is available on Team plans and above.

Email domain authentication, also called discoverable domain authentication, controls how users join your Organization. When enabled, any user with an email address that matches a verified domain can join your Organization from [Admin Panel › Join Organization](https://admin.mistral.ai/join).

### How it works

- Users with an email address matching a verified domain can join from [Admin Panel › Join Organization](https://admin.mistral.ai/join).
- Users still **create and manage their own credentials** (email and password). This feature controls Organization membership, not authentication.
- For single sign-on authentication **without separate credentials**, use [SSO](/admin/set-up-organization/sign-in-method/saml-sso) instead (Enterprise plans).

### Prerequisites

You need to **verify ownership of your domain** before enabling this feature. Domain verification uses a DNS TXT record. See [domain verification](/admin/set-up-organization/verify-domain) for the full setup steps.

### Enable email domain authentication

1. Open [Admin Panel › Administration › Access](https://admin.mistral.ai/organization/access) in the Admin Panel.
2. In the **Domain Ownership** section, find the verified domain you want to make discoverable.
3. Turn on **Discoverable** for that domain.

The Admin Panel shows a confirmation message: **Email domain authentication enabled for `domain.com`**.

### Disable email domain authentication

You can disable email domain authentication by turning off **Discoverable** for the domain in the **Domain Ownership** section.

- Users with matching domain emails can no longer join automatically from [Admin Panel › Join Organization](https://admin.mistral.ai/join).
- Existing members aren't affected.
- You'll need to manually invite new users unless [SSO](/admin/set-up-organization/sign-in-method/saml-sso) is configured.

> **Warning:**
>
> If you re-enable the feature later, you'll need to go through the setup process again.
