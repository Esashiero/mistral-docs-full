# Code on Desktop

Source: /vibe/code/desktop

> Use Vibe Desktop on macOS, Windows, and Linux to run coding sessions locally or in a cloud sandbox, follow the agent’s progress, and review changes.

Vibe Desktop brings coding and agent sessions together in one app. [Install Vibe Desktop](/getting-started#install-vibe-desktop) for macOS or Windows, or follow the [Linux installation guide](/vibe/code/desktop/linux).

Work on a local repository or in a cloud sandbox, follow the agent's progress, and review the result in the same interface. Desktop combines the local development capabilities of the [Vibe CLI](/vibe/code/cli) with the cloud-session workflow of [Vibe Code Web](/vibe/code/web).

Local sessions share the CLI's core agent engine and session logs. Desktop does **not** embed or run the CLI itself, and no separate CLI installation is required. Tools, their implementations, and prompts can differ between interfaces.

### Choose where to work

A **session** is a conversation opened against a repository. Choose the environment that fits your task:

**Local sessions**

Work on your machine with your local files, shell, services, and development environment. Choose this when you already have a checkout or need to test against local dependencies.

Start with [Your first coding task](/vibe/code/desktop/first-coding-task). For independent tasks in the same repository, [worktrees](/vibe/code/desktop/parallel-tasks#isolate-edits-with-worktrees) keep file changes separate.

**Cloud sessions**

Work in an isolated cloud sandbox against repositories connected to a project, rather than in your local checkout.

See the shared cloud guides for [Projects](/vibe/code/web/projects), [Sessions](/vibe/code/web/sessions), [Sandbox environment](/vibe/code/web/sandbox-environment), and [Limits and lifecycle](/vibe/code/web/limits-and-lifecycle). Local-session behavior should not be inferred from the cloud sandbox documentation.

### From a task to a reviewed change

**Start a task → Follow the work → Review the result.** Add parallel work and conversation organization when you need them.
