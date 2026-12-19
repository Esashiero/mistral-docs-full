# Managed deployments

A managed deployment runs your [workflow worker](/studio/workflows/concepts/workers) for you. You point Mistral at a GitHub repository. Mistral Cloud builds a Docker image from the repository's `Dockerfile` and runs the container. You never manage servers, and you do not create an API key for the worker.

:::info
Managed deployments are in public preview. The feature and its limits may change.
:::

- [Getting started](/studio/deployments/managed/workflows/getting-started) — scaffold a project with the Mistral CLI, push it to GitHub, and deploy it.
- [How it works](/studio/deployments/managed/workflows/how-it-works) — service account authentication, Dockerfile entrypoint, and injected environment variables.
- [Secrets](/studio/deployments/managed/workflows/secrets) — bind workspace secrets to the deployment, at build and at runtime.
- [Quotas](/studio/deployments/managed/workflows/quotas) — concurrent deployment caps per plan.
- [Troubleshooting](/studio/deployments/managed/workflows/troubleshooting) — test the image locally, and common failures.
- [Audit logs](/admin/monitor-comply/audit-logs/managed-deployments) — see who created, changed, or deleted a deployment, and how its status changed.

A managed deployment can be [hardened](/studio/deployments/self-hosted/hardened-workflows): hardening restricts workflow registration to selected users and service accounts.
