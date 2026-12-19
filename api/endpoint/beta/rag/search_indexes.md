# Beta Rag Search Indexes Endpoints

(beta) RAG API - search indexes.

### Examples

Real world code examples

_Get Deployment Summaries_

**GET** /v1/rag/deployments

---

Fetch all indexes available to a user

200

Successful Response

##### deployments

\*[array](https://docs.mistral.ai/api/endpoint/beta/rag/search_indexes#operation-get_deployment_summaries_v1_rag_deployments_get_responses_200_application-json_deployments_getdeploymentsummariesresponsedeployment)
<[GetDeploymentSummariesResponseDeployment](https://docs.mistral.ai/api/endpoint/beta/rag/search_indexes#operation-get_deployment_summaries_v1_rag_deployments_get_responses_200_application-json_deployments_getdeploymentsummariesresponsedeployment)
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
      const result = await mistral.beta.rag.searchIndexes.getDeploymentSummaries();

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.rag.searchIndexes.getDeploymentSummaries();

      console.log(result);
    }

    run();

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.rag.search_indexes.get_deployment_summaries()

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.rag.search_indexes.get_deployment_summaries()

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/rag/deployments \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/rag/deployments \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "deployments": [\
        {\
          "created_at": "2025-12-17T10:25:07.818693Z",\
          "creator_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "deployment": {\
            "indexes": [\
              {\
                "document_count": null,\
                "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
                "name": "My resource"\
              }\
            ]\
          },\
          "document_count": 87,\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "modified_at": "2025-12-17T10:41:03.469341Z",\
          "name": "My resource",\
          "status": "online"\
        }\
      ]
    }

    {
      "deployments": [\
        {\
          "created_at": "2025-12-17T10:25:07.818693Z",\
          "creator_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "deployment": {\
            "indexes": [\
              {\
                "document_count": null,\
                "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
                "name": "My resource"\
              }\
            ]\
          },\
          "document_count": 87,\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "modified_at": "2025-12-17T10:41:03.469341Z",\
          "name": "My resource",\
          "status": "online"\
        }\
      ]
    }

_Register (or re-register) a search index_

**PUT** /v1/rag/deployments

---

Register (or re-register) a search index

### Request Body

application/json

##### deployment

