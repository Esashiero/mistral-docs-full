# Safety, approvals, and permissions

Source: /vibe/code/safety-approvals-permissions

> Control what Vibe Code can run with agents, smart approve, trusted folders, per-tool permissions and bash allow and deny lists.

Vibe Code can read files, edit code, run shell commands, and call external tools **on your behalf**. To keep you in control of what runs and what changes, Vibe Code uses **layered controls**:

- **Approval policies** define which tool calls run without asking.
- **Agents** define what the session is: instructions, model, and tools. An agent can make a tool stricter, but never looser than the approval policy.
- **Trusted folders** define whether Vibe can load project-level configuration, skills, and agent files from the current directory.
- **Per-tool permissions** let you tighten or loosen access for specific tools.

Vibe also asks for confirmation whenever a tool tries to read, write, or run a command **outside the working directory** and the directories added with `--add-dir`, unless every tool call is auto-approved (`auto-approve` policy or `--auto-approve`). To refuse these calls instead, see [Access outside the working directory](#access-outside-the-working-directory). It also asks before a tool reads or edits `.env` and `.envrc` files, even when the tool's permission is `always`. A path listed in the tool's [`allowlist`](/vibe/code/cli/configuration-reference#per-tool-permissions-tools-tool_name) skips both checks.

This page explains how those controls work and how they interact.

### Approval policies

The approval policy defines which tool calls Vibe runs without asking. It doesn't depend on the [agent](/vibe/code/cli/agents): switching agents keeps the policy, and switching policies keeps the agent.

| Policy | Approval behavior | Use for |
|---|---|---|
| `ask` | Asks before running any tool. | Exploring an unfamiliar codebase, or any work where you want to vet each action. |
| `accept-edits` | **Default.** Auto-approves file edits. Still asks for shell commands and other sensitive tools. | Day-to-day work and refactors you have already scoped. |
| `smart-approve` | Classifies each tool call. Runs the calls it judges safe and asks you before risky ones. See [Smart approve](/vibe/code/safety-approvals-permissions#smart-approve). | Day-to-day work with fewer approval prompts. |
| `auto-approve` | Skips approval prompts for every tool, including shell commands. Your administrator can [disable it](/vibe/code/cli/admin-config#block-auto-approve). | Trusted, sandboxed environments only. **Use with care**. |

Pick a policy at launch with `--approval-policy`, or press `Shift+Tab` in an interactive session to cycle through the policies:

```bash
vibe --approval-policy ask
```

To pick a policy from a list, click the policy on the input box's top border, or select it in [navigation mode](/vibe/code/cli/work-with-cli#navigate-with-the-keyboard) and press `Enter`. In the mode picker, `Enter` switches the session and saves the policy as your default, and `s` switches this session only.

Set the default policy for interactive and programmatic sessions in `config.toml`:

```toml
default_approval_policy = "ask"
```

To skip approval prompts for one run, pass `--auto-approve` (or its alias `--yolo`). A new session then starts on `auto-approve`, whatever its agent, and you can leave it with `Shift+Tab`. A resumed or continued session switches to `auto-approve` too. Vibe ignores these flags when your administrator sets `enable_auto_approve = false`.

Under `auto-approve`, a tool that the [agent](/vibe/code/cli/agents#custom-agents) sets to `ask` runs without prompting, and a tool it sets to `never` stays disabled.

For the VS Code extension, see [Agents](/vibe/code/vs-code-extension/agents).

> **Warning:**
>
> In **programmatic mode** (`vibe --prompt …`), Vibe uses your `default_approval_policy` like in interactive sessions, and disables interactive tools such as `ask_user_question`. Nobody can answer an approval prompt, so Vibe denies every tool call that needs approval. Pass `--auto-approve` (or `--yolo`) to skip approval prompts, only in a sandboxed environment. Vibe ignores these flags when your administrator sets `enable_auto_approve = false`.

#### Smart approve

Many approval prompts are for actions you approve anyway. The `smart-approve` policy skips those prompts and still asks you before risky actions.

Select it with `Shift+Tab`, or start a session with it:

```bash
vibe --approval-policy smart-approve
# or
vibe --smart-approve
```

Smart approve is rolling out gradually. If it doesn't appear when you press `Shift+Tab`, start Vibe with one of the commands above or set `default_approval_policy = "smart-approve"`.

For each tool call that needs approval, Vibe goes through these steps in order:

1. **Applies your permission rules first.** Allowlisted commands run without a check, except [risky `git push` commands](#session-approvals), and denylisted commands stay blocked. See [Per-tool permissions](/vibe/code/safety-approvals-permissions#per-tool-permissions).
2. **Reuses approvals you already gave** in the current session. See [Session approvals](#session-approvals).
3. **Classifies the call.** A model judges the call from your request and the tool arguments. Calls that it judges safe run immediately, with a note that explains why Vibe approved them.
4. **Holds back risky calls.** Vibe sends the reason back to the agent so that it can try a safer approach. Vibe asks you to confirm when the agent repeatedly makes risky calls, retries the same call, or when the classifier can't reach a verdict.

A call flagged as risky never runs without your confirmation. In programmatic mode, no one can confirm, so Vibe denies risky calls.

Smart approve also always asks before a command prints a whole file that often holds secrets, such as a shell startup file, your git config, or a file you [marked as sensitive](/vibe/code/cli/configuration-reference#sensitive-file-protection-sensitive_patterns), such as a project `.env`.

> **Warning:**
>
> Smart approve is a classifier, not a sandbox. A call that it judges safe runs with the same access as your user account. Smart approve reduces prompts, but it doesn't limit what the agent can do. If you work with untrusted code or sensitive credentials, use the `ask` policy or an isolated environment.

#### Session approvals

When smart approve asks, **Allow for remainder of this session** covers the kind of call the prompt names, not only that call:

- Reading files under the same folder outside the working directory. The session approval never covers a folder that holds credentials, such as `~/.ssh`.
- Commands that start with a read-only command, such as `grep`, or a `gh` command that only reads from GitHub, such as `gh pr view` or `gh run list`.

Vibe remembers any other command, such as a script or a command that writes files, exactly as you approved it. **Always allow** never covers more than the call you approved.

Smart approve asks about these calls every time, even after a matching approval:

- Writes to protected files: files that decide what runs later, such as git hooks or shell startup files.
- Shell commands that write outside the working directory.
- Reads of credential files.
- Risky `git push` commands, and git commands that skip repository hooks (`--no-verify`, or `-n` on `git commit` or `git am`).

Smart approve also asks before a call that names a file granting access to the machine, such as `~/.ssh/authorized_keys`, `sshd_config`, or `sudoers`, or that runs `ssh-copy-id` or `visudo`. Only an approval of that exact call earlier in the session skips the question.

A risky push is a force-push, a push that deletes or prunes remote branches, a push of every branch, or a push to `main`, `master`, or `release/*`. Smart approve asks about it even when your [`allowlist`](#bash-allow-and-deny-lists) allows `git push`.

#### Unanswered approval prompts

Under smart approve, an approval prompt that you don't answer within 5 minutes times out: Vibe denies the call, and the agent keeps working. After 3 timeouts in a row, Vibe denies the next calls that need approval without asking, until you answer a prompt or send a message.

To change the delay, set `approval_timeout_seconds` in `config.toml`, or the `VIBE_APPROVAL_TIMEOUT_SECONDS` environment variable. A value you set applies under every approval policy, and `0` turns the timeout off:

```toml
approval_timeout_seconds = 900
```

#### Choose the smart approve model

Each classification is a separate model call, and it can use a different model from your session. Vibe picks the classifier model in this order:

1. The model you set with `smart_approve` in `[utility_models]`.
2. Otherwise, a small, fast Mistral model, when your Mistral provider serves one.
3. Otherwise, your session's model, which can cost more per call.

Set `smart_approve` to the `alias` of one of your `[[models]]` presets, or to `active` to always use the session's model:

```toml
[utility_models]
smart_approve = "classifier"

[[models]]
name = "mistral-small-latest"
provider = "mistral"
alias = "classifier"
```

A smaller model adds less latency and cost to each tool call. A larger model can classify risk more accurately. If the alias doesn't match a configured model, or `allowed_models` excludes it, Vibe shows a warning and falls back to automatic selection.

For all the keys, see [`[utility_models]`](/vibe/code/cli/configuration-reference#utility-models-utility_models) in the configuration reference.

### Trusted folders

A project can ship its own Vibe configuration (like agents, skills, MCP servers, and tool permissions) in a `.vibe/` directory at the repository root. Because that configuration **changes how Vibe behaves**, Vibe will only load it from directories **you have explicitly trusted**.

Trustable content includes any of the following in the directory or its ancestors:

- A `.vibe/` directory with a `config.toml`, `hooks.toml`, or `skills.toml` file, or an `agents/`, `skills/`, `prompts/`, `plugins/`, or `tools/` subdirectory
- An `.agents/skills/` directory (Agent Skills standard skills)
- An `AGENTS.md` file (project-level agent instructions)

How it works:

- When you start an interactive session in a directory that contains trustable content and that you haven't trusted, Vibe asks whether to trust it. If you choose **Don't trust**, Vibe asks again next time.
- The trust dialog lists the trustable files it detected. Choose **Trust folder**, **Trust full repo** (offered when you start Vibe in a subdirectory of a git repository), or **Don't trust**. The dialog doesn't analyze these files, so review them yourself.
- Vibe stores trusted directories in `~/.vibe/trusted_folders.toml`. Run `/trusted-folders` to review or change them; changes apply to the next trust check of running sessions without a restart (a session keeps the project config it already loaded).
- If you decline or have not yet trusted a directory, project-level configuration is ignored and Vibe prints a warning. User-level configuration in `~/.vibe/` still applies.

> **Tip:**
>
> Before trusting a directory, treat its `.vibe/` configuration the same way you would treat any other code in the repository: review it, especially the MCP server definitions and tool permissions, since they can grant Vibe access to external services or local commands.

#### Temporary trust (CLI)

The `vibe --trust` flag trusts the working directory for the current invocation only and does not persist.

**Programmatic mode never prompts for trust.** Use `--trust` to grant temporary trust when scripting Vibe.

```bash
# Trust the current project for one run, then exit
vibe --trust --prompt "Summarize the project structure"
```

`--worktree` also trusts its worktree for the run. Vibe loads project configuration from directories added with `--add-dir` without asking for trust, so only add directories you trust.

### Per-tool permissions

Beyond approval policies, you can lock down or open up individual tools in `config.toml`. This applies to built-in tools (`read_file`, `write_file`, `edit`, `bash`, etc.) as well as MCP tools and connector tools.

> **Note:**
>
> Some built-in tools were renamed: `read` is now `read_file`, and `search_replace` is now `edit`. Vibe migrates the old names in your configuration files automatically.

#### Enable or disable tools

Toggle tools globally using exact names, globs, or regex patterns:

```toml
# Only allow reading files and loading skills
enabled_tools = ["read_file", "skill"]

# Or disable a specific class of tools
disabled_tools = ["bash"]
```

#### Set per-tool permissions

Set when Vibe should ask before using a tool, always allow it, or never allow it:

```toml
[tools.read_file]
permission = "always"

[tools.bash]
permission = "ask"

[tools.write_file]
permission = "never"
```

#### Bash allow and deny lists

For the `bash` tool, you can also allow or block **specific commands** by prefix. Some read-only commands (`ls`, `pwd`, `cat`, `jq`, `git status`, etc.) are auto-allowed by default. Set `allowlist` and `denylist` to choose the commands Vibe always runs or always blocks. Each setting replaces its default list, so include the defaults you want to keep:

```toml
[tools.bash]
permission = "ask"
allowlist = ["git status", "pnpm test"]
denylist = ["rm -rf"]
```

To add commands without replacing the defaults, list them in `allowlist_extra` instead. When you choose **Always allow** at an approval prompt, Vibe saves the command there:

```toml
[tools.bash]
allowlist_extra = ["npm test", "uv run"]
```

#### Access outside the working directory

By default, Vibe asks before a file or shell tool reaches a path outside the working directory, even through a symbolic link. Set `outside_workdir = "deny"` to refuse these calls instead: the agent gets an error and keeps working. Set it for every tool, or per tool:

```toml
outside_workdir = "deny"

[tools.read_file]
outside_workdir = "ask"
```

Paths in a tool's `allowlist`, directories added with `--add-dir`, and the worktrees Vibe creates for the same repository stay allowed. Shell tools only check paths written in the command, not paths a script builds, so keep a shell tool that must stay inside the working directory on `ask`.

#### MCP and connector tools

MCP tools are addressed as `{server_name}_{tool_name}`. For example, to always allow a `get` tool exposed by an MCP server named `fetch_server`:

```toml
[tools.fetch_server_get]
permission = "always"
```

See [MCP servers](/vibe/code/cli/mcp-servers) for the full configuration model and [Configuration](/vibe/code/cli/configuration) for the precedence between user and project settings.

### Approval model

The approval model is consistent across the CLI, the VS Code extension, and Vibe Code Web. How you act on approvals differs by surface:

**CLI**

Approval prompts appear at the bottom of the terminal. A prompt offers up to four answers: **Allow once**, **Allow for remainder of this session**, **Always allow**, and **Deny**. A file edit inside the working directory can be allowed for the session at most: to approve edits automatically, use the `accept-edits` policy. Use the keyboard, or click an answer:

| Key | Action |
|---|---|
| `1` to `4` | Choose the answer at that position, in the order shown. |
| `y` | Allow the action once. |
| `n` or `Escape` | Deny the action. |
| `Up` / `Down` | Move between answers. |
| `Enter` | Choose the highlighted answer. |

Some prompts offer fewer answers. When smart approve [asks every time](#session-approvals), such as for a write to a git hook or a shell startup file, a read of a credential file, or a risky push, the prompt offers only **Allow once** and **Deny**.

The label on the input box's top border shows the active approval policy, after the agent's name when the agent isn't `default`. Switch policies mid-session with `Shift+Tab` or by clicking the label, or restart with `vibe --approval-policy <name>`.

**VS Code extension**

Approval prompts appear inside the Mistral Vibe side panel.

| Shortcut | Action |
|---|---|
| `Mod+Y`* | Approve the tool action. |
| `Mod+Alt+Y`* | Approve an alternate option. |
| `Mod+Shift+Y`* | Apply a broader permission choice (for example, always allow). |
| `Mod+Alt+N`* | Reject the tool action. |
| `Escape` | Cancel or blur the current input state. |

**`Mod` means `Command` on macOS and `Ctrl` on Windows or Linux.*

> **Info:**
>
> Agent selection is available through the agent selector at the bottom of the panel (see [Agents](/vibe/code/vs-code-extension/agents)). A dedicated UI for per-tool permissions is still coming soon; in the meantime, configure them through the same `config.toml` files used by the CLI.

**Vibe Code Web**

Vibe Code Web runs sessions in a managed sandbox tied to a GitHub repository. Approvals appear in the browser UI, and repository-level actions (creating branches, pushing commits, opening pull requests) follow the GitHub permissions you granted when connecting the repository.

### Best practices

- **Start in `ask` or a [plan agent](/vibe/code/cli/agents#create-a-plan-agent) for unfamiliar code.** Review each action, or agree on a plan, before granting broader edit or shell access.
- **Commit before risky runs.** A clean baseline gives you an instant rollback (`git reset --hard`) when something goes wrong.
- **Use `accept-edits` for scoped refactors** and review the diff before committing.
- **Use `smart-approve` to reduce approval prompts** in day-to-day work. It still asks before risky actions, but it isn't a sandbox.
- **Reserve `auto-approve` for disposable environments** (containers, CI runners, ephemeral VMs). Never use it on machines that hold SSH keys, cloud credentials, or production access.
- **Trust deliberately.** Review a repo's `.vibe/` configuration the first time, and again whenever it changes.
- **Tighten MCP and connector tools.** Anything touching external systems should be `permission = "ask"` even under `accept-edits`.
- **Version-control your `.vibe/` config** so the team can review and reproduce the safety decisions.
- **Revoke access you no longer need.** Vibe Code Web GitHub connections, MCP credentials, and connector authorizations should be removed when a project ends.
