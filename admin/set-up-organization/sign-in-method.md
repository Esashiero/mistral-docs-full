# Choose a sign-in method

Source: /admin/set-up-organization/sign-in-method

> Compare email domain authentication and SAML SSO to choose how members join and sign in to your Organization.

Choose how people join your Organization and how they sign in. Both methods need at least one [verified domain](/admin/set-up-organization/verify-domain).

### In this section

### Compare the methods

The two methods solve different problems. Email domain authentication controls membership. SAML SSO controls authentication.

|               | Email domain authentication                                                         | SAML SSO                                                                                              |
| ------------- | ----------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| What it does  | Users with a matching email address can join your Organization from the Admin Panel | Users with a matching email address sign in through your IdP                                          |
| Credentials   | Users create and manage their own email and password                                | Users sign in with their corporate credentials, without separate credentials                          |
| Plan          | Team plans and above                                                                | Enterprise plans                                                                                      |
| Prerequisites | A verified domain                                                                   | A verified domain, permission to create a SAML 2.0 application in your IdP, and its SAML metadata XML |

To automate onboarding and offboarding after you set up SSO, see [SCIM provisioning](/admin/identity-access/scim), available in private preview.
