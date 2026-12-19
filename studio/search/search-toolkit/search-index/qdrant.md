# Qdrant

[Qdrant](https://qdrant.tech/) is an open-source vector search engine. The Qdrant plugin integrates it as a search index backend for Search Toolkit. It implements the `VectorStoreIndex`, `NavigableIndex`, and `PatchableIndex` protocols and provides schema management for your Qdrant collections.

<CommunityPlugin />

:::note
The [Retrieval](/studio/search/search-toolkit/retrieval), [Retrievers](/studio/search/search-toolkit/retrieval/retrievers), and [Filters](/studio/search/search-toolkit/retrieval/filters) pages are written for a [Mistral Search Index](/studio/search/search-toolkit/search-index/mistral-search-index). For details about filter and `retrieve` support on a Qdrant store, see the plugin repository.
:::

- **PyPI**: `mistralai-search-toolkit-plugins-qdrant`: [pypi.org/project/mistralai-search-toolkit-plugins-qdrant](https://pypi.org/project/mistralai-search-toolkit-plugins-qdrant/)
- **Source and documentation**: [github.com/qdrant-labs/mistral-qdrant-plugin](https://github.com/qdrant-labs/mistral-qdrant-plugin)

Install the plugin with `uv` or `pip`:

```bash
uv add mistralai-search-toolkit-plugins-qdrant
```

For installation steps, configuration, and usage, refer to the plugin's repository.
