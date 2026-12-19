# Agent settings

Source: /studio/agents/reference/agent-settings

> An agent's settings as data: the arguments of `Agent(...)` that are neither code nor secrets.

An agent's settings as data: the arguments of [`Agent(...)`](/studio/agents/reference/agent#agent) that are neither code nor secrets, with the same names. A type that is only data, such as [`agents.Network`](/studio/agents/reference/sandboxes#network) or [`agents.Builtins`](/studio/agents/reference/agent#builtins), is the same in both. The settings of a class that also holds code, such as [`agents.MistralSandbox`](/studio/agents/reference/sandboxes#mistralsandbox), are [`agents.MistralSandboxSettings`](#mistralsandboxsettings).

| Name | What it is |
| --- | --- |
| [`AgentSettings`](#agentsettings) | The data of an agent: the arguments of [`agents.Agent(...)`](/studio/agents/reference/agent#agent) that are neither code nor secrets. |
| [`AgentSettingsPatch`](#agentsettingspatch) | Changes to some settings of an agent. |
| [`BuiltinsSettingsPatch`](#builtinssettingspatch) | Changes to the built-in features of an agent. |
| [`SandboxSettings`](#sandboxsettings) | [`agents.Sandbox`](/studio/agents/reference/sandboxes#sandbox): the settings of a sandbox, by its `kind`: `"none"`, `"bashkit"` or `"mistral"`. |
| [`NoSandboxSettings`](#nosandboxsettings) | [`agents.NoSandbox`](/studio/agents/reference/sandboxes#nosandbox): no shell and no files. |
| [`BashkitSandboxSettings`](#bashkitsandboxsettings) | [`agents.BashkitSandbox`](/studio/agents/reference/sandboxes#bashkitsandbox): a sandbox that runs in the agent's process. |
| [`MistralSandboxSettings`](#mistralsandboxsettings) | [`agents.MistralSandbox`](/studio/agents/reference/sandboxes#mistralsandbox): a sandbox that Mistral runs for each Session. |
| [`UnknownSandboxSettings`](#unknownsandboxsettings) | A sandbox of a kind that this release does not know, which a newer release wrote. |
| [`SandboxSettingsPatch`](#sandboxsettingspatch) | Changes to the agent's sandbox. |
| [`SandboxHeaderBindingSettings`](#sandboxheaderbindingsettings) | One binding of a Mistral sandbox. |
| [`SessionHeaderBindingSettings`](#sessionheaderbindingsettings) | One binding that a Session or a patch gives a Mistral sandbox. |
| [`HeaderBindingSettings`](#headerbindingsettings) | [`agents.HeaderBinding`](/studio/agents/reference/sandboxes#headerbinding) with its secret's reference: Sandbox Proxy adds a workspace secret as a header of the HTTPS requests that a Mistral sandbox sends to one host. |
| [`SessionGitProviderIntegration`](#sessiongitproviderintegration) | Access to repositories on one Git provider, for the Session's user. |
| [`SessionGitResource`](#sessiongitresource) | One repository or project on a Git provider. |
| [`SessionMistralApiBinding`](#sessionmistralapibinding) | [`agents.MistralApiBinding`](/studio/agents/reference/sandboxes#mistralapibinding): Mistral API access as the Session's user. |
| [`SessionWorkspaceHeaderBindings`](#sessionworkspaceheaderbindings) | [`agents.WorkspaceHeaderBindings`](/studio/agents/reference/sandboxes#workspaceheaderbindings): the secret-injection rules a workspace admin stored in Sandbox Proxy. |
| [`UnknownHeaderBindingSettings`](#unknownheaderbindingsettings) | A binding of a Mistral sandbox of a kind that this release does not know, which a newer release wrote. |
| [`ConnectorSettings`](#connectorsettings) | [`agents.connector(name)`](/studio/agents/reference/connectors-and-mcp#agents-connector): one connector that the workspace set up in Studio. |
| [`AllConnectorsSettings`](#allconnectorssettings) | [`agents.all_connectors()`](/studio/agents/reference/connectors-and-mcp#agents-all_connectors): every connector that the Session's user connected, as of the Session's start. |
| [`UnknownConnectorSettings`](#unknownconnectorsettings) | A connector entry of a kind that this release does not know, which a newer release wrote. |
| [`RemoteMCPSettings`](#remotemcpsettings) | [`agents.RemoteMCP`](/studio/agents/reference/connectors-and-mcp#remotemcp): an MCP server that is not a Studio connector. |
| [`LocalSkillBundleSettings`](#localskillbundlesettings) | [`agents.LocalSkillBundle.from_directory(path)`](/studio/agents/reference/agent#localskillbundle-from_directory): a skill folder that ships with the agent's code. |
| [`RegistrySkillSettings`](#registryskillsettings) | [`agents.RegistrySkill`](/studio/agents/reference/agent#registryskill): one skill of the workspace's AI Registry. |
| [`AllRegistrySkillsSettings`](#allregistryskillssettings) | [`agents.all_registry_skills()`](/studio/agents/reference/agent#agents-all_registry_skills): every skill of the AI Registry that the Session's user can use. |
| [`UnknownSkillSettings`](#unknownskillsettings) | A skill of a kind that this release does not know, which a newer release wrote. |

### `AgentSettings`

```python
class AgentSettings(
    *,
    model: str | None = None,
    provider: Literal['mistral', 'openai', 'anthropic'] | None = None,
    instructions: str | None = None,
    keyed_instructions: dict[str, str] | None = None,
    description: str | None = None,
    reasoning_effort: Literal['off', 'none', 'minimal', 'low', 'medium', 'high', 'xhigh', 'max'] | None = None,
    temperature: float | None = None,
    max_iterations: int | None = None,
    first_output_timeout_seconds: float | None = None,
    max_identical_tool_failures: int | None = None,
    bash_timeout: BashTimeout | None = None,
    auto_compact_threshold: int | None = None,
    permission_mode: Literal['auto', 'ask', 'deny'] | None = None,
    permission_policy: PermissionPolicy | None = None,
    builtins: Builtins | None = None,
    tool_errors: Literal['hide', 'show', 'raise'] | None = None,
    environment: SandboxSettings | None = None,
    connectors: tuple[ConnectorSettings | AllConnectorsSettings | UnknownConnectorSettings, ...] | None = None,
    mcps: dict[str, RemoteMCPSettings] | None = None,
    skills: tuple[LocalSkillBundleSettings | RegistrySkillSettings | AllRegistrySkillsSettings | UnknownSkillSettings, ...] | None = None,
)
```

The data of an agent: the arguments of [`agents.Agent(...)`](/studio/agents/reference/agent#agent) that are neither code nor secrets.

A field left out (`None`) is one the settings do not describe.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="AgentSettings.model"></a>`model` | `str \| None` | `None` | The model, such as `"mistral-large-4"`. |
| <a id="AgentSettings.provider"></a>`provider` | `Literal['mistral', 'openai', 'anthropic'] \| None` | `None` | Whose API serves the model: `"mistral"`, `"openai"` or `"anthropic"`. |
| <a id="AgentSettings.instructions"></a>`instructions` | `str \| None` | `None` | The instructions to the model. |
| <a id="AgentSettings.keyed_instructions"></a>`keyed_instructions` | `dict[str, str] \| None` | `None` | Standing instructions that each session starts with, by key, in delivery order. |
| <a id="AgentSettings.description"></a>`description` | `str \| None` | `None` | What the agent does, in a sentence. |
| <a id="AgentSettings.reasoning_effort"></a>`reasoning_effort` | `Literal['off', 'none', 'minimal', 'low', 'medium', 'high', 'xhigh', 'max'] \| None` | `None` | How much the model reasons, from `"off"` to `"max"`. |
| <a id="AgentSettings.temperature"></a>`temperature` | `float \| None` | `None` | The sampling temperature, from `0` to `2`. |
| <a id="AgentSettings.max_iterations"></a>`max_iterations` | `int \| None` | `None` | The most steps of the agent loop in one turn. |
| <a id="AgentSettings.first_output_timeout_seconds"></a>`first_output_timeout_seconds` | `float \| None` | `None` | How long one model call waits for its first output. |
| <a id="AgentSettings.max_identical_tool_failures"></a>`max_identical_tool_failures` | `int \| None` | `None` | **Experimental**. The most times in a row that the same tool call may fail the same way before the turn stops. |
| <a id="AgentSettings.bash_timeout"></a>`bash_timeout` | `BashTimeout \| None` | `None` | **Experimental**. How long a bash command may run: `default_seconds` when the call gives no timeout, and at most `max_seconds`. |
| <a id="AgentSettings.auto_compact_threshold"></a>`auto_compact_threshold` | `int \| None` | `None` | The number of tokens at which the loop summarizes older turns. |
| <a id="AgentSettings.permission_mode"></a>`permission_mode` | `Literal['auto', 'ask', 'deny'] \| None` | `None` | Which tool calls need an approval. |
| <a id="AgentSettings.permission_policy"></a>`permission_policy` | `PermissionPolicy \| None` | `None` | The permission rules. |
| <a id="AgentSettings.builtins"></a>`builtins` | `Builtins \| None` | `None` | The built-in features. |
| <a id="AgentSettings.tool_errors"></a>`tool_errors` | `Literal['hide', 'show', 'raise'] \| None` | `None` | What the model sees when a tool fails unexpectedly: `"hide"`, `"show"` or `"raise"`. |
| <a id="AgentSettings.environment"></a>`environment` | `SandboxSettings \| None` | `None` | The agent's sandbox: its `kind` (`"none"`, `"bashkit"` or `"mistral"`) and its settings. `None` when the settings do not describe it, as for a custom or a local sandbox. A kind that a newer release adds reads as [`UnknownSandboxSettings`](#unknownsandboxsettings). |
| <a id="AgentSettings.connectors"></a>`connectors` | `tuple[ConnectorSettings \| AllConnectorsSettings \| UnknownConnectorSettings, ...] \| None` | `None` | The connectors, each `{"connector_name": ...}`, or `{"kind": "all_connectors"}`. A gateway connector, such as [`WebSearch()`](/studio/agents/reference/connectors-and-mcp#pattern-connector-websearch), is code, like a tool: the settings do not describe it. An entry of a kind that a newer release adds reads as [`UnknownConnectorSettings`](#unknownconnectorsettings). |
| <a id="AgentSettings.mcps"></a>`mcps` | `dict[str, RemoteMCPSettings] \| None` | `None` | The MCP servers that are not connectors, by name. |
| <a id="AgentSettings.skills"></a>`skills` | `tuple[LocalSkillBundleSettings \| RegistrySkillSettings \| AllRegistrySkillsSettings \| UnknownSkillSettings, ...] \| None` | `None` | The skills, at most 64, each `{"kind": "local_skill_bundle", "directory": ...}`, `{"kind": "registry_skill", "id": ...}` or `{"kind": "all_registry_skills"}`. A kind that a newer release adds reads as [`UnknownSkillSettings`](#unknownskillsettings). `None` for an agent without skills, and for skills the settings cannot name, such as a bundle built from its files, a folder outside the agent's `skills/` folder, [`agents.SandboxWorkspaceSkills`](/studio/agents/reference/agent#sandboxworkspaceskills), or more than 64 skills. |

### `AgentSettingsPatch`

```python
class AgentSettingsPatch(
    *,
    model: str | None = None,
    instructions: str | None = None,
    reasoning_effort: Literal['off', 'none', 'minimal', 'low', 'medium', 'high', 'xhigh', 'max'] | None = None,
    temperature: float | None = None,
    max_iterations: int | None = None,
    first_output_timeout_seconds: float | None = None,
    bash_timeout: BashTimeout | None = None,
    auto_compact_threshold: int | None = None,
    builtins: BuiltinsSettingsPatch | None = None,
    environment: SandboxSettingsPatch | UnknownSandboxSettings | None = None,
    connectors: tuple[ConnectorSettings | AllConnectorsSettings | UnknownConnectorSettings, ...] | None = None,
    skills: tuple[LocalSkillBundleSettings | RegistrySkillSettings | AllRegistrySkillsSettings | UnknownSkillSettings, ...] | None = None,
    provider: Literal['mistral', 'openai', 'anthropic'] | None = None,
    permission_mode: Literal['auto', 'ask', 'deny'] | None = None,
    permission_policy: PermissionPolicy | None = None,
    tool_errors: Literal['hide', 'show', 'raise'] | None = None,
    keyed_instructions: dict[str, str] | None = None,
    max_identical_tool_failures: int | None = None,
    mcps: dict[str, RemoteMCPSettings] | None = None,
)
```

Changes to some settings of an agent. A setting left out keeps the agent's value.

It has every setting of [`AgentSettings`](#agentsettings) except `description`, which describes the agent itself. A patch
sets values, and never removes one: it cannot clear the agent's `egress` or `permission_policy`. So no
patch opens the network of a sandbox with a custom `egress`, or sets `permission_mode` to `"ask"` or
`"deny"` on an agent with a `permission_policy`: the merged settings refuse both.

Inherits `model`, `instructions`, `reasoning_effort`, `temperature`, `max_iterations`, `first_output_timeout_seconds`, `bash_timeout`, `auto_compact_threshold`, `builtins`, `connectors` and `skills` from [`SessionAgentSettingsPatch`](/studio/agents/reference/agent#sessionagentsettingspatch).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="AgentSettingsPatch.environment"></a>`environment` | `SandboxSettingsPatch \| UnknownSandboxSettings \| None` | `None` | Changes to the sandbox: the arguments of [`agents.MistralSandbox`](/studio/agents/reference/sandboxes#mistralsandbox) or [`agents.BashkitSandbox`](/studio/agents/reference/sandboxes#bashkitsandbox). A key left out keeps the agent's value, and a list replaces the agent's. `header_bindings` takes `{"kind": "mistral_api"}`, `{"kind": "workspace_header_bindings"}` and the `git_provider` bindings of Sandbox Proxy. A kind that a newer release adds reads as [`agents.UnknownSandboxSettings`](#unknownsandboxsettings), and what applies the patch refuses it. |
| <a id="AgentSettingsPatch.provider"></a>`provider` | `Literal['mistral', 'openai', 'anthropic'] \| None` | `None` | Whose API serves the model: `"mistral"`, `"openai"` or `"anthropic"`. |
| <a id="AgentSettingsPatch.permission_mode"></a>`permission_mode` | `Literal['auto', 'ask', 'deny'] \| None` | `None` | Which tool calls need an approval, as [`Agent(permission_mode=...)`](/studio/agents/reference/agent#agent). |
| <a id="AgentSettingsPatch.permission_policy"></a>`permission_policy` | `PermissionPolicy \| None` | `None` | Permission rules, at most 32,000 bytes as compact JSON. They replace the agent's rules. |
| <a id="AgentSettingsPatch.tool_errors"></a>`tool_errors` | `Literal['hide', 'show', 'raise'] \| None` | `None` | What the model sees when a tool fails unexpectedly: `"hide"`, `"show"` or `"raise"`. |
| <a id="AgentSettingsPatch.keyed_instructions"></a>`keyed_instructions` | `dict[str, str] \| None` | `None` | Standing instructions that each session starts with, by key. They replace the agent's. |
| <a id="AgentSettingsPatch.max_identical_tool_failures"></a>`max_identical_tool_failures` | `int \| None` | `None` | **Experimental**. The most times in a row that the same tool call may fail the same way before the turn stops. |
| <a id="AgentSettingsPatch.mcps"></a>`mcps` | `dict[str, RemoteMCPSettings] \| None` | `None` | MCP servers by name, each with the options of [`agents.RemoteMCP`](/studio/agents/reference/connectors-and-mcp#remotemcp). They replace the agent's. |

### Model and loop

#### `BuiltinsSettingsPatch`

```python
class BuiltinsSettingsPatch(
    *,
    skills: bool | None = None,
    subagents: bool | None = None,
    programmatic_tool_calling: bool | ProgrammaticToolCallingConfig | None = None,
    background_processes: bool | None = None,
)
```

Changes to the built-in features of an agent. A feature left out keeps the agent's value.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="BuiltinsSettingsPatch.skills"></a>`skills` | `bool \| None` | `None` | The `skill` tool, offered while the agent has at least one skill. An agent with it off cannot declare skills. |
| <a id="BuiltinsSettingsPatch.subagents"></a>`subagents` | `bool \| None` | `None` | Starting subagents. Needs programmatic tool calling. An agent with it off cannot declare subagents. |
| <a id="BuiltinsSettingsPatch.programmatic_tool_calling"></a>`programmatic_tool_calling` | `bool \| ProgrammaticToolCallingConfig \| None` | `None` | `run_typescript` and your tools as typed functions, plus `search_tool_functions` when there is something to discover. |
| <a id="BuiltinsSettingsPatch.background_processes"></a>`background_processes` | `bool \| None` | `None` | Long-running processes, called from programs. Need `full` sandbox access and programmatic tool calling. `True` or `False`: a patch cannot set them back to "on when the sandbox supports them". |

### Sandbox

#### `SandboxSettings`

```python
type SandboxSettings = (
    NoSandboxSettings
    | BashkitSandboxSettings
    | MistralSandboxSettings
    | UnknownSandboxSettings
)
```

[`agents.Sandbox`](/studio/agents/reference/sandboxes#sandbox): the settings of a sandbox, by its `kind`: `"none"`, `"bashkit"` or `"mistral"`.

#### `NoSandboxSettings`

```python
class NoSandboxSettings()
```

[`agents.NoSandbox`](/studio/agents/reference/sandboxes#nosandbox): no shell and no files.

| Attribute | Type | Description |
| --- | --- | --- |
| `kind` | `Literal['none']` | Always `"none"`. |

#### `BashkitSandboxSettings`

```python
class BashkitSandboxSettings(
    *,
    instance_id: str | None = None,
    network: Network | None = None,
    block_private_ips: bool | None = None,
    access: Literal['none', 'files', 'full'] | None = None,
)
```

[`agents.BashkitSandbox`](/studio/agents/reference/sandboxes#bashkitsandbox): a sandbox that runs in the agent's process.

A value left out takes the default of [`BashkitSandbox`](/studio/agents/reference/sandboxes#bashkitsandbox).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="BashkitSandboxSettings.instance_id"></a>`instance_id` | `str \| None` | `None` | A name for the sandbox's folders, together with each session's ID. |
| <a id="BashkitSandboxSettings.network"></a>`network` | `Network \| None` | `None` | [`Network.none()`](/studio/agents/reference/sandboxes#network-none), the default, [`Network.all()`](/studio/agents/reference/sandboxes#network-all) or [`Network.allow(hosts=...)`](/studio/agents/reference/sandboxes#network-allow). |
| <a id="BashkitSandboxSettings.block_private_ips"></a>`block_private_ips` | `bool \| None` | `None` | Whether private and loopback addresses stay refused whatever `network` allows. |
| <a id="BashkitSandboxSettings.access"></a>`access` | `Literal['none', 'files', 'full'] \| None` | `None` | The sandbox tools the model gets: "files" gives the file tools, "full" adds bash, and "none" gives neither. Left out, every level the sandbox supports. |

| Attribute | Type | Description |
| --- | --- | --- |
| `kind` | `Literal['bashkit']` | Always `"bashkit"`. |

#### `MistralSandboxSettings`

```python
class MistralSandboxSettings(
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
    header_bindings: tuple[SandboxHeaderBindingSettings, ...] = (),
    pre_provisioned_sandbox_id: str | None = None,
    access: Literal['none', 'files', 'full'] | None = None,
)
```

[`agents.MistralSandbox`](/studio/agents/reference/sandboxes#mistralsandbox): a sandbox that Mistral runs for each Session.

A value left out takes the default of [`MistralSandbox`](/studio/agents/reference/sandboxes#mistralsandbox).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="MistralSandboxSettings.image"></a>`image` | `str \| None` | `None` | The container image to run. Defaults to Mistral's public sandbox image. |
| <a id="MistralSandboxSettings.supports_background_processes"></a>`supports_background_processes` | `bool \| None` | `None` | Whether the model can keep commands running in the background. Defaults to `True` when you leave out `image` and to `False` when you pass it. |
| <a id="MistralSandboxSettings.instance_type"></a>`instance_type` | `str \| None` | `None` | The instance size, such as `"small"`, `"medium"`, `"large"` or `"2xlarge"`. Defaults to `"medium"`. |
| <a id="MistralSandboxSettings.region"></a>`region` | `str \| None` | `None` | The region the sandbox runs in. Defaults to `"nl-north-1"`, the only Mistral Cloud region that can block traffic, and to `"default"` on a self-hosted install. |
| <a id="MistralSandboxSettings.name_prefix"></a>`name_prefix` | `str \| None` | `None` | The start of the sandbox's name. Defaults to `"unknown"`. |
| <a id="MistralSandboxSettings.ttl_seconds"></a>`ttl_seconds` | `int \| None` | `None` | How long after its creation Mistral Cloud deletes the sandbox, whatever happens. When neither this option nor `AGENTS_SDK_MISTRAL_SANDBOX_TTL_SECONDS` is set, a durable session's sandbox lives as long as the session can: until the session's lifetime limit, counted from its first run, plus `AGENTS_SDK_LIMIT_GRACE_SECONDS`. An in-process run's sandbox gets 24 hours. |
| <a id="MistralSandboxSettings.idle_timeout_seconds"></a>`idle_timeout_seconds` | `int \| None` | `None` | The seconds idle before the sandbox sleeps. Defaults to `0`, which never sleeps. |
| <a id="MistralSandboxSettings.default_exec_timeout_seconds"></a>`default_exec_timeout_seconds` | `int \| None` | `None` | The time limit of a command that does not set its own. Defaults to `30`, while [`LocalDockerSandbox`](/studio/agents/reference/sandboxes#localdockersandbox) and [`DangerousLocalSandbox`](/studio/agents/reference/sandboxes#dangerouslocalsandbox) wait `600`: raise it when a command such as a test run or a `git clone` takes longer. |
| <a id="MistralSandboxSettings.privileged"></a>`privileged` | `bool \| None` | `None` | Whether the container runs privileged. Defaults to `False`. |
| <a id="MistralSandboxSettings.docker_daemon_enabled"></a>`docker_daemon_enabled` | `bool \| None` | `None` | Whether to start a Docker daemon in the sandbox, which also makes it privileged. Defaults to `False`. |
| <a id="MistralSandboxSettings.docker_daemon_network_mode"></a>`docker_daemon_network_mode` | `str \| None` | `None` | The network mode passed to that Docker daemon. Defaults to `"auto"`. |
| <a id="MistralSandboxSettings.enable_light_sleep"></a>`enable_light_sleep` | `bool \| None` | `None` | Whether the sandbox uses light sleep, which wakes faster than deep sleep. Defaults to `True`. |
| <a id="MistralSandboxSettings.setup_script"></a>`setup_script` | `str \| None` | `None` | A shell command run once after the sandbox starts. |
| <a id="MistralSandboxSettings.setup_script_timeout_seconds"></a>`setup_script_timeout_seconds` | `int \| None` | `None` | The time limit of `setup_script`. Defaults to `300`. |
| <a id="MistralSandboxSettings.readiness_max_retries"></a>`readiness_max_retries` | `int \| None` | `None` | How many times the SDK probes the started sandbox before it gives up. Defaults to `10`. |
| <a id="MistralSandboxSettings.readiness_interval_seconds"></a>`readiness_interval_seconds` | `float \| None` | `None` | The seconds between two readiness probes. Defaults to `2.0`. |
| <a id="MistralSandboxSettings.readiness_probe_timeout_seconds"></a>`readiness_probe_timeout_seconds` | `int \| None` | `None` | The time limit of one readiness probe. Defaults to `5`. |
| <a id="MistralSandboxSettings.wait_ready_timeout_seconds"></a>`wait_ready_timeout_seconds` | `int \| None` | `None` | How long the SDK waits for the sandbox to be ready. Defaults to `300`. |
| <a id="MistralSandboxSettings.enable_mesh"></a>`enable_mesh` | `bool \| None` | `None` | Whether the Mistral Cloud service mesh is on for the sandbox. Defaults to `False`. |
| <a id="MistralSandboxSettings.network"></a>`network` | `Network \| None` | `None` | [`Network.none()`](/studio/agents/reference/sandboxes#network-none), the default, or [`Network.all()`](/studio/agents/reference/sandboxes#network-all). |
| <a id="MistralSandboxSettings.egress"></a>`egress` | `EgressPolicy \| None` | `None` | [`EgressPolicy.custom(allow_cidrs=...)`](/studio/agents/reference/sandboxes#egresspolicy-custom), the IP addresses to open on top of [`Network.none()`](/studio/agents/reference/sandboxes#network-none). |
| <a id="MistralSandboxSettings.header_bindings"></a>`header_bindings` | `tuple[SandboxHeaderBindingSettings, ...]` | `()` | The bindings the sandbox runs with: the agent's own, or the Session's, which replace them. |
| <a id="MistralSandboxSettings.pre_provisioned_sandbox_id"></a>`pre_provisioned_sandbox_id` | `str \| None` | `None` | The ID of a running Mistral Cloud sandbox to use instead of creating one. |
| <a id="MistralSandboxSettings.access"></a>`access` | `Literal['none', 'files', 'full'] \| None` | `None` | The sandbox tools the model gets: "files" gives the file tools, "full" adds bash, and "none" gives neither. Left out, every level the sandbox supports. |

| Attribute | Type | Description |
| --- | --- | --- |
| `kind` | `Literal['mistral']` | Always `"mistral"`. |

#### `UnknownSandboxSettings`

```python
class UnknownSandboxSettings(*, kind: str)
```

A sandbox of a kind that this release does not know, which a newer release wrote.

A reader keeps it with every key and writes it back unchanged; what runs the settings refuses it.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="UnknownSandboxSettings.kind"></a>`kind` | `str` | required | The kind that this release does not know. |

#### `SandboxSettingsPatch`

```python
class SandboxSettingsPatch(
    *,
    kind: Literal['none', 'bashkit', 'mistral'] | None = None,
    supports_background_processes: bool | None = None,
    instance_type: str | None = None,
    region: str | None = None,
    name_prefix: str | None = None,
    ttl_seconds: int | None = None,
    idle_timeout_seconds: int | None = None,
    default_exec_timeout_seconds: int | None = None,
    enable_light_sleep: bool | None = None,
    setup_script_timeout_seconds: int | None = None,
    readiness_max_retries: int | None = None,
    readiness_interval_seconds: float | None = None,
    readiness_probe_timeout_seconds: int | None = None,
    wait_ready_timeout_seconds: int | None = None,
    block_private_ips: bool | None = None,
    header_bindings: tuple[SessionHeaderBindingSettings, ...] | None = None,
    instance_id: str | None = None,
    image: str | None = None,
    privileged: bool | None = None,
    docker_daemon_enabled: bool | None = None,
    docker_daemon_network_mode: str | None = None,
    setup_script: str | None = None,
    enable_mesh: bool | None = None,
    network: Network | None = None,
    egress: EgressPolicy | None = None,
    pre_provisioned_sandbox_id: str | None = None,
    access: Literal['none', 'files', 'full'] | None = None,
)
```

Changes to the agent's sandbox. Without `kind`, the fields apply to the agent's own kind.

Inherits `kind`, `supports_background_processes`, `instance_type`, `region`, `name_prefix`, `ttl_seconds`, `idle_timeout_seconds`, `default_exec_timeout_seconds`, `enable_light_sleep`, `setup_script_timeout_seconds`, `readiness_max_retries`, `readiness_interval_seconds`, `readiness_probe_timeout_seconds`, `wait_ready_timeout_seconds`, `block_private_ips` and `header_bindings` from [`SessionSandboxSettingsPatch`](/studio/agents/reference/agent#sessionsandboxsettingspatch).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="SandboxSettingsPatch.instance_id"></a>`instance_id` | `str \| None` | `None` | A name for the sandbox's folders, together with each session's ID. |
| <a id="SandboxSettingsPatch.image"></a>`image` | `str \| None` | `None` | The container image to run. |
| <a id="SandboxSettingsPatch.privileged"></a>`privileged` | `bool \| None` | `None` | Whether the container runs privileged. |
| <a id="SandboxSettingsPatch.docker_daemon_enabled"></a>`docker_daemon_enabled` | `bool \| None` | `None` | Whether to start a Docker daemon in the sandbox, which also makes it privileged. |
| <a id="SandboxSettingsPatch.docker_daemon_network_mode"></a>`docker_daemon_network_mode` | `str \| None` | `None` | The network mode passed to that Docker daemon. |
| <a id="SandboxSettingsPatch.setup_script"></a>`setup_script` | `str \| None` | `None` | A shell command run once after the sandbox starts, at most 16,000 characters. |
| <a id="SandboxSettingsPatch.enable_mesh"></a>`enable_mesh` | `bool \| None` | `None` | Whether the Mistral Cloud service mesh is on for the sandbox. |
| <a id="SandboxSettingsPatch.network"></a>`network` | `Network \| None` | `None` | [`Network.none()`](/studio/agents/reference/sandboxes#network-none), the default, or [`Network.all()`](/studio/agents/reference/sandboxes#network-all). |
| <a id="SandboxSettingsPatch.egress"></a>`egress` | `EgressPolicy \| None` | `None` | [`EgressPolicy.custom(allow_cidrs=...)`](/studio/agents/reference/sandboxes#egresspolicy-custom), the IP addresses to open on top of [`Network.none()`](/studio/agents/reference/sandboxes#network-none). |
| <a id="SandboxSettingsPatch.pre_provisioned_sandbox_id"></a>`pre_provisioned_sandbox_id` | `str \| None` | `None` | The ID of a running Mistral Cloud sandbox to use instead of creating one. |
| <a id="SandboxSettingsPatch.access"></a>`access` | `Literal['none', 'files', 'full'] \| None` | `None` | The sandbox tools the model gets: "files" gives the file tools, "full" adds bash, and "none" gives neither. Left out, every level the sandbox supports. |

### Sandbox bindings

#### `SandboxHeaderBindingSettings`

```python
type SandboxHeaderBindingSettings = (
    SessionGitProviderIntegration
    | SessionMistralApiBinding
    | SessionWorkspaceHeaderBindings
    | HeaderBindingSettings
    | UnknownHeaderBindingSettings
)
```

One binding of a Mistral sandbox. Git access is a `git_provider` entry, whether the agent's
[`GitHubBinding`](/studio/agents/reference/sandboxes#githubbinding) or the Session's `agent.environment` gives it. A `header_binding` comes only from the agent's
code.

#### `SessionHeaderBindingSettings`

```python
type SessionHeaderBindingSettings = (
    SessionGitProviderIntegration
    | SessionMistralApiBinding
    | SessionWorkspaceHeaderBindings
    | UnknownHeaderBindingSettings
)
```

One binding that a Session or a patch gives a Mistral sandbox. None of them binds a secret of the agent.

#### `HeaderBindingSettings`

```python
class HeaderBindingSettings(
    *,
    host: str,
    header: str,
    secret_ref: str,
    path_prefix: str = '/',
    prefix: str = '',
    suffix: str = '',
)
```

[`agents.HeaderBinding`](/studio/agents/reference/sandboxes#headerbinding) with its secret's reference: Sandbox Proxy adds a workspace secret as a header of
the HTTPS requests that a Mistral sandbox sends to one host.

Only the agent's code binds a secret, with [`Agent(secrets=...)`](/studio/agents/reference/agent#agent): a Session or a patch cannot give this
binding. The settings hold the secret's reference, never its value.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="HeaderBindingSettings.host"></a>`host` | `str` | required | The host whose requests get the header. |
| <a id="HeaderBindingSettings.header"></a>`header` | `str` | required | The name of the header, such as `"Authorization"`. |
| <a id="HeaderBindingSettings.secret_ref"></a>`secret_ref` | `str` | required | The secret's reference, `"secret:workspace:NAME"`, as [`agents.MistralSecret.workspace(NAME)`](/studio/agents/reference/agent#mistralsecret-workspace) gives it. `NAME` is lowercase letters, digits, underscores and hyphens. |
| <a id="HeaderBindingSettings.path_prefix"></a>`path_prefix` | `str` | `'/'` | Only requests whose path starts with it get the header. |
| <a id="HeaderBindingSettings.prefix"></a>`prefix` | `str` | `''` | The text before the secret's value, such as `"Bearer "`. |
| <a id="HeaderBindingSettings.suffix"></a>`suffix` | `str` | `''` | The text after the secret's value. |

| Attribute | Type | Description |
| --- | --- | --- |
| `kind` | `Literal['header_binding']` | Always `"header_binding"`. |

#### `SessionGitProviderIntegration`

```python
class SessionGitProviderIntegration(
    *,
    provider: str,
    connector_name: str | None = None,
    host: str,
    resources: tuple[SessionGitResource, ...] | Literal['all'],
    ttl_seconds: int | None = None,
)
```

Access to repositories on one Git provider, for the Session's user.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="SessionGitProviderIntegration.provider"></a>`provider` | `str` | required | The provider, such as `"github"` or `"gitlab"`. |
| <a id="SessionGitProviderIntegration.connector_name"></a>`connector_name` | `str \| None` | `None` | The connector that holds the user's credential, such as `"github_app"`. `None` for a provider that authenticates the Session's user itself; Sandbox Proxy refuses it for the others. |
| <a id="SessionGitProviderIntegration.host"></a>`host` | `str` | required | The provider's host, with its port if it has one, such as `"github.com"`. Read in lower case, without the default `:443`. |
| <a id="SessionGitProviderIntegration.resources"></a>`resources` | `tuple[SessionGitResource, ...] \| Literal['all']` | required | The repositories the sandbox reaches, or `"all"`: every repository the connection reaches. Required, so a Session never reaches every repository unless its creator says so. |
| <a id="SessionGitProviderIntegration.ttl_seconds"></a>`ttl_seconds` | `int \| None` | `None` | How long one token lives, more than 300 seconds; it is renewed before it expires. `None` takes 3600. |

| Attribute | Type | Description |
| --- | --- | --- |
| `kind` | `Literal['git_provider']` | Always `"git_provider"`. |

#### `SessionGitResource`

```python
class SessionGitResource(*, path: str, resource_id: str | None = None, branch: str | None = None)
```

One repository or project on a Git provider.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="SessionGitResource.path"></a>`path` | `str` | required | Its path on the provider, such as `"acme/api"`. |
| <a id="SessionGitResource.resource_id"></a>`resource_id` | `str \| None` | `None` | The provider's ID for it. GitLab needs the project ID; GitHub takes none. |
| <a id="SessionGitResource.branch"></a>`branch` | `str \| None` | `None` | The branch the agent's code should start on, such as `"main"`; `None` names none. Neither the SDK nor Sandbox Proxy acts on it: the access covers the whole repository, and the agent's tools and hooks read it. |

#### `SessionMistralApiBinding`

```python
class SessionMistralApiBinding(*, ttl_seconds: int = 3600)
```

[`agents.MistralApiBinding`](/studio/agents/reference/sandboxes#mistralapibinding): Mistral API access as the Session's user.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="SessionMistralApiBinding.ttl_seconds"></a>`ttl_seconds` | `int` | `3600` | How long one credential lives, more than 300 seconds; it is renewed before it expires. |

| Attribute | Type | Description |
| --- | --- | --- |
| `kind` | `Literal['mistral_api']` | Always `"mistral_api"`. |
| `run_as` | `Literal['auto']` | `"auto"`, the only value: the Session's user. |

#### `SessionWorkspaceHeaderBindings`

```python
class SessionWorkspaceHeaderBindings()
```

[`agents.WorkspaceHeaderBindings`](/studio/agents/reference/sandboxes#workspaceheaderbindings): the secret-injection rules a workspace admin stored in Sandbox Proxy.

| Attribute | Type | Description |
| --- | --- | --- |
| `kind` | `Literal['workspace_header_bindings']` | Always `"workspace_header_bindings"`. |

#### `UnknownHeaderBindingSettings`

```python
class UnknownHeaderBindingSettings(*, kind: str)
```

A binding of a Mistral sandbox of a kind that this release does not know, which a newer release wrote.

A reader keeps it with every key and writes it back unchanged; what runs the settings refuses it.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="UnknownHeaderBindingSettings.kind"></a>`kind` | `str` | required | The kind that this release does not know. |

### Connectors and MCP servers

#### `ConnectorSettings`

```python
class ConnectorSettings(
    *,
    connector_name: str,
    run_as: Literal['auto', 'deployment'] = 'auto',
    auto_auth: bool = True,
    credentials_name: str | None = None,
    allow_mcp_ui: bool = False,
)
```

[`agents.connector(name)`](/studio/agents/reference/connectors-and-mcp#agents-connector): one connector that the workspace set up in Studio.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="ConnectorSettings.connector_name"></a>`connector_name` | `str` | required | The name of the connector, as the workspace set it up in Studio. |
| <a id="ConnectorSettings.run_as"></a>`run_as` | `Literal['auto', 'deployment']` | `'auto'` | Whose credentials the connector uses: "auto" for the Session's user, "deployment" for the deployment's. |
| <a id="ConnectorSettings.auto_auth"></a>`auto_auth` | `bool` | `True` | Whether the Session asks its user to sign in when the connector needs it. |
| <a id="ConnectorSettings.credentials_name"></a>`credentials_name` | `str \| None` | `None` | The name of the stored credentials to use, when the user has more than one. |
| <a id="ConnectorSettings.allow_mcp_ui"></a>`allow_mcp_ui` | `bool` | `False` | Whether the connector's tools may show MCP UI to the user. |

| Attribute | Type | Description |
| --- | --- | --- |
| `kind` | `Literal['connector']` | Always `"connector"`, which an entry may leave out. |

#### `AllConnectorsSettings`

```python
class AllConnectorsSettings(
    *,
    exclude: tuple[str, ...] = (),
    max_connectors: int | None = None,
    auto_auth: bool = True,
    allow_mcp_ui: bool = False,
)
```

[`agents.all_connectors()`](/studio/agents/reference/connectors-and-mcp#agents-all_connectors): every connector that the Session's user connected, as of the Session's start.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="AllConnectorsSettings.exclude"></a>`exclude` | `tuple[str, ...]` | `()` | Connector names to drop from the set. |
| <a id="AllConnectorsSettings.max_connectors"></a>`max_connectors` | `int \| None` | `None` | The most discovered connectors the agent mounts, the first by name. `None` sets no cap. |
| <a id="AllConnectorsSettings.auto_auth"></a>`auto_auth` | `bool` | `True` | Whether the agent may ask the user to connect a connector it found unconnected. |
| <a id="AllConnectorsSettings.allow_mcp_ui"></a>`allow_mcp_ui` | `bool` | `False` | Whether MCP app resources are shown for every discovered connector. |

| Attribute | Type | Description |
| --- | --- | --- |
| `kind` | `Literal['all_connectors']` | Always `"all_connectors"`. |

#### `UnknownConnectorSettings`

```python
class UnknownConnectorSettings(*, kind: str)
```

A connector entry of a kind that this release does not know, which a newer release wrote.

A reader keeps it with every key and writes it back unchanged; what runs the settings refuses it.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="UnknownConnectorSettings.kind"></a>`kind` | `str` | required | The kind that this release does not know. |

#### `RemoteMCPSettings`

```python
class RemoteMCPSettings(
    *,
    url: str,
    auth_header_env_vars: dict[str, str] = {},
    model_access: ToolModelAccess = 'programmatic',
    disabled_tools: tuple[str, ...] = (),
    startup_timeout_seconds: float = 30.0,
    tool_timeout_seconds: float = 300.0,
    namespace: str | None = None,
    id: str | None = None,
    name: str | None = None,
)
```

[`agents.RemoteMCP`](/studio/agents/reference/connectors-and-mcp#remotemcp): an MCP server that is not a Studio connector.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="RemoteMCPSettings.url"></a>`url` | `str` | required | The server's `http://` or `https://` endpoint. |
| <a id="RemoteMCPSettings.auth_header_env_vars"></a>`auth_header_env_vars` | `dict[str, str]` | `{}` | Header name to the name of the environment variable that holds the header's full value, read where the agent runs. |
| <a id="RemoteMCPSettings.model_access"></a>`model_access` | `ToolModelAccess` | `'programmatic'` | How the model reaches the server's tools: `"direct"`, `"programmatic"` or `"both"`. |
| <a id="RemoteMCPSettings.disabled_tools"></a>`disabled_tools` | `tuple[str, ...]` | `()` | The server's own names of tools to leave out. |
| <a id="RemoteMCPSettings.startup_timeout_seconds"></a>`startup_timeout_seconds` | `float` | `30.0` | How long listing the server's tools may take. Defaults to 30. |
| <a id="RemoteMCPSettings.tool_timeout_seconds"></a>`tool_timeout_seconds` | `float` | `300.0` | How long one tool call may take. Defaults to 300. |
| <a id="RemoteMCPSettings.namespace"></a>`namespace` | `str \| None` | `None` | The namespace of the server's tools. Defaults to its key in `mcps`. |
| <a id="RemoteMCPSettings.id"></a>`id` | `str \| None` | `None` | The server's ID, which [`Notice.source`](/studio/agents/reference/events-and-entries#notice) and [`ContextMessage.source`](/studio/agents/reference/events-and-entries#contextmessage) give for it. Defaults to its key in `mcps`. |
| <a id="RemoteMCPSettings.name"></a>`name` | `str \| None` | `None` | The server's name in the messages the model gets about it, such as when its tools cannot be used. Defaults to its key in `mcps`. |

### Skills

#### `LocalSkillBundleSettings`

```python
class LocalSkillBundleSettings(*, directory: str)
```

[`agents.LocalSkillBundle.from_directory(path)`](/studio/agents/reference/agent#localskillbundle-from_directory): a skill folder that ships with the agent's code.

The settings name the folder and never hold its files: a deployed agent reads them from its own copy of the code.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="LocalSkillBundleSettings.directory"></a>`directory` | `str` | required | The skill's folder, such as `"skills/release-checklist"`: a folder of the `skills/` folder that holds the agent's local skills. The folder name starts with a letter or a digit and holds only letters, digits, `_`, `.` and `-`. |

| Attribute | Type | Description |
| --- | --- | --- |
| `kind` | `Literal['local_skill_bundle']` | Always `"local_skill_bundle"`. |

#### `RegistrySkillSettings`

```python
class RegistrySkillSettings(*, id: UUID, version: int | None = None)
```

[`agents.RegistrySkill`](/studio/agents/reference/agent#registryskill): one skill of the workspace's AI Registry.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="RegistrySkillSettings.id"></a>`id` | `UUID` | required | The skill's ID in the AI Registry. |
| <a id="RegistrySkillSettings.version"></a>`version` | `int \| None` | `None` | The exact version to use. A skill available to the agent as sandbox files needs it, so every session gets the same files, wherever the agent runs. |

| Attribute | Type | Description |
| --- | --- | --- |
| `kind` | `Literal['registry_skill']` | Always `"registry_skill"`. |

#### `AllRegistrySkillsSettings`

```python
class AllRegistrySkillsSettings()
```

[`agents.all_registry_skills()`](/studio/agents/reference/agent#agents-all_registry_skills): every skill of the AI Registry that the Session's user can use.

| Attribute | Type | Description |
| --- | --- | --- |
| `kind` | `Literal['all_registry_skills']` | Always `"all_registry_skills"`. |

#### `UnknownSkillSettings`

```python
class UnknownSkillSettings(*, kind: str)
```

A skill of a kind that this release does not know, which a newer release wrote.

A reader keeps it with every key and writes it back unchanged; what runs the settings refuses it.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="UnknownSkillSettings.kind"></a>`kind` | `str` | required | The kind that this release does not know. |
