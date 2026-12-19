# Configuring the agent

Source: /studio/agents/learn/agent/configuring-the-agent

> Set the agent's model, name and instructions, how much it reasons and how many steps a turn can take, and see every argument of agents.Agent(...).

`agents.Agent(...)` takes the model that decides each step and the instructions it follows. This is the [payment reviewer](/studio/agents/learn/agent) with two more settings. Save it next to `reviewer.py` from that page: it imports the two tools.

```python title="agent.py"
from mistralai import agents

from reviewer import get_alert, open_case

payment_reviewer = agents.Agent(
    model="mistral-large-4",  # required
    name="payment-reviewer",  # mistral agents serve and mistral agents deploy register the agent under it
    instructions="Review the alert. Collect the context. If the payment is suspicious, open a case file.",
    tools=[get_alert, open_case],  # your functions: see Tools
    reasoning_effort="high",  # from "off" to "max"; the model's default otherwise
    max_iterations=20,  # the most loop steps in one turn; no limit by default
)
```

A review is a judgment call, so it raises `reasoning_effort`; `max_iterations` stops a turn that keeps calling tools.

Write the instructions as a brief to a new colleague: what the agent is for, which tool to use when, and what it must refuse or leave to a person. Describe what each tool does in its docstring, which the model reads with the tool, and keep the instructions for the job.

Set your own `name` before you serve or deploy; the default is `"default_agent"`. A name is unique per workspace, so deploying `payment-reviewer` again [replaces that agent](/studio/agents/learn/where-it-runs/agent-lifecycle#update-a-deployed-agent).

The [suspicious payment review example](/studio/agents/examples/suspicious-payment-review) runs this agent end to end, with an analyst who approves each case file.

### Every argument

| Argument | What it sets |
| --- | --- |
| [`model`](/studio/agents/reference/agent#Agent.model) | The model that decides each step. Required. |
| [`instructions`](/studio/agents/reference/agent#Agent.instructions) | What the agent is for and how it works. |
| [`keyed_instructions`](/studio/agents/reference/agent#Agent.keyed_instructions) | Standing instructions each session starts with, by key, which a session can replace or delete. |
| [`name`](/studio/agents/reference/agent#Agent.name) | The name `mistral agents serve` and `mistral agents deploy` register the agent under. |
| [`description`](/studio/agents/reference/agent#Agent.description) | What the agent does, shown by `mistral agents info`. |
| [`reasoning_effort`](/studio/agents/reference/agent#Agent.reasoning_effort) | How much the model reasons before it answers. |
| [`temperature`](/studio/agents/reference/agent#Agent.temperature) | The model's sampling temperature. |
| [`max_iterations`](/studio/agents/reference/agent#Agent.max_iterations) | The most loop steps in one turn. A retry after a cut-off reply counts as a step. |
| [`tools`](/studio/agents/reference/agent#Agent.tools) | Your Python functions, which run within the session, and client tools, which are answered through a callback. |
| [`tool_errors`](/studio/agents/reference/agent#Agent.tool_errors) | What the model reads when a tool raises. |
| [`connectors`](/studio/agents/reference/agent#Agent.connectors) | Mistral Studio connectors. |
| [`mcps`](/studio/agents/reference/agent#Agent.mcps) | MCP servers. |
| [`skills`](/studio/agents/reference/agent#Agent.skills) | Instructions the agent loads when it needs them. |
| [`output_type`](/studio/agents/reference/agent#Agent.output_type) | A Pydantic model for the final answer. |
| [`environment`](/studio/agents/reference/agent#Agent.environment) | The sandbox where the agent runs commands and edits files. |
| [`secrets`](/studio/agents/reference/agent#Agent.secrets) | Credentials for its tools and environment. |
| [`guardrails`](/studio/agents/reference/agent#Agent.guardrails) | Checks that block a tool call your policy forbids. |
| [`hooks`](/studio/agents/reference/agent#Agent.hooks) | Your code at fixed points of a turn. |
| [`permission_mode`](/studio/agents/reference/agent#Agent.permission_mode) | Whether tool calls wait for an approval. |
| [`permission_policy`](/studio/agents/reference/agent#Agent.permission_policy) | Which tool calls wait for an approval. |
| [`subagents`](/studio/agents/reference/agent#Agent.subagents) | Other agents it can hand work to. |
| [`subagent_policy`](/studio/agents/reference/agent#Agent.subagent_policy) | How many child turns run at once, and how deep the tree grows. |
| [`builtins`](/studio/agents/reference/agent#builtins) | Which built-in features it turns off. |
| [`auto_compact_threshold`](/studio/agents/reference/agent#Agent.auto_compact_threshold) | When older turns are summarized to free context. |
| [`first_output_timeout_seconds`](/studio/agents/reference/agent#Agent.first_output_timeout_seconds) | How long a model call can stay silent before its first output. |
| [`redaction`](/studio/agents/reference/agent#Agent.redaction) | What tracing leaves out of the recorded spans. |
| [`provider`](/studio/agents/reference/agent#Agent.provider) | The provider that serves the model. |

The [`Agent` reference](/studio/agents/reference/agent#agent) lists each argument's options and default.

### Next

[Tools](/studio/agents/learn/agent/tools): let the agent call your Python functions.
