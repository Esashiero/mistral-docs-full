# Install and setup

Source: /vibe/code/cli

> Install the Vibe CLI, start it in your project, sign in or use an API key, and verify, update, or reset your setup.

Install the Vibe CLI, run `vibe` in your project, and complete the setup wizard.

### Prerequisites

Before you install the CLI, make sure you have:

- Python 3.12 or later for manual installation. `uv` downloads it if needed.
- Optional: a Mistral account to use Mistral-hosted models. The CLI also works fully offline with [local models](/vibe/code/cli/offline-models), or against any compatible API key you provide.

If you choose to use Mistral-hosted models, sign in with your Mistral account during setup. For non-Mistral providers or automation, create an API key from [Code › Extensions › Vibe CLI](https://chat.mistral.ai/code/extensions). The same key works in Free mode, with a paid plan, or with pay-as-you-go enabled.

### Install the Vibe CLI

Install the Vibe CLI with the one-line installer, manually with `uv`, or on Windows with PowerShell.

**macOS / Linux**

Use the one-line installer:

```bash
curl -LsSf https://mistral.ai/vibe/install.sh | bash
```

The installer:

- Checks for `uv` and installs it if needed.
- Installs or upgrades `mistral-vibe` with `uv tool install` or `uv tool upgrade`, trusting your system's certificate store so it works behind corporate proxies.
- Makes the `vibe` and `vibe-acp` commands available when your `PATH` includes them.

If the installer reports that `vibe` isn't on your `PATH`, add the displayed directory to your shell profile and restart your terminal.

**Manual install**

Use manual installation when you prefer to manage Python tools yourself. Install Vibe with `uv`:

```bash
uv tool install --python 3.14 mistral-vibe
```

`--python 3.14` keeps `uv` off Python versions that some of Vibe's dependencies don't support, and `uv` downloads Python 3.14 if needed. If an upgrade hangs or fails, reinstall with `uv tool install --force --python 3.14 mistral-vibe`.

**Windows**

Vibe runs on Windows, but macOS and Linux are the primary supported platforms.

Install `uv` first:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Then install Vibe:

```powershell
uv tool install --python 3.14 mistral-vibe
```

> **Tip:**
>
> This page covers the CLI specifically. If you'd rather work inside your editor or against a remote repository, refer to the [VS Code extension](/vibe/code/vs-code-extension) or [Vibe Code Web](/vibe/code/web). To run both from one desktop app, refer to [Vibe Desktop](/vibe/code/desktop). For a side-by-side comparison, refer to [Choose CLI, VS Code, web, or Desktop sessions](/vibe/code/choose-cli-vscode-web-sessions).

### Start Vibe in your project

Open a terminal in your project root and run:

```bash
vibe
```

On first launch, Vibe:

- Starts with built-in defaults. It writes `~/.vibe/config.toml` only when you save a setting, such as the theme you pick during setup or a change in `/config`.
- Walks you through a *setup wizard* to sign in or register an API key.

### Sign in or use an API key

The setup wizard asks you to sign in or provide an [API key](/vibe/code/cli/api-keys-profiles):

- **Launch browser** (or **Sign in with a device code** over SSH and headless Linux): sign in with your Mistral account and use your Mistral plan. If your account belongs to more than one Organization or Workspace, the wizard lets you choose which one to use. Vibe Code is included, with usage and rate limits based on your plan and pay-as-you-go settings. If Vibe can't open the local port that receives the browser's answer, it switches to device-code sign-in on its own.
- **Use an API key**: generate a key from [Code › Extensions › Vibe CLI](https://chat.mistral.ai/code/extensions) or use a key from another OpenAI-compatible provider.

Paste your API key when prompted. The wizard saves it in your operating system (OS) keyring, or in `~/.vibe/.env` if no keyring is available. You can also set `MISTRAL_API_KEY` in your shell environment if you prefer not to use the interactive prompt.

To sign in to a dedicated or self-hosted deployment, choose **Launch browser**, then **Other**, and enter your console domain. Vibe saves the deployment's URLs to your `config.toml`.

If your administrator pins a console with `VIBE_CUSTOM_CONSOLE_URL`, browser sign-in always uses that console.

Rerun the setup wizard at any time with `vibe --setup`.

### Verify the setup

Your setup is ready when:

- `vibe --version` returns a version.
- `vibe` opens the interactive terminal interface from your project root.
- Vibe accepts a prompt without asking for an API key again.

Try a small first prompt:

```txt
Find TODO comments in this project.
```

### Update the Vibe CLI

Vibe checks for a new release once a day and offers to install it at the next launch. To check right away, run:

```bash
vibe update
```

`vibe --check-upgrade` does the same. Both commands prompt before installing a newer version, then exit. On Windows, Vibe prints the upgrade command instead: close every Vibe session, then run it.

After an update, your next session lists what's new in each release since your last session. Run `/release-notes` to browse the release notes at any time.

### Reset your configuration

If the CLI fails to start or behaves unexpectedly after you edit the config, rename `~/.vibe/config.toml` and restart Vibe. Vibe starts again with its built-in defaults:

```bash
mv ~/.vibe/config.toml ~/.vibe/config.toml.bkp
vibe
```

### Related pages

- [API keys and profiles](/vibe/code/cli/api-keys-profiles)
- [Configuration](/vibe/code/cli/configuration)
- [Using offline models](/vibe/code/cli/offline-models)
- [Choose CLI, VS Code, web, or Desktop sessions](/vibe/code/choose-cli-vscode-web-sessions)
