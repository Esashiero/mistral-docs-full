# Choose Work or Code

A closer look at each Vibe mode: when to use it, what it does, and where to start.

## Work

**Pick Work for conversations and multi-step work alike.** Available in the Vibe web and mobile apps with a chat interface, Work is the unified experience: use the **fast/think toggle** to switch between quick conversational responses and deeper, agentic workflows in the same conversation. It's the right mode when your task needs multiple steps, several sources, or actions in connected tools, and when you want to review the result before using it.

Typical tasks:

- *"Catch me up on what happened in the Q4 launch Project this week."*
- *"Summarize this 80-page contract and flag the renewal risks."*
- *"Draft replies to my unread emails from the legal team."*
- *"Research the top 5 competitors in our space and create a one-page brief."*
- *"Find the latest customer feedback in Notion, group it by theme, and prepare a slide deck."*

What Work gives you:

- **Agentic work across an unbounded number of [Connectors](/vibe/work/web/connectors)** including Gmail, Outlook, Slack, Notion, Linear, GitHub, Atlassian, Google Drive, SharePoint, and Stripe.
- Real-time progress and tool-call visibility, with clarifying questions when your prompt is ambiguous.
- Approval prompts before sensitive actions (sending email, modifying data, deleting).
- [Skills](/vibe/work/web/skills) and [Projects](/vibe/work/web/projects) to make repeated work easier over time.
- [Schedule tasks](/vibe/work/web/scheduled-tasks) to run a prompt automatically, once or on a daily, weekly, monthly, or yearly cadence.
- **Temporary Chat**: conversations excluded from your history, search, memory, and model training.

<UsefullLinkContainer>
  <LinkCard href="/vibe/work/web/get-started" title="Get started with Vibe Work" description="Run your first multi-step task in Work." />
</UsefullLinkContainer>

## Code

**Pick Code when the task depends on a codebase, terminal, IDE, or coding session.** Available as a CLI, a VS Code extension, a desktop app, or remote web sessions, Code is the developer mode where Vibe reads files, edits code, runs commands, and opens pull requests.

Typical tasks:

- *"Explain how authentication works in this repo."*
- *"Refactor `src/api/handlers/` to use the new error handler pattern."*
- *"Add unit tests for the `parseInvoice` function."*
- *"Run the test suite, fix what fails, and open a PR."*
- *"Continue the session I started in the CLI on the web."*

What Code gives you:

- **CLI**: terminal-native, scriptable, ideal for local repos and automation.
- **VS Code extension**: inline help, file editing, and chat right in your editor.
- **Vibe Desktop**: a desktop app for macOS and Windows that runs cloud sessions and CLI-powered local sessions.
- **Remote sessions**: cloud sandbox you can launch from any surface (web, mobile, desktop, IDE, CLI) against a GitHub repo.

<UsefullLinkContainer>
  <LinkCard href="/vibe/code/cli/install-setup" title="Vibe Code CLI" description="Install Vibe in your terminal." />
  <LinkCard href="/vibe/code/vs-code-extension/install-authenticate" title="VS Code extension" description="Install Vibe in VS Code." />
  <LinkCard href="/vibe/code/desktop/overview" title="Vibe Desktop" description="Run cloud and local sessions on macOS or Windows." />
  <LinkCard href="/vibe/code/web/get-started" title="Vibe Code Web" description="Start a remote coding session against a GitHub repo." />
</UsefullLinkContainer>

## Chat (legacy)

The **Chat** tab was the turn-based mode for quick conversations and the features that predate the unification: Agents, Think mode, Code Interpreter, and Memories. Merging it into Work makes Vibe simpler to use: one surface for everything, with the **fast/think toggle** setting the depth instead of a tab choice. It's being removed progressively: self-serve Free, Pro, and Teams accounts migrate to the unified experience first, and Enterprise organizations may still see the Chat tab during a six-month migration window — administrators pick the migration date in the admin panel or trigger the merge immediately.

If you still have access, the legacy features keep working as before. If you don't, here's where each one lives now:

**Chat features and their unified equivalents:**
| Chat feature | Unified equivalent |
|---|---|
| [Agents](/vibe/chat-legacy/agents): specialized assistants with their own tools and instructions. | Use [Skills](/vibe/work/web/skills) instead; invoke them with `@`. |
| [Think mode](/vibe/chat-legacy/think-mode): extended reasoning for problems that need deeper analysis. | The **fast/think toggle** in the unified experience. |
| [Deep Research](/vibe/chat-legacy/deep-research): multi-source research with structured, cited reports. | The [Deep Research Skill](/vibe/work/web/skills) in Work. |
| [Code Interpreter](/vibe/chat-legacy/code-interpreter): a sandbox for charts and data analysis. | The native [Code Interpreter](/vibe/work/web/code-interpreter) in Work — a sandbox with the same capabilities, available on paid plans. |
| [Memories](/vibe/chat-legacy/memories): long-term facts and preferences the assistant remembers across chats. | [Knowledge](/vibe/work/web/knowledge): persistent knowledge that scales to your context and projects. |
