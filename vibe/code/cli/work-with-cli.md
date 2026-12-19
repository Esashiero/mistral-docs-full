# Work with the CLI

Source: /vibe/code/cli/work-with-cli

> Use the Vibe Code CLI in interactive or programmatic mode: reference files, run slash and shell commands, and review changes before they apply.

Once the CLI is installed and your API key is set, you're ready for day-to-day work. The CLI runs in **two modes**: *interactive* for chat and exploration, and *programmatic* for scripting and CI.

### Start the CLI in your project

Navigate to your project root and run:

```bash
vibe
```

You can also start with an initial prompt:

```bash
vibe "Refactor the main function in cli/main.py to be more modular."
```

The CLI launches a terminal chat interface. From there, you can iterate on coding tasks, reference files, run shell commands, and switch agents or approval policies without leaving the terminal.

To start on another model without changing your `active_model`, pass `--model ALIAS`. `--thinking LEVEL` sets the thinking level, such as `low` or `high`, without saving it. Both apply only to a new session.

### Interactive mode

Interactive mode is the default. Use it for exploration, multi-step tasks, and any work that benefits from review and follow-up.

#### Reference files with `@`

Prefix a path with `@` to attach a file to your prompt. The CLI provides autocompletion as you type:

```txt
> Read the file @src/agent.py and suggest improvements.
```

In the suggestions, press `Tab` on a folder to open it, or `Enter` to insert the highlighted path. To attach a file outside the project, start the path with `~/`, `../`, or `/`: the suggestions then list one directory at a time, like a shell. In your home folder, its standard folders (such as Documents and Downloads), and system folders (such as `/` and `/usr/`), Vibe skips indexing and `@` completes only paths starting with `./`, `../`, `~/`, or `/`.

To attach an image, `@`-mention it or paste its file path. Images work when the active model supports them or when a `vision_model` is configured. Otherwise, the model receives `[Image]` and a link to the image file instead.

You can also paste an image from the clipboard with `Ctrl+V`, `Alt+V`, or `/paste-image`, including an image file copied in your file manager. Use `Alt+V` in terminals that keep `Ctrl+V` for their own paste, such as Windows Terminal. On Linux, clipboard images need `wl-clipboard` (Wayland) or `xclip` (X11).

When the active model supports images, the agent can also open an image file from your project with `read_file` and see it, for example a screenshot or a diagram you ask it to look at.

#### Mention a plugin with `@`

Typing `@` also lists the [plugins](/vibe/code/cli/plugins) the session runs, above the files. Pick one to insert it as a colored `@plugin-name` chip: the agent then prefers that plugin's skills and tools for the request.

#### Run built-in commands with `/`

Type `/` to open the slash-command picker with autocompletion. Use it for built-in commands like `/help`, `/model`, `/config`, or any command exposed by an installed skill. See [Commands and shortcuts](/vibe/code/cli/commands-shortcuts) for the full list.

```txt
> /model
```

#### Run shell commands with `!`

Prefix a command with `!` to run it directly in your shell, bypassing the agent:

```txt
> !ls -l
```

The agent sees the command and its output as context for your next message. Inside a `!` command, `@` completes files only: press `Tab` to insert the shell-quoted path without `@` (`Enter` runs the command as typed unless you picked a suggestion with the arrow keys or the typed path already names it).

Commands that Vibe runs on your machine, whether the agent's shell commands or your `!` commands, get `VIBE_SESSION=1` in their environment. Scripts can check it to detect that they run under Vibe.

#### Send messages while the agent works

Press `Enter` while the agent works to queue a message. Vibe sends all queued messages together when the turn ends. To hand them to the agent before the turn ends, press `Enter` again with an empty input. When the agent only waits for subagents or background commands, your message reaches it at once.

Press `Up` to select a queued message, then `Enter` to edit it or `Backspace` to remove it. `Escape` interrupts the agent and pauses the queue; press `Enter` to send the paused messages.

Shell (`!`) commands need an idle agent: while it works, Vibe refuses them with a notice above the input. While a `!` command runs, messages you send wait for it to end, so the agent sees its output. `Escape` interrupts the command. Most slash commands wait for the turn to end: press `Escape` to cancel the waiting command, or `Tab` to interrupt the turn and run it now. `/compact` instead queues in order with queued prompts and holds prompts typed after it until compaction finishes. When Vibe shows `Enter` to `compact now`, press `Enter` with an empty input to interrupt the turn and compact. `Ctrl+C` removes the newest queued item first. Read-only commands such as `/status`, display settings such as `/theme`, `/branch`, and `/sessions` run right away. `/model` and `/thinking` open too, and the model or level you pick applies when the turn ends.

