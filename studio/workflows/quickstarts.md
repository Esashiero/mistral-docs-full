# Quickstart: build your first workflow

Source: /studio/workflows/quickstarts

> Scaffold a workflows project, run a worker on your machine, and get the result of your first execution, in about 15 minutes.

In this quickstart, you scaffold a workflows project with the Mistral CLI, add a workflow with one activity, run a worker on your machine, and start an execution that returns a greeting. It takes about 15 minutes. For what workflows, activities, and workers are, see [Workflows](/studio/workflows).

### Before you begin

- A Mistral API key, exported as `MISTRAL_API_KEY`. To create one, see [Create your first API key](/getting-started/quickstarts/studio/activate-and-generate-api-key).
- The Mistral CLI. To install it and sign in, see [Install the Mistral CLI and create a project](/studio/mistral-cli/quickstart). Running the worker locally needs Bun, which the CLI installer offers to install.
- macOS or Linux: the CLI installer supports only these operating systems.
- [Python](https://www.python.org/downloads/) 3.12 or newer and [Git](https://git-scm.com/downloads): Python runs the worker, Git is required to scaffold.
- [uv](https://docs.astral.sh/uv/getting-started/installation/), which runs the Python worker.

### 1. Create the project

Scaffold a workflows project with [`mistral workflows init`](/studio/mistral-cli/cli-reference#mistral-workflows-init), the same command as `mistral init --preset workflow`:

```bash
mistral workflows init my-workflow
cd my-workflow
```

If you created `my-workflow` in the [Mistral CLI quickstart](/studio/mistral-cli/quickstart), go to that directory instead.

The project contains a Python worker in `apps/worker`, with the Workflows SDK already configured. Open the generated `.env` file and set `MISTRAL_API_KEY` to your API key: the worker reads it to connect to Mistral. Git ignores `.env`, so the key stays out of the repository.

The scaffold also ships `mistral.json`, which declares the `worker` module to the platform, and an agent skill in `.agents/skills/capability-workflows/` with the rules a workflow must follow: point your coding agent at it before writing more workflows.

### 2. Add a workflow

Create `apps/worker/src/worker/workflows/hello.py`:

**SDK v4**

```python
from pydantic import BaseModel

import mistralai.workflows as workflows

class HelloInput(BaseModel):
    name: str = "World"

@workflows.activity()
async def greet(name: str) -> str:
    """A simple activity that returns a greeting."""
    return f"Hello, {name}! Welcome to Mistral Workflows."

@workflows.workflow.define(name="hello-world")
class HelloWorkflow:
    @workflows.workflow.entrypoint
    async def run(self, input: HelloInput) -> str:
        return await greet(input.name)
```

**SDK v3**

```python
from pydantic import BaseModel

import mistralai.workflows as workflows

class HelloInput(BaseModel):
    name: str = "World"

@workflows.activity()
async def greet(name: str) -> str:
    """A simple activity that returns a greeting."""
    return f"Hello, {name}! Welcome to Mistral Workflows."

@workflows.workflow.define(
    name="hello-world",
    workflow_display_name="Hello World",
    workflow_description="A minimal hello-world workflow.",
)
class HelloWorkflow:
    @workflows.workflow.entrypoint
    async def run(self, input: HelloInput) -> str:
        return await greet(input.name)
```

The workflow is registered as `hello-world` and takes a `name`. Its only step, `greet`, is an activity: if the worker stops during an execution, the platform resumes from the last completed activity instead of starting over.

The display name and description shown in AI Studio are not set in code. Edit them in AI Studio or with the [Update Workflow API](/api/endpoint/workflows#operation-update_workflow_v1_workflows_workflow_identifier_put).

You don't need to register the workflow by hand. The worker entrypoint, `apps/worker/src/worker/entrypoints/worker.py`, discovers every workflow in the `workflows` package, subpackages included, so a new file needs no other registration:

```python
workflow_classes = workflows.discover_all_workflows_in_package("worker.workflows")
await workflows_client.run_worker(workflow_classes)
```

### 3. Start the worker

From the root of the project, start the worker with [`mistral dev`](/studio/mistral-cli/cli-reference#mistral-dev):

```bash
mistral dev
```

The worker connects to Mistral, registers `hello-world`, and waits for executions. A file watcher restarts it when you change a file in `apps/worker/src/`. Keep this terminal open: an execution runs only while a worker is running.

### 4. Start an execution

In a second terminal, start an execution of `hello-world`. With `wait_for_result`, the call returns when the execution completes:

**curl**

```bash
curl -X POST https://api.mistral.ai/v1/workflows/hello-world/execute \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"input": {"name": "Ada"}, "wait_for_result": true}'
```

**python**

```python
import os

from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

execution = client.workflows.execute_workflow(
    workflow_identifier="hello-world",
    input={"name": "Ada"},
    wait_for_result=True,
)
print(execution.model_dump_json(indent=2))
```

**Console**

1. Open the [Mistral Console](https://console.mistral.ai/) in the workspace of your API key.
2. Select `Workflows`, then `hello-world`.
3. Select `Start Workflow` and enter `{"name": "Ada"}` as the input.
4. Open the `Executions` tab and select the execution.

### You should see

The response holds the value that the workflow returned:

```json
{
  "workflow_name": "hello-world",
  "execution_id": "<execution-id>",
  "result": {
    "result": "Hello, Ada! Welcome to Mistral Workflows."
  }
}
```

In the console, the execution of `hello-world` appears in the `Executions` tab with the same result. The worker terminal logs the execution.

If the call waits and then times out, check that the worker from step 3 is still running, in the workspace of your API key.

### Clean up

To stop the worker, press `Ctrl+C` in its terminal. Keep the project if you want to deploy it in the next quickstart.

### Going further
