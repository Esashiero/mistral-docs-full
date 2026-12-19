# Agents

Source: /vibe/code/vs-code-extension/agents

> Choose a built-in agent such as Ask, Accept Edits or Smart Approve in the VS Code extension, or define your own custom agents.

Agents are **configuration overrides** applied on top of the global config. They bundle a system prompt, a compaction prompt, an active model, an available tool set, and approval rules. The VS Code extension uses the same agent system as the CLI.

### Built-in agents

| Agent | Behavior |
|---|---|
| `Ask` | Asks for approval before running tools. |
| `Accept Edits` | Auto-approves file edits in the working directory. Still asks for approval for other actions (for example, shell commands). |
| `Smart Approve` | Classifies each tool call, runs the ones it judges safe, and asks for approval before risky ones. See [Smart approve](/vibe/code/safety-approvals-permissions#smart-approve). |
| `Auto Approve` | Auto-approves all tool execution. Use **only in a trusted, sandboxed environment**: this agent can run arbitrary commands such as `rm -rf` against any path Vibe can reach. |

### Select an agent

Click the agent selector at the bottom of the Mistral Vibe panel to pick an agent from the dropdown. The list includes all built-in and custom agents available in your configuration.

You can also cycle through agents on the fly with `Shift+Tab`, the same shortcut as the CLI.

The selector defaults to the `default_agent` from your configuration (`Accept Edits` unless you change it), and the selection persists for the session.

### Custom agents

The VS Code extension reads the same agent definitions as the CLI from `~/.vibe/agents/` (user-level) and `./.vibe/agents/` (project-level). Custom agents declared there appear in the selector alongside the built-ins.

See the [CLI Agents reference](/vibe/code/cli/agents) for the full configuration schema, examples, and the difference between `agent_type = "agent"` and `agent_type = "subagent"`.
