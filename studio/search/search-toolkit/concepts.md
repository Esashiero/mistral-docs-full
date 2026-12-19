# Concepts

Source: /studio/search/search-toolkit/concepts

> Understand how Search Toolkit represents documents, chunks, and the embedding vectors stored in an index.

These pages explain the two data models that Search Toolkit relies on across ingestion and retrieval. Read them before you write a custom extractor, embedder, or index schema.

### In this section

### Where the concepts apply

During ingestion, an extractor produces a `Document` and its `DocumentChunk` objects, and an `Embedder` produces vectors for them. The `EmbeddingModel` on the index schema describes those vectors, so the embedder and the schema must agree on dimensions. During retrieval, `SearchResultChunk` mirrors the chunk identity. For the full pipeline, see the [Search Toolkit](/studio/search/search-toolkit) overview.
