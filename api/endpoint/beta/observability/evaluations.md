# Beta Observability Evaluations

Source: /api/endpoint/beta/observability/evaluations

> (beta) Observability - Evaluations API.

## Beta Observability Evaluations Endpoints

(beta) Observability - Evaluations API.

### <b>GET</b> /v1/observability/pipelines \{#operation-list_pipelines_v1_observability_pipelines_get\}

_List pipelines_

List pipelines

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.evaluations.listPipelines({});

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

    res = mistral.beta.observability.evaluations.list_pipelines(page_size=50, page=1)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/pipelines \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-list_pipelines_v1_observability_pipelines_get_parameters\}

###### enabled \{#operation-list_pipelines_v1_observability_pipelines_get_parameters_enabled\}

###### from \{#operation-list_pipelines_v1_observability_pipelines_get_parameters_from\}

###### to \{#operation-list_pipelines_v1_observability_pipelines_get_parameters_to\}

###### page_size \{#operation-list_pipelines_v1_observability_pipelines_get_parameters_page_size\}

###### page \{#operation-list_pipelines_v1_observability_pipelines_get_parameters_page\}

###### q \{#operation-list_pipelines_v1_observability_pipelines_get_parameters_q\}

#### Responses Examples \{#operation-list_pipelines_v1_observability_pipelines_get_responses-examples\}

200

```json
{
  "pipelines": {
    "count": 87
  }
}
```

#### Responses \{#operation-list_pipelines_v1_observability_pipelines_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### pipelines \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines\}

##### PaginatedResultPipeline \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline\}

###### count \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_count\}

###### next \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_next\}

###### previous \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_previous\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### results \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results\}

##### Pipeline \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline\}

Pipeline response schema. Pipelines are hard-deleted — no deleted_at field.

###### created_at \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_created_at\}

###### creator_id \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_creator_id\}

###### description \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_description\}

###### enabled \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_enabled\}

###### id \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_id\}

###### name \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_name\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### pipeline_configs \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs\}

##### PipelineConfig \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig\}

###### created_at \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_created_at\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### definition \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition\}

##### DetectionDefinitionV1 \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_detectiondefinitionv1\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"},{"title":"Min Items: 1","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### patterns \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_detectiondefinitionv1_patterns\}

##### DetectionPattern \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_detectiondefinitionv1_patterns_detectionpattern\}

###### category \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_detectiondefinitionv1_patterns_detectionpattern_category\}

###### confidence \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_detectiondefinitionv1_patterns_detectionpattern_confidence\}

###### name \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_detectiondefinitionv1_patterns_detectionpattern_name\}

###### regex \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_detectiondefinitionv1_patterns_detectionpattern_regex\}

###### target_attributes \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_detectiondefinitionv1_target_attributes\}

##### ModerationDefinitionV1 \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_moderationdefinitionv1\}

###### model \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_moderationdefinitionv1_model\}

_Default Value:_ `"mistral-moderation-latest"`

###### target_attributes \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_moderationdefinitionv1_target_attributes\}

##### JudgeDefinitionV1 \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_judgedefinitionv1\}

The fully materialized LLM judge behavior stored in a pipeline config.

###### mapping \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_mapping\}

###### max_tokens \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_max_tokens\}

###### model \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_model\}

###### prompt \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_prompt\}

###### random_seed \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_random_seed\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### result_spec \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec\}

##### EvaluationBooleanResultSpec \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationbooleanresultspec\}

###### type \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationbooleanresultspec_type\}

_Default Value:_ `"boolean"`

##### EvaluationCategoricalResultSpec \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationcategoricalresultspec\}

###### labels \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationcategoricalresultspec_labels\}

###### type \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationcategoricalresultspec_type\}

_Default Value:_ `"categorical"`

##### EvaluationNumericResultSpec \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationnumericresultspec\}

###### max \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationnumericresultspec_max\}

###### min \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationnumericresultspec_min\}

###### type \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationnumericresultspec_type\}

_Default Value:_ `"numeric"`

###### temperature \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_temperature\}

###### top_p \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_top_p\}

###### use_cache \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_use_cache\}

_Default Value:_ `true`

##### ExportDefinitionV1 \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_exportdefinitionv1\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### destination \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_exportdefinitionv1_destination\}

##### OTLPDestination \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_exportdefinitionv1_destination_otlpdestination\}

###### endpoint \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_exportdefinitionv1_destination_otlpdestination_endpoint\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_exportdefinitionv1_destination_otlpdestination_headers\}

##### PipelineConfigHeader \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_exportdefinitionv1_destination_otlpdestination_headers_pipelineconfigheader\}

###### value \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_exportdefinitionv1_destination_otlpdestination_headers_pipelineconfigheader_value\}

###### insecure \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_exportdefinitionv1_destination_otlpdestination_insecure\}

_Default Value:_ `false`

###### protocol \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_definition_exportdefinitionv1_destination_otlpdestination_protocol\}

###### deleted_at \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_deleted_at\}

###### enabled \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_enabled\}

###### id \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_id\}

###### name \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_name\}

###### pipeline_kind \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_pipeline_kind\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### sampling \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_sampling\}

##### ProbabilisticSampling \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_sampling_probabilisticsampling\}

###### percentage \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_sampling_probabilisticsampling_percentage\}

