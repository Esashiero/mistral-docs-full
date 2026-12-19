# Workflows Metrics Endpoints

Workflows API - metrics.

### Examples

Real world code examples

_Get Workflow Metrics_

**GET** /v1/workflows/{workflow\_name}/metrics

---

Get comprehensive metrics for a specific workflow.

Args: workflow\_name: The name of the workflow type to get metrics for start\_time: Optional start time filter (ISO 8601 format) end\_time: Optional end time filter (ISO 8601 format)

Returns: WorkflowMetrics: Dictionary containing metrics:
*   average\_latency\_ms: Average execution duration in milliseconds
*   retry\_rate: Deprecated, always -1. Never measured retries; use error\_count instead
*   latency\_over\_time: Time-series data of execution durations

Example: GET /v1/workflows/MyWorkflow/metrics GET /v1/workflows/MyWorkflow/metrics?start\_time=2025-01-01T00:00

GET /v1/workflows/MyWorkflow/metrics?start\_time=2025-01-01T00:00

&end\_time=2025-12-31T23:59

### Parameters

application/json

##### workflow\_name

\*string

##### start\_time

date-time|null

Filter workflows started after this time (ISO 8601)

##### end\_time

date-time|null

Filter workflows started before this time (ISO 8601)

200

Successful Response

##### average\_latency\_ms

\*[ScalarMetric](https://docs.mistral.ai/api/endpoint/workflows/metrics#operation-get_workflow_metrics_v1_workflows_workflow_name_metrics_get_responses_200_application-json_average_latency_ms_scalarmetric)

Scalar metric with a single value.

##### error\_count

\*[ScalarMetric](https://docs.mistral.ai/api/endpoint/workflows/metrics#operation-get_workflow_metrics_v1_workflows_workflow_name_metrics_get_responses_200_application-json_error_count_scalarmetric)

Scalar metric with a single value.

##### execution\_count

\*[ScalarMetric](https://docs.mistral.ai/api/endpoint/workflows/metrics#operation-get_workflow_metrics_v1_workflows_workflow_name_metrics_get_responses_200_application-json_execution_count_scalarmetric)

Scalar metric with a single value.

##### latency\_over\_time

\*[TimeSeriesMetric](https://docs.mistral.ai/api/endpoint/workflows/metrics#operation-get_workflow_metrics_v1_workflows_workflow_name_metrics_get_responses_200_application-json_latency_over_time_timeseriesmetric)

Time-series metric with timestamp-value pairs.

##### retry\_rate

\*[ScalarMetric](https://docs.mistral.ai/api/endpoint/workflows/metrics#operation-get_workflow_metrics_v1_workflows_workflow_name_metrics_get_responses_200_application-json_retry_rate_scalarmetric)

Scalar metric with a single value.

##### success\_count

\*[ScalarMetric](https://docs.mistral.ai/api/endpoint/workflows/metrics#operation-get_workflow_metrics_v1_workflows_workflow_name_metrics_get_responses_200_application-json_success_count_scalarmetric)

Scalar metric with a single value.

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
      const result = await mistral.workflows.metrics.getWorkflowMetrics({
        workflowName: "<value>",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.workflows.metrics.getWorkflowMetrics({
        workflowName: "<value>",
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

        res = mistral.workflows.metrics.get_workflow_metrics(workflow_name="<value>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.metrics.get_workflow_metrics(workflow_name="<value>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/{workflow_name}/metrics \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/workflows/{workflow_name}/metrics \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "average_latency_ms": {
        "value": 87
      },
      "error_count": {
        "value": 14
      },
      "execution_count": {
        "value": 56
      },
      "latency_over_time": {
        "value": [\
          [\
            91\
          ]\
        ]
      },
      "retry_rate": {
        "value": 32
      },
      "success_count": {
        "value": 78
      }
    }

    {
      "average_latency_ms": {
        "value": 87
      },
      "error_count": {
        "value": 14
      },
      "execution_count": {
        "value": 56
      },
      "latency_over_time": {
        "value": [\
          [\
            91\
          ]\
        ]
      },
      "retry_rate": {
        "value": 32
      },
      "success_count": {
        "value": 78
      }
    }
