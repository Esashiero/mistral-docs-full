# Manage ranking

Source: /studio/search/search-toolkit/search-index/vespa/query-profiles

> Control Vespa ranking at query time with query profiles that bundle a ranking profile, function weights, and query parameters.

Query profiles let you **control ranking at query time** without modifying your schema. Each profile bundles a ranking profile, function weights, and query parameters into a named configuration that you can switch between requests.

For the concepts behind query profiles, see [Anatomy of a Vespa application](anatomy).

### Default query profile

When you create a schema with `create_schema()`, the plugin generates a default query profile automatically. It includes:

- A YQL query for hybrid search (keyword + vector) or keyword-only search
- The `weighted-rank2` ranking profile
- Query type fields for all function weights

The default profile name matches the schema name, unless you override it with `default_query_profile_name`:

```python
from mistralai.search.toolkit.embedding import MistralEmbeddingPreset

create_schema(
    name="articles",
    mode=SearchMode.INDEX,
    embedding_model=MistralEmbeddingPreset.MISTRAL_EMBED_DIM_1024,
    indexing_mode=IndexingMode.DOCUMENT_PER_CHUNK,
    default_query_profile_name="articles-default",
)
```

### Default ranking weights

A schema that sets no default ranking weights ranks hybrid by default. The weights of `content_embedding_closeness` and `content_embedding_cosine_similarity_score` start at `1.0`, the weight of `bm25_content` at `0.2`, and every other weight at `0`. The BM25 score is unbounded while the vector scores fall between `0` and `1`, so BM25 gets the lower weight.

These defaults are baked into the ranking profiles, so they apply to every query and every query profile that doesn't set these weights. A weight set in a query or a query profile takes precedence.

To choose your own defaults, call `set_default_ranking_weights` in a migration. Setting any weight replaces all three built-in defaults, and the weights you don't set start at `0`. Repeated calls merge the weights, and the later value wins:

```python
from mistralai.search.toolkit.plugins.vespa.migration import VespaMigration, set_default_ranking_weights

class SetDefaultRankingWeights(VespaMigration):
    def migrate(self) -> None:
        set_default_ranking_weights(
            "articles",
            {
                "content_embedding_closeness": 1.0,
                "content_embedding_cosine_similarity_score": 1.0,
                "bm25_content": 0.5,
            },
        )
```

Each key is a ranking function name. An unknown name raises an error when the schema is built.

### Create custom query profiles

First, generate a new migration file:

```bash
uv run mistral-vespa generate-migration --app-dir ./vespa_app add_custom_query_profiles
```

Then edit the generated file to define your profiles using `add_query_profiles`:

```python
from vespa.package import QueryField

from mistralai.search.toolkit.plugins.vespa.app.schemas.query_profile import QueryProfile
from mistralai.search.toolkit.plugins.vespa.migration import VespaMigration, add_query_profiles

class AddCustomQueryProfiles(VespaMigration):
    def migrate(self) -> None:
        add_query_profiles(
            [
                QueryProfile(
                    name="keyword-search",
                    fields=[
                        QueryField(name="ranking.features.query(bm25_title_weight)", value=100),
                        QueryField(name="ranking.features.query(bm25_content_weight)", value=50),
                        QueryField(name="hits", value=10),
                        QueryField(name="ranking.profile", value="weighted-rank1"),
                    ],
                ),
                QueryProfile(
                    name="hybrid-search",
                    fields=[
                        QueryField(name="ranking.features.query(bm25_title_weight)", value=100),
                        QueryField(
                            name="ranking.features.query(content_embedding_cosine_similarity_score_weight)",
                            value=80,
                        ),
                        QueryField(
                            name="ranking.features.query(freshness_created_at_weight)",
                            value=20,
                        ),
                        QueryField(name="hits", value=10),
                        QueryField(name="ranking.profile", value="weighted-rank2"),
                    ],
                ),
            ]
        )
```

Each `QueryProfile` has:

| Parameter | Type | Description |
|---|---|---|
| `name` | `str` | Profile name, used to select it at query time |
| `fields` | `list[QueryField]` | List of query fields with preset values |

Each `QueryField` has:

| Parameter | Type | Description |
|---|---|---|
| `name` | `str` | Vespa query parameter name |
| `value` | `str \| int \| float` | Default value for the parameter |

### Common query fields

| Field | Description |
|---|---|
| `ranking.profile` | Ranking profile to use (`weighted-rank1`, `weighted-rank2`, `match_only`) |
| `ranking.features.query(<weight_name>)` | Weight for a ranking function (see [Ranking reference](anatomy)) |
| `hits` | Number of results to return |

Weight names follow the pattern `<function_name>_weight`. For example, `bm25_title` has weight `bm25_title_weight`.

### Versioned query profiles

Use a colon-separated version string to maintain multiple versions of a profile:

```python
add_query_profiles(
    [
        QueryProfile(
            name="search:1.0.0",
            fields=[
                QueryField(name="ranking.features.query(bm25_title_weight)", value=50),
                QueryField(name="hits", value=3),
                QueryField(name="ranking.profile", value="weighted-rank2"),
            ],
        ),
        QueryProfile(
            name="search:2.0.0",
            fields=[
                QueryField(name="ranking.features.query(bm25_title_weight)", value=100),
                QueryField(
                    name="ranking.features.query(freshness_created_at_weight)",
                    value=20,
                ),
                QueryField(name="hits", value=5),
                QueryField(name="ranking.profile", value="weighted-rank2"),
            ],
        ),
    ]
)
```

Select the version when creating a `QueryProfile` at query time:

```python
from mistralai.search.toolkit.plugins.vespa.search import QueryProfile

query_profile = QueryProfile(name="search", version="2.0.0")
```

### Use query profiles at query time

Pass a `QueryProfile` to `app.get_search_index()` to select which profile to use for retrieval:

```python
import os

from mistralai.search.toolkit.plugins.vespa import VespaClientConfig
from mistralai.search.toolkit.plugins.vespa.search import QueryProfile
from vespa_app import app

collection_name = "articles"
vespa_config = VespaClientConfig(
    endpoint=os.environ.get("VESPA_ENDPOINT", "http://localhost:18080"),
)
vector_store = app.get_search_index(
    vespa_config,
    collection_name=collection_name,
    query_profile=QueryProfile(name="hybrid-search"),
)
```

When `query_profile` is omitted, the search index builds the YQL itself and applies the schema's default query profile for ranking. When you pass a `query_profile`, the profile supplies the query, and `filter`, `exclude_ids`, `exclude_source_ids`, and `approximate_options.max_candidates` are rejected.

### See also

- **[Anatomy of a Vespa application](anatomy)**: query profiles concept
- **[Manage schema](migrations)**: migration system and helpers
- **[Vespa query profiles documentation](https://docs.vespa.ai/en/querying/query-profiles.html)**: official Vespa guide
