# Code on Desktop

Vibe Desktop brings coding and agent sessions together in one app for **macOS** and **Windows**. Linux support is coming soon.

Work on a local repository or in a cloud sandbox, follow the agent's progress, and review the result in the same interface. Desktop combines the local development capabilities of the [Vibe CLI](/vibe/code/cli/install-setup) with the cloud-session workflow of [Vibe Code Web](/vibe/code/web/get-started).

Local sessions share the CLI's core agent engine and session logs. Desktop does **not** embed or run the CLI itself, and no separate CLI installation is required. Tools, their implementations, and prompts can differ between interfaces.

## Choose where to work

A **session** is a conversation opened against a repository. Choose the environment that fits your task:

<ExplorerTabs>
<ExplorerTab value="local-sessions" label="Local sessions" default>

Work on your machine with your local files, shell, services, and development environment. Choose this when you already have a checkout or need to test against local dependencies.

Start with [Your first coding task](/vibe/code/desktop/first-coding-task). For independent tasks in the same repository, [worktrees](/vibe/code/desktop/parallel-tasks#worktrees) keep file changes separate.

</ExplorerTab>
<ExplorerTab value="cloud-sessions" label="Cloud sessions">

Work in an isolated cloud sandbox against repositories connected to a project, rather than in your local checkout.

See the shared cloud guides for [Projects](/vibe/code/web/projects), [Sessions](/vibe/code/web/sessions), [Sandbox environment](/vibe/code/web/sandbox-environment), and [Limits and lifecycle](/vibe/code/web/limits-and-lifecycle). Local-session behavior should not be inferred from the cloud sandbox documentation.

</ExplorerTab>
</ExplorerTabs>

## From a task to a reviewed change

**Start a task → Follow the work → Review the result.** Add parallel work and conversation organization when you need them.

<UsefullLinkContainer>
  <LinkCard href="/vibe/code/desktop/first-coding-task" title="Your first coding task" description="Fix a failing test in a local repository, from the first prompt to a reviewed change." />
  <LinkCard href="/vibe/code/desktop/follow-work" title="Follow and inspect work" description="Read progress, inspect files and command output, and use the browser alongside the conversation." />
  <LinkCard href="/vibe/code/desktop/parallel-tasks" title="Work on parallel tasks" description="Use separate checkouts and delegated conversations when tasks can progress independently." />
  <LinkCard href="/vibe/code/desktop/review-changes" title="Review changes and pull requests" description="Inspect the diff, run tests, and check a pull request before merging." />
  <LinkCard href="/vibe/code/desktop/organize-conversations" title="Organize your conversations" description="Group work in projects, pin or archive conversations, and navigate with the keyboard." />
</UsefullLinkContainer>
