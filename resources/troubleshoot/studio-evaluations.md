# Troubleshoot evaluations and traces

Source: /resources/troubleshoot/studio-evaluations

> Fix common problems with Studio evaluations and traces.

Find your symptom, then follow its fix. For problems that apply to every product, such as API key, billing, and rate limit errors, refer to [Troubleshooting](/resources/troubleshoot).

### Evaluations

These problems occur when you run evaluations with the Evaluation SDK or the workflow evaluation plugin, use a large language model (LLM) as a judge, or evaluate an agent.

**My evaluation scores are noisy**

**Applies to:** Studio

**Cause:** Inaccurate or ambiguous ground truth in the dataset produces noisy scores.

**Fix:** Check that the ground truth of each record is accurate and unambiguous, and fix the dataset before you tune the scorer. If you use an LLM judge, add a `grading_guidance` field to each record to give the judge explicit scoring instructions.

For more information, refer to [Ground truth quality matters](/studio/observability/evaluations/datasets#ground-truth-quality-matters).

**My LLM judge gives inconsistent scores on similar inputs**

**Applies to:** Studio

**Cause:** LLM judges can be noisy, especially with vague criteria or a high temperature.

**Fix:** Describe exactly what a good response looks like, add boundary examples, and set `temperature=0`. Set `num_scores` on the evaluator to score each generation several times and average the results.

For more information, refer to [Write good judge instructions](/studio/observability/evaluations/evaluators#write-good-judge-instructions).

**My LLM judge returns parsing errors or out-of-range values**

**Applies to:** Studio

**Fix:** Use structured output (`response_format`) with a Pydantic model to force valid output. Wrap the parsing logic in a `try`/`except` block that returns a fallback score instead of crashing.

For more information, refer to [Structured output with Score](/studio/observability/evaluations/evaluators#structured-output-with-score).

**My evaluation fails with a decoration error**

**Applies to:** Studio

**Cause:** In the workflow evaluation plugin, `evaluation.run()` rejects any task, scorer, or run evaluator that isn't decorated.

**Fix:** Add `@evaluation.task`, `@evaluation.scorer`, or `@evaluation.run_scorer` to the function named in the error.

For more information, refer to [Differences from the SDK](/studio/observability/evaluations/workflows-plugin#differences-from-the-sdk).

**Records fail with AgentTurnError on a Blocked turn**

**Applies to:** Studio

**Cause:** The agent asked for an approval and nothing answered it.

**Fix:** Answer the approvals in the task: pass `on_approval=` to `ctx.agent.run()`.

For more information, refer to [Turns that don't complete](/studio/observability/evaluations/agents#turns-that-don-t-complete).

**optimize() refuses the AgentSystem before it starts**

**Applies to:** Studio

**Cause:** The task doesn't take a single `ctx: TaskContext` argument.

**Fix:** Annotate the task parameter as `TaskContext` and call `ctx.agent.run()`.

For more information, refer to [Optimize an agent](/studio/observability/evaluations/agents#optimize-an-agent).

**An agent setting in AgentSystem overrides is refused before the run starts**

**Applies to:** Studio

**Cause:** The `Agent` rejected the value, or the setting doesn't take a plain value, such as tools, hooks, skills, and subagents.

**Fix:** Correct the value. To vary tools, hooks, skills, or subagents, pass the function that builds the agent as `agent`, as described in [Optimize tools and skills](/studio/observability/evaluations/agents#optimize-tools-and-skills).

For more information, refer to [Evaluate a variant](/studio/observability/evaluations/agents#evaluate-a-variant).

**The worker fails to start with a sandbox error about an HTTP client**

**Applies to:** Studio

**Cause:** Your workflow code imports `AgentSystem` from `mistralai.evaluations`. That package loads an HTTP client, which the workflow sandbox refuses when the worker starts.

**Fix:** Import `AgentSystem` from `mistralai.workflows.plugins.evaluations`.

For more information, refer to [Evaluate an agent](/studio/observability/evaluations/workflows-plugin/agents#evaluate-an-agent).

**The workflow evaluation plugin refuses an agent evaluation run because of the task**

**Applies to:** Studio

**Cause:** The task can't run the agent: it's a workflow, it isn't `async`, or it takes another argument than `ctx: TaskContext`.

**Fix:** Make the task an `async` `@evaluation.task` that takes a single annotated `ctx: TaskContext` argument.

For more information, refer to [What the task must be](/studio/observability/evaluations/workflows-plugin/agents#what-the-task-must-be).

**The workflow evaluation plugin refuses an agent from code**

**Applies to:** Studio

**Cause:** The task doesn't declare the agent, or the workflow uses `on_behalf_of=True`, which supports only deployed agents.

**Fix:** Declare the agent with `@evaluation.task(agents=[...])`. In an `on_behalf_of` workflow, evaluate a deployed agent instead.

For more information, refer to [What the task must be](/studio/observability/evaluations/workflows-plugin/agents#what-the-task-must-be).

### Traces

These problems occur when you send traces to Studio or read them in the Trace Explorer.

**I enabled the SDK but no traces appear**

**Applies to:** Studio

**Fix:** Traces typically appear in the Trace Explorer within a few seconds of a request. If no traces appear, check each of the following conditions:

1. Your organization is on the Enterprise tier, and an Org Admin hasn't [disabled observability for the organization](/studio/observability/traces/send-traces#disable-observability-for-your-organization).
2. You called `configure_telemetry(client)` (or the TypeScript equivalent) before you made any API calls.
3. You have the Org Admin, Workspace Admin, or Observability Viewer role.

Make a new request and check the Trace Explorer again.

For more information, refer to [Verify traces are arriving](/studio/observability/traces/send-traces#verify-traces-are-arriving).

**I can't access the Trace Explorer in Studio**

**Applies to:** Studio, Admin

**Cause:** Reading traces requires an Enterprise organization and the Org Admin, Workspace Admin, or Observability Viewer role.

**Fix:** Ask a Workspace Admin or an Org Admin to assign you the Observability Viewer role, which gives read-only access to the traces of your workspace.

For more information, refer to [Access](/studio/observability/traces/explorer#access).

**A trace search returns no results**

**Applies to:** Studio

**Cause:** A condition filters out every trace, often `status_code = 'Error'`, because most traces are successful.

**Fix:** Remove all conditions except a time range, then add filters back one at a time. The filter that empties the results is the one to change.

For more information, refer to [Search and filter](/studio/observability/traces/explorer#search-and-filter).
