# Vibe Code

Vibe Code is Vibe's **coding mode**. With read/write access to your filesystem, a shell, and a configurable set of tools, it can read files, run commands, write code, and open pull requests on your behalf, under your supervision.

Run Vibe Code against a local checkout via the [CLI](/vibe/code/cli/install-setup) or the [VS Code extension](/vibe/code/vs-code-extension/install-authenticate), against a GitHub repository in a remote sandbox via [Vibe Code Web](/vibe/code/web/get-started), or do both from a single app with [Vibe Desktop](/vibe/code/desktop/overview) on macOS and Windows.

:::info
You stay in the loop. Vibe Code requests approval before sensitive actions such as shell commands, and can be interrupted at any step. By default, it applies file edits without asking; use the `ask` agent to review those too. Behavior is configurable per agent and per environment, see [Safety, approvals, and permissions](/vibe/code/safety-approvals-permissions).
:::

## Why use Vibe Code

Common use cases:

- **Write code**: describe what you want to build, and Vibe Code applies changes that follow your project structure and conventions.
- **Explore and understand codebases**: ask Vibe Code to inspect files, explain architecture, and trace how systems fit together.
- **Review code**: find bugs, logic errors, missing edge cases, and risky changes before they ship.
- **Debug**: drop in an error, a failing test, or a stack trace, and let Vibe Code inspect the relevant context and propose a targeted fix.
- **Automate development tasks**: delegate repetitive work such as refactors, tests, migrations, setup tasks, and pull request preparation.

:::tip
**Working outside the codebase?** Vibe Code is built primarily for source code work (files, repositories, commands, diffs, pull requests). For tasks that live across apps, documents, chats, meetings, or business tools, [Vibe Work](/vibe/work/web/get-started) is usually a better fit.
:::

## Set up Vibe Code

Pick the interface that fits your workflow:

<UsefullLinkContainer>
  <LinkCard href="/vibe/code/cli/install-setup" title="Install the CLI" description="Run Vibe Code from your terminal." />
  <LinkCard href="/vibe/code/vs-code-extension/install-authenticate" title="Install the VS Code extension" description="Use Vibe Code directly in VS Code." />
  <LinkCard href="/vibe/code/web/get-started" title="Start a web session" description="Run a cloud session on a GitHub repository." />
  <LinkCard href="/vibe/code/desktop/overview" title="Get started with Vibe Desktop" description="Run cloud and local sessions on macOS or Windows." />
</UsefullLinkContainer>

:::tip
Not sure where to start? Compare the [CLI, VS Code extension, Vibe Code Web, and Vibe Desktop](/vibe/code/choose-cli-vscode-web-sessions).
:::
