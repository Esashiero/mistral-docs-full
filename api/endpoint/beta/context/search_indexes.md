# Beta Context Search Indexes

Source: /api/endpoint/beta/context/search_indexes

> (beta) Context - Search Indexes API.

## Beta Context Search Indexes Endpoints

(beta) Context - Search Indexes API.

### <b>GET</b> /v1/context/search-indexes \{#operation-list_indexes_v1_context_search_indexes_get\}

_List managed indexes_

Lists all managed search indexes for the current workspace.

cURL

```curl
curl https://api.mistral.ai/v1/context/search-indexes \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-list_indexes_v1_context_search_indexes_get_parameters\}

###### page_size \{#operation-list_indexes_v1_context_search_indexes_get_parameters_page_size\}

Maximum number of indexes to return

###### page_token \{#operation-list_indexes_v1_context_search_indexes_get_parameters_page_token\}

Cursor returned as next_page_token by the previous page

###### name \{#operation-list_indexes_v1_context_search_indexes_get_parameters_name\}

Case-insensitive substring to match against index names

###### status \{#operation-list_indexes_v1_context_search_indexes_get_parameters_status\}

Status to match

###### creator_id \{#operation-list_indexes_v1_context_search_indexes_get_parameters_creator_id\}

Creator ID to match

#### Responses Examples \{#operation-list_indexes_v1_context_search_indexes_get_responses-examples\}

200

```json
{
  "data": [
    {
      "config": {
        "embedding": {
          "dimensions": 87,
          "name": "ipsum eiusmod"
        }
      },
      "creator_id": "consequat do",
      "id": "reprehenderit ut dolore",
      "name": "occaecat dolor sit",
      "schema": {},
      "status": "provisioning"
    }
  ]
}
```

#### Responses \{#operation-list_indexes_v1_context_search_indexes_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data\}

##### ManagedIndexResponse \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse\}

Wire representation of a managed index (decoupled from the domain model).

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### config \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_config\}

##### ManagedIndexConfig \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_config_managedindexconfig\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### embedding \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_config_managedindexconfig_embedding\}

##### MistralEmbeddingModel \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_config_managedindexconfig_embedding_mistralembeddingmodel\}

###### dimensions \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_config_managedindexconfig_embedding_mistralembeddingmodel_dimensions\}

###### distance_metric \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_config_managedindexconfig_embedding_mistralembeddingmodel_distance_metric\}

###### dtype \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_config_managedindexconfig_embedding_mistralembeddingmodel_dtype\}

###### name \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_config_managedindexconfig_embedding_mistralembeddingmodel_name\}

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_config_managedindexconfig_embedding_mistralembeddingmodel_type\}

_Default Value:_ `"mistral"`

##### CustomEmbeddingModel \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_config_managedindexconfig_embedding_customembeddingmodel\}

###### dimensions \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_config_managedindexconfig_embedding_customembeddingmodel_dimensions\}

###### distance_metric \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_config_managedindexconfig_embedding_customembeddingmodel_distance_metric\}

###### dtype \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_config_managedindexconfig_embedding_customembeddingmodel_dtype\}

###### name \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_config_managedindexconfig_embedding_customembeddingmodel_name\}

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_config_managedindexconfig_embedding_customembeddingmodel_type\}

_Default Value:_ `"custom"`

###### created_at \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_created_at\}

###### creator_id \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_creator_id\}

###### id \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_id\}

###### modified_at \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_modified_at\}

###### name \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_name\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### schema \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema\}

##### ManagedIndexFields \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### chunk_fields \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields\}

##### TextFieldDefinition \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_textfielddefinition\}

###### default \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_textfielddefinition_default\}

###### indexed \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_textfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_textfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_textfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_textfielddefinition_type\}

_Default Value:_ `"text"`

##### KeywordFieldDefinition \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_keywordfielddefinition\}

###### default \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_keywordfielddefinition_default\}

###### indexed \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_keywordfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_keywordfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_keywordfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_keywordfielddefinition_type\}

_Default Value:_ `"keyword"`

##### IntFieldDefinition \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_intfielddefinition\}

###### default \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_intfielddefinition_default\}

###### indexed \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_intfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_intfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_intfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_intfielddefinition_type\}

_Default Value:_ `"int"`

##### LongFieldDefinition \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_longfielddefinition\}

###### default \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_longfielddefinition_default\}

###### indexed \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_longfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_longfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_longfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_longfielddefinition_type\}

_Default Value:_ `"long"`

##### FloatFieldDefinition \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_floatfielddefinition\}

###### default \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_floatfielddefinition_default\}

###### indexed \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_floatfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_floatfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_floatfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_floatfielddefinition_type\}

_Default Value:_ `"float"`

##### BoolFieldDefinition \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_boolfielddefinition\}

###### default \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_boolfielddefinition_default\}

###### indexed \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_boolfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_boolfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_boolfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_boolfielddefinition_type\}

_Default Value:_ `"bool"`

##### TimestampFieldDefinition \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_timestampfielddefinition\}

###### default \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_timestampfielddefinition_default\}

###### indexed \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_timestampfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_timestampfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_timestampfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_timestampfielddefinition_type\}

_Default Value:_ `"timestamp"`

##### JsonFieldDefinition \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_jsonfielddefinition\}

###### default \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_jsonfielddefinition_default\}

###### indexed \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_jsonfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_jsonfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_jsonfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_jsonfielddefinition_type\}

_Default Value:_ `"json"`

##### DenseVectorFieldDefinition \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_densevectorfielddefinition\}

###### default \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_densevectorfielddefinition_default\}

###### indexed \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_densevectorfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_densevectorfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_densevectorfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_densevectorfielddefinition_type\}

_Default Value:_ `"dense_vector"`

##### TextArrayFieldDefinition \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_textarrayfielddefinition\}

###### default \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_textarrayfielddefinition_default\}

###### indexed \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_textarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_textarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_textarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_textarrayfielddefinition_type\}

_Default Value:_ `"text[]"`

##### KeywordArrayFieldDefinition \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition\}

###### default \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition_default\}

###### indexed \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition_type\}

_Default Value:_ `"keyword[]"`

##### IntArrayFieldDefinition \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_intarrayfielddefinition\}

###### default \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_intarrayfielddefinition_default\}

###### indexed \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_intarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_intarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_intarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_intarrayfielddefinition_type\}

_Default Value:_ `"int[]"`

##### LongArrayFieldDefinition \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_longarrayfielddefinition\}

###### default \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_longarrayfielddefinition_default\}

###### indexed \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_longarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_longarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_longarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_longarrayfielddefinition_type\}

_Default Value:_ `"long[]"`

##### FloatArrayFieldDefinition \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_floatarrayfielddefinition\}

###### default \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_floatarrayfielddefinition_default\}

###### indexed \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_floatarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_floatarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_floatarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_floatarrayfielddefinition_type\}

_Default Value:_ `"float[]"`

##### BoolArrayFieldDefinition \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_boolarrayfielddefinition\}

###### default \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_boolarrayfielddefinition_default\}

###### indexed \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_boolarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_boolarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_boolarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_boolarrayfielddefinition_type\}

_Default Value:_ `"bool[]"`

##### TimestampArrayFieldDefinition \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition\}

###### default \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition_default\}

###### indexed \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition_type\}

_Default Value:_ `"timestamp[]"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### document_fields \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields\}

##### TextFieldDefinition \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_textfielddefinition\}

###### default \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_textfielddefinition_default\}

###### indexed \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_textfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_textfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_textfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_textfielddefinition_type\}

_Default Value:_ `"text"`

##### KeywordFieldDefinition \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_keywordfielddefinition\}

###### default \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_keywordfielddefinition_default\}

###### indexed \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_keywordfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_keywordfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_keywordfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_keywordfielddefinition_type\}

_Default Value:_ `"keyword"`

##### IntFieldDefinition \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_intfielddefinition\}

###### default \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_intfielddefinition_default\}

###### indexed \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_intfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_intfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_intfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_intfielddefinition_type\}

_Default Value:_ `"int"`

##### LongFieldDefinition \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_longfielddefinition\}

###### default \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_longfielddefinition_default\}

###### indexed \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_longfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_longfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_longfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_longfielddefinition_type\}

_Default Value:_ `"long"`

##### FloatFieldDefinition \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_floatfielddefinition\}

###### default \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_floatfielddefinition_default\}

###### indexed \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_floatfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_floatfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_floatfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_floatfielddefinition_type\}

_Default Value:_ `"float"`

##### BoolFieldDefinition \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_boolfielddefinition\}

###### default \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_boolfielddefinition_default\}

###### indexed \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_boolfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_boolfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_boolfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_boolfielddefinition_type\}

_Default Value:_ `"bool"`

##### TimestampFieldDefinition \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_timestampfielddefinition\}

###### default \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_timestampfielddefinition_default\}

###### indexed \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_timestampfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_timestampfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_timestampfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_timestampfielddefinition_type\}

_Default Value:_ `"timestamp"`

##### JsonFieldDefinition \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_jsonfielddefinition\}

###### default \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_jsonfielddefinition_default\}

###### indexed \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_jsonfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_jsonfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_jsonfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_jsonfielddefinition_type\}

_Default Value:_ `"json"`

##### DenseVectorFieldDefinition \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_densevectorfielddefinition\}

###### default \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_densevectorfielddefinition_default\}

###### indexed \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_densevectorfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_densevectorfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_densevectorfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_densevectorfielddefinition_type\}

_Default Value:_ `"dense_vector"`

##### TextArrayFieldDefinition \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_textarrayfielddefinition\}

###### default \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_textarrayfielddefinition_default\}

###### indexed \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_textarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_textarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_textarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_textarrayfielddefinition_type\}

_Default Value:_ `"text[]"`

##### KeywordArrayFieldDefinition \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_keywordarrayfielddefinition\}

###### default \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_keywordarrayfielddefinition_default\}

###### indexed \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_keywordarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_keywordarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_keywordarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_keywordarrayfielddefinition_type\}

_Default Value:_ `"keyword[]"`

##### IntArrayFieldDefinition \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_intarrayfielddefinition\}

###### default \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_intarrayfielddefinition_default\}

###### indexed \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_intarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_intarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_intarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_intarrayfielddefinition_type\}

_Default Value:_ `"int[]"`

##### LongArrayFieldDefinition \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_longarrayfielddefinition\}

###### default \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_longarrayfielddefinition_default\}

###### indexed \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_longarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_longarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_longarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_longarrayfielddefinition_type\}

_Default Value:_ `"long[]"`

##### FloatArrayFieldDefinition \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_floatarrayfielddefinition\}

###### default \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_floatarrayfielddefinition_default\}

###### indexed \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_floatarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_floatarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_floatarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_floatarrayfielddefinition_type\}

_Default Value:_ `"float[]"`

##### BoolArrayFieldDefinition \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_boolarrayfielddefinition\}

###### default \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_boolarrayfielddefinition_default\}

###### indexed \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_boolarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_boolarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_boolarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_boolarrayfielddefinition_type\}

_Default Value:_ `"bool[]"`

##### TimestampArrayFieldDefinition \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_timestamparrayfielddefinition\}

###### default \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_timestamparrayfielddefinition_default\}

###### indexed \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_timestamparrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_timestamparrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_timestamparrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_schema_managedindexfields_document_fields_timestamparrayfielddefinition_type\}

_Default Value:_ `"timestamp[]"`

###### status \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_status\}

Lifecycle of an index. Derived, not stored -- see ``managed_index_from_row``.

###### status_message \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_data_managedindexresponse_status_message\}

###### next_page_token \{#operation-list_indexes_v1_context_search_indexes_get_responses_200_application-json_next_page_token\}

### <b>POST</b> /v1/context/search-indexes \{#operation-create_index_v1_context_search_indexes_post\}

_Create a managed index_

Reserves a managed search index and starts asynchronous backing-table provisioning. Poll the returned Location until status is ready or failed.

cURL

```curl
curl https://api.mistral.ai/v1/context/search-indexes \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "config": {
    "embedding": {
      "dimensions": 87,
      "name": "ipsum eiusmod"
    }
  },
  "name": "consequat do"
}'
```

#### Request Example \{#operation-create_index_v1_context_search_indexes_post_request-examples\}

```json
{
  "config": {
    "embedding": {
      "dimensions": 87,
      "name": "ipsum eiusmod"
    }
  },
  "name": "consequat do"
}
```

#### Request Body \{#operation-create_index_v1_context_search_indexes_post_request\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### config \{#operation-create_index_v1_context_search_indexes_post_request_config\}

##### ManagedIndexConfig \{#operation-create_index_v1_context_search_indexes_post_request_config_managedindexconfig\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### embedding \{#operation-create_index_v1_context_search_indexes_post_request_config_managedindexconfig_embedding\}

##### MistralEmbeddingModel \{#operation-create_index_v1_context_search_indexes_post_request_config_managedindexconfig_embedding_mistralembeddingmodel\}

###### dimensions \{#operation-create_index_v1_context_search_indexes_post_request_config_managedindexconfig_embedding_mistralembeddingmodel_dimensions\}

###### distance_metric \{#operation-create_index_v1_context_search_indexes_post_request_config_managedindexconfig_embedding_mistralembeddingmodel_distance_metric\}

###### dtype \{#operation-create_index_v1_context_search_indexes_post_request_config_managedindexconfig_embedding_mistralembeddingmodel_dtype\}

###### name \{#operation-create_index_v1_context_search_indexes_post_request_config_managedindexconfig_embedding_mistralembeddingmodel_name\}

###### type \{#operation-create_index_v1_context_search_indexes_post_request_config_managedindexconfig_embedding_mistralembeddingmodel_type\}

_Default Value:_ `"mistral"`

##### CustomEmbeddingModel \{#operation-create_index_v1_context_search_indexes_post_request_config_managedindexconfig_embedding_customembeddingmodel\}

###### dimensions \{#operation-create_index_v1_context_search_indexes_post_request_config_managedindexconfig_embedding_customembeddingmodel_dimensions\}

###### distance_metric \{#operation-create_index_v1_context_search_indexes_post_request_config_managedindexconfig_embedding_customembeddingmodel_distance_metric\}

###### dtype \{#operation-create_index_v1_context_search_indexes_post_request_config_managedindexconfig_embedding_customembeddingmodel_dtype\}

###### name \{#operation-create_index_v1_context_search_indexes_post_request_config_managedindexconfig_embedding_customembeddingmodel_name\}

###### type \{#operation-create_index_v1_context_search_indexes_post_request_config_managedindexconfig_embedding_customembeddingmodel_type\}

_Default Value:_ `"custom"`

###### name \{#operation-create_index_v1_context_search_indexes_post_request_name\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### schema \{#operation-create_index_v1_context_search_indexes_post_request_schema\}

