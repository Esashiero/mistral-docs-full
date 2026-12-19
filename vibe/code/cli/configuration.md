# Configuration

Source: /vibe/code/cli/configuration

> Find, open, and validate the config.toml files of the Vibe Code CLI, and set agents, models, MCP servers, skills, tools, and hooks.

The Vibe Code CLI is configured through a **`config.toml` file**. This page explains where the file lives, how to open it, and the most common settings you'll touch.

> **Info:**
>
> For an exhaustive list of every key in `config.toml` and the agent-definition files, see the [Configuration reference](/vibe/code/cli/configuration-reference).

### Configuration file locations

The CLI merges these user and project configuration files:

1. **Project-level**: the closest `.vibe/config.toml`, found by walking up from the working directory, without going past your home directory.
2. **User-level**: `~/.vibe/config.toml`, with optional read-only fragments in `~/.vibe/config.d/*.toml`.

Project settings override the same user settings, and anything the project file doesn't set comes from the user file. Project configuration is loaded only when its folder is [trusted](/vibe/code/safety-approvals-permissions#trusted-folders).

To split a large user configuration (such as providers, models, or MCP servers) into separate files, place `.toml` fragments in `~/.vibe/config.d/`. Vibe merges them in file-name order below `~/.vibe/config.toml`, so anything in `config.toml` wins. Fragments are read-only and user-level only (there is no project `.vibe/config.d/`): Vibe never writes to `config.d/`.

`/config` saves a change to the file the setting's value comes from, or to the user file for a default value. Use **Save to** in the settings editor to save to the project file or to the current session only. The editor warns you when a higher layer, such as the project file, would keep your saved value from taking effect.

### Open your configuration file

Open `~/.vibe/config.toml` with your default editor:

```bash
# macOS
open ~/.vibe/config.toml

# Linux
xdg-open ~/.vibe/config.toml

# Windows (PowerShell)
Invoke-Item ~\.vibe\config.toml
```

You can also edit settings from inside a session with the `/config` slash command. It opens a full-screen settings page that groups settings by theme, shows where each value comes from, and edits the selected setting in place. Press `/` to search every setting by name or description.

### Check your configuration

At startup, Vibe warns about settings it doesn't use, such as a misspelled key, and suggests the right name. To refuse to start instead, for example in CI, set `strict_config = true` or `VIBE_STRICT_CONFIG=1`.

To validate `config.toml` in your editor, `vibe config schema` prints a JSON schema of every setting.

### Vibe home directory

By default, the CLI stores its configuration and state in `~/.vibe/`. Override the location with the `VIBE_HOME` environment variable:

```bash
export VIBE_HOME="/path/to/custom/vibe/home"
```

`VIBE_HOME` affects the location of:

- `config.toml`: main configuration.
- `config.d/`: optional read-only configuration fragments (`*.toml`).
- `.env`: API keys and provider credentials.
- `agents/`: custom agent profiles.
- `prompts/`: custom system prompts.
- `skills/`: custom skills.
- `plugins/`: user-level [plugins](/vibe/code/cli/plugins).
- `logs/`: session and application logs.

Vibe no longer loads custom Python tools from `~/.vibe/tools/` or `./.vibe/tools/`, and shows a warning at startup for each file there. To keep a tool, ask Vibe to turn it into a [skill](/vibe/code/cli/skills).

### Working directory

Use `--workdir` to point the CLI at a project that is not your current directory:

```bash
vibe --workdir /path/to/project
```

Use `--add-dir` to give the agent access to an extra directory for a single session. Repeat the flag for several directories. Vibe trusts each directory for the session, loads its `AGENTS.md` and `.vibe/` configuration, and lets the agent read and edit files there without the outside-workdir prompt.

### Common configuration sections

`config.toml` accepts many top-level keys and table sections. The most common ones are listed here, each one linking to a dedicated page.

#### Default agent and approval policy

Set the default agent and approval policy:

```toml
default_agent = "default"
default_approval_policy = "ask"
```

