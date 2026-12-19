# Configuration reference

Source: /vibe/code/cli/configuration-reference

> Look up every key accepted by config.toml and agent files, from providers and models to MCP servers, tool permissions and sensitive files.

An exhaustive index of every key accepted by `config.toml` and the agent-definition files. Keys are grouped by section, each linking to the page that explains the concept in depth. Use this as a lookup; use [Configuration](/vibe/code/cli/configuration) to learn how the file works.

### Top-level keys

All keys live at the root of `config.toml` unless noted.

| Key | Type | Default | Description |
|---|---|---|---|
| `default_agent` | string | `"default"` | Agent used when you don't pass `--agent`, in interactive and programmatic sessions. An approval policy name, such as `"ask"`, sets `default_approval_policy` instead. See [Agents](/vibe/code/cli/agents) |
| `default_approval_policy` | string | `"accept-edits"` | Approval policy used when you don't pass `--approval-policy`, whatever the agent: `ask`, `accept-edits`, `smart-approve`, or `auto-approve`. Applies in interactive and programmatic sessions. See [Approval policies](/vibe/code/safety-approvals-permissions#approval-policies) |
| `active_model` | string |  | Model alias currently in use. Set to a `[[models]]` `alias` or a built-in model ID |
| `allowed_models` | array&lt;string&gt; |  | Allow-list of model name patterns (exact, glob, or `re:` regex), matched against the model names sent to the inference API, not their aliases. When non-empty, only matching models are selectable |
| `compaction_model` | table |  | Model that summarizes the conversation during `/compact` and automatic compaction, at its own thinking level. Must use the active model's provider; otherwise Vibe warns and uses the active model. Defaults to the active model |
| `auto_compact_threshold` | number |  | Token count that triggers automatic compaction for models that don't set their own. A model's own `auto_compact_threshold` always wins, including the one built into Mistral Large 4 and the ones Mistral's model catalog sets. Must be positive and fit the model's context window. When unset, Vibe derives it from each model's context window |
| `compaction_max_output_tokens` | number | `0` | Output token cap for compaction requests, on any provider. Vibe keeps it within the compaction model's maximum output and the room its context window leaves. `0` sends a cap only to providers that require one |
| `compaction_reasoning_limit_tokens` | number | `32000` | Approximate reasoning tokens after which Vibe abandons the first compaction request for a shorter fallback request. `0` disables the limit |
| `agent_max_output_tokens` | number | `0` | Output token cap for agent and subagent requests, on any provider. Vibe keeps it within the model's maximum output and the room its context window leaves. `0` sends a cap only to providers that require one |
| `output_limit_retries` | number | `6` | Number of times per turn Vibe discards an answer cut off at the output token limit and asks for it again, with feedback asking for a shorter response. `0` ends the turn on the first cut-off answer |
| `vision_model` | table |  | Vision-capable model that describes attached images when the active model doesn't support images. Defaults to any vision-capable model on the provider of the active model. Set it to use a model from another provider |
| `enabled_agents` | array&lt;string&gt; |  | Allow-list of agent and approval policy name patterns. When non-empty, only matching agents and policies are available, with these exceptions: a list that matches agents but no policy allows only the `ask` policy, and a list that matches both agents and policies also keeps the `default` agent. A list in your own config that matches no agent and no policy changes nothing, while an [admin](/vibe/code/cli/admin-config#set-the-starting-agent-and-approval-policy) list that matches nothing allows only the `default` agent and the `ask` policy |
| `disabled_agents` | array&lt;string&gt; |  | Deny-list of agent and approval policy name patterns, applied when `enabled_agents` is empty |
| `agent_paths` | array&lt;string&gt; |  | Extra directories to discover custom agents from |
| `system_prompt_id` | string | `"cli"` | System prompt to use. Set it to the name of a Markdown file in `~/.vibe/prompts/` or `.vibe/prompts/`, without the `.md` extension |
| `title_prompt_id` | string | `"session_title"` | Prompt used to generate session titles. Resolved like `system_prompt_id` |
| `skill_paths` | array&lt;string&gt; |  | Extra directories to discover skills from. See [Skills](/vibe/code/cli/skills) |
| `enabled_skills` | array&lt;string&gt; |  | Allow-list of skill name patterns (exact, glob, or `re:` regex). When non-empty, only matching skills load |
| `disabled_skills` | array&lt;string&gt; |  | Deny-list of skill name patterns, applied when `enabled_skills` is empty |
| `disabled_plugins` | array&lt;string&gt; |  | Names of installed plugins to turn off. A disabled plugin stays installed but adds nothing to sessions. See [Turn plugins on or off](/vibe/code/cli/plugins#turn-plugins-on-or-off) |
| `enabled_plugins` | array&lt;string&gt; |  | Names of installed plugins to turn on, such as off-by-default plugins. See [Plugins](/vibe/code/cli/plugins) |
| `enabled_tools` | array&lt;string&gt; |  | Allow-list of tool name patterns. See [Safety, approvals, and permissions](/vibe/code/safety-approvals-permissions#per-tool-permissions) |
| `disabled_tools` | array&lt;string&gt; |  | Deny-list of tool name patterns, applied after `enabled_tools` |
| `outside_workdir` | string | `"ask"` | `"ask"` prompts before a file or shell tool reaches outside the working directory. `"deny"` refuses the call, and the agent keeps working. See [Access outside the working directory](/vibe/code/safety-approvals-permissions#access-outside-the-working-directory) |
| `approval_timeout_seconds` | number |  | Seconds an unanswered approval prompt waits before Vibe denies the call and the agent keeps working. When unset, `300` under `smart-approve` and no timeout under other policies. A value you set applies under every policy, and `0` turns the timeout off. See [Unanswered approval prompts](/vibe/code/safety-approvals-permissions#unanswered-approval-prompts) |
| `enable_mcp` | boolean | `true` | Allows MCP servers. When `false`, Vibe blocks adding, removing, enabling, signing in to, and loading tools from MCP servers, including servers provided by plugins. See [Admin config](/vibe/code/cli/admin-config#block-mcp-servers) |
| `enable_connectors` | boolean | `true` | Allows [connectors](/vibe/code/cli/connectors), including the built-in web search. See [Block connectors](/vibe/code/cli/admin-config#block-connectors) |
| `enable_auto_approve` | boolean | `true` | Allows the auto-approve mode. When `false`, Vibe hides the `auto-approve` approval policy, and ignores `--auto-approve`, `--yolo`, and `bypass_tool_permissions`. Per-tool permissions still apply. Meant for [admin config](/vibe/code/cli/admin-config#block-auto-approve) |
| `enable_subagents` | boolean | `true` | Lets the agent delegate work to subagents. See [Agents](/vibe/code/cli/agents#custom-subagents) |
| `max_subagents` | number | `32` | Maximum number of subagents alive at once. Past this limit, Vibe closes the subagent that has waited longest to make room |
| `max_concurrent_subagents` | number | `32` | Maximum number of subagents running at the same time |
| `enable_background_processes` | boolean | `true` | Lets the agent run commands in the background. When `false`, commands run to completion in the foreground. On macOS and Linux, what a shell command starts with `&` stops when the command exits |
| `enable_update_checks` | boolean | `true` | Checks once a day for a new release and offers to install it |
| `enable_notifications` | boolean | `true` | Rings the terminal bell and updates the terminal title when Vibe finishes or needs your input while the terminal isn't focused |
| `keep_awake` | boolean | `false` | Keeps the computer from going to sleep while a turn runs or waits for your approval or answer. The display can still sleep, and closing the lid still puts the computer to sleep. Works on macOS, Linux, and Windows |
| `enable_telemetry` | boolean | `true` | Sends anonymous usage and error telemetry to Mistral. Disable for offline-only setups. A project config or agent file can turn it off, but not back on |
| `enable_system_trust_store` | boolean | `true` | Validates HTTPS certificates against the operating system trust store as well as Vibe's bundled roots. Set to `false` to trust only the bundled roots. See [Corporate certificate authorities](/vibe/code/cli/configuration#corporate-certificate-authorities) |
| `client_cert` | string |  | Absolute path (`~` allowed) to a PEM client certificate that Vibe presents to servers that require one (mutual TLS). The file can also hold the private key. See [Client certificates](/vibe/code/cli/configuration#client-certificates) |
| `client_key` | string |  | Absolute path to the PEM private key of `client_cert`, when `client_cert` doesn't hold it |
| `client_key_passphrase` | string |  | Passphrase of an encrypted `client_key`. Prefer the `VIBE_CLIENT_KEY_PASSPHRASE` environment variable to writing it in a file |
| `max_goal_token_budget` | number |  | Highest token budget a [`/goal`](/vibe/code/cli/work-with-cli#work-toward-a-goal) can set. A goal set without a budget gets this one. When unset, goals can have any budget or none |
| `api_stream_idle_timeout` | number | `300` | Seconds of silence, once the model starts answering, before Vibe treats the response as stalled and retries it |
| `ask_confirmation_on_exit` | boolean | `true` | Asks for a second `Ctrl+D` before quitting. `Ctrl+C` always asks |
| `autocopy_to_clipboard` | boolean | `true` | Copies text to the clipboard when you release a mouse selection |
| `enable_mouse_capture` | boolean | `true` | Captures the mouse for clicks, scrolling, and selection. Set to `false` to select and copy with your terminal instead. See [Select and copy text](/vibe/code/cli/terminal-support#select-and-copy-text) |
| `show_dangerous_directory_warning` | boolean | `true` | Warns at startup when Vibe runs in a risky folder, such as your home directory |
| `show_thinking_nodes` | boolean | `true` | Shows the model's reasoning in the chat, as a collapsible "Thought" row |
| `enable_file_autocomplete` | boolean | `true` | Suggests files as you type an `@` mention. When `false`, Vibe also skips building the file index in the background |
| `file_watcher_for_autocomplete` | boolean | `true` | Refreshes `@` file suggestions and picks up new or edited skills when files change. When `false`, Vibe builds the file index once without watching the filesystem |
| `cursor_blink` | boolean | `true` | Blinks the input cursor. Set to `false` for a steady cursor |
| `vim_keybindings` | boolean | `false` | Edits the prompt with vim Normal, Insert, and Visual modes. The input starts in Insert mode, and `Escape` switches to Normal mode |
| `enable_sticky_prompt` | boolean | `true` | Pins the prompt of the current exchange at the top of the chat while you scroll. Click it to scroll back to it |
| `enable_user_hints` | boolean | `true` | Shows an occasional tip about a CLI shortcut or command while a long turn runs |
| `collapse_turn_details` | boolean | `false` | Once a turn's final answer arrives, folds its intermediate messages, reasoning, and tool calls into one **Worked for** group above the answer. Click the group or press `Ctrl+O` to expand it |
| `disable_selection_animation` | boolean | `false` | Turns off the short animation that plays when you copy a selection |
| `enable_pr_monitoring` | boolean | `true` | Tracks the pull requests and merge requests of the session with `gh` or `glab`, shows their status on the [status rail](/vibe/code/cli/work-with-cli#status-rail), and lists them in `/pr` |
| `theme` | string | `"auto"` | Terminal theme. `auto` follows the terminal background or the OS light or dark preference. `mistral-dark` and `mistral-light` use the Mistral brand palette. Change it with `/theme` |
| `show_subagent_status_list` | boolean | `true` | Shows the subagents on the [status rail](/vibe/code/cli/work-with-cli#status-rail) above the prompt |
| `worktree_limit` | number | `15` | Maximum number of recent Vibe-managed git worktrees kept locally |
| `worktree_copy_on_write` | boolean | `true` | macOS, and Linux file systems with copy-on-write such as Btrfs and XFS. Creates new worktrees of a trusted repository from a template checkout, so they take less disk space and are created faster. Sets `extensions.worktreeConfig` in the repository's `.git/config` |
| `log_level` | string | `"WARNING"` | Log level for `~/.vibe/logs/vibe.log`: `DEBUG`, `INFO`, `WARNING`, `ERROR`, or `CRITICAL`. Change it with `/log-level` |
| `strict_config` | boolean | `false` | Refuses to start when the configuration has settings Vibe doesn't use, such as misspelled keys. See [Check your configuration](/vibe/code/cli/configuration#check-your-configuration) |
| `experimental_enable_mistral_mcp_connector` | boolean | `false` | Experimental. Adds the built-in Mistral MCP connector and its tools to [connectors](/vibe/code/cli/connectors) |
| `enable_model_catalog` | boolean | `true` | Lists the models Mistral offers for your plan, from Mistral's model catalog, when you use a Mistral API key or sign-in. Your `[[models]]` presets still override their settings. A self-hosted or private cloud server without a catalog lists its chat models that support function calling instead. Set to `false` to keep only the built-in model |
| `enable_builtin_models` | boolean | `true` | Offers the built-in model, Mistral Large 4, when the model catalog lists none. Set to `false` for a self-hosted Mistral deployment that doesn't serve it, and define its models under `[[models]]`. |
| `[[providers]]` | table array |  | Provider presets. Fields listed below. See [API keys and profiles](/vibe/code/cli/api-keys-profiles) |
| `[[models]]` | table array |  | Model presets. Fields listed below. See [API keys and profiles](/vibe/code/cli/api-keys-profiles) |
| `[[mcp_servers]]` | table array |  | MCP server definitions. Fields listed below. See [MCP servers](/vibe/code/cli/mcp-servers) |
| `[utility_models]` | table |  | Models for background tasks such as the smart approve classifier and session titles. Fields listed below |
| `[session_logging]` | table |  | Session storage settings. Fields listed below |

`compaction_prompt_id`, `displayed_workdir`, `context_warnings`, `raise_on_compaction_failure`, `include_model_info`, `include_prompt_detail`, `api_connect_timeout`, `api_write_timeout`, and `api_pool_timeout` are deprecated. Vibe still accepts them in existing files, but they have no effect, and it warns when your config sets `compaction_prompt_id`. `enable_auto_update` has been removed (ignored without warning in existing files): use `enable_update_checks`. Vibe also ignores `experimental_enable_pr_monitoring` and `experimental_enable_pr_discovery`: use `enable_pr_monitoring`. Vibe no longer loads custom Python tools, and removes `tool_paths` from `config.toml` at startup. `installed_agents` has no effect: Vibe no longer has agents to install.

### Providers (`[[providers]]`)

One `[[providers]]` table per provider preset.

| Key | Type | Default | Description |
|---|---|---|---|
| `name` | string | Required | Provider preset identifier, referenced by a `[[models]]` `provider` |
| `api_base` | string | Required | Base URL for the provider's API |
| `api_key_env_var` | string |  | Environment variable name holding the API key. Secrets must use this form in admin config |
| `credential_command` | array&lt;string&gt; |  | Command, as a list of arguments run without a shell, that prints the provider's token on stdout. Replaces `api_key_env_var`. Vibe runs it again when the provider refuses the token, so a short-lived token refreshes without a restart |
| `api_style` | string | `"openai"` | API style: `"openai"`, `"openai-responses"`, `"reasoning"`, `"anthropic"`, or `"vertex-anthropic"` |
| `backend` | string | `"generic"` | Backend type: `"generic"` or `"mistral"` |
| `region` | string |  | Google Cloud region for Vertex AI (`api_style = "vertex-anthropic"`). Requires `project_id` |
| `project_id` | string |  | Google Cloud project for Vertex AI (`api_style = "vertex-anthropic"`) |
| `preserve_api_base` | boolean | `false` | Keeps the configured `api_base` when sign-in or `/reload` would replace it with the one your deployment advertises. Use it when you reach the API through a proxy. |
| `tool_result_images` | boolean | `false` | Sends the images that tools return, such as a PNG opened with `read_file` or an MCP screenshot, to the model in the tool result. Set to `true` for an OpenAI-compatible Chat Completions endpoint that accepts them; otherwise the model sees `[Image]` in their place. Providers with `backend = "mistral"` always send them |
| `[providers.extra_headers]` | table |  | Subtable of extra HTTP headers, for example `"x-acme-tenant" = "engineering"` |
| `[providers.env_http_headers]` | table |  | Subtable mapping HTTP header names to environment variable names read when a session opens, for example `"x-project-id" = "MISTRAL_PROJECT_ID"`. Unset, empty, or invalid values are omitted; a set value overrides a same-named `extra_headers` entry (case-insensitive) |

### Models (`[[models]]`)

One `[[models]]` table per model preset.

| Key | Type | Default | Description |
|---|---|---|---|
| `name` | string | Required | Model ID, for example `mistral-medium-latest` |
| `provider` | string | Required | References a `[[providers]]` `name` |
| `alias` | string | `name` | Local alias used by `active_model`. Defaults to `name` when omitted |
| `display_name` | string | `alias` | Label shown in the model picker. Falls back to `alias` when unset |
| `temperature` | number | `1.0` | Sampling temperature |
| `top_p` | number |  | Nucleus sampling, between `0` (excluded) and `1`. Unset leaves the provider's default |
| `max_output_tokens` | number |  | The model's maximum output tokens. Providers that require an output limit, such as Anthropic, receive it as the cap unless `agent_max_output_tokens` or `compaction_max_output_tokens` is set |
| `input_price` | number |  | Per-million input token cost, used for `/status`, `--max-price`, and `/goal` estimated cost and cost budgets |
| `output_price` | number |  | Per-million output token cost, used for `/status`, `--max-price`, and `/goal` estimated cost and cost budgets |
| `cached_input_price` | number |  | Per-million cached input token cost. Omit to bill cached input at `input_price` |
| `thinking` | string |  | Default thinking level for the model: `off`, `low`, `medium`, `high`, `xhigh`, `max`, or a level from `thinking_levels`. When unset, see `thinking_levels` |
| `thinking_levels` | array&lt;string&gt; |  | Thinking levels `/thinking` offers for this model, lowest first. Can include levels specific to the provider, such as `["low", "turbo"]`. When omitted, the model's known levels. When `thinking` is unset, a model with its own levels starts on `high`, and other models on their lowest level |
| `supports_images` | boolean |  | Whether the model is vision-capable. When `true`, you can `@`-mention images |
| `max_context_length` | number |  | Context window in tokens. Drives automatic compaction |
| `max_images` | number |  | Most images one request can hold. Past it, Vibe replaces the oldest images with a short note. Overrides the count Vibe knows for the model. If neither the model nor the route specifies a limit, Vibe allows 100 images per request on Anthropic-format routes and 8 on other routes |
| `auto_compact_threshold` | number |  | Token count that triggers automatic compaction. Overrides the top-level `auto_compact_threshold` and the default, derived from `max_context_length` |

When these fields are unset, Vibe takes them from the provider or from its list of known models. For an unknown model, it assumes a 262,144-token context window and shows a warning. To override fields such as prices on a built-in or Mistral model catalog entry without redefining it, add a partial `[[models]]` table with only its `alias` and the fields you want to set.

### Utility models (`[utility_models]`)

Models for background tasks, one key per task. Each value is the `alias` of a `[[models]]` preset, or `"active"` to use the session's model. When a key is unset, Vibe uses a small, fast Mistral model if your Mistral provider serves one, and the session's model otherwise. If an alias doesn't match a configured model, or `allowed_models` excludes it, Vibe shows a warning and uses that automatic selection instead.

| Key | Type | Default | Description |
|---|---|---|---|
| `smart_approve` | string | Automatic | Model that classifies tool calls for the `smart-approve` approval policy. See [Choose the smart approve model](/vibe/code/safety-approvals-permissions#choose-the-smart-approve-model) |
| `title` | string | Automatic | Model that generates session titles |

### Session logging (`[session_logging]`)

Controls where Vibe saves sessions. `--continue`, `--resume`, and `/resume` need saved sessions. See [Work with the CLI](/vibe/code/cli/work-with-cli#continue-or-resume-sessions).

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | boolean | `true` | Saves sessions to disk |
| `save_dir` | string | `~/.vibe/logs/session` | Directory where sessions are saved |
| `generate_titles` | boolean | `true` | Generates session titles in the background. When `false`, Vibe shows the first message instead |

### MCP servers (`[[mcp_servers]]`)

One `[[mcp_servers]]` table per server. Required fields depend on the `transport` (`http`, `streamable-http`, or `stdio`).

| Key | Type | Default | Description |
|---|---|---|---|
| `name` | string | Required | Short alias; prefixes this server's tool names |
| `transport` | string | Required | One of `http`, `streamable-http`, or `stdio` |
| `url` | string |  | Base URL for HTTP transports |
| `command` | string |  | Command for the stdio transport |
| `args` | array&lt;string&gt; |  | Arguments for the stdio transport |
| `env` | table |  | Environment variables passed to the stdio process |
| `prompt` | string |  | What the server is for, in the words you use to ask for it. Tool search matches it, and the agent sees it once it finds one of the server's tools |
| `startup_timeout_sec` | number | `10` | Seconds to wait for the server to start |
| `tool_timeout_sec` | number | `60` | Seconds to wait for a tool call to complete |
| `disabled` | boolean | `false` | Hides all tools from this server. `/mcp` toggles it |
| `disabled_tools` | array&lt;string&gt; |  | Tool names, without the server prefix, to hide from this server |
| `[mcp_servers.auth]` | table |  | Authentication for HTTP transports. Fields listed below |

The `[mcp_servers.auth]` table sets how Vibe authenticates to an HTTP server:

| Key | Type | Default | Description |
|---|---|---|---|
| `type` | string | `"static"` | `"static"` for headers or an API key, `"oauth"` for browser sign-in |
| `headers` | table |  | `static` only. Extra HTTP headers |
| `api_key_env` | string |  | `static` only. Env var holding the API key. Distinct from providers' `api_key_env_var` |
| `api_key_header` | string | `"Authorization"` | `static` only. Header name to set with the API key |
| `api_key_format` | string | `"Bearer {token}"` | `static` only. Format string for the header value |
| `scopes` | array&lt;string&gt; |  | `oauth` only. OAuth scopes to request. Omit it or leave it empty to accept the server's default. Add `offline_access` if the server needs it to issue refresh tokens |
| `client_id` | string |  | `oauth` only. Pre-registered public client ID, with `http://127.0.0.1:<redirect_port>/callback` as its redirect URI. Can't be combined with `client_metadata_url`. Without either, Vibe registers a client dynamically |
| `client_metadata_url` | string |  | `oauth` only. HTTPS URL of a client metadata document, with a path other than `/`. The document must list `http://127.0.0.1:<redirect_port>/callback` in `redirect_uris`. Used only if the server advertises `client_id_metadata_document_supported`; otherwise Vibe registers a client dynamically. Can't be combined with `client_id` |
| `redirect_port` | integer | `47823` | `oauth` only. Local port for the sign-in callback, from `1024` to `65535`. Change it if `47823` is already in use |

Vibe still accepts `headers`, `api_key_env`, `api_key_header`, and `api_key_format` at the top level of `[[mcp_servers]]` and treats them as static authentication.

### Connectors (`[[connectors]]`)

One `[[connectors]]` table per [connector](/vibe/code/cli/connectors) you want to change. `/connectors` writes these entries when you enable or disable a connector or tool.

| Key | Type | Default | Description |
|---|---|---|---|
| `name` | string | Required | Connector name, as listed in `/connectors` (for example, `web_search`) |
| `disabled` | boolean | `false` | Hides all tools from this connector |
| `disabled_tools` | array&lt;string&gt; |  | Tool names, without the connector prefix, to hide from this connector |

### Per-tool permissions (`[tools.<tool_name>]`)

`<tool_name>` is a built-in tool (`read_file`, `bash`, etc.), an MCP tool named `{server_name}_{tool_name}`, or a connector tool named `connector_{connector_name}_{tool_name}`. One block per tool.

| Key | Type | Default | Description |
|---|---|---|---|
| `permission` | string |  | `"always"` to auto-allow the tool, `"ask"` to prompt before use, `"never"` to block it |
| `allowlist` | array&lt;string&gt; | Read-only commands for `bash` | Allowed without approval. For `bash`, command prefixes such as `["git status", "pnpm test"]`. For `read_file`, `write_file`, and `edit`, globs matched against absolute paths, such as `["/home/me/project/docs/*"]`. Replaces the default list |
| `allowlist_extra` | array&lt;string&gt; |  | Allowed without approval, on top of `allowlist` or the default list. **Always allow** saves approvals here |
| `denylist` | array&lt;string&gt; | Interactive commands for `bash` | Always denied. For `bash`, command prefixes such as `["rm -rf"]`. For `read_file`, `write_file`, and `edit`, globs matched against absolute paths. Replaces the default list |
| `sensitive_patterns` | array&lt;string&gt; | `["**/.env", "**/.env.*", "**/.env~", "**/.envrc", "**/.envrc.*", "**/.envrc~"]` for file tools; `["sudo"]` for `bash` and `windows_shell` | Asks for approval on a matching file or command, even when `permission = "always"`. Setting this list **replaces** the defaults. See [Sensitive file protection](#sensitive-file-protection-sensitive_patterns) |
| `sensitive_file_patterns` | array&lt;string&gt; | Same `.env` globs as the file tools | Shell tools only. Asks for approval before a shell command reads a matching file, even when the command is allowlisted. `[]` turns the check off. See [Sensitive file protection](#sensitive-file-protection-sensitive_patterns) |
| `outside_workdir` | string | Top-level `outside_workdir` | `"ask"` or `"deny"` for this tool's access outside the working directory. Overrides the top-level setting |
| `default_timeout` | number |  | Shell tools only. Default command timeout, in seconds. Without `max_timeout_seconds`, at most `300` |
| `max_timeout_seconds` | number |  | Shell tools only. Longest command timeout the agent can request, in seconds. Set it together with `default_timeout` |

### Web search and fetch

Vibe includes native `web_search` (backed by Mistral's Conversations API) and a hardened local `web_fetch` tool with SSRF protection, DNS pinning, and origin-scoped approvals.

Configure native web search under `[tools.web_search]`:

| Key | Type | Default | Description |
|---|---|---|---|
| `permission` | string | `"always"` | `"always"`, `"ask"`, or `"never"`. Set to `"ask"` to prompt before each search, or `"never"` (or `disabled_tools = ["web_search"]`) to disable it |
| `timeout` | integer | `120` | HTTP timeout for search requests, in seconds |
| `model` | string | `"mistral-medium-latest"` | Mistral model used to run web search |

Configure page fetching under `[tools.web_fetch]`:

| Key | Type | Default | Description |
|---|---|---|---|
| `source` | string | `"auto"` | Which fetch tool to expose: `"auto"` (uses the `web_search` connector's `open_url` when ready, otherwise local `web_fetch`), `"local"`, `"connector"`, or `"off"`. When `source = "auto"`, disabling `connector_web_search_open_url` also disables local `web_fetch`; set `source = "local"` to keep local fetching |
| `permission` | string | `"ask"` | `"ask"`, `"always"`, or `"never"` |
| `allowed_domains` | array&lt;string&gt; | `[]` | Optional domain allow-list (`example.com`, `*.example.com`, or `**.example.com` for apex and subdomains) |
| `denied_domains` | array&lt;string&gt; | `[]` | Domain deny-list. Always takes precedence over `allowed_domains` and `allowlist` |
| `private_hosts` | array&lt;string&gt; | `[]` | Hostname patterns or CIDRs permitted to resolve to private or internal IP addresses |
| `allow_loopback` | boolean | `false` | Allows fetching loopback addresses (`127.0.0.0/8`, `::1`, `localhost`) |
| `allowed_ports` | array&lt;integer&gt; | `[80, 443]` | TCP ports permitted for local `web_fetch` requests |
| `timeout_seconds` | integer | `30` | Wall-clock timeout in seconds, from `1` to `120` |
| `max_download_bytes` | integer | `10000000` | Maximum decompressed download size in bytes, from `1000000` (1 MB) to `50000000` (50 MB) |

### Sensitive file protection (`sensitive_patterns`)

`sensitive_patterns` makes Vibe ask for approval before a tool uses a sensitive file or runs a sensitive command, even when the tool's `permission` is `"always"`. Each approval covers one file for the rest of the session. Approving one sensitive file doesn't approve the others.

Patterns match differently depending on the tool:

- `read_file`, `write_file`, `edit`: patterns are globs matched **case-insensitively against the resolved absolute file path**, for example `"**/.env"` or `"**/secrets/**"`.
- `bash`, `windows_shell`: patterns match the **first token of the command only** (default `["sudo"]`), so they cannot distinguish subcommands such as `git commit` from `git status`. On Windows, shell patterns are matched with alias resolution.

Shell tools also check the files a command reads against their `sensitive_file_patterns`, the `.env` globs by default. A command such as `cat .env` asks for approval even when `cat` is allowlisted. When Vibe can't tell which files a command reads, for example with variables, recursive reads, or `sh -c`, the approval covers only that exact command.

> **Warning:**
>
> Setting `sensitive_patterns` **replaces** the built-in defaults instead of adding to them. To keep the default protection for `.env` and `.envrc` files, include the six defaults in your list, as in the following example.

The following configuration keeps the defaults and adds a `secrets` directory:

```toml
[tools.read_file]
sensitive_patterns = ["**/.env", "**/.env.*", "**/.env~", "**/.envrc", "**/.envrc.*", "**/.envrc~", "**/secrets/**"]
```

Each tool has its own list. Set `sensitive_patterns` separately for `read_file`, `write_file`, and `edit`. The agent searches files through the shell, so searches follow the shell tool's `sensitive_file_patterns`.

#### Evaluation order

For file-based tools, Vibe evaluates permissions in this order:

1. Scratchpad: always allowed
2. `denylist`: always denied
3. `allowlist`: always allowed (takes precedence over `sensitive_patterns`)
4. `sensitive_patterns`: ask
5. Outside the working directory: ask (or deny, per `outside_workdir`)
6. Otherwise: the tool's default `permission`

#### Limitations

`sensitive_patterns` asks for approval. It doesn't block access, so keep these limits in mind:

- Only the `denylist` blocks access. To enforce a hard block, run Vibe in a sandbox.
- The `sensitive_patterns` of the file tools don't apply to shell tools, which use their own `sensitive_file_patterns`. A script or program the agent runs can still read any file.
- A session approval with a wildcard can also cover reads of sensitive files.
- `--yolo` and `bypass_tool_permissions` skip every approval prompt, including these ones. To prevent this, [block auto-approve](/vibe/code/cli/admin-config#block-auto-approve) in the admin configuration.

#### Example admin configuration

To apply the same patterns to every user, set them in the [admin configuration](/vibe/code/cli/admin-config). The following example keeps the defaults and adds custom patterns for each tool:

```toml
[tools.read_file]
sensitive_patterns = ["**/.env", "**/.env.*", "**/.env~", "**/.envrc", "**/.envrc.*", "**/.envrc~", "**/secrets/**", "**/*.pem"]

[tools.write_file]
sensitive_patterns = ["**/.env", "**/.env.*", "**/.env~", "**/.envrc", "**/.envrc.*", "**/.envrc~", "**/secrets/**", "**/*.pem"]

[tools.edit]
sensitive_patterns = ["**/.env", "**/.env.*", "**/.env~", "**/.envrc", "**/.envrc.*", "**/.envrc~", "**/secrets/**", "**/*.pem"]

[tools.bash]
sensitive_patterns = ["sudo"]
sensitive_file_patterns = ["**/.env", "**/.env.*", "**/.env~", "**/.envrc", "**/.envrc.*", "**/.envrc~", "**/secrets/**", "**/*.pem"]
```

### Agent definition files

These keys live in `~/.vibe/agents/<name>.toml` or `./.vibe/agents/<name>.toml`, **not in `config.toml`**. They define custom agents and subagents. An agent file can also set these top-level keys to override the global config for that agent: `active_model`, `thinking`, `models`, `providers`, `allowed_models`, `compaction_model`, `vision_model`, `auto_compact_threshold`, `enabled_tools`, `disabled_tools`, `enabled_skills`, `disabled_skills`, `skill_paths`, `system_prompt_id`, and `system_prompt_behavior`. In `[tools.*]` blocks, it can set `permission` to `"ask"` or `"never"`, and the shell timeouts. Vibe ignores the other config keys in an agent file, such as `safety` or `bypass_tool_permissions`, and reports each one as a config issue, because the [approval policy](/vibe/code/safety-approvals-permissions#approval-policies) decides what runs without asking. Subagent files keep their `[tools.*]` rules, which can only make the subagent stricter than the session.

| Key | Type | Default | Description |
|---|---|---|---|
| `agent_type` | string | `"agent"` | `"agent"` (user-facing, selectable via `--agent`) or `"subagent"` (delegation-only) |
| `display_name` | string |  | Human-readable label |
| `description` | string |  | Free-text description. Required for subagents |
| `instructions` | string |  | Prompt text written inline. For an agent, appended after the system prompt. For a subagent, replaces the `system_prompt_id` prompt |
| `system_prompt_id` | string |  | Names a Markdown prompt file in `./.vibe/prompts/` (trusted folders only) or `~/.vibe/prompts/`, without the `.md` extension |
| `active_model` | string |  | Model alias for this agent or subagent (same key as global config) |
| `thinking` | string |  | Thinking level the agent's model runs at. Requires `active_model`. Vibe ignores a level the model doesn't offer and reports it as a config issue |
| `enabled_tools` | array&lt;string&gt; |  | Tool allow-list for this agent |
| `disabled_tools` | array&lt;string&gt; |  | Tool deny-list for this agent |

See [Agents](/vibe/code/cli/agents) for the built-in agent and full examples.

### Environment variables

Not `config.toml` keys, but part of the configuration model. See [Configuration precedence](/vibe/code/cli/configuration#configuration-precedence) for where `VIBE_<KEY>` variables sit.

| Variable | Purpose |
|---|---|
| `VIBE_HOME` | Overrides the `~/.vibe/` home directory for all state (config, prompts, agents, skills, logs) |
| `VIBE_<KEY>` | Overrides the top-level config key `<key>`, for example `VIBE_ACTIVE_MODEL`. Use `__` for nested keys. Vibe ignores and logs a value it can't parse |
| `VIBE_STRICT_CONFIG` | Set to `1` for the same effect as `strict_config = true` |
| `VIBE_TERMINAL_KEY` | Names the terminal that `--continue` follows. Set it to an empty value to ignore the terminal. See [Continue or resume sessions](/vibe/code/cli/work-with-cli#continue-or-resume-sessions) |
| `VIBE_TOKEN_STORE` | Where Vibe stores Mistral OIDC and MCP OAuth tokens: `keyring`, `file` (`~/.vibe/`), or `memory` (discarded when Vibe exits). When unset, Vibe uses the OS keyring, or the file store on headless hosts without a keyring backend. For Mistral OIDC tokens, Vibe also falls back to the file store on macOS over SSH when the Keychain is locked or unavailable. On Windows, the keyring holds only an encryption key for OIDC tokens, while the encrypted tokens live in `~/.vibe/oidc_tokens.sealed.json`. See [Sign in to OAuth servers](/vibe/code/cli/mcp-servers#sign-in-to-oauth-servers) |
| `VIBE_CLI_OIDC_ENABLED` | Controls Mistral account (OIDC) sign-in for the CLI and `vibe-acp`. Enabled by default. Set to `0` to fall back to the API-key browser flow. See [API keys and profiles](/vibe/code/cli/api-keys-profiles) |
| `VIBE_AUTH_MECHANISM` | Set to `api_key` to force `MISTRAL_API_KEY` for one run when an explicit Mistral account sign-in would otherwise take precedence. See [API keys and profiles](/vibe/code/cli/api-keys-profiles) |
| `VIBE_CUSTOM_CONSOLE_URL` | Set by administrators to pin the console used for browser sign-in. See [Pin the sign-in console](/vibe/code/cli/admin-config#pin-the-sign-in-console) |
| `MISTRAL_API_KEY` | Primary Mistral API key |
| `<PROVIDER>_API_KEY` | API key referenced by a `[[providers]]` `api_key_env_var` (for example `OPENROUTER_API_KEY`) |

See [Configuration precedence](/vibe/code/cli/configuration#configuration-precedence) and [Admin config](/vibe/code/cli/admin-config) for how these layers combine.
