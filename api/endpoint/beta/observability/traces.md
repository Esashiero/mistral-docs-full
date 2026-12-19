# Beta Observability Traces

Source: /api/endpoint/beta/observability/traces

> (beta) Observability API - traces.

## Beta Observability Traces Endpoints

(beta) Observability API - traces.

### <b>POST</b> /v1/observability/traces/search \{#operation-search_traces_v1_observability_traces_search_post\}

_Search traces_

Search traces

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.traces.search({
    tracesRequest: {},
  });

  console.log(result);
}

run();

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.beta.observability.traces.search(page_size=50)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/traces/search \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Parameters \{#operation-search_traces_v1_observability_traces_search_post_parameters\}

###### from \{#operation-search_traces_v1_observability_traces_search_post_parameters_from\}

###### to \{#operation-search_traces_v1_observability_traces_search_post_parameters_to\}

###### page_size \{#operation-search_traces_v1_observability_traces_search_post_parameters_page_size\}

###### cursor \{#operation-search_traces_v1_observability_traces_search_post_parameters_cursor\}

#### Request Example \{#operation-search_traces_v1_observability_traces_search_post_request-examples\}

```json
{}
```

#### Request Body \{#operation-search_traces_v1_observability_traces_search_post_request\}

###### search_expression \{#operation-search_traces_v1_observability_traces_search_post_request_search_expression\}

Filter expression. Trace fields (e.g. `service_name`, `error_count`, `models_used`) are evaluated on the aggregated trace. Span attribute fields (e.g. `temporalWorkflowID`, `wf.type`, `gen_ai.provider.name`) are evaluated on the spans of the trace: a trace matches when one of its spans matches. Span attribute conditions combined with AND must hold on the same span, e.g. `temporalWorkflowID = 'wf-1' AND wf.type = 'activity'` only matches traces with a span carrying both attributes. Results are always one row per trace.

#### Responses Examples \{#operation-search_traces_v1_observability_traces_search_post_responses-examples\}

200

```json
{
  "traces": {}
}
```

#### Responses \{#operation-search_traces_v1_observability_traces_search_post_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### traces \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces\}

##### FeedResultGetTrace \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace\}

###### cursor \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_cursor\}

###### next \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_next\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### results \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results\}

##### GetTrace \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace\}

###### agent_id \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_agent_id\}

###### agent_name \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_agent_name\}

###### cache_creation_input_tokens \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_cache_creation_input_tokens\}

###### cache_read_input_tokens \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_cache_read_input_tokens\}

###### conversation_id \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_conversation_id\}

###### customer_id \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_customer_id\}

###### duration_ns \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_duration_ns\}

###### end_time \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_end_time\}

###### environment \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_environment\}

###### error_count \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_error_count\}

###### evaluation_count \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_evaluation_count\}

###### first_turn_last_input_message \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_first_turn_last_input_message\}

###### first_turn_last_output_message \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_first_turn_last_output_message\}

###### gen_ai_span_count \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_gen_ai_span_count\}

###### input_tokens \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_input_tokens\}

###### last_turn_last_input_message \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_last_turn_last_input_message\}

###### last_turn_last_output_message \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_last_turn_last_output_message\}

###### llm_call_count \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_llm_call_count\}

###### models_used \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_models_used\}

###### organization_id \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_organization_id\}

###### output_tokens \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_output_tokens\}

###### retrieval_count \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_retrieval_count\}

###### root_span_id \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_root_span_id\}

###### root_span_name \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_root_span_name\}

###### service_account_id \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_service_account_id\}

_Default Value:_ `""`

###### service_name \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_service_name\}

###### span_count \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_span_count\}

###### start_time \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_start_time\}

###### status_code \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_status_code\}

###### tool_call_count \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_tool_call_count\}

###### tools_used \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_tools_used\}

###### trace_id \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_trace_id\}

###### user_id \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_user_id\}

###### workflow_name \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_workflow_name\}

###### workspace_id \{#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace_results_gettrace_workspace_id\}

### <b>POST</b> /v1/observability/traces/aggregate \{#operation-aggregate_traces_v1_observability_traces_aggregate_post\}

_Aggregate traces_

Aggregate traces

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.traces.aggregate({
    aggregationRequest: {
      metric: {
        measure: "<value>",
        aggregation: "p95",
      },
    },
  });

  console.log(result);
}

