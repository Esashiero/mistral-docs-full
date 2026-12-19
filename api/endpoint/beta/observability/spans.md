# Beta Observability Spans

Source: /api/endpoint/beta/observability/spans

> (beta) Observability API - spans.

## Beta Observability Spans Endpoints

(beta) Observability API - spans.

### <b>POST</b> /v1/observability/spans/search \{#operation-search_spans_v1_observability_spans_search_post\}

_Search spans_

Search spans

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.spans.searchSpans({
    spansRequest: {},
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

    res = mistral.beta.observability.spans.search_spans(page_size=50)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/spans/search \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Parameters \{#operation-search_spans_v1_observability_spans_search_post_parameters\}

###### from \{#operation-search_spans_v1_observability_spans_search_post_parameters_from\}

###### to \{#operation-search_spans_v1_observability_spans_search_post_parameters_to\}

###### page_size \{#operation-search_spans_v1_observability_spans_search_post_parameters_page_size\}

###### cursor \{#operation-search_spans_v1_observability_spans_search_post_parameters_cursor\}

#### Request Example \{#operation-search_spans_v1_observability_spans_search_post_request-examples\}

```json
{}
```

#### Request Body \{#operation-search_spans_v1_observability_spans_search_post_request\}

###### search_expression \{#operation-search_spans_v1_observability_spans_search_post_request_search_expression\}

#### Responses Examples \{#operation-search_spans_v1_observability_spans_search_post_responses-examples\}

200

```json
{
  "spans": {}
}
```

#### Responses \{#operation-search_spans_v1_observability_spans_search_post_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### spans \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans\}

##### FeedResultGetSpan \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan\}

###### cursor \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_cursor\}

###### next \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_next\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### results \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results\}

##### GetSpan \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan\}

###### agent_description \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_agent_description\}

###### agent_id \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_agent_id\}

###### agent_name \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_agent_name\}

###### agent_version \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_agent_version\}

###### conversation_id \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_conversation_id\}

###### customer_id \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_customer_id\}

###### data_source_id \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_data_source_id\}

###### duration_ns \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_duration_ns\}

###### end_time \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_end_time\}

###### error_type \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_error_type\}

###### input_messages \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_input_messages\}

###### operation_name \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_operation_name\}

###### organization_id \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_organization_id\}

###### output_messages \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_output_messages\}

###### output_type \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_output_type\}

###### parent_span_id \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_parent_span_id\}

###### prompt_name \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_prompt_name\}

###### provider_name \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_provider_name\}

###### request_choice_count \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_request_choice_count\}

###### request_encoding_formats \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_request_encoding_formats\}

###### request_frequency_penalty \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_request_frequency_penalty\}

###### request_max_tokens \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_request_max_tokens\}

###### request_model \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_request_model\}

###### request_presence_penalty \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_request_presence_penalty\}

###### request_seed \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_request_seed\}

###### request_stop_sequences \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_request_stop_sequences\}

###### request_temperature \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_request_temperature\}

###### request_top_k \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_request_top_k\}

###### request_top_p \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_request_top_p\}

###### resource_attributes \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_resource_attributes\}

###### response_finish_reasons \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_response_finish_reasons\}

###### response_id \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_response_id\}

###### response_model \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_response_model\}

###### scope_name \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_scope_name\}

###### scope_version \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_scope_version\}

###### service_account_id \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_service_account_id\}

_Default Value:_ `""`

###### service_name \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_service_name\}

###### span_attributes \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_span_attributes\}

###### span_id \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_span_id\}

###### span_kind \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_span_kind\}

###### span_name \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_span_name\}

###### start_time \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_start_time\}

###### status_code \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_status_code\}

###### status_message \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_status_message\}

###### system_instructions \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_system_instructions\}

###### tool_call_arguments \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_tool_call_arguments\}

###### tool_call_id \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_tool_call_id\}

###### tool_call_result \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_tool_call_result\}

###### tool_definitions \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_tool_definitions\}

###### tool_name \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_tool_name\}

###### tool_type \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_tool_type\}

###### trace_id \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_trace_id\}

###### trace_state \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_trace_state\}

###### usage_cache_creation_input_tokens \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_usage_cache_creation_input_tokens\}

###### usage_cache_read_input_tokens \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_usage_cache_read_input_tokens\}

###### usage_input_tokens \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_usage_input_tokens\}

###### usage_output_tokens \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_usage_output_tokens\}

###### user_id \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_user_id\}

###### workflow_name \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_workflow_name\}

###### workspace_id \{#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan_results_getspan_workspace_id\}

### <b>POST</b> /v1/observability/spans/aggregate \{#operation-aggregate_spans_v1_observability_spans_aggregate_post\}

_Aggregate spans_

Aggregate spans

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.spans.aggregate({
    aggregationRequest: {
      metric: {
        measure: "<value>",
        aggregation: "p99",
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

    res = mistral.beta.observability.spans.aggregate(metric={
        "measure": "<value>",
        "aggregation": "p99",
    }, limit=1000)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/spans/aggregate \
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

#### Parameters \{#operation-aggregate_spans_v1_observability_spans_aggregate_post_parameters\}

###### from \{#operation-aggregate_spans_v1_observability_spans_aggregate_post_parameters_from\}

###### to \{#operation-aggregate_spans_v1_observability_spans_aggregate_post_parameters_to\}

#### Request Example \{#operation-aggregate_spans_v1_observability_spans_aggregate_post_request-examples\}

```json
{
  "metric": {
    "aggregation": "count",
    "measure": "ipsum eiusmod"
  }
}
```

#### Request Body \{#operation-aggregate_spans_v1_observability_spans_aggregate_post_request\}

###### dimensions \{#operation-aggregate_spans_v1_observability_spans_aggregate_post_request_dimensions\}

###### limit \{#operation-aggregate_spans_v1_observability_spans_aggregate_post_request_limit\}

_Default Value:_ `1000`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### metric \{#operation-aggregate_spans_v1_observability_spans_aggregate_post_request_metric\}

##### MetricDefinition \{#operation-aggregate_spans_v1_observability_spans_aggregate_post_request_metric_metricdefinition\}

###### aggregation \{#operation-aggregate_spans_v1_observability_spans_aggregate_post_request_metric_metricdefinition_aggregation\}

###### measure \{#operation-aggregate_spans_v1_observability_spans_aggregate_post_request_metric_metricdefinition_measure\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### order_by \{#operation-aggregate_spans_v1_observability_spans_aggregate_post_request_order_by\}

##### OrderByClause \{#operation-aggregate_spans_v1_observability_spans_aggregate_post_request_order_by_orderbyclause\}

###### direction \{#operation-aggregate_spans_v1_observability_spans_aggregate_post_request_order_by_orderbyclause_direction\}

_Default Value:_ `"asc"`

###### field \{#operation-aggregate_spans_v1_observability_spans_aggregate_post_request_order_by_orderbyclause_field\}

###### search_expression \{#operation-aggregate_spans_v1_observability_spans_aggregate_post_request_search_expression\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### time_dimension \{#operation-aggregate_spans_v1_observability_spans_aggregate_post_request_time_dimension\}

##### TimeDimension \{#operation-aggregate_spans_v1_observability_spans_aggregate_post_request_time_dimension_timedimension\}

###### granularity \{#operation-aggregate_spans_v1_observability_spans_aggregate_post_request_time_dimension_timedimension_granularity\}

#### Responses Examples \{#operation-aggregate_spans_v1_observability_spans_aggregate_post_responses-examples\}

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

#### Responses \{#operation-aggregate_spans_v1_observability_spans_aggregate_post_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-aggregate_spans_v1_observability_spans_aggregate_post_responses_200_application-json_data\}

##### AggregationRow \{#operation-aggregate_spans_v1_observability_spans_aggregate_post_responses_200_application-json_data_aggregationrow\}

###### dimensions \{#operation-aggregate_spans_v1_observability_spans_aggregate_post_responses_200_application-json_data_aggregationrow_dimensions\}

###### metric_name \{#operation-aggregate_spans_v1_observability_spans_aggregate_post_responses_200_application-json_data_aggregationrow_metric_name\}

###### metric_value \{#operation-aggregate_spans_v1_observability_spans_aggregate_post_responses_200_application-json_data_aggregationrow_metric_value\}

###### time_bucket \{#operation-aggregate_spans_v1_observability_spans_aggregate_post_responses_200_application-json_data_aggregationrow_time_bucket\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### meta \{#operation-aggregate_spans_v1_observability_spans_aggregate_post_responses_200_application-json_meta\}

##### AggregationMeta \{#operation-aggregate_spans_v1_observability_spans_aggregate_post_responses_200_application-json_meta_aggregationmeta\}

###### from_timestamp \{#operation-aggregate_spans_v1_observability_spans_aggregate_post_responses_200_application-json_meta_aggregationmeta_from_timestamp\}

###### granularity_seconds \{#operation-aggregate_spans_v1_observability_spans_aggregate_post_responses_200_application-json_meta_aggregationmeta_granularity_seconds\}

###### to_timestamp \{#operation-aggregate_spans_v1_observability_spans_aggregate_post_responses_200_application-json_meta_aggregationmeta_to_timestamp\}

### <b>POST</b> /v1/observability/spans/evaluations/aggregate \{#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post\}

_Aggregate span evaluations_

Aggregate span evaluations

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.spans.aggregateSpanEvaluations({
    aggregationRequest: {
      metric: {
        measure: "<value>",
        aggregation: "max",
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

    res = mistral.beta.observability.spans.aggregate_span_evaluations(metric={
        "measure": "<value>",
        "aggregation": "max",
    }, limit=1000)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/spans/evaluations/aggregate \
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

#### Parameters \{#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_parameters\}

###### from \{#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_parameters_from\}

###### to \{#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_parameters_to\}

#### Request Example \{#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_request-examples\}

```json
{
  "metric": {
    "aggregation": "count",
    "measure": "ipsum eiusmod"
  }
}
```

#### Request Body \{#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_request\}

###### dimensions \{#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_request_dimensions\}

###### limit \{#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_request_limit\}

_Default Value:_ `1000`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### metric \{#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_request_metric\}

##### MetricDefinition \{#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_request_metric_metricdefinition\}

###### aggregation \{#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_request_metric_metricdefinition_aggregation\}

###### measure \{#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_request_metric_metricdefinition_measure\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### order_by \{#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_request_order_by\}

##### OrderByClause \{#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_request_order_by_orderbyclause\}

###### direction \{#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_request_order_by_orderbyclause_direction\}

_Default Value:_ `"asc"`

###### field \{#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_request_order_by_orderbyclause_field\}

###### search_expression \{#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_request_search_expression\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### time_dimension \{#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_request_time_dimension\}

##### TimeDimension \{#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_request_time_dimension_timedimension\}

###### granularity \{#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_request_time_dimension_timedimension_granularity\}

#### Responses Examples \{#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_responses-examples\}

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

#### Responses \{#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_responses_200_application-json_data\}

##### AggregationRow \{#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_responses_200_application-json_data_aggregationrow\}

###### dimensions \{#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_responses_200_application-json_data_aggregationrow_dimensions\}

###### metric_name \{#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_responses_200_application-json_data_aggregationrow_metric_name\}

###### metric_value \{#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_responses_200_application-json_data_aggregationrow_metric_value\}

###### time_bucket \{#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_responses_200_application-json_data_aggregationrow_time_bucket\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### meta \{#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_responses_200_application-json_meta\}

##### AggregationMeta \{#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_responses_200_application-json_meta_aggregationmeta\}

###### from_timestamp \{#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_responses_200_application-json_meta_aggregationmeta_from_timestamp\}

###### granularity_seconds \{#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_responses_200_application-json_meta_aggregationmeta_granularity_seconds\}

###### to_timestamp \{#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_responses_200_application-json_meta_aggregationmeta_to_timestamp\}

### <b>POST</b> /v1/observability/spans/evaluations/search \{#operation-search_span_evaluations_v1_observability_spans_evaluations_search_post\}

_Search span evaluations_

Search span evaluations

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.spans.searchSpanEvaluations({
    spanEvaluationsRequest: {},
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

    res = mistral.beta.observability.spans.search_span_evaluations(page_size=50)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/spans/evaluations/search \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Parameters \{#operation-search_span_evaluations_v1_observability_spans_evaluations_search_post_parameters\}

###### from \{#operation-search_span_evaluations_v1_observability_spans_evaluations_search_post_parameters_from\}

###### to \{#operation-search_span_evaluations_v1_observability_spans_evaluations_search_post_parameters_to\}

###### page_size \{#operation-search_span_evaluations_v1_observability_spans_evaluations_search_post_parameters_page_size\}

###### cursor \{#operation-search_span_evaluations_v1_observability_spans_evaluations_search_post_parameters_cursor\}

#### Request Example \{#operation-search_span_evaluations_v1_observability_spans_evaluations_search_post_request-examples\}

```json
{}
```

#### Request Body \{#operation-search_span_evaluations_v1_observability_spans_evaluations_search_post_request\}

###### search_expression \{#operation-search_span_evaluations_v1_observability_spans_evaluations_search_post_request_search_expression\}

#### Responses Examples \{#operation-search_span_evaluations_v1_observability_spans_evaluations_search_post_responses-examples\}

200

```json
{
  "span_evaluations": {}
}
```

#### Responses \{#operation-search_span_evaluations_v1_observability_spans_evaluations_search_post_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### span_evaluations \{#operation-search_span_evaluations_v1_observability_spans_evaluations_search_post_responses_200_application-json_span_evaluations\}

##### FeedResultGetSpanEvaluation \{#operation-search_span_evaluations_v1_observability_spans_evaluations_search_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation\}

###### cursor \{#operation-search_span_evaluations_v1_observability_spans_evaluations_search_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_cursor\}

###### next \{#operation-search_span_evaluations_v1_observability_spans_evaluations_search_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_next\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### results \{#operation-search_span_evaluations_v1_observability_spans_evaluations_search_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results\}

##### GetSpanEvaluation \{#operation-search_span_evaluations_v1_observability_spans_evaluations_search_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results_getspanevaluation\}

###### conversation_id \{#operation-search_span_evaluations_v1_observability_spans_evaluations_search_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results_getspanevaluation_conversation_id\}

###### customer_id \{#operation-search_span_evaluations_v1_observability_spans_evaluations_search_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results_getspanevaluation_customer_id\}

###### evaluation_name \{#operation-search_span_evaluations_v1_observability_spans_evaluations_search_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results_getspanevaluation_evaluation_name\}

###### explanation \{#operation-search_span_evaluations_v1_observability_spans_evaluations_search_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results_getspanevaluation_explanation\}

###### metadata \{#operation-search_span_evaluations_v1_observability_spans_evaluations_search_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results_getspanevaluation_metadata\}

###### organization_id \{#operation-search_span_evaluations_v1_observability_spans_evaluations_search_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results_getspanevaluation_organization_id\}

###### response_id \{#operation-search_span_evaluations_v1_observability_spans_evaluations_search_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results_getspanevaluation_response_id\}

###### score_label \{#operation-search_span_evaluations_v1_observability_spans_evaluations_search_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results_getspanevaluation_score_label\}

###### score_value \{#operation-search_span_evaluations_v1_observability_spans_evaluations_search_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results_getspanevaluation_score_value\}

###### service_account_id \{#operation-search_span_evaluations_v1_observability_spans_evaluations_search_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results_getspanevaluation_service_account_id\}

_Default Value:_ `""`

###### span_id \{#operation-search_span_evaluations_v1_observability_spans_evaluations_search_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results_getspanevaluation_span_id\}

###### timestamp \{#operation-search_span_evaluations_v1_observability_spans_evaluations_search_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results_getspanevaluation_timestamp\}

###### trace_id \{#operation-search_span_evaluations_v1_observability_spans_evaluations_search_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results_getspanevaluation_trace_id\}

###### user_id \{#operation-search_span_evaluations_v1_observability_spans_evaluations_search_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results_getspanevaluation_user_id\}

###### workspace_id \{#operation-search_span_evaluations_v1_observability_spans_evaluations_search_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results_getspanevaluation_workspace_id\}

### <b>POST</b> /v1/observability/spans/evaluations/search/latest \{#operation-search_latest_span_evaluations_v1_observability_spans_evaluations_search_latest_post\}

_Search latest span evaluations_

Search latest span evaluations

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.spans.searchLatestSpanEvaluations({
    spanEvaluationsRequest: {},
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

    res = mistral.beta.observability.spans.search_latest_span_evaluations(page_size=50)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/spans/evaluations/search/latest \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Parameters \{#operation-search_latest_span_evaluations_v1_observability_spans_evaluations_search_latest_post_parameters\}

###### from \{#operation-search_latest_span_evaluations_v1_observability_spans_evaluations_search_latest_post_parameters_from\}

###### to \{#operation-search_latest_span_evaluations_v1_observability_spans_evaluations_search_latest_post_parameters_to\}

###### page_size \{#operation-search_latest_span_evaluations_v1_observability_spans_evaluations_search_latest_post_parameters_page_size\}

###### cursor \{#operation-search_latest_span_evaluations_v1_observability_spans_evaluations_search_latest_post_parameters_cursor\}

#### Request Example \{#operation-search_latest_span_evaluations_v1_observability_spans_evaluations_search_latest_post_request-examples\}

```json
{}
```

#### Request Body \{#operation-search_latest_span_evaluations_v1_observability_spans_evaluations_search_latest_post_request\}

###### search_expression \{#operation-search_latest_span_evaluations_v1_observability_spans_evaluations_search_latest_post_request_search_expression\}

#### Responses Examples \{#operation-search_latest_span_evaluations_v1_observability_spans_evaluations_search_latest_post_responses-examples\}

200

```json
{
  "span_evaluations": {}
}
```

#### Responses \{#operation-search_latest_span_evaluations_v1_observability_spans_evaluations_search_latest_post_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### span_evaluations \{#operation-search_latest_span_evaluations_v1_observability_spans_evaluations_search_latest_post_responses_200_application-json_span_evaluations\}

##### FeedResultGetSpanEvaluation \{#operation-search_latest_span_evaluations_v1_observability_spans_evaluations_search_latest_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation\}

###### cursor \{#operation-search_latest_span_evaluations_v1_observability_spans_evaluations_search_latest_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_cursor\}

###### next \{#operation-search_latest_span_evaluations_v1_observability_spans_evaluations_search_latest_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_next\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### results \{#operation-search_latest_span_evaluations_v1_observability_spans_evaluations_search_latest_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results\}

##### GetSpanEvaluation \{#operation-search_latest_span_evaluations_v1_observability_spans_evaluations_search_latest_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results_getspanevaluation\}

###### conversation_id \{#operation-search_latest_span_evaluations_v1_observability_spans_evaluations_search_latest_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results_getspanevaluation_conversation_id\}

###### customer_id \{#operation-search_latest_span_evaluations_v1_observability_spans_evaluations_search_latest_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results_getspanevaluation_customer_id\}

###### evaluation_name \{#operation-search_latest_span_evaluations_v1_observability_spans_evaluations_search_latest_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results_getspanevaluation_evaluation_name\}

###### explanation \{#operation-search_latest_span_evaluations_v1_observability_spans_evaluations_search_latest_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results_getspanevaluation_explanation\}

###### metadata \{#operation-search_latest_span_evaluations_v1_observability_spans_evaluations_search_latest_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results_getspanevaluation_metadata\}

###### organization_id \{#operation-search_latest_span_evaluations_v1_observability_spans_evaluations_search_latest_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results_getspanevaluation_organization_id\}

###### response_id \{#operation-search_latest_span_evaluations_v1_observability_spans_evaluations_search_latest_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results_getspanevaluation_response_id\}

###### score_label \{#operation-search_latest_span_evaluations_v1_observability_spans_evaluations_search_latest_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results_getspanevaluation_score_label\}

###### score_value \{#operation-search_latest_span_evaluations_v1_observability_spans_evaluations_search_latest_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results_getspanevaluation_score_value\}

###### service_account_id \{#operation-search_latest_span_evaluations_v1_observability_spans_evaluations_search_latest_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results_getspanevaluation_service_account_id\}

_Default Value:_ `""`

###### span_id \{#operation-search_latest_span_evaluations_v1_observability_spans_evaluations_search_latest_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results_getspanevaluation_span_id\}

###### timestamp \{#operation-search_latest_span_evaluations_v1_observability_spans_evaluations_search_latest_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results_getspanevaluation_timestamp\}

###### trace_id \{#operation-search_latest_span_evaluations_v1_observability_spans_evaluations_search_latest_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results_getspanevaluation_trace_id\}

###### user_id \{#operation-search_latest_span_evaluations_v1_observability_spans_evaluations_search_latest_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results_getspanevaluation_user_id\}

###### workspace_id \{#operation-search_latest_span_evaluations_v1_observability_spans_evaluations_search_latest_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation_results_getspanevaluation_workspace_id\}

### <b>POST</b> /v1/observability/pipeline-results/search \{#operation-search_pipeline_results_v1_observability_pipeline_results_search_post\}

_Search pipeline results_

Search pipeline results

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.beta.observability.spans.search_pipeline_results(pipeline_config_slugs=[
        "<value 1>",
    ], page_size=50)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/pipeline-results/search \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "pipeline_config_slugs": [
    "ipsum eiusmod"
  ]
}'
```

#### Parameters \{#operation-search_pipeline_results_v1_observability_pipeline_results_search_post_parameters\}

###### from \{#operation-search_pipeline_results_v1_observability_pipeline_results_search_post_parameters_from\}

###### to \{#operation-search_pipeline_results_v1_observability_pipeline_results_search_post_parameters_to\}

###### page_size \{#operation-search_pipeline_results_v1_observability_pipeline_results_search_post_parameters_page_size\}

###### cursor \{#operation-search_pipeline_results_v1_observability_pipeline_results_search_post_parameters_cursor\}

#### Request Example \{#operation-search_pipeline_results_v1_observability_pipeline_results_search_post_request-examples\}

```json
{
  "pipeline_config_slugs": [
    "ipsum eiusmod"
  ]
}
```

#### Request Body \{#operation-search_pipeline_results_v1_observability_pipeline_results_search_post_request\}

###### pipeline_config_slugs \{#operation-search_pipeline_results_v1_observability_pipeline_results_search_post_request_pipeline_config_slugs\}

###### search_expression \{#operation-search_pipeline_results_v1_observability_pipeline_results_search_post_request_search_expression\}

#### Responses Examples \{#operation-search_pipeline_results_v1_observability_pipeline_results_search_post_responses-examples\}

200

```json
{
  "pipeline_results": {}
}
```

#### Responses \{#operation-search_pipeline_results_v1_observability_pipeline_results_search_post_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### pipeline_results \{#operation-search_pipeline_results_v1_observability_pipeline_results_search_post_responses_200_application-json_pipeline_results\}

##### FeedResultGetPipelineResult \{#operation-search_pipeline_results_v1_observability_pipeline_results_search_post_responses_200_application-json_pipeline_results_feedresultgetpipelineresult\}

###### cursor \{#operation-search_pipeline_results_v1_observability_pipeline_results_search_post_responses_200_application-json_pipeline_results_feedresultgetpipelineresult_cursor\}

###### next \{#operation-search_pipeline_results_v1_observability_pipeline_results_search_post_responses_200_application-json_pipeline_results_feedresultgetpipelineresult_next\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### results \{#operation-search_pipeline_results_v1_observability_pipeline_results_search_post_responses_200_application-json_pipeline_results_feedresultgetpipelineresult_results\}

##### PipelineResult \{#operation-search_pipeline_results_v1_observability_pipeline_results_search_post_responses_200_application-json_pipeline_results_feedresultgetpipelineresult_results_pipelineresult\}

###### duration_ns \{#operation-search_pipeline_results_v1_observability_pipeline_results_search_post_responses_200_application-json_pipeline_results_feedresultgetpipelineresult_results_pipelineresult_duration_ns\}

###### evaluated_at \{#operation-search_pipeline_results_v1_observability_pipeline_results_search_post_responses_200_application-json_pipeline_results_feedresultgetpipelineresult_results_pipelineresult_evaluated_at\}

###### judge_explanations \{#operation-search_pipeline_results_v1_observability_pipeline_results_search_post_responses_200_application-json_pipeline_results_feedresultgetpipelineresult_results_pipelineresult_judge_explanations\}

###### judge_labels \{#operation-search_pipeline_results_v1_observability_pipeline_results_search_post_responses_200_application-json_pipeline_results_feedresultgetpipelineresult_results_pipelineresult_judge_labels\}

###### judge_scores \{#operation-search_pipeline_results_v1_observability_pipeline_results_search_post_responses_200_application-json_pipeline_results_feedresultgetpipelineresult_results_pipelineresult_judge_scores\}

###### operation_name \{#operation-search_pipeline_results_v1_observability_pipeline_results_search_post_responses_200_application-json_pipeline_results_feedresultgetpipelineresult_results_pipelineresult_operation_name\}

###### span_id \{#operation-search_pipeline_results_v1_observability_pipeline_results_search_post_responses_200_application-json_pipeline_results_feedresultgetpipelineresult_results_pipelineresult_span_id\}

###### span_name \{#operation-search_pipeline_results_v1_observability_pipeline_results_search_post_responses_200_application-json_pipeline_results_feedresultgetpipelineresult_results_pipelineresult_span_name\}

###### tool_name \{#operation-search_pipeline_results_v1_observability_pipeline_results_search_post_responses_200_application-json_pipeline_results_feedresultgetpipelineresult_results_pipelineresult_tool_name\}

###### trace_id \{#operation-search_pipeline_results_v1_observability_pipeline_results_search_post_responses_200_application-json_pipeline_results_feedresultgetpipelineresult_results_pipelineresult_trace_id\}

### <b>GET</b> /v1/observability/pipelines/\{pipeline\_id\}/results/fields \{#operation-get_pipeline_result_fields_v1_observability_pipelines_pipeline_id_results_fields_get\}

_Get pipeline result field definitions_

Get pipeline result field definitions

cURL

```curl
curl https://api.mistral.ai/v1/observability/pipelines/{pipeline_id}/results/fields \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_pipeline_result_fields_v1_observability_pipelines_pipeline_id_results_fields_get_parameters\}

###### pipeline_id \{#operation-get_pipeline_result_fields_v1_observability_pipelines_pipeline_id_results_fields_get_parameters_pipeline_id\}

#### Responses Examples \{#operation-get_pipeline_result_fields_v1_observability_pipelines_pipeline_id_results_fields_get_responses-examples\}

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
      ]
    }
  ]
}
```

#### Responses \{#operation-get_pipeline_result_fields_v1_observability_pipelines_pipeline_id_results_fields_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### field_definitions \{#operation-get_pipeline_result_fields_v1_observability_pipelines_pipeline_id_results_fields_get_responses_200_application-json_field_definitions\}

##### OtelEnumFieldDefinition \{#operation-get_pipeline_result_fields_v1_observability_pipelines_pipeline_id_results_fields_get_responses_200_application-json_field_definitions_otelenumfielddefinition\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### constraints \{#operation-get_pipeline_result_fields_v1_observability_pipelines_pipeline_id_results_fields_get_responses_200_application-json_field_definitions_otelenumfielddefinition_constraints\}

##### EnumConstraints \{#operation-get_pipeline_result_fields_v1_observability_pipelines_pipeline_id_results_fields_get_responses_200_application-json_field_definitions_otelenumfielddefinition_constraints_enumconstraints\}

###### options \{#operation-get_pipeline_result_fields_v1_observability_pipelines_pipeline_id_results_fields_get_responses_200_application-json_field_definitions_otelenumfielddefinition_constraints_enumconstraints_options\}

###### group \{#operation-get_pipeline_result_fields_v1_observability_pipelines_pipeline_id_results_fields_get_responses_200_application-json_field_definitions_otelenumfielddefinition_group\}

###### label \{#operation-get_pipeline_result_fields_v1_observability_pipelines_pipeline_id_results_fields_get_responses_200_application-json_field_definitions_otelenumfielddefinition_label\}

###### name \{#operation-get_pipeline_result_fields_v1_observability_pipelines_pipeline_id_results_fields_get_responses_200_application-json_field_definitions_otelenumfielddefinition_name\}

###### source_attribute_key \{#operation-get_pipeline_result_fields_v1_observability_pipelines_pipeline_id_results_fields_get_responses_200_application-json_field_definitions_otelenumfielddefinition_source_attribute_key\}

Raw OpenTelemetry attribute key this field is projected from, whether a span attribute (e.g. `gen_ai.request.model` for `request_model`) or a resource attribute (e.g. `service.name` for `service_name`). None when the field is a native OTLP field (like `span_name` or `trace_id`) or a nested attribute map (like `span_attributes`).

###### supported_aggregations \{#operation-get_pipeline_result_fields_v1_observability_pipelines_pipeline_id_results_fields_get_responses_200_application-json_field_definitions_otelenumfielddefinition_supported_aggregations\}

###### supported_operators \{#operation-get_pipeline_result_fields_v1_observability_pipelines_pipeline_id_results_fields_get_responses_200_application-json_field_definitions_otelenumfielddefinition_supported_operators\}

###### type \{#operation-get_pipeline_result_fields_v1_observability_pipelines_pipeline_id_results_fields_get_responses_200_application-json_field_definitions_otelenumfielddefinition_type\}

_Default Value:_ `"ENUM"`

##### OtelFloatFieldDefinition \{#operation-get_pipeline_result_fields_v1_observability_pipelines_pipeline_id_results_fields_get_responses_200_application-json_field_definitions_otelfloatfielddefinition\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### constraints \{#operation-get_pipeline_result_fields_v1_observability_pipelines_pipeline_id_results_fields_get_responses_200_application-json_field_definitions_otelfloatfielddefinition_constraints\}

##### FloatConstraints \{#operation-get_pipeline_result_fields_v1_observability_pipelines_pipeline_id_results_fields_get_responses_200_application-json_field_definitions_otelfloatfielddefinition_constraints_floatconstraints\}

###### max \{#operation-get_pipeline_result_fields_v1_observability_pipelines_pipeline_id_results_fields_get_responses_200_application-json_field_definitions_otelfloatfielddefinition_constraints_floatconstraints_max\}

###### min \{#operation-get_pipeline_result_fields_v1_observability_pipelines_pipeline_id_results_fields_get_responses_200_application-json_field_definitions_otelfloatfielddefinition_constraints_floatconstraints_min\}

###### group \{#operation-get_pipeline_result_fields_v1_observability_pipelines_pipeline_id_results_fields_get_responses_200_application-json_field_definitions_otelfloatfielddefinition_group\}

###### label \{#operation-get_pipeline_result_fields_v1_observability_pipelines_pipeline_id_results_fields_get_responses_200_application-json_field_definitions_otelfloatfielddefinition_label\}

###### name \{#operation-get_pipeline_result_fields_v1_observability_pipelines_pipeline_id_results_fields_get_responses_200_application-json_field_definitions_otelfloatfielddefinition_name\}

###### source_attribute_key \{#operation-get_pipeline_result_fields_v1_observability_pipelines_pipeline_id_results_fields_get_responses_200_application-json_field_definitions_otelfloatfielddefinition_source_attribute_key\}

Raw OpenTelemetry attribute key this field is projected from, whether a span attribute (e.g. `gen_ai.request.model` for `request_model`) or a resource attribute (e.g. `service.name` for `service_name`). None when the field is a native OTLP field (like `span_name` or `trace_id`) or a nested attribute map (like `span_attributes`).

###### supported_aggregations \{#operation-get_pipeline_result_fields_v1_observability_pipelines_pipeline_id_results_fields_get_responses_200_application-json_field_definitions_otelfloatfielddefinition_supported_aggregations\}

###### supported_operators \{#operation-get_pipeline_result_fields_v1_observability_pipelines_pipeline_id_results_fields_get_responses_200_application-json_field_definitions_otelfloatfielddefinition_supported_operators\}

###### type \{#operation-get_pipeline_result_fields_v1_observability_pipelines_pipeline_id_results_fields_get_responses_200_application-json_field_definitions_otelfloatfielddefinition_type\}

_Default Value:_ `"FLOAT"`

### <b>GET</b> /v1/observability/spans/fields \{#operation-get_span_fields_v1_observability_spans_fields_get\}

_Get span field definitions_

Get span field definitions

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.spans.listSpanFields();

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

    res = mistral.beta.observability.spans.list_span_fields()

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/spans/fields \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Responses Examples \{#operation-get_span_fields_v1_observability_spans_fields_get_responses-examples\}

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

#### Responses \{#operation-get_span_fields_v1_observability_spans_fields_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### field_definitions \{#operation-get_span_fields_v1_observability_spans_fields_get_responses_200_application-json_field_definitions\}

##### OtelFieldDefinition \{#operation-get_span_fields_v1_observability_spans_fields_get_responses_200_application-json_field_definitions_otelfielddefinition\}

###### group \{#operation-get_span_fields_v1_observability_spans_fields_get_responses_200_application-json_field_definitions_otelfielddefinition_group\}

###### label \{#operation-get_span_fields_v1_observability_spans_fields_get_responses_200_application-json_field_definitions_otelfielddefinition_label\}

###### name \{#operation-get_span_fields_v1_observability_spans_fields_get_responses_200_application-json_field_definitions_otelfielddefinition_name\}

###### source_attribute_key \{#operation-get_span_fields_v1_observability_spans_fields_get_responses_200_application-json_field_definitions_otelfielddefinition_source_attribute_key\}

Raw OpenTelemetry attribute key this field is projected from, whether a span attribute (e.g. `gen_ai.request.model` for `request_model`) or a resource attribute (e.g. `service.name` for `service_name`). None when the field is a native OTLP field (like `span_name` or `trace_id`) or a nested attribute map (like `span_attributes`).

###### supported_aggregations \{#operation-get_span_fields_v1_observability_spans_fields_get_responses_200_application-json_field_definitions_otelfielddefinition_supported_aggregations\}

###### supported_operators \{#operation-get_span_fields_v1_observability_spans_fields_get_responses_200_application-json_field_definitions_otelfielddefinition_supported_operators\}

###### type \{#operation-get_span_fields_v1_observability_spans_fields_get_responses_200_application-json_field_definitions_otelfielddefinition_type\}

### <b>GET</b> /v1/observability/spans/evaluations/fields \{#operation-get_span_evaluation_fields_v1_observability_spans_evaluations_fields_get\}

_Get span evaluation field definitions_

Get span evaluation field definitions

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.spans.listSpanEvalFields();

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

    res = mistral.beta.observability.spans.list_span_eval_fields()

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/spans/evaluations/fields \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Responses Examples \{#operation-get_span_evaluation_fields_v1_observability_spans_evaluations_fields_get_responses-examples\}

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

#### Responses \{#operation-get_span_evaluation_fields_v1_observability_spans_evaluations_fields_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### field_definitions \{#operation-get_span_evaluation_fields_v1_observability_spans_evaluations_fields_get_responses_200_application-json_field_definitions\}

##### OtelFieldDefinition \{#operation-get_span_evaluation_fields_v1_observability_spans_evaluations_fields_get_responses_200_application-json_field_definitions_otelfielddefinition\}

###### group \{#operation-get_span_evaluation_fields_v1_observability_spans_evaluations_fields_get_responses_200_application-json_field_definitions_otelfielddefinition_group\}

###### label \{#operation-get_span_evaluation_fields_v1_observability_spans_evaluations_fields_get_responses_200_application-json_field_definitions_otelfielddefinition_label\}

###### name \{#operation-get_span_evaluation_fields_v1_observability_spans_evaluations_fields_get_responses_200_application-json_field_definitions_otelfielddefinition_name\}

###### source_attribute_key \{#operation-get_span_evaluation_fields_v1_observability_spans_evaluations_fields_get_responses_200_application-json_field_definitions_otelfielddefinition_source_attribute_key\}

Raw OpenTelemetry attribute key this field is projected from, whether a span attribute (e.g. `gen_ai.request.model` for `request_model`) or a resource attribute (e.g. `service.name` for `service_name`). None when the field is a native OTLP field (like `span_name` or `trace_id`) or a nested attribute map (like `span_attributes`).

###### supported_aggregations \{#operation-get_span_evaluation_fields_v1_observability_spans_evaluations_fields_get_responses_200_application-json_field_definitions_otelfielddefinition_supported_aggregations\}

###### supported_operators \{#operation-get_span_evaluation_fields_v1_observability_spans_evaluations_fields_get_responses_200_application-json_field_definitions_otelfielddefinition_supported_operators\}

###### type \{#operation-get_span_evaluation_fields_v1_observability_spans_evaluations_fields_get_responses_200_application-json_field_definitions_otelfielddefinition_type\}

### <b>GET</b> /v1/observability/spans/fields/\{field\_name\}/options \{#operation-get_span_field_options_v1_observability_spans_fields_field_name_options_get\}

_Get options for a span field_

Get options for a span field

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.spans.fetchSpanFieldOptions({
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

    res = mistral.beta.observability.spans.fetch_span_field_options(field_name="<value>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/spans/fields/{field_name}/options \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_span_field_options_v1_observability_spans_fields_field_name_options_get_parameters\}

###### field_name \{#operation-get_span_field_options_v1_observability_spans_fields_field_name_options_get_parameters_field_name\}

###### from \{#operation-get_span_field_options_v1_observability_spans_fields_field_name_options_get_parameters_from\}

###### to \{#operation-get_span_field_options_v1_observability_spans_fields_field_name_options_get_parameters_to\}

#### Responses Examples \{#operation-get_span_field_options_v1_observability_spans_fields_field_name_options_get_responses-examples\}

200

```json
{
  "options": null
}
```

#### Responses \{#operation-get_span_field_options_v1_observability_spans_fields_field_name_options_get_responses\}

200

Successful Response

###### options \{#operation-get_span_field_options_v1_observability_spans_fields_field_name_options_get_responses_200_application-json_options\}

### <b>GET</b> /v1/observability/spans/evaluations/fields/\{field\_name\}/options \{#operation-get_span_evaluation_field_options_v1_observability_spans_evaluations_fields_field_name_options_get\}

_Get options for a span evaluation field_

Get options for a span evaluation field

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.spans.fetchSpanEvalFieldOptions({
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

    res = mistral.beta.observability.spans.fetch_span_eval_field_options(field_name="<value>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/spans/evaluations/fields/{field_name}/options \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_span_evaluation_field_options_v1_observability_spans_evaluations_fields_field_name_options_get_parameters\}

###### field_name \{#operation-get_span_evaluation_field_options_v1_observability_spans_evaluations_fields_field_name_options_get_parameters_field_name\}

###### from \{#operation-get_span_evaluation_field_options_v1_observability_spans_evaluations_fields_field_name_options_get_parameters_from\}

###### to \{#operation-get_span_evaluation_field_options_v1_observability_spans_evaluations_fields_field_name_options_get_parameters_to\}

#### Responses Examples \{#operation-get_span_evaluation_field_options_v1_observability_spans_evaluations_fields_field_name_options_get_responses-examples\}

200

```json
{
  "options": null
}
```

#### Responses \{#operation-get_span_evaluation_field_options_v1_observability_spans_evaluations_fields_field_name_options_get_responses\}

200

Successful Response

###### options \{#operation-get_span_evaluation_field_options_v1_observability_spans_evaluations_fields_field_name_options_get_responses_200_application-json_options\}
