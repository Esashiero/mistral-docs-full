# Troubleshoot Vibe

Source: /resources/troubleshoot/vibe

> Fix Vibe Code CLI admin config, sign-in, and plugin problems, Vibe Code Web session and GitHub access problems, and custom connector errors in Vibe Work.

Find your symptom, then follow its fix. For problems that apply to every product, such as API key, billing, and rate limit errors, refer to [Troubleshooting](/resources/troubleshoot).

### Vibe Code CLI admin config and sign-in

These problems occur when the Vibe Code CLI signs in or fetches admin config.

**Users in dedicated or self-hosted deployments don't receive admin config**

**Applies to:** Vibe Code

**Cause:** The client can't reach the `/whoami` endpoint or the managed-config endpoint, or `/whoami` doesn't return the correct Vibe and API domains.

**Fix:** Run both endpoint requests from the user's environment with the user's API key, and check that the `/whoami` response contains the expected `vibe_base` and `api_base` origins. If `/whoami` returns an incorrect domain, contact Mistral support to correct the server configuration.

For more information, refer to [Check that a deployment serves admin config](/vibe/code/cli/admin-config#check-that-a-deployment-serves-admin-config).

**After sign-in, requests stop going through your API proxy**

**Applies to:** Vibe Code

**Cause:** Sign-in replaces the provider's `api_base` with the one that `/whoami` returns, so requests no longer go to a proxy that uses another URL.

**Fix:** Set `preserve_api_base = true` on the provider to keep its configured `api_base`.

For more information, refer to [Providers (`[[providers]]`)](/vibe/code/cli/configuration-reference#providers-providers).

### Vibe Code CLI plugins

These problems occur when the Vibe Code CLI loads plugins and their components.

**The plugin doesn't appear in /plugins**

**Applies to:** Vibe Code

**Cause:** Vibe doesn't list the plugin for one of these reasons:

- The session started before you created the plugin.
- The plugin is in a project that isn't trusted.
- The plugin is turned off.

**Fix:** Run `/reload-plugins`, check that the working directory is a [trusted folder](/vibe/code/safety-approvals-permissions#trusted-folders), and check that the plugin isn't in `disabled_plugins`. A plugin that sets `"defaultEnabled": false` also needs its name in `enabled_plugins`.

For more information, refer to [Turn plugins on or off](/vibe/code/cli/plugins#turn-plugins-on-or-off).

**A plugin file appears under Not loaded**

**Applies to:** Vibe Code

**Cause:** Vibe couldn't load that plugin or component, or loaded it with a warning, such as an unknown field it ignored. Common causes for a whole plugin are:

- A `$schema` other than the 1.0.0 URL.
- A `name` with uppercase letters or `--`.
- A reserved namespace.
- Two plugins with the same name in the same scope.
- Two plugins with the same namespace.

**Fix:** Fix the reason that appears next to the file, then run `/reload-plugins`.

For more information, refer to [Manage plugins in a session](/vibe/code/cli/plugins#manage-plugins-in-a-session).

**A plugin's knowledge, subagents, or libraries don't load**

**Applies to:** Vibe Code

**Cause:** `plugin.json` has no `ai.mistral.vibe` extension, or the extension is invalid, for example because `schemaVersion` is missing.

**Fix:** Add a valid `ai.mistral.vibe` extension to `plugin.json`, then run `/reload-plugins`.

For more information, refer to [Vibe extension](/vibe/code/cli/plugins#vibe-extension).

**Vibe rejects a plugin subagent file**

**Applies to:** Vibe Code

**Cause:** The file uses a camelCase key, such as `schemaVersion`, or an unknown key. Plugin subagent files use snake_case keys, such as `schema_version` and `agent_type`.

**Fix:** Rename each camelCase key to its snake_case form, and remove unknown keys.

For more information, refer to [Subagents](/vibe/code/cli/plugins#subagents).

**A plugin MCP server doesn't start**

**Applies to:** Vibe Code

**Cause:** The plugin's Model Context Protocol (MCP) server breaks a rule for `command`, `cwd`, or `mcp.json`, or an MCP server in `config.toml` uses the same name.

**Fix:** Make `command` a bare executable name or a path that starts with `./`, and make `cwd` start with `./`, `${PLUGIN_ROOT}`, or `${PLUGIN_DATA}`: Vibe rejects absolute paths and `.`. Check that `mcp.json` has the exact 1.0.0 `$schema` and only `mcpServers`, and that no MCP server in `config.toml` uses the same name.

For more information, refer to [MCP servers](/vibe/code/cli/plugins#mcp-servers).

### Vibe on the web

These problems occur in Vibe Code Web sessions and with custom MCP connectors in Vibe Work.

**A session looks stuck**

**Applies to:** Vibe Code

**Cause:** The agent asked a question and is waiting for your reply, the session reached a duration or inactivity limit, or the session lost access to GitHub.

**Fix:** If the session shows **Waiting for input**, reply to the agent's question. If the session timed out, start a new session. If it lost GitHub access, update the Mistral GitHub App in GitHub.

For more information, refer to [Active states](/vibe/code/web/limits-and-lifecycle#active-states).

**Cloning the repository is slow or fails**

**Applies to:** Vibe Code

**Cause:** Large repositories take longer to clone.

**Fix:** If cloning fails, retry, or scope the task to a smaller repository or branch.

For more information, refer to [Repository checkout](/vibe/code/web/sessions#repository-checkout).

**Project commands fail in the sandbox**

**Applies to:** Vibe Code

**Cause:** Vibe Code Web runs in a cloud sandbox, not on your machine. The [sandbox environment](/vibe/code/web/sandbox-environment) might not have local services, operating system-specific tooling, GPUs, or private dependencies that your project requires.

**Fix:** Run tasks that require local files, local services, local secrets, unsupported runtimes, or hardware-specific dependencies with the Vibe Code CLI or the VS Code extension.

For more information, refer to [What persists](/vibe/code/web/limits-and-lifecycle#what-persists).

**Vibe Code Web loses access to your GitHub repositories**

**Applies to:** Vibe Code

**Cause:** Revoking access in GitHub stops new Vibe Code Web sessions from reaching the affected repositories.

**Fix:** Open your [GitHub installation settings](https://github.com/settings/installations) and update the Mistral GitHub App to give it access to the repositories again.

For more information, refer to [Manage and revoke access](/vibe/code/web/github-repositories-permissions#manage-and-revoke-access).

**Vibe Code Web can't reach an organization's repositories**

**Applies to:** Vibe Code

**Cause:** Organization owners might need to approve the Mistral GitHub App installation before members can use Vibe Code Web on organization repositories.

**Fix:** Check whether an organization owner has approved the Mistral GitHub App installation. If approval is pending, ask an organization owner, who can manage the installation from the organization's GitHub App settings.

For more information, refer to [Common access issues](/vibe/code/web/github-repositories-permissions#common-access-issues).

**A repository doesn't appear when you set up a project**

**Applies to:** Vibe Code

**Cause:** The Mistral GitHub App is installed, but the repository isn't selected in the installation.

**Fix:** Open the App configuration in GitHub and add the repository to the selected list.

For more information, refer to [Common access issues](/vibe/code/web/github-repositories-permissions#common-access-issues).

**A repository from a different GitHub owner can't be added to a project**

**Applies to:** Vibe Code

**Cause:** A project includes repositories from a single GitHub owner.

**Fix:** Create a separate project for the other owner.

For more information, refer to [Common access issues](/vibe/code/web/github-repositories-permissions#common-access-issues).

**An inactive session can't be resumed**

**Applies to:** Vibe Code

**Cause:** After the sandbox is deprovisioned at session end, a session can't be resumed.

**Fix:** Start a new session to continue.

For more information, refer to [What persists](/vibe/code/web/limits-and-lifecycle#what-persists).

**The error 'MCP connection requires additional information or is invalid' appears**

**Applies to:** Vibe Work

**Fix:** Test the server's endpoint path, its Hypertext Transfer Protocol Secure (HTTPS) access with a valid TLS certificate, its authentication, and its response to the MCP `initialize` handshake, for example with the MCP Inspector or `curl`. An error response or a timeout indicates a configuration issue on the server side.

For more information, refer to [Test a custom MCP server](/vibe/work/web/connectors/mcp-connectors#test-a-custom-mcp-server).
