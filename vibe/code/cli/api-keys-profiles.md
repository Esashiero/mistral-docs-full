# API keys and profiles

Source: /vibe/code/cli/api-keys-profiles

> Create a Mistral API key, give it to the Vibe Code CLI, check which credentials it uses, and switch between accounts or providers.

The Vibe CLI signs in with your Mistral account in the browser by default. You need a **Mistral API key** only for non-Mistral providers, automation, troubleshooting, or a custom key. Create the key, give it to the CLI, and switch keys between accounts or providers.

> **Info:**
>
> Browser-based sign-in is enabled by default when your config targets a model with a Mistral provider. With Mistral's default and regional (`api.eu.mistral.ai`, `api.us.mistral.ai`) endpoints, you sign in with your Mistral account (and choose your Organization and Workspace if you belong to more than one), so typical Mistral-provider setups need no API key. To use the API-key browser flow instead, set `VIBE_CLI_OIDC_ENABLED=0`. You can also choose **Use an API key** directly in `vibe --setup` at any time.

### Create a Mistral API key

Create your key from [Code › Extensions › Vibe CLI](https://chat.mistral.ai/code/extensions). The same key works in Free mode, with a paid plan, or with pay-as-you-go enabled.

> **Note:**
>
> If Vibe CLI isn't listed under **Extensions**, Vibe Code isn't available in your workspace. Select another workspace to continue.

> **Tip:**
>
> To keep your keys safe:
>
> - Use the least-privileged key needed for the task.
> - Rotate keys regularly and revoke unused ones from the console.
> - Never paste API keys into prompts, logs, screenshots, or support tickets.

### Give the API key to the CLI

The CLI supports three ways to provide your key. When you set more than one, the CLI uses the first key it finds. The order is your shell environment, then `~/.vibe/.env`, then your operating system (OS) keyring, for example macOS Keychain or Windows Credential Manager. The setup wizard saves keys to the keyring.

#### 1. Interactive setup (recommended)

On first run, the CLI starts a setup wizard if it can't find a key:

```bash
vibe
```

Rerun the setup wizard at any time:

```bash
vibe --setup
```

The setup wizard saves your key to your OS keyring for future sessions. If no keyring is available, it saves the key to `~/.vibe/.env`, readable only by you.

#### 2. Environment variable

Export the key in your shell:

```bash
export MISTRAL_API_KEY="your_mistral_api_key"
```

Environment variables take precedence over API keys stored in `~/.vibe/.env` and in the keyring. When a key set in your shell would override an API key saved by the setup wizard, the wizard warns you.

If you explicitly sign in with your Mistral account, interactive CLI and `vibe-acp` sessions keep using that sign-in even when `MISTRAL_API_KEY` is exported in your shell, without modifying your shell configuration. CI runs, programmatic mode (`vibe -p`), and one-off `VIBE_AUTH_MECHANISM=api_key` runs still use `MISTRAL_API_KEY`. Running `/logout` or switching back to an API key restores `MISTRAL_API_KEY` for interactive sessions as well.

#### 3. `.env` file

Alternatively, edit `~/.vibe/.env` directly:

```bash
MISTRAL_API_KEY=your_mistral_api_key
```

The CLI loads `~/.vibe/.env` automatically on startup.

> **Note:**
>
> The `.env` file is for credentials only. General CLI configuration belongs in `config.toml`. Refer to the [Configuration page](/vibe/code/cli/configuration).

### Check which credentials the Vibe CLI uses

Run `/status` in a session to check the active model and provider, which credential source is in use, and which sources it overrides. Run `/whoami` to check your signed-in account, active Organization and Workspace, plan, API key scope, and the credential source in use (shell, `.env`, or keyring). When you sign in with your Mistral account, run `/org` (or `/workspace`) to switch to another Organization or Workspace without leaving the session.

### Sign out

Run `/logout` in a session, or `vibe logout` from your shell, to sign out and delete the Mistral credentials Vibe stored. Vibe can't remove a `MISTRAL_API_KEY` exported in your shell.

### Switch between accounts or providers

The CLI supports multiple providers and models through *presets* in `config.toml`. Use presets to switch between, for example, a Mistral key for production work and a key from another OpenAI-compatible provider for experiments.

Define a provider preset and a model preset:

```toml
[[providers]]
name = "openrouter"
api_base = "https://openrouter.ai/api/v1"
api_key_env_var = "OPENROUTER_API_KEY"
api_style = "openai"
backend = "generic"

[[models]]
name = "mistralai/devstral-2512:free"
provider = "openrouter"
alias = "devstral-openrouter"
temperature = 0.2
input_price = 0.0
output_price = 0.0
```

Set the active model:

```toml
active_model = "devstral-openrouter"
```

Then export the matching API key:

```bash
export OPENROUTER_API_KEY="your_openrouter_api_key"
```

Change the active model at any time inside the CLI with `/config` or `/model`.

`/model` lists models whose provider API key is missing in a separate **Add an API key to use** section. When you pick one, Vibe asks for the key and saves it like the setup wizard does, so the model works without a restart. Vibe asks for the key the same way when a message fails because the provider key is missing. Models outside your current Mistral plan appear under **Upgrade to use**, with a link to the Vibe Pro plans page (`Enter` opens it and `c` copies the link).

If your provider uses short-lived tokens, set `credential_command` instead of `api_key_env_var`. Vibe runs the command and reads the token it prints. When the provider refuses the token, Vibe runs the command again, so the token refreshes without a restart:

```toml
[[providers]]
name = "gateway"
api_base = "https://llm-gateway.example.com/v1"
credential_command = ["my-token-helper", "--profile", "work"]
```

### Included usage and pay-as-you-go

Included monthly usage comes as two separate allowances. The Vibe allowance covers Vibe usage, such as Vibe Code and the Studio playground. The API allowance covers API usage, such as calls from your own applications and third-party tools. Pro and Team plans include both. Free mode includes only the Vibe allowance. Enterprise allowances depend on your contract. Vibe Code uses the Vibe allowance before any pay-as-you-go charges apply.

After you exhaust the included usage, what happens next depends on your Organization's pay-as-you-go settings. For the details, refer to [Included monthly usage](/admin/billing-usage/subscriptions#included-monthly-usage) and [Credits and usage consumption](/admin/billing-usage/billing#credits-and-usage-consumption).

### Related pages

- [Install and setup](/vibe/code/cli)
- [Configuration](/vibe/code/cli/configuration)
- [Using offline models](/vibe/code/cli/offline-models)
- [Admin config](/vibe/code/cli/admin-config)
