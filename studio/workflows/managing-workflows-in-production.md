# Managing Workflows in Production

Source: /studio/workflows/managing-workflows-in-production

> Scale, throttle, troubleshoot, and recover workflows that run in production.

Run workflows at scale and keep them healthy after you deploy them: parallel execution, shared rate limits, product limits, API errors, recovery of stuck executions, and runtime information.

### In this section

### Choose a concurrency approach

For fewer than about 10,000 activities, `asyncio.gather` works well and keeps your code simple. Use the concurrency framework when you need automatic continue-as-new or progress tracking, or when a large dataset could exceed the 51,200-event history limit. See [Concurrency patterns: scale your workflows](/studio/workflows/managing-workflows-in-production/concurrency).
