# Search Toolkit: workflow-based ingestion

Source: /resources/release-notes/2026-12-08-search-toolkit-workflow-ingestion

> 2026-12-08 · Improvement · Studio

*General Availability · Python (mistralai-workflows-plugins-search)*

Search Toolkit ingestion pipelines can now run as durable Mistral Workflows via `mistralai-workflows-plugins-search`, making workflow-based ingestion the recommended default for production document corpora.

## Key capabilities

- **Durable per-stage execution:** runs extraction, splitting, enrichment, embedding, and indexing as workflow activities with per-stage retries.
- **Per-document visibility:** surfaces per-document failure reporting and execution progress directly in Studio Workflows instead of failing an entire batch in-process.
- **Same pipeline model:** keep using the in-process `Pipeline` for local experiments and small datasets, and switch to workflow execution for production ingestion.

## Get started

See [Ingest with workflows](/studio/search/search-toolkit/ingestion/workflows).
