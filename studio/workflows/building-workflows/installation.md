# Install the SDK

Source: /studio/workflows/building-workflows/installation

> Install the Workflows SDK with uv, add optional dependencies for the Mistral plugin or cloud storage, and verify the setup.

This guide will walk you through setting up Workflows and verifying your installation.

### Prerequisites

Before installing the Workflows SDK, ensure you have:

1. [Python](https://www.python.org/downloads/) 3.12 or later installed on your machine.
2. [uv](https://docs.astral.sh/uv/getting-started/installation/) package manager installed.

### Install Workflows

Install the Workflows package from PyPI using uv:

```bash
uv add mistralai-workflows
```

This will create a virtual environment (if one doesn't exist) and install Workflows along with its core dependencies.

Upgrading workers from Workflows SDK v3? See [Migrate from SDK v3 to v4](/studio/workflows/migrate-v3-to-v4).

#### Installing with Optional Dependencies

The Mistral plugin provides native integration with Mistral's AI models and services, including [durable agents](/studio/workflows/building-workflows/durable-agents), [tool calling](/studio/workflows/building-workflows/durable-agents#built-in-tools), and [multi-agent handoffs](/studio/workflows/building-workflows/durable-agents#multi-agent-handoffs):

```bash
uv add "mistralai-workflows[mistralai]"
```

For [payload offloading](/studio/workflows/building-workflows/payload-offloading) and direct cloud storage access from activities, install the extra for your provider:

```bash
# AWS S3 support
uv add "mistralai-workflows[s3]"

# Azure Blob Storage support
uv add "mistralai-workflows[azure]"

# Google Cloud Storage support
uv add "mistralai-workflows[gcs]"

# All storage providers
uv add "mistralai-workflows[storage]"
```

### Verify Installation

To verify your installation was successful, run the following command:

```bash
uv run python -c "import mistralai.workflows; print('Workflows is installed successfully!')"
```

To start a new workflows project, scaffold it with the Mistral CLI: `mistral workflows init <project-name>` creates a project that already depends on the Workflows SDK, with a worker ready to run. See [Your first workflow](/studio/workflows/quickstarts) for the full walkthrough.