The **» Queued** header above queued messages shows the queue's keys: `Enter` to steer the agent with them, and `Ctrl+C` to cancel the last queued message.

#### Ask a side question with `/btw`

Run `/btw` with a question to ask about the conversation without interrupting the agent:

```txt
> /btw why did you pick this approach?
```

The session's model answers from the conversation so far, without tools. The question and its answer open in a thread inside the conversation, with its own input box for follow-up questions. The agent keeps working and never sees the thread. Press `Escape` to fold the thread, and click it to open it again.

#### Useful in-session shortcuts

| Shortcut | Action |
|---|---|
| `Shift+Tab` | Cycle through approval policies (ask, accept-edits, smart-approve, auto-approve). |
| `Ctrl+O` | Toggle the tool output view. |
| `Ctrl+X` | Walk the conversation and the status rail from the keyboard. See [Navigate with the keyboard](#navigate-with-the-keyboard). |
| `Ctrl+G` | Edit the current input in an external editor. |
| `Ctrl+R` | Search your prompt history. |
| `Escape` | Interrupt the current operation. |

See [Commands and shortcuts](/vibe/code/cli/commands-shortcuts) for the full list of slash commands and shortcuts.

While a long turn runs, Vibe sometimes shows a tip about a shortcut or command. To turn tips off, set `enable_user_hints = false` in `config.toml` or with `/config`.

The top border of the input box shows the active model and its thinking level, then the approval policy. Click the model to open `/model`, or the policy to [switch it](/vibe/code/safety-approvals-permissions#approval-policies).

The footer shows the working directory and how much of the context window is used. Click the working directory to copy the whole path. Click the token counter to open `/context`.

With a Mistral plan and a Mistral model, the footer also shows how much of your organization's monthly Vibe Code usage is spent, if you're allowed to see it. Without pay-as-you-go, the gauge turns yellow, then red, as usage nears the limit. With pay-as-you-go, it reads `PAYG`.

Click the usage gauge, or run `/usage`, to open the usage view: your plan, how much of the monthly allowance is used, its reset date, and whether pay-as-you-go is on. Below, it shows the session's statistics, as `/status` does. Press `Escape` to close it.

#### Status rail

The status rail sits at the right of the loading line, above the input box. It shows one chip per item, each a count then a name, separated by `·`:

| Chip | Shows |
|---|---|
| `◷ loop in 5m` | The next run of your [scheduled loops](#schedule-loops). |
| `◐ 1 agent` | Subagents. |
| `▪ 2 tasks` | Background tasks. |
| `● PR #123` | The session's pull or merge request, or `● 2 PRs` when there are several. The dot is green when open (with a red `✗` when action is needed), yellow in a merge queue, purple when merged, red when closed, and grey when it's a draft. A bold label means a new PR or a status change you haven't seen yet. |
| `▶ goal 4m` | The goal: the time spent while it runs, `‖ goal paused` when paused, and `✓ goal` once complete. |
| `≡ 2/5` | The todo list: done items over total. |
| `⌕ search` | Conversation search across messages, tool calls, and tool output (same as `/find` and `Ctrl+/`). |

To open an item's window in place of the input box, press `Ctrl+X`, then the item's key: `o` loops, `s` subagents, `b` background tasks, `p` pull requests, `g` goal, `t` todo list, or `/` search. You can also click a chip to open its window, and click it again to close it. In [navigation mode](#navigate-with-the-keyboard), `Left` and `Right` move between the chips, and `Enter` opens one. `Escape` goes back.

A window grows up to a third of the screen. Press `Ctrl+F` in a window to grow it to the terminal's height, and again to shrink it back.

Each window has its own keys:

- **Loops**: the same list and keys as `/loop`.
- **Subagents**: `Enter` views the highlighted subagent.
- **Background tasks**: `s` stops the highlighted task. `Enter` shows its live output, where `/` searches it.
- **Pull requests**: the same list and keys as `/pr`. A session tracks PRs and MRs it creates or checks out, plus the branch's open or draft PR or MR when you start in or `/cd` to a linked git worktree (unless from a fork). Ask the agent to follow or stop following a GitHub PR to add or remove it from the list.
- **Goal**: `p` pauses or resumes, `e` edits, and `c` clears the goal.
- **Todo list**: `Up`/`Down` scroll.

To hide the PR chip, set `enable_pr_monitoring = false`.

#### Navigate with the keyboard

Press `Ctrl+X` to enter navigation mode. It starts on the newest item on screen:

- `Up` and `Down` move between messages, tool calls, and groups. `Right` unfolds an item, `Left` folds it, and `Space` or `Enter` toggles it. On a running `bash` command, `Space` or `Enter` shows its output as it prints. On a subagent call, `Enter` opens the subagent's view. On a prompt with collapsed long pastes (`[Pasted N characters]`), `Space` or `Enter` expands or collapses all its pastes; you can also click an individual paste placeholder to toggle it.
- `c` copies the item as shown, `m` copies an answer's Markdown, and `r` rewinds to a prompt.
- `Down` past the newest item reaches the status rail chips, then the model, thinking level, and approval policy on the input box, then the working directory, usage gauge, and context gauge in the footer. `Enter` opens the selected one, or copies the working directory.
- From anywhere in navigation mode, press the letter shown next to a target: a [status rail](#status-rail) letter opens its window, `e` opens the model picker, `i` the thinking level picker, `a` the approval policy picker, `u` opens `/usage`, and `x` opens `/context`. `w` copies the working directory.

Press `Escape` to leave navigation mode.

#### Work toward a goal

Give the session a goal with `/goal`, and Vibe keeps working on it, turn after turn, until it's done:

```txt
> /goal make every test in tests/api pass
```

While the goal is active and the agent is idle, Vibe starts the next turn on its own, after any queued messages. The goal stops when the agent marks it complete or blocked, or when it reaches its token or cost budget. Press `Escape` to pause it.

Run `/goal` without an argument to see the goal's status, tokens used, estimated cost (when the model has configured prices), and time spent. `/goal edit` changes the objective, the token budget, and the cost budget in USD (available when the active model has non-zero configured prices), and `/goal pause`, `/goal resume`, and `/goal clear` manage it. `max_goal_token_budget` in `config.toml` caps a goal's token budget, and is the budget of a goal set without one. Models from Mistral's model catalog don't include prices by default: add a partial `[[models]]` entry naming the model's `alias` with price fields to track or cap cost. The budget applies to estimated costs only. Usage from models without configured prices is excluded from both the estimate and the budget.

A resumed session brings its goal back paused, and Vibe offers to resume it. Goals aren't available in programmatic mode.

#### Schedule loops

Use `/loop` to schedule a recurring prompt in plain language:

```txt
> /loop every two minutes check the build
```

A loop runs only while the session is open and idle. It comes back when you resume the session, and doesn't run while Vibe is closed.

Run `/loop` without an argument, click the loop chip on the [status rail](#status-rail), or press `Ctrl+X` then `o` to open the loop manager. It lists each loop with its schedule and next run:

- `n` adds a loop: a title, a schedule (an interval such as `10m`, or a five-field cron expression), and its instructions.
- `Enter` or `e` edits the highlighted loop's title, schedule, or instructions.
- `r` runs the highlighted loop now, as soon as the session is idle, and keeps its schedule.
- `d` deletes the highlighted loop.
- `Escape` closes the manager.

You can also ask the agent to list your loops, change a loop's instructions or schedule, or delete one.

### Programmatic mode

Programmatic mode is built for **scripting, CI jobs, and any non-interactive use**. Use the `--prompt` (`-p`) flag to run a single task and exit:

```bash
vibe --prompt "Analyze the codebase" --max-turns 5 --output json
```

You can also read the prompt from a file with `--prompt-file PATH`, or pipe it on stdin with `-p` and no text.

Programmatic mode doesn't start the chat interface and disables interactive tools such as the question prompt. It runs with your `default_agent` and your `default_approval_policy` (`accept-edits` unless you change it). Nobody can answer an approval prompt, so Vibe denies any tool call that needs one. To approve every tool call, pass `--auto-approve` (or its alias `--yolo`):

```bash
vibe --prompt "Fix the failing tests" --auto-approve
```

If your administrator sets [`enable_auto_approve = false`](/vibe/code/cli/admin-config#block-auto-approve), Vibe ignores `--auto-approve`. Allow the tools the run needs with [`permission = "always"`](/vibe/code/safety-approvals-permissions#set-per-tool-permissions) or an [`allowlist`](/vibe/code/safety-approvals-permissions#bash-allow-and-deny-lists) instead.

Useful options:

- `--model ALIAS` runs a new session on that model without changing your `active_model`.
- `--thinking LEVEL` runs a new session at that thinking level, such as `low` or `high`, without saving it.
- `--session-id UUID` starts the new session under a hyphenated UUID you pick, so you can continue it later with `--resume UUID`. Can't be combined with `-c` or `--resume`, and fails if a saved or open session already uses that ID.
- `--system-prompt-file PATH` replaces Vibe's own instructions in the system prompt with the file's text. Project context and `AGENTS.md` files still follow it.
- `--max-turns N` caps the number of assistant turns. **Recommended** to bound run length.
- `--max-tokens N` caps the total prompt and completion tokens for the run, subagents included.
- `--max-price DOLLARS` caps the cost of the run, subagents included. A model without a price counts as free, so its calls never count toward the limit.
- `--time-limit SECONDS` stops the run after a deadline. You can resume the session later. `SIGTERM` stops a run the same way.
- `--enabled-tools TOOL` restricts which tools the agent can use, and disables all others. Supports exact names, glob patterns (`bash*`), and regex with the `re:` prefix (`re:^serena_.*$`). Repeat the flag for several tools.
- `--disabled-tools TOOL` disables tools after `--enabled-tools` filtering. Repeat the flag for several tools.
- `--output text|json|streaming` sets the output format. `text` (default) prints the final answer, `json` prints the session messages as a JSON array when the run ends, and `streaming` prints one JSON object per message as the run progresses.
- `--output-dir DIR` writes an `export.json` file (Vibe version, effective config, token usage, cost, stop reason, and outcome) and a copy of the session to `DIR`, however the run ends. The export also lists each subagent with its status, model, token usage, cost, and steps, and copies its session.

Before it exits, a programmatic run waits for the subagents its last turn left running. `--time-limit` and other stops interrupt them.

Vibe reports each denied tool call on stderr, and in the `warnings` of `export.json` when you pass `--output-dir`. If the agent finishes without an answer, Vibe says so on stderr.

> **Warning:**
>
> `--max-price` relies on the model prices in your config file, which can be missing or outdated. Treat the reported cost as **indicative only**, not as a hard budget limit.

The exit code tells you how the run ended:

| Exit code | Meaning |
|---|---|
| `0` | The agent finished. |
| `1` | The run couldn't start, for example because of an invalid flag or config. |
| `2` | The model API or the runtime failed. |
| `3` | The agent stopped before finishing: a limit was reached, the run was stopped, or the model declined to answer. |

### Choose how the CLI handles approval

By default, the CLI uses the `accept-edits` approval policy, which auto-approves file edits and asks before other actions. To start with another policy, pass `--approval-policy`:

```bash
vibe --approval-policy ask
```

In an interactive session, press `Shift+Tab` to switch policies. See [Approval policies](/vibe/code/safety-approvals-permissions#approval-policies) for every policy and how to set a default.

### Review changes before they apply

For tasks with substantial file edits or shell commands, the CLI:

1. Shows a **preview** of the change or command before running it.
2. **Asks for confirmation**, unless the active approval policy auto-approves.
3. **Displays the result** after each step.

> **Tip:**
>
> Use the `ask` approval policy when you want to review every tool call, file edits included, before it runs. See [Approval policies](/vibe/code/safety-approvals-permissions#approval-policies).

Vibe CLI doesn't watermark the text it generates. Files that the agent writes on your computer, including the files it commits, don't carry Content Credentials, because they don't pass through a Vibe download point. See [Content Credentials in Vibe](/vibe/work/web/content-credentials).

### Trust folders

The CLI checks whether the current working directory is trusted before loading project-level configuration, skills, or agent files. The first time you run the CLI in **interactive mode** from a new directory that contains trustable files, it asks you to confirm the folder.

Trust enforcement applies in **both** interactive and programmatic modes, but the confirmation prompt only appears interactively. In programmatic mode, use `vibe --trust` to grant temporary trust for the current invocation only.

Vibe stores trusted folders in `~/.vibe/trusted_folders.toml`. Run `/trusted-folders` to review or change them; changes apply to the next trust check of running sessions without a restart (a session keeps the project config it already loaded).

When you start Vibe in your home directory or another risky folder, it shows a warning at startup. To hide it, set `show_dangerous_directory_warning = false`.

### Continue or resume sessions

The CLI can pick up where you left off:

- `vibe --continue` (or `-c`) resumes the last session of this terminal in the current directory, or the directory's most recent session when this terminal has none there.
- `vibe --resume` opens the Sessions page.
- `vibe --resume SESSION_ID` resumes a specific session. Pass the full ID or the 8-character short ID that Vibe shows. In programmatic mode, combine `-p` with `--continue` or `--resume SESSION_ID` to continue a saved session.
- `vibe --session-id UUID` starts a new session under a hyphenated UUID you choose, so a launcher or script can resume it later with `vibe --resume UUID`. Can't be combined with `-c` or `--resume`.
- `/sessions`, `/resume` (or `/continue`), or `Left` on an empty input opens the Sessions page inside a session.
- `/branch` forks the current conversation into a new session that you can resume later, and leaves the current session unchanged.
- `/rewind` (or `Escape` twice on an empty input) goes back to an earlier message to edit and continue from there, rewind past a goal, or summarize everything before or after a message.

The Sessions page lists every saved session, grouped by project, with the current project first, and previews the end of the highlighted conversation. The preview also shows the session's short ID, the one `vibe --resume` takes. The page reopens where you left it. Its keys:

- `Enter` opens the highlighted session. Vibe moves to its folder, and asks you to trust the folder first if needed.
- `/` searches, and `s` sorts by last activity or creation date.
- `c` keeps only the current folder's sessions.
- `r` renames the highlighted session, `a` archives it, and `u` marks it unread or read again. `.` shows archived sessions.
- `?` lists every key, and `Escape` takes you back to your session.

To keep the conversation but work in another folder, run `/cd PATH`. The path works like a shell `cd`: relative to the session's folder, `~` or no path for your home directory, and `-` for the folder you left with the last `/cd`. Vibe asks you to trust a new folder first.

A resumed or continued session keeps the agent, approval policy, and model it last ran on, even if your defaults changed or you pass another `--agent`. Switch them inside the session to change them. Passing `--approval-policy`, `--auto-approve`, or `--agent` with a policy name switches the resumed session to that policy. If that agent is no longer available, Vibe uses `--agent` or your `default_agent` instead. If that approval policy is no longer available, the session continues in `ask` and Vibe tells you.

If you quit with `Ctrl+D` or `/exit` while the agent is replying, resuming the session carries on that turn, and a pending approval or question still waits for your answer. To stop the turn instead, press `Ctrl+C`.

`--continue` only picks among sessions started in the current directory. The Sessions page and `--resume SESSION_ID` work across folders.

To choose which terminal `--continue` follows, set `VIBE_TERMINAL_KEY` to a name of your own. Set it to an empty value to resume the directory's most recent session from any terminal.

Session continuation requires session logging, which is enabled by default. If resume stops working after editing your configuration, make sure logging is still enabled in `~/.vibe/config.toml`:

```toml
[session_logging]
enabled = true
```

### Work in a git worktree

Use `--worktree` to run a session in its own [git worktree](https://git-scm.com/docs/git-worktree), so the agent's changes stay apart from your current checkout:

```bash
vibe --worktree my-feature
```

Vibe creates the worktree under `~/.vibe/worktrees/` on a branch named `my-feature`, or reuses it if it already exists. Without a name, Vibe names the worktree after your prompt. Put the prompt first, because `--worktree` reads the next argument as the name:

```bash
vibe "Fix the login bug" --worktree
```

When an interactive session ends, Vibe removes a worktree it created if it holds no changes, and asks you otherwise. Programmatic runs leave the worktree in place.

On macOS, and on Linux file systems that support copy-on-write such as Btrfs and XFS, Vibe creates new worktrees of a trusted repository from a template checkout, so they take less disk space and are created faster. To create regular checkouts instead, set `worktree_copy_on_write = false`.

`--worktree` trusts the worktree for that run, so you don't need `--trust`. Combine it with `-c` or `--resume` to resume a session started in that worktree.
