# Local sandboxes

Source: /studio/agents/learn/environment/local-sandboxes

> Run the agent's commands on your own machine, in development and CI - in a Docker container, an in-process Bash interpreter, or directly on the host.

Three sandboxes run the agent's commands on the machine that runs the agent, with no `cloud_user`
role: `LocalDockerSandbox` in a Docker container, `BashkitSandbox` in an in-process Bash
interpreter, and `DangerousLocalSandbox` directly on the host. Use them to develop and test; deploy
with [`MistralSandbox`](/studio/agents/learn/environment/mistral-sandbox).

### Local Docker sandbox

`LocalDockerSandbox()` runs each session in a Docker container on the machine that runs the agent.
Use it to develop and test an agent locally, in development or CI, with real container isolation
and Python and without the `cloud_user` role. It needs a Docker daemon next to the agent's process, which a
Mistral-managed deployment does not have, so switch to `MistralSandbox` before you deploy.

Install the `docker` Python package and start a Docker daemon:

```bash
uv add docker
```

```python
from mistralai import agents

agent = agents.Agent(
    model="mistral-large-4",
    name="docker-agent",
    environment=agents.LocalDockerSandbox(),
)
```

The default image is `python:3.12-bookworm`. The agent works in `/workspace`, which is
bind-mounted from a per-session directory under `~/.cache/`. The container is removed with that
directory when the session closes. A program stopped with Ctrl-C or SIGTERM (`kill`, `pkill`) closes
its sessions before it exits. On SIGTERM this applies when the program sets no SIGTERM handler of its
own and runs its sessions in the main thread. SIGTERM then raises `SystemExit(143)`, as Ctrl-C raises
`KeyboardInterrupt`: a program that catches it goes on, as `pytest` does by failing the running test,
and a second SIGTERM ends it at once. One killed with SIGKILL leaves its
containers running: `docker ps --filter name=vibe-harness-local-` lists them.

To install extra tools, pass `image=` or `setup_script=`. With a custom `image=`, background
processes are off unless you set `supports_background_processes=True`. The
[`LocalDockerSandbox` reference](/studio/agents/reference/sandboxes#localdockersandbox) lists
every option and its default.

The container has no CPU or memory limit, and it runs on your own Docker daemon, so keep it to code
you are willing to run on your machine.

### In-process Bash sandbox

For an in-process Bash and filesystem sandbox without Python, install the optional extra and use
`BashkitSandbox()`:

```bash
uv add 'mistralai-agents[bashkit]'
```

```python
agents.Agent(model="mistral-large-4", environment=agents.BashkitSandbox())
```

`BashkitSandbox()` runs the shell and the built-in file tools, but it does not provide Python or
`git`. Background processes are not available in this sandbox. Use `MistralSandbox()` for Python,
`git` or background processes.

To choose between `BashkitSandbox` and `MistralSandbox`, see
[Built-in sandboxes](/studio/agents/learn/environment#built-in-sandboxes). To reach a service on your machine from
Bashkit, see [Bashkit network](/studio/agents/learn/environment/network#bashkit-network). The
[`BashkitSandbox` reference](/studio/agents/reference/sandboxes#bashkitsandbox) lists every option and its default.

### Local host sandbox

`DangerousLocalSandbox()` runs the agent's commands **directly on the host machine**, with no
container and no isolation. Use it to run and test an agent end to end on your laptop or in CI,
with no Docker daemon and no container: the agent's shell and file tools
run for real in a per-session workspace under `~/.cache/`.

```python
agents.Agent(model="mistral-large-4", environment=agents.DangerousLocalSandbox())
```

It takes no `network`: commands reach every network your machine reaches.

To run the agent in one of your folders, pass `workspace`. The agent's commands run there, and its
files stay there after the session closes:

```python
agents.DangerousLocalSandbox(workspace="/abs/path/to/project")
```

Without `workspace`, the per-session folder is deleted when the session closes. `delete_on_cleanup`
changes that: see the
[`DangerousLocalSandbox` reference](/studio/agents/reference/sandboxes#dangerouslocalsandbox).

> **Important:**
>
> **No isolation**
>
> `DangerousLocalSandbox` executes model-generated shell commands **on your machine**, as the user
> that runs the agent, with its permissions and environment. A malicious or mistaken model output can
> read, write or delete your files, including any credentials visible to that process.
>
> - It is **opt-in**: set `ALLOW_DANGEROUS_LOCAL_HOST=1`, or building the sandbox fails.
> - Building it emits a `UserWarning`.
> - Never enable it in production or anywhere shared.
>
> For container isolation, use `LocalDockerSandbox()`. For isolated
> execution in production, use `MistralSandbox()`.

### Next

[Sandbox setup](/studio/agents/learn/environment/sandbox-setup): install tools in the sandbox and set a git identity.
