# Use Vibe in other IDEs

Source: /vibe/code/use-vibe-in-other-ides

> Add Vibe as an Agent Client Protocol agent in Xcode, JetBrains IDEs and other ACP-compatible clients, then authenticate it.

Vibe implements the **[Agent Client Protocol (ACP)](https://agentclientprotocol.com/)** and is published in the [ACP registry](https://github.com/agentclientprotocol/registry/tree/main/mistral-vibe). This means you can run Vibe in ACP-compatible clients outside the CLI, the VS Code extension, and Vibe Code Web.

This page explains how to add Vibe to an ACP-compatible client, including Xcode and JetBrains IDEs such as IntelliJ IDEA, PyCharm, WebStorm, and GoLand. For the full client list, see the [ACP clients directory](https://agentclientprotocol.com/get-started/clients).

In these clients, Vibe runs as an agent in the client's native chat. It uses the same engine, configuration, and customization layer as the supported surfaces, including agents, skills, and MCP servers.

> **Warning:**
>
> **Don't use the [Mistral Code Enterprise](https://plugins.jetbrains.com/plugin/27493-mistral-code-enterprise) JetBrains plugin.** It's deprecated, and there isn't a standalone Mistral extension for JetBrains. The supported path is to run Vibe through ACP. For the primary surfaces, see [Choose CLI, VS Code, web, or Desktop sessions](/vibe/code/choose-cli-vscode-web-sessions).

### Before you start

| Requirement | Details |
|---|---|
| **ACP-compatible client** | An IDE or client that supports ACP agents, such as Xcode or a JetBrains IDE with the AI Assistant plugin. |
| **Mistral account** | Required to create or manage API keys. |
| **Plan or API key** | A [Mistral plan](https://mistral.ai/pricing) or an API key you manage yourself. Usage and rate limits depend on your plan, included monthly usage, and pay-as-you-go settings. |

### Add Vibe as an ACP agent

The exact steps depend on your client, but the flow is the same across ACP-compatible IDEs:

1. **Add Vibe as an ACP agent** from your client's agent registry or settings.
2. **Select Mistral Vibe** as the active agent in the client's chat.
3. **Sign in** with your Mistral account or API key when prompted.

After it connects, the client's chat runs against the Vibe agent and can use your open project and editor context.

If your client has no agent registry, install the [CLI](/vibe/code/cli) and point the client at the `vibe-acp` command it installs. In Zed, for example, add it under `agent_servers` in your settings.

### Set up Xcode

Before you add Vibe, [install and authenticate the Vibe CLI](/vibe/code/cli) on the same machine. Xcode requires the absolute path to the `vibe-acp` executable.

1. Find the absolute path to `vibe-acp`:

```bash
command -v vibe-acp
```

2. In Xcode, open **Xcode > Settings > Intelligence**.
3. Under **Agents**, click **Add an Agent**.
4. Set **Name** to `Mistral Vibe` and **Executable** to the absolute path from step 1.
5. Leave **Interpreter**, **Arguments**, and **Environment Variables** empty, then click **Add**.
6. Select **Mistral Vibe** in the coding assistant's agent picker and start a conversation.

For more details, see [Apple's Xcode documentation](https://developer.apple.com/documentation/xcode/setting-up-coding-intelligence#Enable-agents).

### Set up JetBrains AI Assistant

JetBrains AI Assistant is an ACP-compatible client that hosts the ACP agent registry.

Before you add Vibe, make sure you have:

- **JetBrains IDE 2025.3.2 or later**. The ACP agent registry is available from this version.
- **AI Assistant plugin**. It hosts the ACP integration. If it isn't installed, open the `AI Chat` icon in the right tool window bar and click `Install Plugin`, or install `AI Assistant` from `Settings > Plugins`.

After the AI Assistant plugin is installed, add Vibe:

1. Open `Settings` (`Cmd+,` on macOS, `Ctrl+Alt+S` on Windows or Linux).
2. Go to `Tools > AI Assistant > Agents`.
3. In `Search agents`, search for `Mistral Vibe`.
4. On the `Mistral Vibe` entry, click `Install`. The IDE downloads the agent and any required runtime.
5. Open the `AI Chat` tool window.
6. Choose `Mistral Vibe` in the agent selector at the bottom of the chat input.

### Authenticate Vibe

The first time Vibe needs credentials, your client asks you to sign in. Choose **Sign in through Mistral AI Studio** to sign in with your Mistral account from your browser (or with a device code in remote, SSH, container, and headless sessions) or, if your client offers it, register your API key in a terminal. Vibe stores your credentials in your OS keyring, or under `~/.vibe/` when no keyring is available, and reuses them across sessions.

If your client offers a sign-out action, it signs you out of Vibe and removes the credentials Vibe saved. This also signs out the Vibe CLI on the same machine. Vibe can't remove a key set in the client's environment, such as `MISTRAL_API_KEY`.

If you already authenticated the [Vibe CLI](/vibe/code/cli) or the [VS Code extension](/vibe/code/vs-code-extension) on the same machine, Vibe reuses the same configuration and credentials.

### Check that Vibe is ready

Your setup is ready when:

- `Mistral Vibe` is available as the agent in your client's chat.
- You can send a prompt and receive a response.
- Vibe can use the active project and editor context.

Try a small first prompt:

```txt
Explain the currently open file.
```

### Use shared configuration

Vibe in an ACP client shares the same configuration and customization layer as the CLI and the VS Code extension: agents, skills, MCP servers, and profiles defined in `~/.vibe/` and per-project `.vibe/` directories. For details, see [Configuration](/vibe/code/cli/configuration).