\*[RegisterDeploymentRequestVespaDeployment](https://docs.mistral.ai/api/endpoint/beta/rag/search_indexes#operation-register_deployment_v1_rag_deployments_put_request_deployment_registerdeploymentrequestvespadeployment)

##### name

\*string

##### status

"online"|"offline"

_Default Value:_ `"offline"`

200

Successful Response

##### id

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
      const result = await mistral.beta.rag.searchIndexes.registerDeployment({
        name: "<value>",
        deployment: {
          type: "vespa",
          vespaVersion: "<value>",
          indexes: [],
          queryUrl: "https://joyful-granny.info",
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
      const result = await mistral.beta.rag.searchIndexes.registerDeployment({
        name: "<value>",
        deployment: {
          type: "vespa",
          vespaVersion: "<value>",
          indexes: [],
          queryUrl: "https://joyful-granny.info",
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

        res = mistral.beta.rag.search_indexes.register_deployment(name="<value>", deployment={
            "type": "vespa",
            "vespa_version": "<value>",
            "indexes": [],
            "query_url": "https://joyful-granny.info",
        }, status="offline")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.rag.search_indexes.register_deployment(name="<value>", deployment={
            "type": "vespa",
            "vespa_version": "<value>",
            "indexes": [],
            "query_url": "https://joyful-granny.info",
        }, status="offline")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/rag/deployments \
     -X PUT \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "deployment": {
        "indexes": [\
          {\
            "fields": [\
              {\
                "index_type": "ann",\
                "multidimensional": false,\
                "name": "My resource",\
                "ranking": "count",\
                "storage": "in_memory",\
                "type": "int"\
              }\
            ],\
            "name": "My resource",\
            "sd": "reprehenderit ut dolore"\
          }\
        ],
        "query_url": "occaecat dolor sit",
        "vespa_version": "nostrud"
      },
      "name": "My resource"
    }'

    curl https://api.mistral.ai/v1/rag/deployments \
     -X PUT \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "deployment": {
        "indexes": [\
          {\
            "fields": [\
              {\
                "index_type": "ann",\
                "multidimensional": false,\
                "name": "My resource",\
                "ranking": "count",\
                "storage": "in_memory",\
                "type": "int"\
              }\
            ],\
            "name": "My resource",\
            "sd": "reprehenderit ut dolore"\
          }\
        ],
        "query_url": "occaecat dolor sit",
        "vespa_version": "nostrud"
      },
      "name": "My resource"
    }'

200

    {
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

    {
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

_Unregister Deployment_

**DELETE** /v1/rag/deployments/{deployment\_id}

---

Delete all information about a deployment

### Parameters

application/json

##### deployment\_id

\*string

200

Response Type

any

Successful Response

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
      const result = await mistral.beta.rag.searchIndexes.unregisterDeployment({
        deploymentId: "240a5e63-fd68-4806-8290-04cce22b4c37",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.rag.searchIndexes.unregisterDeployment({
        deploymentId: "240a5e63-fd68-4806-8290-04cce22b4c37",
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

        res = mistral.beta.rag.search_indexes.unregister_deployment(deployment_id="240a5e63-fd68-4806-8290-04cce22b4c37")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.rag.search_indexes.unregister_deployment(deployment_id="240a5e63-fd68-4806-8290-04cce22b4c37")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/rag/deployments/{deployment_id} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/rag/deployments/{deployment_id} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

200

    null

    null

_Update Index Metrics_

**PUT** /v1/rag/deployments/{deployment\_id}/metrics

---

Update the metrics for a given index

### Parameters

application/json

##### deployment\_id

\*string

### Request Body

application/json

[UpdateMetricsRequestDeploymentMetricsOnline](https://docs.mistral.ai/api/endpoint/beta/rag/search_indexes#operation-update_index_metrics_v1_rag_deployments_deployment_id_metrics_put_updatemetricsrequestdeploymentmetricsonline)
|[UpdateMetricsRequestDeploymentMetricsOffline](https://docs.mistral.ai/api/endpoint/beta/rag/search_indexes#operation-update_index_metrics_v1_rag_deployments_deployment_id_metrics_put_updatemetricsrequestdeploymentmetricsoffline)

#### UpdateMetricsRequestDeploymentMetricsOnline

{object}

#### UpdateMetricsRequestDeploymentMetricsOffline

{object}

200

Response Type

any

Successful Response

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
      const result = await mistral.beta.rag.searchIndexes.updateIndexMetrics({
        deploymentId: "b0c2f463-8aef-437d-83ac-d4bfae874584",
        requestBody: {
          status: "offline",
          clearMetrics: false,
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
      const result = await mistral.beta.rag.searchIndexes.updateIndexMetrics({
        deploymentId: "b0c2f463-8aef-437d-83ac-d4bfae874584",
        requestBody: {
          status: "offline",
          clearMetrics: false,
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

        res = mistral.beta.rag.search_indexes.update_index_metrics(deployment_id="b0c2f463-8aef-437d-83ac-d4bfae874584", request_body={
            "status": "offline",
            "clear_metrics": False,
        })

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.rag.search_indexes.update_index_metrics(deployment_id="b0c2f463-8aef-437d-83ac-d4bfae874584", request_body={
            "status": "offline",
            "clear_metrics": False,
        })

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/rag/deployments/{deployment_id}/metrics \
     -X PUT \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "document_count": 87,
      "index_metrics": [\
        {\
          "document_count": 14,\
          "name": "My resource"\
        }\
      ],
      "status": "consequat do"
    }'

    curl https://api.mistral.ai/v1/rag/deployments/{deployment_id}/metrics \
     -X PUT \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "document_count": 87,
      "index_metrics": [\
        {\
          "document_count": 14,\
          "name": "My resource"\
        }\
      ],
      "status": "consequat do"
    }'

200

    null

    null
