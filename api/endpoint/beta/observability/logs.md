# Beta Observability Logs Endpoints

(beta) Observability API - logs.

### Examples

Real world code examples

_Search logs_

**POST** /v1/observability/logs/search

---

Search logs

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

##### order

"asc"|"desc"

_Default Value:_ `"desc"`

##### search\_expression

string|null

200

Successful Response

##### logs

\*[FeedResultGetLog](https://docs.mistral.ai/api/endpoint/beta/observability/logs#operation-search_logs_v1_observability_logs_search_post_responses_200_application-json_logs_feedresultgetlog)

#### Playground

Test the endpoints **live**

Python

cURL

TypeScript

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.logs.search(page_size=50, order="desc")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.logs.search(page_size=50, order="desc")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/logs/search \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

    curl https://api.mistral.ai/v1/observability/logs/search \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

    import { Mistral } from "@mistralai/mistralai";

    const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY });

    const result = await client.beta.observability.logs.search({
      pageSize: 50,
      logsRequest: {
        order: "desc",
      },
    });

    console.log(result.logs);

    import { Mistral } from "@mistralai/mistralai";

    const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY });

    const result = await client.beta.observability.logs.search({
      pageSize: 50,
      logsRequest: {
        order: "desc",
      },
    });

    console.log(result.logs);

200

    {
      "logs": {}
    }

    {
      "logs": {}
    }

_Get log field definitions_

**GET** /v1/observability/logs/fields

---

Get log field definitions

200

Successful Response

##### field\_definitions

\*[array](https://docs.mistral.ai/api/endpoint/beta/observability/logs#operation-get_log_fields_v1_observability_logs_fields_get_responses_200_application-json_field_definitions_otelfielddefinition)
<[OtelFieldDefinition](https://docs.mistral.ai/api/endpoint/beta/observability/logs#operation-get_log_fields_v1_observability_logs_fields_get_responses_200_application-json_field_definitions_otelfielddefinition)
\>

#### Playground

Test the endpoints **live**

Python

cURL

TypeScript

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.logs.list()

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.logs.list()

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/logs/fields \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/observability/logs/fields \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    import { Mistral } from "@mistralai/mistralai";

    const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY });

    const result = await client.beta.observability.logs.list();

    console.log(result.fieldDefinitions);

    import { Mistral } from "@mistralai/mistralai";

    const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY });

    const result = await client.beta.observability.logs.list();

    console.log(result.fieldDefinitions);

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

_Get options for a log field_

**GET** /v1/observability/logs/fields/{field\_name}/options

---

Get options for a log field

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

Python

cURL

TypeScript

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.logs.fetch_options(field_name="<value>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.observability.logs.fetch_options(field_name="<value>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/observability/logs/fields/{field_name}/options \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/observability/logs/fields/{field_name}/options \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    import { Mistral } from "@mistralai/mistralai";

    const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY });

    const result = await client.beta.observability.logs.fetchOptions({
      fieldName: "service_name",
    });

    console.log(result.options);

    import { Mistral } from "@mistralai/mistralai";

    const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY });

    const result = await client.beta.observability.logs.fetchOptions({
      fieldName: "service_name",
    });

    console.log(result.options);

200

    {
      "options": null
    }

    {
      "options": null
    }
