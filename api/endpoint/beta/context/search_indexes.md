# Search Index API

Search Index API.

### Examples

Real world code examples

_List search indexes_

**GET** /v1/context/search-indexes

---

Lists all search indexes for the current workspace.

### Parameters

application/json

##### page\_size

integer

Maximum number of indexes to return

##### page\_token

string|null

Cursor returned as next\_page\_token by the previous page

##### name

string|null

Case-insensitive substring to match against index names

##### status

"provisioning"|"ready"|"failed"|"deleting"

Status to match

##### creator\_id

string|null

Creator ID to match

200

Successful Response

##### data

\*[array](https://docs.mistral.ai/api/endpoint/beta/context/search_indexes#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse)
<[ManagedIndexResponse](https://docs.mistral.ai/api/endpoint/beta/context/search_indexes#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse)
\>

##### next\_page\_token

string|null

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/context/search-indexes \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/context/search-indexes \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "data": [\
        {\
          "config": {\
            "embedding": {\
              "dimensions": 87,\
              "name": "My resource"\
            }\
          },\
          "creator_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "name": "My resource",\
          "schema": {},\
          "status": "provisioning"\
        }\
      ]
    }

    {
      "data": [\
        {\
          "config": {\
            "embedding": {\
              "dimensions": 87,\
              "name": "My resource"\
            }\
          },\
          "creator_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "name": "My resource",\
          "schema": {},\
          "status": "provisioning"\
        }\
      ]
    }

_Create a search index_

**POST** /v1/context/search-indexes

---

Reserves a search index and starts asynchronous backing-table provisioning. Poll the returned Location until status is ready or failed.

### Request Body

application/json

##### config

\*[ManagedIndexConfig](https://docs.mistral.ai/api/endpoint/beta/context/search_indexes#operation-create_index_v1_context_search_indexes_post_request_config_managedindexconfig)

##### name

\*string

##### schema

[ManagedIndexFields](https://docs.mistral.ai/api/endpoint/beta/context/search_indexes#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields)

202

Index reserved and queued for provisioning

##### config

\*[ManagedIndexConfig](https://docs.mistral.ai/api/endpoint/beta/context/search_indexes#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_config_managedindexconfig)

##### created\_at

date-time|null

##### creator\_id

\*string

##### id

\*string

##### modified\_at

date-time|null

##### name

\*string

##### schema

\*[ManagedIndexFields](https://docs.mistral.ai/api/endpoint/beta/context/search_indexes#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields)

##### status

\*"provisioning"|"ready"|"failed"|"deleting"

Lifecycle of an index. Derived, not stored -- see `managed_index_from_row`.

##### status\_message

string|null

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/context/search-indexes \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "config": {
        "embedding": {
          "dimensions": 87,
          "name": "My resource"
        }
      },
      "name": "My resource"
    }'

    curl https://api.mistral.ai/v1/context/search-indexes \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "config": {
        "embedding": {
          "dimensions": 87,
          "name": "My resource"
        }
      },
      "name": "My resource"
    }'

202

    {
      "config": {
        "embedding": {
          "dimensions": 87,
          "name": "My resource"
        }
      },
      "creator_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "My resource",
      "schema": {},
      "status": "provisioning"
    }

    {
      "config": {
        "embedding": {
          "dimensions": 87,
          "name": "My resource"
        }
      },
      "creator_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "My resource",
      "schema": {},
      "status": "provisioning"
    }

_Get a search index_

**GET** /v1/context/search-indexes/{index\_name}

---

Returns the search index with the given name.

### Parameters

application/json

##### index\_name

\*string

200

Successful Response

##### config

\*[ManagedIndexConfig](https://docs.mistral.ai/api/endpoint/beta/context/search_indexes#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_config_managedindexconfig)

##### created\_at

date-time|null

##### creator\_id

\*string

##### id

\*string

##### modified\_at

date-time|null

##### name

\*string

##### schema

\*[ManagedIndexFields](https://docs.mistral.ai/api/endpoint/beta/context/search_indexes#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields)

##### status

\*"provisioning"|"ready"|"failed"|"deleting"

Lifecycle of an index. Derived, not stored -- see `managed_index_from_row`.

##### status\_message

string|null

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/context/search-indexes/{index_name} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/context/search-indexes/{index_name} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "config": {
        "embedding": {
          "dimensions": 87,
          "name": "My resource"
        }
      },
      "creator_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "My resource",
      "schema": {},
      "status": "provisioning"
    }

    {
      "config": {
        "embedding": {
          "dimensions": 87,
          "name": "My resource"
        }
      },
      "creator_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "My resource",
      "schema": {},
      "status": "provisioning"
    }

_Update a search index schema_

**PUT** /v1/context/search-indexes/{index\_name}

---

Records a new schema for the search index and applies it asynchronously. The index keeps serving its current schema until the new one is on disk; poll it until status is ready. Additive only: the new schema must keep every field the current one has.

### Parameters

application/json

##### index\_name

\*string

### Request Body

application/json

The schema an index should have. Sent whole, not as a patch.

No `config`: the embedding configuration is fixed at creation, so there is nothing for a caller to send back.

##### schema

\*[ManagedIndexFields](https://docs.mistral.ai/api/endpoint/beta/context/search_indexes#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields)

202

Schema recorded and queued

##### config

\*[ManagedIndexConfig](https://docs.mistral.ai/api/endpoint/beta/context/search_indexes#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_config_managedindexconfig)

##### created\_at

date-time|null

##### creator\_id

\*string

##### id

\*string

##### modified\_at

date-time|null

##### name

\*string

##### schema

\*[ManagedIndexFields](https://docs.mistral.ai/api/endpoint/beta/context/search_indexes#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields)

##### status

\*"provisioning"|"ready"|"failed"|"deleting"

Lifecycle of an index. Derived, not stored -- see `managed_index_from_row`.

##### status\_message

string|null

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/context/search-indexes/{index_name} \
     -X PUT \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "schema": {}
    }'

    curl https://api.mistral.ai/v1/context/search-indexes/{index_name} \
     -X PUT \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "schema": {}
    }'

202

    {
      "config": {
        "embedding": {
          "dimensions": 87,
          "name": "My resource"
        }
      },
      "creator_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "My resource",
      "schema": {},
      "status": "provisioning"
    }

    {
      "config": {
        "embedding": {
          "dimensions": 87,
          "name": "My resource"
        }
      },
      "creator_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "My resource",
      "schema": {},
      "status": "provisioning"
    }

_Delete a search index_

**DELETE** /v1/context/search-indexes/{index\_name}

---

Marks the search index for deletion and returns it with status deleting. The backing table is dropped asynchronously; poll the index until it returns 404.

### Parameters

application/json

##### index\_name

\*string

202

Index marked for deletion

##### id

\*string

##### name

\*string

##### status

\*"provisioning"|"ready"|"failed"|"deleting"

Lifecycle of an index. Derived, not stored -- see `managed_index_from_row`.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/context/search-indexes/{index_name} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/context/search-indexes/{index_name} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

202

    {
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "My resource",
      "status": "provisioning"
    }

    {
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "My resource",
      "status": "provisioning"
    }

_Ingest documents into a search index_

**POST** /v1/context/search-indexes/{index\_name}/documents

---

Validates and persists documents. Returns 200 with each document reported as accepted or rejected in the response body, or 403 once the index holds its limit of chunks.

### Parameters

application/json

##### index\_name

\*string

### Request Body

application/json

##### documents

\*array<map<any\>\>

200

Successful Response

##### accepted

\*integer

##### rejected

\*integer

##### results

\*array<[AcceptedDocumentResponse](https://docs.mistral.ai/api/endpoint/beta/context/search_indexes#operation-ingest_documents_v1_context_search_indexes_index_name_documents_post_responses_200_application-json_results_accepteddocumentresponse)
|[RejectedDocumentResponse](https://docs.mistral.ai/api/endpoint/beta/context/search_indexes#operation-ingest_documents_v1_context_search_indexes_index_name_documents_post_responses_200_application-json_results_rejecteddocumentresponse)
\>

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/context/search-indexes/{index_name}/documents \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "documents": [\
        [\
          null\
        ]\
      ]
    }'

    curl https://api.mistral.ai/v1/context/search-indexes/{index_name}/documents \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "documents": [\
        [\
          null\
        ]\
      ]
    }'

200

    {
      "accepted": 87,
      "rejected": 14,
      "results": [\
        {\
          "chunk_count": 56,\
          "document_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "position": 91\
        }\
      ]
    }

    {
      "accepted": 87,
      "rejected": 14,
      "results": [\
        {\
          "chunk_count": 56,\
          "document_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "position": 91\
        }\
      ]
    }

_Delete documents from a search index_

**DELETE** /v1/context/search-indexes/{index\_name}/documents

---

Deletes the given documents by id. Returns the ids actually removed and, in `missing`, any requested ids that were not present.

### Parameters

application/json

##### index\_name

\*string

### Request Body

application/json

##### document\_ids

\*array<string\>

200

Successful Response

##### deleted\_document\_ids

\*array<string\>

##### missing

\*array<string\>

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/context/search-indexes/{index_name}/documents \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "document_ids": [\
        "ipsum eiusmod"\
      ]
    }'

    curl https://api.mistral.ai/v1/context/search-indexes/{index_name}/documents \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "document_ids": [\
        "ipsum eiusmod"\
      ]
    }'

200

    {
      "deleted_document_ids": [\
        "ipsum eiusmod"\
      ],
      "missing": [\
        "consequat do"\
      ]
    }

    {
      "deleted_document_ids": [\
        "ipsum eiusmod"\
      ],
      "missing": [\
        "consequat do"\
      ]
    }

_Search an index_

**POST** /v1/context/search-indexes/{index\_name}/search

---

Runs an approximate-nearest-neighbor vector search over the index and returns matching chunks, closest-first.

### Parameters

application/json

##### index\_name

\*string

### Request Body

application/json

##### retriever

\*[KeywordRetriever](https://docs.mistral.ai/api/endpoint/beta/context/search_indexes#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever)
|[NearestNeighbourRetriever](https://docs.mistral.ai/api/endpoint/beta/context/search_indexes#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever)
|[RRFRetriever](https://docs.mistral.ai/api/endpoint/beta/context/search_indexes#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever)

200

Successful Response

##### hits

\*[array](https://docs.mistral.ai/api/endpoint/beta/context/search_indexes#operation-search_index_v1_context_search_indexes_index_name_search_post_responses_200_application-json_hits_searchhitresponse)
<[SearchHitResponse](https://docs.mistral.ai/api/endpoint/beta/context/search_indexes#operation-search_index_v1_context_search_indexes_index_name_search_post_responses_200_application-json_hits_searchhitresponse)
\>

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/context/search-indexes/{index_name}/search \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "retriever": {
        "query": "ipsum eiusmod"
      }
    }'

    curl https://api.mistral.ai/v1/context/search-indexes/{index_name}/search \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "retriever": {
        "query": "ipsum eiusmod"
      }
    }'

200

    {
      "hits": [\
        {\
          "chunk": {\
            "chunk_type": "ipsum eiusmod",\
            "content": "Example content.",\
            "end_offset": null,\
            "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
            "locator": "occaecat dolor sit",\
            "source_id": "nostrud",\
            "start_offset": null\
          },\
          "index_name": "aute aliqua aute commodo",\
          "score": 87\
        }\
      ]
    }

    {
      "hits": [\
        {\
          "chunk": {\
            "chunk_type": "ipsum eiusmod",\
            "content": "Example content.",\
            "end_offset": null,\
            "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
            "locator": "occaecat dolor sit",\
            "source_id": "nostrud",\
            "start_offset": null\
          },\
          "index_name": "aute aliqua aute commodo",\
          "score": 87\
        }\
      ]
    }

_Navigate to adjacent chunks_

**POST** /v1/context/search-indexes/{index\_name}/navigate

---

Returns the chunks adjacent to a position within a source, in reading order. NEXT fetches chunks at or after the end offset; PREVIOUS fetches chunks before the start offset. A 200 with an empty list means the source exists but no chunk falls in the requested direction; a 404 means the source has no chunks at all.

### Parameters

application/json

##### index\_name

\*string

### Request Body

application/json

##### content\_type

string

_Default Value:_ `"content"`

##### direction

\*"next"|"previous"

##### end\_offset

\*integer

##### source\_id

\*string

##### start\_offset

\*integer

##### top\_k

integer

_Default Value:_ `1`

200

Successful Response

##### chunks

\*[array](https://docs.mistral.ai/api/endpoint/beta/context/search_indexes#operation-navigate_index_v1_context_search_indexes_index_name_navigate_post_responses_200_application-json_chunks_navigationchunkresponse)
<[NavigationChunkResponse](https://docs.mistral.ai/api/endpoint/beta/context/search_indexes#operation-navigate_index_v1_context_search_indexes_index_name_navigate_post_responses_200_application-json_chunks_navigationchunkresponse)
\>

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/context/search-indexes/{index_name}/navigate \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "direction": "next",
      "end_offset": 87,
      "source_id": "ipsum eiusmod",
      "start_offset": 14
    }'

    curl https://api.mistral.ai/v1/context/search-indexes/{index_name}/navigate \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "direction": "next",
      "end_offset": 87,
      "source_id": "ipsum eiusmod",
      "start_offset": 14
    }'

200

    {
      "chunks": [\
        {\
          "chunk_type": "ipsum eiusmod",\
          "content": "Example content.",\
          "end_offset": null,\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "locator": "occaecat dolor sit",\
          "source_id": "nostrud",\
          "start_offset": null\
        }\
      ]
    }

    {
      "chunks": [\
        {\
          "chunk_type": "ipsum eiusmod",\
          "content": "Example content.",\
          "end_offset": null,\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "locator": "occaecat dolor sit",\
          "source_id": "nostrud",\
          "start_offset": null\
        }\
      ]
    }

_Read chunks within a span_

**POST** /v1/context/search-indexes/{index\_name}/read

---

Returns the chunks of a source whose span falls within \[start\_offset, end\_offset). Either bound may be omitted to leave that side open. A 200 with an empty list means the source exists but no chunk falls in the range; a 404 means the source has no chunks at all.\
\
### Parameters\
\
application/json\
\
##### index\_name\
\
\*string\
\
### Request Body\
\
application/json\
\
##### content\_type\
\
string\
\
_Default Value:_ `"content"`\
\
##### end\_offset\
\
integer|null\
\
##### source\_id\
\
\*string\
\
##### start\_offset\
\
integer|null\
\
##### top\_k\
\
integer\
\
_Default Value:_ `20`\
\
200\
\
Successful Response\
\
##### chunks\
\
\*[array](https://docs.mistral.ai/api/endpoint/beta/context/search_indexes#operation-read_index_v1_context_search_indexes_index_name_read_post_responses_200_application-json_chunks_navigationchunkresponse)\
<[NavigationChunkResponse](https://docs.mistral.ai/api/endpoint/beta/context/search_indexes#operation-read_index_v1_context_search_indexes_index_name_read_post_responses_200_application-json_chunks_navigationchunkresponse)\
\>\
\
#### Playground\
\
Test the endpoints **live**\
\
cURL\
\
    curl https://api.mistral.ai/v1/context/search-indexes/{index_name}/read \\
     -X POST \\
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \\
     -H 'Content-Type: application/json' \\
     -d '{\
      "source_id": "ipsum eiusmod"\
    }'\
\
    curl https://api.mistral.ai/v1/context/search-indexes/{index_name}/read \\
     -X POST \\
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \\
     -H 'Content-Type: application/json' \\
     -d '{\
      "source_id": "ipsum eiusmod"\
    }'\
\
200\
\
    {\
      "chunks": [\
        {\
          "chunk_type": "ipsum eiusmod",\
          "content": "Example content.",\
          "end_offset": null,\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "locator": "occaecat dolor sit",\
          "source_id": "nostrud",\
          "start_offset": null\
        }\
      ]\
    }\
\
    {\
      "chunks": [\
        {\
          "chunk_type": "ipsum eiusmod",\
          "content": "Example content.",\
          "end_offset": null,\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "locator": "occaecat dolor sit",\
          "source_id": "nostrud",\
          "start_offset": null\
        }\
      ]\
    }\
\
_Grep for a pattern within a source_\
\
**POST** /v1/context/search-indexes/{index\_name}/grep\
\
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------\
\
Lexical substring match within a single source, in reading order. PHRASE mode matches the pattern literally (whitespace-sensitive, case-insensitive); TERM mode requires every whitespace-split token present in any order. A 200 with an empty list means the source exists but no chunk matched; a 404 means the source has no chunks at all.\
\
### Parameters\
\
application/json\
\
##### index\_name\
\
\*string\
\
### Request Body\
\
application/json\
\
##### content\_type\
\
string\
\
_Default Value:_ `"content"`\
\
##### mode\
\
"phrase"|"term"\
\
##### pattern\
\
\*string\
\
##### source\_id\
\
\*string\
\
##### top\_k\
\
integer\
\
_Default Value:_ `5`\
\
200\
\
Successful Response\
\
##### chunks\
\
\*[array](https://docs.mistral.ai/api/endpoint/beta/context/search_indexes#operation-grep_index_v1_context_search_indexes_index_name_grep_post_responses_200_application-json_chunks_navigationchunkresponse)\
<[NavigationChunkResponse](https://docs.mistral.ai/api/endpoint/beta/context/search_indexes#operation-grep_index_v1_context_search_indexes_index_name_grep_post_responses_200_application-json_chunks_navigationchunkresponse)\
\>\
\
#### Playground\
\
Test the endpoints **live**\
\
cURL\
\
    curl https://api.mistral.ai/v1/context/search-indexes/{index_name}/grep \\
     -X POST \\
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \\
     -H 'Content-Type: application/json' \\
     -d '{\
      "pattern": "ipsum eiusmod",\
      "source_id": "consequat do"\
    }'\
\
    curl https://api.mistral.ai/v1/context/search-indexes/{index_name}/grep \\
     -X POST \\
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \\
     -H 'Content-Type: application/json' \\
     -d '{\
      "pattern": "ipsum eiusmod",\
      "source_id": "consequat do"\
    }'\
\
200\
\
    {\
      "chunks": [\
        {\
          "chunk_type": "ipsum eiusmod",\
          "content": "Example content.",\
          "end_offset": null,\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "locator": "occaecat dolor sit",\
          "source_id": "nostrud",\
          "start_offset": null\
        }\
      ]\
    }\
\
    {\
      "chunks": [\
        {\
          "chunk_type": "ipsum eiusmod",\
          "content": "Example content.",\
          "end_offset": null,\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "locator": "occaecat dolor sit",\
          "source_id": "nostrud",\
          "start_offset": null\
        }\
      ]\
    }\
\
_Get a single chunk by id_\
\
**GET** /v1/context/search-indexes/{index\_name}/chunks/{chunk\_id}\
\
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------\
\
Returns a single chunk by its canonical id. A 404 means no chunk with that id exists in the index.\
\
### Parameters\
\
application/json\
\
##### index\_name\
\
\*string\
\
##### chunk\_id\
\
\*string\
\
200\
\
Successful Response\
\
##### chunks\
\
\*[array](https://docs.mistral.ai/api/endpoint/beta/context/search_indexes#operation-get_chunk_index_v1_context_search_indexes_index_name_chunks_chunk_id_get_responses_200_application-json_chunks_navigationchunkresponse)\
<[NavigationChunkResponse](https://docs.mistral.ai/api/endpoint/beta/context/search_indexes#operation-get_chunk_index_v1_context_search_indexes_index_name_chunks_chunk_id_get_responses_200_application-json_chunks_navigationchunkresponse)\
\>\
\
#### Playground\
\
Test the endpoints **live**\
\
cURL\
\
    curl https://api.mistral.ai/v1/context/search-indexes/{index_name}/chunks/{chunk_id} \\
     -X GET \\
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'\
\
    curl https://api.mistral.ai/v1/context/search-indexes/{index_name}/chunks/{chunk_id} \\
     -X GET \\
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'\
\
200\
\
    {\
      "chunks": [\
        {\
          "chunk_type": "ipsum eiusmod",\
          "content": "Example content.",\
          "end_offset": null,\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "locator": "occaecat dolor sit",\
          "source_id": "nostrud",\
          "start_offset": null\
        }\
      ]\
    }\
\
    {\
      "chunks": [\
        {\
          "chunk_type": "ipsum eiusmod",\
          "content": "Example content.",\
          "end_offset": null,\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "locator": "occaecat dolor sit",\
          "source_id": "nostrud",\
          "start_offset": null\
        }\
      ]\
    }\
\
_Get search index Summary_\
\
**GET** /v1/context/search-indexes/{index\_name}/summary\_field/{language}\
\
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------\
\
Retrieve the summary field for a search index if it exists\
\
### Parameters\
\
application/json\
\
##### language\
\
\*"en"|"fr"|"es"|"de"|"it"|"pt\_br"|"pl"|"ar"|"nl"\
\
##### index\_name\
\
\*string\
\
200\
\
Successful Response\
\
##### content\
\
\*string\
\
##### status\
\
\*"handwritten"|"generated"|"generated\_confirmed"\
\
##### translated\
\
\*boolean\
\
#### Playground\
\
Test the endpoints **live**\
\
cURL\
\
    curl https://api.mistral.ai/v1/context/search-indexes/{index_name}/summary_field/{language} \\
     -X GET \\
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'\
\
    curl https://api.mistral.ai/v1/context/search-indexes/{index_name}/summary_field/{language} \\
     -X GET \\
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'\
\
200\
\
    {\
      "content": "Example content.",\
      "status": "handwritten",\
      "translated": false\
    }\
\
    {\
      "content": "Example content.",\
      "status": "handwritten",\
      "translated": false\
    }\
\
_Set search index Summary_\
\
**PUT** /v1/context/search-indexes/{index\_name}/summary\_field/{language}\
\
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------\
\
Update the summary field for a search index\
\
### Parameters\
\
application/json\
\
##### language\
\
\*"en"|"fr"|"es"|"de"|"it"|"pt\_br"|"pl"|"ar"|"nl"\
\
##### index\_name\
\
\*string\
\
### Request Body\
\
application/json\
\
##### content\
\
\*string\
\
##### status\
\
\*"handwritten"|"generated\_confirmed"\
\
##### translated\
\
\*boolean\
\
200\
\
Response Type\
\
any\
\
Successful Response\
\
#### Playground\
\
Test the endpoints **live**\
\
cURL\
\
    curl https://api.mistral.ai/v1/context/search-indexes/{index_name}/summary_field/{language} \\
     -X PUT \\
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \\
     -H 'Content-Type: application/json' \\
     -d '{\
      "content": "Example content.",\
      "status": "handwritten",\
      "translated": false\
    }'\
\
    curl https://api.mistral.ai/v1/context/search-indexes/{index_name}/summary_field/{language} \\
     -X PUT \\
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \\
     -H 'Content-Type: application/json' \\
     -d '{\
      "content": "Example content.",\
      "status": "handwritten",\
      "translated": false\
    }'\
\
200\
\
    null\
\
    null\
\
_Generate a summary field for a search index_\
\
**POST** /v1/context/search-indexes/{index\_name}/summary\_field/{language}\
\
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------\
\
Streams a summary for the search index in chunks of json.\
\
The first chunk contains metadata for the summary, the following contain chunks of 'content' that should be joined together to form a full summary.\
\
If force is true, regenerate the requested language even if a summary already exists.\
\
### Parameters\
\
application/json\
\
##### language\
\
\*"en"|"fr"|"es"|"de"|"it"|"pt\_br"|"pl"|"ar"|"nl"\
\
##### index\_name\
\
\*string\
\
##### force\
\
boolean\
\
Regenerate the summary even if one already exists for this language\
\
200\
\
Response Type\
\
jsonl<[SummaryMetadata](https://docs.mistral.ai/api/endpoint/beta/context/search_indexes#operation-generate_managed_index_summary_post_v1_context_search_indexes_index_name_summary_field_language_post_responses_summarymetadata)\
|[SummaryChunk](https://docs.mistral.ai/api/endpoint/beta/context/search_indexes#operation-generate_managed_index_summary_post_v1_context_search_indexes_index_name_summary_field_language_post_responses_summarychunk)\
|[SummaryError](https://docs.mistral.ai/api/endpoint/beta/context/search_indexes#operation-generate_managed_index_summary_post_v1_context_search_indexes_index_name_summary_field_language_post_responses_summaryerror)\
\>\
\
Successful Response\
\
#### SummaryMetadata\
\
{object}\
\
#### SummaryChunk\
\
{object}\
\
#### SummaryError\
\
{object}\
\
#### Playground\
\
Test the endpoints **live**\
\
cURL\
\
    curl https://api.mistral.ai/v1/context/search-indexes/{index_name}/summary_field/{language} \\
     -X POST \\
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \\
     -H 'Content-Type: application/json'\
\
    curl https://api.mistral.ai/v1/context/search-indexes/{index_name}/summary_field/{language} \\
     -X POST \\
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \\
     -H 'Content-Type: application/json'\
\
200\
\
    "{}"\
\
    "{}"
