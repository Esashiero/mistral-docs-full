# Choose CLI, VS Code, web, or Desktop sessions

**One agent, four surfaces.** Vibe Code runs as the CLI, the VS Code extension, Vibe Code Web, and Vibe Desktop. They share a core agent engine, but their runtimes, tools, and prompts can differ. Pick the interface that fits your task; sharing an engine does not imply identical features or configuration across every surface.

:::info
Vibe also implements the [Agent Client Protocol (ACP)](https://agentclientprotocol.com/) and is published in the [ACP registry](https://github.com/agentclientprotocol/registry/tree/main/mistral-vibe), so you can run it in other [ACP-compatible clients](https://agentclientprotocol.com/get-started/clients), including JetBrains IDEs. For setup steps, see [Use Vibe in other IDEs](/vibe/code/use-vibe-in-other-ides). This page focuses on the supported surfaces.
:::

## Get started

<ExplorerTabs>
<ExplorerTab value="cli" label="CLI" default>

**Pick the CLI when you want Vibe directly in your terminal.**

The CLI is the most flexible surface. It runs in any terminal emulator, supports interactive sessions and scripting, and has full access to your shell and working tree.

Typical tasks:

- *"Refactor `src/api/handlers/` to use the new error handler pattern."*
- *"Explain how authentication works in this repo."*
- *"Run the test suite, fix what fails, and commit the result."*
- Scripted or unattended runs with `vibe --prompt` for CI and automation.

[Get started with the CLI](/vibe/code/cli/install-setup)

</ExplorerTab>
<ExplorerTab value="vscode" label="VS Code extension">

**Pick the VS Code extension when you want Vibe in your editor.**

You don't need to install the CLI. The extension runs the same Vibe agent as the CLI through the [Agent Client Protocol](https://agentclientprotocol.com/), and adds **editor context** on top: active file, selection, diffs, and source control, all in the same workspace.

Typical tasks:

- *"Explain the file I'm currently looking at."*
- *"Review this diff for edge cases before I open a pull request."*
- *"Refactor this selection to make error handling explicit."*

[Get started with the VS Code extension](/vibe/code/vs-code-extension/install-authenticate)

</ExplorerTab>
<ExplorerTab value="web" label="Vibe Code Web">

**Pick Vibe Code Web for a cloud session on a GitHub repository, straight from your browser.**

No local checkout required. Vibe Code Web runs in a managed sandbox, works directly against a GitHub repository, and can prepare branches and pull requests for you.

Typical tasks:

- *"Inspect and change a repo I don't have cloned locally."*
- *"Prepare a branch and open a PR from a remote session."*
- Let an agent work autonomously on your codebase while you do something else.

[Get started with Vibe Code Web](/vibe/code/web/get-started)

</ExplorerTab>
<ExplorerTab value="desktop" label="Vibe Desktop">

**Pick Vibe Desktop to manage local and cloud coding sessions in one macOS or Windows app.**

Desktop combines local development capabilities with cloud agent sessions, alongside Work in the same app. Its [local sessions](/vibe/code/desktop/first-coding-task) share the CLI's core engine and session logs without embedding the CLI. Use the integrated browser, terminal, file viewer, and [pull request panel](/vibe/code/desktop/review-changes#open-pull-requests) to follow and review work. Linux support is coming soon.

Typical tasks:

- *"Run a cloud session on a repository I don't have cloned, then a local session on my checkout."*
- *"Browse the repo's file tree and open the pull request without leaving the app."*
- Keep documentation and dashboards open in the built-in browser while a session runs.

[Get started with Vibe Desktop](/vibe/code/desktop/overview)

</ExplorerTab>
</ExplorerTabs>

:::tip
**CLI and VS Code extension share the same configuration and sessions** (agents, skills, MCP servers, profiles, and conversation history). You can start a session in the CLI and resume it in the extension, or the other way around, without losing context. Desktop local sessions share the CLI's core engine and session logs, but their tools and prompts can differ. No separate CLI installation is required.
:::

## What each surface gives you

| | CLI | VS Code extension | Vibe Code Web | Vibe Desktop |
|---|---|---|---|---|
| Local install | Required | Required | None | Required (the app) |
| Repository access | Local clone | Local clone | Directly via GitHub | Local clone (local sessions), directly via GitHub (cloud sessions) |
| Filesystem and shell access | Local working tree | Local working tree, through ACP | Remote sandbox | Local working tree (local sessions), remote sandbox (cloud sessions) |
| Custom agents, skills, MCP servers, and connectors | Yes | Yes | Yes | Yes |
| Non-interactive mode | Yes (`vibe --prompt`) | No | No | No |
| Session lifetime | Local terminal (shared with VS Code) | Local VS Code (shared with CLI) | Managed cloud | Local (local sessions) or managed cloud (cloud sessions) |
| Best fit | Terminal-first development, automation, CI | Editor-native development and visual review | Remote repository tasks without local setup | Cloud and local sessions in one desktop app |
