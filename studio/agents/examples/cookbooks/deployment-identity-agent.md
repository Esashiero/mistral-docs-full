# Use one shared API key for a connector (Tavily web search)

Source: /studio/agents/examples/cookbooks/deployment-identity-agent

> A web-research agent whose Tavily connector uses one key stored for the workspace, so the agent acts for nobody and needs no hardening.

Most connectors call a third party as the user who started the session: Gmail or Linear, where each
user signs in with their own account. Web search has no per-user account. The workspace stores one
Tavily key, and every session uses it. This agent's connector runs as the deployment.

**Demonstrates:** [connectors](/studio/agents/learn/agent/connectors) and their identity,
[serving](/studio/agents/learn/where-it-runs/serve) and [deploying](/studio/agents/learn/where-it-runs/deploy)
an agent.

**Run** (after the setup below), from the example's folder:
`MISTRAL_API_KEY=... mistral agents serve`

### The agent

```python title="main.py"
from mistralai import agents

# Tavily authenticates with one bearer key held for the workspace, so there is no per-user grant to
# act on behalf of.
tavily = agents.connector("tavily", run_as="deployment", credentials_name="tavily-shared")

agent = agents.Agent(
    model="mistral-large-4",
    name="deployment-identity-agent",
    description="Answers questions from the web using the workspace's shared Tavily key.",
    instructions=(
        "Answer questions by searching the web. Cite the URLs you used. Keep answers to a few sentences. "
        "If a search returns nothing useful, say so instead of guessing."
    ),
    connectors=[tavily],
)
```

Connectors default to `run_as="auto"`, which calls the third party as the session user.
`run_as="deployment"` uses a credential the workspace holds instead.

### When the deployment identity is the right one

| The connector authenticates with | Identity to use |
|---|---|
| a key stored once for the workspace | `run_as="deployment"` |
| each user's own OAuth2 sign-in | `"auto"` (the default) |

A session running as the deployment has no user to ask, so it cannot start an OAuth2 sign-in. An
OAuth2 connector under `run_as="deployment"` fails unless the workspace already holds a credential
for it. To see how a connector authenticates:

```bash
curl -H "Authorization: Bearer $MISTRAL_API_KEY" \
  https://api.mistral.ai/v1/connectors/tavily/authentication_methods
```

Tavily returns `"method_type": "bearer"`.

### Set up the workspace key

The agent ships no Tavily key. Store yours once, as a Tavily connection shared with the workspace and
named `tavily-shared`, either in Mistral Studio or with the API.

In Mistral Studio, open the Tavily connector, add a connection named `tavily-shared`, paste your key and tick
**Share these credentials with the whole workspace**.

With the API:

```bash
curl -X POST -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -H "Content-Type: application/json" \
  https://api.mistral.ai/v1/connectors/tavily/workspace/credentials \
  -d '{"name": "tavily-shared", "credentials": {"bearer_token": "<your-tavily-api-key>"}}'
```

`credentials_name="tavily-shared"` selects this connection by name, so the agent uses your key even
when the workspace has another Tavily connection set as its default.

### Run it

From the example's folder, check what the CLI loads:

```bash
MISTRAL_API_KEY=... mistral agents info
```

It lists the agent and its one connector:

```txt
deployment-identity-agent  mistral-large-4

  description      Answers questions from the web using the workspace's shared Tavily key.
  instructions     Answer questions by searching the web. Cite the URLs you used. Keep answers to …
  sandbox          none
  tools            (none)

  connectors
    tavily   run_as deployment · credentials tavily-shared

  mcps             (none)
  skills           (none)
  guardrails       (none)
  hooks            (none)
  subagents        (none)
  subagent policy  (none)
  permissions      auto · no policy
```

Ask it one question in your terminal. `mistral agents chat` runs the agent in your process:

```bash
MISTRAL_API_KEY=... mistral agents chat -m "Who won the 2026 Tour de France? Cite your source."
```

The agent searches the web through the workspace's Tavily key, then answers with its sources:

```txt
→ connector_tavily.tavily_search {"query": "2026 Tour de France winner general classification July 2026", "max_results": 10, "search_depth": "advanced", "topic": "general", "time_range": "year", "include_published_date": true}
← connector_tavily.tavily_search done
**Tadej Pogačar** of Slovenia, riding for UAE Team Emirates-XRG, won the 2026 Tour de France — his fifth Tour victory, joining Jacques Anquetil, Eddy Merckx, Bernard Hinault, and Miguel Induráin in that club. The 113th edition ran 21 stages from Barcelona (July 4) to Paris (July 26, 2026), and Pogačar won the general classification in a total time of 73:56:26, ahead of Remco Evenepoel (+6:26) and Isaac del Toro (+9:42).

Sources:
- ProCyclingUK – "Who won the Tour de France 2026? Final results and classification winners": https://procyclinguk.com/tour-de-france-2026-final-results-and-classification-winners
- Yahoo Sports – final general classification and podium report (July 26, 2026): https://sports.yahoo.com/articles/leading-tour-de-france-2026-stage-181738286.html
- Wikipedia – "Tour de France" (most recent winner listed as Tadej Pogačar): https://en.wikipedia.org/wiki/Tour_de_France
```

Then deploy it with Studio, either self-hosted ([`mistral agents serve`](/studio/agents/learn/where-it-runs/serve)):

```bash
MISTRAL_API_KEY=... mistral agents serve
```

or Mistral-managed ([`mistral agents deploy`](/studio/agents/learn/where-it-runs/deploy)), after you push the
folder to a GitHub repository that the GitHub connector can read:

```bash
MISTRAL_API_KEY=... mistral agents deploy
```

### No hardening needed to deploy it

A hardened deployment accepts only a worker whose credential is authorized for it: one started by
`mistral agents serve` or `mistral agents deploy` with your key.

An agent whose connectors run as the session user acts on that user's behalf, so its deployment has
to be hardened: nobody else can then act for your users. `mistral agents deploy` hardens such a deployment on its own.
Don't pass `--no-hardened` for it: the agent cannot register, and the deployment does not start.

This agent acts for nobody, so `mistral agents deploy` leaves its deployment unhardened, with no flag.

### Next
