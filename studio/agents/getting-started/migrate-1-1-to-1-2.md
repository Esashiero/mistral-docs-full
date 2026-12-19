# Migrate from SDK 1.1 to 1.2

Source: /studio/agents/getting-started/migrate-1-1-to-1-2

> Upgrade an agent from Agents SDK 1.1 to 1.2: dependencies, environment variables, code changes, errors, behaviour changes, and rolling out sessions.

This page lists the changes in Agents SDK 1.2 (`mistralai-agents` 1.2.x) that can break a 1.1 agent, with the change to make for each. No class, function or keyword argument of `mistralai.agents` is renamed.

> **Warning:**
>
> A session started on 1.1 cannot continue on 1.2, and a session started on 1.2 cannot continue on 1.1. Let open sessions finish, or end them, before you deploy or serve the agent on the other release. See [Roll out the upgrade](#roll-out-the-upgrade).

### Dependencies

Install Agents SDK 1.2.1 or later in the 1.2 series. Agents SDK 1.2 requires Workflows SDK 4 (`mistralai-workflows` and `mistralai-workflows-plugins-mistralai` 4.x) and `temporalio` 1.37 or later. Agents SDK 1.2.0 allows Workflows 4.0.0 and 4.0.1, which fail to import with `opentelemetry-sdk` 1.46 or later.

```bash
uv add "mistralai-agents[cloud]>=1.2.1,<1.3"
uv sync
```

`uv sync` removes packages that Agents SDK 1.2 no longer needs, such as `mistralai-vibe-sdk`. If you skip `uv sync`, imports from those packages can still work locally but fail on a clean install. Run `uv pip show mistralai-agents` and check the `Version:` line: expect 1.2.1 or later in the 1.2 series.

- The `koyeb` extra is now called `cloud`. The old name still works. Both need `koyeb-sdk` 1.6.0 or later, so raise a lower pin on `koyeb-sdk`.
- `mistralai-agents` no longer installs `mistralai-vibe-sdk`. Code that imports `mistralai.vibe.sdk` needs it as its own dependency, or moves to `mistralai.agents` (see below).
- Code that imports `mistralai.workflows` itself follows [Migrate from SDK v3 to v4](/studio/workflows/migrate-v3-to-v4).
- A project that must stay on Workflows 3, or on another package that caps Workflows below 4, stays on Agents SDK 1.1.

### Environment variables

The `AGENTS_SDK_KOYEB_SANDBOX_<SETTING>` variables are now `AGENTS_SDK_MISTRAL_SANDBOX_<SETTING>`. `AGENTS_SDK_KOYEB_SERVICE_POOL_SCOPE` is now `AGENTS_SDK_MISTRAL_SANDBOX_POOL_SCOPE`.

```bash
# 1.1
AGENTS_SDK_KOYEB_SANDBOX_REGION=nl-north-1

# 1.2
AGENTS_SDK_MISTRAL_SANDBOX_REGION=nl-north-1
```

An old name still sets the value, with a `FutureWarning` that names the new one. When both are set, the new name wins:

```txt
FutureWarning: The agents SDK still reads these deprecated environment variables:
- AGENTS_SDK_KOYEB_SANDBOX_REGION is deprecated: use AGENTS_SDK_MISTRAL_SANDBOX_REGION
```

A sandbox API token in `AGENTS_SDK_KOYEB_SANDBOX_API_TOKEN`, `KOYEB_API_TOKEN` or `KOYEB_API_KEY` keeps its name and still works, but now also gives a `FutureWarning`. Remove it, and give the `cloud_user` role to the Mistral identity that creates the sandbox. See [Requirements](/studio/agents/learn/environment/mistral-sandbox#requirements).

On a self-hosted install, `MistralSandbox` needs `AGENTS_SDK_MISTRAL_CLOUD_API_URL` in your process or on the self-hosted worker. A Mistral-managed deployment derives it from its API URL. The `mistral agents` commands call the agents API at `MISTRAL_API_URL` + `/v2/agents`. An explicit `AGENTS_SDK_DEPLOY_CONTROL_PLANE_URL` still wins.

### Code changes

**`TextContentBlock`.** On a clean install of Agents SDK 1.2, importing `TextContentBlock` from the Vibe SDK raises `ModuleNotFoundError`. Import it from `mistralai.agents` instead, which every 1.1 release already exports:

```python title="1.1"
from mistralai.vibe.sdk.execution_record.state import TextContentBlock

block = TextContentBlock(text="Hello")
```

```python title="1.2"
from mistralai.agents import TextContentBlock

block = TextContentBlock(text="Hello")
```

If you install the Vibe SDK yourself, `agent.run()` and the session's sends refuse its `TextContentBlock` before anything is sent:

```txt
agents.UnsupportedAgentFeatureError: Unsupported Agents SDK feature 'user_content': the Session cannot accept TextContentBlock content
```

**Vibe SDK `ToolResult`.** A tool that returns the Vibe SDK `ToolResult(value=..., annotations=...)` gets no special handling: its structured content is `{"value": ..., "annotations": ...}`, and its annotations no longer become result metadata. Return `agents.ToolResult`. The deprecated `agents.ClientToolDefinition` no longer has `to_callback()`.

**Model API key on another host.** A `MistralCompletionConfig` whose `base_url` is not a Mistral API no longer falls back to `MISTRAL_API_KEY`. Set `MISTRAL_CLIENT_API_KEY`, or name the variable with `api_key_env_var=`.

**Agents load by name.** `Agent.load_from(agent_id=...)` starts sessions on that exact version, so it fails after a redeploy. Load the agent by name to follow redeploys.

**Stricter definitions.** An agent that 1.1 accepted can now fail when it is defined or when its session starts, with an error that names the problem:

- `Agent(tools=...)` and `Subagent(tools=...)` raise `TypeError` for an entry that is not a tool, such as `"bash"`, and when `tools=` is a string or cannot be iterated.
- A tool whose name is not an identifier (letters, digits, `_` and `$`, not starting with a digit), such as `"get weather"`, raises `SdkError` when it is declared.
- A tool input that is not an object, or an `output_type=` that is not a Pydantic model, is refused.
- A Hook method marked `@typing.override` that overrides nothing, such as `pre_tool_cal`, raises `TypeError` in `Agent(hooks=...)`, `Agent(guardrails=...)` and `Subagent(hooks=...)`.

Fix what the error names.

**Connector sign-in tool.** The tool is now `builtin.auth.request_sign_in`, which the model sees as `request_sign_in`. It replaces `connectors.ask_enable_connector`: rename it in permission rules and hooks. Its `ApprovalRequest` has the tool kind `"builtin"`, and `AuthCallback.tool_call_id` is required. `builtin` is a reserved namespace for client tools. A sign-in still opens as an `agents.OpenSignIn`.

**Subagent `config_name`.** A subagent started under the name of an `agents.Subagent` configuration needs `config_name`. Without it, the start is refused and the model is told to pass `config_name`. A `ScriptedModel` test that scripts such a start must pass `config_name`.

**Messages and uploads.** An inline SVG image (`data:image/svg+xml`) in a user message or a context message raises `agents.UnsupportedAgentFeatureError`. An upload link must be written as `upload_file()` returns it: `upload://agents/<id>`, with a lowercase, hyphenated id. Another spelling is refused with a message that shows this form.

**Events.** `agents.TurnUpdated` is no longer published. A tool call can come as an `agents.EntryAdded` with `arguments` `None`; its `agents.EntryCompleted` carries the arguments.

**`agents.RemoteMCP` and connector results.** A result is the server's content blocks. A text answer such as `42` is `[{"type": "text", "text": "42"}]` in the history entry. A client that read a value from the history must parse the text, or the server must send `structuredContent`.

**Saved local sessions.** Reopening a folder that holds another session's files raises `agents.SessionNotFoundError`. A damaged `session.json` or `session.record.json` raises `agents.SdkError`, no longer a pydantic `ValidationError`. A session saved by 1.1 while a connector was not signed in cannot be reopened, and raises `agents.SdkError`.

**Experimental `send_message`.** `SessionClient.send_message(context_messages=...)` without a message starts a turn when none runs. To add context without starting one, use `SessionClient.steer_turn(turn_id, context_messages=...)`.

### Errors

- Too many of your sessions running a turn at once (429 `user_concurrent_limit`) raises [`RateLimitError`](/studio/agents/reference/errors#ratelimiterror) with `retry_after` `None`, not `SessionBusyError`, and it is not retried. Catch both.
- A failed session of a deployed agent reports the error code `session_failed`, not `remote_session_failed`.
- A reused `idempotency_key=` returns the first call's result instead of raising [`SessionIdempotencyConflictError`](/studio/agents/reference/errors#sessionidempotencyconflicterror). Use a new key for each request, or pass none.
- An unexpected error fails only its turn, with the code `internal_error`, and the session stays open for the next message. In 1.1 it ended the session.
- An approval without a kind raises `agents.UnsupportedAgentFeatureError`. Only an agent deployed with an older SDK sends one: deploy the agent again with 1.2.
- `Completed.stop_reason` can be an `agents.UnknownValue`, for a stop reason added after your SDK version. Compare an unknown one with `str(completed.stop_reason)`.
- A missing sandbox requirement raises `agents.AgentsError` at once: a `MistralSandbox` without the `cloud` extra or without a credential, or a `LocalDockerSandbox` without the `docker` package. In your process, a failed `agents.pattern.sandbox_hook.GitIdentity` raises `agents.experimental.SandboxPreparationFailedError`.

### Behaviour changes

- **Session limits.** A session of an agent deployed with Studio (self-hosted or Mistral-managed) no longer ends after 4 hours idle. By default it ends after 24 hours idle, or 24 hours after its first run. On a Mistral-managed deployment, the idle limit can now be raised to a week, where 1.1 allowed 24 hours. Its `MistralSandbox` is still freed after 4 hours idle, once no turn and no subagent uses it: a turn waiting for approval keeps its sandbox. After the release, the next sandbox command runs in a new, empty sandbox. See [Session limits](/studio/agents/learn/where-it-runs/session-lifecycle#session-limits).
- **Sandbox lifetime.** On an agent deployed with Studio (self-hosted or Mistral-managed), a `MistralSandbox` lives as long as its session when you leave out `ttl_seconds`. It was deleted 24 hours after its creation, as it still is in your process.
- **Sandbox creation.** An agent deployed with Studio (self-hosted or Mistral-managed) creates its `MistralSandbox` at the first sandbox call, such as its first `bash` command. A hook's first sandbox command creates it too, and the hook then runs again from its start, so keep what a hook does before that safe to run twice. A `MistralSandbox` with `pre_provisioned_sandbox_id`, an agent with `SandboxWorkspaceSkills`, and `agent.run()` in your process still get their sandbox when the session starts, as every other kind of sandbox does.
- **Sandbox commands.** A `MistralSandbox` command stops at its time limit with exit code 124, also while it keeps printing. Managed files live under `/tmp/agent-files` in a `MistralSandbox` and a `LocalDockerSandbox`; they were under `/tmp/vibe-harness-files`. Sandbox Proxy tokens are masked as `********` in a command's output and in files read from the sandbox.
- **Program time budget.** A tool call that a program makes fails with `tool_timeout` once it has run for the program's whole time budget, and the program stops.
- **System prompt.** The system prompt no longer has the harness's generic intro or its "Autonomy and initiative" section, which told the model to act without asking for confirmation. Put the behaviour you want in `instructions`.
- **`RemoteMCP` credentials.** A `RemoteMCP` server whose `auth_header_env_vars` variable is unset no longer stops a local session at start. The session starts without that server, with an `agents.Notice` whose reason is `credential_unavailable`. Set `AGENTS_SDK_STRICT_SOURCES=1` to raise at start.
- **Turn results.** A last reply with no text and no tool call completes the turn: its `text` is `None` and its `output` is `""`. `output_type=` on `agent.run()` or `session.run()` applies to that turn only; a model that cannot answer in the format fails the turn with `completion_output_type_unsupported`. `StructuredOutputHook` applies `on_limit` at once to an invalid answer cut off at the output token limit.
- **In your process,** a failed turn reads `Failed`, and `session.iter_events()` ends with `SessionUpdated(status="terminated")` when the session ends.
- **Subagents.** A parent agent's model reads a subagent's reply as text. A subagent that inherits its skills refuses a `SandboxWorkspaceSkills` skill without a `root` outside the sandbox workspace and the folders directly below it.
- **On-behalf-of sessions.** An on-behalf-of session sends its completions as the user who opened it when you deploy with Studio.
- **Logging.** Importing the SDK no longer configures logging for the whole process: configure your own logging. `agents run-worker` prints INFO lines, and `mistral agents serve` does when `LOG_LEVEL` or `LOG_FORMAT` is set. Your workspace then receives these lines too: set `MISTRAL_WORKFLOWS_OTEL_LOGS_EXPORT=false` to keep them on your machine.
- **Shutdown.** `mistral agents serve` stops on SIGTERM as on Ctrl+C: running model calls and tool calls get up to 25 seconds to finish by default. Set `GRACEFUL_SHUTDOWN_TIMEOUT_SECONDS` to change it.

### Roll out the upgrade

1. Let open sessions finish, or end them.
2. Deploy or serve the agent on 1.2. See [Update a deployed agent](/studio/agents/learn/where-it-runs/agent-lifecycle#update-a-deployed-agent).
3. Upgrade your app's client to 1.2 too. A 1.2 client cannot answer the approvals of an agent still deployed with 1.1, so redeploy every agent your app talks to.

`agents serve` runs open sessions on the new code after the switch, and so does a Mistral-managed deployment after a redeploy. To avoid waiting for open sessions, deploy 1.2 under another name with `agents deploy --name`, and shut the old agent down once its sessions have ended.

1.1 cannot restore a session started on 1.2. To roll back to 1.1:

1. Let sessions started on 1.2 finish, or end them.
2. If `pyproject.toml` lists `mistralai-workflows` or `mistralai-workflows-plugins-mistralai` as a direct dependency, run `uv remove` with the name of each one it lists.
3. Pin the 1.1 SDK:

```bash
uv add "mistralai-agents[koyeb]>=1.1.3,<1.2"
```

4. Remove `cloud` from the extras in `pyproject.toml` if it is still listed. Run `uv sync`.
5. Run `uv pip show mistralai-agents`. The `Version:` line should show 1.1.3 or later in the 1.1 series.
6. Reverse the changes in [Code changes](#code-changes), then deploy or serve the agent again.
