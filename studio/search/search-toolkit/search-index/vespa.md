# Vespa

Build and operate Vespa applications with the Search Toolkit plugin. Define schemas through Python migrations, configure ranking and query profiles, deploy with the `mistral-vespa` CLI, and manage production clusters.

:::note
The [Retrieval](/studio/search/search-toolkit/retrieval), [Retrievers](/studio/search/search-toolkit/retrieval/retrievers), and [Filters](/studio/search/search-toolkit/retrieval/filters) pages are written for a [Mistral Search Index](/studio/search/search-toolkit/search-index/mistral-search-index). A Vespa store supports `search`, but it differs in two ways:

- **No `retrieve`.** Query with [`search`](#using-vespa-as-a-search-backend), and tune ranking with [query profiles](/studio/search/search-toolkit/search-index/vespa/query-profiles).
- **No filters.** The Vespa backend ignores `VectorSearchQuery.filter`, so a filtered `search` returns unfiltered results and doesn't raise an error. To scope queries, use the `yql_filter` of the schema and the `exclude_ids` and `exclude_source_ids` parameters. For `yql_filter`, see [Migration helpers](/studio/search/search-toolkit/search-index/vespa/migration-helpers).
:::

## Getting started

Follow these guides to build and deploy a Vespa application:

| Guide | Purpose |
|---|---|
| **[Anatomy of an Application](vespa/anatomy)** | Understand application packages, schemas, fields, ranking profiles, query profiles, and migrations |
| **[Manage Schema](vespa/migrations)** | Create and evolve schemas using Python migrations |
| **[Manage Ranking](vespa/query-profiles)** | Configure ranking at query time without schema changes |
| **[Local Development](vespa/local-development)** | Full local development loop: create, deploy, feed, query, iterate |
| **[Deploy and Operate](vespa/operations)** | Production configuration, health checks, monitoring |
| **[CLI Reference](vespa/cli)** | `mistral-vespa` command reference |

## Use Vespa as a search backend

To use Vespa in a Search Toolkit pipeline, get a store with `app.get_search_index(config, collection_name=...)`. Pass it to `Pipeline(stores=...)` for ingestion, and query it with `search`. For the connection settings, see [Deploy and operate](/studio/search/search-toolkit/search-index/vespa/operations#vespaclientconfig).

## Installation

```bash
uv add "mistralai-search-toolkit[vespa]"
```
