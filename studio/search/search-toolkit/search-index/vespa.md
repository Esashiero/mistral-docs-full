# Vespa

Source: /studio/search/search-toolkit/search-index/vespa

> Define, deploy, and operate Vespa applications - schema management, migrations, ranking configuration, and production deployment.

Build and operate Vespa applications with the Search Toolkit plugin. Define schemas through Python migrations, configure ranking and query profiles, deploy with the `mistral-vespa` CLI, and manage production clusters.

> **Note:**
>
> The [Retrieval](/studio/search/search-toolkit/retrieval), [Retrievers](/studio/search/search-toolkit/retrieval/retrievers), and [Filters](/studio/search/search-toolkit/retrieval/filters) pages are written for a [Mistral Search Index](/studio/search/search-toolkit/search-index/mistral-search-index). A Vespa store supports `search`, but it differs in two ways:
>
> - **No `retrieve`.** Query with [`search`](#use-vespa-as-a-search-backend), and tune ranking with [query profiles](/studio/search/search-toolkit/search-index/vespa/query-profiles).
> - **Filters on `search` only.** A `DOCUMENT_PER_CHUNK` index applies `VectorSearchQuery.filter`, built from `Equal`, `In`, `Range`, `SearchAnd`, `SearchOr`, and `SearchNot`. There's no `Contains`. See [Filters](#filters).

### Getting started

Follow these guides to build and deploy a Vespa application:

| Guide | Purpose |
|---|---|
| **[Anatomy of an Application](vespa/anatomy)** | Understand application packages, schemas, fields, ranking profiles, query profiles, and migrations |
| **[Manage Schema](vespa/migrations)** | Create and evolve schemas using Python migrations |
| **[Manage Ranking](vespa/query-profiles)** | Configure ranking at query time without schema changes |
| **[Local Development](vespa/local-development)** | Full local development loop: create, deploy, feed, query, iterate |
| **[Deploy and Operate](vespa/operations)** | Production configuration, health checks, monitoring |
| **[CLI Reference](vespa/cli)** | `mistral-vespa` command reference |

### Use Vespa as a search backend

To use Vespa in a Search Toolkit pipeline, get a store with `app.get_search_index(config, collection_name=...)`. Pass it to `Pipeline(stores=...)` for ingestion, and query it with `search`. For the connection settings, see [Deploy and operate](/studio/search/search-toolkit/search-index/vespa/operations#vespaclientconfig).

### Filters

On a `DOCUMENT_PER_CHUNK` index, `search` applies `VectorSearchQuery.filter` as part of the query, so `top_k` only counts chunks that match. Import the conditions from `mistralai.search.toolkit.search.filter`:

```python
from mistralai.search.toolkit.search import VectorSearchQuery
from mistralai.search.toolkit.search.filter import Equal, In, SearchAnd

results = await vector_store.search(
    VectorSearchQuery(
        query="quarterly revenue",
        embedding=vec,
        top_k=10,
        filter=SearchAnd(matches=[
            Equal(field="chunk_type", value="content"),
            In(field="metadata.department", values=["finance", "legal"]),
        ]),
    )
)
```

A filter field is either of the following:

- **An attribute field of the schema**, such as `chunk_type` and `source_id`, or a custom field stored as an attribute. A field that isn't in the schema, or isn't an attribute, raises `SearchError`.
- **A `metadata.` path** into the chunk metadata, such as `metadata.department`. Metadata paths take `Equal` and `In`, not `Range`.

When a chunk is indexed, each metadata key fills the declared field of the same name. Document metadata keys get a `document_` prefix, both for field names and for metadata paths: to filter on the document metadata key `doc_type`, declare a `document_doc_type` field or filter on `metadata.document_doc_type`. A list value, such as a list of topics, needs a field declared with `multi_dimensional=True`, and `Equal` on it matches when any element equals the value.

String values match whole values, ignoring case. Timestamp fields hold numbers, so compare them with numbers, not `datetime` values. Vespa can't negate a condition directly under `SearchOr`, so that filter raises `SearchError`.

#### Filter on metadata paths

Metadata paths need the `metadata_terms` field in the schema. It stores one `path=value` term for each scalar value in the chunk metadata. Add it with `metadata_terms_field()`, in `create_schema(fields=[...])` or in a new migration:

```python
from mistralai.search.toolkit.plugins.vespa.migration import VespaMigration, add_field
from mistralai.search.toolkit.plugins.vespa.search.filter import metadata_terms_field

class AddMetadataTerms(VespaMigration):
    def migrate(self) -> None:
        add_field("articles", metadata_terms_field())
```

Chunks indexed before the field was added carry no terms: index them again. Lists, values longer than 256 characters, and keys that contain `.` or `=` aren't stored as terms, so a filter can't match them. A metadata filter on a schema without the field raises `SearchError`.

#### When filters raise an error

A `VectorSearchQuery.filter` raises `SearchError` instead of being ignored in these cases:

- The search runs through a [query profile](/studio/search/search-toolkit/search-index/vespa/query-profiles), passed to `app.get_search_index()` or set on the query. Filters need the query builder, which builds the query when no profile is set.
- The index uses the legacy `SINGLE_DOCUMENT` indexing mode.

To scope queries in these cases, use the `yql_filter` of the schema, which applies to every search with or without a query profile. `exclude_ids` and `exclude_source_ids` raise in the same cases. For `yql_filter`, see [Migration helpers](/studio/search/search-toolkit/search-index/vespa/migration-helpers).

### Installation

```bash
uv add "mistralai-search-toolkit[vespa]"
```