##### ManagedIndexFields \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### chunk_fields \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields\}

##### TextFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_textfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_textfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_textfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_textfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_textfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_textfielddefinition_type\}

_Default Value:_ `"text"`

##### KeywordFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_keywordfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_keywordfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_keywordfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_keywordfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_keywordfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_keywordfielddefinition_type\}

_Default Value:_ `"keyword"`

##### IntFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_intfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_intfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_intfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_intfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_intfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_intfielddefinition_type\}

_Default Value:_ `"int"`

##### LongFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_longfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_longfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_longfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_longfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_longfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_longfielddefinition_type\}

_Default Value:_ `"long"`

##### FloatFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_floatfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_floatfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_floatfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_floatfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_floatfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_floatfielddefinition_type\}

_Default Value:_ `"float"`

##### BoolFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_boolfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_boolfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_boolfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_boolfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_boolfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_boolfielddefinition_type\}

_Default Value:_ `"bool"`

##### TimestampFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_timestampfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_timestampfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_timestampfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_timestampfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_timestampfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_timestampfielddefinition_type\}

_Default Value:_ `"timestamp"`

##### JsonFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_jsonfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_jsonfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_jsonfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_jsonfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_jsonfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_jsonfielddefinition_type\}

_Default Value:_ `"json"`

##### DenseVectorFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_densevectorfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_densevectorfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_densevectorfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_densevectorfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_densevectorfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_densevectorfielddefinition_type\}

_Default Value:_ `"dense_vector"`

##### TextArrayFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_textarrayfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_textarrayfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_textarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_textarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_textarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_textarrayfielddefinition_type\}

_Default Value:_ `"text[]"`

##### KeywordArrayFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition_type\}

_Default Value:_ `"keyword[]"`

##### IntArrayFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_intarrayfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_intarrayfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_intarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_intarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_intarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_intarrayfielddefinition_type\}

_Default Value:_ `"int[]"`

##### LongArrayFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_longarrayfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_longarrayfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_longarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_longarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_longarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_longarrayfielddefinition_type\}

_Default Value:_ `"long[]"`

##### FloatArrayFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_floatarrayfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_floatarrayfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_floatarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_floatarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_floatarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_floatarrayfielddefinition_type\}

_Default Value:_ `"float[]"`

##### BoolArrayFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_boolarrayfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_boolarrayfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_boolarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_boolarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_boolarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_boolarrayfielddefinition_type\}

_Default Value:_ `"bool[]"`

##### TimestampArrayFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition_type\}

_Default Value:_ `"timestamp[]"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### document_fields \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields\}

##### TextFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_textfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_textfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_textfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_textfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_textfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_textfielddefinition_type\}

_Default Value:_ `"text"`

##### KeywordFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_keywordfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_keywordfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_keywordfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_keywordfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_keywordfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_keywordfielddefinition_type\}

_Default Value:_ `"keyword"`

##### IntFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_intfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_intfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_intfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_intfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_intfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_intfielddefinition_type\}

_Default Value:_ `"int"`

##### LongFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_longfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_longfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_longfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_longfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_longfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_longfielddefinition_type\}

_Default Value:_ `"long"`

##### FloatFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_floatfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_floatfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_floatfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_floatfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_floatfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_floatfielddefinition_type\}

_Default Value:_ `"float"`

##### BoolFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_boolfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_boolfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_boolfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_boolfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_boolfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_boolfielddefinition_type\}

_Default Value:_ `"bool"`

##### TimestampFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_timestampfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_timestampfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_timestampfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_timestampfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_timestampfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_timestampfielddefinition_type\}

_Default Value:_ `"timestamp"`

##### JsonFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_jsonfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_jsonfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_jsonfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_jsonfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_jsonfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_jsonfielddefinition_type\}

_Default Value:_ `"json"`

##### DenseVectorFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_densevectorfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_densevectorfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_densevectorfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_densevectorfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_densevectorfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_densevectorfielddefinition_type\}

_Default Value:_ `"dense_vector"`

##### TextArrayFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_textarrayfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_textarrayfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_textarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_textarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_textarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_textarrayfielddefinition_type\}

_Default Value:_ `"text[]"`

##### KeywordArrayFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_keywordarrayfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_keywordarrayfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_keywordarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_keywordarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_keywordarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_keywordarrayfielddefinition_type\}

_Default Value:_ `"keyword[]"`

##### IntArrayFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_intarrayfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_intarrayfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_intarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_intarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_intarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_intarrayfielddefinition_type\}

_Default Value:_ `"int[]"`

##### LongArrayFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_longarrayfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_longarrayfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_longarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_longarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_longarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_longarrayfielddefinition_type\}

_Default Value:_ `"long[]"`

##### FloatArrayFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_floatarrayfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_floatarrayfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_floatarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_floatarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_floatarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_floatarrayfielddefinition_type\}

_Default Value:_ `"float[]"`

##### BoolArrayFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_boolarrayfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_boolarrayfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_boolarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_boolarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_boolarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_boolarrayfielddefinition_type\}

_Default Value:_ `"bool[]"`

##### TimestampArrayFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_timestamparrayfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_timestamparrayfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_timestamparrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_timestamparrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_timestamparrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_request_schema_managedindexfields_document_fields_timestamparrayfielddefinition_type\}

_Default Value:_ `"timestamp[]"`

#### Responses Examples \{#operation-create_index_v1_context_search_indexes_post_responses-examples\}

202

```json
{
  "config": {
    "embedding": {
      "dimensions": 87,
      "name": "ipsum eiusmod"
    }
  },
  "creator_id": "consequat do",
  "id": "reprehenderit ut dolore",
  "name": "occaecat dolor sit",
  "schema": {},
  "status": "provisioning"
}
```

#### Server-Side Events \{#operation-create_index_v1_context_search_indexes_post_responses\}

202

Index reserved and queued for provisioning

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### config \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_config\}

##### ManagedIndexConfig \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_config_managedindexconfig\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### embedding \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_config_managedindexconfig_embedding\}

##### MistralEmbeddingModel \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_config_managedindexconfig_embedding_mistralembeddingmodel\}

###### dimensions \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_config_managedindexconfig_embedding_mistralembeddingmodel_dimensions\}

###### distance_metric \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_config_managedindexconfig_embedding_mistralembeddingmodel_distance_metric\}

###### dtype \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_config_managedindexconfig_embedding_mistralembeddingmodel_dtype\}

###### name \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_config_managedindexconfig_embedding_mistralembeddingmodel_name\}

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_config_managedindexconfig_embedding_mistralembeddingmodel_type\}

_Default Value:_ `"mistral"`

##### CustomEmbeddingModel \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_config_managedindexconfig_embedding_customembeddingmodel\}

###### dimensions \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_config_managedindexconfig_embedding_customembeddingmodel_dimensions\}

###### distance_metric \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_config_managedindexconfig_embedding_customembeddingmodel_distance_metric\}

###### dtype \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_config_managedindexconfig_embedding_customembeddingmodel_dtype\}

###### name \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_config_managedindexconfig_embedding_customembeddingmodel_name\}

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_config_managedindexconfig_embedding_customembeddingmodel_type\}

_Default Value:_ `"custom"`

###### created_at \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_created_at\}

###### creator_id \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_creator_id\}

###### id \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_id\}

###### modified_at \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_modified_at\}

###### name \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_name\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### schema \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema\}

##### ManagedIndexFields \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### chunk_fields \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields\}

##### TextFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_textfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_textfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_textfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_textfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_textfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_textfielddefinition_type\}

_Default Value:_ `"text"`

##### KeywordFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_keywordfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_keywordfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_keywordfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_keywordfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_keywordfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_keywordfielddefinition_type\}

_Default Value:_ `"keyword"`

##### IntFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_intfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_intfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_intfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_intfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_intfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_intfielddefinition_type\}

_Default Value:_ `"int"`

##### LongFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_longfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_longfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_longfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_longfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_longfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_longfielddefinition_type\}

_Default Value:_ `"long"`

##### FloatFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_floatfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_floatfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_floatfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_floatfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_floatfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_floatfielddefinition_type\}

_Default Value:_ `"float"`

##### BoolFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_boolfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_boolfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_boolfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_boolfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_boolfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_boolfielddefinition_type\}

_Default Value:_ `"bool"`

##### TimestampFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_timestampfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_timestampfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_timestampfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_timestampfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_timestampfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_timestampfielddefinition_type\}

_Default Value:_ `"timestamp"`

##### JsonFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_jsonfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_jsonfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_jsonfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_jsonfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_jsonfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_jsonfielddefinition_type\}

_Default Value:_ `"json"`

##### DenseVectorFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_densevectorfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_densevectorfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_densevectorfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_densevectorfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_densevectorfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_densevectorfielddefinition_type\}

_Default Value:_ `"dense_vector"`

##### TextArrayFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_textarrayfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_textarrayfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_textarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_textarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_textarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_textarrayfielddefinition_type\}

_Default Value:_ `"text[]"`

##### KeywordArrayFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition_type\}

_Default Value:_ `"keyword[]"`

##### IntArrayFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_intarrayfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_intarrayfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_intarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_intarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_intarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_intarrayfielddefinition_type\}

_Default Value:_ `"int[]"`

##### LongArrayFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_longarrayfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_longarrayfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_longarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_longarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_longarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_longarrayfielddefinition_type\}

_Default Value:_ `"long[]"`

##### FloatArrayFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_floatarrayfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_floatarrayfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_floatarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_floatarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_floatarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_floatarrayfielddefinition_type\}

_Default Value:_ `"float[]"`

##### BoolArrayFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_boolarrayfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_boolarrayfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_boolarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_boolarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_boolarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_boolarrayfielddefinition_type\}

_Default Value:_ `"bool[]"`

##### TimestampArrayFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition_type\}

_Default Value:_ `"timestamp[]"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### document_fields \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields\}

##### TextFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_textfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_textfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_textfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_textfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_textfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_textfielddefinition_type\}

_Default Value:_ `"text"`

##### KeywordFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_keywordfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_keywordfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_keywordfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_keywordfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_keywordfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_keywordfielddefinition_type\}

_Default Value:_ `"keyword"`

##### IntFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_intfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_intfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_intfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_intfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_intfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_intfielddefinition_type\}

_Default Value:_ `"int"`

##### LongFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_longfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_longfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_longfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_longfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_longfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_longfielddefinition_type\}

_Default Value:_ `"long"`

##### FloatFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_floatfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_floatfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_floatfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_floatfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_floatfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_floatfielddefinition_type\}

_Default Value:_ `"float"`

##### BoolFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_boolfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_boolfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_boolfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_boolfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_boolfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_boolfielddefinition_type\}

_Default Value:_ `"bool"`

##### TimestampFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_timestampfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_timestampfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_timestampfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_timestampfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_timestampfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_timestampfielddefinition_type\}

_Default Value:_ `"timestamp"`

##### JsonFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_jsonfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_jsonfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_jsonfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_jsonfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_jsonfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_jsonfielddefinition_type\}

_Default Value:_ `"json"`

##### DenseVectorFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_densevectorfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_densevectorfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_densevectorfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_densevectorfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_densevectorfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_densevectorfielddefinition_type\}

_Default Value:_ `"dense_vector"`

##### TextArrayFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_textarrayfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_textarrayfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_textarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_textarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_textarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_textarrayfielddefinition_type\}

_Default Value:_ `"text[]"`

##### KeywordArrayFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_keywordarrayfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_keywordarrayfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_keywordarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_keywordarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_keywordarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_keywordarrayfielddefinition_type\}

_Default Value:_ `"keyword[]"`

##### IntArrayFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_intarrayfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_intarrayfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_intarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_intarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_intarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_intarrayfielddefinition_type\}

_Default Value:_ `"int[]"`

##### LongArrayFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_longarrayfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_longarrayfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_longarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_longarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_longarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_longarrayfielddefinition_type\}

_Default Value:_ `"long[]"`

##### FloatArrayFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_floatarrayfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_floatarrayfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_floatarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_floatarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_floatarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_floatarrayfielddefinition_type\}

_Default Value:_ `"float[]"`

##### BoolArrayFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_boolarrayfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_boolarrayfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_boolarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_boolarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_boolarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_boolarrayfielddefinition_type\}

_Default Value:_ `"bool[]"`

##### TimestampArrayFieldDefinition \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_timestamparrayfielddefinition\}

###### default \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_timestamparrayfielddefinition_default\}

###### indexed \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_timestamparrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_timestamparrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_timestamparrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_schema_managedindexfields_document_fields_timestamparrayfielddefinition_type\}

_Default Value:_ `"timestamp[]"`

###### status \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_status\}

Lifecycle of an index. Derived, not stored -- see ``managed_index_from_row``.

###### status_message \{#operation-create_index_v1_context_search_indexes_post_responses_202_application-json_status_message\}

### <b>GET</b> /v1/context/search-indexes/\{index\_name\} \{#operation-get_index_v1_context_search_indexes_index_name_get\}

_Get a managed index_

Returns the managed search index with the given name.

cURL

