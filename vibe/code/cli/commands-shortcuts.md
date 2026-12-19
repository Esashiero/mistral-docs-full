# Commands and shortcuts

Source: /vibe/code/cli/commands-shortcuts

> Control a Vibe session from the terminal with built-in slash commands and keyboard shortcuts.

Use **slash commands** and **keyboard shortcuts** to control a Vibe session without leaving the terminal.

### Slash commands

Type `/` in the CLI prompt to open the slash-command picker. Autocomplete suggests matching commands as you type. The table below lists the built-in commands.

> **Tip:**
>
> [Skills](/vibe/code/cli/skills) can also expose themselves as slash commands. If you see a `/` command that isn't in this list, it probably comes from a local skill (check `~/.vibe/skills/` or your project's `.vibe/skills/`), or from a [plugin](/vibe/code/cli/plugins) when its name has a `plugin-name:` prefix.

| Command | Alias | Description |
|---|---|---|
| `/agent` |  | List agents, or switch the session to one |
| `/branch` | `/fork` | Fork the current conversation into a new resumable session, leaving this session unchanged. Resume the copy with `vibe --resume <id>`. |
| `/btw` |  | Ask a side question without interrupting the agent or adding to the conversation |
| `/cd` |  | Move this session to another folder, keeping the conversation |
| `/clear` | `/new` | Start a new conversation. Optionally pass a prompt to seed it. |
| `/compact` |  | Compact conversation history by summarizing. Optionally pass instructions to guide the summary |
| `/config` |  | Edit config settings |
| `/context` |  | Show what fills the context window (system prompt, skills, conversation) |
| `/copy` |  | Copy the last agent message to the clipboard |
| `/data-retention` |  | Show data retention information |
| `/debug` |  | Toggle debug console |
| `/exit` | `:q`, `:quit`, `exit`, `quit` | Exit the application |
| `/find` |  | Search messages and tool output in the conversation |
| `/goal` |  | Set or view a goal Vibe keeps working on |
| `/help` |  | Show help message |
| `/hooks` |  | Browse, add, edit or delete the hooks this session runs |
| `/log` |  | Show path to current interaction log file |
| `/log-level` |  | Change the log level for this terminal, or save it in config.toml for new terminals. |
| `/logout` |  | Sign out of Mistral Vibe and clear stored credentials |
| `/loop` |  | Manage scheduled loops, or schedule one: /loop [schedule] [prompt] |
| `/mcp` | `/connectors` | Display available MCP servers and connectors. Pass a name to list tools; subcommands: add \<url> [--transport http\|streamable-http], status, login \<alias>, logout \<alias> |
| `/model` |  | Select active model |
| `/org` | `/workspace` | Switch active Mistral organization and workspace |
| `/paste-image` |  | Paste an image from the OS clipboard into the prompt |
| `/plugins` |  | Display the plugins this session is running |
| `/pr` |  | Show this session's pull requests and merge requests |
| `/proxy-setup` |  | Configure proxy and SSL certificate settings |
| `/raw` |  | Show agent messages as raw Markdown for easier copying |
| `/release-notes` | `/whatsnew` | Browse the release notes of every Vibe version |
| `/reload` |  | Reload configuration, agent instructions, and skills from disk |
| `/reload-plugins` |  | Re-pin this session's plugins and report what changed |
| `/rename` |  | Rename the current session |
| `/resume` | `/continue` | Open the Sessions page to resume a saved session |
| `/retry` |  | Retry a failed or interrupted response; optionally pass additional instructions |
| `/rewind` |  | Rewind to a previous message (or press Esc twice) |
| `/sessions` |  | Open the Sessions page: every session, grouped by project (or press ← on an empty prompt) |
| `/skills` |  | Browse and manage skills |
| `/status` |  | Display agent statistics and model and provider details |
| `/storage` |  | See how much disk Vibe uses and archive or delete old sessions |
| `/theme` |  | Select theme |
| `/thinking` | `/effort` | Select thinking level |
| `/trusted-folders` |  | Browse trusted and untrusted folders, toggle or forget one |
| `/usage` |  | Show Vibe plan usage, its reset date, and agent statistics |
| `/voice` |  | Configure voice settings |
| `/whoami` |  | Display the Mistral signed-in user, workspace, and plan |

### Keyboard shortcuts

> **Warning:**
>
> Some shortcuts may not work in every combination of terminal emulator, SSH session, or terminal multiplexer (such as tmux). See [Terminal support](/vibe/code/cli/terminal-support) for recommended terminals and workarounds.

