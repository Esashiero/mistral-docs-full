# Install the Vibe CLI and send your first prompt

Source: /getting-started/quickstarts/vibe-code/install-cli

> Install the Vibe CLI, configure your API key, and send your first prompt from the terminal. ~5 minutes.

Install the [Vibe CLI](/vibe/code/cli), register your API key, and send your first prompt directly from the terminal.

By the end you'll have the Vibe CLI installed, configured, and responding to prompts in your terminal.

### Prerequisites

- You need macOS, Linux, or Windows.
- You need Python 3.12 or later for a manual installation. `uv` downloads it if needed.
- Optional: a Mistral account, if you want to use Mistral-hosted models. The CLI also works fully [offline with local models](/vibe/code/cli/offline-models) or against any OpenAI-compatible API key you provide. Refer to [API keys and profiles](/vibe/code/cli/api-keys-profiles) to create and manage keys.

> **Tip:**
>
> On a different interface? Refer to the [VS Code extension](/vibe/code/vs-code-extension) or [Vibe Code Web](/vibe/code/web) guides.

### Step 1: install the CLI

Install the Vibe CLI with the one-line installer on macOS or Linux, or manually with `uv` on any platform.

#### Run the one-line installer (macOS/Linux)

Run this in your terminal:

```bash
curl -LsSf https://mistral.ai/vibe/install.sh | bash
```

The installer checks `uv` and installs `mistral-vibe`. For details, refer to [Install and setup](/vibe/code/cli).

#### Install with `uv` (macOS/Linux/Windows)

If you prefer manual setup, or you're on Windows, install with `uv`:

```bash
uv tool install --python 3.14 mistral-vibe
```

For Windows, install `uv` first with PowerShell, then run `uv tool install --python 3.14 mistral-vibe`. Refer to [Install and setup](/vibe/code/cli) for the full per-platform instructions.

### Step 2: launch the CLI and sign in

1. Open a terminal in any project directory.
2. Run `vibe` in the terminal.

```bash
vibe
```

![Vibe CLI running in a terminal](/assets/quickstarts/vibe/home.png)

On first launch, the CLI runs a *setup wizard*. Pick a theme, then choose how to sign in. **Launch browser** (recommended) signs you in with your Mistral account in your browser. **Use an API key** lets you paste a key instead. If the browser doesn't open, press `c` to copy the sign-in URL. Vibe stores your credentials locally, so you don't need to enter them again.

For non-Mistral providers or automation, [create an API key](/vibe/code/cli/api-keys-profiles) instead.

![Sign in on first launch](/assets/quickstarts/vibe/api-key.png)

Rerun the setup wizard at any time with `vibe --setup`.

> **Note:**
>
> If a project contains an `AGENTS.md` file or Vibe configuration (such as `.vibe/config.toml` or `.agents/skills/`), the CLI asks you to trust the folder on first run. It loads the local configuration only after you approve. Refer to [Trusted folders](/vibe/code/safety-approvals-permissions#trusted-folders).

### Step 3: send your first prompt

Type a request directly in the prompt. For example:

> List the files in this directory and explain what each one does.

The CLI reads your project context and responds with relevant information. It can also generate code, edit files, and, with your approval, run shell commands.

![Sending a query to the Vibe CLI](/assets/quickstarts/vibe/query.png)

To run a shell command directly from the CLI, prefix it with `!`. For example: `!ls` or `!git status`.

### Verify the setup

You've completed the setup if:

1. `vibe --version` returns a version number.
2. You're signed in, or you've registered an API key.
3. The CLI responds to prompts with context-aware answers.

## Next quickstarts

Keep going with the next step.

### Related pages