###### type \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_sampling_probabilisticsampling_type\}

_Default Value:_ `"probabilistic"`

##### AttributeHashSampling \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_sampling_attributehashsampling\}

###### attribute \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_sampling_attributehashsampling_attribute\}

###### percentage \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_sampling_attributehashsampling_percentage\}

###### type \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_sampling_attributehashsampling_type\}

_Default Value:_ `"attribute_hash"`

###### scope \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_scope\}

###### scorer_slug \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_scorer_slug\}

###### scorer_version \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_scorer_version\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### selectors \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_selectors\}

##### PipelineConfigSelector \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_selectors_pipelineconfigselector\}

###### filter \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_selectors_pipelineconfigselector_filter\}

###### source_kind \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_selectors_pipelineconfigselector_source_kind\}

###### slug \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_slug\}

###### updated_at \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_updated_at\}

###### workspace_id \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_pipeline_configs_pipelineconfig_workspace_id\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### selectors \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_selectors\}

##### PipelineConfigSelector \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_selectors_pipelineconfigselector\}

###### filter \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_selectors_pipelineconfigselector_filter\}

###### source_kind \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_selectors_pipelineconfigselector_source_kind\}

###### slug \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_slug\}

###### updated_at \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_updated_at\}

###### workspace_id \{#operation-list_pipelines_v1_observability_pipelines_get_responses_200_application-json_pipelines_paginatedresultpipeline_results_pipeline_workspace_id\}

### <b>POST</b> /v1/observability/pipelines \{#operation-create_pipeline_v1_observability_pipelines_post\}

_Create a pipeline_

