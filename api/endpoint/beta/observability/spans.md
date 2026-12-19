# Beta Observability Spans Endpoints

(beta) Observability API - spans.

### Examples

Real world code examples

_Search spans_

**POST** /v1/observability/spans/search

---

Search spans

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

##### spans

\*[FeedResultGetSpan](https://docs.mistral.ai/api/endpoint/beta/observability/spans#operation-search_spans_v1_observability_spans_search_post_responses_200_application-json_spans_feedresultgetspan)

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
      const result = await mistral.beta.observability.spans.searchSpans({
        spansRequest: {},
      });

      console.log(result);
    }

    run();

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.spans.search_spans(page_size=50)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.spans.search_spans(page_size=50)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/spans/search \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

    curl https://api.mistral.ai/v1/observability/spans/search \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

200

    {
      "spans": {}
    }

    {
      "spans": {}
    }

_Aggregate spans_

**POST** /v1/observability/spans/aggregate

---

Aggregate spans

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

\*[MetricDefinition](https://docs.mistral.ai/api/endpoint/beta/observability/spans#operation-aggregate_spans_v1_observability_spans_aggregate_post_request_metric_metricdefinition)

##### order\_by

[array](https://docs.mistral.ai/api/endpoint/beta/observability/spans#operation-aggregate_spans_v1_observability_spans_aggregate_post_request_order_by_orderbyclause)
<[OrderByClause](https://docs.mistral.ai/api/endpoint/beta/observability/spans#operation-aggregate_spans_v1_observability_spans_aggregate_post_request_order_by_orderbyclause)
\>|null

##### search\_expression

string|null

##### time\_dimension

[TimeDimension](https://docs.mistral.ai/api/endpoint/beta/observability/spans#operation-aggregate_spans_v1_observability_spans_aggregate_post_request_time_dimension_timedimension)
|null

200

Successful Response

##### data

\*[array](https://docs.mistral.ai/api/endpoint/beta/observability/spans#operation-aggregate_spans_v1_observability_spans_aggregate_post_responses_200_application-json_data_aggregationrow)
<[AggregationRow](https://docs.mistral.ai/api/endpoint/beta/observability/spans#operation-aggregate_spans_v1_observability_spans_aggregate_post_responses_200_application-json_data_aggregationrow)
\>

##### meta

\*[AggregationMeta](https://docs.mistral.ai/api/endpoint/beta/observability/spans#operation-aggregate_spans_v1_observability_spans_aggregate_post_responses_200_application-json_meta_aggregationmeta)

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

V2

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

_Aggregate span evaluations_

**POST** /v1/observability/spans/evaluations/aggregate

---

Aggregate span evaluations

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

\*[MetricDefinition](https://docs.mistral.ai/api/endpoint/beta/observability/spans#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_request_metric_metricdefinition)

##### order\_by

[array](https://docs.mistral.ai/api/endpoint/beta/observability/spans#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_request_order_by_orderbyclause)
<[OrderByClause](https://docs.mistral.ai/api/endpoint/beta/observability/spans#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_request_order_by_orderbyclause)
\>|null

##### search\_expression

string|null

##### time\_dimension

[TimeDimension](https://docs.mistral.ai/api/endpoint/beta/observability/spans#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_request_time_dimension_timedimension)
|null

200

Successful Response

##### data

\*[array](https://docs.mistral.ai/api/endpoint/beta/observability/spans#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_responses_200_application-json_data_aggregationrow)
<[AggregationRow](https://docs.mistral.ai/api/endpoint/beta/observability/spans#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_responses_200_application-json_data_aggregationrow)
\>

##### meta

\*[AggregationMeta](https://docs.mistral.ai/api/endpoint/beta/observability/spans#operation-aggregate_span_evaluations_v1_observability_spans_evaluations_aggregate_post_responses_200_application-json_meta_aggregationmeta)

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

V2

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

_Search span evaluations_

**POST** /v1/observability/spans/evaluations/search

---

Search span evaluations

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

##### span\_evaluations

\*[FeedResultGetSpanEvaluation](https://docs.mistral.ai/api/endpoint/beta/observability/spans#operation-search_span_evaluations_v1_observability_spans_evaluations_search_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation)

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
      const result = await mistral.beta.observability.spans.searchSpanEvaluations({
        spanEvaluationsRequest: {},
      });

      console.log(result);
    }

    run();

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.spans.search_span_evaluations(page_size=50)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.spans.search_span_evaluations(page_size=50)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/spans/evaluations/search \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

    curl https://api.mistral.ai/v1/observability/spans/evaluations/search \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

200

    {
      "span_evaluations": {}
    }

    {
      "span_evaluations": {}
    }

_Search latest span evaluations_

**POST** /v1/observability/spans/evaluations/search/latest

---

Search latest span evaluations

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

##### span\_evaluations

\*[FeedResultGetSpanEvaluation](https://docs.mistral.ai/api/endpoint/beta/observability/spans#operation-search_latest_span_evaluations_v1_observability_spans_evaluations_search_latest_post_responses_200_application-json_span_evaluations_feedresultgetspanevaluation)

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
      const result = await mistral.beta.observability.spans.searchLatestSpanEvaluations({
        spanEvaluationsRequest: {},
      });

      console.log(result);
    }

    run();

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.spans.search_latest_span_evaluations(page_size=50)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.spans.search_latest_span_evaluations(page_size=50)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/spans/evaluations/search/latest \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

    curl https://api.mistral.ai/v1/observability/spans/evaluations/search/latest \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

200

    {
      "span_evaluations": {}
    }

    {
      "span_evaluations": {}
    }

_Search pipeline results_

**POST** /v1/observability/pipeline-results/search

---

Search pipeline results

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

##### pipeline\_config\_slugs

\*array<string\>

##### search\_expression

string|null

200

Successful Response

##### pipeline\_results

\*[FeedResultGetPipelineResult](https://docs.mistral.ai/api/endpoint/beta/observability/spans#operation-search_pipeline_results_v1_observability_pipeline_results_search_post_responses_200_application-json_pipeline_results_feedresultgetpipelineresult)

#### Playground

Test the endpoints **live**

Python

cURL

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.spans.search_pipeline_results(pipeline_config_slugs=[\
            "<value 1>",\
        ], page_size=50)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.spans.search_pipeline_results(pipeline_config_slugs=[\
            "<value 1>",\
        ], page_size=50)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/pipeline-results/search \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "pipeline_config_slugs": [\
        "ipsum eiusmod"\
      ]
    }'

    curl https://api.mistral.ai/v1/observability/pipeline-results/search \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "pipeline_config_slugs": [\
        "ipsum eiusmod"\
      ]
    }'

200

    {
      "pipeline_results": {}
    }

    {
      "pipeline_results": {}
    }

_Get span field definitions_

**GET** /v1/observability/spans/fields

---

Get span field definitions

200

Successful Response

##### field\_definitions

\*[array](https://docs.mistral.ai/api/endpoint/beta/observability/spans#operation-get_span_fields_v1_observability_spans_fields_get_responses_200_application-json_field_definitions_otelfielddefinition)
<[OtelFieldDefinition](https://docs.mistral.ai/api/endpoint/beta/observability/spans#operation-get_span_fields_v1_observability_spans_fields_get_responses_200_application-json_field_definitions_otelfielddefinition)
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
      const result = await mistral.beta.observability.spans.listSpanFields();

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.observability.spans.listSpanFields();

      console.log(result);
    }

    run();

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.spans.list_span_fields()

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.spans.list_span_fields()

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/spans/fields \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/observability/spans/fields \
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

_Get span evaluation field definitions_

**GET** /v1/observability/spans/evaluations/fields

---

Get span evaluation field definitions

200

Successful Response

##### field\_definitions

\*[array](https://docs.mistral.ai/api/endpoint/beta/observability/spans#operation-get_span_evaluation_fields_v1_observability_spans_evaluations_fields_get_responses_200_application-json_field_definitions_otelfielddefinition)
<[OtelFieldDefinition](https://docs.mistral.ai/api/endpoint/beta/observability/spans#operation-get_span_evaluation_fields_v1_observability_spans_evaluations_fields_get_responses_200_application-json_field_definitions_otelfielddefinition)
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
      const result = await mistral.beta.observability.spans.listSpanEvalFields();

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.observability.spans.listSpanEvalFields();

      console.log(result);
    }

    run();

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.spans.list_span_eval_fields()

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.spans.list_span_eval_fields()

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/spans/evaluations/fields \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/observability/spans/evaluations/fields \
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

_Get options for a span field_

**GET** /v1/observability/spans/fields/{field\_name}/options

---

Get options for a span field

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
      const result = await mistral.beta.observability.spans.fetchSpanFieldOptions({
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
      const result = await mistral.beta.observability.spans.fetchSpanFieldOptions({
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

        res = mistral.beta.observability.spans.fetch_span_field_options(field_name="<value>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.spans.fetch_span_field_options(field_name="<value>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/spans/fields/{field_name}/options \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/observability/spans/fields/{field_name}/options \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "options": null
    }

    {
      "options": null
    }

_Get options for a span evaluation field_

**GET** /v1/observability/spans/evaluations/fields/{field\_name}/options

---

Get options for a span evaluation field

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
      const result = await mistral.beta.observability.spans.fetchSpanEvalFieldOptions({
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
      const result = await mistral.beta.observability.spans.fetchSpanEvalFieldOptions({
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

        res = mistral.beta.observability.spans.fetch_span_eval_field_options(field_name="<value>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.spans.fetch_span_eval_field_options(field_name="<value>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/spans/evaluations/fields/{field_name}/options \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/observability/spans/evaluations/fields/{field_name}/options \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "options": null
    }

    {
      "options": null
    }