```curl
curl https://api.mistral.ai/v1/context/search-indexes/{index_name} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_index_v1_context_search_indexes_index_name_get_parameters\}

###### index_name \{#operation-get_index_v1_context_search_indexes_index_name_get_parameters_index_name\}

#### Responses Examples \{#operation-get_index_v1_context_search_indexes_index_name_get_responses-examples\}

200

```json
{
  "config": {
    "embedding": {
      "dimensions": 87,
      "name": "ipsum eiusmod"
    }
  },
  "creator_id": "consequat do",
  "id": "reprehenderit ut dolore",
  "name": "occaecat dolor sit",
  "schema": {},
  "status": "provisioning"
}
```

#### Responses \{#operation-get_index_v1_context_search_indexes_index_name_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### config \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_config\}

##### ManagedIndexConfig \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_config_managedindexconfig\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### embedding \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_config_managedindexconfig_embedding\}

##### MistralEmbeddingModel \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_config_managedindexconfig_embedding_mistralembeddingmodel\}

###### dimensions \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_config_managedindexconfig_embedding_mistralembeddingmodel_dimensions\}

###### distance_metric \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_config_managedindexconfig_embedding_mistralembeddingmodel_distance_metric\}

###### dtype \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_config_managedindexconfig_embedding_mistralembeddingmodel_dtype\}

###### name \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_config_managedindexconfig_embedding_mistralembeddingmodel_name\}

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_config_managedindexconfig_embedding_mistralembeddingmodel_type\}

_Default Value:_ `"mistral"`

##### CustomEmbeddingModel \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_config_managedindexconfig_embedding_customembeddingmodel\}

###### dimensions \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_config_managedindexconfig_embedding_customembeddingmodel_dimensions\}

###### distance_metric \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_config_managedindexconfig_embedding_customembeddingmodel_distance_metric\}

###### dtype \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_config_managedindexconfig_embedding_customembeddingmodel_dtype\}

###### name \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_config_managedindexconfig_embedding_customembeddingmodel_name\}

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_config_managedindexconfig_embedding_customembeddingmodel_type\}

_Default Value:_ `"custom"`

###### created_at \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_created_at\}

###### creator_id \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_creator_id\}

###### id \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_id\}

###### modified_at \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_modified_at\}

###### name \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_name\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### schema \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema\}

##### ManagedIndexFields \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### chunk_fields \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields\}

##### TextFieldDefinition \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_textfielddefinition\}

###### default \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_textfielddefinition_default\}

###### indexed \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_textfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_textfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_textfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_textfielddefinition_type\}

_Default Value:_ `"text"`

##### KeywordFieldDefinition \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_keywordfielddefinition\}

###### default \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_keywordfielddefinition_default\}

###### indexed \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_keywordfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_keywordfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_keywordfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_keywordfielddefinition_type\}

_Default Value:_ `"keyword"`

##### IntFieldDefinition \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_intfielddefinition\}

###### default \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_intfielddefinition_default\}

###### indexed \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_intfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_intfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_intfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_intfielddefinition_type\}

_Default Value:_ `"int"`

##### LongFieldDefinition \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_longfielddefinition\}

###### default \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_longfielddefinition_default\}

###### indexed \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_longfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_longfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_longfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_longfielddefinition_type\}

_Default Value:_ `"long"`

##### FloatFieldDefinition \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_floatfielddefinition\}

###### default \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_floatfielddefinition_default\}

###### indexed \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_floatfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_floatfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_floatfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_floatfielddefinition_type\}

_Default Value:_ `"float"`

##### BoolFieldDefinition \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_boolfielddefinition\}

###### default \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_boolfielddefinition_default\}

###### indexed \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_boolfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_boolfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_boolfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_boolfielddefinition_type\}

_Default Value:_ `"bool"`

##### TimestampFieldDefinition \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_timestampfielddefinition\}

###### default \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_timestampfielddefinition_default\}

###### indexed \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_timestampfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_timestampfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_timestampfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_timestampfielddefinition_type\}

_Default Value:_ `"timestamp"`

##### JsonFieldDefinition \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_jsonfielddefinition\}

###### default \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_jsonfielddefinition_default\}

###### indexed \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_jsonfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_jsonfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_jsonfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_jsonfielddefinition_type\}

_Default Value:_ `"json"`

##### DenseVectorFieldDefinition \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_densevectorfielddefinition\}

###### default \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_densevectorfielddefinition_default\}

###### indexed \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_densevectorfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_densevectorfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_densevectorfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_densevectorfielddefinition_type\}

_Default Value:_ `"dense_vector"`

##### TextArrayFieldDefinition \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_textarrayfielddefinition\}

###### default \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_textarrayfielddefinition_default\}

###### indexed \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_textarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_textarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_textarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_textarrayfielddefinition_type\}

_Default Value:_ `"text[]"`

##### KeywordArrayFieldDefinition \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition\}

###### default \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition_default\}

###### indexed \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition_type\}

_Default Value:_ `"keyword[]"`

##### IntArrayFieldDefinition \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_intarrayfielddefinition\}

###### default \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_intarrayfielddefinition_default\}

###### indexed \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_intarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_intarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_intarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_intarrayfielddefinition_type\}

_Default Value:_ `"int[]"`

##### LongArrayFieldDefinition \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_longarrayfielddefinition\}

###### default \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_longarrayfielddefinition_default\}

###### indexed \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_longarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_longarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_longarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_longarrayfielddefinition_type\}

_Default Value:_ `"long[]"`

##### FloatArrayFieldDefinition \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_floatarrayfielddefinition\}

###### default \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_floatarrayfielddefinition_default\}

###### indexed \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_floatarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_floatarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_floatarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_floatarrayfielddefinition_type\}

_Default Value:_ `"float[]"`

##### BoolArrayFieldDefinition \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_boolarrayfielddefinition\}

###### default \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_boolarrayfielddefinition_default\}

###### indexed \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_boolarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_boolarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_boolarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_boolarrayfielddefinition_type\}

_Default Value:_ `"bool[]"`

##### TimestampArrayFieldDefinition \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition\}

###### default \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition_default\}

###### indexed \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition_type\}

_Default Value:_ `"timestamp[]"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### document_fields \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields\}

##### TextFieldDefinition \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_textfielddefinition\}

###### default \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_textfielddefinition_default\}

###### indexed \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_textfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_textfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_textfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_textfielddefinition_type\}

_Default Value:_ `"text"`

##### KeywordFieldDefinition \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_keywordfielddefinition\}

###### default \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_keywordfielddefinition_default\}

###### indexed \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_keywordfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_keywordfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_keywordfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_keywordfielddefinition_type\}

_Default Value:_ `"keyword"`

##### IntFieldDefinition \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_intfielddefinition\}

###### default \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_intfielddefinition_default\}

###### indexed \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_intfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_intfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_intfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_intfielddefinition_type\}

_Default Value:_ `"int"`

##### LongFieldDefinition \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_longfielddefinition\}

###### default \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_longfielddefinition_default\}

###### indexed \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_longfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_longfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_longfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_longfielddefinition_type\}

_Default Value:_ `"long"`

##### FloatFieldDefinition \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_floatfielddefinition\}

###### default \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_floatfielddefinition_default\}

###### indexed \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_floatfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_floatfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_floatfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_floatfielddefinition_type\}

_Default Value:_ `"float"`

##### BoolFieldDefinition \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_boolfielddefinition\}

###### default \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_boolfielddefinition_default\}

###### indexed \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_boolfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_boolfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_boolfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_boolfielddefinition_type\}

_Default Value:_ `"bool"`

##### TimestampFieldDefinition \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_timestampfielddefinition\}

###### default \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_timestampfielddefinition_default\}

###### indexed \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_timestampfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_timestampfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_timestampfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_timestampfielddefinition_type\}

_Default Value:_ `"timestamp"`

##### JsonFieldDefinition \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_jsonfielddefinition\}

###### default \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_jsonfielddefinition_default\}

###### indexed \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_jsonfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_jsonfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_jsonfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_jsonfielddefinition_type\}

_Default Value:_ `"json"`

##### DenseVectorFieldDefinition \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_densevectorfielddefinition\}

###### default \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_densevectorfielddefinition_default\}

###### indexed \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_densevectorfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_densevectorfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_densevectorfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_densevectorfielddefinition_type\}

_Default Value:_ `"dense_vector"`

##### TextArrayFieldDefinition \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_textarrayfielddefinition\}

###### default \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_textarrayfielddefinition_default\}

###### indexed \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_textarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_textarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_textarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_textarrayfielddefinition_type\}

_Default Value:_ `"text[]"`

##### KeywordArrayFieldDefinition \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_keywordarrayfielddefinition\}

###### default \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_keywordarrayfielddefinition_default\}

###### indexed \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_keywordarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_keywordarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_keywordarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_keywordarrayfielddefinition_type\}

_Default Value:_ `"keyword[]"`

##### IntArrayFieldDefinition \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_intarrayfielddefinition\}

###### default \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_intarrayfielddefinition_default\}

###### indexed \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_intarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_intarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_intarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_intarrayfielddefinition_type\}

_Default Value:_ `"int[]"`

##### LongArrayFieldDefinition \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_longarrayfielddefinition\}

###### default \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_longarrayfielddefinition_default\}

###### indexed \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_longarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_longarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_longarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_longarrayfielddefinition_type\}

_Default Value:_ `"long[]"`

##### FloatArrayFieldDefinition \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_floatarrayfielddefinition\}

###### default \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_floatarrayfielddefinition_default\}

###### indexed \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_floatarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_floatarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_floatarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_floatarrayfielddefinition_type\}

_Default Value:_ `"float[]"`

##### BoolArrayFieldDefinition \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_boolarrayfielddefinition\}

###### default \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_boolarrayfielddefinition_default\}

###### indexed \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_boolarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_boolarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_boolarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_boolarrayfielddefinition_type\}

_Default Value:_ `"bool[]"`

##### TimestampArrayFieldDefinition \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_timestamparrayfielddefinition\}

###### default \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_timestamparrayfielddefinition_default\}

###### indexed \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_timestamparrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_timestamparrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_timestamparrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_schema_managedindexfields_document_fields_timestamparrayfielddefinition_type\}

_Default Value:_ `"timestamp[]"`

###### status \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_status\}

Lifecycle of an index. Derived, not stored -- see ``managed_index_from_row``.

###### status_message \{#operation-get_index_v1_context_search_indexes_index_name_get_responses_200_application-json_status_message\}

### <b>PUT</b> /v1/context/search-indexes/\{index\_name\} \{#operation-update_index_v1_context_search_indexes_index_name_put\}

_Update a managed index schema_

Records a new schema for the managed search index and applies it asynchronously. The index keeps serving its current schema until the new one is on disk; poll it until status is ready. Additive only: the new schema must keep every field the current one has.

cURL

```curl
curl https://api.mistral.ai/v1/context/search-indexes/{index_name} \
 -X PUT \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "schema": {}
}'
```

#### Parameters \{#operation-update_index_v1_context_search_indexes_index_name_put_parameters\}

###### index_name \{#operation-update_index_v1_context_search_indexes_index_name_put_parameters_index_name\}

#### Request Example \{#operation-update_index_v1_context_search_indexes_index_name_put_request-examples\}

```json
{
  "schema": {}
}
```

#### Request Body \{#operation-update_index_v1_context_search_indexes_index_name_put_request\}

The schema an index should have. Sent whole, not as a patch.

No ``config``: the embedding configuration is fixed at creation, so there is
nothing for a caller to send back.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### schema \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema\}

##### ManagedIndexFields \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### chunk_fields \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields\}

##### TextFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_textfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_textfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_textfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_textfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_textfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_textfielddefinition_type\}

_Default Value:_ `"text"`

##### KeywordFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_keywordfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_keywordfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_keywordfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_keywordfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_keywordfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_keywordfielddefinition_type\}

_Default Value:_ `"keyword"`

##### IntFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_intfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_intfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_intfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_intfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_intfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_intfielddefinition_type\}

_Default Value:_ `"int"`

##### LongFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_longfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_longfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_longfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_longfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_longfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_longfielddefinition_type\}

_Default Value:_ `"long"`

##### FloatFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_floatfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_floatfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_floatfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_floatfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_floatfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_floatfielddefinition_type\}

_Default Value:_ `"float"`

##### BoolFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_boolfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_boolfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_boolfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_boolfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_boolfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_boolfielddefinition_type\}

_Default Value:_ `"bool"`

##### TimestampFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_timestampfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_timestampfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_timestampfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_timestampfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_timestampfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_timestampfielddefinition_type\}

_Default Value:_ `"timestamp"`

##### JsonFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_jsonfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_jsonfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_jsonfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_jsonfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_jsonfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_jsonfielddefinition_type\}

_Default Value:_ `"json"`

##### DenseVectorFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_densevectorfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_densevectorfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_densevectorfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_densevectorfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_densevectorfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_densevectorfielddefinition_type\}

_Default Value:_ `"dense_vector"`

##### TextArrayFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_textarrayfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_textarrayfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_textarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_textarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_textarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_textarrayfielddefinition_type\}

_Default Value:_ `"text[]"`

##### KeywordArrayFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition_type\}

_Default Value:_ `"keyword[]"`

##### IntArrayFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_intarrayfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_intarrayfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_intarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_intarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_intarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_intarrayfielddefinition_type\}

_Default Value:_ `"int[]"`

##### LongArrayFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_longarrayfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_longarrayfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_longarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_longarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_longarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_longarrayfielddefinition_type\}

_Default Value:_ `"long[]"`

##### FloatArrayFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_floatarrayfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_floatarrayfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_floatarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_floatarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_floatarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_floatarrayfielddefinition_type\}

_Default Value:_ `"float[]"`

##### BoolArrayFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_boolarrayfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_boolarrayfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_boolarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_boolarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_boolarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_boolarrayfielddefinition_type\}

_Default Value:_ `"bool[]"`

##### TimestampArrayFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition_type\}

