# Troubleshoot workflows and deployments

Source: /resources/troubleshoot/studio-workflows

> Fix common problems with Studio workflows, apps, managed deployments, connectors, and the Mistral MCP server.

Find your symptom, then follow its fix. For problems that apply to every product, such as API key, billing, and rate limit errors, refer to [Troubleshooting](/resources/troubleshoot).

### Workflows

These problems occur when you build and run workflows, including workflows that call connectors and Model Context Protocol (MCP) tools.

**The workflow fails with ConnectorError: Credential 'x' not found**

**Applies to:** Studio

**Cause:** The named credential doesn't exist for this Connector.

**Fix:** Create the credential in Studio &rsaquo; Connectors &rsaquo; Credentials, or remove `credentials_name` to use the default credential.

For more information, refer to [Pick a credential at execution time (runtime binding)](/studio/workflows/building-workflows/connectors#pick-a-credential-at-execution-time-runtime-binding).

**The workflow fails with 'ConnectorAuthTimeout'**

**Applies to:** Studio

**Cause:** The user didn't complete the OAuth flow within 10 minutes.

**Fix:** Run the workflow again and complete the browser step within 10 minutes.

For more information, refer to [How the fallback OAuth flow works](/studio/workflows/building-workflows/connectors#how-the-fallback-oauth-flow-works).

**The workflow fails with 'ConnectorError: ... requires bearer authentication'**

**Applies to:** Studio

**Cause:** The Connector accepts only bearer authentication and has no stored credential.

**Fix:** Add a bearer credential in Studio before you run the workflow. You can't add bearer authentication while the workflow runs.

For more information, refer to [Prerequisites](/studio/workflows/building-workflows/connectors#prerequisites).

**The workflow fails with 'ConnectorError: Extension bindings reference unknown connectors'**

**Applies to:** Studio

**Cause:** A runtime `ConnectorSlot` names a slot that `@uses_connectors` doesn't declare.

**Fix:** Set `connector_name` to a slot declared on the workflow.

For more information, refer to [Pick a credential at execution time (runtime binding)](/studio/workflows/building-workflows/connectors#pick-a-credential-at-execution-time-runtime-binding).

**No MCP app appears after call_tool()**

**Applies to:** Studio

**Cause:** The slot is missing `allow_mcp_ui=True`, the tool doesn't declare an app-visible `ui://` resource, an agent or a model called the tool indirectly, or the client surface doesn't support workflow MCP apps.

**Fix:** Set `allow_mcp_ui=True` on the slot, call the tool directly through `ConnectorClient.call_tool()`, and check that the tool metadata declares an app-visible `ui://` resource.

For more information, refer to [Surface MCP Apps from Connector tools](/studio/workflows/building-workflows/connectors#surface-mcp-apps-from-connector-tools).

**A workflow execution request returns 404**

**Applies to:** Studio

**Cause:** The worker isn't running, or the workflow name doesn't match.

**Fix:** Start the worker, then check the exact `workflow_identifier`.

For more information, refer to [3. Start the worker](/studio/workflows/quickstarts#n3-start-the-worker).

**Workflows fail with ValueError: 'activity' must be an activity, please decorate it with @workflows.activity**

**Applies to:** Studio

**Cause:** The activity function passed to `execute_activities_in_parallel()` isn't decorated as an activity.

**Fix:** Decorate the activity function with `@workflows.activity()`.

For more information, refer to [execute_activities_in_parallel() function](/studio/workflows/managing-workflows-in-production/concurrency#execute_activities_in_parallel-function).

**Workflows fail with 'ValueError: Must specify one execution pattern'**

**Applies to:** Studio

**Cause:** The parameters of `execute_activities_in_parallel()` are invalid: the call doesn't set exactly one execution pattern.

**Fix:** Pass exactly one of `items`, `get_item_from_prev_item_activity`, or `get_item_from_index_activity`.

For more information, refer to [execute_activities_in_parallel() function](/studio/workflows/managing-workflows-in-production/concurrency#execute_activities_in_parallel-function).

**Workflows fail with 'WorkflowPayloadCompressionException: Payload compression requires installing mistralai[workflow_payload_compression]'**

**Applies to:** Studio

**Cause:** The compression extra isn't installed.

**Fix:** Install the compression extra on every worker and client that encodes or decodes payloads:

```bash
uv add "mistralai[workflow-payload-compression]"
```

For more information, refer to [Prerequisites](/studio/workflows/building-workflows/compression#prerequisites).

### Hardened deployments

These problems occur when a hardened deployment restricts workflow registration to authorized users and service accounts, as it must for on-behalf-of (OBO) workflows.

**A user can't auto-claim a deployment or be added as an owner or a pin**

**Applies to:** Studio

**Cause:** The user doesn't have the `AccessWorkflows` permission in the target workspace.

**Fix:** Ask a workspace administrator for a role with Workflows access in the target workspace.

For more information, refer to [Authorized principals and permissions](/studio/deployments/self-hosted/hardened-workflows#authorized-principals-and-permissions).

**Registration is refused on a hardened deployment**

**Applies to:** Studio

**Cause:** The worker's principal has no matching pin. The deployment can also have no pins at all, which keeps registration closed.

**Fix:** Follow the **Settings** link in the refusal message, and ask the deployment owner or a workspace administrator to authorize the principal. You can also use a different deployment name.

For more information, refer to [Add or remove pins](/studio/deployments/self-hosted/hardened-workflows#add-or-remove-pins).

**OBO workflow registration is refused on an existing unhardened deployment**

**Applies to:** Studio

**Cause:** The deployment isn't eligible for automatic hardening. Automatic hardening applies only to a deployment that you already own, that is unhardened with no pins, and that has no other live worker.

**Fix:** Ask the deployment owner or a workspace administrator to stop the deployment and enable hardening in **Settings**, or use a new deployment name.

For more information, refer to [Enable hardening](/studio/deployments/self-hosted/hardened-workflows#enable-hardening).

### Managed deployments

These problems occur when you deploy a workflow worker with managed deployments.

**The deploy fails with 'No deploy target'**

**Applies to:** Studio

**Cause:** The deploy needs an organization and a workspace, and none are saved.

**Fix:** Run the command on a terminal to pick both. You can also find them with `mistral context show` and pass them with `--organization` and `--workspace` (ID or name).

For more information, refer to [mistral apps deploy](/studio/mistral-cli/cli-reference#mistral-apps-deploy).

/<repo>'">

**Applies to:** Studio

**Cause:** GitHub isn't connected in the console, or the Mistral GitHub App isn't installed on the repository.

**Fix:** Connect GitHub in [Studio › GitHub App settings](https://console.mistral.ai/connectors/github_app), and install the Mistral GitHub App on the repository.

For more information, refer to [Step 3: Install the Mistral GitHub App](/studio/deployments/managed/workflows/getting-started#step-3-install-the-mistral-github-app).

**The deploy fails because the app directory or mistral.json has uncommitted changes**

**Applies to:** Studio

**Cause:** The deploy builds the commit you pushed, not your working tree, so it refuses a checkout with uncommitted or untracked files.

**Fix:** Commit and push everything in the app directory, untracked files included, then deploy again.

For more information, refer to [Step 4: Create the deployment](/studio/deployments/managed/workflows/getting-started#step-4-create-the-deployment).

 is not on any origin branch'">

**Applies to:** Studio

**Cause:** The deploy builds a pushed commit, and the remote repository doesn't have this commit.

**Fix:** Push the commit, then deploy again. If you pushed the commit from another machine, run `git fetch origin` before you deploy.

For more information, refer to [Step 4: Create the deployment](/studio/deployments/managed/workflows/getting-started#step-4-create-the-deployment).

**The CLI prints Unknown subcommand 'deploy' for 'mistral apps'**

**Applies to:** Studio

**Cause:** The `mistral apps deploy` command is rolled out per organization. When the command is off, the CLI hides it and prints the same error as for a command that doesn't exist.

**Fix:** Check the selected organization with `mistral context show`, then check your local flag settings and CLI version. If your organization isn't in the rollout, create the deployment in Studio or through the API.

For more information, refer to [Check that mistral apps deploy is available](/studio/deployments/managed/workflows/getting-started#check-that-mistral-apps-deploy-is-available).

**The worker runs but no workflows appear**

**Applies to:** Studio

**Cause:** The image's `ENTRYPOINT` or `CMD` doesn't start the worker. The platform runs the image as-is.

**Fix:** Set the image's `ENTRYPOINT` or `CMD` to start the worker, as the scaffold's `deploy/docker/Dockerfile.worker` does.

For more information, refer to [Repository requirements](/studio/deployments/managed/workflows/how-it-works#repository-requirements).

**The deployment build fails**

**Applies to:** Studio

**Cause:** The worker image didn't build. Most build failures are plain Docker build or startup failures.

**Fix:** Read the build logs with `mistral apps logs worker --build`, or open the deployment details to read the error. To reproduce the failure, build and run the worker image on your machine.

For more information, refer to [Test a worker image locally](/studio/deployments/managed/workflows/how-it-works#test-a-worker-image-locally).

**Executions land on the wrong worker**

**Applies to:** Studio

**Cause:** Two deployments have the same name, so each one receives executions meant for the other.

**Fix:** Give every deployment a unique name.

For more information, refer to [Step 4: Create the deployment](/studio/deployments/managed/workflows/getting-started#step-4-create-the-deployment).

### Connectors and MCP servers

These problems occur when you build or debug an MCP server, use the Mistral MCP server, connect a Google or Microsoft service, or move to workspace-scoped connectors.

#### MCP servers

These problems occur when you test an MCP server in the Connectors Debugger or connect a client to the Mistral MCP server. An MCP server answers with JSON Remote Procedure Call (JSON-RPC) 2.0 messages.

**The response starts with HTML or isn't valid JSON-RPC**

**Applies to:** Studio

**Cause:** The URL points to a web page, a login page, or a representational state transfer (REST) endpoint, not to the MCP endpoint.

**Fix:** Use the Streamable HTTP MCP endpoint URL, such as a path ending in `/mcp`.

For more information, refer to [Fix the response format](/studio/connectors/debugger#fix-the-response-format).

**The detail panel reports malformed JSON, an empty body, or invalid JSON-RPC**

**Applies to:** Studio

**Cause:** The server response can't be parsed as a valid JSON-RPC 2.0 message.

**Fix:** Return a complete JSON body with `jsonrpc`, `id`, and either `result` or `error`.

For more information, refer to [Fix the response format](/studio/connectors/debugger#fix-the-response-format).

**The response has the wrong content type or a gzip error**

**Applies to:** Studio

**Cause:** The server headers don't match the body.

**Fix:** Set the content type that your MCP transport expects, and set `Content-Encoding: gzip` only for a gzip-encoded body.

For more information, refer to [Fix the content type](/studio/connectors/debugger#fix-the-content-type).

**The request times out, hangs, returns 500, or returns 429**

**Applies to:** Studio

**Cause:** The server might be slow, unavailable, rate limited, or unstable when the client retries.

**Fix:** Check the server logs, timeout settings, retry behavior, and rate limits, and return `Retry-After` with `429` responses.

For more information, refer to [Fix timeouts and server errors](/studio/connectors/debugger#fix-timeouts-and-server-errors).

**Authentication doesn't start after a 401**

**Applies to:** Studio

**Cause:** The server might not return a usable authentication challenge.

**Fix:** Include a valid `WWW-Authenticate` header in the `401` response.

For more information, refer to [Return an authentication challenge](/studio/connectors/debugger#return-an-authentication-challenge).

**Discovery or token exchange fails**

**Applies to:** Studio

**Cause:** The metadata, authorization, or token endpoint might be missing or might reject the Debugger request.

**Fix:** Check the issuer metadata, client registration settings, client credentials, scopes, token endpoint, and redirect URI.

For more information, refer to [Fix discovery and token exchange](/studio/connectors/debugger#fix-discovery-and-token-exchange).

**The MCP server rejects the token right after consent**

**Applies to:** Studio

**Cause:** The MCP server might not accept the issued token, or the token might lack required scopes.

**Fix:** Validate the token on the server side, and check that the same authorization server protects the MCP endpoint.

For more information, refer to [Fix a token rejected after consent](/studio/connectors/debugger#fix-a-token-rejected-after-consent).

**Browser-based validation fails with a cross-origin resource sharing (CORS) error**

**Applies to:** Studio

**Cause:** The MCP server might not allow the Studio origin or the required MCP headers.

**Fix:** Add CORS headers that allow the Studio origin and the MCP request headers.

For more information, refer to [Allow cross-origin requests](/studio/connectors/debugger#allow-cross-origin-requests).

**Session resume fails or the client keeps reinitializing**

**Applies to:** Studio

**Cause:** The server might not return or keep `Mcp-Session-Id`.

**Fix:** Return `Mcp-Session-Id` when required, and keep session state available for later requests.

For more information, refer to [Keep the MCP session](/studio/connectors/debugger#keep-the-mcp-session).

**MCP initialization fails because of capabilities, protocol version, or serverInfo**

**Applies to:** Studio

**Cause:** The `initialize` response might not match the MCP schema, or might advertise unsupported protocol metadata.

**Fix:** Return a valid `initialize` result with a supported protocol version, capabilities, and a correctly shaped `serverInfo` object.

For more information, refer to [Fix the initialize response](/studio/connectors/debugger#fix-the-initialize-response).

**Tool discovery fails or the discovered tools look wrong**

**Applies to:** Studio

**Cause:** Tool names, descriptions, or `inputSchema` values might be invalid, duplicated, too large, or unsafe.

**Fix:** Use unique tool names, concise descriptions, and valid JSON Schema input definitions.

For more information, refer to [Fix tool discovery](/studio/connectors/debugger#fix-tool-discovery).

**Tool calls hang, return huge payloads, isError, or malformed content**

**Applies to:** Studio

**Cause:** The `tools/call` implementation might not return the expected MCP result shape, or might not handle errors consistently.

**Fix:** Return bounded results with valid `content` blocks, and use `isError` for tool-level failures.

For more information, refer to [Fix tool calls](/studio/connectors/debugger#fix-tool-calls).

**Apps, Evaluations, Observability, or Secrets tools are missing from the tool list**

**Applies to:** Studio

**Cause:** The feature is off for your workspace.

**Fix:** Check that the feature is available in Studio, then reconnect the client.

For more information, refer to [What the server exposes](/resources/mcp#what-the-server-exposes).

#### Google and Microsoft sign-in

These problems occur when a user connects a Google or Microsoft service through OAuth 2.0.

**Connecting fails with 'redirect_uri_mismatch'**

**Applies to:** Studio

**Cause:** The authorized redirect URI of the OAuth client doesn't match the callback URI exactly.

**Fix:** Enter the redirect URI exactly as documented, with no trailing slash.

For more information, refer to [4. Create the OAuth client](/studio/connectors/providers/google#n4-create-the-oauth-client).

**Connecting fails with 'org_internal'**

**Applies to:** Studio

**Cause:** The app is `Internal`, and the user is outside your Workspace organization.

**Fix:** Connect with an account in your Workspace organization. Only an `External` app accepts accounts outside your Workspace organization.

For more information, refer to [2. Configure the consent screen](/studio/connectors/providers/google#n2-configure-the-consent-screen).

**Connecting fails with 'access_denied' or 'app hasn't been verified'**

**Applies to:** Studio

**Cause:** The app is `External` with the `Testing` publishing status, and the user isn't a test user.

**Fix:** Add the user in `Google Auth platform` > `Audience` > `Test users`, or click `Publish app` in `Audience` to lift the testing limits.

For more information, refer to [Publishing limits for External apps](/studio/connectors/providers/google#publishing-limits-for-external-apps).

**Connecting fails with 'API has not been used in project'**

**Applies to:** Studio

**Cause:** The API of the service isn't enabled in your Google Cloud project.

**Fix:** Enable the API for that service in `APIs & Services` > `Library`, then try again.

For more information, refer to [1. Enable the APIs](/studio/connectors/providers/google#n1-enable-the-apis).

**Connecting fails with 'AADSTS50011'**

**Applies to:** Studio

**Cause:** The redirect URI of the app registration doesn't match the callback URI.

**Fix:** Enter the redirect URI exactly as documented, with no trailing slash.

For more information, refer to [2. Add the redirect URI](/studio/connectors/providers/microsoft#n2-add-the-redirect-uri).

**Connecting fails with 'AADSTS700016'**

**Applies to:** Studio

**Cause:** Microsoft can't find the application in the tenant.

**Fix:** If you use your own application, connect with an account from the tenant of your app registration.

For more information, refer to [1. Register the application](/studio/connectors/providers/microsoft#n1-register-the-application).

**Connecting fails with 'AADSTS65001'**

**Applies to:** Studio

**Cause:** The user or an administrator hasn't consented to the application.

**Fix:** Grant admin consent, or adjust the user consent settings of your tenant.

For more information, refer to [Set up and validate for your organization](/studio/connectors/providers/microsoft#set-up-and-validate-for-your-organization).

**Connecting fails with 'AADSTS90094' or 'Need admin approval'**

**Applies to:** Studio

**Cause:** The tenant blocks user consent, or a scope requires administrator consent.

**Fix:** Ask a Microsoft Entra administrator to grant admin consent. The administrator signs in during a connector setup and selects `Consent on behalf of your organization`.

For more information, refer to [Set up and validate for your organization](/studio/connectors/providers/microsoft#set-up-and-validate-for-your-organization).

**Connecting fails with 'AADSTS50020'**

**Applies to:** Studio, Vibe

**Cause:** The account isn't a Microsoft Entra ID work or school account. Vibe doesn't support personal accounts.

**Fix:** Connect with a Microsoft Entra ID work or school account.

For more information, refer to [Set up and validate for your organization](/studio/connectors/providers/microsoft#set-up-and-validate-for-your-organization).

**Sign-in fails with 'AADSTS53003' or 'AADSTS50076'**

**Applies to:** Studio

**Cause:** A Conditional Access policy or a multifactor authentication requirement blocked the sign-in.

**Fix:** Review the policy and its exclusions. If the policy requires compliant devices or trusted network locations, configure an exclusion for the connector application.

For more information, refer to [Set up and validate for your organization](/studio/connectors/providers/microsoft#set-up-and-validate-for-your-organization).

**Microsoft Graph calls fail with '401 Unauthorized'**

**Applies to:** Studio, Vibe

**Fix:** Reconnect the account in Vibe to refresh the granted scopes.

For more information, refer to [User consent and approval](/studio/connectors/providers/microsoft#user-consent-and-approval).

**A SharePoint write fails with 'Access denied'**

**Applies to:** Studio

**Cause:** The user lacks the underlying rights, or the tenant requires read-only consent.

**Fix:** Ask your administrator to review the user's rights and the consent settings of the tenant.

For more information, refer to [SharePoint limitations](/studio/connectors/providers/microsoft#sharepoint-limitations).

#### Workspace scoping

These problems occur when workspace scoping isolates private connectors and personal connections in each workspace.

**Cross-workspace connector lookups fail with '404 Not Found'**

**Applies to:** Studio

**Cause:** The request points to a private connector that belongs to another workspace.

**Fix:** Share the connector with the organization, or recreate it in the target workspace.

For more information, refer to [Update private connectors used across workspaces](/studio/connectors/required-changes/workspace-scoping#update-private-connectors-used-across-workspaces).

**Connector calls fail with '401 Unauthorized' ('please authenticate')**

**Applies to:** Studio

**Cause:** No active connection exists for that connector in the current workspace, or a legacy organization-wide fallback credential was retired.

**Fix:** Sign in, or create a workspace-shared connection in the target workspace.

For more information, refer to [What changes and what stays the same](/studio/connectors/required-changes/workspace-scoping#what-changes-and-what-stays-the-same).
