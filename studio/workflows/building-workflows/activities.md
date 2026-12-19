# Activities

Source: /studio/workflows/building-workflows/activities

> Build activities, the units of work with side effects in a workflow, and choose the activity flavor that fits your task.

This page covers the practical patterns for building activities. For the underlying model (atomicity, retries, replay semantics), see [Core Concepts > Activities](/studio/workflows/concepts/activities).

An activity is a unit of work that performs computations, API calls, file I/O, LLM calls, or anything else with side effects. Key characteristics:

- **Safe to re-execute**: a retry after a partial failure leaves the system in a consistent state. Side effects converge to the same observable outcome (the precise notion of *idempotency*; outputs need not be byte-identical).
- **Isolated execution**: each activity runs in its own process, with automatic retries on failure.
- **JSON-serializable I/O**: inputs and outputs accept any JSON-serializable types, such as `str`, `int`, `dict`, or `list`.
- **Per-call limit**: 2MB of input or output per call. For larger payloads, see [Payload offloading](/studio/workflows/building-workflows/payload-offloading).

### Topics

### Choosing an activity flavor

| Mode             | Routing overhead | Worker isolation | Resource sharing | Best for                                        |
| ---------------- | ---------------- | ---------------- | ---------------- | ----------------------------------------------- |
| Regular activity | Standard         | Yes              | No               | API calls, complex logic, anything with retries |
| Sticky session   | Standard         | Yes              | Yes (in-memory)  | Reusing a loaded model or database connection   |
| Local activity   | None             | No               | N/A              | Sub-second pure computations and lookups        |
