# Build and deploy an agent end to end

Source: /getting-started/quickstarts/studio/build-an-agent-end-to-end

> Go from a first Agents SDK agent to a deployed, observed, and improving agent, one Studio quickstart at a time.

This journey chains the Studio quickstarts along the loop: build, add context, evaluate, deploy, observe, improve. Each step lives in its own guide; at the end you have a durable agent running in production, observed and improving.

### Before you start

Export a Mistral API key as `MISTRAL_API_KEY`: the Agents SDK reads it directly. Create one in [API keys](/admin/identity-access/api-keys). Serving or deploying the agent also needs workflows enabled on that key.

### The journey

1. **Build.** [Install the SDK](/studio/agents/getting-started/quickstart#manual-installation) and [define and run your first agent locally](/studio/agents/getting-started/quickstart).
2. **Add context.** Give the agent capabilities: [connectors](/studio/agents/learn/agent/connectors) and [skills](/studio/agents/learn/agent/skills).
3. **Test and evaluate.** [Evaluate the agent](/studio/observability/evaluations/quickstart) before deploying it, and compare versions when you change its instructions or tools.
4. **Deploy.** Run the same code on a worker: [managed agents](/studio/agents/getting-started/deploy-it) on Mistral infrastructure, or [self-hosted agents](/studio/agents/learn/where-it-runs/serve) on your own.
5. **Observe.** [Inspect the agent's sessions in Studio traces](/studio/observability/traces/quickstart): model calls, tool calls, and each turn.
6. **Improve.** [Build a dataset from traces](/studio/observability/evaluations/datasets) and re-run your evaluations on real conversations.

## Next quickstarts

Keep going with the next step.

### Going further
