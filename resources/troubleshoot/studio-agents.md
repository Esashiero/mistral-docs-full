# Troubleshoot agents

Source: /resources/troubleshoot/studio-agents

> Fix common problems with Studio agents, the Agents SDK, and agent sandboxes.

Find your symptom, then follow its fix. For problems that apply to every product, such as API key, billing, and rate limit errors, refer to [Troubleshooting](/resources/troubleshoot).

### Agents

These problems occur when you build, run, and serve agents with the Agents SDK.

#### Set up, serve, and deploy

**mistral agents list shows the agent as not observed**

**Applies to:** Studio

**Cause:** Mistral saw nothing running the agent: it's stopped, or its status couldn't be read.

**Fix:** Deploy the agent again with `mistral agents deploy`, or start `mistral agents serve`.

For more information, refer to [List your agents](/studio/agents/learn/where-it-runs/agent-lifecycle#list-your-agents).

**SessionTerminatedError: The local Session has ended**

**Applies to:** Studio

**Cause:** The session was canceled, or the `async with agents.local_runtime()` block it ran in has exited.

**Fix:** Start a new session.

For more information, refer to [Ending turns and sessions](/studio/agents/learn/where-it-runs/local-runtime#ending-turns-and-sessions).

**SdkError: This event loop's local runtime already runs with …**

**Applies to:** Studio

**Cause:** A local session started the event loop's local runtime before the `async with agents.local_runtime()` block opened, and the runtime's settings are fixed when it starts.

**Fix:** Open the `async with agents.local_runtime()` block first, at the top of `main()`, and run your sessions inside it.

For more information, refer to [Raise the program time budget](/studio/agents/learn/where-it-runs/local-runtime#raise-the-program-time-budget).

**The warning agents_sdk_local_runtime_closed_open_sessions appears**

**Applies to:** Studio

**Cause:** Sessions were still open when the event loop stopped.

**Fix:** Call `await session.cancel()` on each session once you no longer need it.

For more information, refer to [Ending turns and sessions](/studio/agents/learn/where-it-runs/local-runtime#ending-turns-and-sessions).

**mistral agents serve shows only warnings and the banner, not your agent's INFO logs**

**Applies to:** Studio

**Cause:** By default, `mistral agents serve` prints only warnings and the banner.

**Fix:** Set `LOG_LEVEL=INFO` (in capitals) in your shell, or in the `.env` file of the directory you
run the command from. Your workspace then receives these `INFO` lines too: set
`MISTRAL_WORKFLOWS_OTEL_LOGS_EXPORT=false` to keep them on your machine.

For more information, refer to [`agents serve` in the CLI reference](/studio/agents/reference/cli#agents-serve).

' already exists in this workspace">

**Applies to:** Studio

**Cause:** Agent names are unique per workspace, and an agent that an earlier `mistral agents deploy` created usually holds the name.

**Fix:** Shut that agent down with `mistral agents shutdown`, or serve under a free name, for example with `--name <name>-dev`.

For more information, refer to [Freeing a name](/studio/agents/learn/where-it-runs/agent-lifecycle#freeing-a-name).

'">

**Applies to:** Studio

**Cause:** The control plane is older than the Agents SDK, and can't apply a setting that your agent uses.

**Fix:** Upgrade the control plane, or remove the setting from the agent. To let the control plane drop the setting for this run only, pass `--allow-unsupported-settings` with the setting that the message names.

For more information, refer to [When the control plane is older than the SDK](/studio/agents/learn/where-it-runs/deploy#when-the-control-plane-is-older-than-the-sdk).

**Registration fails with '404 Not Found'**

**Applies to:** Studio

**Cause:** The agents API isn't enabled for your account, or `mistral agents` registers the agent at a URL that doesn't end in `/v2/agents`.

**Fix:** To point `mistral agents` at another deployment, set `MISTRAL_API_BASE_URL` to its API root: `mistral agents` then registers the agent below it, at `/v2/agents`. Setting `MISTRAL_API_URL` alone doesn't move the agents endpoints.

For more information, refer to [Environment variables for `mistral agents serve`](/studio/agents/learn/where-it-runs/serve#environment-variables).

**The user associated with this worker credential does not have permission to use Workflows**

**Applies to:** Studio

**Cause:** The user of the API key that serves the agent has no workspace role with Workflows access.

**Fix:** Ask a workspace administrator to assign that user a role with Workflows access, such as Developer or Workspace Contributor, in the [Admin Panel](https://admin.mistral.ai): **Organization** > **Workspaces** > your workspace > **Members**. Then serve the agent again.

For more information, refer to [How `mistral agents serve` works](/studio/agents/learn/where-it-runs/serve#how-it-works).

**SessionNotFoundError appears for a session your process started**

**Applies to:** Studio

**Cause:** The session handle was bound in another event loop or process.

**Fix:** Deploy the agent with Studio (self-hosted or Mistral-managed), so that any process can bind the handle.

For more information, refer to [`SessionNotFoundError`](/studio/agents/reference/errors#sessionnotfounderror).

**The agent still behaves as before after you change its instructions**

**Applies to:** Studio

**Fix:** Run `mistral agents serve` again after you change the agent's instructions, or run `mistral agents deploy` again for a Mistral-managed agent. The next message of an open session then runs on the new code.

For more information, refer to [Update a deployed agent](/studio/agents/learn/where-it-runs/agent-lifecycle#update-a-deployed-agent).

#### Tools, skills, and connectors

**Defining a tool raises agents.SdkError**

**Applies to:** Studio

**Fix:** Annotate every parameter, and add a docstring or `description=`. Give the tool a name made of ASCII letters, digits, `_`, and `$` that doesn't start with a digit.

For more information, refer to [Describe the arguments](/studio/agents/learn/agent/tools#describe-the-arguments).

**The model reads 'The tool failed with an unexpected error.'**

**Applies to:** Studio

**Cause:** Your tool raised an exception other than `agents.ToolError`. By default, the model reads only this message, and the SDK logs the exception with its traceback.

**Fix:** Read the traceback in your logs, or set `tool_errors="show"` on the agent while you develop to show the model the exception.

For more information, refer to [Report a failure to the model](/studio/agents/learn/agent/tools#report-a-failure-to-the-model).

**The agent has no bash or file tools**

**Applies to:** Studio

**Cause:** Bash and file tools come from the agent's environment, and the default environment, `NoSandbox`, runs no code.

**Fix:** Give the agent a sandbox with `environment=`, such as `agents.MistralSandbox()`.

For more information, refer to [Give the agent a sandbox](/studio/agents/learn/environment#give-the-agent-a-sandbox).

**The deployed agent fails to start, and from_directory() raised**

**Applies to:** Studio

**Cause:** The `skills/` directory is uncommitted, or `.dockerignore` excludes it, so the deploy doesn't ship it.

**Fix:** Commit the `skills/` directory, and remove it from `.dockerignore`.

For more information, refer to [Ship a skill with a deploy](/studio/agents/learn/agent/skills#ship-a-skill-with-a-deploy).

**agent.run() returns Blocked on an agents.OpenSignIn callback**

**Applies to:** Studio

**Cause:** A connector acts as the user who runs the session, and that user hasn't connected it, so the turn waits on a sign-in.

**Fix:** Answer the sign-in, or connect the connector on [Mistral Studio](https://console.mistral.ai/build/connectors) and run the agent again.

For more information, refer to [Connector sign-in](/studio/agents/learn/agent/connectors#sign-in).

**A notice says tools are unavailable because the server asks for OAuth sign-in**

**Applies to:** Studio

**Cause:** The Model Context Protocol (MCP) server rejected the credential you sent, or you sent none and the server asks for OAuth sign-in.

**Fix:** Check the credential first: most MCP servers mention OAuth sign-in on every rejected credential. If the server takes only OAuth, add it as a custom connector on [Mistral Studio](https://console.mistral.ai/build/connectors), then add it to the agent by name with `agents.connector(...)`.

For more information, refer to [When a connector or server cannot be used](/studio/agents/learn/agent/connectors#when-a-connector-or-server-cannot-be-used).

**A notice says an MCP server's tools are unavailable because its credential is not available**

**Applies to:** Studio

**Cause:** The environment variable that `auth_header_env_vars` names is unset where the agent runs, or holds a value that a header can't carry.

**Fix:** Set the variable where the agent runs: in your shell, or in your deployment's environment.

For more information, refer to [Pass a credential](/studio/agents/learn/agent/connectors#pass-a-credential).

#### Structured output

**The run completes with InvalidOutput holding free text instead of JSON**

**Applies to:** Studio

**Cause:** The model wasn't constrained, so it answered in free text.

**Fix:** Set `output_type=` on the Agent, or pass it to `agent.run` or `session.run`.

For more information, refer to [Structured output on session handles](/studio/agents/learn/agent/structured-output#on-session-handles).

**output is None**

**Applies to:** Studio

**Cause:** The turn ended without a final answer: `stop_reason` is `"iteration_limit"`, `"skipped"`, `"rejected"`, `"output_limit"` or `"repeated_tool_failure"`.

**Fix:** Raise `max_iterations`, check the hook that skipped the turn or rejected the reply, on `"output_limit"`, ask for a shorter answer or raise the model's output limit, or, on `"repeated_tool_failure"`, fix the tool call that keeps failing.

For more information, refer to [The `Completed` turn record](/studio/agents/reference/turn-records#completed).

**The run fails with ProtocolError(code='completion_output_type_unsupported', …)**

**Applies to:** Studio

**Cause:** The model takes no structured outputs, or its provider refused your model's schema, as Anthropic does for a recursive model.

**Fix:** Leave out `output_type=`, and add `StructuredOutputHook` to the agent's `hooks=[...]`.

For more information, refer to [When the model cannot answer in the format](/studio/agents/learn/agent/structured-output#when-the-model-cannot-answer-in-the-format).

**output holds a string, not your model**

**Applies to:** Studio

**Cause:** No output type applies to the record, as on a subagent's handle or on an Agent from `load_from`.

**Fix:** Pass `output_type=` to `session.run` or `turn.result`.

For more information, refer to [Structured output on session handles](/studio/agents/learn/agent/structured-output#on-session-handles).

**A list output on a small model returns None or never returns**

**Applies to:** Studio

**Cause:** The model keeps calling tools to build the list instead of answering in the format.

**Fix:** Wrap the list in a model, such as `class Fruits(BaseModel): fruits: list[str]`, or use a larger model, such as `mistral-medium-latest`.

For more information, refer to [Tools and the final answer](/studio/agents/learn/agent/structured-output#tools-and-the-final-answer).

#### Approvals and callbacks

**The on_approval= function never runs**

**Applies to:** Studio

**Cause:** The function runs only while `agent.run()`, `session.run()`, or `turn.result()` waits, on a handle that has the function.

**Fix:** Pass the function to `agent.session(id, on_approval=)` when you open the session again.

For more information, refer to [Answer with `on_approval=`](/studio/agents/learn/agent/approvals#answer-with-on_approval).

**A permission rule never matches**

**Applies to:** Studio

**Cause:** Rules match the stable tool ID, such as `client.open_case`, not the name the model sees.

**Fix:** Name each tool in the rule by its stable tool ID.

For more information, refer to [Which calls ask: the permission policy](/studio/agents/learn/agent/approvals#which-calls-ask-the-permission-policy).

**AllowApproval(scope='session') asks again**

**Applies to:** Studio

**Cause:** `scope="session"` allows only the session's later calls of the same tool with the same arguments, so a call with other arguments asks again.

**Fix:** Answer each call that has other arguments, or allow the tool for every call with a `permission_policy` rule that has `decision="allow"`.

For more information, refer to [`AllowApproval`](/studio/agents/reference/approvals#allowapproval).

**run() returns Blocked because a callback is still open**

**Applies to:** Studio

**Cause:** No function answered the callback, or `on_approval=`, `on_client_tool=`, `on_sign_in=`, or a client tool's answer returned `KeepCallbackOpen()`.

**Fix:** Answer the callback by ID, or pass a function for its kind.

For more information, refer to [Answer while a run waits](/studio/agents/learn/runs/callbacks#answer-while-a-run-waits).

**The callback functions never run in a session app**

**Applies to:** Studio

**Cause:** The callback functions answer only while `run()` or `turn.result()` waits, not while `iter_events()` reads the events.

**Fix:** Wait with `turn.result(on_event=)`, or answer each `CallbackOpened` event by ID.

For more information, refer to [Answer from a session app](/studio/agents/learn/runs/callbacks#answer-from-a-session-app).

**turn.answer() raises agents.SdkError**

**Applies to:** Studio

**Cause:** The answer doesn't fit the callback: an approval answer for a client tool call, a client tool result that doesn't match the tool's return type (except on an agent from `Agent.load_from()`), or a `SignInAnswer` that doesn't name each source the sign-in asks for. Nothing was sent.

**Fix:** Answer an approval with `AllowApproval` or `DenyApproval`, a client tool call with a result that matches the tool's return type, and a sign-in with a `SignInAnswer` that names each source it asks for, and only those.

For more information, refer to [`Turn.answer`](/studio/agents/reference/session-and-turn#turn-answer).

**No approval ever opens**

**Applies to:** Studio

**Cause:** The agent's `permission_mode` is `"auto"`, the default, and no `permission_policy` rule asks.

**Fix:** Set `permission_mode="ask"`, or add a rule with `decision="ask"`.

For more information, refer to [One decision for every call: `permission_mode`](/studio/agents/learn/agent/approvals#one-decision-for-every-call-permission_mode).

#### Sessions

**Commands such as approval clicks are never sent while a task loops on iter_events()**

**Applies to:** Studio

**Cause:** A task that loops on `iter_events()` never returns to send a command.

**Fix:** Run the view as its own task, as `main()` does in the session app example, and send commands from another task.

For more information, refer to [Run the session app](/studio/agents/learn/runs/channel#run-the-app).

**session.run() returns Busy**

**Applies to:** Studio

**Cause:** Another turn is running in the session, so no turn started.

**Fix:** Follow `busy.turn`, or use `send_message()` to add the message to the running turn.

For more information, refer to [When a turn already runs](/studio/agents/learn/sessions/turns#when-a-turn-already-runs).

**turn.result(after=state) never returns**

**Applies to:** Studio

**Cause:** A callback in `state.callbacks` is still unanswered, and the turn waits for it.

**Fix:** Answer each callback before you wait again, or let an `on_approval=` function answer the calls it knows. To make the wait return at a deadline, pass `timeout=`, as [Wait with a timeout](/studio/agents/learn/sessions/turns#wait-with-a-timeout) explains.

For more information, refer to [Step through approvals](/studio/agents/learn/runs/run-stepper#step-through-approvals).

**The session stays open after your function returns**

**Applies to:** Studio

**Cause:** Leaving a call never stops work: the turn keeps running, and the session stays open.

**Fix:** Call `turn.interrupt()` to stop a turn, or `session.cancel()` to end the session.

For more information, refer to [Send several messages in one session](/studio/agents/learn/runs/run-stepper#send-several-messages-in-one-session).

#### Subagents

**The answer leaves out a subagent's result**

**Applies to:** Studio

**Cause:** The parent's turn ended before the subagent's, so the result reached the next turn.

**Fix:** Tell the parent to wait for every result before it answers.

For more information, refer to [How subagents run](/studio/agents/learn/multiagent#how-subagents-run).

**A deployed agent stops at startup with subagents_with_unborrowable_sandbox**

**Applies to:** Studio

**Cause:** The agent is deployed with Studio and uses a sandbox that its subagents can't share.

**Fix:** Give the agent a `MistralSandbox` or a `NoSandbox`.

For more information, refer to [Where subagents run](/studio/agents/learn/multiagent#where-subagents-run).

**session.run returns Blocked with a callback whose session_id isn't the root's**

**Applies to:** Studio

**Cause:** A subagent waits on an approval, and no handler answered the approval.

**Fix:** Answer the approval with `turn.answer(callback.id, ...)` on the root's turn, or pass `on_approval=` to `start_session`.

For more information, refer to [Answer an approval by ID](/studio/agents/learn/agent/approvals#answer-by-id).

### Agent sandboxes

These problems occur when an agent runs in a sandbox, or when a sandbox reaches the network or a repository.

**Mistral Cloud refused to create the sandbox (HTTP 401) or (HTTP 403)**

**Applies to:** Studio

**Cause:** The Mistral identity that creates the sandbox doesn't have the `cloud_user` workspace role.

**Fix:** Ask an administrator to give you the role, then start the session again. For a deployed agent, deploy it again after you get the role.

For more information, refer to [Mistral sandbox requirements](/studio/agents/learn/environment/mistral-sandbox#requirements).

**Deploying fails with 'The deploying user does not hold the requested workspace roles: cloud_user'**

**Applies to:** Studio

**Cause:** You deploy an agent with a `MistralSandbox` without the `cloud_user` role, so `mistral agents deploy` can't give the role to the deployment's service account.

**Fix:** Ask an administrator to give you the role, then deploy again.

For more information, refer to [Mistral sandbox requirements](/studio/agents/learn/environment/mistral-sandbox#requirements).

**This network policy is not supported in region 'fra'**

**Applies to:** Studio

**Cause:** Only the default region, `nl-north-1`, can block traffic.

**Fix:** Use the default region, or pass `network=agents.Network.all()`.

For more information, refer to [Mistral sandbox regions](/studio/agents/learn/environment/mistral-sandbox#regions).

**This network policy is not supported in region 'default' of a self-hosted …**

**Applies to:** Studio

**Cause:** No region of a self-hosted install is known to block traffic.

**Fix:** Pass `network=agents.Network.all()`.

For more information, refer to [Mistral sandbox regions](/studio/agents/learn/environment/mistral-sandbox#regions).

**MistralSandbox does not support Network.allow()**

**Applies to:** Studio

**Cause:** `MistralSandbox` filters traffic by Internet Protocol (IP) address, not by host.

**Fix:** Use `Network.all()`, or open addresses with `egress=agents.EgressPolicy.custom(allow_cidrs=...)`.

For more information, refer to [Mistral sandbox network policy](/studio/agents/learn/environment/network#mistral-sandbox-network-policy).

**Secret 'VENDOR_API_KEY' that an agents.HeaderBinding names needs its reference in code**

**Applies to:** Studio

**Cause:** The binding names a secret declared as `MistralSecret()`, which only `mistral agents deploy --secret-binding` binds.

**Fix:** Declare it with `agents.MistralSecret.workspace("NAME")`.

For more information, refer to [Send a workspace secret in a header](/studio/agents/learn/environment/network#send-a-workspace-secret-in-a-header).

**Secret 'VENDOR_API_KEY' that an agents.HeaderBinding names references a workspace secret whose name is not allowed**

**Applies to:** Studio

**Cause:** The workspace secret's name holds a capital letter, or a character other than letters, digits, `-`, and `_`.

**Fix:** Rename the secret in the workspace. Secret names can hold letters, digits, `-`, and `_`, and Secrets Manager stores them in lowercase, as [Create a secret](/studio/secrets#create-a-secret) explains.

For more information, refer to [Send a workspace secret in a header](/studio/agents/learn/environment/network#send-a-workspace-secret-in-a-header).

**Deploying an agent with a HeaderBinding fails with 'This control plane does not support …' or 'The Mistral API refused the sandbox's agents.HeaderBinding settings'**

**Applies to:** Studio

**Cause:** Your Mistral installation predates `HeaderBinding` on `MistralSandbox`.

**Fix:** Use `WorkspaceHeaderBindings`, or read the secret in a tool with `MistralSecret.workspace(NAME, worker_env=True)`.

For more information, refer to [Send a workspace secret in a header](/studio/agents/learn/environment/network#send-a-workspace-secret-in-a-header).

**git config failed with exit code 127: bash: line 1: git: command not found**

**Applies to:** Studio

**Cause:** The sandbox has no `git`: `BashkitSandbox`, for example, doesn't include it.

**Fix:** Use `MistralSandbox` or an image with `git`.

For more information, refer to [Set a git identity](/studio/agents/learn/environment/sandbox-setup#set-a-git-identity).

**The session fails because the sandbox deployment failed**

**Applies to:** Studio

**Cause:** The sandbox didn't start. The session's error says why.

**Fix:** Read the session's error. If you set a custom `image`, check that it's public and provides a shell and `python3`. If you set a `setup_script`, check the end of its output for the reason it failed.

For more information, refer to [Sandbox image and setup](/studio/agents/learn/environment/sandbox-setup#image-and-setup).

**The session fails with SandboxProxyInitialSetupError**

**Applies to:** Studio

**Fix:** Check that the GitHub connector is enabled for the Mistral identity associated with the session, and that the connected GitHub account can access the repository in `repos`.

For more information, refer to [Prepare the credentials of the private repository cleanup agent](/studio/agents/examples/private-repository-cleanup-agent#n2-prepare-your-credentials).
