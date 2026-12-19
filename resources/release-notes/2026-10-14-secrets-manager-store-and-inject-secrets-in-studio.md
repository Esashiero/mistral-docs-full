# Secrets Manager — store and inject secrets in Studio

Source: /resources/release-notes/2026-10-14-secrets-manager-store-and-inject-secrets-in-studio

> 2026-10-14 · What's new · Studio

*Public Preview · Mistral-Hosted*

Secrets Manager is now available in Public Preview in Studio. Store, manage, and inject secrets — API keys, tokens, and credentials — directly into your managed deployments. Secrets are scoped to your workspace with role-based access control, versioned for safe rotation, and fully audited. No more hardcoding credentials in code or sharing them over chat.

## Key Capabilities

- Secrets Manager UI in Studio to create, organize, and manage secrets from your workspace
- Workspace-scoped access control with role-based access control (RBAC)
- Version history and rotation for safe credential updates
- Runtime secret injection into managed deployments via workload identity — no redeploy needed
- Enterprise audit logs for every secret access and change, with no plaintext values stored

## Get Started

Secrets Manager is available today in Studio. Open your workspace, create your first secret, and inject it into your managed deployments. [Secrets Manager documentation](/studio/secrets)
