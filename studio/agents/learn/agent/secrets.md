# Secrets

Source: /studio/agents/learn/agent/secrets

> Give your tools a credential without putting its value in your code.

Use **`secrets`** to give your tools a credential, such as a third-party API key, without putting its value in your code. Declare each secret once, by name, and point it at a secret in the Mistral Secrets Manager. Deployed, the agent gets it as an environment variable, and a missing secret fails before a session starts, rather than in the middle of one.

Each kind of credential has its own mechanism:

| You want to… | Use |
| --- | --- |
| Give a tool an API key | [`secrets=`](/studio/agents/reference/agent#Agent.secrets) on the `Agent` |
| Call GitHub from a sandbox command | [`header_bindings=`](/studio/agents/reference/sandboxes#Sandbox.header_bindings) on the sandbox |
| Send a workspace secret from a sandbox command | A [`HeaderBinding`](/studio/agents/reference/sandboxes#headerbinding) on a `MistralSandbox` |
| Call a user's connector, such as Gmail | The user's [sign-in](/studio/agents/reference/approvals#sign-ins) |
| Call your own MCP server with a token | [`auth_header_env_vars=`](/studio/agents/reference/connectors-and-mcp#RemoteMCP.auth_header_env_vars) |

For the others, follow [Header binding](/studio/agents/learn/environment/network#header-binding), [Send a workspace secret in a header](/studio/agents/learn/environment/network#send-a-workspace-secret-in-a-header), [Sign-in](/studio/agents/learn/agent/connectors#sign-in) and [Pass a credential](/studio/agents/learn/agent/connectors#pass-a-credential).

Here the payment reviewer screens a beneficiary with a vendor's API:

```python title="screening.py"
import asyncio
import os

from mistralai import agents

@agents.tool(annotations=agents.ToolAnnotations(read_only_hint=True))
async def screen_beneficiary(name: str) -> str:
    """Screen a payment beneficiary against the sanctions lists."""
    api_key = os.environ["SCREENING_API_KEY"]  # set from the secret when deployed
    return f"{name}: no match"  # call your screening vendor with api_key

payment_reviewer = agents.Agent(
    model="mistral-large-4",
    name="payment-reviewer",
    instructions="Screen the beneficiary. Reply in one sentence.",
    tools=[screen_beneficiary],
    secrets={
        "SCREENING_API_KEY": agents.MistralSecret.workspace("screening-api-key", worker_env=True),
    },
)

async def main() -> None:
    state = await payment_reviewer.run("Screen the beneficiary Jane Roe.")
    if isinstance(state, agents.Completed):
        print(state.text)

if __name__ == "__main__":
    asyncio.run(main())
```

Output:

```txt
Jane Roe screened against the sanctions lists with **no match** — she is clear.
```

To run it in your process: `SCREENING_API_KEY=... uv run python screening.py`.

The key, here `SCREENING_API_KEY`, is the name of the environment variable your tools read. Each value is an [`agents.MistralSecret`](/studio/agents/reference/agent#mistralsecret):

- `agents.MistralSecret.workspace("NAME", worker_env=True)` points at the workspace secret `NAME`, by its bare name as Mistral Studio shows it.
- `agents.MistralSecret(worker_env=True)` points at no secret in your code. Bind it when you deploy, with `mistral agents deploy --secret-binding NAME=secret:workspace:...`. For the variables your tools read, a binding also overrides the secret of `workspace()`, so staging and production can each use their own secret without a code change.

Set `worker_env=True` on every `MistralSecret` your tools read. Any code where the agent runs can read the variable, so the SDK asks you to opt in, and building the `Agent` fails without it.

A secret that a [`HeaderBinding`](/studio/agents/reference/sandboxes#headerbinding) of a `MistralSandbox` names is the workspace secret your code names: the sandbox gets its bindings from your code, and `mistral agents deploy --secret-binding` refuses to change them. To use another secret per environment, change the code and deploy again. The secret needs `worker_env=True` only if your tools read it too.

Running an agent gives its author every workspace secret you can read: its `HeaderBinding`s send them, as you, to the hosts its code names.

The value your tools read depends on how the agent runs:

| Run mode | Where the value comes from | When it is missing |
| --- | --- | --- |
| `mistral agents deploy` | The Secrets Manager secret named by `--secret-binding`, or by `workspace()` when there is no binding | The deploy fails |
| `mistral agents serve` | The variable with the same name in your shell, or in the project's `.env` | `mistral agents serve` does not start |
| In your process (`agent.run()`) | The variable with the same name in your process's environment | Nothing checks it before the run: the run completes, and only the tool call fails |

[Pass secrets to the deployed agent](/studio/agents/learn/where-it-runs/deploy#pass-secrets-to-the-deployed-agent) shows how to create the secret and bind it when you deploy.

### Next

[Guardrails](/studio/agents/learn/agent/guardrails): block a tool call your policy forbids.