_Default Value:_ `"timestamp[]"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### document_fields \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields\}

##### TextFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_textfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_textfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_textfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_textfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_textfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_textfielddefinition_type\}

_Default Value:_ `"text"`

##### KeywordFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_keywordfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_keywordfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_keywordfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_keywordfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_keywordfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_keywordfielddefinition_type\}

_Default Value:_ `"keyword"`

##### IntFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_intfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_intfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_intfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_intfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_intfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_intfielddefinition_type\}

_Default Value:_ `"int"`

##### LongFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_longfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_longfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_longfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_longfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_longfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_longfielddefinition_type\}

_Default Value:_ `"long"`

##### FloatFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_floatfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_floatfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_floatfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_floatfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_floatfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_floatfielddefinition_type\}

_Default Value:_ `"float"`

##### BoolFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_boolfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_boolfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_boolfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_boolfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_boolfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_boolfielddefinition_type\}

_Default Value:_ `"bool"`

##### TimestampFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_timestampfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_timestampfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_timestampfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_timestampfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_timestampfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_timestampfielddefinition_type\}

_Default Value:_ `"timestamp"`

##### JsonFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_jsonfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_jsonfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_jsonfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_jsonfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_jsonfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_jsonfielddefinition_type\}

_Default Value:_ `"json"`

##### DenseVectorFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_densevectorfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_densevectorfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_densevectorfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_densevectorfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_densevectorfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_densevectorfielddefinition_type\}

_Default Value:_ `"dense_vector"`

##### TextArrayFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_textarrayfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_textarrayfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_textarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_textarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_textarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_textarrayfielddefinition_type\}

_Default Value:_ `"text[]"`

##### KeywordArrayFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_keywordarrayfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_keywordarrayfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_keywordarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_keywordarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_keywordarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_keywordarrayfielddefinition_type\}

_Default Value:_ `"keyword[]"`

##### IntArrayFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_intarrayfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_intarrayfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_intarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_intarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_intarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_intarrayfielddefinition_type\}

_Default Value:_ `"int[]"`

##### LongArrayFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_longarrayfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_longarrayfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_longarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_longarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_longarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_longarrayfielddefinition_type\}

_Default Value:_ `"long[]"`

##### FloatArrayFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_floatarrayfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_floatarrayfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_floatarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_floatarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_floatarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_floatarrayfielddefinition_type\}

_Default Value:_ `"float[]"`

##### BoolArrayFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_boolarrayfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_boolarrayfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_boolarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_boolarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_boolarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_boolarrayfielddefinition_type\}

_Default Value:_ `"bool[]"`

##### TimestampArrayFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_timestamparrayfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_timestamparrayfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_timestamparrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_timestamparrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_timestamparrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_request_schema_managedindexfields_document_fields_timestamparrayfielddefinition_type\}

_Default Value:_ `"timestamp[]"`

#### Responses Examples \{#operation-update_index_v1_context_search_indexes_index_name_put_responses-examples\}

202

```json
{
  "config": {
    "embedding": {
      "dimensions": 87,
      "name": "ipsum eiusmod"
    }
  },
  "creator_id": "consequat do",
  "id": "reprehenderit ut dolore",
  "name": "occaecat dolor sit",
  "schema": {},
  "status": "provisioning"
}
```

#### Server-Side Events \{#operation-update_index_v1_context_search_indexes_index_name_put_responses\}

202

Schema recorded and queued

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### config \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_config\}

##### ManagedIndexConfig \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_config_managedindexconfig\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### embedding \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_config_managedindexconfig_embedding\}

##### MistralEmbeddingModel \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_config_managedindexconfig_embedding_mistralembeddingmodel\}

###### dimensions \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_config_managedindexconfig_embedding_mistralembeddingmodel_dimensions\}

###### distance_metric \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_config_managedindexconfig_embedding_mistralembeddingmodel_distance_metric\}

###### dtype \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_config_managedindexconfig_embedding_mistralembeddingmodel_dtype\}

###### name \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_config_managedindexconfig_embedding_mistralembeddingmodel_name\}

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_config_managedindexconfig_embedding_mistralembeddingmodel_type\}

_Default Value:_ `"mistral"`

##### CustomEmbeddingModel \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_config_managedindexconfig_embedding_customembeddingmodel\}

###### dimensions \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_config_managedindexconfig_embedding_customembeddingmodel_dimensions\}

###### distance_metric \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_config_managedindexconfig_embedding_customembeddingmodel_distance_metric\}

###### dtype \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_config_managedindexconfig_embedding_customembeddingmodel_dtype\}

###### name \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_config_managedindexconfig_embedding_customembeddingmodel_name\}

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_config_managedindexconfig_embedding_customembeddingmodel_type\}

_Default Value:_ `"custom"`

###### created_at \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_created_at\}

###### creator_id \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_creator_id\}

###### id \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_id\}

###### modified_at \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_modified_at\}

###### name \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_name\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### schema \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema\}

##### ManagedIndexFields \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### chunk_fields \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields\}

##### TextFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_textfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_textfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_textfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_textfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_textfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_textfielddefinition_type\}

_Default Value:_ `"text"`

##### KeywordFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_keywordfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_keywordfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_keywordfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_keywordfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_keywordfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_keywordfielddefinition_type\}

_Default Value:_ `"keyword"`

##### IntFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_intfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_intfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_intfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_intfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_intfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_intfielddefinition_type\}

_Default Value:_ `"int"`

##### LongFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_longfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_longfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_longfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_longfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_longfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_longfielddefinition_type\}

_Default Value:_ `"long"`

##### FloatFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_floatfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_floatfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_floatfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_floatfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_floatfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_floatfielddefinition_type\}

_Default Value:_ `"float"`

##### BoolFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_boolfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_boolfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_boolfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_boolfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_boolfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_boolfielddefinition_type\}

_Default Value:_ `"bool"`

##### TimestampFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_timestampfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_timestampfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_timestampfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_timestampfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_timestampfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_timestampfielddefinition_type\}

_Default Value:_ `"timestamp"`

##### JsonFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_jsonfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_jsonfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_jsonfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_jsonfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_jsonfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_jsonfielddefinition_type\}

_Default Value:_ `"json"`

##### DenseVectorFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_densevectorfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_densevectorfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_densevectorfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_densevectorfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_densevectorfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_densevectorfielddefinition_type\}

_Default Value:_ `"dense_vector"`

##### TextArrayFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_textarrayfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_textarrayfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_textarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_textarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_textarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_textarrayfielddefinition_type\}

_Default Value:_ `"text[]"`

##### KeywordArrayFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_keywordarrayfielddefinition_type\}

_Default Value:_ `"keyword[]"`

##### IntArrayFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_intarrayfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_intarrayfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_intarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_intarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_intarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_intarrayfielddefinition_type\}

_Default Value:_ `"int[]"`

##### LongArrayFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_longarrayfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_longarrayfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_longarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_longarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_longarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_longarrayfielddefinition_type\}

_Default Value:_ `"long[]"`

##### FloatArrayFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_floatarrayfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_floatarrayfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_floatarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_floatarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_floatarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_floatarrayfielddefinition_type\}

_Default Value:_ `"float[]"`

##### BoolArrayFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_boolarrayfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_boolarrayfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_boolarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_boolarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_boolarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_boolarrayfielddefinition_type\}

_Default Value:_ `"bool[]"`

##### TimestampArrayFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_chunk_fields_timestamparrayfielddefinition_type\}

_Default Value:_ `"timestamp[]"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### document_fields \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields\}

##### TextFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_textfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_textfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_textfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_textfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_textfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_textfielddefinition_type\}

_Default Value:_ `"text"`

##### KeywordFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_keywordfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_keywordfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_keywordfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_keywordfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_keywordfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_keywordfielddefinition_type\}

_Default Value:_ `"keyword"`

##### IntFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_intfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_intfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_intfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_intfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_intfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_intfielddefinition_type\}

_Default Value:_ `"int"`

##### LongFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_longfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_longfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_longfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_longfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_longfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_longfielddefinition_type\}

_Default Value:_ `"long"`

##### FloatFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_floatfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_floatfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_floatfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_floatfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_floatfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_floatfielddefinition_type\}

_Default Value:_ `"float"`

##### BoolFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_boolfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_boolfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_boolfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_boolfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_boolfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_boolfielddefinition_type\}

_Default Value:_ `"bool"`

##### TimestampFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_timestampfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_timestampfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_timestampfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_timestampfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_timestampfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_timestampfielddefinition_type\}

_Default Value:_ `"timestamp"`

##### JsonFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_jsonfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_jsonfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_jsonfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_jsonfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_jsonfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_jsonfielddefinition_type\}

_Default Value:_ `"json"`

##### DenseVectorFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_densevectorfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_densevectorfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_densevectorfielddefinition_indexed\}

_Default Value:_ `true`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_densevectorfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_densevectorfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_densevectorfielddefinition_type\}

_Default Value:_ `"dense_vector"`

##### TextArrayFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_textarrayfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_textarrayfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_textarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_textarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_textarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_textarrayfielddefinition_type\}

_Default Value:_ `"text[]"`

##### KeywordArrayFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_keywordarrayfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_keywordarrayfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_keywordarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_keywordarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_keywordarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_keywordarrayfielddefinition_type\}

_Default Value:_ `"keyword[]"`

##### IntArrayFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_intarrayfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_intarrayfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_intarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_intarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_intarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_intarrayfielddefinition_type\}

_Default Value:_ `"int[]"`

##### LongArrayFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_longarrayfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_longarrayfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_longarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_longarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_longarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_longarrayfielddefinition_type\}

_Default Value:_ `"long[]"`

##### FloatArrayFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_floatarrayfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_floatarrayfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_floatarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_floatarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_floatarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_floatarrayfielddefinition_type\}

_Default Value:_ `"float[]"`

##### BoolArrayFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_boolarrayfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_boolarrayfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_boolarrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_boolarrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_boolarrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_boolarrayfielddefinition_type\}

_Default Value:_ `"bool[]"`

##### TimestampArrayFieldDefinition \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_timestamparrayfielddefinition\}

###### default \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_timestamparrayfielddefinition_default\}

###### indexed \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_timestamparrayfielddefinition_indexed\}

_Default Value:_ `false`

###### required \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_timestamparrayfielddefinition_required\}

_Default Value:_ `false`

###### system \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_timestamparrayfielddefinition_system\}

_Default Value:_ `false`

###### type \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_schema_managedindexfields_document_fields_timestamparrayfielddefinition_type\}

_Default Value:_ `"timestamp[]"`

###### status \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_status\}

Lifecycle of an index. Derived, not stored -- see ``managed_index_from_row``.

###### status_message \{#operation-update_index_v1_context_search_indexes_index_name_put_responses_202_application-json_status_message\}

### <b>DELETE</b> /v1/context/search-indexes/\{index\_name\} \{#operation-delete_index_v1_context_search_indexes_index_name_delete\}

_Delete a managed index_

Marks the managed search index for deletion and returns it with status deleting. The backing table is dropped asynchronously; poll the index until it returns 404.

cURL

