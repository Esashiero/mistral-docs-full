# Vibe Code

Source: /vibe/code

> What Vibe Code can do in your codebase, how it keeps you in control of its actions, and how to set it up on each surface.

Vibe Code is Vibe's **coding mode**. With read/write access to your filesystem, a shell, and a configurable set of tools, it can read files, run commands, write code, and open pull requests on your behalf, under your supervision.

Run Vibe Code against a local checkout via the [CLI](/vibe/code/cli) or the [VS Code extension](/vibe/code/vs-code-extension), against a GitHub repository in a remote sandbox via [Vibe Code Web](/vibe/code/web), or do both from a single app with [Vibe Desktop](/vibe/code/desktop) on macOS and Windows.

> **Info:**
>
> You stay in the loop. Vibe Code requests approval before sensitive actions such as shell commands, and can be interrupted at any step. By default, it applies file edits without asking; use the `ask` approval policy to review those too. Behavior is configurable per approval policy, agent, and environment, see [Safety, approvals, and permissions](/vibe/code/safety-approvals-permissions).

### Why use Vibe Code

Common use cases:

- **Write code**: describe what you want to build, and Vibe Code applies changes that follow your project structure and conventions.
- **Explore and understand codebases**: ask Vibe Code to inspect files, explain architecture, and trace how systems fit together.
- **Review code**: find bugs, logic errors, missing edge cases, and risky changes before they ship.
- **Debug**: drop in an error, a failing test, or a stack trace, and let Vibe Code inspect the relevant context and propose a targeted fix.
- **Automate development tasks**: delegate repetitive work such as refactors, tests, migrations, setup tasks, and pull request preparation.

> **Tip:**
>
> **Working outside the codebase?** Vibe Code is built primarily for source code work (files, repositories, commands, diffs, pull requests). For tasks that live across apps, documents, chats, meetings, or business tools, [Vibe Work](/vibe/work/web) is usually a better fit.

### Set up Vibe Code

Pick the interface that fits your workflow:

> **Tip:**
>
> Not sure where to start? Compare the [CLI, VS Code extension, Vibe Code Web, and Vibe Desktop](/vibe/code/choose-cli-vscode-web-sessions).
