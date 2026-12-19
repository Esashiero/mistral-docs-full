# Terminal support

Source: /vibe/code/cli/terminal-support

> Choose a recommended terminal for the Vibe CLI and work around missing features in tmux, SSH sessions, IDE terminals and Windows.

The Vibe CLI runs in any modern terminal emulator, but terminals don't all support the same features. When a terminal lacks a feature, Vibe keeps working and falls back to a simpler behavior. This page lists what Vibe uses, which terminals we recommend, and how to work around missing features.

### Recommended terminals

We test Vibe most on these terminals and support them best, so we recommend them:

| Operating system | Terminal |
|---|---|
| macOS | [Ghostty](https://ghostty.org/), [Kitty](https://sw.kovidgoyal.net/kitty/) |
| Linux | [Ghostty](https://ghostty.org/), [Kitty](https://sw.kovidgoyal.net/kitty/) |
| Windows | [Windows Terminal](https://aka.ms/terminal) |

This isn't a full compatibility list. Vibe can work very well in other terminals too, but some features may behave differently. See [Notes by environment](#notes-by-environment) for known differences.

### Terminal features Vibe uses

| Feature | What Vibe uses it for | Without it |
|---|---|---|
| Enhanced keyboard reporting ([Kitty keyboard protocol](https://sw.kovidgoyal.net/kitty/keyboard-protocol/)) | Tells `Shift+Enter`, `Cmd` shortcuts, and other modified keys apart from plain keys. | `Shift+Enter` submits instead of inserting a new line. Use `Ctrl+J`. |
| Mouse reporting | Clicking options and links, scrolling the chat, dragging the scrollbar, and selecting text. | Use the keyboard to navigate and `Shift+Up` or `Shift+Down` to scroll. |
| Clipboard access | Copying selections and `/copy` output. Vibe uses `pbcopy` on macOS, `clip` on Windows, and `wl-copy`, `xclip`, or `xsel` on Linux. Over SSH, it uses the OSC 52 escape sequence instead. | Copy fails. Select text with your terminal's native selection instead (see [Select and copy text](#select-and-copy-text)). |
| Focus reporting | Ringing the bell and updating the terminal title only when the terminal isn't focused. Pausing the cursor blink while unfocused. | Vibe can't tell when you switch away, so it doesn't send bell notifications. |
| Background color query (OSC 11) | Picking a light or dark theme when `theme = "auto"`. | Vibe uses your OS light or dark setting. Pick a theme with `/theme`. |
| 24-bit color | Rendering themes and syntax highlighting in full color. Vibe enables it when `COLORTERM` is `truecolor` or `24bit`, and always on Windows. | Vibe falls back to the 256-color palette. |
| Program resume (OSC 7577) | Reopening your Vibe session when the terminal restarts. | Run `vibe --continue` to resume the session. |
| Bracketed paste | Pasting multiline text as one message. | Each pasted line can be sent as a separate message. On Windows, where this feature isn't available, Vibe groups fast keystrokes into one paste instead. |

### Notes by environment

#### macOS Terminal and iTerm2

- Neither terminal enables enhanced keyboard reporting, so `Shift+Enter` submits the message. Press `Ctrl+J` to insert a new line.
- In iTerm2, hold `Option` while dragging to use iTerm2's own selection instead of Vibe's.

#### WezTerm

WezTerm doesn't enable enhanced keyboard reporting by default, so `Shift+Enter` submits the message. Press `Ctrl+J` to insert a new line.

#### GNOME Terminal and other VTE-based terminals

- Install `wl-copy` (Wayland), `xclip`, or `xsel` so Vibe can copy to the clipboard.
- These terminals ignore OSC 52, so copying from Vibe over SSH doesn't reach your local clipboard. Use `Shift` and drag to select with the terminal instead.

#### Windows

- Run Vibe in Windows Terminal. Other Windows consoles, such as Git Bash's default window (mintty), may not handle every key.
- Windows Terminal keeps `Ctrl+V` for its own paste. Paste a clipboard image with `Alt+V` or `/paste-image` instead.

#### tmux, screen, and Zellij

- Vibe runs in the alternate screen, so the multiplexer's scrollback and copy mode don't contain the conversation. Scroll inside Vibe with `Shift+Up` and `Shift+Down`, or with the mouse wheel when Vibe captures the mouse.
- Inside screen and Zellij, Vibe skips background color detection and uses your OS setting. Pick a theme with `/theme` if it doesn't match. Inside tmux, the `auto` theme follows your terminal's background.
- Inside tmux, Vibe copies through tmux's own clipboard forwarding, which also fills the tmux paste buffer, so you don't need to enable passthrough unless tmux's `set-clipboard` option is `off`. Over SSH, your local terminal must support OSC 52 for copied text to reach your clipboard.
- When tmux's `mouse` option is off, the default in older tmux versions, Vibe acts as if `enable_mouse_capture = false`: your terminal's selection and copy work without holding a modifier key, but clicks and the mouse wheel may not reach Vibe. Add `set -g mouse on` to `~/.tmux.conf` to let Vibe handle the mouse. Vibe shows a warning about this at startup.
- Inside tmux, `Shift+Enter` sends the message until tmux is set to report modified keys. Until then, Vibe shows a warning at startup with the lines your `~/.tmux.conf` needs, such as `set -s extended-keys on`. After you add them and restart tmux and Vibe, `Shift+Enter` inserts a new line.
- To hide Vibe's tmux warnings for good, press `Ctrl+X`, then `h`.
- Vibe's tmux handling, such as for the `mouse` option and `Shift+Enter`, needs tmux 3.2 or later.
- tmux may not forward `COLORTERM`. If colors look washed out, set `COLORTERM=truecolor` before running Vibe.
- Some modified keys don't pass through every multiplexer. Use the alternative shortcuts in [Commands and shortcuts](/vibe/code/cli/commands-shortcuts#keyboard-shortcuts), such as `Ctrl+J` for a new line.

#### SSH sessions

Over SSH, Vibe copies through OSC 52 instead of a local clipboard tool. Your local terminal must support OSC 52 for copied text to reach your clipboard. Pasting a clipboard image reads the remote machine's clipboard, so images copied on your local machine can't be pasted.

To open the links you click on your local machine, set the `BROWSER` environment variable on the remote Linux or BSD machine to a command that forwards the URL. Vibe uses `BROWSER` when it's set, instead of `xdg-open`.

#### IDE terminals

Terminals built into VS Code, Cursor, and JetBrains IDEs can keep some shortcuts for the editor, so the key never reaches Vibe. Use the alternative shortcuts in [Commands and shortcuts](/vibe/code/cli/commands-shortcuts#keyboard-shortcuts), or change the IDE's terminal keybindings.

### Select and copy text

Vibe captures the mouse, so dragging selects text in Vibe and copies it when you release the button. Set `autocopy_to_clipboard = false` to turn off automatic copying.

To use your terminal's native selection instead, hold a modifier while dragging:

- `Shift` in most terminals, including Ghostty, Kitty, WezTerm, GNOME Terminal, and Windows Terminal.
- `Option` in iTerm2.
- `Fn` in macOS Terminal.

To always use your terminal's selection, set `enable_mouse_capture = false` in `/config`, or set the `VIBE_ENABLE_MOUSE_CAPTURE=false` environment variable. Depending on the terminal, clicks in Vibe may then stop working. Scroll the chat with `Shift+Up` and `Shift+Down`.

Right-click paste may not work while Vibe captures the mouse. Paste with your terminal's keyboard shortcut instead, such as `Cmd+V` or `Ctrl+Shift+V`.

See [Commands and shortcuts](/vibe/code/cli/commands-shortcuts#keyboard-shortcuts) for the full list of shortcuts, and the [Configuration reference](/vibe/code/cli/configuration-reference) for the settings mentioned on this page.

### Report a terminal issue

If a key or display problem persists, [open an issue](https://github.com/mistralai/mistral-vibe/issues) and include:

- The terminal name and version.
- Your operating system.
- Whether you run Vibe inside tmux, screen, Zellij, an SSH session, or an IDE terminal.
- The output of `vibe --version`.
