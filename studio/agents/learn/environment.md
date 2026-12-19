# Environment: give the agent a sandbox

Source: /studio/agents/learn/environment

> Give the agent a computer to run shell commands, edit files and run Python, and choose what that computer can reach.

The **environment** is the computer where your agent runs shell commands, edits files and runs
Python: a **sandbox** that you set with the agent's `environment=`. The SDK creates the sandbox
when a session starts, or for a deployed agent's `MistralSandbox` when the agent first uses it, and
deletes it when the session closes.

### Built-in sandboxes

```python
from mistralai import agents

agents.Agent(model="mistral-large-4")                                     # NoSandbox (default): no code execution
agents.Agent(model="mistral-large-4", environment=agents.MistralSandbox())      # a Mistral-managed container
agents.Agent(model="mistral-large-4", environment=agents.LocalDockerSandbox())  # a container on your machine
agents.Agent(model="mistral-large-4", environment=agents.BashkitSandbox())      # an in-process Bash interpreter
agents.Agent(model="mistral-large-4", environment=agents.DangerousLocalSandbox())  # your own machine, no isolation
```

Start with `MistralSandbox`; use `LocalDockerSandbox` for tests and CI.

| Sandbox | Use it for | Python and background processes | Needs |
| --- | --- | --- | --- |
| [`NoSandbox`](/studio/agents/reference/sandboxes#nosandbox) | agents that only call tools and connectors | no | nothing |
| [`MistralSandbox`](/studio/agents/reference/sandboxes#mistralsandbox) | deployed agents, and any agent that runs untrusted code | yes; with a [custom image](/studio/agents/learn/environment/sandbox-setup), background processes are off by default | the `cloud` extra and the [`cloud_user` role](/studio/agents/learn/environment/mistral-sandbox#requirements) |
| [`LocalDockerSandbox`](/studio/agents/reference/sandboxes#localdockersandbox) | local development and CI | yes; with a custom `image=`, background processes are off by default | a Docker daemon and the `docker` package |
| [`BashkitSandbox`](/studio/agents/reference/sandboxes#bashkitsandbox) | shell and file work without Python or `git`, on trusted input (it runs in your process) | no | the `bashkit` extra |
| [`DangerousLocalSandbox`](/studio/agents/reference/sandboxes#dangerouslocalsandbox) | local development and CI, with no isolation | yes | `ALLOW_DANGEROUS_LOCAL_HOST=1` |

The [local sandboxes](/studio/agents/learn/environment/local-sandboxes) need no `cloud_user` role. Every option of each sandbox is in the
[Sandboxes reference](/studio/agents/reference/sandboxes).

### Give the agent a sandbox

The example below uses `MistralSandbox`, a sandbox hosted by Mistral. It needs:

- The `cloud` extra: `uv add "mistralai-agents[cloud]"`. A project made by `mistral agents init` has it.
- `MISTRAL_API_KEY`: the SDK creates the sandbox with it, so you need no other credential. A
  Mistral-managed deployment uses its service account instead.
- The `cloud_user` workspace role: see [Requirements](/studio/agents/learn/environment/mistral-sandbox#requirements).

Pass a sandbox as the agent's `environment=`:

```python
import asyncio

from mistralai import agents

agent = agents.Agent(
    model="mistral-large-4",
    instructions="Use bash to answer.",
    environment=agents.MistralSandbox(),
)

async def main() -> None:
    result = await agent.run("Which Python version does the sandbox have?")
    if isinstance(result, agents.Completed):
        print(result.text)
        print([call.name for call in result.tool_calls])

asyncio.run(main())
```

Output:

```txt
The sandbox has **Python 3.12.15**.
['file_system.bash']
```

### Sandbox access

**[`access`](/studio/agents/reference/sandboxes#Sandbox.access)** sets the sandbox tools the model gets. `"files"` keeps `read_file`, `write_file`
and `edit` and removes `bash`:

```python
agent = agents.Agent(model="mistral-large-4", environment=agents.MistralSandbox(access="files"))
```

`"none"` gives the model no sandbox tool; your own tools, sandbox hooks and skills still use the sandbox.

### Set up the sandbox

### Next

[Mistral sandbox](/studio/agents/learn/environment/mistral-sandbox): the `cloud_user` role, size and lifetime.
