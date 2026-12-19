# Vibe Desktop on Linux

Source: /resources/release-notes/2026-12-10-vibe-desktop-on-linux

> 2026-12-10 · What's new · Major release, Vibe Work, Vibe Code

*General Availability · Mistral-Hosted*

Vibe Desktop is now available on Linux, joining macOS and Windows. Work and Code run in one desktop window against your local repositories and development environment without installing the Vibe CLI separately.

## Key capabilities

- **Two package formats:** install as a Debian package (`.deb`) for Ubuntu, Debian, and derivatives, or as an AppImage for other x86-64 distributions with glibc 2.35 or later. On Ubuntu, use the Debian package to keep Chromium’s sandbox enabled.
- **Keyring integration:** stores your sign-in in GNOME Keyring or KDE Wallet.
- **In-app updates:** install updates directly via **Restart and install** (AppImage also applies updates on quit).
- **Requirements and limits:** requires x86-64 (Intel or AMD; ARM is not supported). Local folder context in Vibe Work remains macOS and Windows only, and voice dictation is not available on Linux Wayland.

## Get started

Follow the [Vibe Desktop on Linux installation guide](/vibe/code/desktop/linux) to download the Debian package or AppImage.
