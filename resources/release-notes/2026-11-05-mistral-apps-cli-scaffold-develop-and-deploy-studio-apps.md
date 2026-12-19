# Mistral Apps CLI: scaffold, develop, and deploy Studio apps

Source: /resources/release-notes/2026-11-05-mistral-apps-cli-scaffold-develop-and-deploy-studio-apps

> 2026-11-05 · What's new · Studio

*Public Preview · Mistral-Hosted*

The new `mistral apps` commands scaffold an app from a capability registry, run it locally, and deploy it to Studio in one command. Building a Studio app no longer starts from an empty repository.

## Key Capabilities

- `mistral apps init` scaffolds an app from a public or private capability registry.
- `mistral apps dev` runs the app locally for fast iteration, with an agent if you want one.
- `mistral apps deploy` provisions the app under Apps in Studio.
- Apps are built from reusable capabilities, such as a database or a workflow worker, and `mistral apps capability add` adds one to an existing app.

## Get Started

Build your first Studio app [Mistral CLI documentation](/studio/mistral-cli)