Create a pipeline

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.evaluations.createPipeline({
    name: "<value>",
    selectors: [],
    definitions: [
      {
        slug: "<value>",
      },
    ],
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

    res = mistral.beta.observability.evaluations.create_pipeline(name="<value>", selectors=[], definitions=[
        {
            "slug": "<value>",
        },
    ], enabled=True)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/pipelines \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "definitions": [
    {
      "slug": "ipsum eiusmod"
    }
  ],
  "name": "consequat do",
  "selectors": [
    {
      "source_kind": "span"
    }
  ]
}'
```

#### Request Example \{#operation-create_pipeline_v1_observability_pipelines_post_request-examples\}

```json
{
  "definitions": [
    {
      "slug": "ipsum eiusmod"
    }
  ],
  "name": "consequat do",
  "selectors": [
    {
      "source_kind": "span"
    }
  ]
}
```

#### Request Body \{#operation-create_pipeline_v1_observability_pipelines_post_request\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"},{"title":"Min Items: 1","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### definitions \{#operation-create_pipeline_v1_observability_pipelines_post_request_definitions\}

##### LlmJudgeReference \{#operation-create_pipeline_v1_observability_pipelines_post_request_definitions_llmjudgereference\}

The scorer selected to build a judge pipeline configuration.

###### mapping \{#operation-create_pipeline_v1_observability_pipelines_post_request_definitions_llmjudgereference_mapping\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### sampling \{#operation-create_pipeline_v1_observability_pipelines_post_request_definitions_llmjudgereference_sampling\}

##### ProbabilisticSampling \{#operation-create_pipeline_v1_observability_pipelines_post_request_definitions_llmjudgereference_sampling_probabilisticsampling\}

###### percentage \{#operation-create_pipeline_v1_observability_pipelines_post_request_definitions_llmjudgereference_sampling_probabilisticsampling_percentage\}

###### type \{#operation-create_pipeline_v1_observability_pipelines_post_request_definitions_llmjudgereference_sampling_probabilisticsampling_type\}

_Default Value:_ `"probabilistic"`

##### AttributeHashSampling \{#operation-create_pipeline_v1_observability_pipelines_post_request_definitions_llmjudgereference_sampling_attributehashsampling\}

###### attribute \{#operation-create_pipeline_v1_observability_pipelines_post_request_definitions_llmjudgereference_sampling_attributehashsampling_attribute\}

###### percentage \{#operation-create_pipeline_v1_observability_pipelines_post_request_definitions_llmjudgereference_sampling_attributehashsampling_percentage\}

###### type \{#operation-create_pipeline_v1_observability_pipelines_post_request_definitions_llmjudgereference_sampling_attributehashsampling_type\}

_Default Value:_ `"attribute_hash"`

###### slug \{#operation-create_pipeline_v1_observability_pipelines_post_request_definitions_llmjudgereference_slug\}

###### description \{#operation-create_pipeline_v1_observability_pipelines_post_request_description\}

###### enabled \{#operation-create_pipeline_v1_observability_pipelines_post_request_enabled\}

_Default Value:_ `true`

###### name \{#operation-create_pipeline_v1_observability_pipelines_post_request_name\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### selectors \{#operation-create_pipeline_v1_observability_pipelines_post_request_selectors\}

##### PipelineConfigSelector \{#operation-create_pipeline_v1_observability_pipelines_post_request_selectors_pipelineconfigselector\}

###### filter \{#operation-create_pipeline_v1_observability_pipelines_post_request_selectors_pipelineconfigselector_filter\}

###### source_kind \{#operation-create_pipeline_v1_observability_pipelines_post_request_selectors_pipelineconfigselector_source_kind\}

#### Responses Examples \{#operation-create_pipeline_v1_observability_pipelines_post_responses-examples\}

201

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "creator_id": null,
  "description": null,
  "enabled": false,
  "id": "ipsum eiusmod",
  "name": "consequat do",
  "pipeline_configs": [
    {
      "created_at": "2025-10-07T20:56:01.974Z",
      "definition": {
        "patterns": [
          {
            "category": "reprehenderit ut dolore",
            "confidence": "occaecat dolor sit",
            "name": "nostrud",
            "regex": "aute aliqua aute commodo"
          }
        ],
        "target_attributes": [
          "irure"
        ]
      },
      "deleted_at": null,
      "enabled": false,
      "id": "dolor",
      "name": "sunt",
      "pipeline_kind": "detection-v1",
      "scope": "workspace",
      "selectors": [
        {
          "source_kind": "span"
        }
      ],
      "slug": "nisi minim commodo irure minim",
      "updated_at": "2025-10-07T20:56:01.974Z",
      "workspace_id": "do do sint mollit"
    }
  ],
  "selectors": [
    {
      "source_kind": "span"
    }
  ],
  "slug": "occaecat",
  "updated_at": "2025-10-07T20:56:01.974Z",
  "workspace_id": "fugiat"
}
```

#### Server-Side Events \{#operation-create_pipeline_v1_observability_pipelines_post_responses\}

201

Successful Response

###### created_at \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_created_at\}

###### creator_id \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_creator_id\}

###### description \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_description\}

###### enabled \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_enabled\}

###### id \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_id\}

###### name \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_name\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### pipeline_configs \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs\}

##### PipelineConfig \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig\}

###### created_at \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_created_at\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### definition \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition\}

##### DetectionDefinitionV1 \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_detectiondefinitionv1\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"},{"title":"Min Items: 1","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### patterns \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_detectiondefinitionv1_patterns\}

##### DetectionPattern \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_detectiondefinitionv1_patterns_detectionpattern\}

###### category \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_detectiondefinitionv1_patterns_detectionpattern_category\}

###### confidence \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_detectiondefinitionv1_patterns_detectionpattern_confidence\}

###### name \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_detectiondefinitionv1_patterns_detectionpattern_name\}

###### regex \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_detectiondefinitionv1_patterns_detectionpattern_regex\}

###### target_attributes \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_detectiondefinitionv1_target_attributes\}

##### ModerationDefinitionV1 \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_moderationdefinitionv1\}

###### model \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_moderationdefinitionv1_model\}

_Default Value:_ `"mistral-moderation-latest"`

###### target_attributes \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_moderationdefinitionv1_target_attributes\}

##### JudgeDefinitionV1 \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1\}

The fully materialized LLM judge behavior stored in a pipeline config.

###### mapping \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_mapping\}

###### max_tokens \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_max_tokens\}

###### model \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_model\}

###### prompt \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_prompt\}

###### random_seed \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_random_seed\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### result_spec \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec\}

##### EvaluationBooleanResultSpec \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationbooleanresultspec\}

###### type \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationbooleanresultspec_type\}

_Default Value:_ `"boolean"`

##### EvaluationCategoricalResultSpec \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationcategoricalresultspec\}

###### labels \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationcategoricalresultspec_labels\}

###### type \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationcategoricalresultspec_type\}

_Default Value:_ `"categorical"`

##### EvaluationNumericResultSpec \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationnumericresultspec\}

###### max \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationnumericresultspec_max\}

###### min \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationnumericresultspec_min\}

###### type \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationnumericresultspec_type\}

_Default Value:_ `"numeric"`

###### temperature \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_temperature\}

###### top_p \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_top_p\}

###### use_cache \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_use_cache\}

_Default Value:_ `true`

##### ExportDefinitionV1 \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_exportdefinitionv1\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### destination \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_exportdefinitionv1_destination\}

##### OTLPDestination \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_exportdefinitionv1_destination_otlpdestination\}

###### endpoint \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_exportdefinitionv1_destination_otlpdestination_endpoint\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_exportdefinitionv1_destination_otlpdestination_headers\}

##### PipelineConfigHeader \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_exportdefinitionv1_destination_otlpdestination_headers_pipelineconfigheader\}

###### value \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_exportdefinitionv1_destination_otlpdestination_headers_pipelineconfigheader_value\}

###### insecure \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_exportdefinitionv1_destination_otlpdestination_insecure\}

_Default Value:_ `false`

###### protocol \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_definition_exportdefinitionv1_destination_otlpdestination_protocol\}

###### deleted_at \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_deleted_at\}

###### enabled \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_enabled\}

###### id \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_id\}

###### name \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_name\}

###### pipeline_kind \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_pipeline_kind\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### sampling \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_sampling\}

##### ProbabilisticSampling \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_sampling_probabilisticsampling\}

###### percentage \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_sampling_probabilisticsampling_percentage\}

###### type \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_sampling_probabilisticsampling_type\}

_Default Value:_ `"probabilistic"`

##### AttributeHashSampling \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_sampling_attributehashsampling\}

###### attribute \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_sampling_attributehashsampling_attribute\}

###### percentage \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_sampling_attributehashsampling_percentage\}

###### type \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_sampling_attributehashsampling_type\}

_Default Value:_ `"attribute_hash"`

###### scope \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_scope\}

###### scorer_slug \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_scorer_slug\}

###### scorer_version \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_scorer_version\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### selectors \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_selectors\}

##### PipelineConfigSelector \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_selectors_pipelineconfigselector\}

###### filter \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_selectors_pipelineconfigselector_filter\}

###### source_kind \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_selectors_pipelineconfigselector_source_kind\}

###### slug \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_slug\}

###### updated_at \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_updated_at\}

###### workspace_id \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_pipeline_configs_pipelineconfig_workspace_id\}

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### selectors \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_selectors\}

##### PipelineConfigSelector \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_selectors_pipelineconfigselector\}

###### filter \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_selectors_pipelineconfigselector_filter\}

###### source_kind \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_selectors_pipelineconfigselector_source_kind\}

###### slug \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_slug\}

###### updated_at \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_updated_at\}

###### workspace_id \{#operation-create_pipeline_v1_observability_pipelines_post_responses_201_application-json_workspace_id\}

### <b>GET</b> /v1/observability/pipelines/\{pipeline\_id\} \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get\}

_Get a pipeline_

Get a pipeline

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.evaluations.getPipeline({
    pipelineId: "aafed470-377a-4e11-85ec-e5de5b40c79f",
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

    res = mistral.beta.observability.evaluations.get_pipeline(pipeline_id="aafed470-377a-4e11-85ec-e5de5b40c79f")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/pipelines/{pipeline_id} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_parameters\}

###### pipeline_id \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_parameters_pipeline_id\}

#### Responses Examples \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "creator_id": null,
  "description": null,
  "enabled": false,
  "id": "ipsum eiusmod",
  "name": "consequat do",
  "pipeline_configs": [
    {
      "created_at": "2025-10-07T20:56:01.974Z",
      "definition": {
        "patterns": [
          {
            "category": "reprehenderit ut dolore",
            "confidence": "occaecat dolor sit",
            "name": "nostrud",
            "regex": "aute aliqua aute commodo"
          }
        ],
        "target_attributes": [
          "irure"
        ]
      },
      "deleted_at": null,
      "enabled": false,
      "id": "dolor",
      "name": "sunt",
      "pipeline_kind": "detection-v1",
      "scope": "workspace",
      "selectors": [
        {
          "source_kind": "span"
        }
      ],
      "slug": "nisi minim commodo irure minim",
      "updated_at": "2025-10-07T20:56:01.974Z",
      "workspace_id": "do do sint mollit"
    }
  ],
  "selectors": [
    {
      "source_kind": "span"
    }
  ],
  "slug": "occaecat",
  "updated_at": "2025-10-07T20:56:01.974Z",
  "workspace_id": "fugiat"
}
```

#### Responses \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses\}

200

Successful Response

###### created_at \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_created_at\}

###### creator_id \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_creator_id\}

###### description \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_description\}

###### enabled \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_enabled\}

###### id \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_id\}

###### name \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_name\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### pipeline_configs \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs\}

##### PipelineConfig \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig\}

###### created_at \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_created_at\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### definition \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition\}

##### DetectionDefinitionV1 \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_detectiondefinitionv1\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"},{"title":"Min Items: 1","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### patterns \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_detectiondefinitionv1_patterns\}

##### DetectionPattern \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_detectiondefinitionv1_patterns_detectionpattern\}

###### category \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_detectiondefinitionv1_patterns_detectionpattern_category\}

###### confidence \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_detectiondefinitionv1_patterns_detectionpattern_confidence\}

###### name \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_detectiondefinitionv1_patterns_detectionpattern_name\}

###### regex \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_detectiondefinitionv1_patterns_detectionpattern_regex\}

###### target_attributes \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_detectiondefinitionv1_target_attributes\}

##### ModerationDefinitionV1 \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_moderationdefinitionv1\}

###### model \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_moderationdefinitionv1_model\}

_Default Value:_ `"mistral-moderation-latest"`

###### target_attributes \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_moderationdefinitionv1_target_attributes\}

##### JudgeDefinitionV1 \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1\}

The fully materialized LLM judge behavior stored in a pipeline config.

###### mapping \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_mapping\}

###### max_tokens \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_max_tokens\}

###### model \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_model\}

###### prompt \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_prompt\}

###### random_seed \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_random_seed\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### result_spec \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec\}

##### EvaluationBooleanResultSpec \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationbooleanresultspec\}

###### type \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationbooleanresultspec_type\}

_Default Value:_ `"boolean"`

##### EvaluationCategoricalResultSpec \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationcategoricalresultspec\}

###### labels \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationcategoricalresultspec_labels\}

###### type \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationcategoricalresultspec_type\}

_Default Value:_ `"categorical"`

##### EvaluationNumericResultSpec \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationnumericresultspec\}

###### max \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationnumericresultspec_max\}

###### min \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationnumericresultspec_min\}

###### type \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationnumericresultspec_type\}

_Default Value:_ `"numeric"`

###### temperature \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_temperature\}

###### top_p \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_top_p\}

###### use_cache \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_use_cache\}

_Default Value:_ `true`

##### ExportDefinitionV1 \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_exportdefinitionv1\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### destination \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_exportdefinitionv1_destination\}

##### OTLPDestination \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_exportdefinitionv1_destination_otlpdestination\}

###### endpoint \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_exportdefinitionv1_destination_otlpdestination_endpoint\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_exportdefinitionv1_destination_otlpdestination_headers\}

##### PipelineConfigHeader \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_exportdefinitionv1_destination_otlpdestination_headers_pipelineconfigheader\}

###### value \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_exportdefinitionv1_destination_otlpdestination_headers_pipelineconfigheader_value\}

###### insecure \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_exportdefinitionv1_destination_otlpdestination_insecure\}

_Default Value:_ `false`

###### protocol \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_definition_exportdefinitionv1_destination_otlpdestination_protocol\}

###### deleted_at \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_deleted_at\}

###### enabled \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_enabled\}

###### id \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_id\}

###### name \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_name\}

###### pipeline_kind \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_pipeline_kind\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### sampling \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_sampling\}

##### ProbabilisticSampling \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_sampling_probabilisticsampling\}

###### percentage \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_sampling_probabilisticsampling_percentage\}

###### type \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_sampling_probabilisticsampling_type\}

_Default Value:_ `"probabilistic"`

##### AttributeHashSampling \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_sampling_attributehashsampling\}

###### attribute \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_sampling_attributehashsampling_attribute\}

###### percentage \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_sampling_attributehashsampling_percentage\}

###### type \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_sampling_attributehashsampling_type\}

_Default Value:_ `"attribute_hash"`

###### scope \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_scope\}

###### scorer_slug \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_scorer_slug\}

###### scorer_version \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_scorer_version\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### selectors \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_selectors\}

##### PipelineConfigSelector \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_selectors_pipelineconfigselector\}

###### filter \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_selectors_pipelineconfigselector_filter\}

###### source_kind \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_selectors_pipelineconfigselector_source_kind\}

###### slug \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_slug\}

###### updated_at \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_updated_at\}

###### workspace_id \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_pipeline_configs_pipelineconfig_workspace_id\}

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### selectors \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_selectors\}

##### PipelineConfigSelector \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_selectors_pipelineconfigselector\}

###### filter \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_selectors_pipelineconfigselector_filter\}

###### source_kind \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_selectors_pipelineconfigselector_source_kind\}

###### slug \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_slug\}

###### updated_at \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_updated_at\}

###### workspace_id \{#operation-get_pipeline_v1_observability_pipelines_pipeline_id_get_responses_200_application-json_workspace_id\}

### <b>PUT</b> /v1/observability/pipelines/\{pipeline\_id\} \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put\}

_Update a pipeline_

Update a pipeline

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.evaluations.updatePipeline({
    pipelineId: "99632c18-966b-48d2-8d1f-b02c9a9bf9df",
    updatePipelineRequest: {},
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

    res = mistral.beta.observability.evaluations.update_pipeline(pipeline_id="2c18966b-8d2d-41fb-a02c-9a9bf9df2919")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/pipelines/{pipeline_id} \
 -X PUT \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Parameters \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_parameters\}

###### pipeline_id \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_parameters_pipeline_id\}

#### Request Example \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_request-examples\}

```json
{}
```

#### Request Body \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_request\}

<ExpandableProperty
typeAnnotations={[{"title":"Min Items: 1","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### definitions \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_request_definitions\}

##### LlmJudgeReference \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_request_definitions_llmjudgereference\}

The scorer selected to build a judge pipeline configuration.

###### mapping \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_request_definitions_llmjudgereference_mapping\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### sampling \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_request_definitions_llmjudgereference_sampling\}

##### ProbabilisticSampling \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_request_definitions_llmjudgereference_sampling_probabilisticsampling\}

###### percentage \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_request_definitions_llmjudgereference_sampling_probabilisticsampling_percentage\}

###### type \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_request_definitions_llmjudgereference_sampling_probabilisticsampling_type\}

_Default Value:_ `"probabilistic"`

##### AttributeHashSampling \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_request_definitions_llmjudgereference_sampling_attributehashsampling\}

###### attribute \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_request_definitions_llmjudgereference_sampling_attributehashsampling_attribute\}

###### percentage \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_request_definitions_llmjudgereference_sampling_attributehashsampling_percentage\}

###### type \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_request_definitions_llmjudgereference_sampling_attributehashsampling_type\}

_Default Value:_ `"attribute_hash"`

###### slug \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_request_definitions_llmjudgereference_slug\}

###### description \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_request_description\}

###### enabled \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_request_enabled\}

###### name \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_request_name\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### selectors \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_request_selectors\}

##### PipelineConfigSelector \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_request_selectors_pipelineconfigselector\}

###### filter \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_request_selectors_pipelineconfigselector_filter\}

###### source_kind \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_request_selectors_pipelineconfigselector_source_kind\}

#### Responses Examples \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "creator_id": null,
  "description": null,
  "enabled": false,
  "id": "ipsum eiusmod",
  "name": "consequat do",
  "pipeline_configs": [
    {
      "created_at": "2025-10-07T20:56:01.974Z",
      "definition": {
        "patterns": [
          {
            "category": "reprehenderit ut dolore",
            "confidence": "occaecat dolor sit",
            "name": "nostrud",
            "regex": "aute aliqua aute commodo"
          }
        ],
        "target_attributes": [
          "irure"
        ]
      },
      "deleted_at": null,
      "enabled": false,
      "id": "dolor",
      "name": "sunt",
      "pipeline_kind": "detection-v1",
      "scope": "workspace",
      "selectors": [
        {
          "source_kind": "span"
        }
      ],
      "slug": "nisi minim commodo irure minim",
      "updated_at": "2025-10-07T20:56:01.974Z",
      "workspace_id": "do do sint mollit"
    }
  ],
  "selectors": [
    {
      "source_kind": "span"
    }
  ],
  "slug": "occaecat",
  "updated_at": "2025-10-07T20:56:01.974Z",
  "workspace_id": "fugiat"
}
```

#### Responses \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses\}

200

Successful Response

###### created_at \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_created_at\}

###### creator_id \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_creator_id\}

###### description \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_description\}

###### enabled \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_enabled\}

###### id \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_id\}

###### name \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_name\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### pipeline_configs \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs\}

##### PipelineConfig \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig\}

###### created_at \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_created_at\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### definition \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition\}

##### DetectionDefinitionV1 \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_detectiondefinitionv1\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"},{"title":"Min Items: 1","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### patterns \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_detectiondefinitionv1_patterns\}

##### DetectionPattern \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_detectiondefinitionv1_patterns_detectionpattern\}

###### category \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_detectiondefinitionv1_patterns_detectionpattern_category\}

###### confidence \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_detectiondefinitionv1_patterns_detectionpattern_confidence\}

###### name \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_detectiondefinitionv1_patterns_detectionpattern_name\}

###### regex \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_detectiondefinitionv1_patterns_detectionpattern_regex\}

###### target_attributes \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_detectiondefinitionv1_target_attributes\}

##### ModerationDefinitionV1 \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_moderationdefinitionv1\}

###### model \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_moderationdefinitionv1_model\}

_Default Value:_ `"mistral-moderation-latest"`

###### target_attributes \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_moderationdefinitionv1_target_attributes\}

##### JudgeDefinitionV1 \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1\}

The fully materialized LLM judge behavior stored in a pipeline config.

###### mapping \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_mapping\}

###### max_tokens \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_max_tokens\}

###### model \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_model\}

###### prompt \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_prompt\}

###### random_seed \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_random_seed\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### result_spec \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec\}

##### EvaluationBooleanResultSpec \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationbooleanresultspec\}

###### type \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationbooleanresultspec_type\}

_Default Value:_ `"boolean"`

##### EvaluationCategoricalResultSpec \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationcategoricalresultspec\}

###### labels \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationcategoricalresultspec_labels\}

###### type \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationcategoricalresultspec_type\}

_Default Value:_ `"categorical"`

##### EvaluationNumericResultSpec \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationnumericresultspec\}

###### max \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationnumericresultspec_max\}

###### min \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationnumericresultspec_min\}

###### type \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_result_spec_evaluationnumericresultspec_type\}

_Default Value:_ `"numeric"`

###### temperature \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_temperature\}

###### top_p \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_top_p\}

###### use_cache \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_judgedefinitionv1_use_cache\}

_Default Value:_ `true`

##### ExportDefinitionV1 \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_exportdefinitionv1\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### destination \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_exportdefinitionv1_destination\}

##### OTLPDestination \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_exportdefinitionv1_destination_otlpdestination\}

###### endpoint \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_exportdefinitionv1_destination_otlpdestination_endpoint\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### headers \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_exportdefinitionv1_destination_otlpdestination_headers\}

##### PipelineConfigHeader \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_exportdefinitionv1_destination_otlpdestination_headers_pipelineconfigheader\}

###### value \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_exportdefinitionv1_destination_otlpdestination_headers_pipelineconfigheader_value\}

###### insecure \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_exportdefinitionv1_destination_otlpdestination_insecure\}

_Default Value:_ `false`

###### protocol \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_definition_exportdefinitionv1_destination_otlpdestination_protocol\}

###### deleted_at \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_deleted_at\}

###### enabled \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_enabled\}

###### id \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_id\}

###### name \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_name\}

###### pipeline_kind \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_pipeline_kind\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### sampling \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_sampling\}

##### ProbabilisticSampling \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_sampling_probabilisticsampling\}

###### percentage \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_sampling_probabilisticsampling_percentage\}

###### type \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_sampling_probabilisticsampling_type\}

_Default Value:_ `"probabilistic"`

##### AttributeHashSampling \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_sampling_attributehashsampling\}

###### attribute \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_sampling_attributehashsampling_attribute\}

###### percentage \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_sampling_attributehashsampling_percentage\}

###### type \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_sampling_attributehashsampling_type\}

_Default Value:_ `"attribute_hash"`

###### scope \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_scope\}

###### scorer_slug \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_scorer_slug\}

###### scorer_version \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_scorer_version\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### selectors \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_selectors\}

##### PipelineConfigSelector \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_selectors_pipelineconfigselector\}

###### filter \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_selectors_pipelineconfigselector_filter\}

###### source_kind \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_selectors_pipelineconfigselector_source_kind\}

###### slug \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_slug\}

###### updated_at \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_updated_at\}

###### workspace_id \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_pipeline_configs_pipelineconfig_workspace_id\}

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### selectors \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_selectors\}

##### PipelineConfigSelector \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_selectors_pipelineconfigselector\}

###### filter \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_selectors_pipelineconfigselector_filter\}

###### source_kind \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_selectors_pipelineconfigselector_source_kind\}

###### slug \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_slug\}

###### updated_at \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_updated_at\}

###### workspace_id \{#operation-update_pipeline_v1_observability_pipelines_pipeline_id_put_responses_200_application-json_workspace_id\}

### <b>DELETE</b> /v1/observability/pipelines/\{pipeline\_id\} \{#operation-delete_pipeline_v1_observability_pipelines_pipeline_id_delete\}

_Delete a pipeline_

Delete a pipeline

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  await mistral.beta.observability.evaluations.deletePipeline({
    pipelineId: "eb888b07-60a4-490b-9515-f6b32ee11ccf",
  });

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

    mistral.beta.observability.evaluations.delete_pipeline(pipeline_id="eb888b07-60a4-490b-9515-f6b32ee11ccf")

    # Use the SDK ...

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/pipelines/{pipeline_id} \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-delete_pipeline_v1_observability_pipelines_pipeline_id_delete_parameters\}