| Shortcut | Action |
|---|---|
| `Enter` | Submit the message. |
| `Ctrl+J`, `Alt+Enter`, or `Shift+Enter` | Insert a new line. `Shift+Enter` works only in terminals that report it. |
| `Ctrl+C` | If text is selected, copy it. Otherwise, clear the input. With an empty input, deny the pending approval, remove the newest queued message, or interrupt the agent. When nothing is running, press twice to quit. |
| `Ctrl+D` | Delete the character to the right. With an empty input, press twice to quit, or once when `ask_confirmation_on_exit = false`. |
| `Ctrl+Z` | Suspend the CLI (macOS and Linux). |
| `Escape` | Interrupt the current operation or close the open dialog. If you interrupt before the agent starts answering, with an empty input, your prompt goes back to the input so you can edit and resend it. |
| `Escape` twice | Open rewind to go back to a previous message. With text in the input, clear the input instead. |
| `Left` with an empty input | Open the [Sessions page](/vibe/code/cli/work-with-cli#continue-or-resume-sessions). |
| `Ctrl+O` | Toggle tool output. |
| `Ctrl+G` | Edit the current input in an external editor. |
| `Up` or `Ctrl+P`, `Down` or `Ctrl+N` | Move to the previous or next line of the input. On the first or last line, recall your prompt history. |
| `Ctrl+B`, `Ctrl+F` | Move the cursor one character left or right. |
| `Ctrl+X` | Enter [navigation mode](/vibe/code/cli/work-with-cli#navigate-with-the-keyboard) to walk the conversation, the status rail, the input box, and the footer. Press a letter to open a [status rail](/vibe/code/cli/work-with-cli#status-rail) item, a picker, `/usage`, or `/context`, or `w` to copy the working directory. |
| `Ctrl+V` or `Alt+V` | Paste an image from the clipboard. |
| `Ctrl+S` | Outside history search, stash the input draft and clear the input. The draft comes back after you send your next message. Press `Ctrl+S` again to swap the input with the stash. |
| `Ctrl+R` | Search your prompt history. `Up`/`Ctrl+R` move to older matches, `Down`/`Ctrl+S` to newer ones, `Enter` loads the match into the input, and `Escape` restores your draft. |
| `Ctrl+/` | Search the messages, tool calls, and tool output of the conversation, like `/find`. |
| `Ctrl+T` | Start or stop voice recording when voice mode is on. `Escape` cancels the recording. |
| `Ctrl+Y` | Copy the current selection (macOS and Linux). With nothing selected, paste back the text last deleted with `Ctrl+K`, `Ctrl+U`, `Ctrl+W`, or `Alt+D`. |
| `Ctrl+Shift+C` or `Cmd+C` | Copy the current selection. |
| `Shift+Tab` | Cycle through [approval policies](/vibe/code/safety-approvals-permissions#approval-policies). |
| `Ctrl+F` in a status rail window | Grow the window to the terminal's height, or shrink it back. |
| `Shift+Up`, `Shift+Down` | Scroll the chat up or down. |
| `PageUp`, `PageDown` (or `Shift+PageUp`, `Shift+PageDown`) | Page the conversation up or down. |
| `Ctrl+Home`, `Ctrl+End` (or `Home`, `End` on an empty prompt) | Jump to the top or bottom of the conversation. |
| `Cmd+\` or `Alt+\` | Toggle the todo list panel. |
| `Ctrl+\` | Toggle the debug console. |

To edit the prompt with vim Normal, Insert, and Visual modes, set `vim_keybindings = true`. The input starts in Insert mode, and `Escape` switches to Normal mode. To interrupt the agent from Insert mode, press `Ctrl+C`.

You can also click tool approval options, question options, and picker entries, and drag scrollbars with the mouse. Click the model on the input box's top border to open `/model`, the approval policy to switch it, the working directory in the footer to copy its path, the usage gauge to open `/usage`, or the token counter to open `/context`. Click a tool group, a tool call, or a "Thought" row to expand or collapse it. Rest the pointer on a link to a local file to preview its code. When you scroll, the prompt of the current exchange stays pinned at the top of the chat: click it to scroll back to it.

Drag to select text: double-click selects a word, and triple-click selects a paragraph. Vibe copies the selection when you release the mouse, unless you set `autocopy_to_clipboard = false`. To select and copy with your terminal instead, set `enable_mouse_capture = false` (see [Select and copy text](/vibe/code/cli/terminal-support#select-and-copy-text)).
