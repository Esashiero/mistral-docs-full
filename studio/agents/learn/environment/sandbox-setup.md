# Sandbox setup

Source: /studio/agents/learn/environment/sandbox-setup

> Install tools in the sandbox with an image or a setup script, and set a git identity.

A fresh sandbox holds only what its image ships. You add tools with a setup script or another
image, and a git identity with a [sandbox hook](/studio/agents/learn/environment/sandbox-hooks). The
examples use `MistralSandbox`; [Local sandboxes](/studio/agents/learn/environment/local-sandboxes) shows the same options on
`LocalDockerSandbox`.

`MistralSandbox` needs the `cloud_user` workspace role: see [Mistral sandbox](/studio/agents/learn/environment/mistral-sandbox#requirements).

### Image and setup

The default image is the SDK's default sandbox image, pinned by digest in each SDK release. It is
Debian with Python 3.12, `git`, `gh`, `curl`, `jq`, `ripgrep`, Node 24 with `pnpm`, `uv` and
`pre-commit`. Commands run as `appuser`, with no `sudo`, so a setup script cannot install system
packages with `apt-get`.

To bring your own tools, set `setup_script` to install them when the sandbox starts, or set
`image` to a different one:

```python
agents.MistralSandbox(
    setup_script="pip install --quiet pandas",
    setup_script_timeout_seconds=600,
    network=agents.Network.all(),  # pip needs outbound access
)

agents.MistralSandbox(image="ghcr.io/your-org/agent-sandbox:1.0")
```

The setup script runs once, before the agent's first command. If it exits non-zero, the sandbox is
deleted. In your process, the session fails with the script's exit code and the end of its output,
where a tool such as pip prints its reason. A deployed agent runs the script at its first sandbox
call and tries up to three new sandboxes: if the script still fails, only that call fails, with error
code `sandbox_provisioning_failed`, and the next sandbox call tries again. A session's error reaches
the Sessions API and webhooks, so do not hardcode a credential in `setup_script`: see
[Credentials](#credentials).

A custom image must be public, and it must provide a shell and `python3`. With a custom image,
background processes are off unless you set
[`supports_background_processes=True`](/studio/agents/reference/sandboxes#mistralsandbox).

### Credentials

To let the sandbox call an external service, use a [header binding](/studio/agents/learn/environment/network#header-binding):
the credential never enters the sandbox.

### Set a git identity

A fresh sandbox has no git identity, so `git commit` fails until something sets `user.name` and
`user.email`. Add an **`agents.pattern.sandbox_hook.GitIdentity`** sandbox hook to set them when
the sandbox is created:

```python
agent = agents.Agent(
    model="mistral-large-4",
    environment=agents.MistralSandbox(
        hooks=[agents.pattern.sandbox_hook.GitIdentity(name="Acme Bot", email="bot@acme.com")],
    ),
)
```

The sandbox must have `git`: the default `MistralSandbox` image does, and `BashkitSandbox` does not.
`DangerousLocalSandbox` refuses `GitIdentity`, because the hook would overwrite your own
`~/.gitconfig`.

### Next

[Sandbox hooks](/studio/agents/learn/environment/sandbox-hooks): seed the workspace when the sandbox is created, and save what the agent produced.