```curl
curl https://api.mistral.ai/v1/context/search-indexes/{index_name} \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-delete_index_v1_context_search_indexes_index_name_delete_parameters\}

###### index_name \{#operation-delete_index_v1_context_search_indexes_index_name_delete_parameters_index_name\}

#### Responses Examples \{#operation-delete_index_v1_context_search_indexes_index_name_delete_responses-examples\}

202

```json
{
  "id": "ipsum eiusmod",
  "name": "consequat do",
  "status": "provisioning"
}
```

#### Server-Side Events \{#operation-delete_index_v1_context_search_indexes_index_name_delete_responses\}

202

Index marked for deletion

###### id \{#operation-delete_index_v1_context_search_indexes_index_name_delete_responses_202_application-json_id\}

###### name \{#operation-delete_index_v1_context_search_indexes_index_name_delete_responses_202_application-json_name\}

###### status \{#operation-delete_index_v1_context_search_indexes_index_name_delete_responses_202_application-json_status\}

Lifecycle of an index. Derived, not stored -- see ``managed_index_from_row``.

### <b>POST</b> /v1/context/search-indexes/\{index\_name\}/documents \{#operation-ingest_documents_v1_context_search_indexes_index_name_documents_post\}

_Ingest documents into a managed index_

Validates and persists documents. Returns 200 with each document reported as accepted or rejected in the response body, or 403 once the index holds its limit of chunks.

cURL

```curl
curl https://api.mistral.ai/v1/context/search-indexes/{index_name}/documents \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "documents": [
    [
      null
    ]
  ]
}'
```

#### Parameters \{#operation-ingest_documents_v1_context_search_indexes_index_name_documents_post_parameters\}

###### index_name \{#operation-ingest_documents_v1_context_search_indexes_index_name_documents_post_parameters_index_name\}

#### Request Example \{#operation-ingest_documents_v1_context_search_indexes_index_name_documents_post_request-examples\}

```json
{
  "documents": [
    [
      null
    ]
  ]
}
```

#### Request Body \{#operation-ingest_documents_v1_context_search_indexes_index_name_documents_post_request\}

###### documents \{#operation-ingest_documents_v1_context_search_indexes_index_name_documents_post_request_documents\}

#### Responses Examples \{#operation-ingest_documents_v1_context_search_indexes_index_name_documents_post_responses-examples\}

200

```json
{
  "accepted": 87,
  "rejected": 14,
  "results": [
    {
      "chunk_count": 56,
      "document_id": "ipsum eiusmod",
      "position": 91
    }
  ]
}
```

#### Responses \{#operation-ingest_documents_v1_context_search_indexes_index_name_documents_post_responses\}

200

Successful Response

###### accepted \{#operation-ingest_documents_v1_context_search_indexes_index_name_documents_post_responses_200_application-json_accepted\}

###### rejected \{#operation-ingest_documents_v1_context_search_indexes_index_name_documents_post_responses_200_application-json_rejected\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### results \{#operation-ingest_documents_v1_context_search_indexes_index_name_documents_post_responses_200_application-json_results\}

##### AcceptedDocumentResponse \{#operation-ingest_documents_v1_context_search_indexes_index_name_documents_post_responses_200_application-json_results_accepteddocumentresponse\}

###### chunk_count \{#operation-ingest_documents_v1_context_search_indexes_index_name_documents_post_responses_200_application-json_results_accepteddocumentresponse_chunk_count\}

###### document_id \{#operation-ingest_documents_v1_context_search_indexes_index_name_documents_post_responses_200_application-json_results_accepteddocumentresponse_document_id\}

###### position \{#operation-ingest_documents_v1_context_search_indexes_index_name_documents_post_responses_200_application-json_results_accepteddocumentresponse_position\}

###### status \{#operation-ingest_documents_v1_context_search_indexes_index_name_documents_post_responses_200_application-json_results_accepteddocumentresponse_status\}

_Default Value:_ `"accepted"`

##### RejectedDocumentResponse \{#operation-ingest_documents_v1_context_search_indexes_index_name_documents_post_responses_200_application-json_results_rejecteddocumentresponse\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### errors \{#operation-ingest_documents_v1_context_search_indexes_index_name_documents_post_responses_200_application-json_results_rejecteddocumentresponse_errors\}

##### DocumentFieldErrorResponse \{#operation-ingest_documents_v1_context_search_indexes_index_name_documents_post_responses_200_application-json_results_rejecteddocumentresponse_errors_documentfielderrorresponse\}

A single field-level validation failure within a rejected document.

###### location \{#operation-ingest_documents_v1_context_search_indexes_index_name_documents_post_responses_200_application-json_results_rejecteddocumentresponse_errors_documentfielderrorresponse_location\}

###### message \{#operation-ingest_documents_v1_context_search_indexes_index_name_documents_post_responses_200_application-json_results_rejecteddocumentresponse_errors_documentfielderrorresponse_message\}

###### type \{#operation-ingest_documents_v1_context_search_indexes_index_name_documents_post_responses_200_application-json_results_rejecteddocumentresponse_errors_documentfielderrorresponse_type\}

###### position \{#operation-ingest_documents_v1_context_search_indexes_index_name_documents_post_responses_200_application-json_results_rejecteddocumentresponse_position\}

###### status \{#operation-ingest_documents_v1_context_search_indexes_index_name_documents_post_responses_200_application-json_results_rejecteddocumentresponse_status\}

_Default Value:_ `"rejected"`

### <b>DELETE</b> /v1/context/search-indexes/\{index\_name\}/documents \{#operation-delete_documents_v1_context_search_indexes_index_name_documents_delete\}

_Delete documents from a managed index_

Deletes the given documents by id. Returns the ids actually removed and, in `missing`, any requested ids that were not present.

cURL

```curl
curl https://api.mistral.ai/v1/context/search-indexes/{index_name}/documents \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "document_ids": [
    "ipsum eiusmod"
  ]
}'
```

#### Parameters \{#operation-delete_documents_v1_context_search_indexes_index_name_documents_delete_parameters\}

###### index_name \{#operation-delete_documents_v1_context_search_indexes_index_name_documents_delete_parameters_index_name\}

#### Request Example \{#operation-delete_documents_v1_context_search_indexes_index_name_documents_delete_request-examples\}

```json
{
  "document_ids": [
    "ipsum eiusmod"
  ]
}
```

#### Request Body \{#operation-delete_documents_v1_context_search_indexes_index_name_documents_delete_request\}

###### document_ids \{#operation-delete_documents_v1_context_search_indexes_index_name_documents_delete_request_document_ids\}

#### Responses Examples \{#operation-delete_documents_v1_context_search_indexes_index_name_documents_delete_responses-examples\}

200

```json
{
  "deleted_document_ids": [
    "ipsum eiusmod"
  ],
  "missing": [
    "consequat do"
  ]
}
```

#### Responses \{#operation-delete_documents_v1_context_search_indexes_index_name_documents_delete_responses\}

200

Successful Response

###### deleted_document_ids \{#operation-delete_documents_v1_context_search_indexes_index_name_documents_delete_responses_200_application-json_deleted_document_ids\}

###### missing \{#operation-delete_documents_v1_context_search_indexes_index_name_documents_delete_responses_200_application-json_missing\}

### <b>POST</b> /v1/context/search-indexes/\{index\_name\}/documents/delete \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post\}

_Delete the documents of a search index that match a filter_

Deletes every document with at least one chunk matching `filter`, in `document_id` order, up to 1000 documents per request. The filter takes the same form as a search filter. While `has_more` is true, send the request again to delete the next documents.

cURL

```curl
curl https://api.mistral.ai/v1/context/search-indexes/{index_name}/documents/delete \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "filter": {
    "field": "ipsum eiusmod",
    "value": false
  }
}'
```

#### Parameters \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_parameters\}

###### index_name \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_parameters_index_name\}

#### Request Example \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request-examples\}

```json
{
  "filter": {
    "field": "ipsum eiusmod",
    "value": false
  }
}
```

#### Request Body \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### filter \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter\}

Documents with at least one chunk matching this filter are deleted, every chunk included. Every `and` and `or` in it must hold at least one condition.

##### Equal \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_equal\}

Field equals a scalar value.

###### field \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_equal_field\}

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_equal_value\}

##### In \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_in\}

Field is one of a set of values.

###### field \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_in_field\}

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_in_values\}

##### Contains \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_contains_field\}

###### mode \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_contains_mode\}

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_contains_values\}

##### Range \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_range_field\}

###### gt \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_range_gt\}

###### gte \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_range_gte\}

###### lt \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_range_lt\}

###### lte \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_range_lte\}

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_range_type\}

_Default Value:_ `"range"`

##### And \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and\}

Conjunction: rows must match every sub-filter.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### matches \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches\}

##### Equal \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_equal\}

Field equals a scalar value.

###### field \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_equal_field\}

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_equal_value\}

##### In \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_in\}

Field is one of a set of values.

###### field \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_in_field\}

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_in_values\}

##### Contains \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_contains_field\}

###### mode \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_contains_mode\}

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_contains_values\}

##### Range \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_range_field\}

###### gt \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_range_gt\}

###### gte \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_range_gte\}

###### lt \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_range_lt\}

###### lte \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_range_lte\}

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_range_type\}

_Default Value:_ `"range"`

##### Or \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_or\}

Disjunction: rows must match at least one sub-filter.

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_or_type\}

_Default Value:_ `"or"`

##### Not \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_not\}

Negate a filter: rows must not match.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### match \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_not_match\}

##### Equal \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_not_match_equal\}

Field equals a scalar value.

###### field \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_not_match_equal_field\}

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_not_match_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_not_match_equal_value\}

##### In \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_not_match_in\}

Field is one of a set of values.

###### field \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_not_match_in_field\}

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_not_match_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_not_match_in_values\}

##### Contains \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_not_match_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_not_match_contains_field\}

###### mode \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_not_match_contains_mode\}

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_not_match_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_not_match_contains_values\}

##### Range \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_not_match_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_not_match_range_field\}

###### gt \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_not_match_range_gt\}

###### gte \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_not_match_range_gte\}

###### lt \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_not_match_range_lt\}

###### lte \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_not_match_range_lte\}

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_not_match_range_type\}

_Default Value:_ `"range"`

##### Or \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_not_match_or\}

Disjunction: rows must match at least one sub-filter.

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_not_match_or_type\}

_Default Value:_ `"or"`

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_matches_not_type\}

_Default Value:_ `"not"`

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_and_type\}

_Default Value:_ `"and"`

##### Or \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or\}

Disjunction: rows must match at least one sub-filter.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### matches \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches\}

##### Equal \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_equal\}

Field equals a scalar value.

###### field \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_equal_field\}

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_equal_value\}

##### In \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_in\}

Field is one of a set of values.

###### field \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_in_field\}

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_in_values\}

##### Contains \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_contains_field\}

###### mode \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_contains_mode\}

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_contains_values\}

##### Range \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_range_field\}

###### gt \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_range_gt\}

###### gte \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_range_gte\}

###### lt \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_range_lt\}

###### lte \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_range_lte\}

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_range_type\}

_Default Value:_ `"range"`

##### And \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_and\}

Conjunction: rows must match every sub-filter.

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_and_type\}

_Default Value:_ `"and"`

##### Not \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_not\}

Negate a filter: rows must not match.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### match \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_not_match\}

##### Equal \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_not_match_equal\}

Field equals a scalar value.

###### field \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_not_match_equal_field\}

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_not_match_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_not_match_equal_value\}

##### In \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_not_match_in\}

Field is one of a set of values.

###### field \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_not_match_in_field\}

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_not_match_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_not_match_in_values\}

##### Contains \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_not_match_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_not_match_contains_field\}

###### mode \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_not_match_contains_mode\}

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_not_match_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_not_match_contains_values\}

##### Range \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_not_match_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_not_match_range_field\}

###### gt \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_not_match_range_gt\}

###### gte \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_not_match_range_gte\}

###### lt \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_not_match_range_lt\}

###### lte \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_not_match_range_lte\}

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_not_match_range_type\}

_Default Value:_ `"range"`

##### And \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_not_match_and\}

Conjunction: rows must match every sub-filter.

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_not_match_and_type\}

_Default Value:_ `"and"`

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_matches_not_type\}

_Default Value:_ `"not"`

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_or_type\}

_Default Value:_ `"or"`

##### Not \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not\}

Negate a filter: rows must not match.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### match \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match\}

##### Equal \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_equal\}

Field equals a scalar value.

###### field \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_equal_field\}

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_equal_value\}

##### In \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_in\}

Field is one of a set of values.

###### field \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_in_field\}

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_in_values\}

##### Contains \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_contains_field\}

###### mode \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_contains_mode\}

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_contains_values\}

##### Range \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_range_field\}

###### gt \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_range_gt\}

###### gte \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_range_gte\}

###### lt \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_range_lt\}

###### lte \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_range_lte\}

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_range_type\}

_Default Value:_ `"range"`

##### And \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_and\}

Conjunction: rows must match every sub-filter.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### matches \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_and_matches\}

##### Equal \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_and_matches_equal\}

Field equals a scalar value.

###### field \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_and_matches_equal_field\}

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_and_matches_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_and_matches_equal_value\}

##### In \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_and_matches_in\}

Field is one of a set of values.

###### field \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_and_matches_in_field\}

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_and_matches_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_and_matches_in_values\}

##### Contains \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_and_matches_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_and_matches_contains_field\}

###### mode \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_and_matches_contains_mode\}

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_and_matches_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_and_matches_contains_values\}

##### Range \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_and_matches_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_and_matches_range_field\}

###### gt \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_and_matches_range_gt\}

###### gte \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_and_matches_range_gte\}

###### lt \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_and_matches_range_lt\}

###### lte \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_and_matches_range_lte\}

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_and_matches_range_type\}

_Default Value:_ `"range"`

##### Or \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_and_matches_or\}

Disjunction: rows must match at least one sub-filter.

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_and_matches_or_type\}

_Default Value:_ `"or"`

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_and_type\}

_Default Value:_ `"and"`

##### Or \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_or\}

Disjunction: rows must match at least one sub-filter.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### matches \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_or_matches\}

##### Equal \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_or_matches_equal\}

Field equals a scalar value.

###### field \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_or_matches_equal_field\}

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_or_matches_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_or_matches_equal_value\}

##### In \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_or_matches_in\}

Field is one of a set of values.

###### field \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_or_matches_in_field\}

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_or_matches_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_or_matches_in_values\}

##### Contains \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_or_matches_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_or_matches_contains_field\}

###### mode \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_or_matches_contains_mode\}

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_or_matches_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_or_matches_contains_values\}

##### Range \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_or_matches_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_or_matches_range_field\}

###### gt \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_or_matches_range_gt\}

###### gte \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_or_matches_range_gte\}

###### lt \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_or_matches_range_lt\}

###### lte \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_or_matches_range_lte\}

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_or_matches_range_type\}

_Default Value:_ `"range"`

##### And \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_or_matches_and\}

Conjunction: rows must match every sub-filter.

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_or_matches_and_type\}

_Default Value:_ `"and"`

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_match_or_type\}

_Default Value:_ `"or"`

###### type \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_request_filter_not_type\}

_Default Value:_ `"not"`

#### Responses Examples \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_responses-examples\}

200

```json
{
  "deleted_document_ids": [
    "ipsum eiusmod"
  ],
  "has_more": false,
  "matched": 87
}
```

#### Responses \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_responses\}

200

Successful Response

###### deleted_document_ids \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_responses_200_application-json_deleted_document_ids\}

Ids of the documents deleted by this request, at most 1000, sorted.

###### has_more \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_responses_200_application-json_has_more\}

Whether documents matching the filter remain past those this request deleted.

###### matched \{#operation-delete_documents_by_filter_v1_context_search_indexes_index_name_documents_delete_post_responses_200_application-json_matched\}

Number of documents matching the filter when the request ran, including those past the limit of documents deleted per request.

### <b>PATCH</b> /v1/context/search-indexes/\{index\_name\}/documents/\{document\_id\} \{#operation-update_document_v1_context_search_indexes_index_name_documents_document_id_patch\}

_Update a document's fields in a managed index_

Sets the given document fields on every chunk of the document, leaving its content, embeddings and other fields as they are. Only fields the index's `document_fields` declare can be set; any other field fails the request with 422, and nothing is written. Ingesting the document again replaces all its chunks, so it drops the values set here unless it carries them.

cURL

```curl
curl https://api.mistral.ai/v1/context/search-indexes/{index_name}/documents/{document_id} \
 -X PATCH \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '[
  null
]'
```

#### Parameters \{#operation-update_document_v1_context_search_indexes_index_name_documents_document_id_patch_parameters\}

###### index_name \{#operation-update_document_v1_context_search_indexes_index_name_documents_document_id_patch_parameters_index_name\}

###### document_id \{#operation-update_document_v1_context_search_indexes_index_name_documents_document_id_patch_parameters_document_id\}

#### Request Example \{#operation-update_document_v1_context_search_indexes_index_name_documents_document_id_patch_request-examples\}

```json
[
  null
]
```

#### Request Body \{#operation-update_document_v1_context_search_indexes_index_name_documents_document_id_patch_request\}

#### Responses Examples \{#operation-update_document_v1_context_search_indexes_index_name_documents_document_id_patch_responses-examples\}

200

```json
{
  "chunk_count": 87,
  "document_id": "ipsum eiusmod"
}
```

#### Responses \{#operation-update_document_v1_context_search_indexes_index_name_documents_document_id_patch_responses\}

200

Successful Response

###### chunk_count \{#operation-update_document_v1_context_search_indexes_index_name_documents_document_id_patch_responses_200_application-json_chunk_count\}

###### document_id \{#operation-update_document_v1_context_search_indexes_index_name_documents_document_id_patch_responses_200_application-json_document_id\}

### <b>POST</b> /v1/context/search-indexes/\{index\_name\}/search \{#operation-search_index_v1_context_search_indexes_index_name_search_post\}

_Search a managed index_

Runs an approximate-nearest-neighbor vector search over the index and returns matching chunks, closest-first.

cURL

```curl
curl https://api.mistral.ai/v1/context/search-indexes/{index_name}/search \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "retriever": {
    "query": "ipsum eiusmod"
  }
}'
```

#### Parameters \{#operation-search_index_v1_context_search_indexes_index_name_search_post_parameters\}

###### index_name \{#operation-search_index_v1_context_search_indexes_index_name_search_post_parameters_index_name\}

#### Request Example \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request-examples\}

```json
{
  "retriever": {
    "query": "ipsum eiusmod"
  }
}
```

#### Request Body \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### retriever \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever\}

##### KeywordRetriever \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever\}

Retrieve document chunks with similar keywords to the given query.

Uses the default settings for the index on the field.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_field\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filter \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_range_type\}

_Default Value:_ `"range"`

##### And \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and\}

Conjunction: rows must match every sub-filter.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### matches \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_range_type\}

_Default Value:_ `"range"`

##### Or \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_or\}

Disjunction: rows must match at least one sub-filter.

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_or_type\}

_Default Value:_ `"or"`

##### Not \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_not\}

Negate a filter: rows must not match.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### match \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_not_match\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_not_match_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_not_match_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_not_match_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_not_match_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_not_match_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_not_match_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_not_match_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_not_match_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_not_match_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_not_match_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_not_match_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_not_match_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_not_match_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_not_match_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_not_match_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_not_match_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_not_match_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_not_match_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_not_match_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_not_match_range_type\}

_Default Value:_ `"range"`

##### Or \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_not_match_or\}

Disjunction: rows must match at least one sub-filter.

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_not_match_or_type\}

_Default Value:_ `"or"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_matches_not_type\}

_Default Value:_ `"not"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_and_type\}

_Default Value:_ `"and"`

##### Or \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or\}

Disjunction: rows must match at least one sub-filter.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### matches \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_range_type\}

_Default Value:_ `"range"`

##### And \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_and\}

Conjunction: rows must match every sub-filter.

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_and_type\}

_Default Value:_ `"and"`

##### Not \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_not\}

Negate a filter: rows must not match.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### match \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_not_match\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_not_match_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_not_match_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_not_match_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_not_match_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_not_match_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_not_match_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_not_match_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_not_match_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_not_match_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_not_match_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_not_match_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_not_match_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_not_match_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_not_match_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_not_match_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_not_match_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_not_match_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_not_match_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_not_match_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_not_match_range_type\}

_Default Value:_ `"range"`

##### And \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_not_match_and\}

Conjunction: rows must match every sub-filter.

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_not_match_and_type\}

_Default Value:_ `"and"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_matches_not_type\}

