# Quickstart: deploy a workflow to Mistral

Source: /studio/deployments/managed/workflows/getting-started

> Scaffold a Workflows project with the Mistral CLI, push it to GitHub, and let Mistral Cloud build and run the worker for you.

In this quickstart, you deploy a project scaffolded by the Mistral CLI as a managed deployment: you push the project to GitHub, and Mistral Cloud builds and runs the worker for you. There are no servers to manage and no API key in the repository: the worker authenticates with a service-account token that the platform injects.

If you are new to Workflows, start with [Build your first workflow](/studio/workflows/quickstarts). It explains the concepts this quickstart builds on.

### Prerequisites

- A [Mistral account](https://console.mistral.ai/) with [pay-as-you-go enabled](/admin/billing-usage/subscriptions#pay-as-you-go), or an Enterprise plan. The Free plan cannot run managed deployments, and paid Pro or Team plans alone don't qualify — pay-as-you-go must be enabled on the organization. See [Quotas](/studio/deployments/managed/workflows/quotas).
- The Mistral CLI and [uv](https://docs.astral.sh/uv/getting-started/installation/). To install the CLI, run `curl -fsSL https://mistral.ai/cli/install.sh | bash`, then sign in with `mistral login`.
- A GitHub account, with permission to create a repository in an organization or your personal account.
- An organization where `mistral apps deploy` is enabled. The command is rolled out per organization; without it, use the [Studio and API path](#create-and-restart-a-deployment-in-studio-or-through-the-api).

#### Check that mistral apps deploy is available

The `mistral apps deploy` command is rolled out per organization. When the command is off, the CLI hides it and prints `Unknown subcommand 'deploy' for 'mistral apps'`, the same error as for a command that doesn't exist. To check why the command is missing, follow these steps in order:

1. Run `mistral context show`. If the wrong organization is selected, switch with `mistral context set`.
2. Check the `flags` object in `config.json`. It overrides the remote flags. A local override prints its own message naming the key.
3. Check whether `MISTRAL_DISABLE_FLAG_REFRESH` is set. While it's set, the CLI doesn't update its flags. For more information, refer to [Disable automatic outbound requests](/studio/mistral-cli/telemetry#disable-automatic-outbound-requests).
4. If your CLI version is earlier than 0.9.0, run `mistral upgrade`.

If the command is still missing, your organization isn't in the rollout. Create the deployment in Studio or through the API instead, as described in [Create and restart a deployment in Studio or through the API](#create-and-restart-a-deployment-in-studio-or-through-the-api).

### Step 1: Scaffold the project

Follow [Your first workflow](/studio/workflows/quickstarts#n1-create-the-project) to scaffold a project with `mistral workflows init` and add the `hello-world` workflow. The scaffold includes `deploy/docker/Dockerfile.worker`, which builds the worker image for managed deployments.

Check that the worker runs before deploying. From the project directory:

```bash
mistral apps dev
```

Once the worker registers its workflows, stop it with `Ctrl+C`, then commit the workflow:

```bash
git add .
git commit -m "Add hello-world workflow"
```

### Step 2: Push the project to GitHub

Managed deployments build from a GitHub repository. Scaffolding already initialized a Git repository in the project directory and committed the project.

> **Info:**
>
> Managed deployments build from repositories on github.com. GitLab and GitHub Enterprise aren't supported.

Create an empty repository on GitHub, then push:

```bash
git remote add origin https://github.com/<your-org>/<your-repo-name>.git
git branch -M main
git push -u origin main
```

The repository can be public or private: Mistral Cloud clones it through the Mistral GitHub App, not through public HTTPS.

### Step 3: Install the Mistral GitHub App

Managed deployments clone your code through the Mistral GitHub App, and two things must be in place before you deploy:

1. **Install the Mistral GitHub App** on the repositories you want to deploy. Go to [github.com/apps/mistralai](https://github.com/apps/mistralai), click **Configure**, select your organization, and choose the repositories.
2. **Connect GitHub in the console.** Open [Studio › GitHub App settings](https://console.mistral.ai/connectors/github_app) and add a credential.

If your repository already appears in the deployment creation dialog in the next step, the App is installed and you can skip ahead. For an organization repository you do not administer, ask an organization owner to install the App.

The repository list shown when you create a deployment contains only repositories where the App is installed and that your account can access. If a repository is missing from the list, the App is not installed on it.

### Step 4: Create the deployment

Choose a unique deployment name. Two deployments with the same name steal each other's executions.

**Mistral CLI**

From the project root, run [`mistral apps deploy`](/studio/mistral-cli/cli-reference#mistral-apps-deploy). It builds the commit you pushed, not your working tree:

```bash
mistral apps deploy
```

On the first deploy, the CLI asks for the organization and workspace, names the deployment `my-workflow-worker`, and saves the target to `mistral.json`. Commit and push `mistral.json` so later deploys reuse it. On a terminal, the CLI also offers to commit and push `mistral.json` for you; pass `--yes` to accept without a prompt.

The deploy refuses a checkout with uncommitted or untracked files. Commit or stash your local changes first.

Alternatively, an exported `MISTRAL_API_KEY` deploys into that key's workspace, without flags.

**Console**

1. Open [Studio › Deployments](https://console.mistral.ai/workflows/deployments) and create a new deployment.
1. Choose the GitHub repository from the list and select the branch to deploy. If your repository is missing from the list, see [Step 3](#step-3-install-the-mistral-github-app).
1. Under **Advanced configuration**, set **Dockerfile path** to `deploy/docker/Dockerfile.worker`.
1. Create the deployment and wait for the build to finish.

**curl**

```bash
curl -X POST https://api.mistral.ai/v1/workflows/deployments \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "<your-deployment-name>",
    "spec": {
      "github_url": "https://github.com/<your-org>/<your-repo-name>",
      "revision": "main",
      "backend_spec": {
        "type": "mistral_cloud",
        "dockerfile_path": "deploy/docker/Dockerfile.worker"
      }
    }
  }'
```

The request returns `202 Accepted`. Mistral Cloud then clones the repository, builds the image, and starts the worker. For the full request and response schema, see the [Create Deployment API reference](/api/endpoint/workflows/deployments#operation-create_deployment_v1_workflows_deployments_post).

**Python**

```python
# /// script
# dependencies = [
#     "mistralai>=3.0",
# ]
# ///
import os

from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

deployment = client.workflows.deployments.create_deployment(
    name="<your-deployment-name>",
    spec={
        "github_url": "https://github.com/<your-org>/<your-repo-name>",
        "revision": "main",
        "backend_spec": {
            "type": "mistral_cloud",
            "dockerfile_path": "deploy/docker/Dockerfile.worker",
        },
    },
)
print(deployment.name)
```

The call returns the created deployment. Mistral Cloud then clones the repository, builds the image, and starts the worker.

`.env` is gitignored and never uploaded: the deployed worker gets its own credential and needs no API key.

### Step 5: Verify and run a workflow

Wait for the deployment to become **Active**. This means the worker registered its workflows, which are listed on the deployment page. If the build fails, open the deployment details to read the error — most failures are Docker build or startup issues.

Run the `hello-world` workflow like any other workflow:

**Console**

Open the [Studio › hello-world workflow](https://console.mistral.ai/workflows/hello-world) in the console and run it with the input `{"name": "World"}`.

**curl**

```bash
curl -X POST https://api.mistral.ai/v1/workflows/hello-world/execute \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"input": {"name": "World"}}'
```

**Python**

```python
# /// script
# dependencies = [
#     "mistralai>=3.0",
# ]
# ///
import os

from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

execution = client.workflows.execute_workflow(
    workflow_identifier="hello-world",
    input={"name": "World"},
)
print(execution.execution_id)
```

To wait for the workflow to finish and read its output, call `client.workflows.execute_workflow_and_wait` with the same arguments.

The execution lands on your managed worker and returns the greeting from the `hello-world` workflow.

### Step 6: Ship a new version

Commit and push your changes to the deployed branch, then run `mistral apps deploy` again. It builds the pushed commit and updates `my-workflow-worker` to it: Mistral Cloud resolves the branch to its latest commit, rebuilds the image, and restarts the worker.

**Mistral CLI**

```bash
mistral apps deploy
```

**Console**

1. Open [Studio › Deployments](https://console.mistral.ai/workflows/deployments).
1. Select **Redeploy** on your deployment and wait for the build to finish.

**curl**

```bash
curl -X POST https://api.mistral.ai/v1/workflows/deployments/<your-deployment-name>/restart \
  -H "Authorization: Bearer $MISTRAL_API_KEY"
```

The request returns `202 Accepted`. Mistral Cloud re-pins the deployment to the latest commit of the configured branch, rebuilds the image, and restarts the worker. To pin an exact version instead of a branch, update the deployment with `revision` set to a commit SHA.

**Python**

```python
# /// script
# dependencies = [
#     "mistralai>=3.0",
# ]
# ///
import os

from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

deployment = client.workflows.deployments.restart_deployment(
    name="<your-deployment-name>",
)
print(deployment.name)
```

### Create and restart a deployment in Studio or through the API

You can also create and restart the deployment in Studio or through the API, with the **Console**, **curl**, and **Python** tabs of [Step 4](#step-4-create-the-deployment) and [Step 6](#step-6-ship-a-new-version). The result is the same hosted worker, except that the deployment takes the name you give it instead of `<app>-worker` and is not [hardened](/studio/deployments/self-hosted/hardened-workflows) unless you set `hardened`.

### Next steps

- To give the worker credentials for external services, see [Secrets](/studio/deployments/managed/workflows/secrets).
- To use your own `Dockerfile` or a worker in a subdirectory, see [How it works](/studio/deployments/managed/workflows/how-it-works#repository-requirements).