run();

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.beta.observability.traces.aggregate(metric={
        "measure": "<value>",
        "aggregation": "p95",
    }, limit=1000)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/traces/aggregate \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "metric": {
    "aggregation": "count",
    "measure": "ipsum eiusmod"
  }
}'
```

#### Parameters \{#operation-aggregate_traces_v1_observability_traces_aggregate_post_parameters\}

###### from \{#operation-aggregate_traces_v1_observability_traces_aggregate_post_parameters_from\}

###### to \{#operation-aggregate_traces_v1_observability_traces_aggregate_post_parameters_to\}

#### Request Example \{#operation-aggregate_traces_v1_observability_traces_aggregate_post_request-examples\}

```json
{
  "metric": {
    "aggregation": "count",
    "measure": "ipsum eiusmod"
  }
}
```

#### Request Body \{#operation-aggregate_traces_v1_observability_traces_aggregate_post_request\}

###### dimensions \{#operation-aggregate_traces_v1_observability_traces_aggregate_post_request_dimensions\}

###### limit \{#operation-aggregate_traces_v1_observability_traces_aggregate_post_request_limit\}

_Default Value:_ `1000`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### metric \{#operation-aggregate_traces_v1_observability_traces_aggregate_post_request_metric\}

##### MetricDefinition \{#operation-aggregate_traces_v1_observability_traces_aggregate_post_request_metric_metricdefinition\}

###### aggregation \{#operation-aggregate_traces_v1_observability_traces_aggregate_post_request_metric_metricdefinition_aggregation\}

###### measure \{#operation-aggregate_traces_v1_observability_traces_aggregate_post_request_metric_metricdefinition_measure\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### order_by \{#operation-aggregate_traces_v1_observability_traces_aggregate_post_request_order_by\}

##### OrderByClause \{#operation-aggregate_traces_v1_observability_traces_aggregate_post_request_order_by_orderbyclause\}

###### direction \{#operation-aggregate_traces_v1_observability_traces_aggregate_post_request_order_by_orderbyclause_direction\}

_Default Value:_ `"asc"`

###### field \{#operation-aggregate_traces_v1_observability_traces_aggregate_post_request_order_by_orderbyclause_field\}

###### search_expression \{#operation-aggregate_traces_v1_observability_traces_aggregate_post_request_search_expression\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### time_dimension \{#operation-aggregate_traces_v1_observability_traces_aggregate_post_request_time_dimension\}

##### TimeDimension \{#operation-aggregate_traces_v1_observability_traces_aggregate_post_request_time_dimension_timedimension\}

###### granularity \{#operation-aggregate_traces_v1_observability_traces_aggregate_post_request_time_dimension_timedimension_granularity\}

#### Responses Examples \{#operation-aggregate_traces_v1_observability_traces_aggregate_post_responses-examples\}

200

```json
{
  "data": [
    {
      "metric_name": "ipsum eiusmod"
    }
  ],
  "meta": {
    "from_timestamp": "2025-10-07T20:56:01.974Z",
    "to_timestamp": "2025-10-07T20:56:01.974Z"
  }
}
```

#### Responses \{#operation-aggregate_traces_v1_observability_traces_aggregate_post_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-aggregate_traces_v1_observability_traces_aggregate_post_responses_200_application-json_data\}

##### AggregationRow \{#operation-aggregate_traces_v1_observability_traces_aggregate_post_responses_200_application-json_data_aggregationrow\}

###### dimensions \{#operation-aggregate_traces_v1_observability_traces_aggregate_post_responses_200_application-json_data_aggregationrow_dimensions\}

###### metric_name \{#operation-aggregate_traces_v1_observability_traces_aggregate_post_responses_200_application-json_data_aggregationrow_metric_name\}

###### metric_value \{#operation-aggregate_traces_v1_observability_traces_aggregate_post_responses_200_application-json_data_aggregationrow_metric_value\}

###### time_bucket \{#operation-aggregate_traces_v1_observability_traces_aggregate_post_responses_200_application-json_data_aggregationrow_time_bucket\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### meta \{#operation-aggregate_traces_v1_observability_traces_aggregate_post_responses_200_application-json_meta\}

##### AggregationMeta \{#operation-aggregate_traces_v1_observability_traces_aggregate_post_responses_200_application-json_meta_aggregationmeta\}

###### from_timestamp \{#operation-aggregate_traces_v1_observability_traces_aggregate_post_responses_200_application-json_meta_aggregationmeta_from_timestamp\}

###### granularity_seconds \{#operation-aggregate_traces_v1_observability_traces_aggregate_post_responses_200_application-json_meta_aggregationmeta_granularity_seconds\}

###### to_timestamp \{#operation-aggregate_traces_v1_observability_traces_aggregate_post_responses_200_application-json_meta_aggregationmeta_to_timestamp\}

### <b>GET</b> /v1/observability/traces/fields \{#operation-get_trace_fields_v1_observability_traces_fields_get\}

_Get trace field definitions_

Get trace field definitions

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.traces.getTraceFields();

  console.log(result);
}

run();

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.beta.observability.traces.get_trace_fields()

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/traces/fields \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Responses Examples \{#operation-get_trace_fields_v1_observability_traces_fields_get_responses-examples\}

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

#### Responses \{#operation-get_trace_fields_v1_observability_traces_fields_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### field_definitions \{#operation-get_trace_fields_v1_observability_traces_fields_get_responses_200_application-json_field_definitions\}

##### OtelFieldDefinition \{#operation-get_trace_fields_v1_observability_traces_fields_get_responses_200_application-json_field_definitions_otelfielddefinition\}

###### group \{#operation-get_trace_fields_v1_observability_traces_fields_get_responses_200_application-json_field_definitions_otelfielddefinition_group\}

###### label \{#operation-get_trace_fields_v1_observability_traces_fields_get_responses_200_application-json_field_definitions_otelfielddefinition_label\}

###### name \{#operation-get_trace_fields_v1_observability_traces_fields_get_responses_200_application-json_field_definitions_otelfielddefinition_name\}

###### source_attribute_key \{#operation-get_trace_fields_v1_observability_traces_fields_get_responses_200_application-json_field_definitions_otelfielddefinition_source_attribute_key\}

Raw OpenTelemetry attribute key this field is projected from, whether a span attribute (e.g. `gen_ai.request.model` for `request_model`) or a resource attribute (e.g. `service.name` for `service_name`). None when the field is a native OTLP field (like `span_name` or `trace_id`) or a nested attribute map (like `span_attributes`).

###### supported_aggregations \{#operation-get_trace_fields_v1_observability_traces_fields_get_responses_200_application-json_field_definitions_otelfielddefinition_supported_aggregations\}

###### supported_operators \{#operation-get_trace_fields_v1_observability_traces_fields_get_responses_200_application-json_field_definitions_otelfielddefinition_supported_operators\}

###### type \{#operation-get_trace_fields_v1_observability_traces_fields_get_responses_200_application-json_field_definitions_otelfielddefinition_type\}

### <b>GET</b> /v1/observability/traces/\{trace\_id\} \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get\}

_Get trace by id_

Get trace by id

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.traces.getTraceById({
    traceId: "<id>",
  });

  console.log(result);
}

run();

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.beta.observability.traces.get_trace_by_id(trace_id="<id>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/traces/{trace_id} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_parameters\}

###### trace_id \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_parameters_trace_id\}

#### Responses Examples \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses-examples\}

200

```json
{
  "agent_id": "ipsum eiusmod",
  "agent_name": "consequat do",
  "cache_creation_input_tokens": 87,
  "cache_read_input_tokens": 14,
  "conversation_id": "reprehenderit ut dolore",
  "customer_id": "occaecat dolor sit",
  "duration_ns": 56,
  "end_time": "2025-10-07T20:56:01.974Z",
  "environment": "nostrud",
  "error_count": 91,
  "evaluation_count": 32,
  "first_turn_last_input_message": "aute aliqua aute commodo",
  "first_turn_last_output_message": "irure",
  "gen_ai_span_count": 78,
  "input_tokens": 5,
  "last_turn_last_input_message": "dolor",
  "last_turn_last_output_message": "sunt",
  "llm_call_count": 69,
  "models_used": [
    "nisi minim commodo irure minim"
  ],
  "organization_id": "do do sint mollit",
  "output_tokens": 41,
  "retrieval_count": 18,
  "root_span_id": "occaecat",
  "root_span_name": "fugiat",
  "service_name": "non nisi proident Lorem",
  "span_count": 74,
  "start_time": "2025-10-07T20:56:01.974Z",
  "status_code": "Error",
  "tool_call_count": 29,
  "tools_used": [
    "nostrud anim"
  ],
  "trace_id": "exercitation aliqua sint",
  "user_id": "ut sint",
  "workflow_name": "dolor voluptate eu",
  "workspace_id": "quis minim non magna quis"
}
```

#### Responses \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses\}

200

Successful Response

###### agent_id \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_agent_id\}

###### agent_name \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_agent_name\}

###### cache_creation_input_tokens \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_cache_creation_input_tokens\}

###### cache_read_input_tokens \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_cache_read_input_tokens\}

###### conversation_id \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_conversation_id\}

###### customer_id \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_customer_id\}

###### duration_ns \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_duration_ns\}

###### end_time \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_end_time\}

###### environment \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_environment\}

###### error_count \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_error_count\}

###### evaluation_count \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_evaluation_count\}

###### first_turn_last_input_message \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_first_turn_last_input_message\}

###### first_turn_last_output_message \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_first_turn_last_output_message\}

###### gen_ai_span_count \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_gen_ai_span_count\}

###### input_tokens \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_input_tokens\}

###### last_turn_last_input_message \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_last_turn_last_input_message\}

###### last_turn_last_output_message \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_last_turn_last_output_message\}

###### llm_call_count \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_llm_call_count\}

###### models_used \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_models_used\}

###### organization_id \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_organization_id\}

###### output_tokens \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_output_tokens\}

###### retrieval_count \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_retrieval_count\}

###### root_span_id \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_root_span_id\}

###### root_span_name \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_root_span_name\}

###### service_account_id \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_service_account_id\}

_Default Value:_ `""`

###### service_name \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_service_name\}

###### span_count \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_span_count\}

###### start_time \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_start_time\}

###### status_code \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_status_code\}

###### tool_call_count \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_tool_call_count\}

###### tools_used \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_tools_used\}

###### trace_id \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_trace_id\}

###### user_id \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_user_id\}

###### workflow_name \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_workflow_name\}

###### workspace_id \{#operation-get_trace_by_id_v1_observability_traces_trace_id_get_responses_200_application-json_workspace_id\}

### <b>GET</b> /v1/observability/traces/\{trace\_id\}/spans \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get\}

_Get trace spans_

Get trace spans

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.traces.getTraceSpans({
    traceId: "<id>",
  });

  console.log(result);
}

run();

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.beta.observability.traces.get_trace_spans(trace_id="<id>", page_size=50)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/traces/{trace_id}/spans \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_parameters\}

###### trace_id \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_parameters_trace_id\}

###### from \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_parameters_from\}

###### to \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_parameters_to\}

###### page_size \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_parameters_page_size\}

###### cursor \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_parameters_cursor\}

#### Responses Examples \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses-examples\}

200

```json
{
  "spans": {}
}
```

#### Responses \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### spans \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans\}

##### FeedResultGetSpan \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan\}

###### cursor \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_cursor\}

###### next \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_next\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### results \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results\}

##### GetSpan \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan\}

###### agent_description \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_agent_description\}

###### agent_id \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_agent_id\}

###### agent_name \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_agent_name\}

###### agent_version \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_agent_version\}

###### conversation_id \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_conversation_id\}

###### customer_id \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_customer_id\}

###### data_source_id \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_data_source_id\}

###### duration_ns \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_duration_ns\}

###### end_time \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_end_time\}

###### error_type \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_error_type\}

###### input_messages \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_input_messages\}

###### operation_name \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_operation_name\}

###### organization_id \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_organization_id\}

###### output_messages \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_output_messages\}

###### output_type \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_output_type\}

###### parent_span_id \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_parent_span_id\}

###### prompt_name \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_prompt_name\}

###### provider_name \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_provider_name\}

###### request_choice_count \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_request_choice_count\}

###### request_encoding_formats \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_request_encoding_formats\}

###### request_frequency_penalty \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_request_frequency_penalty\}

###### request_max_tokens \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_request_max_tokens\}

###### request_model \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_request_model\}

###### request_presence_penalty \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_request_presence_penalty\}

###### request_seed \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_request_seed\}

###### request_stop_sequences \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_request_stop_sequences\}

###### request_temperature \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_request_temperature\}

###### request_top_k \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_request_top_k\}

###### request_top_p \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_request_top_p\}

###### resource_attributes \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_resource_attributes\}

###### response_finish_reasons \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_response_finish_reasons\}

###### response_id \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_response_id\}

###### response_model \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_response_model\}

###### scope_name \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_scope_name\}

###### scope_version \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_scope_version\}

###### service_account_id \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_service_account_id\}

_Default Value:_ `""`

###### service_name \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_service_name\}

###### span_attributes \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_span_attributes\}

###### span_id \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_span_id\}

###### span_kind \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_span_kind\}

###### span_name \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_span_name\}

###### start_time \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_start_time\}

###### status_code \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_status_code\}

###### status_message \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_status_message\}

###### system_instructions \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_system_instructions\}

###### tool_call_arguments \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_tool_call_arguments\}

###### tool_call_id \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_tool_call_id\}

###### tool_call_result \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_tool_call_result\}

###### tool_definitions \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_tool_definitions\}

###### tool_name \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_tool_name\}

###### tool_type \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_tool_type\}

###### trace_id \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_trace_id\}

###### trace_state \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_trace_state\}

###### usage_cache_creation_input_tokens \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_usage_cache_creation_input_tokens\}

###### usage_cache_read_input_tokens \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_usage_cache_read_input_tokens\}

###### usage_input_tokens \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_usage_input_tokens\}

###### usage_output_tokens \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_usage_output_tokens\}

###### user_id \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_user_id\}

###### workflow_name \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_workflow_name\}

###### workspace_id \{#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan_results_getspan_workspace_id\}

### <b>GET</b> /v1/observability/traces/fields/\{field\_name\}/options \{#operation-get_trace_field_options_v1_observability_traces_fields_field_name_options_get\}

_Get options for a trace field_

Get options for a trace field

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.traces.fetchOptions({
    fieldName: "<value>",
  });

  console.log(result);
}

run();

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.beta.observability.traces.fetch_options(field_name="<value>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/traces/fields/{field_name}/options \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_trace_field_options_v1_observability_traces_fields_field_name_options_get_parameters\}

###### field_name \{#operation-get_trace_field_options_v1_observability_traces_fields_field_name_options_get_parameters_field_name\}

###### from \{#operation-get_trace_field_options_v1_observability_traces_fields_field_name_options_get_parameters_from\}

###### to \{#operation-get_trace_field_options_v1_observability_traces_fields_field_name_options_get_parameters_to\}

#### Responses Examples \{#operation-get_trace_field_options_v1_observability_traces_fields_field_name_options_get_responses-examples\}

200

```json
{
  "options": null
}
```

#### Responses \{#operation-get_trace_field_options_v1_observability_traces_fields_field_name_options_get_responses\}

200

Successful Response

###### options \{#operation-get_trace_field_options_v1_observability_traces_fields_field_name_options_get_responses_200_application-json_options\}

### <b>GET</b> /v1/observability/traces/\{trace\_id\}/spans/\{span\_id\} \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get\}

_Get span by id_

Get span by id

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.traces.getSpanById({
    traceId: "<id>",
    spanId: "<id>",
  });

  console.log(result);
}

run();

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.beta.observability.traces.get_span_by_id(trace_id="<id>", span_id="<id>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/traces/{trace_id}/spans/{span_id} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_parameters\}

###### trace_id \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_parameters_trace_id\}

###### span_id \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_parameters_span_id\}

###### from \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_parameters_from\}

###### to \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_parameters_to\}

#### Responses Examples \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses-examples\}

200

```json
{
  "agent_description": "ipsum eiusmod",
  "agent_id": "consequat do",
  "agent_name": "reprehenderit ut dolore",
  "agent_version": "occaecat dolor sit",
  "conversation_id": "nostrud",
  "customer_id": "aute aliqua aute commodo",
  "data_source_id": "irure",
  "duration_ns": 87,
  "end_time": "2025-10-07T20:56:01.974Z",
  "error_type": "dolor",
  "input_messages": "sunt",
  "operation_name": "nisi minim commodo irure minim",
  "organization_id": "do do sint mollit",
  "output_messages": "occaecat",
  "output_type": "fugiat",
  "parent_span_id": "non nisi proident Lorem",
  "prompt_name": "nostrud anim",
  "provider_name": "exercitation aliqua sint",
  "request_choice_count": 14,
  "request_encoding_formats": [
    "ut sint"
  ],
  "request_frequency_penalty": null,
  "request_max_tokens": 56,
  "request_model": "dolor voluptate eu",
  "request_presence_penalty": null,
  "request_seed": 91,
  "request_stop_sequences": [
    "quis minim non magna quis"
  ],
  "request_temperature": null,
  "request_top_k": null,
  "request_top_p": null,
  "resource_attributes": [
    "et voluptate"
  ],
  "response_finish_reasons": [
    "commodo labore aliqua ad"
  ],
  "response_id": "elit culpa est non",
  "response_model": "dolore aliqua eu",
  "scope_name": "proident",
  "scope_version": "anim eiusmod labore",
  "service_name": "ullamco",
  "span_attributes": [
    "voluptate aliquip"
  ],
  "span_id": "et excepteur dolore commodo id",
  "span_kind": "in consectetur excepteur sint",
  "span_name": "sunt amet",
  "start_time": "2025-10-07T20:56:01.974Z",
  "status_code": "Error",
  "status_message": "duis ea",
  "system_instructions": "nisi laborum",
  "tool_call_arguments": "cupidatat nulla velit",
  "tool_call_id": "magna est commodo officia",
  "tool_call_result": "velit qui velit ullamco",
  "tool_definitions": "ad do deserunt exercitation",
  "tool_name": "quis deserunt anim",
  "tool_type": "velit laboris fugiat",
  "trace_id": "ad occaecat elit proident ea",
  "trace_state": "cillum culpa aute minim",
  "usage_cache_creation_input_tokens": 32,
  "usage_cache_read_input_tokens": 78,
  "usage_input_tokens": 5,
  "usage_output_tokens": 69,
  "user_id": "ipsum eiusmod",
  "workflow_name": "consequat do",
  "workspace_id": "reprehenderit ut dolore"
}
```

#### Responses \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses\}

200

Successful Response

###### agent_description \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_agent_description\}

###### agent_id \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_agent_id\}

###### agent_name \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_agent_name\}

###### agent_version \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_agent_version\}

###### conversation_id \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_conversation_id\}

###### customer_id \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_customer_id\}

###### data_source_id \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_data_source_id\}

###### duration_ns \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_duration_ns\}

###### end_time \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_end_time\}

###### error_type \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_error_type\}

###### input_messages \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_input_messages\}

###### operation_name \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_operation_name\}

###### organization_id \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_organization_id\}

###### output_messages \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_output_messages\}

###### output_type \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_output_type\}

###### parent_span_id \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_parent_span_id\}

###### prompt_name \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_prompt_name\}

###### provider_name \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_provider_name\}

###### request_choice_count \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_request_choice_count\}

###### request_encoding_formats \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_request_encoding_formats\}

###### request_frequency_penalty \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_request_frequency_penalty\}

###### request_max_tokens \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_request_max_tokens\}

###### request_model \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_request_model\}

###### request_presence_penalty \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_request_presence_penalty\}

###### request_seed \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_request_seed\}

###### request_stop_sequences \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_request_stop_sequences\}

###### request_temperature \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_request_temperature\}

###### request_top_k \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_request_top_k\}

###### request_top_p \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_request_top_p\}

###### resource_attributes \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_resource_attributes\}

###### response_finish_reasons \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_response_finish_reasons\}

###### response_id \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_response_id\}

###### response_model \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_response_model\}

###### scope_name \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_scope_name\}

###### scope_version \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_scope_version\}

###### service_account_id \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_service_account_id\}

_Default Value:_ `""`

###### service_name \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_service_name\}

###### span_attributes \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_span_attributes\}

###### span_id \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_span_id\}

###### span_kind \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_span_kind\}

###### span_name \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_span_name\}

###### start_time \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_start_time\}

###### status_code \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_status_code\}

###### status_message \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_status_message\}

###### system_instructions \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_system_instructions\}

###### tool_call_arguments \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_tool_call_arguments\}

###### tool_call_id \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_tool_call_id\}

###### tool_call_result \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_tool_call_result\}

###### tool_definitions \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_tool_definitions\}

###### tool_name \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_tool_name\}

###### tool_type \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_tool_type\}

###### trace_id \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_trace_id\}

###### trace_state \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_trace_state\}

###### usage_cache_creation_input_tokens \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_usage_cache_creation_input_tokens\}

###### usage_cache_read_input_tokens \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_usage_cache_read_input_tokens\}

###### usage_input_tokens \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_usage_input_tokens\}

###### usage_output_tokens \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_usage_output_tokens\}

###### user_id \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_user_id\}

###### workflow_name \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_workflow_name\}

###### workspace_id \{#operation-get_span_by_id_v1_observability_traces_trace_id_spans_span_id_get_responses_200_application-json_workspace_id\}