_Default Value:_ `"not"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_or_type\}

_Default Value:_ `"or"`

##### Not \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not\}

Negate a filter: rows must not match.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### match \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_range_type\}

_Default Value:_ `"range"`

##### And \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_and\}

Conjunction: rows must match every sub-filter.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### matches \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_and_matches\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_and_matches_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_and_matches_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_and_matches_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_and_matches_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_and_matches_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_and_matches_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_and_matches_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_and_matches_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_and_matches_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_and_matches_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_and_matches_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_and_matches_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_and_matches_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_and_matches_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_and_matches_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_and_matches_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_and_matches_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_and_matches_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_and_matches_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_and_matches_range_type\}

_Default Value:_ `"range"`

##### Or \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_and_matches_or\}

Disjunction: rows must match at least one sub-filter.

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_and_matches_or_type\}

_Default Value:_ `"or"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_and_type\}

_Default Value:_ `"and"`

##### Or \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_or\}

Disjunction: rows must match at least one sub-filter.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### matches \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_or_matches\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_or_matches_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_or_matches_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_or_matches_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_or_matches_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_or_matches_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_or_matches_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_or_matches_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_or_matches_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_or_matches_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_or_matches_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_or_matches_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_or_matches_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_or_matches_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_or_matches_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_or_matches_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_or_matches_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_or_matches_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_or_matches_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_or_matches_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_or_matches_range_type\}

_Default Value:_ `"range"`

##### And \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_or_matches_and\}

Conjunction: rows must match every sub-filter.

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_or_matches_and_type\}

_Default Value:_ `"and"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_match_or_type\}

_Default Value:_ `"or"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_filter_not_type\}

_Default Value:_ `"not"`

###### operator \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_operator\}

_Default Value:_ `"or"`

###### query \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_query\}

The query string from which to match keywords: at most 20 words, punctuation separating words as spaces do.

###### top_k \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_top_k\}

_Default Value:_ `20`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_keywordretriever_type\}

_Default Value:_ `"keyword"`

##### NearestNeighbourRetriever \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever\}

Retrieve document chunks whose embeddings are closest to the query's.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_field\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filter \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_range_type\}

_Default Value:_ `"range"`

##### And \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and\}

Conjunction: rows must match every sub-filter.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### matches \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_range_type\}

_Default Value:_ `"range"`

##### Or \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_or\}

Disjunction: rows must match at least one sub-filter.

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_or_type\}

_Default Value:_ `"or"`

##### Not \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_not\}

Negate a filter: rows must not match.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### match \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_not_match\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_not_match_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_not_match_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_not_match_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_not_match_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_not_match_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_not_match_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_not_match_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_not_match_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_not_match_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_not_match_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_not_match_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_not_match_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_not_match_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_not_match_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_not_match_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_not_match_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_not_match_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_not_match_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_not_match_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_not_match_range_type\}

_Default Value:_ `"range"`

##### Or \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_not_match_or\}

Disjunction: rows must match at least one sub-filter.

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_not_match_or_type\}

_Default Value:_ `"or"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_matches_not_type\}

_Default Value:_ `"not"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_and_type\}

_Default Value:_ `"and"`

##### Or \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or\}

Disjunction: rows must match at least one sub-filter.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### matches \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_range_type\}

_Default Value:_ `"range"`

##### And \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_and\}

Conjunction: rows must match every sub-filter.

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_and_type\}

_Default Value:_ `"and"`

##### Not \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_not\}

Negate a filter: rows must not match.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### match \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_not_match\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_not_match_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_not_match_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_not_match_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_not_match_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_not_match_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_not_match_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_not_match_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_not_match_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_not_match_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_not_match_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_not_match_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_not_match_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_not_match_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_not_match_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_not_match_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_not_match_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_not_match_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_not_match_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_not_match_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_not_match_range_type\}

_Default Value:_ `"range"`

##### And \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_not_match_and\}

Conjunction: rows must match every sub-filter.

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_not_match_and_type\}

_Default Value:_ `"and"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_matches_not_type\}

_Default Value:_ `"not"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_or_type\}

_Default Value:_ `"or"`

##### Not \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not\}

Negate a filter: rows must not match.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### match \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_range_type\}

_Default Value:_ `"range"`

##### And \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_and\}

Conjunction: rows must match every sub-filter.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### matches \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_and_matches\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_and_matches_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_and_matches_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_and_matches_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_and_matches_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_and_matches_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_and_matches_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_and_matches_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_and_matches_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_and_matches_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_and_matches_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_and_matches_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_and_matches_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_and_matches_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_and_matches_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_and_matches_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_and_matches_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_and_matches_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_and_matches_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_and_matches_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_and_matches_range_type\}

_Default Value:_ `"range"`

##### Or \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_and_matches_or\}

Disjunction: rows must match at least one sub-filter.

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_and_matches_or_type\}

_Default Value:_ `"or"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_and_type\}

_Default Value:_ `"and"`

##### Or \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_or\}

Disjunction: rows must match at least one sub-filter.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### matches \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_or_matches\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_or_matches_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_or_matches_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_or_matches_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_or_matches_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_or_matches_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_or_matches_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_or_matches_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_or_matches_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_or_matches_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_or_matches_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_or_matches_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_or_matches_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_or_matches_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_or_matches_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_or_matches_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_or_matches_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_or_matches_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_or_matches_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_or_matches_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_or_matches_range_type\}

_Default Value:_ `"range"`

##### And \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_or_matches_and\}

Conjunction: rows must match every sub-filter.

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_or_matches_and_type\}

_Default Value:_ `"and"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_match_or_type\}

_Default Value:_ `"or"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_filter_not_type\}

_Default Value:_ `"not"`

###### max_candidates \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_max_candidates\}

###### query \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_query\}

###### query_embedding \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_query_embedding\}

###### top_k \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_top_k\}

_Default Value:_ `20`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_nearestneighbourretriever_type\}

_Default Value:_ `"nearest_neighbour"`

##### RRFRetriever \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever\}

Fuse child retriever rankings via reciprocal rank fusion.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filter \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_range_type\}

_Default Value:_ `"range"`

##### And \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and\}

Conjunction: rows must match every sub-filter.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### matches \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_range_type\}

_Default Value:_ `"range"`

##### Or \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_or\}

Disjunction: rows must match at least one sub-filter.

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_or_type\}

_Default Value:_ `"or"`

##### Not \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_not\}

Negate a filter: rows must not match.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### match \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_not_match\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_not_match_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_not_match_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_not_match_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_not_match_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_not_match_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_not_match_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_not_match_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_not_match_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_not_match_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_not_match_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_not_match_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_not_match_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_not_match_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_not_match_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_not_match_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_not_match_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_not_match_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_not_match_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_not_match_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_not_match_range_type\}

_Default Value:_ `"range"`

##### Or \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_not_match_or\}

Disjunction: rows must match at least one sub-filter.

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_not_match_or_type\}

_Default Value:_ `"or"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_matches_not_type\}

_Default Value:_ `"not"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_and_type\}

_Default Value:_ `"and"`

##### Or \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or\}

Disjunction: rows must match at least one sub-filter.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### matches \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_range_type\}

_Default Value:_ `"range"`

##### And \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_and\}

Conjunction: rows must match every sub-filter.

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_and_type\}

_Default Value:_ `"and"`

##### Not \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_not\}

Negate a filter: rows must not match.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### match \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_not_match\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_not_match_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_not_match_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_not_match_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_not_match_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_not_match_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_not_match_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_not_match_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_not_match_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_not_match_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_not_match_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_not_match_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_not_match_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_not_match_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_not_match_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_not_match_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_not_match_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_not_match_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_not_match_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_not_match_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_not_match_range_type\}

_Default Value:_ `"range"`

##### And \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_not_match_and\}

Conjunction: rows must match every sub-filter.

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_not_match_and_type\}

_Default Value:_ `"and"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_matches_not_type\}

_Default Value:_ `"not"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_or_type\}

_Default Value:_ `"or"`

##### Not \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not\}

Negate a filter: rows must not match.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### match \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_range_type\}

_Default Value:_ `"range"`

##### And \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_and\}

Conjunction: rows must match every sub-filter.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### matches \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_and_matches\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_and_matches_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_and_matches_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_and_matches_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_and_matches_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_and_matches_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_and_matches_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_and_matches_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_and_matches_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_and_matches_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_and_matches_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_and_matches_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_and_matches_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_and_matches_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_and_matches_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_and_matches_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_and_matches_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_and_matches_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_and_matches_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_and_matches_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_and_matches_range_type\}

_Default Value:_ `"range"`

##### Or \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_and_matches_or\}

Disjunction: rows must match at least one sub-filter.

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_and_matches_or_type\}

_Default Value:_ `"or"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_and_type\}

_Default Value:_ `"and"`

##### Or \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_or\}

Disjunction: rows must match at least one sub-filter.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### matches \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_or_matches\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_or_matches_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_or_matches_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_or_matches_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_or_matches_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_or_matches_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_or_matches_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_or_matches_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_or_matches_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_or_matches_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_or_matches_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_or_matches_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_or_matches_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_or_matches_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_or_matches_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_or_matches_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_or_matches_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_or_matches_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_or_matches_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_or_matches_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_or_matches_range_type\}

_Default Value:_ `"range"`

##### And \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_or_matches_and\}

Conjunction: rows must match every sub-filter.

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_or_matches_and_type\}

_Default Value:_ `"and"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_match_or_type\}

_Default Value:_ `"or"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_filter_not_type\}

_Default Value:_ `"not"`

###### rank_constant \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_rank_constant\}

_Default Value:_ `60`

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"},{"title":"Min Items: 1","variant":"warning"},{"title":"Max Items: 4","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### retrievers \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers\}

##### KeywordRetriever \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever\}

Retrieve document chunks with similar keywords to the given query.

Uses the default settings for the index on the field.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_field\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filter \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_range_type\}

_Default Value:_ `"range"`

##### And \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and\}

Conjunction: rows must match every sub-filter.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### matches \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_range_type\}

_Default Value:_ `"range"`

##### Or \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_or\}

Disjunction: rows must match at least one sub-filter.

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_or_type\}

_Default Value:_ `"or"`

##### Not \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_not\}

Negate a filter: rows must not match.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### match \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_not_match\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_not_match_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_not_match_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_not_match_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_not_match_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_not_match_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_not_match_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_not_match_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_not_match_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_not_match_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_not_match_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_not_match_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_not_match_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_not_match_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_not_match_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_not_match_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_not_match_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_not_match_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_not_match_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_not_match_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_not_match_range_type\}

_Default Value:_ `"range"`

##### Or \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_not_match_or\}

Disjunction: rows must match at least one sub-filter.

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_not_match_or_type\}

_Default Value:_ `"or"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_matches_not_type\}

_Default Value:_ `"not"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_and_type\}

_Default Value:_ `"and"`

##### Or \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or\}

Disjunction: rows must match at least one sub-filter.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### matches \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_range_type\}

_Default Value:_ `"range"`

##### And \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_and\}

Conjunction: rows must match every sub-filter.

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_and_type\}

_Default Value:_ `"and"`

##### Not \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_not\}

Negate a filter: rows must not match.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### match \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_not_match\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_not_match_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_not_match_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_not_match_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_not_match_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_not_match_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_not_match_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_not_match_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_not_match_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_not_match_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_not_match_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_not_match_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_not_match_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_not_match_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_not_match_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_not_match_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_not_match_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_not_match_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_not_match_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_not_match_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_not_match_range_type\}

_Default Value:_ `"range"`

##### And \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_not_match_and\}

Conjunction: rows must match every sub-filter.

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_not_match_and_type\}

_Default Value:_ `"and"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_matches_not_type\}

_Default Value:_ `"not"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_or_type\}

_Default Value:_ `"or"`

##### Not \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not\}

Negate a filter: rows must not match.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### match \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_range_type\}

_Default Value:_ `"range"`

##### And \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_and\}

Conjunction: rows must match every sub-filter.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### matches \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_and_matches\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_and_matches_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_and_matches_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_and_matches_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_and_matches_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_and_matches_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_and_matches_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_and_matches_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_and_matches_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_and_matches_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_and_matches_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_and_matches_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_and_matches_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_and_matches_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_and_matches_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_and_matches_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_and_matches_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_and_matches_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_and_matches_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_and_matches_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_and_matches_range_type\}

_Default Value:_ `"range"`

##### Or \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_and_matches_or\}

Disjunction: rows must match at least one sub-filter.

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_and_matches_or_type\}

_Default Value:_ `"or"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_and_type\}

_Default Value:_ `"and"`

##### Or \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_or\}

Disjunction: rows must match at least one sub-filter.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### matches \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_or_matches\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_or_matches_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_or_matches_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_or_matches_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_or_matches_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_or_matches_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_or_matches_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_or_matches_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_or_matches_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_or_matches_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_or_matches_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_or_matches_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_or_matches_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_or_matches_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_or_matches_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_or_matches_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_or_matches_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_or_matches_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_or_matches_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_or_matches_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_or_matches_range_type\}

_Default Value:_ `"range"`

##### And \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_or_matches_and\}

Conjunction: rows must match every sub-filter.

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_or_matches_and_type\}

_Default Value:_ `"and"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_match_or_type\}

_Default Value:_ `"or"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_filter_not_type\}

_Default Value:_ `"not"`

###### operator \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_operator\}

_Default Value:_ `"or"`

###### query \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_query\}

The query string from which to match keywords: at most 20 words, punctuation separating words as spaces do.

###### top_k \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_top_k\}

_Default Value:_ `20`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_keywordretriever_type\}

_Default Value:_ `"keyword"`

##### NearestNeighbourRetriever \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever\}

Retrieve document chunks whose embeddings are closest to the query's.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_field\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filter \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_range_type\}

_Default Value:_ `"range"`

##### And \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and\}

Conjunction: rows must match every sub-filter.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### matches \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_range_type\}

_Default Value:_ `"range"`

##### Or \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_or\}

Disjunction: rows must match at least one sub-filter.

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_or_type\}

_Default Value:_ `"or"`

##### Not \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_not\}

Negate a filter: rows must not match.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### match \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_not_match\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_not_match_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_not_match_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_not_match_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_not_match_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_not_match_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_not_match_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_not_match_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_not_match_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_not_match_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_not_match_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_not_match_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_not_match_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_not_match_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_not_match_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_not_match_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_not_match_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_not_match_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_not_match_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_not_match_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_not_match_range_type\}

_Default Value:_ `"range"`

##### Or \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_not_match_or\}

Disjunction: rows must match at least one sub-filter.

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_not_match_or_type\}

_Default Value:_ `"or"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_matches_not_type\}

_Default Value:_ `"not"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_and_type\}

_Default Value:_ `"and"`

##### Or \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or\}

Disjunction: rows must match at least one sub-filter.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### matches \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_range_type\}

_Default Value:_ `"range"`

##### And \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_and\}

Conjunction: rows must match every sub-filter.

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_and_type\}

_Default Value:_ `"and"`

##### Not \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_not\}

Negate a filter: rows must not match.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### match \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_not_match\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_not_match_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_not_match_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_not_match_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_not_match_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_not_match_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_not_match_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_not_match_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_not_match_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_not_match_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_not_match_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_not_match_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_not_match_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_not_match_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_not_match_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_not_match_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_not_match_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_not_match_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_not_match_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_not_match_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_not_match_range_type\}

_Default Value:_ `"range"`

##### And \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_not_match_and\}

Conjunction: rows must match every sub-filter.

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_not_match_and_type\}

_Default Value:_ `"and"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_matches_not_type\}

