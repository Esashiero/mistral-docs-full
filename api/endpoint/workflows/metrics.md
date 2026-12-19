# Workflows Metrics

Source: /api/endpoint/workflows/metrics

> Workflows API - metrics.

## Workflows Metrics Endpoints

Workflows API - metrics.

### <b>GET</b> /v1/workflows/\{workflow\_name\}/metrics \{#operation-get_workflow_metrics_v1_workflows_workflow_name_metrics_get\}

_Get Workflow Metrics_

Get comprehensive metrics for a specific workflow.

Args:
workflow_name: The name of the workflow type to get metrics for
start_time: Optional start time filter (ISO 8601 format)
end_time: Optional end time filter (ISO 8601 format)

Returns:
WorkflowMetrics: Dictionary containing metrics:
    - execution_count: Total number of executions
    - success_count: Number of successful executions
    - error_count: Number of failed/terminated executions
    - average_latency_ms: Average execution duration in milliseconds
    - retry_rate: Deprecated, always -1. Never measured retries; use error_count instead
    - latency_over_time: Time-series data of execution durations

Example:
GET /v1/workflows/MyWorkflow/metrics
GET /v1/workflows/MyWorkflow/metrics?start_time=2025-01-01T00:00:00Z
GET /v1/workflows/MyWorkflow/metrics?start_time=2025-01-01T00:00:00Z&end_time=2025-12-31T23:59:59Z

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.workflows.metrics.get_workflow_metrics(workflow_name="<value>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/{workflow_name}/metrics \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_workflow_metrics_v1_workflows_workflow_name_metrics_get_parameters\}

###### workflow_name \{#operation-get_workflow_metrics_v1_workflows_workflow_name_metrics_get_parameters_workflow_name\}

###### start_time \{#operation-get_workflow_metrics_v1_workflows_workflow_name_metrics_get_parameters_start_time\}

Filter workflows started after this time (ISO 8601)

###### end_time \{#operation-get_workflow_metrics_v1_workflows_workflow_name_metrics_get_parameters_end_time\}

Filter workflows started before this time (ISO 8601)

#### Responses Examples \{#operation-get_workflow_metrics_v1_workflows_workflow_name_metrics_get_responses-examples\}

200

```json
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
    "value": [
      [
        91
      ]
    ]
  },
  "retry_rate": {
    "value": 32
  },
  "success_count": {
    "value": 78
  }
}
```

#### Responses \{#operation-get_workflow_metrics_v1_workflows_workflow_name_metrics_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### average_latency_ms \{#operation-get_workflow_metrics_v1_workflows_workflow_name_metrics_get_responses_200_application-json_average_latency_ms\}

Scalar metric with a single value.

##### ScalarMetric \{#operation-get_workflow_metrics_v1_workflows_workflow_name_metrics_get_responses_200_application-json_average_latency_ms_scalarmetric\}

Scalar metric with a single value.

###### value \{#operation-get_workflow_metrics_v1_workflows_workflow_name_metrics_get_responses_200_application-json_average_latency_ms_scalarmetric_value\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### error_count \{#operation-get_workflow_metrics_v1_workflows_workflow_name_metrics_get_responses_200_application-json_error_count\}

Scalar metric with a single value.

##### ScalarMetric \{#operation-get_workflow_metrics_v1_workflows_workflow_name_metrics_get_responses_200_application-json_error_count_scalarmetric\}

Scalar metric with a single value.

###### value \{#operation-get_workflow_metrics_v1_workflows_workflow_name_metrics_get_responses_200_application-json_error_count_scalarmetric_value\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### execution_count \{#operation-get_workflow_metrics_v1_workflows_workflow_name_metrics_get_responses_200_application-json_execution_count\}

Scalar metric with a single value.

##### ScalarMetric \{#operation-get_workflow_metrics_v1_workflows_workflow_name_metrics_get_responses_200_application-json_execution_count_scalarmetric\}

Scalar metric with a single value.

###### value \{#operation-get_workflow_metrics_v1_workflows_workflow_name_metrics_get_responses_200_application-json_execution_count_scalarmetric_value\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### latency_over_time \{#operation-get_workflow_metrics_v1_workflows_workflow_name_metrics_get_responses_200_application-json_latency_over_time\}

Time-series metric with timestamp-value pairs.

##### TimeSeriesMetric \{#operation-get_workflow_metrics_v1_workflows_workflow_name_metrics_get_responses_200_application-json_latency_over_time_timeseriesmetric\}

Time-series metric with timestamp-value pairs.

###### value \{#operation-get_workflow_metrics_v1_workflows_workflow_name_metrics_get_responses_200_application-json_latency_over_time_timeseriesmetric_value\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### retry_rate \{#operation-get_workflow_metrics_v1_workflows_workflow_name_metrics_get_responses_200_application-json_retry_rate\}

Scalar metric with a single value.

##### ScalarMetric \{#operation-get_workflow_metrics_v1_workflows_workflow_name_metrics_get_responses_200_application-json_retry_rate_scalarmetric\}

Scalar metric with a single value.

###### value \{#operation-get_workflow_metrics_v1_workflows_workflow_name_metrics_get_responses_200_application-json_retry_rate_scalarmetric_value\}

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### success_count \{#operation-get_workflow_metrics_v1_workflows_workflow_name_metrics_get_responses_200_application-json_success_count\}

Scalar metric with a single value.

##### ScalarMetric \{#operation-get_workflow_metrics_v1_workflows_workflow_name_metrics_get_responses_200_application-json_success_count_scalarmetric\}

Scalar metric with a single value.

###### value \{#operation-get_workflow_metrics_v1_workflows_workflow_name_metrics_get_responses_200_application-json_success_count_scalarmetric_value\}
