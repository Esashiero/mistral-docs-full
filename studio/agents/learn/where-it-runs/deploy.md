# Mistral-managed: mistral agents deploy

Source: /studio/agents/learn/where-it-runs/deploy

> Deploy your agent with Studio and let Mistral host it, with mistral agents deploy, which builds your project from git.

`mistral agents deploy` deploys your agent with Studio, and Mistral hosts it: sessions survive restarts and
long waits, with nothing for you to keep running. Mistral builds your project from git, runs it, and
keeps it up.

You need:

- the [Mistral CLI](/studio/mistral-cli#install);
- an agent that [`mistral agents serve`](/studio/agents/learn/where-it-runs/serve) can load, with an explicit `name=`;
- a GitHub repository that holds the project, and the GitHub connector connected on your account in
  [Mistral Studio](https://console.mistral.ai/build/connectors): the platform clones the project
  through it. A private or internal repository must also be readable by the GitHub account you
  connected, and visible to the connector's GitHub App: the app is installed on the repository's
  owner, with the repository in its **Repository access** list. See
  [Reviewing and modifying installed GitHub Apps](https://docs.github.com/en/apps/using-github-apps/reviewing-and-modifying-installed-github-apps);
- a `MISTRAL_API_KEY` whose user has a workspace role with Workflows access, such as Developer or
  Workspace Contributor; a workspace administrator assigns it in the
  [admin console](https://admin.mistral.ai): **Organization** > **Workspaces** > your workspace >
  **Members**. An agent with a `MistralSandbox` also needs the `cloud_user` role: see [Mistral sandbox](/studio/agents/learn/environment/mistral-sandbox#requirements).

### Deploy the agent

`mistral agents deploy` builds the commit you pushed, not your working copy, and it builds your project's
**Dockerfile**. You do not have to write it: the first deploy offers to.

1. Commit and push the project.
2. Run `mistral agents deploy` in the project. In a uv project with no `Dockerfile`, it offers to write one at
   the project root, and a `.python-version` set to `3.12` if the project has none. Nothing is written
   until you agree, and the deploy then stops:

```txt
/home/ada/my_agent has no Dockerfile and no .python-version. Write Dockerfile and .python-version? [Y/n]: y
Wrote Dockerfile and .python-version in /home/ada/my_agent.
Commit and push them with pyproject.toml and uv.lock, then run `mistral agents deploy` again.
```

3. Commit and push the new files, then deploy again:

```bash
git add Dockerfile .python-version pyproject.toml uv.lock && git commit -m "Add the Dockerfile"
git push
mistral agents deploy
```

   The deploy first shows what it builds: the repository, the commit, the project's directory in the
   repository, the Dockerfile and the `mistralai-agents` release. It then waits until the agent is up,
   and says how long it took and where to try the agent:

```txt
                       Git configuration
┌───────────────────┬──────────────────────────────────────────┐
│ Repository        │ https://github.com/ada/my_agent          │
│ Revision          │ 7253dcd591793d4baaa9338970984320cd51d5c6 │
│ Working directory │ (root)                                   │
│ Dockerfile        │ Dockerfile                               │
│ Agents SDK        │ 1.2.0                                    │
└───────────────────┴──────────────────────────────────────────┘
Deploying hello-agent...
Created agent 01a1a2bc-d73c-706d-a14e-11ba3b7235da (deployment: 01a1a2bc-d6a6-763c-9fdf-cbba1250ed5a).
Agent hello-agent is live after 1m24s.
  Try the agent:
  • in Vibe Code Web:          https://chat.mistral.ai/managed-agents/hello-agent?source=agents_api&shareContext=<share-context>
  • programmatically, using the Session API: https://docs.mistral.ai/studio/agents/learn/sessions
```

4. Try the agent by its name:

```bash
mistral agents chat hello-agent
```

   What the chat shows, and its keys: [Try the agent](/studio/agents/learn/where-it-runs/agent-lifecycle#try-the-agent).

In your app, open sessions with `agents.Agent.load_from(agent_name="hello-agent")`, as for a served
agent. `--name` overrides the `name=` on your `Agent`, and is what the deployment is keyed on.

**The generated Dockerfile**

```dockerfile title="Dockerfile"
# Written by `agents deploy`. It is yours to edit: deploys build it as it is.
FROM ghcr.io/astral-sh/uv:0.11-debian-slim

# The agent checks the TLS certificates of Mistral's servers against the system CA certificates, which
# the base image does not ship.
RUN apt-get update \
 && apt-get install -y --no-install-recommends ca-certificates \
 && rm -rf /var/lib/apt/lists/*

# uv installs the Python version the project asks for, so the image needs none of its own. It goes
# outside /root so that the worker's user can run it.
ENV UV_COMPILE_BYTECODE=1 \
    UV_PYTHON_INSTALL_DIR=/opt/python \
    PATH="/app/.venv/bin:$PATH"

WORKDIR /app
COPY . .
RUN uv sync --frozen --no-dev \
 && useradd --create-home --shell /usr/sbin/nologin agent \
 && chown -R agent:agent /app

# The worker does not need root.
USER agent

CMD ["agents", "run-worker"]
```

The image runs the Python version in `.python-version`.

Without a terminal, for example in CI, the deploy writes nothing and stops. Pass `--yes` to write the
files without the question.

The deploy stops if the Dockerfile is not in the commit you pushed, because that commit is what the
platform builds. For the generated Dockerfile, `pyproject.toml`, `uv.lock` and `.python-version` must
be in it too.

#### When the agent fails to start

If the deployed agent fails to start, `mistral agents deploy` exits with the rollout error and prints its
last output, such as a traceback or a missing dependency:

```txt
Deploy failed. Rollout failed: Service is unhealthy.

Last output from the deployment:
  Traceback (most recent call last):
    ...
  ModuleNotFoundError: No module named 'my_tools'
```

To read the full logs, pass the agent's name to `mistral agents logs`. Add `--follow` to keep printing new
lines:

```bash
mistral agents logs hello-agent --follow
```

See [Agent lifecycle](/studio/agents/learn/where-it-runs/agent-lifecycle#read-the-logs).

#### When the control plane is older than the SDK

A self-hosted control plane can be older than the Agents SDK that you install. It drops the settings
that it does not know, and `mistral agents deploy` prints a warning that names them. A setting that only describes
an agent with code is safe to drop: the agent's code still applies it. A setting that the control plane
must apply, or that restricts the agent, is never dropped silently: if the control plane does not know it,
or does not know its value, the deploy stops before the platform builds anything. Examples are a permission
policy, the sandbox kind and access, network rules, connectors and secret bindings. For an agent without
code, the control plane runs the configuration it stores, so every setting must be supported.

Output:

```txt
Cannot deploy: This control plane does not support sandbox_config.access. Upgrade the control plane, or leave them out of the request. To let this control plane drop them for this run, pass --allow-unsupported-settings sandbox_config.access.
```

The message names each setting as your control plane knows it, which can differ from the
`agents.Agent` argument: here `sandbox_config.access` is `environment.access`. Pass the name that the
message gives to `--allow-unsupported-settings`.

Do one of these:

1. Upgrade the control plane.
2. Remove the setting from the agent.
3. Let the control plane drop the setting for this run only: pass the option that the message names.
   The control plane then does not store or apply the setting. Your agent's code still applies it
   where the code does, but the agent's page in your workspace does not show it.

`mistral agents serve` stops at startup with the same message, and takes the same option.

An agent can also need a feature that the control plane must support while a session runs. When the
control plane lacks one, `mistral agents deploy` and `mistral agents serve` stop before the agent registers. The
message names each missing feature and what in your agent needs it. Upgrade the control plane, or
remove that part of the agent.

[SDK and control plane compatibility](/studio/agents/reference/compatibility) lists the SDK versions each
platform supports.

#### When the platform has no managed deployments

A self-hosted Mistral platform can run without managed deployments. `mistral agents deploy` then stops with one
of these lines, which name the control plane:

```txt
Cannot deploy: managed deployments are not available on this install (https://api.example.com/v2/agents). Run the agent with `agents serve` instead.
```

Output:

```txt
Cannot deploy: the control plane at https://api.example.com/v2/agents could not reach a managed deployment backend (HTTP 502: Upstream service error). A self-hosted install without managed deployments always answers so: run the agent with `agents serve` there. Otherwise, retry later.
```

On such a platform, run the agent with [`mistral agents serve`](/studio/agents/learn/where-it-runs/serve), on infrastructure you host.

### Bring your own Dockerfile

The generated Dockerfile is yours: later deploys build it as it is, and never write it again. Edit it
to add system packages or build steps.

To build another file, pass its path, relative to the project:

```bash
mistral agents deploy --dockerfile deploy/worker.Dockerfile
```

If that file does not exist, the deploy stops before creating anything. The deploy only writes a
Dockerfile at the default path.

A project without `pyproject.toml` or `uv.lock` gets no generated file. Write your own Dockerfile, or
create the project with `uv init` and `uv lock`.

`COPY . .` takes everything in the build context, so add a `.dockerignore` beside the Dockerfile:

```txt title=".dockerignore"
.env
.venv/
.git/
__pycache__/
*.py[oc]
build/
dist/
```

The first line matters most. An image layer keeps whatever it copied, so a `.env` that lands in the
image is readable by anyone who can pull it.

With the generated Dockerfile, the deployed agent runs the `mistralai-agents` release that the
committed `uv.lock` installs. The deploy shows that release in the **Agents SDK** row of its table.
With your own Dockerfile, the deploy cannot know the release, and shows it as unknown.

#### The container command

The container must run only the worker, because `mistral agents deploy` already registered the agent.
`agents run-worker` does this:

```dockerfile
CMD ["agents", "run-worker"]
```

### Pass secrets to the deployed agent

To deploy an agent that declares [secrets](/studio/agents/learn/agent/secrets), first create each secret in
the deployment's workspace, at [console.mistral.ai → Secrets](https://console.mistral.ai/secrets).
`--secret-binding` points at an existing secret.

Then bind each `MistralSecret()` that does not name a secret:

```bash
mistral agents deploy . --name hello-agent \
  --secret-binding EXAMPLE_TOKEN=secret:workspace:example-token
```

`--secret-binding` takes a **reference**, `secret:workspace:<NAME>`, never the secret's value.
Mistral reads the secret inside the deployed agent's container when it starts, so the value is never
typed on the command line, sent with the deploy request, or stored with the deployment. The deploy
rejects a value passed instead of a reference.

`--secret-binding` also accepts a name that `Agent(secrets=...)` does not declare, such as a
variable that a library reads rather than your tools. The deployed agent gets it from the workspace
secret the same way, but nothing checks that the agent needs it. For example, the Sentry SDK reads
`SENTRY_DSN`:

```bash
mistral agents deploy . --name hello-agent \
  --secret-binding EXAMPLE_TOKEN=secret:workspace:example-token \
  --secret-binding SENTRY_DSN=secret:workspace:sentry-dsn
```

Each deploy replaces the bindings of the previous one. Pass the same `--secret-binding` options on
every deploy: a deploy without the binding of a `MistralSecret()` fails. Keep them in the script or CI
job that runs the deploy.

Each `--secret-binding` is also passed to the **image build** as a build arg. A Dockerfile reads it
with a matching `ARG`.

> **Warning:**
>
> **Build args are not a secure channel**
>
> A value passed to the build stays in the image's history and layers, and anyone who can pull the
> image can recover it. Read the variable at run time instead, where it is never written to a layer.
> Only bind a secret at build time if you are willing to rotate it.

### Hardened deployments

An agent that acts on behalf of the user who starts a session, for example through its
[connectors](/studio/agents/learn/agent/connectors), is deployed **hardened** by default: the deployment accepts
only a worker whose credential is authorized for it, so no other worker can take sessions that act
with a user's identity. Don't pass `--no-hardened` for such an agent: it cannot register,
and the deployment does not start. Hardening is fixed for the life of the deployment: to change it,
run `mistral agents shutdown <name>` and deploy again. See [`mistral agents deploy`](/studio/agents/reference/cli#agents-deploy).

Such a session also calls the model as that user, as its connectors do. A model whose `base_url`
points away from the Mistral API the agent is deployed with sends the key it would send without a
user: the one its `api_key_env_var` names (`MISTRAL_CLIENT_API_KEY` by default), then
`MISTRAL_API_KEY` if that one is unset and the endpoint is a Mistral API. The user's identity never
reaches another service.

### Session limits

A deployed session frees its `MistralSandbox` after 4 hours idle
(`AGENTS_SDK_SANDBOX_RELEASE_AFTER_IDLE_SECONDS`), and ends after 24 hours idle
(`AGENTS_SDK_IDLE_TIMEOUT_SECONDS`) or 24 hours after its first run (`AGENTS_SDK_LIFETIME_LIMIT_SECONDS`).
Change these limits with `ENV` in the Dockerfile, up to the caps in
[Session limits](/studio/agents/learn/where-it-runs/session-lifecycle#session-limits). This one ends a session after 1 hour idle
or 8 hours after its first run:

```dockerfile
ENV AGENTS_SDK_IDLE_TIMEOUT_SECONDS=3600
ENV AGENTS_SDK_LIFETIME_LIMIT_SECONDS=28800
```

### See your sessions and traces

A deployed agent's sessions are in
[Managed Agents › Agent sessions](https://console.mistral.ai/build/managed-agents/sessions) in
Mistral Studio. A deployed agent also sends telemetry about agent turns, model calls and tool calls
to Mistral Studio, as OpenTelemetry spans. It is **on by default**, with prompt and completion
content, and needs no extra package or setting. This holds for an agent you run with `mistral agents serve`
too.

Content passes through redaction before it leaves the agent's process, which masks secrets and
personal data. Redaction matches known patterns, so it can miss a secret or personal data in another
format. To change what is masked, pass `redaction=` to the Agent: see the
[Agent reference](/studio/agents/reference/agent#redaction).

To record spans without content, or no spans at all, set `ENV` in the Dockerfile. A managed deploy
does not read the caller's shell:

```dockerfile
# Record spans without prompt and completion content.
ENV AGENTS_SDK_STUDIO_TRACING_INCLUDE_CONTENT=0
# Turn Studio tracing off entirely.
ENV AGENTS_SDK_STUDIO_TRACING_ENABLED=0
```

An organization that disabled observability in Mistral Studio gets no traces, whatever the agent sets.

The deployed agent also reports usage to Mistral, without content: the tokens each model call used,
and the outcome of each turn and each context compaction. `ENV AGENTS_SDK_TELEMETRY_ENABLED=0` turns
these reports off.

### Next