_Default Value:_ `"not"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_or_type\}

_Default Value:_ `"or"`

##### Not \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not\}

Negate a filter: rows must not match.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### match \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_range_type\}

_Default Value:_ `"range"`

##### And \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_and\}

Conjunction: rows must match every sub-filter.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### matches \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_and_matches\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_and_matches_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_and_matches_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_and_matches_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_and_matches_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_and_matches_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_and_matches_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_and_matches_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_and_matches_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_and_matches_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_and_matches_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_and_matches_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_and_matches_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_and_matches_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_and_matches_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_and_matches_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_and_matches_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_and_matches_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_and_matches_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_and_matches_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_and_matches_range_type\}

_Default Value:_ `"range"`

##### Or \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_and_matches_or\}

Disjunction: rows must match at least one sub-filter.

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_and_matches_or_type\}

_Default Value:_ `"or"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_and_type\}

_Default Value:_ `"and"`

##### Or \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_or\}

Disjunction: rows must match at least one sub-filter.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### matches \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_or_matches\}

##### Equal \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_or_matches_equal\}

Field equals a scalar value.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_or_matches_equal_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_or_matches_equal_type\}

_Default Value:_ `"equal"`

###### value \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_or_matches_equal_value\}

##### In \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_or_matches_in\}

Field is one of a set of values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_or_matches_in_field\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_or_matches_in_type\}

_Default Value:_ `"in"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_or_matches_in_values\}

##### Contains \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_or_matches_contains\}

The array field contains any or all of the supplied values.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_or_matches_contains_field\}

###### mode \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_or_matches_contains_mode\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_or_matches_contains_type\}

_Default Value:_ `"contains"`

###### values \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_or_matches_contains_values\}

##### Range \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_or_matches_range\}

Check that the given field falls in a range.

Requires at least one operator.

###### field \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_or_matches_range_field\}

###### gt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_or_matches_range_gt\}

###### gte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_or_matches_range_gte\}

###### lt \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_or_matches_range_lt\}

###### lte \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_or_matches_range_lte\}

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_or_matches_range_type\}

_Default Value:_ `"range"`

##### And \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_or_matches_and\}

Conjunction: rows must match every sub-filter.

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_or_matches_and_type\}

_Default Value:_ `"and"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_match_or_type\}

_Default Value:_ `"or"`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_filter_not_type\}

_Default Value:_ `"not"`

###### max_candidates \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_max_candidates\}

###### query \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_query\}

###### query_embedding \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_query_embedding\}

###### top_k \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_top_k\}

_Default Value:_ `20`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_retrievers_nearestneighbourretriever_type\}

_Default Value:_ `"nearest_neighbour"`

###### top_k \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_top_k\}

_Default Value:_ `20`

###### type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_type\}

_Default Value:_ `"rrf"`

###### weights \{#operation-search_index_v1_context_search_indexes_index_name_search_post_request_retriever_rrfretriever_weights\}

#### Responses Examples \{#operation-search_index_v1_context_search_indexes_index_name_search_post_responses-examples\}

200

```json
{
  "hits": [
    {
      "chunk": {
        "chunk_type": "ipsum eiusmod",
        "content": "consequat do",
        "end_offset": null,
        "id": "reprehenderit ut dolore",
        "locator": "occaecat dolor sit",
        "source_id": "nostrud",
        "start_offset": null
      },
      "index_name": "aute aliqua aute commodo",
      "score": 87
    }
  ]
}
```

#### Responses \{#operation-search_index_v1_context_search_indexes_index_name_search_post_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### hits \{#operation-search_index_v1_context_search_indexes_index_name_search_post_responses_200_application-json_hits\}

##### SearchHitResponse \{#operation-search_index_v1_context_search_indexes_index_name_search_post_responses_200_application-json_hits_searchhitresponse\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### chunk \{#operation-search_index_v1_context_search_indexes_index_name_search_post_responses_200_application-json_hits_searchhitresponse_chunk\}

Wire chunk: atom fields plus any custom fields (via ``extra``).

##### SearchChunkResponse \{#operation-search_index_v1_context_search_indexes_index_name_search_post_responses_200_application-json_hits_searchhitresponse_chunk_searchchunkresponse\}

Wire chunk: atom fields plus any custom fields (via ``extra``).

###### AdditionalProperties \{#operation-search_index_v1_context_search_indexes_index_name_search_post_responses_200_application-json_hits_searchhitresponse_chunk_searchchunkresponse_additionalproperties\}

###### chunk_type \{#operation-search_index_v1_context_search_indexes_index_name_search_post_responses_200_application-json_hits_searchhitresponse_chunk_searchchunkresponse_chunk_type\}

###### content \{#operation-search_index_v1_context_search_indexes_index_name_search_post_responses_200_application-json_hits_searchhitresponse_chunk_searchchunkresponse_content\}

###### end_offset \{#operation-search_index_v1_context_search_indexes_index_name_search_post_responses_200_application-json_hits_searchhitresponse_chunk_searchchunkresponse_end_offset\}

###### id \{#operation-search_index_v1_context_search_indexes_index_name_search_post_responses_200_application-json_hits_searchhitresponse_chunk_searchchunkresponse_id\}

###### locator \{#operation-search_index_v1_context_search_indexes_index_name_search_post_responses_200_application-json_hits_searchhitresponse_chunk_searchchunkresponse_locator\}

###### metadata \{#operation-search_index_v1_context_search_indexes_index_name_search_post_responses_200_application-json_hits_searchhitresponse_chunk_searchchunkresponse_metadata\}

###### parent_ref \{#operation-search_index_v1_context_search_indexes_index_name_search_post_responses_200_application-json_hits_searchhitresponse_chunk_searchchunkresponse_parent_ref\}

###### source_id \{#operation-search_index_v1_context_search_indexes_index_name_search_post_responses_200_application-json_hits_searchhitresponse_chunk_searchchunkresponse_source_id\}

###### start_offset \{#operation-search_index_v1_context_search_indexes_index_name_search_post_responses_200_application-json_hits_searchhitresponse_chunk_searchchunkresponse_start_offset\}

###### distance \{#operation-search_index_v1_context_search_indexes_index_name_search_post_responses_200_application-json_hits_searchhitresponse_distance\}

###### index_name \{#operation-search_index_v1_context_search_indexes_index_name_search_post_responses_200_application-json_hits_searchhitresponse_index_name\}

###### score \{#operation-search_index_v1_context_search_indexes_index_name_search_post_responses_200_application-json_hits_searchhitresponse_score\}

### <b>POST</b> /v1/context/search-indexes/\{index\_name\}/navigate \{#operation-navigate_index_v1_context_search_indexes_index_name_navigate_post\}

_Navigate to adjacent chunks_

Returns the chunks adjacent to a position within a source, in reading order. NEXT fetches chunks at or after the end offset; PREVIOUS fetches chunks before the start offset. A 200 with an empty list means the source exists but no chunk falls in the requested direction; a 404 means the source has no chunks at all.

cURL

```curl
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
```

#### Parameters \{#operation-navigate_index_v1_context_search_indexes_index_name_navigate_post_parameters\}

###### index_name \{#operation-navigate_index_v1_context_search_indexes_index_name_navigate_post_parameters_index_name\}

#### Request Example \{#operation-navigate_index_v1_context_search_indexes_index_name_navigate_post_request-examples\}

```json
{
  "direction": "next",
  "end_offset": 87,
  "source_id": "ipsum eiusmod",
  "start_offset": 14
}
```

#### Request Body \{#operation-navigate_index_v1_context_search_indexes_index_name_navigate_post_request\}

###### content_type \{#operation-navigate_index_v1_context_search_indexes_index_name_navigate_post_request_content_type\}

_Default Value:_ `"content"`

###### direction \{#operation-navigate_index_v1_context_search_indexes_index_name_navigate_post_request_direction\}

###### end_offset \{#operation-navigate_index_v1_context_search_indexes_index_name_navigate_post_request_end_offset\}

###### source_id \{#operation-navigate_index_v1_context_search_indexes_index_name_navigate_post_request_source_id\}

###### start_offset \{#operation-navigate_index_v1_context_search_indexes_index_name_navigate_post_request_start_offset\}

###### top_k \{#operation-navigate_index_v1_context_search_indexes_index_name_navigate_post_request_top_k\}

_Default Value:_ `1`

#### Responses Examples \{#operation-navigate_index_v1_context_search_indexes_index_name_navigate_post_responses-examples\}

200

```json
{
  "chunks": [
    {
      "chunk_type": "ipsum eiusmod",
      "content": "consequat do",
      "end_offset": null,
      "id": "reprehenderit ut dolore",
      "locator": "occaecat dolor sit",
      "source_id": "nostrud",
      "start_offset": null
    }
  ]
}
```

#### Responses \{#operation-navigate_index_v1_context_search_indexes_index_name_navigate_post_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### chunks \{#operation-navigate_index_v1_context_search_indexes_index_name_navigate_post_responses_200_application-json_chunks\}

##### NavigationChunkResponse \{#operation-navigate_index_v1_context_search_indexes_index_name_navigate_post_responses_200_application-json_chunks_navigationchunkresponse\}

Wire chunk for navigation: same atom fields as search, no rank fields.

###### AdditionalProperties \{#operation-navigate_index_v1_context_search_indexes_index_name_navigate_post_responses_200_application-json_chunks_navigationchunkresponse_additionalproperties\}

###### chunk_type \{#operation-navigate_index_v1_context_search_indexes_index_name_navigate_post_responses_200_application-json_chunks_navigationchunkresponse_chunk_type\}

###### content \{#operation-navigate_index_v1_context_search_indexes_index_name_navigate_post_responses_200_application-json_chunks_navigationchunkresponse_content\}

###### end_offset \{#operation-navigate_index_v1_context_search_indexes_index_name_navigate_post_responses_200_application-json_chunks_navigationchunkresponse_end_offset\}

###### id \{#operation-navigate_index_v1_context_search_indexes_index_name_navigate_post_responses_200_application-json_chunks_navigationchunkresponse_id\}

###### locator \{#operation-navigate_index_v1_context_search_indexes_index_name_navigate_post_responses_200_application-json_chunks_navigationchunkresponse_locator\}

###### metadata \{#operation-navigate_index_v1_context_search_indexes_index_name_navigate_post_responses_200_application-json_chunks_navigationchunkresponse_metadata\}

###### parent_ref \{#operation-navigate_index_v1_context_search_indexes_index_name_navigate_post_responses_200_application-json_chunks_navigationchunkresponse_parent_ref\}

###### source_id \{#operation-navigate_index_v1_context_search_indexes_index_name_navigate_post_responses_200_application-json_chunks_navigationchunkresponse_source_id\}

###### start_offset \{#operation-navigate_index_v1_context_search_indexes_index_name_navigate_post_responses_200_application-json_chunks_navigationchunkresponse_start_offset\}

### <b>POST</b> /v1/context/search-indexes/\{index\_name\}/read \{#operation-read_index_v1_context_search_indexes_index_name_read_post\}

_Read chunks within a span_

Returns the chunks of a source whose span falls within [start_offset, end_offset). Either bound may be omitted to leave that side open. A 200 with an empty list means the source exists but no chunk falls in the range; a 404 means the source has no chunks at all.

cURL

```curl
curl https://api.mistral.ai/v1/context/search-indexes/{index_name}/read \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "source_id": "ipsum eiusmod"
}'
```

#### Parameters \{#operation-read_index_v1_context_search_indexes_index_name_read_post_parameters\}

###### index_name \{#operation-read_index_v1_context_search_indexes_index_name_read_post_parameters_index_name\}

#### Request Example \{#operation-read_index_v1_context_search_indexes_index_name_read_post_request-examples\}

```json
{
  "source_id": "ipsum eiusmod"
}
```

#### Request Body \{#operation-read_index_v1_context_search_indexes_index_name_read_post_request\}

###### content_type \{#operation-read_index_v1_context_search_indexes_index_name_read_post_request_content_type\}

_Default Value:_ `"content"`

###### end_offset \{#operation-read_index_v1_context_search_indexes_index_name_read_post_request_end_offset\}

###### source_id \{#operation-read_index_v1_context_search_indexes_index_name_read_post_request_source_id\}

###### start_offset \{#operation-read_index_v1_context_search_indexes_index_name_read_post_request_start_offset\}

###### top_k \{#operation-read_index_v1_context_search_indexes_index_name_read_post_request_top_k\}

_Default Value:_ `20`

#### Responses Examples \{#operation-read_index_v1_context_search_indexes_index_name_read_post_responses-examples\}

200

```json
{
  "chunks": [
    {
      "chunk_type": "ipsum eiusmod",
      "content": "consequat do",
      "end_offset": null,
      "id": "reprehenderit ut dolore",
      "locator": "occaecat dolor sit",
      "source_id": "nostrud",
      "start_offset": null
    }
  ]
}
```

#### Responses \{#operation-read_index_v1_context_search_indexes_index_name_read_post_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### chunks \{#operation-read_index_v1_context_search_indexes_index_name_read_post_responses_200_application-json_chunks\}

##### NavigationChunkResponse \{#operation-read_index_v1_context_search_indexes_index_name_read_post_responses_200_application-json_chunks_navigationchunkresponse\}

Wire chunk for navigation: same atom fields as search, no rank fields.

###### AdditionalProperties \{#operation-read_index_v1_context_search_indexes_index_name_read_post_responses_200_application-json_chunks_navigationchunkresponse_additionalproperties\}

###### chunk_type \{#operation-read_index_v1_context_search_indexes_index_name_read_post_responses_200_application-json_chunks_navigationchunkresponse_chunk_type\}

###### content \{#operation-read_index_v1_context_search_indexes_index_name_read_post_responses_200_application-json_chunks_navigationchunkresponse_content\}

###### end_offset \{#operation-read_index_v1_context_search_indexes_index_name_read_post_responses_200_application-json_chunks_navigationchunkresponse_end_offset\}

###### id \{#operation-read_index_v1_context_search_indexes_index_name_read_post_responses_200_application-json_chunks_navigationchunkresponse_id\}

###### locator \{#operation-read_index_v1_context_search_indexes_index_name_read_post_responses_200_application-json_chunks_navigationchunkresponse_locator\}

###### metadata \{#operation-read_index_v1_context_search_indexes_index_name_read_post_responses_200_application-json_chunks_navigationchunkresponse_metadata\}

