# Vibe CLI 3.1.4 to 3.2.1

Source: /resources/release-notes/2026-12-07-vibe-cli-3-2-updates

> 2026-12-07 · Improvement · Vibe Code

*General Availability · Vibe CLI*

Vibe CLI releases 3.1.4 through 3.2.1 add recurring prompt loops, session and storage management commands, short-lived provider credentials, keyboard navigation mode, and expanded model and approval controls.

## Key capabilities

- **Sessions, storage, and loops (3.1.5):** switch directories with `/cd`, browse and resume sessions with `/sessions` or `/resume` (or press `Left` on an empty prompt), inspect disk usage with `/storage`, and schedule recurring prompts with `/loop`.
- **Context, agents, and short-lived tokens (3.2.0):** inspect context window usage with `/context`, switch agents with `/agent`, and configure `credential_command` on providers that issue short-lived tokens instead of static env vars.
- **Thinking control, keyboard navigation, and approvals (3.1.4, 3.2.1):** set reasoning effort with `/thinking` (`/effort`), navigate the UI via `Ctrl+X`, configure `approval_timeout_seconds`, and control available models with `allowed_models` and `enable_model_catalog`.

## Get started

Review the updated [Commands and shortcuts](/vibe/code/cli/commands-shortcuts) and [Configuration reference](/vibe/code/cli/configuration-reference).
