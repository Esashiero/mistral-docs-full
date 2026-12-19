# Sandboxes

Source: /studio/agents/reference/sandboxes

> Where the agent's commands and files run, and the network policy of a sandbox.

Where the agent's commands and files run, and the network policy of a sandbox.

Guides: [Environment](/studio/agents/learn/environment), [Mistral sandbox](/studio/agents/learn/environment/mistral-sandbox), [Local sandboxes](/studio/agents/learn/environment/local-sandboxes) and [Network access](/studio/agents/learn/environment/network).

| Name | What it is |
| --- | --- |
| [`Sandbox`](#sandbox) | The options every sandbox takes: network, secrets, hooks and the tools the model gets. |
| [`NoSandbox`](#nosandbox) | Run without a sandbox. |
| [`BashkitSandbox`](#bashkitsandbox) | A sandbox that runs the model's shell commands in the agent's process, through the Bashkit bash interpreter, with no container and no Python. |
| [`DangerousLocalSandbox`](#dangerouslocalsandbox) | Runs commands directly in the process that runs the agent, with no isolation. |
| [`LocalDockerSandbox`](#localdockersandbox) | A sandbox in a Docker container on your machine, for development. |
| [`MistralSandbox`](#mistralsandbox) | A sandbox Mistral runs for each session, on Mistral Cloud. |
| [`SandboxExecutionResult`](#sandboxexecutionresult) | Output of a command run in the current session sandbox. |
| [`SandboxHook`](#sandboxhook) | Code that runs when the sandbox is created and when the session closes. |
| [`pattern.sandbox_hook.GitIdentity`](#pattern-sandbox_hook-gitidentity) | Set the sandbox's global git `user.name` and `user.email` when it is created. |
| [`EgressPolicy`](#egresspolicy) | The IP addresses a [`MistralSandbox`](#mistralsandbox) can open connections to, on top of its `network`. |
| [`Network`](#network) | Outbound network of a sandbox. |
| [`HeaderBinding`](#headerbinding) | Add a secret to the HTTPS requests that a sandbox sends to one host. |
| [`GitHubBinding`](#githubbinding) | Give a sandbox Git and GitHub API access as the session user. |
| [`MistralApiBinding`](#mistralapibinding) | Give a sandbox Mistral API access as the session user. |
| [`WorkspaceHeaderBindings`](#workspaceheaderbindings) | Route a Mistral sandbox through Sandbox Proxy, and apply the rules a workspace admin stored there. |

### `Sandbox`

```python
class Sandbox(
    *,
    network: Network | None = None,
    header_bindings: Sequence[HeaderBinding | GitHubBinding | MistralApiBinding | WorkspaceHeaderBindings] = (),
    hooks: Sequence[SandboxHook] = (),
    access: Literal['none', 'files', 'full'] | None = None,
)
```

The options every sandbox takes: network, secrets, hooks and the tools the model gets.

`access` sets the sandbox tools the model gets: `"files"` gives the file tools,
`"full"` adds bash, and `"none"` gives neither while tools, hooks and skills
still use the sandbox. `None` gives every level the sandbox supports. A sandbox type declares
in `supported_access` the widest level it serves, and its constructor refuses a wider one.

`network` sets the outbound connections the sandbox can open, and defaults to
[`Network.none()`](#network-none). `header_bindings` lists the secrets the sandbox gets on those connections. A
sandbox type declares in `supported_network` and `supported_header_bindings` what it can
enforce, and its constructor refuses the rest.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Sandbox.network"></a>`network` | `Network \| None` | `None` | The outbound connections the sandbox can open. Defaults to [`Network.none()`](#network-none). |
| <a id="Sandbox.header_bindings"></a>`header_bindings` | `Sequence[HeaderBinding \| GitHubBinding \| MistralApiBinding \| WorkspaceHeaderBindings]` | `()` | The secrets the sandbox gets on those connections. |
| <a id="Sandbox.hooks"></a>`hooks` | `Sequence[SandboxHook]` | `()` | Sandbox hooks, which run when the sandbox is created and when the session closes. |
| <a id="Sandbox.access"></a>`access` | `Literal['none', 'files', 'full'] \| None` | `None` | The sandbox tools the model gets: `"full"`, `"files"` or `"none"`. `None` gives every level the sandbox supports. |

| Attribute | Type | Description |
| --- | --- | --- |
| `supported_network` | `tuple[Literal['none', 'all', 'allow'], ...]` | The `network` modes that the sandbox type can enforce, such as `("none", "all")`. |
| `supported_header_bindings` | `tuple[type[BaseModel], ...]` | The `header_bindings` types that the sandbox type serves. |
| `supported_access` | `Literal['none', 'files', 'full']` | The widest `access` level that the sandbox type serves. |
| `delete_on_cleanup` | `bool` | Whether the sandbox is deleted when the session closes. |
| `supports_background_processes` | `bool` | Whether the model can keep commands running in the background, through the built-in `process` tools. |

### `NoSandbox`

```python
class NoSandbox(*, hooks: Sequence[SandboxHook] = ())
```

Run without a sandbox.

Based on [`Sandbox`](#sandbox).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="NoSandbox.hooks"></a>`hooks` | `Sequence[SandboxHook]` | `()` | Sandbox hooks, which run when the sandbox is created and when the session closes. |

| Attribute | Type | Description |
| --- | --- | --- |
| `supported_network` | `tuple[Literal['none', 'all', 'allow'], ...]` | The `network` modes that the sandbox type can enforce: `"none"`. |
| `delete_on_cleanup` | `bool` | Whether the sandbox is deleted when the session closes. |

### `BashkitSandbox`

```python
class BashkitSandbox(
    *,
    instance_id: str | None = None,
    network: Network | None = None,
    block_private_ips: bool = True,
    hooks: Sequence[SandboxHook] = (),
    access: Literal['none', 'files', 'full'] | None = None,
)
```

A sandbox that runs the model's shell commands in the agent's process, through the Bashkit bash
interpreter, with no container and no Python. Its network is none by default.

A command without `timeout_seconds` gets 300 seconds.

Private and loopback addresses stay refused even when `network` allows them. Set
`block_private_ips=False` to reach a service on your machine, for example in local tests.

`instance_id` names the sandbox's folders on your machine, under the system's temporary
folder, together with each session's ID. A session reopened with the same `instance_id`, by
this process or a new one, finds its folders again. Without `instance_id`, the folders are
named after the session alone.

Based on [`Sandbox`](#sandbox).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="BashkitSandbox.instance_id"></a>`instance_id` | `str \| None` | `None` | A name for the sandbox's folders, together with each session's ID. |
| <a id="BashkitSandbox.network"></a>`network` | `Network \| None` | `None` | [`Network.none()`](#network-none), the default, [`Network.all()`](#network-all) or [`Network.allow(hosts=...)`](#network-allow). |
| <a id="BashkitSandbox.block_private_ips"></a>`block_private_ips` | `bool` | `True` | Whether private and loopback addresses stay refused whatever `network` allows. |
| <a id="BashkitSandbox.hooks"></a>`hooks` | `Sequence[SandboxHook]` | `()` | Sandbox hooks, which run when the sandbox is created and when the session closes. |
| <a id="BashkitSandbox.access"></a>`access` | `Literal['none', 'files', 'full'] \| None` | `None` | The sandbox tools the model gets: `"full"`, `"files"` or `"none"`. `None` gives every level the sandbox supports. |

| Attribute | Type | Description |
| --- | --- | --- |
| `supported_network` | `tuple[Literal['none', 'all', 'allow'], ...]` | The `network` modes that the sandbox type can enforce: `"none"`, `"all"` and `"allow"`. |

### `DangerousLocalSandbox`

```python
class DangerousLocalSandbox(
    *,
    shell: Literal['bash', 'sh'] | None = None,
    default_exec_timeout_seconds: int | None = None,
    workspace: str | None = None,
    delete_on_cleanup: bool | None = None,
    hooks: Sequence[SandboxHook] = (),
    access: Literal['none', 'files', 'full'] | None = None,
)
```

Runs commands directly in the process that runs the agent, with no isolation.

There is no container: the model's commands run on your machine as the user of that process.
Use it only for local development and CI, never in production.

Commands reach every network your machine reaches, so the sandbox's `network` is always
[`Network.all()`](#network-all).

`workspace` is the host folder where commands run and the agent reads and writes files.
Without it, the sandbox creates a new folder under
`~/.cache/mistral-vibe-harness-local-host/`. A relative `workspace` is resolved
against the working folder of the process that runs the agent.

`delete_on_cleanup` deletes the workspace when the session closes. It defaults to
`True` without `workspace` and to `False` with one, so the sandbox never deletes
your folder unless you ask. A workspace to delete must be absolute and must not contain
your home folder or the process's working folder; the session fails at start otherwise.

Based on [`Sandbox`](#sandbox).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="DangerousLocalSandbox.shell"></a>`shell` | `Literal['bash', 'sh'] \| None` | `None` | The shell that runs the agent's commands: `"bash"`, the default, or `"sh"`. |
| <a id="DangerousLocalSandbox.default_exec_timeout_seconds"></a>`default_exec_timeout_seconds` | `int \| None` | `None` | The time limit of a command that does not set its own. Defaults to `600`. |
| <a id="DangerousLocalSandbox.workspace"></a>`workspace` | `str \| None` | `None` | The host folder where commands run. Defaults to a new folder under `~/.cache/mistral-vibe-harness-local-host/`. |
| <a id="DangerousLocalSandbox.delete_on_cleanup"></a>`delete_on_cleanup` | `bool \| None` | `None` | Whether the workspace is deleted when the session closes. Defaults to `True` without `workspace` and to `False` with one. |
| <a id="DangerousLocalSandbox.hooks"></a>`hooks` | `Sequence[SandboxHook]` | `()` | Sandbox hooks, which run when the sandbox is created and when the session closes. |
| <a id="DangerousLocalSandbox.access"></a>`access` | `Literal['none', 'files', 'full'] \| None` | `None` | The sandbox tools the model gets: `"full"`, `"files"` or `"none"`. `None` gives every level the sandbox supports. |

| Attribute | Type | Description |
| --- | --- | --- |
| `supported_network` | `tuple[Literal['none', 'all', 'allow'], ...]` | The `network` modes that the sandbox type can enforce: `"all"`. |
| `supports_background_processes` | `bool` | Whether the model can keep commands running in the background, through the built-in `process` tools. |

### `LocalDockerSandbox`

```python
class LocalDockerSandbox(
    *,
    image: str | None = None,
    supports_background_processes: bool | None = None,
    shell: Literal['bash', 'sh'] | None = None,
    default_exec_timeout_seconds: int | None = None,
    setup_script: str | None = None,
    setup_script_timeout_seconds: int | None = None,
    network: Network | None = None,
    hooks: Sequence[SandboxHook] = (),
    access: Literal['none', 'files', 'full'] | None = None,
)
```

A sandbox in a Docker container on your machine, for development.

`network` defaults to [`Network.none()`](#network-none): the container has no network but loopback, and
neither has the setup script. [`Network.all()`](#network-all) gives it Docker's default network.

`default_exec_timeout_seconds` (600 by default) stops a command sent without a timeout of
its own, such as a sandbox hook's `ctx.sandbox.execute(...)`: the command and its children
get SIGTERM, then SIGKILL 5 seconds later, and it ends with exit code 124. The image needs a
`setsid` command (util-linux or BusyBox).

Based on [`Sandbox`](#sandbox).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="LocalDockerSandbox.image"></a>`image` | `str \| None` | `None` | The container image to run, which must provide `shell`. Defaults to `python:3.12-bookworm`. |
| <a id="LocalDockerSandbox.supports_background_processes"></a>`supports_background_processes` | `bool \| None` | `None` | Whether the model can keep commands running in the background. Defaults to `True` when you leave out `image` and to `False` when you pass it. |
| <a id="LocalDockerSandbox.shell"></a>`shell` | `Literal['bash', 'sh'] \| None` | `None` | The shell that runs the agent's commands: `"bash"`, the default, or `"sh"`. |
| <a id="LocalDockerSandbox.default_exec_timeout_seconds"></a>`default_exec_timeout_seconds` | `int \| None` | `None` | The time limit of a command that does not set its own. Defaults to `600`. |
| <a id="LocalDockerSandbox.setup_script"></a>`setup_script` | `str \| None` | `None` | A shell command run once after the container starts. |
| <a id="LocalDockerSandbox.setup_script_timeout_seconds"></a>`setup_script_timeout_seconds` | `int \| None` | `None` | The time limit of `setup_script`. Defaults to `300`. |
| <a id="LocalDockerSandbox.network"></a>`network` | `Network \| None` | `None` | [`Network.none()`](#network-none), the default, or [`Network.all()`](#network-all). |
| <a id="LocalDockerSandbox.hooks"></a>`hooks` | `Sequence[SandboxHook]` | `()` | Sandbox hooks, which run when the sandbox is created and when the session closes. |
| <a id="LocalDockerSandbox.access"></a>`access` | `Literal['none', 'files', 'full'] \| None` | `None` | The sandbox tools the model gets: `"full"`, `"files"` or `"none"`. `None` gives every level the sandbox supports. |

| Attribute | Type | Description |
| --- | --- | --- |
| `supported_network` | `tuple[Literal['none', 'all', 'allow'], ...]` | The `network` modes that the sandbox type can enforce: `"none"` and `"all"`. |

### `MistralSandbox`

```python
class MistralSandbox(
    *,
    image: str | None = None,
    supports_background_processes: bool | None = None,
    instance_type: str | None = None,
    region: str | None = None,
    name_prefix: str | None = None,
    ttl_seconds: int | None = None,
    idle_timeout_seconds: int | None = None,
    default_exec_timeout_seconds: int | None = None,
    privileged: bool | None = None,
    docker_daemon_enabled: bool | None = None,
    docker_daemon_network_mode: str | None = None,
    enable_light_sleep: bool | None = None,
    setup_script: str | None = None,
    setup_script_timeout_seconds: int | None = None,
    readiness_max_retries: int | None = None,
    readiness_interval_seconds: float | None = None,
    readiness_probe_timeout_seconds: int | None = None,
    wait_ready_timeout_seconds: int | None = None,
    enable_mesh: bool | None = None,
    network: Network | None = None,
    egress: EgressPolicy | None = None,
    header_bindings: Sequence[HeaderBinding | GitHubBinding | MistralApiBinding | WorkspaceHeaderBindings] = (),
    pre_provisioned_sandbox_id: str | None = None,
    entrypoint: Sequence[str] | None = None,
    cmd: Sequence[str] | None = None,
    hooks: Sequence[SandboxHook] = (),
    access: Literal['none', 'files', 'full'] | None = None,
    limit_runtime_memory: bool = False,
)
```

A sandbox Mistral runs for each session, on Mistral Cloud.

The API key's user needs the `cloud_user` role (Mistral Cloud User). Mistral Cloud filters
outbound traffic by IP address, so `network` takes [`Network.none()`](#network-none) or
[`Network.all()`](#network-all). `egress=EgressPolicy.custom(allow_cidrs=...)` opens the listed addresses
on top of [`Network.none()`](#network-none). Sandbox Proxy serves `header_bindings`.

An option you leave out, except `supports_background_processes`, `network`, `egress`,
`header_bindings`, `entrypoint`, `cmd`, `limit_runtime_memory`, `hooks` and `access`, reads its
default from the environment variable `AGENTS_SDK_MISTRAL_SANDBOX_<OPTION>`, such as
`AGENTS_SDK_MISTRAL_SANDBOX_INSTANCE_TYPE`.

Based on [`Sandbox`](#sandbox).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="MistralSandbox.image"></a>`image` | `str \| None` | `None` | The container image to run. Defaults to Mistral's public sandbox image. |
| <a id="MistralSandbox.supports_background_processes"></a>`supports_background_processes` | `bool \| None` | `None` | Whether the model can keep commands running in the background. Defaults to `True` when you leave out `image` and to `False` when you pass it. |
| <a id="MistralSandbox.instance_type"></a>`instance_type` | `str \| None` | `None` | The instance size, such as `"small"`, `"medium"`, `"large"` or `"2xlarge"`. Defaults to `"medium"`. |
| <a id="MistralSandbox.region"></a>`region` | `str \| None` | `None` | The region the sandbox runs in. Defaults to `"nl-north-1"`, the only Mistral Cloud region that can block traffic. On a self-hosted install, defaults to `"default"`. The sandbox API is self-hosted when its host is outside the domains Mistral operates: `AGENTS_SDK_MISTRAL_SANDBOX_API_HOST` with a sandbox API token, else `AGENTS_SDK_MISTRAL_CLOUD_API_URL`. |
| <a id="MistralSandbox.name_prefix"></a>`name_prefix` | `str \| None` | `None` | The start of the sandbox's name. Defaults to `"unknown"`. |
| <a id="MistralSandbox.ttl_seconds"></a>`ttl_seconds` | `int \| None` | `None` | How long after its creation Mistral Cloud deletes the sandbox, whatever happens. When neither this option nor its environment variable is set, a durable session's sandbox lives as long as the session can: until the session's lifetime limit, counted from its first run, plus `AGENTS_SDK_LIMIT_GRACE_SECONDS`. An in-process run's sandbox gets 24 hours. |
| <a id="MistralSandbox.idle_timeout_seconds"></a>`idle_timeout_seconds` | `int \| None` | `None` | The seconds idle before the sandbox sleeps. Defaults to `0`, which never sleeps. |
| <a id="MistralSandbox.default_exec_timeout_seconds"></a>`default_exec_timeout_seconds` | `int \| None` | `None` | The time limit of a command that does not set its own. Defaults to `30`, while [`LocalDockerSandbox`](#localdockersandbox) and [`DangerousLocalSandbox`](#dangerouslocalsandbox) wait `600`: raise it when a command such as a test run or a `git clone` takes longer. A command still running at its limit stops, and ends with exit code 124, the output it printed, and `MistralSandbox command timed out after Ns` on stderr. |
| <a id="MistralSandbox.privileged"></a>`privileged` | `bool \| None` | `None` | Whether the container runs privileged. Defaults to `False`. |
| <a id="MistralSandbox.docker_daemon_enabled"></a>`docker_daemon_enabled` | `bool \| None` | `None` | Whether to start a Docker daemon in the sandbox, which also makes it privileged. Defaults to `False`. |
| <a id="MistralSandbox.docker_daemon_network_mode"></a>`docker_daemon_network_mode` | `str \| None` | `None` | The network mode passed to that Docker daemon. Defaults to `"auto"`. |
| <a id="MistralSandbox.enable_light_sleep"></a>`enable_light_sleep` | `bool \| None` | `None` | Whether the sandbox uses light sleep, which wakes faster than deep sleep. Defaults to `True`. |
| <a id="MistralSandbox.setup_script"></a>`setup_script` | `str \| None` | `None` | A shell command run once after the sandbox starts. |
| <a id="MistralSandbox.setup_script_timeout_seconds"></a>`setup_script_timeout_seconds` | `int \| None` | `None` | The time limit of `setup_script`, and of the Docker daemon's start. Defaults to `300`. |
| <a id="MistralSandbox.readiness_max_retries"></a>`readiness_max_retries` | `int \| None` | `None` | How many times the SDK probes the started sandbox before it gives up. Defaults to `10`. |
| <a id="MistralSandbox.readiness_interval_seconds"></a>`readiness_interval_seconds` | `float \| None` | `None` | The seconds between two readiness probes. Defaults to `2.0`. |
| <a id="MistralSandbox.readiness_probe_timeout_seconds"></a>`readiness_probe_timeout_seconds` | `int \| None` | `None` | The time limit of one readiness probe. Defaults to `5`. |
| <a id="MistralSandbox.wait_ready_timeout_seconds"></a>`wait_ready_timeout_seconds` | `int \| None` | `None` | How long the SDK waits for the sandbox to be ready. Defaults to `300`. |
| <a id="MistralSandbox.enable_mesh"></a>`enable_mesh` | `bool \| None` | `None` | Whether the Mistral Cloud service mesh is on for the sandbox. Defaults to `False`. |
| <a id="MistralSandbox.network"></a>`network` | `Network \| None` | `None` | [`Network.none()`](#network-none), the default, or [`Network.all()`](#network-all). |
| <a id="MistralSandbox.egress"></a>`egress` | `EgressPolicy \| None` | `None` | [`EgressPolicy.custom(allow_cidrs=...)`](#egresspolicy-custom), the IP addresses to open on top of [`Network.none()`](#network-none). |
| <a id="MistralSandbox.header_bindings"></a>`header_bindings` | `Sequence[HeaderBinding \| GitHubBinding \| MistralApiBinding \| WorkspaceHeaderBindings]` | `()` | [`GitHubBinding`](#githubbinding), [`MistralApiBinding`](#mistralapibinding), [`HeaderBinding`](#headerbinding) and [`WorkspaceHeaderBindings`](#workspaceheaderbindings), which Sandbox Proxy serves. A [`HeaderBinding`](#headerbinding) adds a workspace secret, read as the session's user, on HTTPS requests to its host's default port; it takes the secret's reference in code, [`MistralSecret.workspace(NAME)`](/studio/agents/reference/agent#mistralsecret-workspace), and cannot be combined with [`WorkspaceHeaderBindings`](#workspaceheaderbindings). `NAME` is lowercase letters, digits, underscores and hyphens, and does not start with a hyphen. |
| <a id="MistralSandbox.pre_provisioned_sandbox_id"></a>`pre_provisioned_sandbox_id` | `str \| None` | `None` | The ID of a running Mistral Cloud sandbox to use instead of creating one. |
| <a id="MistralSandbox.entrypoint"></a>`entrypoint` | `Sequence[str] \| None` | `None` | **Experimental**. The image's `ENTRYPOINT`, a list such as `["/usr/bin/tini", "--"]`. Without it, Mistral Cloud reads the image's `ENTRYPOINT` and `CMD` from its registry before it starts the sandbox, which for a private image needs a registry secret that can read it; with it, Mistral Cloud skips that read and runs this command. The image's `CMD` then does not run: pass a command in `cmd`. An agent that sets it needs a build when you deploy it with Studio. |
| <a id="MistralSandbox.cmd"></a>`cmd` | `Sequence[str] \| None` | `None` | **Experimental**. The arguments of `entrypoint`, a list such as `["sleep", "infinity"]`. It must not exit: the sandbox stops when it does. The image's `CMD` fits only if it runs until it is stopped, as a server does; a shell such as `["bash"]` exits at once, with no input. Needs `entrypoint`: `cmd` alone raises `ValueError`. |
| <a id="MistralSandbox.hooks"></a>`hooks` | `Sequence[SandboxHook]` | `()` | Sandbox hooks, which run when the sandbox is created and when the session closes. |
| <a id="MistralSandbox.access"></a>`access` | `Literal['none', 'files', 'full'] \| None` | `None` | The sandbox tools the model gets: `"full"`, `"files"` or `"none"`. `None` gives every level the sandbox supports. |
| <a id="MistralSandbox.limit_runtime_memory"></a>`limit_runtime_memory` | `bool` | `False` | **Experimental**. Whether to limit each Node.js process's heap, and each Go process's memory, to three quarters of the instance's memory, set as `NODE_OPTIONS=--max-old-space-size=<MiB>` and `GOMEMLIMIT=<MiB>MiB` in the sandbox's environment when it is created, in place of the image's own values. Without it, Node.js's heap takes at most half of the instance's memory and no more than about 4 GiB, and Go sets no limit. A `pre_provisioned_sandbox_id` sandbox, created already, keeps its own environment. Defaults to `False`. |

| Attribute | Type | Description |
| --- | --- | --- |
| `supported_network` | `tuple[Literal['none', 'all', 'allow'], ...]` | The `network` modes that the sandbox type can enforce: `"none"` and `"all"`. |
| `supported_header_bindings` | `tuple[type[BaseModel], ...]` | The `header_bindings` types that the sandbox type serves. |
| `authored_settings` | `Mapping[str, Any]` | The options you passed, before this process's environment fills in the rest. |
| `egress_policy` | `EgressPolicy` | The IP-level policy that enforces `network` and `egress` on Mistral Cloud. |

### `SandboxExecutionResult`

```python
class SandboxExecutionResult(exit_code: int, stdout: str, stderr: str)
```

Output of a command run in the current session sandbox.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="SandboxExecutionResult.exit_code"></a>`exit_code` | `int` | required | The command's exit code: `0` on success. |
| <a id="SandboxExecutionResult.stdout"></a>`stdout` | `str` | required | What the command wrote to standard output. |
| <a id="SandboxExecutionResult.stderr"></a>`stderr` | `str` | required | What the command wrote to standard error. |

### Sandbox hooks

#### `SandboxHook`

```python
class SandboxHook
```

Code that runs when the sandbox is created and when the session closes.

`on_create` and `on_destroy` may declare session inputs with
`Annotated[T, agents.Depends()]` parameters, like tools and hooks.

On a deployed agent, `on_create` and `on_destroy` run in the agent loop: use `ctx.sandbox`
for commands and files, and [`agents.now()`](/studio/agents/reference/hooks-and-contexts#agents-now) and [`agents.sleep()`](/studio/agents/reference/hooks-and-contexts#agents-sleep) for time.

The arguments a subclass is constructed with are recorded, so a deployed agent rebuilds the
sandbox hook with the same arguments. They must be JSON values. A subclass that writes its own
`to_unified_state` and `from_unified_state` replaces this contract.

##### `SandboxHook.to_unified_state`

```python
def to_unified_state() -> dict[str, JsonValue]
```

Return the arguments the sandbox hook was constructed with, which a deployed agent rebuilds it from.

##### `SandboxHook.from_unified_state`

```python
@classmethod
def from_unified_state(state: dict[str, JsonValue]) -> Self
```

Rebuild the sandbox hook by calling its constructor with the recorded arguments.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="SandboxHook.from_unified_state.state"></a>`state` | `dict[str, JsonValue]` | required | The state that `to_unified_state()` returned. |

##### `SandboxHook.on_create`

```python
async def on_create(ctx: SandboxCallbackContext) -> None
```

Runs once when the sandbox is ready, before the agent first uses it. The default does nothing.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="SandboxHook.on_create.ctx"></a>`ctx` | `SandboxCallbackContext` | required | An [`agents.SandboxCallbackContext`](/studio/agents/reference/hooks-and-contexts#sandboxcallbackcontext) on the sandbox that was created. |

##### `SandboxHook.on_destroy`

```python
async def on_destroy(ctx: SandboxCallbackContext) -> None
```

Runs once when the session closes. The default does nothing.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="SandboxHook.on_destroy.ctx"></a>`ctx` | `SandboxCallbackContext` | required | An [`agents.SandboxCallbackContext`](/studio/agents/reference/hooks-and-contexts#sandboxcallbackcontext) on the session's sandbox, as the session closes. |

#### `pattern.sandbox_hook.GitIdentity`

```python
class GitIdentity(*, name: str, email: str)
```

Set the sandbox's global git `user.name` and `user.email` when it is created:

```python
agents.pattern.sandbox_hook.GitIdentity(name="Acme Bot", email="bot@acme.com")
```

A `git config` that exits non-zero is run again, up to three times in all, before the sandbox fails.

[`DangerousLocalSandbox`](#dangerouslocalsandbox) refuses it: on your machine, it would overwrite your `~/.gitconfig`.

Based on [`SandboxHook`](#sandboxhook).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="pattern.sandbox_hook.GitIdentity.name"></a>`name` | `str` | required | The git `user.name`. |
| <a id="pattern.sandbox_hook.GitIdentity.email"></a>`email` | `str` | required | The git `user.email`. |

### Network

#### `EgressPolicy`

```python
class EgressPolicy(
    *,
    mode: Literal['block_all', 'allow_all', 'custom'] = 'block_all',
    allow_cidrs: tuple[str, ...] = (),
)
```

The IP addresses a [`MistralSandbox`](#mistralsandbox) can open connections to, on top of its `network`.

Pass [`EgressPolicy.custom(allow_cidrs=...)`](#egresspolicy-custom) as [`MistralSandbox(egress=...)`](#mistralsandbox), which takes only `custom()`.
`block_all()` and `allow_all()` describe [`MistralSandbox.egress_policy`](#mistralsandbox) for [`Network.none()`](#network-none) and
[`Network.all()`](#network-all).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="EgressPolicy.mode"></a>`mode` | `Literal['block_all', 'allow_all', 'custom']` | `'block_all'` | `"custom"` opens `allow_cidrs`; `"block_all"` and `"allow_all"` stand for [`Network.none()`](#network-none) and [`Network.all()`](#network-all). |
| <a id="EgressPolicy.allow_cidrs"></a>`allow_cidrs` | `tuple[str, ...]` | `()` | The IP addresses or CIDR ranges to open, such as `"203.0.113.0/24"`. |

##### `EgressPolicy.block_all`

```python
@classmethod
def block_all() -> EgressPolicy
```

Block every outbound connection: the `egress_policy` of a [`MistralSandbox`](#mistralsandbox) with [`Network.none()`](#network-none).

##### `EgressPolicy.allow_all`

```python
@classmethod
def allow_all() -> EgressPolicy
```

Allow every outbound connection: the `egress_policy` of a [`MistralSandbox`](#mistralsandbox) with [`Network.all()`](#network-all).

##### `EgressPolicy.custom`

```python
@classmethod
def custom(*, allow_cidrs: Sequence[str]) -> EgressPolicy
```

Open the listed addresses on top of [`Network.none()`](#network-none).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="EgressPolicy.custom.allow_cidrs"></a>`allow_cidrs` | `Sequence[str]` | required | The IP addresses or CIDR ranges to open, such as `"203.0.113.0/24"`. |

#### `Network`

```python
class Network(*, mode: Literal['none', 'all', 'allow'] = 'none', hosts: tuple[str, ...] = ())
```

Outbound network of a sandbox. Build it with `none()`, `all()` or `allow(hosts=...)`.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Network.mode"></a>`mode` | `Literal['none', 'all', 'allow']` | `'none'` | `"none"` for no outbound connection, `"all"` for every one, `"allow"` for the listed hosts only. |
| <a id="Network.hosts"></a>`hosts` | `tuple[str, ...]` | `()` | The `host` or `host:port` entries an `"allow"` network reaches over HTTPS; empty otherwise. |

##### `Network.none`

```python
@classmethod
def none() -> Self
```

No outbound connection.

##### `Network.all`

```python
@classmethod
def all() -> Self
```

Every outbound connection.

##### `Network.allow`

```python
@classmethod
def allow(*, hosts: Sequence[str]) -> Self
```

Only HTTPS connections to the listed `host` or `host:port` entries. Wildcards are not accepted.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Network.allow.hosts"></a>`hosts` | `Sequence[str]` | required | The `host` or `host:port` entries, at least one. |

##### `Network.reaches`

```python
def reaches(host: str) -> bool
```

Whether this network opens connections to `host`, a `host[:port]` entry.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="Network.reaches.host"></a>`host` | `str` | required | The `host` or `host:port` entry to check. |

#### `HeaderBinding`

```python
class HeaderBinding(
    *,
    host: str,
    header: str,
    secret_name: str,
    path_prefix: str = '/',
    prefix: str = '',
    suffix: str = '',
)
```

Add a secret to the HTTPS requests that a sandbox sends to one host.

`secret_name` picks a secret that [`Agent(secrets=...)`](/studio/agents/reference/agent#agent) declares. A sandbox that lists
`HeaderBinding` in `supported_header_bindings` takes it, and adds `prefix + value + suffix` as
the `header` of each matching request. A [`MistralSandbox`](#mistralsandbox) takes it too, for a secret declared
as [`MistralSecret.workspace(NAME)`](/studio/agents/reference/agent#mistralsecret-workspace).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="HeaderBinding.host"></a>`host` | `str` | required | The `host` or `host:port` whose requests get the header. |
| <a id="HeaderBinding.header"></a>`header` | `str` | required | The name of the header, such as `"Authorization"`. |
| <a id="HeaderBinding.secret_name"></a>`secret_name` | `str` | required | The name of a secret that [`Agent(secrets=...)`](/studio/agents/reference/agent#agent) declares. |
| <a id="HeaderBinding.path_prefix"></a>`path_prefix` | `str` | `'/'` | Only requests whose path starts with it get the header. |
| <a id="HeaderBinding.prefix"></a>`prefix` | `str` | `''` | The text before the secret's value, such as `"Bearer "`. |
| <a id="HeaderBinding.suffix"></a>`suffix` | `str` | `''` | The text after the secret's value. |

| Attribute | Type | Description |
| --- | --- | --- |
| `kind` | `Literal['header_binding']` | Always `"header_binding"`. |

#### `GitHubBinding`

```python
class GitHubBinding(
    *,
    repos: tuple[str, ...] | Literal['all'],
    ttl_seconds: int = 3600,
    host: str = 'github.com',
)
```

Give a sandbox Git and GitHub API access as the session user.

Sandbox Proxy gets a short-lived token for the user's GitHub access, and the sandbox's `git`
and `gh` use it without seeing it. It does more than a header binding: it also sets up `git`
and `gh`, and checks each request against `repos`. It takes no `secret_name` because the
token never comes from [`Agent(secrets=...)`](/studio/agents/reference/agent#agent). `repos` lists the `owner/repository` names the
sandbox can reach, or is `"all"` for every repository the user can reach. The token is renewed
before `ttl_seconds` elapse.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="GitHubBinding.repos"></a>`repos` | `tuple[str, ...] \| Literal['all']` | required | The `owner/repository` names the sandbox can reach, or `"all"` for every repository the user can reach. |
| <a id="GitHubBinding.ttl_seconds"></a>`ttl_seconds` | `int` | `3600` | How long one token lives; it is renewed before it expires. |
| <a id="GitHubBinding.host"></a>`host` | `str` | `'github.com'` | The GitHub host: `"github.com"`. |

| Attribute | Type | Description |
| --- | --- | --- |
| `kind` | `Literal['github']` | Always `"github"`. |

#### `MistralApiBinding`

```python
class MistralApiBinding(*, ttl_seconds: int = 3600)
```

Give a sandbox Mistral API access as the session user.

Sandbox Proxy gives the sandbox a `MISTRAL_API_KEY` that only the proxy accepts, and the
proxy URL as `MISTRAL_API_HTTP_PROXY`. Clients that send their Mistral API requests through
that proxy, such as the `agents` CLI, act as the session user without seeing a real
credential. The credential is renewed before `ttl_seconds` elapse.

`run_as` names that identity. `"auto"`, the only value, is the session's user, or, in a
local run, the user of `MISTRAL_API_KEY`.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="MistralApiBinding.ttl_seconds"></a>`ttl_seconds` | `int` | `3600` | How long one credential lives; it is renewed before it expires. |

| Attribute | Type | Description |
| --- | --- | --- |
| `kind` | `Literal['mistral_api']` | Always `"mistral_api"`. |
| `run_as` | `Literal['auto']` | `"auto"`, the only value: the session's user, or, in a local run, the user of `MISTRAL_API_KEY`. |

#### `WorkspaceHeaderBindings`

```python
class WorkspaceHeaderBindings()
```

Route a Mistral sandbox through Sandbox Proxy, and apply the rules a workspace admin stored there.

Each rule adds a workspace secret to the HTTPS requests that match it. The rules and their
secrets are not in the agent code, and the sandbox never sees the secrets.

| Attribute | Type | Description |
| --- | --- | --- |
| `kind` | `Literal['workspace_header_bindings']` | Always `"workspace_header_bindings"`. |