###### parent_ref \{#operation-read_index_v1_context_search_indexes_index_name_read_post_responses_200_application-json_chunks_navigationchunkresponse_parent_ref\}

###### source_id \{#operation-read_index_v1_context_search_indexes_index_name_read_post_responses_200_application-json_chunks_navigationchunkresponse_source_id\}

###### start_offset \{#operation-read_index_v1_context_search_indexes_index_name_read_post_responses_200_application-json_chunks_navigationchunkresponse_start_offset\}

### <b>POST</b> /v1/context/search-indexes/\{index\_name\}/grep \{#operation-grep_index_v1_context_search_indexes_index_name_grep_post\}

_Grep for a pattern within a source_

Lexical substring match within a single source, in reading order. PHRASE mode matches the pattern literally (whitespace-sensitive, case-insensitive); TERM mode requires every whitespace-split token present in any order. A 200 with an empty list means the source exists but no chunk matched; a 404 means the source has no chunks at all.

cURL

```curl
curl https://api.mistral.ai/v1/context/search-indexes/{index_name}/grep \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "pattern": "ipsum eiusmod",
  "source_id": "consequat do"
}'
```

#### Parameters \{#operation-grep_index_v1_context_search_indexes_index_name_grep_post_parameters\}

###### index_name \{#operation-grep_index_v1_context_search_indexes_index_name_grep_post_parameters_index_name\}

#### Request Example \{#operation-grep_index_v1_context_search_indexes_index_name_grep_post_request-examples\}

```json
{
  "pattern": "ipsum eiusmod",
  "source_id": "consequat do"
}
```

#### Request Body \{#operation-grep_index_v1_context_search_indexes_index_name_grep_post_request\}

###### content_type \{#operation-grep_index_v1_context_search_indexes_index_name_grep_post_request_content_type\}

_Default Value:_ `"content"`

###### mode \{#operation-grep_index_v1_context_search_indexes_index_name_grep_post_request_mode\}

###### pattern \{#operation-grep_index_v1_context_search_indexes_index_name_grep_post_request_pattern\}

###### source_id \{#operation-grep_index_v1_context_search_indexes_index_name_grep_post_request_source_id\}

###### top_k \{#operation-grep_index_v1_context_search_indexes_index_name_grep_post_request_top_k\}

_Default Value:_ `5`

#### Responses Examples \{#operation-grep_index_v1_context_search_indexes_index_name_grep_post_responses-examples\}

200

```json
{
  "chunks": [
    {
      "chunk_type": "ipsum eiusmod",
      "content": "consequat do",
      "end_offset": null,
      "id": "reprehenderit ut dolore",
      "locator": "occaecat dolor sit",
      "source_id": "nostrud",
      "start_offset": null
    }
  ]
}
```

#### Responses \{#operation-grep_index_v1_context_search_indexes_index_name_grep_post_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### chunks \{#operation-grep_index_v1_context_search_indexes_index_name_grep_post_responses_200_application-json_chunks\}

##### NavigationChunkResponse \{#operation-grep_index_v1_context_search_indexes_index_name_grep_post_responses_200_application-json_chunks_navigationchunkresponse\}

Wire chunk for navigation: same atom fields as search, no rank fields.

###### AdditionalProperties \{#operation-grep_index_v1_context_search_indexes_index_name_grep_post_responses_200_application-json_chunks_navigationchunkresponse_additionalproperties\}

###### chunk_type \{#operation-grep_index_v1_context_search_indexes_index_name_grep_post_responses_200_application-json_chunks_navigationchunkresponse_chunk_type\}

###### content \{#operation-grep_index_v1_context_search_indexes_index_name_grep_post_responses_200_application-json_chunks_navigationchunkresponse_content\}

###### end_offset \{#operation-grep_index_v1_context_search_indexes_index_name_grep_post_responses_200_application-json_chunks_navigationchunkresponse_end_offset\}

###### id \{#operation-grep_index_v1_context_search_indexes_index_name_grep_post_responses_200_application-json_chunks_navigationchunkresponse_id\}

###### locator \{#operation-grep_index_v1_context_search_indexes_index_name_grep_post_responses_200_application-json_chunks_navigationchunkresponse_locator\}

###### metadata \{#operation-grep_index_v1_context_search_indexes_index_name_grep_post_responses_200_application-json_chunks_navigationchunkresponse_metadata\}

###### parent_ref \{#operation-grep_index_v1_context_search_indexes_index_name_grep_post_responses_200_application-json_chunks_navigationchunkresponse_parent_ref\}

###### source_id \{#operation-grep_index_v1_context_search_indexes_index_name_grep_post_responses_200_application-json_chunks_navigationchunkresponse_source_id\}

###### start_offset \{#operation-grep_index_v1_context_search_indexes_index_name_grep_post_responses_200_application-json_chunks_navigationchunkresponse_start_offset\}

### <b>GET</b> /v1/context/search-indexes/\{index\_name\}/chunks/\{chunk\_id\} \{#operation-get_chunk_index_v1_context_search_indexes_index_name_chunks_chunk_id_get\}

_Get a single chunk by id_

Returns a single chunk by its canonical id. A 404 means no chunk with that id exists in the index.

cURL

```curl
curl https://api.mistral.ai/v1/context/search-indexes/{index_name}/chunks/{chunk_id} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_chunk_index_v1_context_search_indexes_index_name_chunks_chunk_id_get_parameters\}

###### index_name \{#operation-get_chunk_index_v1_context_search_indexes_index_name_chunks_chunk_id_get_parameters_index_name\}

###### chunk_id \{#operation-get_chunk_index_v1_context_search_indexes_index_name_chunks_chunk_id_get_parameters_chunk_id\}

#### Responses Examples \{#operation-get_chunk_index_v1_context_search_indexes_index_name_chunks_chunk_id_get_responses-examples\}

200

```json
{
  "chunks": [
    {
      "chunk_type": "ipsum eiusmod",
      "content": "consequat do",
      "end_offset": null,
      "id": "reprehenderit ut dolore",
      "locator": "occaecat dolor sit",
      "source_id": "nostrud",
      "start_offset": null
    }
  ]
}
```

#### Responses \{#operation-get_chunk_index_v1_context_search_indexes_index_name_chunks_chunk_id_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### chunks \{#operation-get_chunk_index_v1_context_search_indexes_index_name_chunks_chunk_id_get_responses_200_application-json_chunks\}

##### NavigationChunkResponse \{#operation-get_chunk_index_v1_context_search_indexes_index_name_chunks_chunk_id_get_responses_200_application-json_chunks_navigationchunkresponse\}

Wire chunk for navigation: same atom fields as search, no rank fields.

###### AdditionalProperties \{#operation-get_chunk_index_v1_context_search_indexes_index_name_chunks_chunk_id_get_responses_200_application-json_chunks_navigationchunkresponse_additionalproperties\}

###### chunk_type \{#operation-get_chunk_index_v1_context_search_indexes_index_name_chunks_chunk_id_get_responses_200_application-json_chunks_navigationchunkresponse_chunk_type\}

###### content \{#operation-get_chunk_index_v1_context_search_indexes_index_name_chunks_chunk_id_get_responses_200_application-json_chunks_navigationchunkresponse_content\}

###### end_offset \{#operation-get_chunk_index_v1_context_search_indexes_index_name_chunks_chunk_id_get_responses_200_application-json_chunks_navigationchunkresponse_end_offset\}

###### id \{#operation-get_chunk_index_v1_context_search_indexes_index_name_chunks_chunk_id_get_responses_200_application-json_chunks_navigationchunkresponse_id\}

###### locator \{#operation-get_chunk_index_v1_context_search_indexes_index_name_chunks_chunk_id_get_responses_200_application-json_chunks_navigationchunkresponse_locator\}

###### metadata \{#operation-get_chunk_index_v1_context_search_indexes_index_name_chunks_chunk_id_get_responses_200_application-json_chunks_navigationchunkresponse_metadata\}

###### parent_ref \{#operation-get_chunk_index_v1_context_search_indexes_index_name_chunks_chunk_id_get_responses_200_application-json_chunks_navigationchunkresponse_parent_ref\}

###### source_id \{#operation-get_chunk_index_v1_context_search_indexes_index_name_chunks_chunk_id_get_responses_200_application-json_chunks_navigationchunkresponse_source_id\}

###### start_offset \{#operation-get_chunk_index_v1_context_search_indexes_index_name_chunks_chunk_id_get_responses_200_application-json_chunks_navigationchunkresponse_start_offset\}

### <b>GET</b> /v1/context/search-indexes/\{index\_name\}/summary\_field/\{language\} \{#operation-get_managed_index_summary_v1_context_search_indexes_index_name_summary_field_language_get\}

_Get Managed Index Summary_

Retrieve the summary field for a managed index if it exists

cURL

```curl
curl https://api.mistral.ai/v1/context/search-indexes/{index_name}/summary_field/{language} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_managed_index_summary_v1_context_search_indexes_index_name_summary_field_language_get_parameters\}

###### language \{#operation-get_managed_index_summary_v1_context_search_indexes_index_name_summary_field_language_get_parameters_language\}

###### index_name \{#operation-get_managed_index_summary_v1_context_search_indexes_index_name_summary_field_language_get_parameters_index_name\}

#### Responses Examples \{#operation-get_managed_index_summary_v1_context_search_indexes_index_name_summary_field_language_get_responses-examples\}

200

```json
{
  "content": "ipsum eiusmod",
  "status": "handwritten",
  "translated": false
}
```

#### Responses \{#operation-get_managed_index_summary_v1_context_search_indexes_index_name_summary_field_language_get_responses\}

200

Successful Response

###### content \{#operation-get_managed_index_summary_v1_context_search_indexes_index_name_summary_field_language_get_responses_200_application-json_content\}

###### status \{#operation-get_managed_index_summary_v1_context_search_indexes_index_name_summary_field_language_get_responses_200_application-json_status\}

###### translated \{#operation-get_managed_index_summary_v1_context_search_indexes_index_name_summary_field_language_get_responses_200_application-json_translated\}

### <b>PUT</b> /v1/context/search-indexes/\{index\_name\}/summary\_field/\{language\} \{#operation-set_managed_index_summary_v1_context_search_indexes_index_name_summary_field_language_put\}

_Set Managed Index Summary_

Update the summary field for a managed index

cURL

```curl
curl https://api.mistral.ai/v1/context/search-indexes/{index_name}/summary_field/{language} \
 -X PUT \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "content": "ipsum eiusmod",
  "status": "handwritten",
  "translated": false
}'
```

#### Parameters \{#operation-set_managed_index_summary_v1_context_search_indexes_index_name_summary_field_language_put_parameters\}

###### language \{#operation-set_managed_index_summary_v1_context_search_indexes_index_name_summary_field_language_put_parameters_language\}

###### index_name \{#operation-set_managed_index_summary_v1_context_search_indexes_index_name_summary_field_language_put_parameters_index_name\}

#### Request Example \{#operation-set_managed_index_summary_v1_context_search_indexes_index_name_summary_field_language_put_request-examples\}

```json
{
  "content": "ipsum eiusmod",
  "status": "handwritten",
  "translated": false
}
```

#### Request Body \{#operation-set_managed_index_summary_v1_context_search_indexes_index_name_summary_field_language_put_request\}

###### content \{#operation-set_managed_index_summary_v1_context_search_indexes_index_name_summary_field_language_put_request_content\}

###### status \{#operation-set_managed_index_summary_v1_context_search_indexes_index_name_summary_field_language_put_request_status\}

###### translated \{#operation-set_managed_index_summary_v1_context_search_indexes_index_name_summary_field_language_put_request_translated\}

#### Responses Examples \{#operation-set_managed_index_summary_v1_context_search_indexes_index_name_summary_field_language_put_responses-examples\}

200

```json
null
```

#### Responses \{#operation-set_managed_index_summary_v1_context_search_indexes_index_name_summary_field_language_put_responses\}

200

Successful Response

### <b>POST</b> /v1/context/search-indexes/\{index\_name\}/summary\_field/\{language\} \{#operation-generate_managed_index_summary_post_v1_context_search_indexes_index_name_summary_field_language_post\}

_Generate a summary field for a managed index_

Streams a summary for the managed index in chunks of json.

The first chunk contains metadata for the summary, the following contain
chunks of 'content' that should be joined together to form a full summary.

If force is true, regenerate the requested language even if a summary
already exists.

cURL

```curl
curl https://api.mistral.ai/v1/context/search-indexes/{index_name}/summary_field/{language} \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-generate_managed_index_summary_post_v1_context_search_indexes_index_name_summary_field_language_post_parameters\}

###### language \{#operation-generate_managed_index_summary_post_v1_context_search_indexes_index_name_summary_field_language_post_parameters_language\}

###### index_name \{#operation-generate_managed_index_summary_post_v1_context_search_indexes_index_name_summary_field_language_post_parameters_index_name\}

###### force \{#operation-generate_managed_index_summary_post_v1_context_search_indexes_index_name_summary_field_language_post_parameters_force\}

Regenerate the summary even if one already exists for this language

#### Responses Examples \{#operation-generate_managed_index_summary_post_v1_context_search_indexes_index_name_summary_field_language_post_responses-examples\}

200

```json
"{}"
```

#### Responses \{#operation-generate_managed_index_summary_post_v1_context_search_indexes_index_name_summary_field_language_post_responses\}

200

<FrontMatterDisplayType
/>

Successful Response

##### SummaryMetadata \{#operation-generate_managed_index_summary_post_v1_context_search_indexes_index_name_summary_field_language_post_responses_200_application-x-ndjson_summarymetadata\}

Summary content. Expected to be the first value returned.

###### status \{#operation-generate_managed_index_summary_post_v1_context_search_indexes_index_name_summary_field_language_post_responses_200_application-x-ndjson_summarymetadata_status\}

###### translated \{#operation-generate_managed_index_summary_post_v1_context_search_indexes_index_name_summary_field_language_post_responses_200_application-x-ndjson_summarymetadata_translated\}

##### SummaryChunk \{#operation-generate_managed_index_summary_post_v1_context_search_indexes_index_name_summary_field_language_post_responses_200_application-x-ndjson_summarychunk\}

Regular content.

###### content \{#operation-generate_managed_index_summary_post_v1_context_search_indexes_index_name_summary_field_language_post_responses_200_application-x-ndjson_summarychunk_content\}

##### SummaryError \{#operation-generate_managed_index_summary_post_v1_context_search_indexes_index_name_summary_field_language_post_responses_200_application-x-ndjson_summaryerror\}

If an error is encountered while streaming responses this is returned.

###### error \{#operation-generate_managed_index_summary_post_v1_context_search_indexes_index_name_summary_field_language_post_responses_200_application-x-ndjson_summaryerror_error\}
