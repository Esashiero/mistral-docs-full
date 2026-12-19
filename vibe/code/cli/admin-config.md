# Admin config

Source: /vibe/code/cli/admin-config

> Distribute models, providers, MCP servers, and tool policies to Vibe Code CLI and VS Code users from the Admin Panel.

Admin config, also called **managed config**, lets Organization and Workspace administrators distribute settings for the Vibe Code CLI and the VS Code extension to all users. You define it once in the Admin Panel, and both clients apply it to users in the Organization or Workspace. Use it to distribute models, providers, Model Context Protocol (MCP) servers, and tool policies without requiring users to edit `config.toml`.

> **Info:**
>
> Admin config is a **distribution mechanism, not a security control**. It applies settings by default and shows them in `/config`, but users who control their local CLI environment can bypass them. Use it to set safe defaults, not to guarantee access rules: anything users must never reach also needs a server-side control, such as API key or Workspace permissions.
>
> When admin config can't be applied, for example because it's invalid, sessions run on the user's local configuration instead. Refer to [What users see](#what-users-see).

Unlike `config.toml`, cloud admin config isn't edited on the user's machine. The CLI fetches it over HTTP and keeps a copy in `~/.vibe/managed_config_cache.json`. For MDM-deployed local policy files, see [Local managed config](#local-managed-config). Vibe never writes admin or local managed config to `config.toml`.

Admin config is available at two scopes:

- **Organization level**: configure it in [Admin Panel › Vibe › Preferences](https://admin.mistral.ai/vibe/preferences). It applies to users in every Workspace that doesn't set its own.
- **Workspace level**: open [Admin Panel › Administration › Workspaces](https://admin.mistral.ai/organization/workspaces), select a Workspace, and open `Settings`. A Workspace can use the Organization-level configuration, replace it with its own, or turn admin config off for its users.

The server doesn't merge the two configurations. Each user receives one, chosen by the user's Workspace:

| Workspace-level configuration | What users in the Workspace receive |
|---|---|
| Not set, or set to inherit | The Organization-level configuration |
| Enabled | The Workspace-level configuration only. Settings defined only at the Organization level don't apply. |
| Disabled | No admin config, even when the Organization has one |

### Minimum client versions

Support for admin config starts with these client versions:

| Client | Minimum version |
|---|---|
| **Vibe Code CLI** | `2.24.2` |
| **VS Code extension** | `1.16` |

Earlier clients don't request admin config or apply its settings. Upgrade every client before you distribute an admin config.

### How it works

1. In [Admin Panel › Vibe › Preferences](https://admin.mistral.ai/vibe/preferences), or in a Workspace's `Settings`, enter a TOML configuration under `Vibe Code Clients managed config`.
2. The CLI calls the managed-config endpoint with the user's Mistral credentials (account sign-in or API key). A session starts on the copy the CLI already holds, and waits for the endpoint, a few seconds at most, only when there's no copy. The CLI checks for changes every 10 minutes in the background. `/reload` fetches it right away.
3. If admin config is enabled, its values take precedence over every other configuration source. The session follows them from its first message: starting agent, connectors, MCP servers, and tools. A change reaches open sessions at their next turn.

### Permissions

Managing admin config requires the `manage_code_config` role-based access control (RBAC) permission at the Organization scope. Organization administrators can delegate admin config management without granting full administrator access.

Workspace administrators can manage the configuration of their own Workspace.

### Enable the feature

> **Warning:**
>
> Validate your configuration in a test Organization before you distribute it to all users.

### Activation by deployment type

The activation process depends on the deployment type:

| Deployment | How to activate |
|---|---|
| **Serverless** | No activation needed. The feature is available to every Organization. |
| **Dedicated (private cloud)** | Contact your account team. Mistral enables the feature flag when available or sets its value in the deployment configuration. |
| **Self-hosted** | Contact your account team to request activation through the Helm chart. This option is available on request. |

> **Info:**
>
> Dedicated and self-hosted deployments require `/whoami` to return the correct Vibe and API domains. To check the domains and the admin config endpoint, refer to [Check that a deployment serves admin config](#check-that-a-deployment-serves-admin-config).

### Check that a deployment serves admin config

If users in a dedicated or self-hosted deployment don't receive admin config, check the two authenticated endpoints that the client needs to reach:

- `<console_base_url>/api/vibe/whoami` returns the tenant's Vibe and API domains in `vibe_base` and `api_base`.
- `<vibe_base_url>/api/v1/code/managed-config` returns the admin config response. The client derives `vibe_base_url` from the `vibe_base` value that `/whoami` returns.

Set the URLs for the user's deployment, make sure `MISTRAL_API_KEY` is available in the environment, and run both requests from the user's environment:

```bash
CONSOLE_BASE_URL="https://console.mistral.ai"
VIBE_BASE_URL="https://chat.mistral.ai"

curl --silent --show-error --fail-with-body \
  --header "Authorization: Bearer ${MISTRAL_API_KEY}" \
  "${CONSOLE_BASE_URL}/api/vibe/whoami"

curl --silent --show-error --fail-with-body \
  --header "Authorization: Bearer ${MISTRAL_API_KEY}" \
  "${VIBE_BASE_URL}/api/v1/code/managed-config"
```

For dedicated and self-hosted deployments, replace both URL values with the deployment's console and Vibe origins.

If both requests return a successful HTTP status, check the domains: the `/whoami` response must contain the expected `vibe_base` and `api_base` origins. The client stores a valid `vibe_base` value as `vibe_base_url` in the user's `config.toml` and uses it to build the managed-config URL.

| Result | What to do |
|---|---|
| Either request fails to connect | Check the deployment's DNS, TLS, and network configuration. If the endpoint remains unavailable, contact your account team or Mistral support. |
| Either request returns `401` or `403` | Verify the user's API key and access. |
| `/whoami` returns an incorrect domain | Contact Mistral support to correct the server configuration. |
| The `/whoami` response is correct, but the client doesn't fetch admin config | Investigate the Vibe Code client. |

### Local managed config

If you manage developer machines with MDM, or run Vibe offline or behind a custom gateway, you can also deploy read-only managed files directly to each machine's platform managed directory:

| Operating system | Directory |
|---|---|
| macOS | `/Library/Application Support/MistralVibe/` |
| Linux | `/etc/mistral-vibe/` |
| Windows | `%ProgramData%\MistralVibe\` |

Vibe loads these files from the managed directory for every session, regardless of whether the working directory is trusted:

- **`managed_config.toml`**: enforced configuration that sits right below cloud admin config and above approval policies, agent settings, CLI flags, environment variables, and project and user configs. Settings it defines open read-only in `/config`.
- **`hooks.toml` and `hooks.d/*.toml`**: managed [hooks](/vibe/code/cli/hooks) that run before project, user, and plugin hooks, can't be shadowed by duplicate hook names, and appear read-only in `/hooks`.

Managed files must be readable by every user (for example, `644`). Vibe refuses symbolic links and Windows directory junctions in the managed path. On Windows, `%ProgramData%\MistralVibe\` and its managed files must be owned by `SYSTEM`, `Administrators`, or `TrustedInstaller` without write or replace permissions for non-admin local users. Vibe ignores any managed file it can't trust, read, or parse, reporting it as a config issue rather than blocking startup.

### Precedence

Admin config is the **highest-priority** layer, followed by local managed config (`managed_config.toml`). Both take precedence over approval policies, agent settings, command-line flags, environment variables, and both project and user configs:

```txt
admin config  >  local managed config  >  approval policy  >  agent settings  >  CLI flags  >  VIBE_* env vars  >  project config.toml  >  user config.toml  >  user config.d/*.toml
```

This precedence means the values that administrators set take effect for users by default, without them needing to update their own `config.toml`.

### What administrators can set

Admin config accepts most of the same keys as [`config.toml`](/vibe/code/cli/configuration), for example:

- Active model, models, and providers.
- MCP servers, and whether users can use MCP servers at all.
- Whether users can auto-approve every tool call.
- Connectors, and enabled/disabled tools, agents, and skills.
- The starting agent and approval policy.
- Telemetry, update check, and notification toggles.

```toml
active_model = "mistral-large-4-0"
enable_update_checks = false
disabled_tools = ["bash"]
```

> **Warning:**
>
> A `[[providers]]` entry replaces the built-in provider with the same name entirely. Don't redefine the built-in `mistral` provider unless you set every field it needs, including `backend = "mistral"` and an `api_base` that ends with `/v1`.

A top-level `auto_compact_threshold` applies only to models that don't set their own, and Mistral Large 4 and Mistral's model catalog set their own. To apply one value to every model, add a `[[models]]` entry for each model, with its `name`, `provider`, and `auto_compact_threshold`:

```toml
[[models]]
name = "mistral-large-4-0"
provider = "mistral"
auto_compact_threshold = 200000
```

### Enforce enterprise defaults

A common use is giving everyone in the organization ready-to-use models. Instead of each user manually setting up providers and models, administrators distribute the right model and provider once, pointed at your enterprise endpoint with the correct backend, base URL, and headers. Users get a working setup on first launch, with nothing to configure.

```toml
active_model = "mistral-large-enterprise"

[[providers]]
name = "acme-enterprise"
backend = "mistral"
api_base = "https://mistral.acme.internal/v1"
api_key_env_var = "ACME_MISTRAL_API_KEY"
api_style = "openai"

[providers.extra_headers]
"x-acme-tenant" = "engineering"

[[models]]
name = "mistral-large-2411"
provider = "acme-enterprise"
alias = "mistral-large-enterprise"
```

Here the model `mistral-large-2411` is served through the `acme-enterprise` provider, exposed to users under the alias `mistral-large-enterprise`, which is set as the active model. The credential is still supplied locally via the `ACME_MISTRAL_API_KEY` environment variable.

### Restrict selectable models

Use the top-level `allowed_models` key to limit which models users can select. It takes a list of patterns. Each pattern matches the model's canonical API name: the `name` field of a `[[models]]` preset or a built-in model ID. This is the model name sent to the inference API, so giving a model a different `alias` doesn't change what patterns match. Patterns also filter the models of Mistral's model catalog, which users see by default.

Patterns support three matching modes:

| Pattern mode | Example |
|---|---|
| Exact name | `"mistral-large-latest"` |
| Glob | `"mistral-vibe-cli-*"` |
| Regular expression, prefixed with `re:` | `"re:^mistral-(large\|medium)-"` |

When the list contains at least one pattern, only matching models are selectable in the model picker. This restriction applies to both the Vibe Code CLI and the VS Code extension. An empty or missing list has no effect.

```toml
active_model = "mistral-large-enterprise"
allowed_models = ["mistral-vibe-cli-*"]

[[models]]
name = "mistral-vibe-cli-latest"
provider = "mistral"
alias = "mistral-large-enterprise"
```

Combine `allowed_models` with the models you distribute: ship the `[[models]]` presets users need, and filter out every other model.

> **Warning:**
>
> If no configured model matches `allowed_models`, the CLI rejects the entire admin config. Every pattern should match at least one distributed or built-in model name. `allowed_models` restricts which models the Vibe Code clients offer and run. It doesn't restrict API access: enforce access at the provider or API key level to limit which models a user can reach.

### Block MCP servers

An empty `mcp_servers` list in admin config doesn't remove the servers users add themselves. To block MCP servers, set `enable_mcp` to `false`:

```toml
enable_mcp = false
```

With `enable_mcp = false`, the Vibe Code clients:

- Refuse to add, remove, enable, or disable MCP servers, for example with `vibe mcp` or `/mcp`.
- Refuse to sign in to or out of OAuth MCP servers.
- Load no tools from MCP servers, including servers provided by plugins.

Users who try one of these actions see a message that their administrator disabled MCP servers. The clients enforce this setting, so like the rest of admin config, it isn't a security boundary. [Connectors](/vibe/code/cli/connectors) have a separate setting, `enable_connectors`.

### Block connectors

To block every [connector](/vibe/code/cli/connectors), including the built-in web search, set `enable_connectors` to `false`:

```toml
enable_connectors = false
```

To block one connector, add a `[[connectors]]` entry with the connector's name, as listed in `/connectors`:

```toml
[[connectors]]
name = "web_search"
disabled = true
```

To block only some of a connector's tools, list them in the entry's `disabled_tools`, without the connector prefix:

```toml
[[connectors]]
name = "web_search"
disabled_tools = ["open_url"]
```

In the top-level `enabled_tools` and `disabled_tools` keys and in `[tools.<tool_name>]` blocks, a connector tool is named `connector_<connector>_<tool>`:

```toml
disabled_tools = ["connector_web_search_*"]

[tools.connector_web_search_open_url]
permission = "ask"
```

> **Warning:**
>
> Session logs show connector tools as `connector_<connector>.<tool>`, with a dot, for example `connector_web_search.open_url`. Rules written with the dot match no tool. Use the underscore form, `connector_web_search_open_url`.

Native web search and local page fetching have their own built-in tool names. Setting `enable_connectors = false` disables native `web_search` (unless `[tools.web_search]` sets an explicit `permission`), or you can disable it directly with `disabled_tools = ["web_search"]` or `[tools.web_search]` `permission = "never"`. However, `enable_connectors = false` doesn't disable local `web_fetch`: turn off page fetching with `[tools.web_fetch]` `source = "off"` (or by disabling `connector_web_search_open_url` while `source` is `"auto"`). See [Web search and fetch](/vibe/code/cli/configuration-reference#web-search-and-fetch).

### Set the starting agent and approval policy

Set `default_agent` to choose the agent every session starts in, and `default_approval_policy` to choose its [approval policy](/vibe/code/safety-approvals-permissions#approval-policies). Set `enabled_agents` or `disabled_agents` to limit the agents and approval policies users can switch to. Both lists take name patterns: exact names, globs, or regular expressions prefixed with `re:`.

```toml
default_approval_policy = "ask"
disabled_agents = ["auto-approve"]
```

An `enabled_agents` list that names agents but no approval policy allows only the `ask` policy, so list the policies users can choose too. An admin config list that matches no agent and no policy, for example because of a typo, allows only the `default` agent and the `ask` policy. For the other exceptions, refer to [`enabled_agents`](/vibe/code/cli/configuration-reference#top-level-keys).

Sessions never run in an agent or approval policy the admin config excludes. If a user asks for one, for example with `--agent` or `--approval-policy`, the session starts in another one instead, and Vibe shows a notice.

### Block auto-approve

To stop users from skipping approval prompts with the auto-approve mode, set `enable_auto_approve` to `false`:

```toml
enable_auto_approve = false
```

With `enable_auto_approve = false`, the Vibe Code CLI:

- Hides the `auto-approve` approval policy. A session whose `--approval-policy` or `default_approval_policy` names it starts in another policy instead, as for any [policy the admin config excludes](#set-the-starting-agent-and-approval-policy).
- Ignores `--auto-approve` and `--yolo`, and shows a warning that approval prompts stay on. It also ignores `bypass_tool_permissions = true`.

[Per-tool permissions](/vibe/code/safety-approvals-permissions#set-per-tool-permissions) still apply: a tool set to `always` in `[tools.<tool_name>]`, or a command in its `allowlist`, still runs without approval. Like the rest of admin config, this setting isn't a security boundary.

### Pin the sign-in console

To make users sign in to your organization's console, set the `VIBE_CUSTOM_CONSOLE_URL` environment variable on their machines, to a URL or a domain:

```bash
export VIBE_CUSTOM_CONSOLE_URL="console.acme.internal"
```

Browser sign-in in the CLI and the VS Code extension then uses that console, and users can't change it. Signing in with an API key stays available.

### Secrets

Admin config never contains literal secrets. Credential fields must reference an environment variable (for example, `api_key_env_var = "MISTRAL_API_KEY"`), never the key itself. Literal API keys, tokens, or passwords are rejected on the server.

### What users see

When admin config is active, users in the Vibe Code CLI notice the following:

- Admin-managed settings are read-only in `/config`: users can't edit or reset them. The settings editor's **Where it's set** panel lists the administrator as a source.
- There is no startup banner or global indicator.
- Starting a session waits for admin config, a few seconds at most, only when the CLI holds no copy. The CLI never writes admin config to the local `config.toml`.
- If the fetch fails, the session uses the last admin config received in the past 7 days, or runs without admin config.
- Admin config changes reach open sessions at their next turn, within about 10 minutes, or right away after `/reload`. Settings the administrator removed stop applying, and tools, connectors, MCP servers, or agents it disables go away. A new starting agent applies from the next session.
- If the CLI can't find Mistral credentials, it skips cloud admin config.
- If the admin config can't be applied, the CLI tries the last admin config it received, then falls back to the user's local configuration, with no admin config at all. It shows: `Your administrator-managed configuration could not be applied: <reason>`. This happens when the admin config is invalid or doesn't fit the user's setup, for example a `[[models]]` entry whose `provider` isn't defined, or a `system_prompt_id` the user's project doesn't provide.

### Stop applying admin config

To stop applying admin config, **submit an empty configuration**. Users who can't reach the managed-config endpoint keep the last configuration they received for up to 7 days.

### Fix delivery by deployment type

Fixes reach each deployment type differently:

| Deployment | How fixes are delivered |
|---|---|
| **Serverless** | Mistral includes the fix in a platform release. |
| **Dedicated** | Request a redeployment of the dedicated instance. |
| **Self-hosted** | Update to a self-hosted release. For critical issues, contact Mistral support to discuss a hotfix. |
