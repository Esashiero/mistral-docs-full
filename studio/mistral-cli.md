# Mistral CLI

The `mistral` CLI creates projects, runs them locally, deploys apps and workflows, and manages Studio resources from your terminal.

### Install

```bash
curl -fsSL https://mistral.ai/cli/install.sh | bash
mistral --version
mistral --help
```

The installer selects the binary for your platform, verifies its checksum, and installs it to `~/.mistral/bin/mistral`. Follow its PATH instructions if the command is not found. macOS and Linux are supported on x64 and arm64.

Apps need Bun. If it is missing, the installer offers to run Bun's installer. If you decline or no terminal is attached, it prints the command instead. Set `MISTRAL_INSTALL_BUN=1` to install Bun without a prompt, or `MISTRAL_INSTALL_BUN=0` to skip it.

To pin a release, set `MISTRAL_VERSION` to a published `X.Y.Z` version. Use `MISTRAL_INSTALL_DIR` for a different installation directory. See [CLI releases](https://github.com/mistralai/cli/releases).

### Upgrade

```bash
mistral upgrade
mistral --version
```

`mistral upgrade --dry-run` previews the installation command. You can also rerun the installer with `MISTRAL_VERSION` to install a specific release. Regenerate static shell completions after upgrading.

### Shell completions

The CLI generates completion scripts for Bash, Zsh, and Fish. Generating a file alone does not load it into your current shell.

For Bash, add this line to `~/.bashrc`:

```bash
command -v mistral >/dev/null && eval "$(mistral --completions bash)"
```

For Zsh, generate the file:

```bash
mkdir -p ~/.zsh/completions
mistral --completions zsh > ~/.zsh/completions/_mistral
```

Add the directory to `fpath` **before** `compinit` in `~/.zshrc`:

```bash
fpath=(~/.zsh/completions $fpath)
autoload -Uz compinit && compinit
```

For Fish:

```bash
mkdir -p ~/.config/fish/completions
mistral --completions fish > ~/.config/fish/completions/mistral.fish
```

Open a new shell. After an upgrade, regenerate Zsh or Fish completions. For Zsh, check that `fpath` includes the generated directory and that `compinit` runs after it is set if new commands still do not complete.

### Commands

| Command | Use it to |
| --- | --- |
| `mistral init` | Create an app or workflow from a preset or selected capabilities. |
| `mistral dev` | Run the local development stack. |
| `mistral deploy` | Deploy the current project to Studio. |
| `mistral workflows` | Create workflow projects. |
| `mistral apps` | List apps, manage capabilities, inspect logs, and publish deployed apps. |
| `mistral login`, `whoami`, `context` | Sign in and select your organization and workspace. |
| `mistral skills`, `prompts` | Work with reusable skills and prompts. |
| `mistral evals` | Run and manage evaluations. |
| `mistral observability` | Inspect traces and logs. |
| `mistral upgrade` | Update the CLI. |

Run `mistral --help` for the commands available in your installed version, or `mistral COMMAND --help` for its flags.

### Configuration

The configuration directory is `$MISTRAL_CONFIG_DIR` if set, otherwise `$XDG_CONFIG_HOME/mistral`, otherwise `~/.config/mistral`. Keep credentials private. See [Telemetry](/studio/mistral-cli/telemetry) for analytics and opt-out settings.

Start with the [CLI quickstart](/studio/mistral-cli/quickstart) or [build your first app](/studio/apps/quickstart).