###### pipeline_id \{#operation-delete_pipeline_v1_observability_pipelines_pipeline_id_delete_parameters_pipeline_id\}

### <b>GET</b> /v1/observability/projects/\{project\_slug\}/evaluations\_v2 \{#operation-get_project_evaluations_v2_v1_observability_projects_project_slug_evaluations_v2_get\}

_List evaluations for a project_

List evaluations for a project

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.evaluations.list({
    projectSlug: "<value>",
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

    res = mistral.beta.observability.evaluations.list(project_slug="<value>", page_size=50, page=1)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/projects/{project_slug}/evaluations_v2 \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_project_evaluations_v2_v1_observability_projects_project_slug_evaluations_v2_get_parameters\}

###### project_slug \{#operation-get_project_evaluations_v2_v1_observability_projects_project_slug_evaluations_v2_get_parameters_project_slug\}

###### page_size \{#operation-get_project_evaluations_v2_v1_observability_projects_project_slug_evaluations_v2_get_parameters_page_size\}

###### page \{#operation-get_project_evaluations_v2_v1_observability_projects_project_slug_evaluations_v2_get_parameters_page\}

#### Responses Examples \{#operation-get_project_evaluations_v2_v1_observability_projects_project_slug_evaluations_v2_get_responses-examples\}

200

```json
{
  "evaluations": {
    "count": 87
  }
}
```

#### Responses \{#operation-get_project_evaluations_v2_v1_observability_projects_project_slug_evaluations_v2_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### evaluations \{#operation-get_project_evaluations_v2_v1_observability_projects_project_slug_evaluations_v2_get_responses_200_application-json_evaluations\}

##### PaginatedResultEvaluationV2 \{#operation-get_project_evaluations_v2_v1_observability_projects_project_slug_evaluations_v2_get_responses_200_application-json_evaluations_paginatedresultevaluationv2\}

###### count \{#operation-get_project_evaluations_v2_v1_observability_projects_project_slug_evaluations_v2_get_responses_200_application-json_evaluations_paginatedresultevaluationv2_count\}

###### next \{#operation-get_project_evaluations_v2_v1_observability_projects_project_slug_evaluations_v2_get_responses_200_application-json_evaluations_paginatedresultevaluationv2_next\}

###### previous \{#operation-get_project_evaluations_v2_v1_observability_projects_project_slug_evaluations_v2_get_responses_200_application-json_evaluations_paginatedresultevaluationv2_previous\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### results \{#operation-get_project_evaluations_v2_v1_observability_projects_project_slug_evaluations_v2_get_responses_200_application-json_evaluations_paginatedresultevaluationv2_results\}

##### EvaluationV2 \{#operation-get_project_evaluations_v2_v1_observability_projects_project_slug_evaluations_v2_get_responses_200_application-json_evaluations_paginatedresultevaluationv2_results_evaluationv2\}

###### created_at \{#operation-get_project_evaluations_v2_v1_observability_projects_project_slug_evaluations_v2_get_responses_200_application-json_evaluations_paginatedresultevaluationv2_results_evaluationv2_created_at\}

###### creator_id \{#operation-get_project_evaluations_v2_v1_observability_projects_project_slug_evaluations_v2_get_responses_200_application-json_evaluations_paginatedresultevaluationv2_results_evaluationv2_creator_id\}

###### creator_type \{#operation-get_project_evaluations_v2_v1_observability_projects_project_slug_evaluations_v2_get_responses_200_application-json_evaluations_paginatedresultevaluationv2_results_evaluationv2_creator_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### deleted_at \{#operation-get_project_evaluations_v2_v1_observability_projects_project_slug_evaluations_v2_get_responses_200_application-json_evaluations_paginatedresultevaluationv2_results_evaluationv2_deleted_at\}

###### description \{#operation-get_project_evaluations_v2_v1_observability_projects_project_slug_evaluations_v2_get_responses_200_application-json_evaluations_paginatedresultevaluationv2_results_evaluationv2_description\}

###### id \{#operation-get_project_evaluations_v2_v1_observability_projects_project_slug_evaluations_v2_get_responses_200_application-json_evaluations_paginatedresultevaluationv2_results_evaluationv2_id\}

###### is_favorite \{#operation-get_project_evaluations_v2_v1_observability_projects_project_slug_evaluations_v2_get_responses_200_application-json_evaluations_paginatedresultevaluationv2_results_evaluationv2_is_favorite\}

_Default Value:_ `false`

###### metadata_ \{#operation-get_project_evaluations_v2_v1_observability_projects_project_slug_evaluations_v2_get_responses_200_application-json_evaluations_paginatedresultevaluationv2_results_evaluationv2_metadata_\}

###### name \{#operation-get_project_evaluations_v2_v1_observability_projects_project_slug_evaluations_v2_get_responses_200_application-json_evaluations_paginatedresultevaluationv2_results_evaluationv2_name\}

###### project_id \{#operation-get_project_evaluations_v2_v1_observability_projects_project_slug_evaluations_v2_get_responses_200_application-json_evaluations_paginatedresultevaluationv2_results_evaluationv2_project_id\}

###### slug \{#operation-get_project_evaluations_v2_v1_observability_projects_project_slug_evaluations_v2_get_responses_200_application-json_evaluations_paginatedresultevaluationv2_results_evaluationv2_slug\}

###### tags \{#operation-get_project_evaluations_v2_v1_observability_projects_project_slug_evaluations_v2_get_responses_200_application-json_evaluations_paginatedresultevaluationv2_results_evaluationv2_tags\}

###### updated_at \{#operation-get_project_evaluations_v2_v1_observability_projects_project_slug_evaluations_v2_get_responses_200_application-json_evaluations_paginatedresultevaluationv2_results_evaluationv2_updated_at\}

###### workspace_id \{#operation-get_project_evaluations_v2_v1_observability_projects_project_slug_evaluations_v2_get_responses_200_application-json_evaluations_paginatedresultevaluationv2_results_evaluationv2_workspace_id\}

### <b>GET</b> /v1/observability/evaluations\_v2/\{evaluation\_slug\} \{#operation-get_evaluation_v2_v1_observability_evaluations_v2_evaluation_slug_get\}

_Get evaluation by slug_

Get evaluation by slug

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.evaluations.get({
    evaluationSlug: "<value>",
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

    res = mistral.beta.observability.evaluations.get(evaluation_slug="<value>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/evaluations_v2/{evaluation_slug} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_evaluation_v2_v1_observability_evaluations_v2_evaluation_slug_get_parameters\}

###### evaluation_slug \{#operation-get_evaluation_v2_v1_observability_evaluations_v2_evaluation_slug_get_parameters_evaluation_slug\}

#### Responses Examples \{#operation-get_evaluation_v2_v1_observability_evaluations_v2_evaluation_slug_get_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "creator_id": "ipsum eiusmod",
  "deleted_at": null,
  "description": null,
  "id": "consequat do",
  "metadata_": [
    null
  ],
  "name": "reprehenderit ut dolore",
  "project_id": "occaecat dolor sit",
  "slug": "nostrud",
  "tags": [
    "aute aliqua aute commodo"
  ],
  "updated_at": "2025-10-07T20:56:01.974Z",
  "workspace_id": "irure"
}
```

#### Responses \{#operation-get_evaluation_v2_v1_observability_evaluations_v2_evaluation_slug_get_responses\}

200

Successful Response

###### created_at \{#operation-get_evaluation_v2_v1_observability_evaluations_v2_evaluation_slug_get_responses_200_application-json_created_at\}

###### creator_id \{#operation-get_evaluation_v2_v1_observability_evaluations_v2_evaluation_slug_get_responses_200_application-json_creator_id\}

###### creator_type \{#operation-get_evaluation_v2_v1_observability_evaluations_v2_evaluation_slug_get_responses_200_application-json_creator_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### deleted_at \{#operation-get_evaluation_v2_v1_observability_evaluations_v2_evaluation_slug_get_responses_200_application-json_deleted_at\}

###### description \{#operation-get_evaluation_v2_v1_observability_evaluations_v2_evaluation_slug_get_responses_200_application-json_description\}

###### id \{#operation-get_evaluation_v2_v1_observability_evaluations_v2_evaluation_slug_get_responses_200_application-json_id\}

###### is_favorite \{#operation-get_evaluation_v2_v1_observability_evaluations_v2_evaluation_slug_get_responses_200_application-json_is_favorite\}

_Default Value:_ `false`

###### metadata_ \{#operation-get_evaluation_v2_v1_observability_evaluations_v2_evaluation_slug_get_responses_200_application-json_metadata_\}

###### name \{#operation-get_evaluation_v2_v1_observability_evaluations_v2_evaluation_slug_get_responses_200_application-json_name\}

###### project_id \{#operation-get_evaluation_v2_v1_observability_evaluations_v2_evaluation_slug_get_responses_200_application-json_project_id\}

###### slug \{#operation-get_evaluation_v2_v1_observability_evaluations_v2_evaluation_slug_get_responses_200_application-json_slug\}

###### tags \{#operation-get_evaluation_v2_v1_observability_evaluations_v2_evaluation_slug_get_responses_200_application-json_tags\}

###### updated_at \{#operation-get_evaluation_v2_v1_observability_evaluations_v2_evaluation_slug_get_responses_200_application-json_updated_at\}

###### workspace_id \{#operation-get_evaluation_v2_v1_observability_evaluations_v2_evaluation_slug_get_responses_200_application-json_workspace_id\}
