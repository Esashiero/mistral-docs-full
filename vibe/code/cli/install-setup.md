# Install and setup

Install the Vibe CLI, run `vibe` in your project, and complete the setup prompt.

## Install the CLI

<ExplorerTabs>
<ExplorerTab value="macos-linux" label="macOS / Linux" default>

Use the one-line installer:

```bash
curl -LsSf https://mistral.ai/vibe/install.sh | bash
```

The installer:

- Checks whether `uv` is installed and installs it if needed.
- Installs or upgrades `mistral-vibe` with `uv tool install` or `uv tool upgrade`.
- Makes the `vibe` and `vibe-acp` commands available, provided your `PATH` is configured.

If the installer reports that `vibe` is not on your `PATH`, add the displayed directory to your shell profile and restart your terminal.

</ExplorerTab>
<ExplorerTab value="manual" label="Manual install">

Use manual installation when you prefer to manage Python tools yourself. Install Vibe with `uv`:

```bash
uv tool install mistral-vibe
```

On OpenBSD and other platforms without a prebuilt audio library, install the `voice` extra to get voice mode: `uv tool install "mistral-vibe[voice]"`.

</ExplorerTab>
<ExplorerTab value="windows" label="Windows">

Vibe runs on Windows, but macOS and Linux are the primary supported platforms.

Install `uv` first:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Then install Vibe:

```powershell
uv tool install mistral-vibe
```

</ExplorerTab>
</ExplorerTabs>

:::tip
**On a different interface?** This page covers the **CLI** specifically. If you'd rather work inside your editor or against a remote repo, jump to the [VS Code extension](/vibe/code/vs-code-extension/install-authenticate) or [Vibe Code Web](/vibe/code/web/get-started). To run both from one desktop app, see [Vibe Desktop](/vibe/code/desktop/overview). See [Choose CLI, VS Code, web, or Desktop sessions](/vibe/code/choose-cli-vscode-web-sessions) for a side-by-side comparison.
:::

## Start Vibe in your project

Open a terminal in your project root and run:

```bash
vibe
```

On first launch, Vibe:

- Starts with built-in defaults. It writes `~/.vibe/config.toml` only when you save a setting, such as the theme you pick during setup or a change in `/config`.
- Walks you through a **setup wizard** to register your API key.

## Choose your access path

The setup wizard asks you to sign in or provide an [API key](/vibe/code/cli/api-keys-profiles):

- **Launch browser**: sign in with your Mistral account and use your Mistral plan. Vibe Code is included, with usage and rate limits based on your plan and pay-as-you-go settings.
- **Use an API key**: generate a key from [Code > Vibe CLI](https://chat.mistral.ai/code/extensions) or use a key from another compatible provider.

Paste your API key when prompted. The wizard saves it in your OS keyring, or in `~/.vibe/.env` if no keyring is available. You can also set `MISTRAL_API_KEY` in your shell environment if you prefer not to use the interactive prompt.

To sign in to a dedicated or self-hosted deployment, choose **Launch browser**, then **Other**, and enter your console domain. Vibe saves the deployment's URLs to your user `config.toml`.

If your administrator pins a console with `VIBE_CUSTOM_CONSOLE_URL`, browser sign-in always uses that console.

:::tip
You can rerun the setup wizard at any time using `vibe --setup`.
:::

## Verify the setup

Your setup is ready when:

- `vibe --version` returns a version.
- `vibe` opens the interactive terminal interface from your project root.
- Vibe accepts a prompt without asking for an API key again.

Try a small first prompt:

```text
Find TODO comments in this project.
```

## Update the CLI

Vibe checks for a new release once a day and offers to install it at the next launch. To check right away, run:

```bash
vibe update
```

`vibe --check-upgrade` does the same. Both commands prompt before installing a newer version, then exit. On Windows, Vibe prints the upgrade command instead: close every Vibe session, then run it.

After an update, your next session lists what's new in each release since your last session. Run `/release-notes` to browse the release notes at any time.

## Reset your configuration

If the CLI fails to start or behaves unexpectedly after editing the config, move the file aside and restart Vibe. Vibe starts again with its built-in defaults:

```bash
mv ~/.vibe/config.toml ~/.vibe/config.toml.bkp
vibe
```

## Prerequisites

Before you install the CLI, make sure you have:

- **Python 3.12 or later** for manual installation. `uv` downloads it if needed.
- *(Optional)* a **Mistral account** to use Mistral-hosted models. The CLI also works fully offline with [local models](/vibe/code/cli/offline-models), or against any compatible API key you provide.

If you choose to use Mistral-hosted models, sign in with your Mistral account during setup. For non-Mistral providers or automation, create an API key from [Code > Vibe CLI](https://chat.mistral.ai/code/extensions). The same key works in Free mode, with a paid plan, or with pay-as-you-go enabled.
