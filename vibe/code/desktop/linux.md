# Vibe Desktop on Linux

Source: /vibe/code/desktop/linux

> Vibe Desktop runs on x86-64 Linux as an AppImage or a Debian package. On Ubuntu, use the Debian package to keep Chromium’s sandbox enabled.

Vibe Desktop runs on Linux with Work and Code in one window, like on macOS and Windows.

### Requirements

- **x64** (Intel or AMD). ARM is not supported.
- **Ubuntu 22.04, Debian 12, or later**, or another distribution with glibc 2.35 or later.
- **A keyring**, such as GNOME Keyring or KDE Wallet. Vibe keeps your sign-in there. Without one, you sign in again each time you start Vibe.

### Install

Vibe Desktop comes as an **AppImage** for most distributions or a **Debian package** for Ubuntu, Debian, and their derivatives.

On Ubuntu, prefer the Debian package. It keeps [Chromium’s sandbox](https://chromium.googlesource.com/chromium/src/+/HEAD/docs/design/sandbox.md) enabled. The sandbox limits which files and system resources the process that displays app content can access directly. On Ubuntu 24.04 and later, the AppImage runs without this protection because Ubuntu restricts the user namespaces the sandbox needs.

**AppImage**

1. [Download the AppImage](https://chat.mistral.ai/download/vibe-desktop/linux-appimage?from=docs).
2. In a terminal, go to the folder you downloaded it to, then make it executable and run it:

```bash
chmod +x vibe-*.AppImage
./vibe-*.AppImage
```

On its first start, Vibe adds itself to your applications menu. Keep the file where it is: the menu entry points to it.

**Debian package**

1. [Download the Debian package](https://chat.mistral.ai/download/vibe-desktop/linux-deb?from=docs).
2. In a terminal, go to the folder you downloaded it to, then install it:

```bash
sudo apt install ./vibe-*.deb
```

3. Open **Vibe** from your applications menu.

Then sign in with your Mistral account. Vibe turns on **Open at login** when you sign in: you can turn it off in Settings → **General**.

### Your keyring

Vibe reads your sign-in from your desktop's keyring when it starts, so your desktop may ask about the keyring. These prompts come from your desktop and do not name Vibe.

- **GNOME with automatic login:** the keyring stays locked after you log in, so GNOME asks for the password of your **Login** keyring. Until you type it, Vibe waits without a window, or shows **Sign in to Vibe**. If GNOME asks you to choose a keyring password, choose your login password. If you closed the prompt, log out, then log in with your password: GNOME unlocks the keyring, and Vibe opens signed in.
- **KDE Plasma:** the first time, KDE Wallet asks you to create a wallet. Choose **Classic, blowfish encrypted file**: the default GPG option works only if you already have a GPG key.

If you switch between GNOME and KDE Plasma, sign in again: Vibe cannot read the sign-in that the other desktop's keyring holds.

### Updates

When a Vibe Desktop update is ready, choose **Restart and install**.

- **AppImage:** the update also installs when you quit Vibe.
- **Debian package:** the update installs only from **Restart and install**, and your system asks for your password. If the installation fails or you cancel it, Vibe stays open and offers to download the package so you can install it with `sudo apt install`.

### Tray icon

Vibe shows an icon in the system tray when your desktop has one. KDE Plasma and Ubuntu have a tray. Stock GNOME, as on Debian and Fedora, has none unless you add the **AppIndicator and KStatusNotifierItem Support** extension.

Without a tray, open **Vibe** from your applications menu to bring its window back.

### Voice dictation and global shortcuts

Global shortcuts, such as the dictation shortcut, work from any app.

Voice dictation is available only in an X11 session. In a Wayland session, Vibe shows no dictation shortcut, menu or settings.

- **X11:** the dictation shortcut toggles dictation: press it to start, press it again to stop. Vibe pastes the transcript with `xdotool`, which apt installs with the Debian package. With the AppImage, install `xdotool` from your distribution's packages. Without it, the transcript is copied to the clipboard for you to paste.
- **Wayland:** global shortcuts need your desktop's GlobalShortcuts portal: KDE Plasma, or GNOME 48 or later.

> **Info:**
>
> Ubuntu 22.04 and 24.04 and Debian 12 ship GNOME versions older than 48, so global shortcuts don't work in their default Wayland session. To use them, log out, then on the login screen choose **Ubuntu on Xorg** or **GNOME on Xorg** with the gear button.

#### Allow shortcuts on Wayland

The first time, your desktop asks you to allow Vibe's shortcuts. GNOME shows **Add Keyboard Shortcuts**, which does not name Vibe. On GNOME and KDE Plasma, this window can open behind Vibe's: find it with Alt+Tab.

If you declined the shortcuts, restart Vibe, or pick other keys in Settings → **Shortcuts**, to be asked again. On KDE Plasma, you can also set them on the **Shortcuts** page of System Settings. Settings → **Shortcuts** also shows the shortcuts your desktop does not support.

> **Info:**
>
> Vibe pastes with **Ctrl+V**, then puts your previous clipboard back. In terminals, which paste with **Ctrl+Shift+V**, that paste does nothing and the transcript does not appear. Copy it from **Recent dictations**, in the **Dictation** menu of Vibe's tray icon or of its dictation button.

### Uninstall

1. Quit Vibe: choose **Quit** in its tray icon menu, or run `pkill -o -x -u "$USER" le-chat-desktop`.
2. Remove the app:
   - **Debian package:** `sudo apt remove vibe`
   - **AppImage:** delete the AppImage file.
3. After uninstalling Vibe Desktop, run this command to remove its application menu entries and stop it from starting at login:

```bash
rm -f ~/.local/share/applications/ai.mistral.lechat.desktop ~/.local/share/applications/ai.mistral.lechat.desktop.desktop ~/.config/autostart/ai.mistral.lechat.desktop.desktop
```

To also remove your settings and downloaded updates:

```bash
rm -rf ~/.config/le-chat-desktop ~/.cache/le-chat-desktop-updater
```

### Not available on Linux

- **Voice dictation in a Wayland session.**
- **Meeting notes.**
- **Local folders in Work.**
- **Starting hidden at login:** with **Open at login** on, Vibe opens its window when you log in, since some desktops show no tray icon.
