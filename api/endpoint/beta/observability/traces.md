# Beta Observability Traces Endpoints

(beta) Observability API - traces.

### Examples

Real world code examples

_Search traces_

**POST** /v1/observability/traces/search

---

Search traces

### Parameters

application/json

##### from

date-time|null

##### to

date-time|null

##### page\_size

integer

##### cursor

string|null

### Request Body

application/json

##### search\_expression

string|null

200

Successful Response

##### traces

\*[FeedResultGetTrace](https://docs.mistral.ai/api/endpoint/beta/observability/traces#operation-search_traces_v1_observability_traces_search_post_responses_200_application-json_traces_feedresultgettrace)

#### Playground

Test the endpoints **live**

TypeScript

Python

cURL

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.traces.search(page_size=50)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.traces.search(page_size=50)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/traces/search \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

    curl https://api.mistral.ai/v1/observability/traces/search \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

200

    {
      "traces": {}
    }

    {
      "traces": {}
    }

_Aggregate traces_

**POST** /v1/observability/traces/aggregate

---

Aggregate traces

### Parameters

application/json

##### from

date-time|null

##### to

date-time|null

### Request Body

application/json

##### dimensions

array<string\>

##### limit

integer

_Default Value:_ `1000`

##### metric

\*[MetricDefinition](https://docs.mistral.ai/api/endpoint/beta/observability/traces#operation-aggregate_traces_v1_observability_traces_aggregate_post_request_metric_metricdefinition)

##### order\_by

[array](https://docs.mistral.ai/api/endpoint/beta/observability/traces#operation-aggregate_traces_v1_observability_traces_aggregate_post_request_order_by_orderbyclause)
<[OrderByClause](https://docs.mistral.ai/api/endpoint/beta/observability/traces#operation-aggregate_traces_v1_observability_traces_aggregate_post_request_order_by_orderbyclause)
\>|null

##### search\_expression

string|null

##### time\_dimension

[TimeDimension](https://docs.mistral.ai/api/endpoint/beta/observability/traces#operation-aggregate_traces_v1_observability_traces_aggregate_post_request_time_dimension_timedimension)
|null

200

Successful Response

##### data

\*[array](https://docs.mistral.ai/api/endpoint/beta/observability/traces#operation-aggregate_traces_v1_observability_traces_aggregate_post_responses_200_application-json_data_aggregationrow)
<[AggregationRow](https://docs.mistral.ai/api/endpoint/beta/observability/traces#operation-aggregate_traces_v1_observability_traces_aggregate_post_responses_200_application-json_data_aggregationrow)
\>

##### meta

\*[AggregationMeta](https://docs.mistral.ai/api/endpoint/beta/observability/traces#operation-aggregate_traces_v1_observability_traces_aggregate_post_responses_200_application-json_meta_aggregationmeta)

#### Playground

Test the endpoints **live**

TypeScript

Python

cURL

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

V2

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

200

    {
      "data": [\
        {\
          "metric_name": "ipsum eiusmod"\
        }\
      ],
      "meta": {
        "from_timestamp": "2025-12-17T10:25:07.818693Z",
        "to_timestamp": "2025-12-17T10:25:07.818693Z"
      }
    }

    {
      "data": [\
        {\
          "metric_name": "ipsum eiusmod"\
        }\
      ],
      "meta": {
        "from_timestamp": "2025-12-17T10:25:07.818693Z",
        "to_timestamp": "2025-12-17T10:25:07.818693Z"
      }
    }

_Get trace field definitions_

**GET** /v1/observability/traces/fields

---

Get trace field definitions

200

Successful Response

##### field\_definitions

\*[array](https://docs.mistral.ai/api/endpoint/beta/observability/traces#operation-get_trace_fields_v1_observability_traces_fields_get_responses_200_application-json_field_definitions_otelfielddefinition)
<[OtelFieldDefinition](https://docs.mistral.ai/api/endpoint/beta/observability/traces#operation-get_trace_fields_v1_observability_traces_fields_get_responses_200_application-json_field_definitions_otelfielddefinition)
\>

#### Playground

Test the endpoints **live**

TypeScript

Python

cURL

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.observability.traces.getTraceFields();

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.observability.traces.getTraceFields();

      console.log(result);
    }

    run();

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.traces.get_trace_fields()

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.traces.get_trace_fields()

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/traces/fields \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/observability/traces/fields \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "field_definitions": [\
        {\
          "label": "approved",\
          "name": "My resource",\
          "supported_aggregations": [\
            "count"\
          ],\
          "supported_operators": [\
            "eq"\
          ],\
          "type": "ENUM"\
        }\
      ]
    }

    {
      "field_definitions": [\
        {\
          "label": "approved",\
          "name": "My resource",\
          "supported_aggregations": [\
            "count"\
          ],\
          "supported_operators": [\
            "eq"\
          ],\
          "type": "ENUM"\
        }\
      ]
    }

_Get trace by id_

**GET** /v1/observability/traces/{trace\_id}

---

Get trace by id

### Parameters

application/json

##### trace\_id

\*string

200

Successful Response

##### agent\_id

\*string

##### agent\_name

\*string

##### cache\_creation\_input\_tokens

\*integer

##### cache\_read\_input\_tokens

\*integer

##### conversation\_id

\*string

##### customer\_id

\*string

##### duration\_ns

\*integer

##### end\_time

\*date-time

##### environment

\*string

##### error\_count

\*integer

##### evaluation\_count

\*integer

##### first\_turn\_last\_input\_message

\*string

##### first\_turn\_last\_output\_message

\*string

##### gen\_ai\_span\_count

\*integer

##### input\_tokens

\*integer

##### last\_turn\_last\_input\_message

\*string

##### last\_turn\_last\_output\_message

\*string

##### llm\_call\_count

\*integer

##### models\_used

\*array<string\>

##### organization\_id

\*string

##### output\_tokens

\*integer

##### retrieval\_count

\*integer

##### root\_span\_id

\*string

##### root\_span\_name

\*string

##### service\_name

\*string

##### span\_count

\*integer

##### start\_time

\*date-time

##### status\_code

\*"Error"|"Unset"

##### tool\_call\_count

\*integer

##### tools\_used

\*array<string\>

##### trace\_id

\*string

##### user\_id

\*string

##### workflow\_name

\*string

##### workspace\_id

\*string

#### Playground

Test the endpoints **live**

TypeScript

Python

cURL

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.traces.get_trace_by_id(trace_id="<id>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.traces.get_trace_by_id(trace_id="<id>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/traces/{trace_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/observability/traces/{trace_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "agent_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "agent_name": "support-assistant",
      "cache_creation_input_tokens": 87,
      "cache_read_input_tokens": 14,
      "conversation_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "customer_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "duration_ns": 56,
      "end_time": "2025-12-17T10:25:07.818693Z",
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
      "models_used": [\
        "nisi minim commodo irure minim"\
      ],
      "organization_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "output_tokens": 41,
      "retrieval_count": 18,
      "root_span_id": "occaecat",
      "root_span_name": "fugiat",
      "service_name": "workflow-worker",
      "span_count": 74,
      "start_time": "2025-12-17T10:25:07.818693Z",
      "status_code": "Error",
      "tool_call_count": 29,
      "tools_used": [\
        "nostrud anim"\
      ],
      "trace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "user_id": "9c0ab39f-0cd0-46cd-bd30-8bf2d50be5ce",
      "workflow_name": "support-workflow",
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

    {
      "agent_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "agent_name": "support-assistant",
      "cache_creation_input_tokens": 87,
      "cache_read_input_tokens": 14,
      "conversation_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "customer_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "duration_ns": 56,
      "end_time": "2025-12-17T10:25:07.818693Z",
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
      "models_used": [\
        "nisi minim commodo irure minim"\
      ],
      "organization_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "output_tokens": 41,
      "retrieval_count": 18,
      "root_span_id": "occaecat",
      "root_span_name": "fugiat",
      "service_name": "workflow-worker",
      "span_count": 74,
      "start_time": "2025-12-17T10:25:07.818693Z",
      "status_code": "Error",
      "tool_call_count": 29,
      "tools_used": [\
        "nostrud anim"\
      ],
      "trace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "user_id": "9c0ab39f-0cd0-46cd-bd30-8bf2d50be5ce",
      "workflow_name": "support-workflow",
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

_Get trace spans_

**GET** /v1/observability/traces/{trace\_id}/spans

---

Get trace spans

### Parameters

application/json

##### trace\_id

\*string

##### from

date-time|null

##### to

date-time|null

##### page\_size

integer

##### cursor

string|null

200

Successful Response

##### spans

\*[FeedResultGetSpan](https://docs.mistral.ai/api/endpoint/beta/observability/traces#operation-get_trace_spans_v1_observability_traces_trace_id_spans_get_responses_200_application-json_spans_feedresultgetspan)

#### Playground

Test the endpoints **live**

TypeScript

Python

cURL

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.traces.get_trace_spans(trace_id="<id>", page_size=50)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.traces.get_trace_spans(trace_id="<id>", page_size=50)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/traces/{trace_id}/spans \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/observability/traces/{trace_id}/spans \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "spans": {}
    }

    {
      "spans": {}
    }

_Get options for a trace field_

**GET** /v1/observability/traces/fields/{field\_name}/options

---

Get options for a trace field

### Parameters

application/json

##### field\_name

\*string

##### from

date-time|null

##### to

date-time|null

200

Successful Response

##### options

\*array<string\>|null

#### Playground

Test the endpoints **live**

TypeScript

Python

cURL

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.traces.fetch_options(field_name="<value>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.traces.fetch_options(field_name="<value>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/traces/fields/{field_name}/options \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/observability/traces/fields/{field_name}/options \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "options": null
    }

    {
      "options": null
    }

_Get span by id_

**GET** /v1/observability/traces/{trace\_id}/spans/{span\_id}

---

Get span by id

### Parameters

application/json

##### trace\_id

\*string

##### span\_id

\*string

##### from

date-time|null

##### to

date-time|null

200

Successful Response

##### agent\_description

\*string

##### agent\_id

\*string

##### agent\_name

\*string

##### agent\_version

\*string

##### conversation\_id

\*string

##### customer\_id

\*string

##### data\_source\_id

\*string

##### duration\_ns

\*integer

##### end\_time

\*date-time

##### error\_type

\*string

##### input\_messages

\*string

##### operation\_name

\*string

##### organization\_id

\*string

##### output\_messages

\*string

##### output\_type

\*string

##### parent\_span\_id

\*string

##### prompt\_name

\*string

##### provider\_name

\*string

##### request\_choice\_count

\*integer

##### request\_encoding\_formats

\*array<string\>

##### request\_frequency\_penalty

\*number|null

##### request\_max\_tokens

\*integer

##### request\_model

\*string

##### request\_presence\_penalty

\*number|null

##### request\_seed

\*integer

##### request\_stop\_sequences

\*array<string\>

##### request\_temperature

\*number|null

##### request\_top\_k

\*number|null

##### request\_top\_p

\*number|null

##### resource\_attributes

\*map<string\>

##### response\_finish\_reasons

\*array<string\>

##### response\_id

\*string

##### response\_model

\*string

##### scope\_name

\*string

##### scope\_version

\*string

##### service\_name

\*string

##### span\_attributes

\*map<string\>

##### span\_id

\*string

##### span\_kind

\*string

##### span\_name

\*string

##### start\_time

\*date-time

##### status\_code

\*"Error"|"Ok"|"Unset"

##### status\_message

\*string

##### system\_instructions

\*string

##### tool\_call\_arguments

\*string

##### tool\_call\_id

\*string

##### tool\_call\_result

\*string

##### tool\_definitions

\*string

##### tool\_name

\*string

##### tool\_type

\*string

##### trace\_id

\*string

##### trace\_state

\*string

##### usage\_cache\_creation\_input\_tokens

\*integer

##### usage\_cache\_read\_input\_tokens

\*integer

##### usage\_input\_tokens

\*integer

##### usage\_output\_tokens

\*integer

##### user\_id

\*string

##### workflow\_name

\*string

##### workspace\_id

\*string

#### Playground

Test the endpoints **live**

TypeScript

Python

cURL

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.traces.get_span_by_id(trace_id="<id>", span_id="<id>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.traces.get_span_by_id(trace_id="<id>", span_id="<id>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/traces/{trace_id}/spans/{span_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/observability/traces/{trace_id}/spans/{span_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "agent_description": "ipsum eiusmod",
      "agent_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "agent_name": "support-assistant",
      "agent_version": "occaecat dolor sit",
      "conversation_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "customer_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "data_source_id": "irure",
      "duration_ns": 87,
      "end_time": "2025-12-17T10:25:07.818693Z",
      "error_type": "dolor",
      "input_messages": "sunt",
      "operation_name": "nisi minim commodo irure minim",
      "organization_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "output_messages": "occaecat",
      "output_type": "fugiat",
      "parent_span_id": "non nisi proident Lorem",
      "prompt_name": "nostrud anim",
      "provider_name": "exercitation aliqua sint",
      "request_choice_count": 14,
      "request_encoding_formats": [\
        "ut sint"\
      ],
      "request_frequency_penalty": null,
      "request_max_tokens": 56,
      "request_model": "dolor voluptate eu",
      "request_presence_penalty": null,
      "request_seed": 91,
      "request_stop_sequences": [\
        "quis minim non magna quis"\
      ],
      "request_temperature": null,
      "request_top_k": null,
      "request_top_p": null,
      "resource_attributes": [\
        "et voluptate"\
      ],
      "response_finish_reasons": [\
        "commodo labore aliqua ad"\
      ],
      "response_id": "elit culpa est non",
      "response_model": "dolore aliqua eu",
      "scope_name": "proident",
      "scope_version": "anim eiusmod labore",
      "service_name": "workflow-worker",
      "span_attributes": [\
        "voluptate aliquip"\
      ],
      "span_id": "et excepteur dolore commodo id",
      "span_kind": "in consectetur excepteur sint",
      "span_name": "sunt amet",
      "start_time": "2025-12-17T10:25:07.818693Z",
      "status_code": "Error",
      "status_message": "duis ea",
      "system_instructions": "nisi laborum",
      "tool_call_arguments": "cupidatat nulla velit",
      "tool_call_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "tool_call_result": "velit qui velit ullamco",
      "tool_definitions": "ad do deserunt exercitation",
      "tool_name": "search",
      "tool_type": "velit laboris fugiat",
      "trace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "trace_state": "cillum culpa aute minim",
      "usage_cache_creation_input_tokens": 32,
      "usage_cache_read_input_tokens": 78,
      "usage_input_tokens": 5,
      "usage_output_tokens": 69,
      "user_id": "9c0ab39f-0cd0-46cd-bd30-8bf2d50be5ce",
      "workflow_name": "support-workflow",
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

    {
      "agent_description": "ipsum eiusmod",
      "agent_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "agent_name": "support-assistant",
      "agent_version": "occaecat dolor sit",
      "conversation_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "customer_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "data_source_id": "irure",
      "duration_ns": 87,
      "end_time": "2025-12-17T10:25:07.818693Z",
      "error_type": "dolor",
      "input_messages": "sunt",
      "operation_name": "nisi minim commodo irure minim",
      "organization_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "output_messages": "occaecat",
      "output_type": "fugiat",
      "parent_span_id": "non nisi proident Lorem",
      "prompt_name": "nostrud anim",
      "provider_name": "exercitation aliqua sint",
      "request_choice_count": 14,
      "request_encoding_formats": [\
        "ut sint"\
      ],
      "request_frequency_penalty": null,
      "request_max_tokens": 56,
      "request_model": "dolor voluptate eu",
      "request_presence_penalty": null,
      "request_seed": 91,
      "request_stop_sequences": [\
        "quis minim non magna quis"\
      ],
      "request_temperature": null,
      "request_top_k": null,
      "request_top_p": null,
      "resource_attributes": [\
        "et voluptate"\
      ],
      "response_finish_reasons": [\
        "commodo labore aliqua ad"\
      ],
      "response_id": "elit culpa est non",
      "response_model": "dolore aliqua eu",
      "scope_name": "proident",
      "scope_version": "anim eiusmod labore",
      "service_name": "workflow-worker",
      "span_attributes": [\
        "voluptate aliquip"\
      ],
      "span_id": "et excepteur dolore commodo id",
      "span_kind": "in consectetur excepteur sint",
      "span_name": "sunt amet",
      "start_time": "2025-12-17T10:25:07.818693Z",
      "status_code": "Error",
      "status_message": "duis ea",
      "system_instructions": "nisi laborum",
      "tool_call_arguments": "cupidatat nulla velit",
      "tool_call_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "tool_call_result": "velit qui velit ullamco",
      "tool_definitions": "ad do deserunt exercitation",
      "tool_name": "search",
      "tool_type": "velit laboris fugiat",
      "trace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "trace_state": "cillum culpa aute minim",
      "usage_cache_creation_input_tokens": 32,
      "usage_cache_read_input_tokens": 78,
      "usage_input_tokens": 5,
      "usage_output_tokens": 69,
      "user_id": "9c0ab39f-0cd0-46cd-bd30-8bf2d50be5ce",
      "workflow_name": "support-workflow",
      "workspace_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }
