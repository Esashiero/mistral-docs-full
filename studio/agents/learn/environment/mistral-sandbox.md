# Mistral sandbox

Source: /studio/agents/learn/environment/mistral-sandbox

> Run each session in its own Linux container on Mistral Cloud, with the cloud_user role, and control its size and lifetime.

`MistralSandbox()` gives each session its own Linux container, run on Mistral Cloud. The
container has Python, a shell and a writable `/workspace`, and it is deleted when the session
closes. Use it for every deployed agent that needs a sandbox: it is the only built-in sandbox with
container isolation that runs in a Mistral-managed deployment.

```python
from mistralai import agents

agent = agents.Agent(
    model="mistral-large-4",
    name="data-agent",
    environment=agents.MistralSandbox(),
)
```

### Requirements

Install the `cloud` extra:

```bash
uv add 'mistralai-agents[cloud]'
```

Without it, `mistral agents info` and `mistral agents serve` stop and tell you to install it. In your process,
`agent.run()` and `agent.start_session()` raise `agents.AgentsError` with the same message before
the session starts. Only a session start needs the extra: a program that only builds or deploys the
agent runs without it.

The identity that creates the sandbox needs the **`cloud_user`** workspace role: the owner of
`MISTRAL_API_KEY` in your process and under `mistral agents serve`, and the deployment's service account
under `mistral agents deploy`. Ask an admin to give you the role in the [admin console](https://admin.mistral.ai)
(**Organization** > **Workspaces** > your workspace > **Members**), where it is shown as Mistral Cloud
User. `mistral agents deploy` gives it to that service account when you, the deployer, have it.

When your process has no `MISTRAL_API_KEY` or other credential for the sandbox, `agent.run()` and
`agent.start_session()` fail at once with `agents.AgentsError`. Its message names the variables to set.

### Size and lifetime

Every session that uses the sandbox runs one Mistral Cloud instance. Three options set its size and
how long it stays up:

```python
agents.MistralSandbox(
    instance_type="large",       # instance size; defaults to "medium"
    idle_timeout_seconds=300,    # sleep after 5 idle minutes; 0 (the default) never sleeps
    ttl_seconds=2 * 60 * 60,     # delete 2 hours after creation; by default, when a deployed session can no longer run
)
```

A session deletes its sandbox when it closes. If it never does, for example because the deployment
did not come back after a crash, Mistral Cloud deletes the sandbox at the end of its lifetime.

By default, the sandbox of an agent deployed with Studio (self-hosted or Mistral-managed) lives as long as its session can: until the
[session lifetime limit](/studio/agents/learn/where-it-runs/session-lifecycle#session-limits), counted from the
session's first run, plus the 5 minutes a session stopped at a limit gets to end. A sandbox created
later in the session ends at the same time. When you raise the lifetime limit, the sandbox follows.
In your process, the sandbox is deleted 24 hours after its creation by default.

`ttl_seconds`, or the `AGENTS_SDK_MISTRAL_SANDBOX_TTL_SECONDS` variable, sets a fixed lifetime instead,
counted from the sandbox's creation. Mistral Cloud deletes the sandbox then, even when its session
still runs, and the session loses the sandbox's files. If `ttl_seconds` is shorter than a session
can run, `mistral agents serve` and a deployed agent log a warning at start.

The [`MistralSandbox` reference](/studio/agents/reference/sandboxes#mistralsandbox) lists every
option.

### Regions

Only the default region, `nl-north-1`, can block traffic. In any other `region`, the sandbox runs
only with `network=agents.Network.all()`, and any other policy stops the session from starting. So
pick another region only for an agent that may reach every network:

```python
agents.MistralSandbox(region="fra", network=agents.Network.all())
```

On a self-hosted install, the install defines its regions, and the default region is `default`. No
region of a self-hosted install is known to block traffic yet, so the sandbox runs there only with
`network=agents.Network.all()`:

```python
agents.MistralSandbox(network=agents.Network.all())
```

### Next

[Local sandboxes](/studio/agents/learn/environment/local-sandboxes): run a sandbox on your machine for tests and CI.
