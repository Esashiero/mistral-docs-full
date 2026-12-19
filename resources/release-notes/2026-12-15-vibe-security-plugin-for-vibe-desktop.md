# Vibe security plugin for Vibe Desktop

Source: /resources/release-notes/2026-12-15-vibe-security-plugin-for-vibe-desktop

> 2026-12-15 · What's new · Vibe Code

*Available in Vibe Desktop (opt-in)*

Vibe Desktop now includes an opt-in Vibe security plugin for local Code sessions. Use it to review uncommitted changes, scan a repository or folder for vulnerabilities, map application entry points, or inspect Terraform (AWS, GCP, Kubernetes) and Kubernetes manifests without connecting to your cloud accounts.

## Key capabilities

- **Local, read-only inspection:** reviews project files and infrastructure manifests without running your app, `terraform`, `kubectl`, or cloud CLIs.
- **Structured reports:** writes code and repository scan findings to `.sunfire/report.md` with cited files and line numbers, and returns infrastructure findings directly in the conversation.
- **Opt-in control:** off by default; enable or disable it anytime under **Settings → Local Coding → Enable Vibe security plugin**.

## Get started

Read [Review a project with the Vibe security plugin](/vibe/code/desktop/security-plugin).
