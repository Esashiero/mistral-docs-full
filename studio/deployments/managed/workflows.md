# Managed deployments

Source: /studio/deployments/managed/workflows

> Deploy a workflow worker from a GitHub repository. Mistral Cloud builds the image and runs the worker for you.

A managed deployment runs your [workflow worker](/studio/workflows/concepts/workers) for you. You push the project to GitHub and run `mistral apps deploy`. Mistral Cloud builds the image from the repository and runs the worker. You never manage servers, and you do not create an API key for the worker.

> **Info:**
>
> Managed deployments are in public preview. The feature and its limits may change.

A managed deployment can be [hardened](/studio/deployments/self-hosted/hardened-workflows): hardening restricts workflow registration to selected users and service accounts.
