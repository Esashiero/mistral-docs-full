# Troubleshoot the Admin Panel

Source: /resources/troubleshoot/admin

> Fix common problems with single sign-on, user provisioning, web search domain filtering, and audit logs in the Admin Panel.

Find your symptom, then follow its fix. For problems that apply to every product, such as API key, billing, and rate limit errors, refer to [Troubleshooting](/resources/troubleshoot).

### Sign-in and user provisioning

Sign-in and provisioning problems occur after you connect your identity provider to Mistral with Security Assertion Markup Language (SAML) SSO or with System for Cross-domain Identity Management (SCIM) provisioning.

**Members can't sign in with SAML SSO after you configure it**

**Applies to:** Admin

**Fix:** Check that the Assertion Consumer Service (ACS) URL and the Entity ID in your identity provider match the values in the Mistral SSO configuration modal, and that the case-sensitive attribute mappings are `firstName` and `lastName`. Check that the Name ID format is `EmailAddress` and that you pasted the complete metadata XML. If members still can't sign in, contact [support](https://help.mistral.ai).

For more information, refer to [Configure SSO](/admin/set-up-organization/sign-in-method/saml-sso#configure-sso).

**A change made in your identity provider doesn't appear in Mistral**

**Applies to:** Admin

**Cause:** Changes reach your Organization in two asynchronous steps: your identity provider sends them to Mistral's SCIM directory, then Mistral applies them. A change can fail at either step.

**Fix:** Check your identity provider's provisioning logs, and fix any failed or unsent request there, such as an unassigned user or a user outside the provisioning scope. If the logs show success, run a manual sync with **Preview**, and if its results list the change, run the sync again with **Apply**. If the results don't list the change, contact [support](https://help.mistral.ai).

For more information, refer to [Run a manual sync](/admin/identity-access/scim#run-a-manual-sync).

**Provisioning fails with 409 Conflict 'identity already exists in another scope'**

**Applies to:** Admin

**Cause:** SSO isn't enforced for the user's email domain, or another Mistral Organization already provisioned the user through SCIM.

**Fix:** On **Admin > Access**, require SAML SSO for the user's verified email domain, then retry provisioning. If another Organization provisioned the user, [delete the user through SCIM](/admin/identity-access/scim#delete-a-user) in that Organization, which permanently deletes their account, then provision them in yours. Contact support if you need help to plan the move.

For more information, refer to [Before you start](/admin/identity-access/scim#before-you-start).

### Web search domain filtering

Domain filtering problems occur when your Organization's default action, allowlist, or blocklist removes more or fewer results than you expect, or when a request to the `/v1/web-filters` endpoints fails.

**Web search returns no results after you set up domain filtering**

**Applies to:** Admin

**Cause:** Filtering dropped every result. This is most likely in allowlist mode, when a query has no coverage on your allowed domains.

**Fix:** Add domains to your allowlist, or set `block_by_default: false` while you test.

For more information, refer to [Filtering can leave a search with no results](/admin/identity-access/web-search-domain-filtering#filtering-can-leave-a-search-with-no-results).

**Domain filtering has no effect on web search results**

**Applies to:** Admin

**Cause:** Your Organization has no domain filtering configuration, so no filtering applies.

**Fix:** Call `GET /v1/web-filters/config`. If `block_by_default` is `null`, call `PUT /v1/web-filters/config` to set a default action.

For more information, refer to [The default action and the two lists](/admin/identity-access/web-search-domain-filtering#the-default-action-and-the-two-lists).

**Adding a domain fails with 409 Conflict**

**Applies to:** Admin

**Cause:** The domain is already on the other list. A domain can't be on both lists at once.

**Fix:** Remove the domain from the other list, then add it.

For more information, refer to [The most specific entry wins](/admin/identity-access/web-search-domain-filtering#the-most-specific-entry-wins).

**Adding domains fails with 422 Unprocessable Entity**

**Applies to:** Admin

**Cause:** The value isn't a valid hostname, for example an IP address or a host with no top-level domain. The API also rejects a batch that's empty or holds more than 1000 domains.

**Fix:** Send hostnames such as `example.com`, between 1 and 1000 per request.

For more information, refer to [What you can send](/admin/identity-access/web-search-domain-filtering#what-you-can-send).

**open_url or a website library returns 451 'Unavailable For Legal Reasons'**

**Applies to:** Admin

**Cause:** The domain is on your blocklist, or outside your allowlist.

**Fix:** Remove the domain from your blocklist, or add it to your allowlist.

For more information, refer to [`open_url` and website libraries are refused, not silently dropped](/admin/identity-access/web-search-domain-filtering#open_url-and-website-libraries-are-refused-not-silently-dropped).

**A subdomain is filtered unexpectedly**

**Applies to:** Admin

**Cause:** An entry matches the domain itself and all its subdomains.

**Fix:** Add the subdomain as its own entry on the other list. The most specific entry wins, so the subdomain entry overrides the broader one.

For more information, refer to [Subdomains are included](/admin/identity-access/web-search-domain-filtering#subdomains-are-included).

### Audit logs

Audit log problems occur when a Workflows or managed deployment entry reports a failure, appears late or not at all, or names no user as its actor.

**An audit log entry has outcome set to failure**

**Applies to:** Admin

**Cause:** The operation was refused or didn't complete. The `error` event metadata names the cause, for example `ServiceNameTaken` when the Workspace already has a deployment with that name.

**Fix:** Fix the cause that the `error` metadata names, then retry. If you can't tell what the cause is, contact support with the `deployment_id` or `deployment_name` and the `created_at` time.

For more information, refer to [Understand what gets recorded](/admin/monitor-comply/audit-logs/managed-deployments#understand-what-gets-recorded).

**No Workflows or managed deployment events appear in audit logs**

**Applies to:** Admin

**Cause:** Your Organization isn't on an Enterprise plan. Audit logs are available only on Enterprise plans.

**Fix:** Check your Mistral plan in **Admin Panel › Billing › Subscription**, and move your Organization to an Enterprise plan to record these events.

For more information, refer to [Before you begin](/admin/monitor-comply/audit-logs/workflows#before-you-begin).

**Execution start and end entries are missing from audit logs**

**Applies to:** Admin

**Cause:** The entries for an execution's start and end are written a minute or two after the execution starts or ends.

**Fix:** Wait a few minutes, then refresh the audit logs. If the entries are still missing, contact support with the `execution_id`.

For more information, refer to [What gets recorded](/admin/monitor-comply/audit-logs/workflows#what-gets-recorded).

**An entry has the actor OTHER with no user**

**Applies to:** Admin

**Cause:** The platform records execution ends, scheduled starts, and child workflow starts with the actor `OTHER`.

**Fix:** Use `trigger_type` and `schedule_id` to find what started the execution. For a cancellation, check the earlier entry for the same execution, which names who sent the request.

For more information, refer to [Understanding execution results](/admin/monitor-comply/audit-logs/workflows#understanding-execution-results).

**Resetting an execution records no reset entry**

**Applies to:** Admin

**Cause:** A reset terminates the current run and starts a new run under the same execution ID, and it records no new `started` entry.

**Fix:** Find the `workflow.execution.terminated` entry of the previous run, which has a `reason`.

For more information, refer to [Understanding execution results](/admin/monitor-comply/audit-logs/workflows#understanding-execution-results).
