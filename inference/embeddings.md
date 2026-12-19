# Embeddings

Source: /inference/embeddings

> What embeddings are and how the Mistral Embeddings API turns text and code into vectors for retrieval, clustering and classification.

**Embeddings** are vector representations of text that capture the semantic meaning of paragraphs through their position in a high-dimensional vector space. Mistral's Embeddings API provides embeddings for text and code, which you can use for natural language processing (NLP) tasks.

![embedding_graph](/images/embedding_graph.png)

Embeddings can power retrieval systems for retrieval-augmented generation, clustering for unorganized data, document classification, semantic code search, code analytics, duplicate detection, and search across raw text or code sources.

If you want a managed feature that ingests, vectorizes, and searches documents for you, use [Libraries](/studio/search/libraries). If you want to search connected sources such as Google Drive or SharePoint, use [Connectors](/studio/connectors).

### Services

Two embedding models are available:

For the fundamentals, including measuring the distance between embeddings and the clustering and classification use cases, see [Text embeddings](/inference/embeddings/text-embeddings).
