# Network access

Source: /studio/agents/learn/environment/network

> Choose the outbound connections a sandbox may open, and the credentials it adds to them without the sandbox seeing their values.

A sandbox opens no outbound connection unless you allow it: `network` defaults to
[`agents.Network.none()`](/studio/agents/reference/sandboxes#network-none). Every executable sandbox but `DangerousLocalSandbox` takes the same two
options for what leaves it.
`NoSandbox` takes neither: it opens no connection.

- **`network`** sets the outbound connections the sandbox can open.
- **`header_bindings`** lists the credentials the sandbox adds to those connections, such as a token for
  your private GitHub repositories. See [Header binding](#header-binding).

### Allow connections

Build `network` with one of three [`Network`](/studio/agents/reference/sandboxes#network) methods:

```python
agents.Network.none()                                                   # no outbound connection
agents.Network.all()                                                    # every outbound connection
agents.Network.allow(hosts=("api.github.com", "pypi.org"))              # only HTTPS to these hosts
```

Pass the policy as the sandbox's `network=`. Every `MistralSandbox` on this page needs the `cloud_user`
role ([Requirements](/studio/agents/learn/environment/mistral-sandbox#requirements)) and the `cloud` extra.

```python
agents.Agent(
    model="mistral-large-4",
    environment=agents.MistralSandbox(network=agents.Network.all()),
)
```

Of the built-in sandboxes, only `BashkitSandbox` takes `Network.allow()`: see
[Bashkit network](#bashkit-network).

Only `bash` opens connections, with commands such as `curl`. With
[`access`](/studio/agents/learn/environment#sandbox-access) `"files"` or `"none"`, the model has no `bash`, so `network`
limits only your sandbox hooks and setup scripts.

Each sandbox type enforces only some policies. A sandbox refuses a policy it cannot enforce when you
build it, so it never runs with weaker limits than you wrote:

| Sandbox | `network` | Credentials |
| --- | --- | --- |
| [`NoSandbox`](/studio/agents/reference/sandboxes#nosandbox) | takes no `network`; opens no connection | none |
| [`BashkitSandbox`](/studio/agents/reference/sandboxes#bashkitsandbox) | `none()`, `all()`, `allow()` | none |
| [`MistralSandbox`](/studio/agents/reference/sandboxes#mistralsandbox) | `none()`, `all()`; addresses with [`egress=`](#mistral-sandbox-network-policy) | [`GitHubBinding`](/studio/agents/reference/sandboxes#githubbinding), [`MistralApiBinding`](/studio/agents/reference/sandboxes#mistralapibinding), [`HeaderBinding`](/studio/agents/reference/sandboxes#headerbinding), [`WorkspaceHeaderBindings`](/studio/agents/reference/sandboxes#workspaceheaderbindings) |
| [`LocalDockerSandbox`](/studio/agents/reference/sandboxes#localdockersandbox) | `none()`, `all()` | none |
| [`DangerousLocalSandbox`](/studio/agents/reference/sandboxes#dangerouslocalsandbox) | always `all()` | none |

### Mistral sandbox network policy

`MistralSandbox` filters traffic by IP address, so it takes `Network.none()` (the default) or
`Network.all()`. `Network.allow(hosts=...)` raises an error.

To open only some IP addresses, pass
[`egress=agents.EgressPolicy.custom(allow_cidrs=...)`](/studio/agents/reference/sandboxes#egresspolicy-custom). It opens
the addresses you list on top of `Network.none()`, so you cannot combine it with `Network.all()`. A
`/0` range such as `0.0.0.0/0` raises: use `Network.all()` instead.

```python
agents.MistralSandbox()                               # no outbound access (default)

agents.MistralSandbox(network=agents.Network.all())   # unrestricted

agents.MistralSandbox(
    egress=agents.EgressPolicy.custom(
        allow_cidrs=(
            "203.0.113.10",       # single IPv4 address
            "10.0.0.0/8",         # IPv4 CIDR range
            "2001:db8::/32",      # IPv6 CIDR range
        ),
    ),
)
```

Each `allow_cidrs` entry is an IPv4 or IPv6 address, or a CIDR range. `custom` needs at least one
entry. Host names and URLs are not accepted; resolve them to addresses first.

### Bashkit network

To open only the hosts you list, pass `Network.allow()`:

```python
agents.BashkitSandbox(network=agents.Network.allow(hosts=("api.github.com",)))
```

Each `hosts` entry is a host name or an IP address, with an optional `:port`. Write `"pypi.org"`,
not `"https://pypi.org"`: a scheme, a path or a `*` wildcard raises an error. The sandbox reaches
these hosts over HTTPS only. It refuses a plain `http://` request to them.

Private and loopback addresses stay refused, even when a host in `Network.allow()` matches them. To
reach a service on your machine or your local network, for example while you test against a local
API, turn that off:

```python
agents.BashkitSandbox(
    network=agents.Network.allow(hosts=("localhost:8000",)),
    block_private_ips=False,
)
```

### Header binding

A header binding adds a credential to the requests that leave the sandbox. The sandbox never sees the
value.

```python
agents.Agent(
    model="mistral-large-4",
    environment=agents.MistralSandbox(
        network=agents.Network.all(),
        header_bindings=(agents.GitHubBinding(repos=("your-org/your-repo",)),),
    ),
)
```

The [`GitHubBinding`](/studio/agents/reference/sandboxes#githubbinding) token comes from the GitHub connector of the user who
starts the session, so the binding needs no secret. A binding must reach its hosts, or building the sandbox raises an error: on
`MistralSandbox`, pass `network=agents.Network.all()`. The
[header binding reference](/studio/agents/reference/sandboxes#network) lists the other kinds, and
the table in [Allow connections](#allow-connections) shows which sandbox supports each.

#### Send a workspace secret in a header

A [`HeaderBinding`](/studio/agents/reference/sandboxes#headerbinding) adds a secret from the Secrets Manager as a header on the
HTTPS requests to one host. Declare the secret in `secrets=` with
[`MistralSecret.workspace(NAME)`](/studio/agents/reference/agent#mistralsecret-workspace), and name it in the binding:

```python
agents.Agent(
    model="mistral-large-4",
    secrets={"VENDOR_API_KEY": agents.MistralSecret.workspace("vendor-api-key")},
    environment=agents.MistralSandbox(
        network=agents.Network.all(),
        header_bindings=(
            agents.HeaderBinding(host="api.vendor.com", header="X-Api-Key", secret_name="VENDOR_API_KEY"),
        ),
    ),
)
```

A `curl https://api.vendor.com/...` in the sandbox then carries the key, which the sandbox never
holds. For a bearer token, pass `header="Authorization", prefix="Bearer "`. Sandbox Proxy reads the secret on each matching request, so a new value applies to the next
one. For a deployed agent, Sandbox Proxy reads the secret as the user who starts the session, so `mistral agents deploy`
deploys the agent hardened ([Hardened deployments](/studio/agents/learn/where-it-runs/deploy#hardened-deployments)). In your
process, it reads the secret as the owner of `MISTRAL_API_KEY`. A sandbox takes `HeaderBinding`s or `WorkspaceHeaderBindings`,
not both.

Older Mistral installations don't support `HeaderBinding` on `MistralSandbox`: `mistral agents deploy` fails with
`This control plane does not support …`, or with `The Mistral API refused the sandbox's agents.HeaderBinding settings: …`.
Use `WorkspaceHeaderBindings` instead, or read the secret in a tool with `MistralSecret.workspace(NAME, worker_env=True)`.

Don't bind a secret to a host that sends request headers back in its response: the response shows the
value to the agent.

### Next

[Sessions](/studio/agents/learn/sessions): send an agent more than one message, short or long-running.