Both apply to interactive and programmatic sessions. When unset, Vibe uses the `default` agent and the `accept-edits` approval policy. See [Agents](/vibe/code/cli/agents) and [Approval policies](/vibe/code/safety-approvals-permissions#approval-policies).

#### Providers and models

Define provider presets, model presets, and the active model. With a Mistral API key or sign-in, `/model` lists the models Mistral offers for your plan, from Mistral's model catalog. It groups models by where they come from: your organization's admin configuration, the model catalog, then your own configuration. When the catalog lists no model, for example with `enable_model_catalog = false`, Vibe offers its built-in model instead.

The following chat-capable models are available through Mistral's API (la Plateforme). Use the **model ID** as the `name` value in a `[[models]]` block with `provider = "mistral"`, then select it with `/model` or `active_model`:

| Model | Model ID | Best for |
|---|---|---|
| Mistral Large 4 | `mistral-large-4-0` | Flagship reasoning and code |
| Z.ai GLM 5.3 | `zai-glm-5-3` | Advanced reasoning and code |
| Z.ai GLM 5.3 Flash | `zai-glm-5-3-flash` | Fast multimodal reasoning and code |
| Mistral Medium 3.5 | `mistral-medium-latest` | Balanced reasoning and code |

When you haven't picked a model, Vibe uses the model the catalog recommends, or the built-in Mistral Large 4 without the catalog. Mistral Medium 3.5 isn't built in and isn't included in Free or Pro plans: on Team or Enterprise plans without the catalog, define it under `[[models]]` to use it. On your own Mistral server without a model catalog, `/model` lists the server's chat models that support function calling, and Vibe picks one of them by default. If no eligible models remain and the server doesn't serve Mistral Large 4, set `enable_builtin_models = false` and define the models it serves under `[[models]]`.

You can also pin a specific version by using its versioned model ID instead of a `-latest` alias (for example, `mistral-medium-3-5` instead of `mistral-medium-latest`). See the [models overview](/models) for all available versions.

To use a model through a third-party provider such as OpenRouter, define a custom provider and model preset:

```toml
active_model = "ml4-openrouter"

[[providers]]
name = "openrouter"
api_base = "https://openrouter.ai/api/v1"
api_key_env_var = "OPENROUTER_API_KEY"
api_style = "openai"
backend = "generic"

[[models]]
name = "mistralai/mistral-large-4-0"
provider = "openrouter"
alias = "ml4-openrouter"
```

See [API keys and profiles](/vibe/code/cli/api-keys-profiles).

Third-party model servers must report token usage in streamed replies (`stream_options.include_usage`). For a model Vibe doesn't know, set `max_context_length` in its preset. See [Models](/vibe/code/cli/configuration-reference#models-models).

#### MCP servers

Add Model Context Protocol servers under `mcp_servers`. See [MCP servers](/vibe/code/cli/mcp-servers).

#### Skills

Enable, disable, or add skill paths:

```toml
skill_paths = ["/path/to/custom/skills"]
enabled_skills = ["code-review", "test-*"]
disabled_skills = ["experimental-*"]
```

`enabled_skills` and `disabled_skills` interact as follows:

- If `enabled_skills` is **set and non-empty**, only skills whose name matches a pattern in that list are available.
- Otherwise, every discovered skill is available, minus any skill whose name matches a pattern in `disabled_skills`.

See [Skills](/vibe/code/cli/skills).

#### Tool permissions and filters

Restrict which tools the agent can use:

```toml
enabled_tools = ["serena_*"]
disabled_tools = ["bash"]
```

Tool filters support **exact names**, **glob patterns**, and **regex** with the `re:` prefix. Per-tool permissions can also be set in `[tools.<tool_name>]` blocks. See [Safety, approvals, and permissions](/vibe/code/safety-approvals-permissions#per-tool-permissions).

To refuse file and shell access outside the working directory instead of asking each time, set `outside_workdir = "deny"`. See [Access outside the working directory](/vibe/code/safety-approvals-permissions#access-outside-the-working-directory).

#### Hooks

Run your own shell commands at points in a session, such as before or after tool calls, before or after each turn or model call, or when a session starts or ends, to gate, audit, or rewrite agent behavior. Declare hooks in a separate `hooks.toml` file. See [Hooks](/vibe/code/cli/hooks).

#### Update and telemetry settings

Control update checks, notifications, and telemetry:

```toml
enable_update_checks = true
enable_notifications = true
enable_telemetry = true
```

| Setting | Default | Details |
|---|---|---|
| `enable_update_checks` | `true` | Vibe checks for a new release once a day and offers to install it at the next launch. **We strongly recommend keeping this enabled** so you always run the latest fixes. You can also run `vibe update` at any time. |
| `enable_notifications` | `true` | Rings the terminal bell and updates the terminal title when Vibe finishes a task or needs your input (for example, when an approval prompt is waiting) while the terminal isn't focused. Your terminal may show this as a system notification. |
| `enable_telemetry` | `true` | Sends anonymous usage and error telemetry to Mistral. Used to improve the product (crash diagnostics, feature usage, performance). No prompts, file contents, or model outputs are sent. Disable if you require an offline-only setup. A project `.vibe/config.toml` or an agent file can turn it off, but not back on. When your Mistral provider's `api_base` is outside `mistral.ai`, as with a self-hosted deployment, Vibe never sends crash reports to Mistral. |

#### Corporate certificate authorities

By default, Vibe validates HTTPS certificates against both the operating system trust store and its bundled certificate roots. If your organization installs its certificate authority (CA) in the operating system trust store, Vibe works behind its proxies without extra setup. To trust only the bundled roots, turn the system store off:

```toml
enable_system_trust_store = false
```

This setting also applies to `vibe update`, so updates work behind TLS-inspecting proxies. Vibe also loads the certificates in the `SSL_CERT_FILE` and `SSL_CERT_DIR` environment variables as additional trust anchors. To configure a proxy and certificates from inside a session, run `/proxy-setup`.

#### Client certificates

If a gateway or server only admits known clients through mutual TLS (mTLS), point Vibe at your PEM client certificate, and at its private key when it's in a separate file. Use absolute paths; `~` is allowed:

```toml
client_cert = "~/certs/vibe.pem"
client_key = "~/certs/vibe.key"
```

Vibe presents the certificate when a model provider, an MCP server, or a Mistral service asks for one. For an encrypted key, set the passphrase in the `VIBE_CLIENT_KEY_PASSPHRASE` environment variable. You can also set the paths with `VIBE_CLIENT_CERT` and `VIBE_CLIENT_KEY`. Vibe doesn't read PKCS#12 bundles or certificates from the OS keychain: convert them to PEM first.

### Admin-managed configuration

Your Organization or Workspace administrators can distribute a Vibe Code CLI configuration from the Admin Panel, or deploy a read-only local `managed_config.toml` file through MDM. Both take precedence over command-line flags, environment variables, and the project and user `config.toml` files. See [Admin config](/vibe/code/cli/admin-config) and [Local managed config](/vibe/code/cli/admin-config#local-managed-config).

When admin or local managed config is active:

- Enforced settings are read-only in `/config`: you can't edit or reset them. The settings editor's **Where it's set** panel lists `your administrator` for cloud admin config and `managed config` for a local `managed_config.toml` file.
- Sessions follow enforced settings from their first message. The CLI never writes admin or local managed config to your local `config.toml`.
- If cloud admin config can't be applied, for example because it's invalid or doesn't fit your project, the session runs on your local configuration instead and shows: `Your administrator-managed configuration could not be applied: <reason>`. If a local `managed_config.toml` file can't be trusted, read, or parsed, Vibe ignores it and reports a startup config issue.

### Configuration precedence

When the same setting is defined in multiple places, the CLI applies them in this order, from **highest to lowest priority**:

1. **Admin config**, when your Organization or Workspace provides one. See [Admin config](/vibe/code/cli/admin-config).
2. **Local managed config** (`managed_config.toml`), when deployed by MDM. See [Local managed config](/vibe/code/cli/admin-config#local-managed-config).
3. **The active approval policy**, which decides which tool calls run without asking. See [Approval policies](/vibe/code/safety-approvals-permissions#approval-policies).
4. **The active agent's settings**, from its agent file. See [Agents](/vibe/code/cli/agents).
5. **Command-line flags** (for example, `--enabled-tools`) and changes saved to the current session from `/config`.
6. **`VIBE_<KEY>` environment variables**, which override the config key of the same name (for example, `VIBE_ACTIVE_MODEL`).
7. **Project** `.vibe/config.toml`.
8. **User** `~/.vibe/config.toml`.
9. **User config fragments** (`~/.vibe/config.d/*.toml`), merged in file-name order.
