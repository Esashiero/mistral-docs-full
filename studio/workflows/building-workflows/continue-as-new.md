# Continue-As-New

Source: /studio/workflows/building-workflows/continue-as-new

> Reset the event history of a workflow while carrying its state forward, so long-running workflows stay under history size limits.

Continue-As-New resets the workflow's event history while carrying forward its state, enabling indefinitely long-running workflows without hitting history size limits.

### When to use

- Long-running workflows that iterate indefinitely
- When workflow history approaches size limits (~50K events or 50MB)
- Workflows that need to run for weeks or months

### How it works

When `continue_as_new()` is called, the current run completes and a new run starts fresh from the beginning with the provided state. The event history is reset, while the state you pass to `continue_as_new()` is carried forward.

**Important:** `continue_as_new()` passes a Pydantic model to the new run, so your workflow's `run` method must take that model as its input to restore its state.

Use `workflows.workflow.should_continue_as_new()` to check whether the current run is approaching the history limit; it returns `True` when the event history is close to the cap.

**Python**

```python
import mistralai.workflows as workflows
from pydantic import BaseModel

class ProcessorState(BaseModel):
    page: int = 0
    total_processed: int = 0

@workflows.workflow.define(name="long-running-processor")
class LongRunningProcessor:
    @workflows.workflow.entrypoint
    async def run(self, state: ProcessorState) -> None:  # The carry-forward state is the input
        page, total_processed = state.page, state.total_processed
        while True:
            # Process current page
            result = await process_page(page)
            total_processed += result.count
            page += 1

            # When history grows large, restart with a fresh history
            if workflows.workflow.should_continue_as_new():
                workflows.workflow.continue_as_new(ProcessorState(page=page, total_processed=total_processed))
```

### Wait for signal and update handlers

Signal and update handlers still running when a run ends are abandoned: their work is lost and update callers receive an error. In a workflow with handlers, await `workflows.workflow.wait_for_handlers()` before calling `continue_as_new()` or returning from the entrypoint, then build the carry-forward state, since the handlers may still change it:

```python
if workflows.workflow.should_continue_as_new():
    await workflows.workflow.wait_for_handlers()
    workflows.workflow.continue_as_new(AgentState(history=self.history, inbox=self.inbox))
```

### Move to a new worker version

With worker versioning, a run stays pinned to the worker version it started on, and so does the run that continues it. Pass `auto_upgrade=True` to start the next run on the version new executions are routed to, typically the deployment's current version. `workflows.workflow.is_target_version_changed()` returns `True` once new executions are routed to a different version than the current run's: a newer version was promoted, or a previous one after a rollback. Without worker versioning, `auto_upgrade` has no effect and `is_target_version_changed()` returns `False`.

```python
while True:
    await workflows.workflow.wait_condition(
        lambda: self.inbox or workflows.workflow.should_continue_as_new() or workflows.workflow.is_target_version_changed()
    )
    if workflows.workflow.should_continue_as_new() or workflows.workflow.is_target_version_changed():
        await workflows.workflow.wait_for_handlers()
        workflows.workflow.continue_as_new(AgentState(inbox=self.inbox), auto_upgrade=True)
    await handle(self.inbox.pop(0))
```

The other version's code reads the carry-forward state, so its model must stay compatible in both directions. Check `is_target_version_changed()` only where the previous unit of work is complete, since the new run starts from the entrypoint. The value refreshes when the workflow runs a workflow task, so an idle workflow sees the change on its next signal, update, timer or activity result.

For the related concept on the canonical Workflows page, see [Building Workflows > Workflows > Continue-as-new](/studio/workflows/building-workflows/workflows#continue-as-new) and [Core Concepts > Workflows > Determinism](/studio/workflows/concepts/workflows#determinism).
