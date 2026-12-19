# Beta Observability Logs

Source: /api/endpoint/beta/observability/logs

> (beta) Observability API - logs.

## Beta Observability Logs Endpoints

(beta) Observability API - logs.

### <b>POST</b> /v1/observability/logs/search \{#operation-search_logs_v1_observability_logs_search_post\}

_Search logs_

Search logs

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.beta.observability.logs.search(page_size=50, order="desc")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/logs/search \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Parameters \{#operation-search_logs_v1_observability_logs_search_post_parameters\}

###### from \{#operation-search_logs_v1_observability_logs_search_post_parameters_from\}

###### to \{#operation-search_logs_v1_observability_logs_search_post_parameters_to\}

###### page_size \{#operation-search_logs_v1_observability_logs_search_post_parameters_page_size\}

###### cursor \{#operation-search_logs_v1_observability_logs_search_post_parameters_cursor\}

#### Request Example \{#operation-search_logs_v1_observability_logs_search_post_request-examples\}

```json
{}
```

#### Request Body \{#operation-search_logs_v1_observability_logs_search_post_request\}

###### order \{#operation-search_logs_v1_observability_logs_search_post_request_order\}

_Default Value:_ `"desc"`

###### search_expression \{#operation-search_logs_v1_observability_logs_search_post_request_search_expression\}

#### Responses Examples \{#operation-search_logs_v1_observability_logs_search_post_responses-examples\}

200

```json
{
  "logs": {}
}
```

#### Responses \{#operation-search_logs_v1_observability_logs_search_post_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### logs \{#operation-search_logs_v1_observability_logs_search_post_responses_200_application-json_logs\}

##### FeedResultGetLog \{#operation-search_logs_v1_observability_logs_search_post_responses_200_application-json_logs_feedresultgetlog\}

###### cursor \{#operation-search_logs_v1_observability_logs_search_post_responses_200_application-json_logs_feedresultgetlog_cursor\}

###### next \{#operation-search_logs_v1_observability_logs_search_post_responses_200_application-json_logs_feedresultgetlog_next\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### results \{#operation-search_logs_v1_observability_logs_search_post_responses_200_application-json_logs_feedresultgetlog_results\}

##### GetLog \{#operation-search_logs_v1_observability_logs_search_post_responses_200_application-json_logs_feedresultgetlog_results_getlog\}

###### body \{#operation-search_logs_v1_observability_logs_search_post_responses_200_application-json_logs_feedresultgetlog_results_getlog_body\}

###### customer_id \{#operation-search_logs_v1_observability_logs_search_post_responses_200_application-json_logs_feedresultgetlog_results_getlog_customer_id\}

###### event_name \{#operation-search_logs_v1_observability_logs_search_post_responses_200_application-json_logs_feedresultgetlog_results_getlog_event_name\}

###### log_attributes \{#operation-search_logs_v1_observability_logs_search_post_responses_200_application-json_logs_feedresultgetlog_results_getlog_log_attributes\}

###### organization_id \{#operation-search_logs_v1_observability_logs_search_post_responses_200_application-json_logs_feedresultgetlog_results_getlog_organization_id\}

###### resource_attributes \{#operation-search_logs_v1_observability_logs_search_post_responses_200_application-json_logs_feedresultgetlog_results_getlog_resource_attributes\}

###### resource_schema_url \{#operation-search_logs_v1_observability_logs_search_post_responses_200_application-json_logs_feedresultgetlog_results_getlog_resource_schema_url\}

###### scope_attributes \{#operation-search_logs_v1_observability_logs_search_post_responses_200_application-json_logs_feedresultgetlog_results_getlog_scope_attributes\}

###### scope_name \{#operation-search_logs_v1_observability_logs_search_post_responses_200_application-json_logs_feedresultgetlog_results_getlog_scope_name\}

###### scope_schema_url \{#operation-search_logs_v1_observability_logs_search_post_responses_200_application-json_logs_feedresultgetlog_results_getlog_scope_schema_url\}

###### scope_version \{#operation-search_logs_v1_observability_logs_search_post_responses_200_application-json_logs_feedresultgetlog_results_getlog_scope_version\}

###### service_account_id \{#operation-search_logs_v1_observability_logs_search_post_responses_200_application-json_logs_feedresultgetlog_results_getlog_service_account_id\}

_Default Value:_ `""`

###### service_name \{#operation-search_logs_v1_observability_logs_search_post_responses_200_application-json_logs_feedresultgetlog_results_getlog_service_name\}

###### severity_number \{#operation-search_logs_v1_observability_logs_search_post_responses_200_application-json_logs_feedresultgetlog_results_getlog_severity_number\}

###### severity_text \{#operation-search_logs_v1_observability_logs_search_post_responses_200_application-json_logs_feedresultgetlog_results_getlog_severity_text\}

###### span_id \{#operation-search_logs_v1_observability_logs_search_post_responses_200_application-json_logs_feedresultgetlog_results_getlog_span_id\}

###### timestamp \{#operation-search_logs_v1_observability_logs_search_post_responses_200_application-json_logs_feedresultgetlog_results_getlog_timestamp\}

###### trace_flags \{#operation-search_logs_v1_observability_logs_search_post_responses_200_application-json_logs_feedresultgetlog_results_getlog_trace_flags\}

###### trace_id \{#operation-search_logs_v1_observability_logs_search_post_responses_200_application-json_logs_feedresultgetlog_results_getlog_trace_id\}

###### user_id \{#operation-search_logs_v1_observability_logs_search_post_responses_200_application-json_logs_feedresultgetlog_results_getlog_user_id\}

###### workspace_id \{#operation-search_logs_v1_observability_logs_search_post_responses_200_application-json_logs_feedresultgetlog_results_getlog_workspace_id\}

### <b>GET</b> /v1/observability/logs/fields \{#operation-get_log_fields_v1_observability_logs_fields_get\}

_Get log field definitions_

Get log field definitions

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.beta.observability.logs.list()

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/logs/fields \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Responses Examples \{#operation-get_log_fields_v1_observability_logs_fields_get_responses-examples\}

200

```json
{
  "field_definitions": [
    {
      "label": "ipsum eiusmod",
      "name": "consequat do",
      "supported_aggregations": [
        "count"
      ],
      "supported_operators": [
        "eq"
      ],
      "type": "ENUM"
    }
  ]
}
```

#### Responses \{#operation-get_log_fields_v1_observability_logs_fields_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### field_definitions \{#operation-get_log_fields_v1_observability_logs_fields_get_responses_200_application-json_field_definitions\}

##### OtelFieldDefinition \{#operation-get_log_fields_v1_observability_logs_fields_get_responses_200_application-json_field_definitions_otelfielddefinition\}

###### group \{#operation-get_log_fields_v1_observability_logs_fields_get_responses_200_application-json_field_definitions_otelfielddefinition_group\}

###### label \{#operation-get_log_fields_v1_observability_logs_fields_get_responses_200_application-json_field_definitions_otelfielddefinition_label\}

###### name \{#operation-get_log_fields_v1_observability_logs_fields_get_responses_200_application-json_field_definitions_otelfielddefinition_name\}

###### source_attribute_key \{#operation-get_log_fields_v1_observability_logs_fields_get_responses_200_application-json_field_definitions_otelfielddefinition_source_attribute_key\}

Raw OpenTelemetry attribute key this field is projected from, whether a span attribute (e.g. `gen_ai.request.model` for `request_model`) or a resource attribute (e.g. `service.name` for `service_name`). None when the field is a native OTLP field (like `span_name` or `trace_id`) or a nested attribute map (like `span_attributes`).

###### supported_aggregations \{#operation-get_log_fields_v1_observability_logs_fields_get_responses_200_application-json_field_definitions_otelfielddefinition_supported_aggregations\}

###### supported_operators \{#operation-get_log_fields_v1_observability_logs_fields_get_responses_200_application-json_field_definitions_otelfielddefinition_supported_operators\}

###### type \{#operation-get_log_fields_v1_observability_logs_fields_get_responses_200_application-json_field_definitions_otelfielddefinition_type\}

### <b>GET</b> /v1/observability/logs/fields/\{field\_name\}/options \{#operation-get_log_field_options_v1_observability_logs_fields_field_name_options_get\}

_Get options for a log field_

Get options for a log field

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.beta.observability.logs.fetch_options(field_name="<value>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/logs/fields/{field_name}/options \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_log_field_options_v1_observability_logs_fields_field_name_options_get_parameters\}

###### field_name \{#operation-get_log_field_options_v1_observability_logs_fields_field_name_options_get_parameters_field_name\}

###### from \{#operation-get_log_field_options_v1_observability_logs_fields_field_name_options_get_parameters_from\}

###### to \{#operation-get_log_field_options_v1_observability_logs_fields_field_name_options_get_parameters_to\}

#### Responses Examples \{#operation-get_log_field_options_v1_observability_logs_fields_field_name_options_get_responses-examples\}

200

```json
{
  "options": null
}
```

#### Responses \{#operation-get_log_field_options_v1_observability_logs_fields_field_name_options_get_responses\}

200

Successful Response

###### options \{#operation-get_log_field_options_v1_observability_logs_fields_field_name_options_get_responses_200_application-json_options\}
