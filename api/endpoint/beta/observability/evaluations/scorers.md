# Beta Observability Evaluations Scorers

Source: /api/endpoint/beta/observability/evaluations/scorers

> (beta) Observability - Evaluations - Scorers API.

## Beta Observability Evaluations Scorers Endpoints

(beta) Observability - Evaluations - Scorers API.

### <b>GET</b> /v1/observability/projects \{#operation-get_projects_v1_observability_projects_get\}

_List projects_

List projects

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.evaluations.projects.list({});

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

    res = mistral.beta.observability.evaluations.projects.list(page_size=50, page=1)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/projects \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_projects_v1_observability_projects_get_parameters\}

###### q \{#operation-get_projects_v1_observability_projects_get_parameters_q\}

Case-insensitive filter on project name/slug.

###### page_size \{#operation-get_projects_v1_observability_projects_get_parameters_page_size\}

###### page \{#operation-get_projects_v1_observability_projects_get_parameters_page\}

#### Responses Examples \{#operation-get_projects_v1_observability_projects_get_responses-examples\}

200

```json
{
  "projects": {
    "count": 87
  }
}
```

#### Responses \{#operation-get_projects_v1_observability_projects_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### projects \{#operation-get_projects_v1_observability_projects_get_responses_200_application-json_projects\}

##### PaginatedResultProject \{#operation-get_projects_v1_observability_projects_get_responses_200_application-json_projects_paginatedresultproject\}

###### count \{#operation-get_projects_v1_observability_projects_get_responses_200_application-json_projects_paginatedresultproject_count\}

###### next \{#operation-get_projects_v1_observability_projects_get_responses_200_application-json_projects_paginatedresultproject_next\}

###### previous \{#operation-get_projects_v1_observability_projects_get_responses_200_application-json_projects_paginatedresultproject_previous\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### results \{#operation-get_projects_v1_observability_projects_get_responses_200_application-json_projects_paginatedresultproject_results\}

##### Project \{#operation-get_projects_v1_observability_projects_get_responses_200_application-json_projects_paginatedresultproject_results_project\}

###### created_at \{#operation-get_projects_v1_observability_projects_get_responses_200_application-json_projects_paginatedresultproject_results_project_created_at\}

###### creator_id \{#operation-get_projects_v1_observability_projects_get_responses_200_application-json_projects_paginatedresultproject_results_project_creator_id\}

###### creator_type \{#operation-get_projects_v1_observability_projects_get_responses_200_application-json_projects_paginatedresultproject_results_project_creator_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### deleted_at \{#operation-get_projects_v1_observability_projects_get_responses_200_application-json_projects_paginatedresultproject_results_project_deleted_at\}

###### description \{#operation-get_projects_v1_observability_projects_get_responses_200_application-json_projects_paginatedresultproject_results_project_description\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### evaluations \{#operation-get_projects_v1_observability_projects_get_responses_200_application-json_projects_paginatedresultproject_results_project_evaluations\}

##### ProjectEvaluationSummary \{#operation-get_projects_v1_observability_projects_get_responses_200_application-json_projects_paginatedresultproject_results_project_evaluations_projectevaluationsummary\}

A lightweight evaluation reference embedded in the projects listing, so the client can render a
project's evaluations without firing one request per project.

###### id \{#operation-get_projects_v1_observability_projects_get_responses_200_application-json_projects_paginatedresultproject_results_project_evaluations_projectevaluationsummary_id\}

###### name \{#operation-get_projects_v1_observability_projects_get_responses_200_application-json_projects_paginatedresultproject_results_project_evaluations_projectevaluationsummary_name\}

###### slug \{#operation-get_projects_v1_observability_projects_get_responses_200_application-json_projects_paginatedresultproject_results_project_evaluations_projectevaluationsummary_slug\}

###### id \{#operation-get_projects_v1_observability_projects_get_responses_200_application-json_projects_paginatedresultproject_results_project_id\}

###### is_favorite \{#operation-get_projects_v1_observability_projects_get_responses_200_application-json_projects_paginatedresultproject_results_project_is_favorite\}

_Default Value:_ `false`

###### name \{#operation-get_projects_v1_observability_projects_get_responses_200_application-json_projects_paginatedresultproject_results_project_name\}

###### slug \{#operation-get_projects_v1_observability_projects_get_responses_200_application-json_projects_paginatedresultproject_results_project_slug\}

###### updated_at \{#operation-get_projects_v1_observability_projects_get_responses_200_application-json_projects_paginatedresultproject_results_project_updated_at\}

###### workspace_id \{#operation-get_projects_v1_observability_projects_get_responses_200_application-json_projects_paginatedresultproject_results_project_workspace_id\}

### <b>GET</b> /v1/observability/projects/\{project\_slug\} \{#operation-get_project_v1_observability_projects_project_slug_get\}

_Get project by slug_

Get project by slug

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.evaluations.projects.get({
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

    res = mistral.beta.observability.evaluations.projects.get(project_slug="<value>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/projects/{project_slug} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_project_v1_observability_projects_project_slug_get_parameters\}

###### project_slug \{#operation-get_project_v1_observability_projects_project_slug_get_parameters_project_slug\}

#### Responses Examples \{#operation-get_project_v1_observability_projects_project_slug_get_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "creator_id": "ipsum eiusmod",
  "deleted_at": null,
  "description": null,
  "id": "consequat do",
  "name": "reprehenderit ut dolore",
  "slug": "occaecat dolor sit",
  "updated_at": "2025-10-07T20:56:01.974Z",
  "workspace_id": "nostrud"
}
```

#### Responses \{#operation-get_project_v1_observability_projects_project_slug_get_responses\}

200

Successful Response

###### created_at \{#operation-get_project_v1_observability_projects_project_slug_get_responses_200_application-json_created_at\}

###### creator_id \{#operation-get_project_v1_observability_projects_project_slug_get_responses_200_application-json_creator_id\}

###### creator_type \{#operation-get_project_v1_observability_projects_project_slug_get_responses_200_application-json_creator_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### deleted_at \{#operation-get_project_v1_observability_projects_project_slug_get_responses_200_application-json_deleted_at\}

###### description \{#operation-get_project_v1_observability_projects_project_slug_get_responses_200_application-json_description\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### evaluations \{#operation-get_project_v1_observability_projects_project_slug_get_responses_200_application-json_evaluations\}

##### ProjectEvaluationSummary \{#operation-get_project_v1_observability_projects_project_slug_get_responses_200_application-json_evaluations_projectevaluationsummary\}

A lightweight evaluation reference embedded in the projects listing, so the client can render a
project's evaluations without firing one request per project.

###### id \{#operation-get_project_v1_observability_projects_project_slug_get_responses_200_application-json_evaluations_projectevaluationsummary_id\}

###### name \{#operation-get_project_v1_observability_projects_project_slug_get_responses_200_application-json_evaluations_projectevaluationsummary_name\}

###### slug \{#operation-get_project_v1_observability_projects_project_slug_get_responses_200_application-json_evaluations_projectevaluationsummary_slug\}

###### id \{#operation-get_project_v1_observability_projects_project_slug_get_responses_200_application-json_id\}

###### is_favorite \{#operation-get_project_v1_observability_projects_project_slug_get_responses_200_application-json_is_favorite\}

_Default Value:_ `false`

###### name \{#operation-get_project_v1_observability_projects_project_slug_get_responses_200_application-json_name\}

###### slug \{#operation-get_project_v1_observability_projects_project_slug_get_responses_200_application-json_slug\}

###### updated_at \{#operation-get_project_v1_observability_projects_project_slug_get_responses_200_application-json_updated_at\}

###### workspace_id \{#operation-get_project_v1_observability_projects_project_slug_get_responses_200_application-json_workspace_id\}

### <b>POST</b> /v1/observability/evaluations\_v2/\{evaluation\_slug\}/runs/search \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post\}

_Search evaluation runs with filters_

Search evaluation runs with filters

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.evaluations.runs.search({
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

    res = mistral.beta.observability.evaluations.runs.search(evaluation_slug="<value>", page_size=50, page=1)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/evaluations_v2/{evaluation_slug}/runs/search \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d 'null'
```

#### Parameters \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_parameters\}

###### evaluation_slug \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_parameters_evaluation_slug\}

###### page_size \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_parameters_page_size\}

###### page \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_parameters_page\}

#### Request Example \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request-examples\}

```json
null
```

#### Request Body \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request\}

<FrontMatterDisplayType
/>

##### EvaluationRunFilterInput \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput\}

###### creator_ids \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_creator_ids\}

###### evaluation_ids \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_evaluation_ids\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal_filters \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_goal_filters\}

##### GoalStatusFilterGroup \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_goal_filters_goalstatusfiltergroup\}

###### combinator \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_goal_filters_goalstatusfiltergroup_combinator\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filters \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_goal_filters_goalstatusfiltergroup_filters\}

##### GoalStatusFilter \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_goal_filters_goalstatusfiltergroup_filters_goalstatusfilter\}

###### evaluator_name \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_goal_filters_goalstatusfiltergroup_filters_goalstatusfilter_evaluator_name\}

###### values \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_goal_filters_goalstatusfiltergroup_filters_goalstatusfilter_values\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### metadata \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_metadata\}

##### MetadataFilterGroup \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_metadata_metadatafiltergroup\}

###### combinator \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_metadata_metadatafiltergroup_combinator\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filters \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_metadata_metadatafiltergroup_filters\}

##### MetadataFilter \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_metadata_metadatafiltergroup_filters_metadatafilter\}

###### key \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_metadata_metadatafiltergroup_filters_metadatafilter_key\}

###### operator \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_metadata_metadatafiltergroup_filters_metadatafilter_operator\}

###### value \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_metadata_metadatafiltergroup_filters_metadatafilter_value\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### ownership \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_ownership\}

OR-able group isolating the "runs I care about" default (created by me OR in my starred projects).

Kept separate from the plain generic filters so it can OR internally while still AND-ing with
everything else. The UI drives it via two sugar chips: "Created by me" writes `creator_ids`, and
"Starred projects" sets `starred_by_me`. Dropping a chip clears its term and the OR collapses to the
remaining one; dropping both leaves the group empty (no ownership scoping).

`starred_by_me` is resolved server-side against the caller's favorites, so the client never has to
page through projects to collect starred ids — and a caller with zero starred projects correctly
matches no runs (rather than falling through to the whole workspace). `project_ids` remains for
explicit, caller-supplied project scoping.

##### RunOwnershipFilter \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_ownership_runownershipfilter\}

OR-able group isolating the "runs I care about" default (created by me OR in my starred projects).

Kept separate from the plain generic filters so it can OR internally while still AND-ing with
everything else. The UI drives it via two sugar chips: "Created by me" writes `creator_ids`, and
"Starred projects" sets `starred_by_me`. Dropping a chip clears its term and the OR collapses to the
remaining one; dropping both leaves the group empty (no ownership scoping).

`starred_by_me` is resolved server-side against the caller's favorites, so the client never has to
page through projects to collect starred ids — and a caller with zero starred projects correctly
matches no runs (rather than falling through to the whole workspace). `project_ids` remains for
explicit, caller-supplied project scoping.

###### combinator \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_ownership_runownershipfilter_combinator\}

###### creator_ids \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_ownership_runownershipfilter_creator_ids\}

###### project_ids \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_ownership_runownershipfilter_project_ids\}

###### starred_by_me \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_ownership_runownershipfilter_starred_by_me\}

_Default Value:_ `false`

###### project_ids \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_project_ids\}

###### run_ids \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_run_ids\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### score_filters \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_score_filters\}

##### ScoreFilterGroup \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_score_filters_scorefiltergroup\}

###### combinator \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_score_filters_scorefiltergroup_combinator\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filters \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_score_filters_scorefiltergroup_filters\}

##### ScoreFilter \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_score_filters_scorefiltergroup_filters_scorefilter\}

###### evaluator_name \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_score_filters_scorefiltergroup_filters_scorefilter_evaluator_name\}

###### metric \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_score_filters_scorefiltergroup_filters_scorefilter_metric\}

###### operator \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_score_filters_scorefiltergroup_filters_scorefilter_operator\}

###### value \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_score_filters_scorefiltergroup_filters_scorefilter_value\}

###### statuses \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_statuses\}

Keep runs whose lifecycle status is one of these values.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### system \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_system\}

##### SystemFilter \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_system_systemfilter\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### name \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_system_systemfilter_name\}

##### SystemNameFilterGroup \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_system_systemfilter_name_systemnamefiltergroup\}

###### combinator \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_system_systemfilter_name_systemnamefiltergroup_combinator\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filters \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_system_systemfilter_name_systemnamefiltergroup_filters\}

##### SystemNameFilter \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_system_systemfilter_name_systemnamefiltergroup_filters_systemnamefilter\}

###### operator \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_system_systemfilter_name_systemnamefiltergroup_filters_systemnamefilter_operator\}

###### value \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_system_systemfilter_name_systemnamefiltergroup_filters_systemnamefilter_value\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### params \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_system_systemfilter_params\}

##### SystemParamFilterGroup \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_system_systemfilter_params_systemparamfiltergroup\}

###### combinator \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_system_systemfilter_params_systemparamfiltergroup_combinator\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filters \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_system_systemfilter_params_systemparamfiltergroup_filters\}

##### SystemParamFilter \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_system_systemfilter_params_systemparamfiltergroup_filters_systemparamfilter\}

###### key \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_system_systemfilter_params_systemparamfiltergroup_filters_systemparamfilter_key\}

###### operator \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_system_systemfilter_params_systemparamfiltergroup_filters_systemparamfilter_operator\}

###### value \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_system_systemfilter_params_systemparamfiltergroup_filters_systemparamfilter_value\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tags \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_tags\}

##### TagFilter \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_tags_tagfilter\}

###### combinator \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_tags_tagfilter_combinator\}

###### values \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_tags_tagfilter_values\}

###### updated_since \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_request_evaluationrunfilterinput_updated_since\}

Keep runs updated at or after this time (inclusive). A run's `updated_at` moves on a status change, a record upload, an edit or a rescore, not on heartbeats, so combined with `statuses=['completed', 'failed']` it finds the runs that ended since then. A time without a timezone is read as UTC.

#### Responses Examples \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses-examples\}

200

```json
{
  "runs": {
    "count": 87
  }
}
```

#### Responses \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### runs \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs\}

##### PaginatedResultEvaluationRunV2Response \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response\}

###### count \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_count\}

###### next \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_next\}

###### previous \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_previous\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### results \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results\}

##### EvaluationRunV2Response \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response\}

###### created_at \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_created_at\}

###### creator_id \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_creator_id\}

###### creator_type \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_creator_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### dataset_id \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_dataset_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### dataset_query \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_dataset_query\}

The part of its dataset a run evaluated: a `split`, a range (`offset`, `limit`), both (a range
within the split), or a list of `record_ids`.

Null on a run that covers the whole dataset, or that has no dataset.

##### DatasetQuery \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_dataset_query_datasetquery\}

The part of its dataset a run evaluated: a `split`, a range (`offset`, `limit`), both (a range
within the split), or a list of `record_ids`.

Null on a run that covers the whole dataset, or that has no dataset.

###### dataset_record_count \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_dataset_query_datasetquery_dataset_record_count\}

Range or split selection: records in the dataset when the run started. Set by the server.

###### limit \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_dataset_query_datasetquery_limit\}

Range selection: most records selected from `offset`. Null means up to the end of the dataset.

###### offset \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_dataset_query_datasetquery_offset\}

Range selection: index of the first record, in the order the dataset lists its records (within the split when there is one).

###### record_ids \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_dataset_query_datasetquery_record_ids\}

Record selection: the dataset records the run evaluated, in the order it evaluated them.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### split \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_dataset_query_datasetquery_split\}

The split a run evaluated: the records whose label at `path` equals `key`.

##### DatasetQuerySplit \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_dataset_query_datasetquery_split_datasetquerysplit\}

The split a run evaluated: the records whose label at `path` equals `key`.

###### key \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_dataset_query_datasetquery_split_datasetquerysplit_key\}

The split the selected records carry as their label, e.g. `test`.

###### path \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_dataset_query_datasetquery_split_datasetquerysplit_path\}

Where the label is read in each record: `payload` or `properties`, then the nested keys.

_Default Value:_ `"properties.split"`

###### record_count \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_dataset_query_datasetquery_split_datasetquerysplit_record_count\}

Records in the split when the run started. Set by the server.

###### deleted_at \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_deleted_at\}

###### description \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_description\}

###### evaluation_id \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluation_id\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### evaluators \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators\}

##### EvaluatorV2 \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### aggregate_goal \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_aggregate_goal\}

##### GoalSpec \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_aggregate_goal_goalspec\}

###### max \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_aggregate_goal_goalspec_max\}

###### metric \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_aggregate_goal_goalspec_metric\}

###### min \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_aggregate_goal_goalspec_min\}

###### min_coverage \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_aggregate_goal_goalspec_min_coverage\}

###### operator \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_aggregate_goal_goalspec_operator\}

###### value \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_aggregate_goal_goalspec_value\}

###### values \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_aggregate_goal_goalspec_values\}

###### created_at \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_created_at\}

###### deleted_at \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_deleted_at\}

###### description \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_description\}

###### direction \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_direction\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### display \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_display\}

##### DisplaySpec \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_display_displayspec\}

How the UI renders an evaluator's numeric values (scores, score-scale statistics, goal thresholds).

Display only: stored values and computed statistics never change. ``percent`` reads the value as a
fraction (0.63 renders as 63%), ``integer`` rounds it, ``number`` renders ``decimals`` decimals.
``unit`` is a free suffix ("s", "ms", "chars"), not allowed with ``percent`` (its ``%`` is the unit).
All fields unset = the default rendering.

``metric`` (run evaluators only) names the run evaluator metric this format applies to. Without it, the
spec formats the main value and is the default format of every metric.

###### decimals \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_display_displayspec_decimals\}

###### format \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_display_displayspec_format\}

How an evaluator's numeric values render: ``percent``, ``integer`` or ``number``.

###### metric \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_display_displayspec_metric\}

###### unit \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_display_displayspec_unit\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_goal\}

##### GoalSpec \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_goal_goalspec\}

###### max \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_goal_goalspec_max\}

###### metric \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_goal_goalspec_metric\}

###### min \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_goal_goalspec_min\}

###### min_coverage \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_goal_goalspec_min_coverage\}

###### operator \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_goal_goalspec_operator\}

###### value \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_goal_goalspec_value\}

###### values \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_goal_goalspec_values\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goals \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_goals\}

##### GoalSpec \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_goals_goalspec\}

###### max \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_goals_goalspec_max\}

###### metric \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_goals_goalspec_metric\}

###### min \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_goals_goalspec_min\}

###### min_coverage \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_goals_goalspec_min_coverage\}

###### operator \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_goals_goalspec_operator\}

###### value \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_goals_goalspec_value\}

###### values \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_goals_goalspec_values\}

###### id \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_id\}

###### max_value \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_max_value\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### metric_directions \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_metric_directions\}

##### MetricDirectionSpec \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_metric_directions_metricdirectionspec\}

Which way a run evaluator metric improves. The main value's direction stays the evaluator's ``direction``.

###### direction \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_metric_directions_metricdirectionspec_direction\}

###### metric \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_metric_directions_metricdirectionspec_metric\}

###### min_value \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_min_value\}

###### name \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_name\}

###### num_scores \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_num_scores\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### statistics \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics\}

##### SimpleNumericStatisticSpec \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_simplenumericstatisticspec\}

A scalar numeric reduction (``avg``/``sum``/``min``/``max``/``std``/``count``).

``weight_key`` (``avg`` only) turns the mean into a weighted mean, ``sum(w * x) / sum(w)``, where
each score's weight ``w`` is read from its ``metadata`` under that key. Scores whose weight is
missing, non-numeric or negative are left out of that statistic.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal\}

##### GoalSpec \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec\}

###### max \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_max\}

###### metric \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_metric\}

###### min \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_min\}

###### min_coverage \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_min_coverage\}

###### operator \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_operator\}

###### value \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_value\}

###### values \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_values\}

###### kind \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_kind\}

###### weight_key \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_weight_key\}

##### PercentileStatisticSpec \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_percentilestatisticspec\}

The ``p``-th percentile (``0 &lt;= p &lt;= 100``), computed with the type-7 algorithm.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal\}

##### GoalSpec \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec\}

###### max \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_max\}

###### metric \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_metric\}

###### min \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_min\}

###### min_coverage \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_min_coverage\}

###### operator \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_operator\}

###### value \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_value\}

###### values \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_values\}

###### kind \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_percentilestatisticspec_kind\}

_Default Value:_ `"percentile"`

###### percentile \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_percentilestatisticspec_percentile\}

##### ClassificationStatisticSpec \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_classificationstatisticspec\}

A classification metric (``precision``/``recall``/``f1``) over ``(expected, predicted)`` pairs.

The predicted label is the score ``value``; the expected label is read from the score ``metadata``
under ``expected_key`` (default ``"expected"``). Provide **exactly one** of ``positive_label`` (a
binary metric scored against that one class) or ``average`` (a multi-class averaging scheme).

``labels`` pins the class universe so filtered views keep a stable, comparable denominator.

###### average \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_classificationstatisticspec_average\}

###### expected_key \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_classificationstatisticspec_expected_key\}

_Default Value:_ `"expected"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal\}

##### GoalSpec \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec\}

###### max \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_max\}

###### metric \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_metric\}

###### min \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_min\}

###### min_coverage \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_min_coverage\}

###### operator \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_operator\}

###### value \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_value\}

###### values \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_values\}

###### kind \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_classificationstatisticspec_kind\}

###### labels \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_classificationstatisticspec_labels\}

###### positive_label \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_classificationstatisticspec_positive_label\}

##### PassStatisticSpec \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_passstatisticspec\}

A pass statistic over the generations of each output record (``pass_at`` = pass@k,
``pass_k`` = pass^k).

A pass statistic counts GENERATIONS, not scores (the recompute path carries each score's
``output_record_id`` and its generation id). A generation scored several times
(``num_scores > 1``) takes the mean of its successful numeric scores and passes when that mean is
``>= threshold``. With ``n`` generations that have a successful score and ``c`` passing ones on
one record, ``pass_at`` contributes ``1 - C(n-c, k)/C(n, k)`` and ``pass_k`` contributes
``C(c, k)/C(n, k)`` (the unbiased Codex / tau-bench estimators; with ``n = k`` they reduce to
"any passed" / "all passed"). Records with ``n &lt; k`` are excluded, so a record with an errored
generation (no successful score) drops out when ``k = num_generations``. The value is the mean
over the included records, with ``sample_count`` = their number (``None`` when none).

``k`` must be an explicit integer >= 1: the SDKs resolve ``k=None`` (the run's
``num_generations``) before the declaration reaches the backend.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_passstatisticspec_goal\}

##### GoalSpec \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec\}

###### max \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_max\}

###### metric \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_metric\}

###### min \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_min\}

###### min_coverage \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_min_coverage\}

###### operator \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_operator\}

###### value \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_value\}

###### values \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_values\}

###### k \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_passstatisticspec_k\}

###### kind \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_passstatisticspec_kind\}

###### threshold \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_statistics_passstatisticspec_threshold\}

###### tags \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_tags\}

###### updated_at \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_updated_at\}

###### weight \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_evaluators_evaluatorv2_weight\}

_Default Value:_ `1`

###### failed_record_count \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_failed_record_count\}

Records whose task or at least one score failed, out of `record_count`. Failed tasks and scores are left out of `statistics`, `goal_results` and `passed`. Null for runs created before this counter existed.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### goal_results \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_goal_results\}

##### GoalResult \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_goal_results_goalresult\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### missing \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_goal_results_goalresult_missing\}

##### MissingGoalItem \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_goal_results_goalresult_missing_missinggoalitem\}

A goal that fails with no number to show: a run evaluator goal on a metric the scorer did not return,
or a goal whose statistic has no value and whose coverage is below its ``min_coverage``.

Kept out of ``results`` so ``GoalResultItem.actual`` stays a number for clients that require one.

###### message \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_goal_results_goalresult_missing_missinggoalitem_message\}

###### metric \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_goal_results_goalresult_missing_missinggoalitem_metric\}

###### operator \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_goal_results_goalresult_missing_missinggoalitem_operator\}

###### target \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_goal_results_goalresult_missing_missinggoalitem_target\}

###### target_max \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_goal_results_goalresult_missing_missinggoalitem_target_max\}

###### target_min \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_goal_results_goalresult_missing_missinggoalitem_target_min\}

###### passed \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_goal_results_goalresult_passed\}

###### id \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_id\}

###### metadata_ \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_metadata_\}

###### name \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_name\}

###### num_generations \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_num_generations\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### optimization \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_optimization\}

Typed run→optimization back-ref, derived at read from the optimization_run link.

Not stored on the run (single source of truth = optimization_run); lets a run row show
its optimization (id + name) without an extra request per run.

##### RunOptimizationRef \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_optimization_runoptimizationref\}

Typed run→optimization back-ref, derived at read from the optimization_run link.

Not stored on the run (single source of truth = optimization_run); lets a run row show
its optimization (id + name) without an extra request per run.

###### name \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_optimization_runoptimizationref_name\}

###### optimization_id \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_optimization_runoptimizationref_optimization_id\}

###### passed \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_passed\}

###### record_count \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_record_count\}

Records whose results were uploaded so far, failed or not. Null for runs created before this counter existed.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### run_evaluators \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators\}

##### EvaluatorV2 \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### aggregate_goal \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_aggregate_goal\}

##### GoalSpec \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_aggregate_goal_goalspec\}

###### max \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_aggregate_goal_goalspec_max\}

###### metric \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_aggregate_goal_goalspec_metric\}

###### min \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_aggregate_goal_goalspec_min\}

###### min_coverage \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_aggregate_goal_goalspec_min_coverage\}

###### operator \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_aggregate_goal_goalspec_operator\}

###### value \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_aggregate_goal_goalspec_value\}

###### values \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_aggregate_goal_goalspec_values\}

###### created_at \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_created_at\}

###### deleted_at \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_deleted_at\}

###### description \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_description\}

###### direction \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_direction\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### display \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_display\}

##### DisplaySpec \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_display_displayspec\}

How the UI renders an evaluator's numeric values (scores, score-scale statistics, goal thresholds).

Display only: stored values and computed statistics never change. ``percent`` reads the value as a
fraction (0.63 renders as 63%), ``integer`` rounds it, ``number`` renders ``decimals`` decimals.
``unit`` is a free suffix ("s", "ms", "chars"), not allowed with ``percent`` (its ``%`` is the unit).
All fields unset = the default rendering.

``metric`` (run evaluators only) names the run evaluator metric this format applies to. Without it, the
spec formats the main value and is the default format of every metric.

###### decimals \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_display_displayspec_decimals\}

###### format \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_display_displayspec_format\}

How an evaluator's numeric values render: ``percent``, ``integer`` or ``number``.

###### metric \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_display_displayspec_metric\}

###### unit \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_display_displayspec_unit\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_goal\}

##### GoalSpec \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_goal_goalspec\}

###### max \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_goal_goalspec_max\}

###### metric \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_goal_goalspec_metric\}

###### min \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_goal_goalspec_min\}

###### min_coverage \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_goal_goalspec_min_coverage\}

###### operator \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_goal_goalspec_operator\}

###### value \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_goal_goalspec_value\}

###### values \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_goal_goalspec_values\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### goals \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_goals\}

##### GoalSpec \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_goals_goalspec\}

###### max \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_goals_goalspec_max\}

###### metric \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_goals_goalspec_metric\}

###### min \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_goals_goalspec_min\}

###### min_coverage \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_goals_goalspec_min_coverage\}

###### operator \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_goals_goalspec_operator\}

###### value \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_goals_goalspec_value\}

###### values \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_goals_goalspec_values\}

###### id \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_id\}

###### max_value \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_max_value\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### metric_directions \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_metric_directions\}

##### MetricDirectionSpec \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_metric_directions_metricdirectionspec\}

Which way a run evaluator metric improves. The main value's direction stays the evaluator's ``direction``.

###### direction \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_metric_directions_metricdirectionspec_direction\}

###### metric \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_metric_directions_metricdirectionspec_metric\}

###### min_value \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_min_value\}

###### name \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_name\}

###### num_scores \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_num_scores\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### statistics \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics\}

##### SimpleNumericStatisticSpec \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec\}

A scalar numeric reduction (``avg``/``sum``/``min``/``max``/``std``/``count``).

``weight_key`` (``avg`` only) turns the mean into a weighted mean, ``sum(w * x) / sum(w)``, where
each score's weight ``w`` is read from its ``metadata`` under that key. Scores whose weight is
missing, non-numeric or negative are left out of that statistic.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal\}

##### GoalSpec \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec\}

###### max \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_max\}

###### metric \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_metric\}

###### min \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_min\}

###### min_coverage \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_min_coverage\}

###### operator \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_operator\}

###### value \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_value\}

###### values \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_values\}

###### kind \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_kind\}

###### weight_key \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_weight_key\}

##### PercentileStatisticSpec \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_percentilestatisticspec\}

The ``p``-th percentile (``0 &lt;= p &lt;= 100``), computed with the type-7 algorithm.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal\}

##### GoalSpec \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec\}

###### max \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_max\}

###### metric \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_metric\}

###### min \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_min\}

###### min_coverage \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_min_coverage\}

###### operator \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_operator\}

###### value \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_value\}

###### values \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_values\}

###### kind \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_kind\}

_Default Value:_ `"percentile"`

###### percentile \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_percentile\}

##### ClassificationStatisticSpec \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_classificationstatisticspec\}

A classification metric (``precision``/``recall``/``f1``) over ``(expected, predicted)`` pairs.

The predicted label is the score ``value``; the expected label is read from the score ``metadata``
under ``expected_key`` (default ``"expected"``). Provide **exactly one** of ``positive_label`` (a
binary metric scored against that one class) or ``average`` (a multi-class averaging scheme).

``labels`` pins the class universe so filtered views keep a stable, comparable denominator.

###### average \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_average\}

###### expected_key \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_expected_key\}

_Default Value:_ `"expected"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal\}

##### GoalSpec \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec\}

###### max \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_max\}

###### metric \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_metric\}

###### min \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_min\}

###### min_coverage \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_min_coverage\}

###### operator \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_operator\}

###### value \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_value\}

###### values \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_values\}

###### kind \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_kind\}

###### labels \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_labels\}

###### positive_label \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_positive_label\}

##### PassStatisticSpec \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_passstatisticspec\}

A pass statistic over the generations of each output record (``pass_at`` = pass@k,
``pass_k`` = pass^k).

A pass statistic counts GENERATIONS, not scores (the recompute path carries each score's
``output_record_id`` and its generation id). A generation scored several times
(``num_scores > 1``) takes the mean of its successful numeric scores and passes when that mean is
``>= threshold``. With ``n`` generations that have a successful score and ``c`` passing ones on
one record, ``pass_at`` contributes ``1 - C(n-c, k)/C(n, k)`` and ``pass_k`` contributes
``C(c, k)/C(n, k)`` (the unbiased Codex / tau-bench estimators; with ``n = k`` they reduce to
"any passed" / "all passed"). Records with ``n &lt; k`` are excluded, so a record with an errored
generation (no successful score) drops out when ``k = num_generations``. The value is the mean
over the included records, with ``sample_count`` = their number (``None`` when none).

``k`` must be an explicit integer >= 1: the SDKs resolve ``k=None`` (the run's
``num_generations``) before the declaration reaches the backend.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal\}

##### GoalSpec \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec\}

###### max \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_max\}

###### metric \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_metric\}

###### min \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_min\}

###### min_coverage \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_min_coverage\}

###### operator \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_operator\}

###### value \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_value\}

###### values \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_values\}

###### k \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_passstatisticspec_k\}

###### kind \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_passstatisticspec_kind\}

###### threshold \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_passstatisticspec_threshold\}

###### tags \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_tags\}

###### updated_at \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_updated_at\}

###### weight \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_evaluators_evaluatorv2_weight\}

_Default Value:_ `1`

###### run_info \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_info\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### run_scores \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_scores\}

##### EvaluationRunRunScoreV2 \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_scores_evaluationrunrunscorev2\}

A run evaluator's score: a per-record score plus its metrics.

###### created_at \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_scores_evaluationrunrunscorev2_created_at\}

###### deleted_at \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_scores_evaluationrunrunscorev2_deleted_at\}

###### error \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_scores_evaluationrunrunscorev2_error\}

###### id \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_scores_evaluationrunrunscorev2_id\}

###### metadata_ \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_scores_evaluationrunrunscorev2_metadata_\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### metrics \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_scores_evaluationrunrunscorev2_metrics\}

##### ScoreMetric \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_scores_evaluationrunrunscorev2_metrics_scoremetric\}

One named number of a run evaluator score. Stored and sent as an ordered list (JSONB keeps no key order).

###### name \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_scores_evaluationrunrunscorev2_metrics_scoremetric_name\}

###### value \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_scores_evaluationrunrunscorev2_metrics_scoremetric_value\}

###### rationale \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_scores_evaluationrunrunscorev2_rationale\}

###### status \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_scores_evaluationrunrunscorev2_status\}

###### updated_at \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_scores_evaluationrunrunscorev2_updated_at\}

###### value \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_run_scores_evaluationrunrunscorev2_value\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### statistics \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics\}

##### NumericStatistics \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_numericstatistics\}

###### avg \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_numericstatistics_avg\}

###### count \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_numericstatistics_count\}

_Default Value:_ `0`

###### expected_count \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_numericstatistics_expected_count\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### histogram \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_numericstatistics_histogram\}

##### HistogramBin \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_numericstatistics_histogram_histogrambin\}

One bin of a numeric evaluator's score histogram: the scores from ``start`` up to ``end``.

A bin includes ``start`` and excludes ``end``, except the last bin, which includes ``end``. The
first and last bins also count the scores below and above the range.

###### count \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_numericstatistics_histogram_histogrambin_count\}

###### end \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_numericstatistics_histogram_histogrambin_end\}

###### start \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_numericstatistics_histogram_histogrambin_start\}

###### max \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_numericstatistics_max\}

###### min \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_numericstatistics_min\}

###### sample_count \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_numericstatistics_sample_count\}

_Default Value:_ `0`

###### scorer_error_count \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_numericstatistics_scorer_error_count\}

###### std \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_numericstatistics_std\}

###### std_error \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_numericstatistics_std_error\}

###### task_error_count \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_numericstatistics_task_error_count\}

###### type \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_numericstatistics_type\}

_Default Value:_ `"numeric"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### values \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_numericstatistics_values\}

##### ScalarStatisticValue \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_numericstatistics_values_scalarstatisticvalue\}

A single scalar computed run-level statistic: its canonical id and numeric value.

``value`` is ``None`` when the statistic is not evaluable (e.g. a ``sum`` or percentile over an
empty numeric sample). A declared ``count`` is always evaluable and is ``0`` on an empty sample.

The ``type`` discriminator lets future result shapes (e.g. a categorical ``categories`` or a
``distribution``) join a union without overloading this model; consumers dispatch on ``type``.

###### id \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_numericstatistics_values_scalarstatisticvalue_id\}

###### sample_count \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_numericstatistics_values_scalarstatisticvalue_sample_count\}

###### type \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_numericstatistics_values_scalarstatisticvalue_type\}

_Default Value:_ `"scalar"`

###### value \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_numericstatistics_values_scalarstatisticvalue_value\}

##### CategoricalStatistics \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_categoricalstatistics\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### confusion_matrix \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_categoricalstatistics_confusion_matrix\}

A confusion matrix over ``(expected, predicted)`` label pairs.

``matrix[i][j]`` is the number of samples whose expected label is ``labels[i]`` and predicted
label is ``labels[j]``. It is the complete, aggregatable representation: precision/recall/f1 for
any class derive from it, and matrices from several runs merge by element-wise sum.

##### ConfusionMatrix \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_categoricalstatistics_confusion_matrix_confusionmatrix\}

A confusion matrix over ``(expected, predicted)`` label pairs.

``matrix[i][j]`` is the number of samples whose expected label is ``labels[i]`` and predicted
label is ``labels[j]``. It is the complete, aggregatable representation: precision/recall/f1 for
any class derive from it, and matrices from several runs merge by element-wise sum.

###### labels \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_categoricalstatistics_confusion_matrix_confusionmatrix_labels\}

###### matrix \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_categoricalstatistics_confusion_matrix_confusionmatrix_matrix\}

###### count \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_categoricalstatistics_count\}

###### excluded_count \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_categoricalstatistics_excluded_count\}

_Default Value:_ `0`

###### expected_count \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_categoricalstatistics_expected_count\}

###### frequencies \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_categoricalstatistics_frequencies\}

###### mode \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_categoricalstatistics_mode\}

###### scorer_error_count \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_categoricalstatistics_scorer_error_count\}

###### task_error_count \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_categoricalstatistics_task_error_count\}

###### type \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_categoricalstatistics_type\}

_Default Value:_ `"categorical"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### values \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_categoricalstatistics_values\}

##### ScalarStatisticValue \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_categoricalstatistics_values_scalarstatisticvalue\}

A single scalar computed run-level statistic: its canonical id and numeric value.

``value`` is ``None`` when the statistic is not evaluable (e.g. a ``sum`` or percentile over an
empty numeric sample). A declared ``count`` is always evaluable and is ``0`` on an empty sample.

The ``type`` discriminator lets future result shapes (e.g. a categorical ``categories`` or a
``distribution``) join a union without overloading this model; consumers dispatch on ``type``.

###### id \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_categoricalstatistics_values_scalarstatisticvalue_id\}

###### sample_count \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_categoricalstatistics_values_scalarstatisticvalue_sample_count\}

###### type \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_categoricalstatistics_values_scalarstatisticvalue_type\}

_Default Value:_ `"scalar"`

###### value \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_categoricalstatistics_values_scalarstatisticvalue_value\}

##### UnsupportedStatistics \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_unsupportedstatistics\}

###### count \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_unsupportedstatistics_count\}

###### expected_count \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_unsupportedstatistics_expected_count\}

###### scorer_error_count \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_unsupportedstatistics_scorer_error_count\}

###### task_error_count \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_unsupportedstatistics_task_error_count\}

###### type \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_statistics_unsupportedstatistics_type\}

_Default Value:_ `"unsupported"`

###### status \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_status\}

_Default Value:_ `"completed"`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### system \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_system\}

##### SystemV2 \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_system_systemv2\}

###### created_at \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_system_systemv2_created_at\}

###### deleted_at \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_system_systemv2_deleted_at\}

###### id \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_system_systemv2_id\}

###### kind \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_system_systemv2_kind\}

_Default Value:_ `"custom"`

###### name \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_system_systemv2_name\}

###### params \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_system_systemv2_params\}

###### spec \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_system_systemv2_spec\}

###### updated_at \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_system_systemv2_updated_at\}

###### tags \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_tags\}

###### updated_at \{#operation-search_evaluation_runs_v2_v1_observability_evaluations_v2_evaluation_slug_runs_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2response_results_evaluationrunv2response_updated_at\}

### <b>POST</b> /v1/observability/evaluation-runs\_v2/search \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post\}

_Search evaluation runs across all evaluations_

Search evaluation runs across all evaluations

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.evaluations.runs.searchAll({});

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

    res = mistral.beta.observability.evaluations.runs.search_all(page_size=50, page=1)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/evaluation-runs_v2/search \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d 'null'
```

#### Parameters \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_parameters\}

###### page_size \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_parameters_page_size\}

###### page \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_parameters_page\}

#### Request Example \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request-examples\}

```json
null
```

#### Request Body \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request\}

<FrontMatterDisplayType
/>

##### EvaluationRunFilterInput \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput\}

###### creator_ids \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_creator_ids\}

###### evaluation_ids \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_evaluation_ids\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal_filters \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_goal_filters\}

##### GoalStatusFilterGroup \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_goal_filters_goalstatusfiltergroup\}

###### combinator \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_goal_filters_goalstatusfiltergroup_combinator\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filters \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_goal_filters_goalstatusfiltergroup_filters\}

##### GoalStatusFilter \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_goal_filters_goalstatusfiltergroup_filters_goalstatusfilter\}

###### evaluator_name \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_goal_filters_goalstatusfiltergroup_filters_goalstatusfilter_evaluator_name\}

###### values \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_goal_filters_goalstatusfiltergroup_filters_goalstatusfilter_values\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### metadata \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_metadata\}

##### MetadataFilterGroup \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_metadata_metadatafiltergroup\}

###### combinator \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_metadata_metadatafiltergroup_combinator\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filters \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_metadata_metadatafiltergroup_filters\}

##### MetadataFilter \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_metadata_metadatafiltergroup_filters_metadatafilter\}

###### key \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_metadata_metadatafiltergroup_filters_metadatafilter_key\}

###### operator \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_metadata_metadatafiltergroup_filters_metadatafilter_operator\}

###### value \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_metadata_metadatafiltergroup_filters_metadatafilter_value\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### ownership \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_ownership\}

OR-able group isolating the "runs I care about" default (created by me OR in my starred projects).

Kept separate from the plain generic filters so it can OR internally while still AND-ing with
everything else. The UI drives it via two sugar chips: "Created by me" writes `creator_ids`, and
"Starred projects" sets `starred_by_me`. Dropping a chip clears its term and the OR collapses to the
remaining one; dropping both leaves the group empty (no ownership scoping).

`starred_by_me` is resolved server-side against the caller's favorites, so the client never has to
page through projects to collect starred ids — and a caller with zero starred projects correctly
matches no runs (rather than falling through to the whole workspace). `project_ids` remains for
explicit, caller-supplied project scoping.

##### RunOwnershipFilter \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_ownership_runownershipfilter\}

OR-able group isolating the "runs I care about" default (created by me OR in my starred projects).

Kept separate from the plain generic filters so it can OR internally while still AND-ing with
everything else. The UI drives it via two sugar chips: "Created by me" writes `creator_ids`, and
"Starred projects" sets `starred_by_me`. Dropping a chip clears its term and the OR collapses to the
remaining one; dropping both leaves the group empty (no ownership scoping).

`starred_by_me` is resolved server-side against the caller's favorites, so the client never has to
page through projects to collect starred ids — and a caller with zero starred projects correctly
matches no runs (rather than falling through to the whole workspace). `project_ids` remains for
explicit, caller-supplied project scoping.

###### combinator \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_ownership_runownershipfilter_combinator\}

###### creator_ids \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_ownership_runownershipfilter_creator_ids\}

###### project_ids \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_ownership_runownershipfilter_project_ids\}

###### starred_by_me \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_ownership_runownershipfilter_starred_by_me\}

_Default Value:_ `false`

###### project_ids \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_project_ids\}

###### run_ids \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_run_ids\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### score_filters \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_score_filters\}

##### ScoreFilterGroup \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_score_filters_scorefiltergroup\}

###### combinator \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_score_filters_scorefiltergroup_combinator\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filters \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_score_filters_scorefiltergroup_filters\}

##### ScoreFilter \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_score_filters_scorefiltergroup_filters_scorefilter\}

###### evaluator_name \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_score_filters_scorefiltergroup_filters_scorefilter_evaluator_name\}

###### metric \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_score_filters_scorefiltergroup_filters_scorefilter_metric\}

###### operator \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_score_filters_scorefiltergroup_filters_scorefilter_operator\}

###### value \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_score_filters_scorefiltergroup_filters_scorefilter_value\}

###### statuses \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_statuses\}

Keep runs whose lifecycle status is one of these values.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### system \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_system\}

##### SystemFilter \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_system_systemfilter\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### name \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_system_systemfilter_name\}

##### SystemNameFilterGroup \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_system_systemfilter_name_systemnamefiltergroup\}

###### combinator \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_system_systemfilter_name_systemnamefiltergroup_combinator\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filters \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_system_systemfilter_name_systemnamefiltergroup_filters\}

##### SystemNameFilter \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_system_systemfilter_name_systemnamefiltergroup_filters_systemnamefilter\}

###### operator \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_system_systemfilter_name_systemnamefiltergroup_filters_systemnamefilter_operator\}

###### value \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_system_systemfilter_name_systemnamefiltergroup_filters_systemnamefilter_value\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### params \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_system_systemfilter_params\}

##### SystemParamFilterGroup \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_system_systemfilter_params_systemparamfiltergroup\}

###### combinator \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_system_systemfilter_params_systemparamfiltergroup_combinator\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filters \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_system_systemfilter_params_systemparamfiltergroup_filters\}

##### SystemParamFilter \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_system_systemfilter_params_systemparamfiltergroup_filters_systemparamfilter\}

###### key \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_system_systemfilter_params_systemparamfiltergroup_filters_systemparamfilter_key\}

###### operator \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_system_systemfilter_params_systemparamfiltergroup_filters_systemparamfilter_operator\}

###### value \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_system_systemfilter_params_systemparamfiltergroup_filters_systemparamfilter_value\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tags \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_tags\}

##### TagFilter \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_tags_tagfilter\}

###### combinator \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_tags_tagfilter_combinator\}

###### values \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_tags_tagfilter_values\}

###### updated_since \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_request_evaluationrunfilterinput_updated_since\}

Keep runs updated at or after this time (inclusive). A run's `updated_at` moves on a status change, a record upload, an edit or a rescore, not on heartbeats, so combined with `statuses=['completed', 'failed']` it finds the runs that ended since then. A time without a timezone is read as UTC.

#### Responses Examples \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses-examples\}

200

```json
{
  "runs": {
    "count": 87
  }
}
```

#### Responses \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### runs \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs\}

##### PaginatedResultEvaluationRunV2WithRefsResponse \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse\}

###### count \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_count\}

###### next \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_next\}

###### previous \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_previous\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### results \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results\}

##### EvaluationRunV2WithRefsResponse \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse\}

###### created_at \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_created_at\}

###### creator_id \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_creator_id\}

###### creator_type \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_creator_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### dataset_id \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_dataset_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### dataset_query \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_dataset_query\}

The part of its dataset a run evaluated: a `split`, a range (`offset`, `limit`), both (a range
within the split), or a list of `record_ids`.

Null on a run that covers the whole dataset, or that has no dataset.

##### DatasetQuery \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_dataset_query_datasetquery\}

The part of its dataset a run evaluated: a `split`, a range (`offset`, `limit`), both (a range
within the split), or a list of `record_ids`.

Null on a run that covers the whole dataset, or that has no dataset.

###### dataset_record_count \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_dataset_query_datasetquery_dataset_record_count\}

Range or split selection: records in the dataset when the run started. Set by the server.

###### limit \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_dataset_query_datasetquery_limit\}

Range selection: most records selected from `offset`. Null means up to the end of the dataset.

###### offset \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_dataset_query_datasetquery_offset\}

Range selection: index of the first record, in the order the dataset lists its records (within the split when there is one).

###### record_ids \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_dataset_query_datasetquery_record_ids\}

Record selection: the dataset records the run evaluated, in the order it evaluated them.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### split \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_dataset_query_datasetquery_split\}

The split a run evaluated: the records whose label at `path` equals `key`.

##### DatasetQuerySplit \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_dataset_query_datasetquery_split_datasetquerysplit\}

The split a run evaluated: the records whose label at `path` equals `key`.

###### key \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_dataset_query_datasetquery_split_datasetquerysplit_key\}

The split the selected records carry as their label, e.g. `test`.

###### path \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_dataset_query_datasetquery_split_datasetquerysplit_path\}

Where the label is read in each record: `payload` or `properties`, then the nested keys.

_Default Value:_ `"properties.split"`

###### record_count \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_dataset_query_datasetquery_split_datasetquerysplit_record_count\}

Records in the split when the run started. Set by the server.

###### deleted_at \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_deleted_at\}

###### description \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_description\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### evaluation \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluation\}

##### RunEvaluationSummary \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluation_runevaluationsummary\}

###### id \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluation_runevaluationsummary_id\}

###### name \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluation_runevaluationsummary_name\}

###### slug \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluation_runevaluationsummary_slug\}

###### evaluation_id \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluation_id\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### evaluators \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators\}

##### EvaluatorV2 \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### aggregate_goal \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_aggregate_goal\}

##### GoalSpec \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_aggregate_goal_goalspec\}

###### max \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_aggregate_goal_goalspec_max\}

###### metric \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_aggregate_goal_goalspec_metric\}

###### min \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_aggregate_goal_goalspec_min\}

###### min_coverage \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_aggregate_goal_goalspec_min_coverage\}

###### operator \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_aggregate_goal_goalspec_operator\}

###### value \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_aggregate_goal_goalspec_value\}

###### values \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_aggregate_goal_goalspec_values\}

###### created_at \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_created_at\}

###### deleted_at \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_deleted_at\}

###### description \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_description\}

###### direction \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_direction\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### display \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_display\}

##### DisplaySpec \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_display_displayspec\}

How the UI renders an evaluator's numeric values (scores, score-scale statistics, goal thresholds).

Display only: stored values and computed statistics never change. ``percent`` reads the value as a
fraction (0.63 renders as 63%), ``integer`` rounds it, ``number`` renders ``decimals`` decimals.
``unit`` is a free suffix ("s", "ms", "chars"), not allowed with ``percent`` (its ``%`` is the unit).
All fields unset = the default rendering.

``metric`` (run evaluators only) names the run evaluator metric this format applies to. Without it, the
spec formats the main value and is the default format of every metric.

###### decimals \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_display_displayspec_decimals\}

###### format \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_display_displayspec_format\}

How an evaluator's numeric values render: ``percent``, ``integer`` or ``number``.

###### metric \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_display_displayspec_metric\}

###### unit \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_display_displayspec_unit\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_goal\}

##### GoalSpec \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_goal_goalspec\}

###### max \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_goal_goalspec_max\}

###### metric \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_goal_goalspec_metric\}

###### min \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_goal_goalspec_min\}

###### min_coverage \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_goal_goalspec_min_coverage\}

###### operator \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_goal_goalspec_operator\}

###### value \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_goal_goalspec_value\}

###### values \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_goal_goalspec_values\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goals \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_goals\}

##### GoalSpec \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_goals_goalspec\}

###### max \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_goals_goalspec_max\}

###### metric \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_goals_goalspec_metric\}

###### min \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_goals_goalspec_min\}

###### min_coverage \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_goals_goalspec_min_coverage\}

###### operator \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_goals_goalspec_operator\}

###### value \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_goals_goalspec_value\}

###### values \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_goals_goalspec_values\}

###### id \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_id\}

###### max_value \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_max_value\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### metric_directions \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_metric_directions\}

##### MetricDirectionSpec \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_metric_directions_metricdirectionspec\}

Which way a run evaluator metric improves. The main value's direction stays the evaluator's ``direction``.

###### direction \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_metric_directions_metricdirectionspec_direction\}

###### metric \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_metric_directions_metricdirectionspec_metric\}

###### min_value \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_min_value\}

###### name \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_name\}

###### num_scores \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_num_scores\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### statistics \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics\}

##### SimpleNumericStatisticSpec \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_simplenumericstatisticspec\}

A scalar numeric reduction (``avg``/``sum``/``min``/``max``/``std``/``count``).

``weight_key`` (``avg`` only) turns the mean into a weighted mean, ``sum(w * x) / sum(w)``, where
each score's weight ``w`` is read from its ``metadata`` under that key. Scores whose weight is
missing, non-numeric or negative are left out of that statistic.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal\}

##### GoalSpec \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec\}

###### max \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_max\}

###### metric \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_metric\}

###### min \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_min\}

###### min_coverage \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_min_coverage\}

###### operator \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_operator\}

###### value \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_value\}

###### values \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_values\}

###### kind \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_kind\}

###### weight_key \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_weight_key\}

##### PercentileStatisticSpec \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_percentilestatisticspec\}

The ``p``-th percentile (``0 &lt;= p &lt;= 100``), computed with the type-7 algorithm.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal\}

##### GoalSpec \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec\}

###### max \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_max\}

###### metric \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_metric\}

###### min \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_min\}

###### min_coverage \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_min_coverage\}

###### operator \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_operator\}

###### value \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_value\}

###### values \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_values\}

###### kind \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_percentilestatisticspec_kind\}

_Default Value:_ `"percentile"`

###### percentile \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_percentilestatisticspec_percentile\}

##### ClassificationStatisticSpec \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_classificationstatisticspec\}

A classification metric (``precision``/``recall``/``f1``) over ``(expected, predicted)`` pairs.

The predicted label is the score ``value``; the expected label is read from the score ``metadata``
under ``expected_key`` (default ``"expected"``). Provide **exactly one** of ``positive_label`` (a
binary metric scored against that one class) or ``average`` (a multi-class averaging scheme).

``labels`` pins the class universe so filtered views keep a stable, comparable denominator.

###### average \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_classificationstatisticspec_average\}

###### expected_key \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_classificationstatisticspec_expected_key\}

_Default Value:_ `"expected"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal\}

##### GoalSpec \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec\}

###### max \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_max\}

###### metric \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_metric\}

###### min \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_min\}

###### min_coverage \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_min_coverage\}

###### operator \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_operator\}

###### value \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_value\}

###### values \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_values\}

###### kind \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_classificationstatisticspec_kind\}

###### labels \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_classificationstatisticspec_labels\}

###### positive_label \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_classificationstatisticspec_positive_label\}

##### PassStatisticSpec \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_passstatisticspec\}

A pass statistic over the generations of each output record (``pass_at`` = pass@k,
``pass_k`` = pass^k).

A pass statistic counts GENERATIONS, not scores (the recompute path carries each score's
``output_record_id`` and its generation id). A generation scored several times
(``num_scores > 1``) takes the mean of its successful numeric scores and passes when that mean is
``>= threshold``. With ``n`` generations that have a successful score and ``c`` passing ones on
one record, ``pass_at`` contributes ``1 - C(n-c, k)/C(n, k)`` and ``pass_k`` contributes
``C(c, k)/C(n, k)`` (the unbiased Codex / tau-bench estimators; with ``n = k`` they reduce to
"any passed" / "all passed"). Records with ``n &lt; k`` are excluded, so a record with an errored
generation (no successful score) drops out when ``k = num_generations``. The value is the mean
over the included records, with ``sample_count`` = their number (``None`` when none).

``k`` must be an explicit integer >= 1: the SDKs resolve ``k=None`` (the run's
``num_generations``) before the declaration reaches the backend.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_passstatisticspec_goal\}

##### GoalSpec \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec\}

###### max \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_max\}

###### metric \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_metric\}

###### min \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_min\}

###### min_coverage \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_min_coverage\}

###### operator \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_operator\}

###### value \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_value\}

###### values \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_values\}

###### k \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_passstatisticspec_k\}

###### kind \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_passstatisticspec_kind\}

###### threshold \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_statistics_passstatisticspec_threshold\}

###### tags \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_tags\}

###### updated_at \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_updated_at\}

###### weight \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_evaluators_evaluatorv2_weight\}

_Default Value:_ `1`

###### failed_record_count \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_failed_record_count\}

Records whose task or at least one score failed, out of `record_count`. Failed tasks and scores are left out of `statistics`, `goal_results` and `passed`. Null for runs created before this counter existed.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### goal_results \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_goal_results\}

##### GoalResult \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_goal_results_goalresult\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### missing \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_goal_results_goalresult_missing\}

##### MissingGoalItem \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_goal_results_goalresult_missing_missinggoalitem\}

A goal that fails with no number to show: a run evaluator goal on a metric the scorer did not return,
or a goal whose statistic has no value and whose coverage is below its ``min_coverage``.

Kept out of ``results`` so ``GoalResultItem.actual`` stays a number for clients that require one.

###### message \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_goal_results_goalresult_missing_missinggoalitem_message\}

###### metric \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_goal_results_goalresult_missing_missinggoalitem_metric\}

###### operator \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_goal_results_goalresult_missing_missinggoalitem_operator\}

###### target \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_goal_results_goalresult_missing_missinggoalitem_target\}

###### target_max \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_goal_results_goalresult_missing_missinggoalitem_target_max\}

###### target_min \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_goal_results_goalresult_missing_missinggoalitem_target_min\}

###### passed \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_goal_results_goalresult_passed\}

###### id \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_id\}

###### metadata_ \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_metadata_\}

###### name \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_name\}

###### num_generations \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_num_generations\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### optimization \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_optimization\}

Typed run→optimization back-ref, derived at read from the optimization_run link.

Not stored on the run (single source of truth = optimization_run); lets a run row show
its optimization (id + name) without an extra request per run.

##### RunOptimizationRef \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_optimization_runoptimizationref\}

Typed run→optimization back-ref, derived at read from the optimization_run link.

Not stored on the run (single source of truth = optimization_run); lets a run row show
its optimization (id + name) without an extra request per run.

###### name \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_optimization_runoptimizationref_name\}

###### optimization_id \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_optimization_runoptimizationref_optimization_id\}

###### organization_id \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_organization_id\}

###### passed \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_passed\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### project \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_project\}

##### RunProjectSummary \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_project_runprojectsummary\}

###### id \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_project_runprojectsummary_id\}

###### name \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_project_runprojectsummary_name\}

###### slug \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_project_runprojectsummary_slug\}

###### record_count \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_record_count\}

Records whose results were uploaded so far, failed or not. Null for runs created before this counter existed.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### run_evaluators \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators\}

##### EvaluatorV2 \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### aggregate_goal \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_aggregate_goal\}

##### GoalSpec \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_aggregate_goal_goalspec\}

###### max \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_aggregate_goal_goalspec_max\}

###### metric \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_aggregate_goal_goalspec_metric\}

###### min \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_aggregate_goal_goalspec_min\}

###### min_coverage \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_aggregate_goal_goalspec_min_coverage\}

###### operator \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_aggregate_goal_goalspec_operator\}

###### value \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_aggregate_goal_goalspec_value\}

###### values \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_aggregate_goal_goalspec_values\}

###### created_at \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_created_at\}

###### deleted_at \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_deleted_at\}

###### description \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_description\}

###### direction \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_direction\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### display \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_display\}

##### DisplaySpec \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_display_displayspec\}

How the UI renders an evaluator's numeric values (scores, score-scale statistics, goal thresholds).

Display only: stored values and computed statistics never change. ``percent`` reads the value as a
fraction (0.63 renders as 63%), ``integer`` rounds it, ``number`` renders ``decimals`` decimals.
``unit`` is a free suffix ("s", "ms", "chars"), not allowed with ``percent`` (its ``%`` is the unit).
All fields unset = the default rendering.

``metric`` (run evaluators only) names the run evaluator metric this format applies to. Without it, the
spec formats the main value and is the default format of every metric.

###### decimals \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_display_displayspec_decimals\}

###### format \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_display_displayspec_format\}

How an evaluator's numeric values render: ``percent``, ``integer`` or ``number``.

###### metric \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_display_displayspec_metric\}

###### unit \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_display_displayspec_unit\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_goal\}

##### GoalSpec \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_goal_goalspec\}

###### max \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_goal_goalspec_max\}

###### metric \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_goal_goalspec_metric\}

###### min \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_goal_goalspec_min\}

###### min_coverage \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_goal_goalspec_min_coverage\}

###### operator \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_goal_goalspec_operator\}

###### value \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_goal_goalspec_value\}

###### values \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_goal_goalspec_values\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### goals \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_goals\}

##### GoalSpec \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_goals_goalspec\}

###### max \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_goals_goalspec_max\}

###### metric \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_goals_goalspec_metric\}

###### min \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_goals_goalspec_min\}

###### min_coverage \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_goals_goalspec_min_coverage\}

###### operator \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_goals_goalspec_operator\}

###### value \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_goals_goalspec_value\}

###### values \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_goals_goalspec_values\}

###### id \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_id\}

###### max_value \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_max_value\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### metric_directions \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_metric_directions\}

##### MetricDirectionSpec \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_metric_directions_metricdirectionspec\}

Which way a run evaluator metric improves. The main value's direction stays the evaluator's ``direction``.

###### direction \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_metric_directions_metricdirectionspec_direction\}

###### metric \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_metric_directions_metricdirectionspec_metric\}

###### min_value \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_min_value\}

###### name \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_name\}

###### num_scores \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_num_scores\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### statistics \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics\}

##### SimpleNumericStatisticSpec \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec\}

A scalar numeric reduction (``avg``/``sum``/``min``/``max``/``std``/``count``).

``weight_key`` (``avg`` only) turns the mean into a weighted mean, ``sum(w * x) / sum(w)``, where
each score's weight ``w`` is read from its ``metadata`` under that key. Scores whose weight is
missing, non-numeric or negative are left out of that statistic.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal\}

##### GoalSpec \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec\}

###### max \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_max\}

###### metric \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_metric\}

###### min \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_min\}

###### min_coverage \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_min_coverage\}

###### operator \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_operator\}

###### value \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_value\}

###### values \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_values\}

###### kind \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_kind\}

###### weight_key \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_weight_key\}

##### PercentileStatisticSpec \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_percentilestatisticspec\}

The ``p``-th percentile (``0 &lt;= p &lt;= 100``), computed with the type-7 algorithm.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal\}

##### GoalSpec \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec\}

###### max \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_max\}

###### metric \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_metric\}

###### min \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_min\}

###### min_coverage \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_min_coverage\}

###### operator \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_operator\}

###### value \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_value\}

###### values \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_values\}

###### kind \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_kind\}

_Default Value:_ `"percentile"`

###### percentile \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_percentile\}

##### ClassificationStatisticSpec \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_classificationstatisticspec\}

A classification metric (``precision``/``recall``/``f1``) over ``(expected, predicted)`` pairs.

The predicted label is the score ``value``; the expected label is read from the score ``metadata``
under ``expected_key`` (default ``"expected"``). Provide **exactly one** of ``positive_label`` (a
binary metric scored against that one class) or ``average`` (a multi-class averaging scheme).

``labels`` pins the class universe so filtered views keep a stable, comparable denominator.

###### average \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_average\}

###### expected_key \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_expected_key\}

_Default Value:_ `"expected"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal\}

##### GoalSpec \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec\}

###### max \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_max\}

###### metric \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_metric\}

###### min \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_min\}

###### min_coverage \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_min_coverage\}

###### operator \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_operator\}

###### value \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_value\}

###### values \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_values\}

###### kind \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_kind\}

###### labels \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_labels\}

###### positive_label \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_positive_label\}

##### PassStatisticSpec \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_passstatisticspec\}

A pass statistic over the generations of each output record (``pass_at`` = pass@k,
``pass_k`` = pass^k).

A pass statistic counts GENERATIONS, not scores (the recompute path carries each score's
``output_record_id`` and its generation id). A generation scored several times
(``num_scores > 1``) takes the mean of its successful numeric scores and passes when that mean is
``>= threshold``. With ``n`` generations that have a successful score and ``c`` passing ones on
one record, ``pass_at`` contributes ``1 - C(n-c, k)/C(n, k)`` and ``pass_k`` contributes
``C(c, k)/C(n, k)`` (the unbiased Codex / tau-bench estimators; with ``n = k`` they reduce to
"any passed" / "all passed"). Records with ``n &lt; k`` are excluded, so a record with an errored
generation (no successful score) drops out when ``k = num_generations``. The value is the mean
over the included records, with ``sample_count`` = their number (``None`` when none).

``k`` must be an explicit integer >= 1: the SDKs resolve ``k=None`` (the run's
``num_generations``) before the declaration reaches the backend.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal\}

##### GoalSpec \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec\}

###### max \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_max\}

###### metric \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_metric\}

###### min \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_min\}

###### min_coverage \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_min_coverage\}

###### operator \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_operator\}

###### value \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_value\}

###### values \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_values\}

###### k \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_passstatisticspec_k\}

###### kind \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_passstatisticspec_kind\}

###### threshold \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_statistics_passstatisticspec_threshold\}

###### tags \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_tags\}

###### updated_at \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_updated_at\}

###### weight \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_evaluators_evaluatorv2_weight\}

_Default Value:_ `1`

###### run_info \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_info\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### run_scores \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_scores\}

##### EvaluationRunRunScoreV2 \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_scores_evaluationrunrunscorev2\}

A run evaluator's score: a per-record score plus its metrics.

###### created_at \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_scores_evaluationrunrunscorev2_created_at\}

###### deleted_at \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_scores_evaluationrunrunscorev2_deleted_at\}

###### error \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_scores_evaluationrunrunscorev2_error\}

###### id \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_scores_evaluationrunrunscorev2_id\}

###### metadata_ \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_scores_evaluationrunrunscorev2_metadata_\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### metrics \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_scores_evaluationrunrunscorev2_metrics\}

##### ScoreMetric \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_scores_evaluationrunrunscorev2_metrics_scoremetric\}

One named number of a run evaluator score. Stored and sent as an ordered list (JSONB keeps no key order).

###### name \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_scores_evaluationrunrunscorev2_metrics_scoremetric_name\}

###### value \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_scores_evaluationrunrunscorev2_metrics_scoremetric_value\}

###### rationale \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_scores_evaluationrunrunscorev2_rationale\}

###### status \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_scores_evaluationrunrunscorev2_status\}

###### updated_at \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_scores_evaluationrunrunscorev2_updated_at\}

###### value \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_run_scores_evaluationrunrunscorev2_value\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### statistics \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics\}

##### NumericStatistics \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_numericstatistics\}

###### avg \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_numericstatistics_avg\}

###### count \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_numericstatistics_count\}

_Default Value:_ `0`

###### expected_count \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_numericstatistics_expected_count\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### histogram \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_numericstatistics_histogram\}

##### HistogramBin \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_numericstatistics_histogram_histogrambin\}

One bin of a numeric evaluator's score histogram: the scores from ``start`` up to ``end``.

A bin includes ``start`` and excludes ``end``, except the last bin, which includes ``end``. The
first and last bins also count the scores below and above the range.

###### count \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_numericstatistics_histogram_histogrambin_count\}

###### end \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_numericstatistics_histogram_histogrambin_end\}

###### start \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_numericstatistics_histogram_histogrambin_start\}

###### max \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_numericstatistics_max\}

###### min \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_numericstatistics_min\}

###### sample_count \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_numericstatistics_sample_count\}

_Default Value:_ `0`

###### scorer_error_count \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_numericstatistics_scorer_error_count\}

###### std \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_numericstatistics_std\}

###### std_error \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_numericstatistics_std_error\}

###### task_error_count \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_numericstatistics_task_error_count\}

###### type \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_numericstatistics_type\}

_Default Value:_ `"numeric"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### values \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_numericstatistics_values\}

##### ScalarStatisticValue \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_numericstatistics_values_scalarstatisticvalue\}

A single scalar computed run-level statistic: its canonical id and numeric value.

``value`` is ``None`` when the statistic is not evaluable (e.g. a ``sum`` or percentile over an
empty numeric sample). A declared ``count`` is always evaluable and is ``0`` on an empty sample.

The ``type`` discriminator lets future result shapes (e.g. a categorical ``categories`` or a
``distribution``) join a union without overloading this model; consumers dispatch on ``type``.

###### id \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_numericstatistics_values_scalarstatisticvalue_id\}

###### sample_count \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_numericstatistics_values_scalarstatisticvalue_sample_count\}

###### type \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_numericstatistics_values_scalarstatisticvalue_type\}

_Default Value:_ `"scalar"`

###### value \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_numericstatistics_values_scalarstatisticvalue_value\}

##### CategoricalStatistics \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_categoricalstatistics\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### confusion_matrix \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_categoricalstatistics_confusion_matrix\}

A confusion matrix over ``(expected, predicted)`` label pairs.

``matrix[i][j]`` is the number of samples whose expected label is ``labels[i]`` and predicted
label is ``labels[j]``. It is the complete, aggregatable representation: precision/recall/f1 for
any class derive from it, and matrices from several runs merge by element-wise sum.

##### ConfusionMatrix \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_categoricalstatistics_confusion_matrix_confusionmatrix\}

A confusion matrix over ``(expected, predicted)`` label pairs.

``matrix[i][j]`` is the number of samples whose expected label is ``labels[i]`` and predicted
label is ``labels[j]``. It is the complete, aggregatable representation: precision/recall/f1 for
any class derive from it, and matrices from several runs merge by element-wise sum.

###### labels \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_categoricalstatistics_confusion_matrix_confusionmatrix_labels\}

###### matrix \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_categoricalstatistics_confusion_matrix_confusionmatrix_matrix\}

###### count \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_categoricalstatistics_count\}

###### excluded_count \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_categoricalstatistics_excluded_count\}

_Default Value:_ `0`

###### expected_count \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_categoricalstatistics_expected_count\}

###### frequencies \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_categoricalstatistics_frequencies\}

###### mode \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_categoricalstatistics_mode\}

###### scorer_error_count \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_categoricalstatistics_scorer_error_count\}

###### task_error_count \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_categoricalstatistics_task_error_count\}

###### type \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_categoricalstatistics_type\}

_Default Value:_ `"categorical"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### values \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_categoricalstatistics_values\}

##### ScalarStatisticValue \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_categoricalstatistics_values_scalarstatisticvalue\}

A single scalar computed run-level statistic: its canonical id and numeric value.

``value`` is ``None`` when the statistic is not evaluable (e.g. a ``sum`` or percentile over an
empty numeric sample). A declared ``count`` is always evaluable and is ``0`` on an empty sample.

The ``type`` discriminator lets future result shapes (e.g. a categorical ``categories`` or a
``distribution``) join a union without overloading this model; consumers dispatch on ``type``.

###### id \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_categoricalstatistics_values_scalarstatisticvalue_id\}

###### sample_count \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_categoricalstatistics_values_scalarstatisticvalue_sample_count\}

###### type \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_categoricalstatistics_values_scalarstatisticvalue_type\}

_Default Value:_ `"scalar"`

###### value \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_categoricalstatistics_values_scalarstatisticvalue_value\}

##### UnsupportedStatistics \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_unsupportedstatistics\}

###### count \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_unsupportedstatistics_count\}

###### expected_count \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_unsupportedstatistics_expected_count\}

###### scorer_error_count \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_unsupportedstatistics_scorer_error_count\}

###### task_error_count \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_unsupportedstatistics_task_error_count\}

###### type \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_statistics_unsupportedstatistics_type\}

_Default Value:_ `"unsupported"`

###### status \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_status\}

_Default Value:_ `"completed"`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### system \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_system\}

##### SystemV2 \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_system_systemv2\}

###### created_at \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_system_systemv2_created_at\}

###### deleted_at \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_system_systemv2_deleted_at\}

###### id \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_system_systemv2_id\}

###### kind \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_system_systemv2_kind\}

_Default Value:_ `"custom"`

###### name \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_system_systemv2_name\}

###### params \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_system_systemv2_params\}

###### spec \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_system_systemv2_spec\}

###### updated_at \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_system_systemv2_updated_at\}

###### tags \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_tags\}

###### updated_at \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_updated_at\}

###### workspace_id \{#operation-search_all_evaluation_runs_v2_v1_observability_evaluation_runs_v2_search_post_responses_200_application-json_runs_paginatedresultevaluationrunv2withrefsresponse_results_evaluationrunv2withrefsresponse_workspace_id\}

### <b>GET</b> /v1/observability/evaluation-runs\_v2/\{run\_id\} \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get\}

_Get a specific evaluation run by ID_

Get a specific evaluation run by ID

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.evaluations.runs.get({
    runId: "c120b634-146a-4ae3-bd38-b7a168c4c8ce",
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

    res = mistral.beta.observability.evaluations.runs.get(run_id="c120b634-146a-4ae3-bd38-b7a168c4c8ce")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/evaluation-runs_v2/{run_id} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_parameters\}

###### run_id \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_parameters_run_id\}

#### Responses Examples \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "creator_id": "ipsum eiusmod",
  "deleted_at": null,
  "description": null,
  "evaluation_id": "consequat do",
  "evaluators": [
    {
      "created_at": "2025-10-07T20:56:01.974Z",
      "deleted_at": null,
      "description": null,
      "id": "reprehenderit ut dolore",
      "name": "occaecat dolor sit",
      "num_scores": 87,
      "tags": [
        "nostrud"
      ],
      "updated_at": "2025-10-07T20:56:01.974Z"
    }
  ],
  "id": "aute aliqua aute commodo",
  "metadata_": [
    null
  ],
  "name": "irure",
  "num_generations": 14,
  "tags": [
    "dolor"
  ],
  "updated_at": "2025-10-07T20:56:01.974Z"
}
```

#### Responses \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses\}

200

Successful Response

###### created_at \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_created_at\}

###### creator_id \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_creator_id\}

###### creator_type \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_creator_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### dataset_id \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_dataset_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### dataset_query \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_dataset_query\}

The part of its dataset a run evaluated: a `split`, a range (`offset`, `limit`), both (a range
within the split), or a list of `record_ids`.

Null on a run that covers the whole dataset, or that has no dataset.

##### DatasetQuery \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_dataset_query_datasetquery\}

The part of its dataset a run evaluated: a `split`, a range (`offset`, `limit`), both (a range
within the split), or a list of `record_ids`.

Null on a run that covers the whole dataset, or that has no dataset.

###### dataset_record_count \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_dataset_query_datasetquery_dataset_record_count\}

Range or split selection: records in the dataset when the run started. Set by the server.

###### limit \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_dataset_query_datasetquery_limit\}

Range selection: most records selected from `offset`. Null means up to the end of the dataset.

###### offset \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_dataset_query_datasetquery_offset\}

Range selection: index of the first record, in the order the dataset lists its records (within the split when there is one).

###### record_ids \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_dataset_query_datasetquery_record_ids\}

Record selection: the dataset records the run evaluated, in the order it evaluated them.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### split \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_dataset_query_datasetquery_split\}

The split a run evaluated: the records whose label at `path` equals `key`.

##### DatasetQuerySplit \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_dataset_query_datasetquery_split_datasetquerysplit\}

The split a run evaluated: the records whose label at `path` equals `key`.

###### key \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_dataset_query_datasetquery_split_datasetquerysplit_key\}

The split the selected records carry as their label, e.g. `test`.

###### path \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_dataset_query_datasetquery_split_datasetquerysplit_path\}

Where the label is read in each record: `payload` or `properties`, then the nested keys.

_Default Value:_ `"properties.split"`

###### record_count \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_dataset_query_datasetquery_split_datasetquerysplit_record_count\}

Records in the split when the run started. Set by the server.

###### deleted_at \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_deleted_at\}

###### description \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_description\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### evaluation \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluation\}

##### RunEvaluationSummary \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluation_runevaluationsummary\}

###### id \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluation_runevaluationsummary_id\}

###### name \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluation_runevaluationsummary_name\}

###### slug \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluation_runevaluationsummary_slug\}

###### evaluation_id \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluation_id\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### evaluators \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators\}

##### EvaluatorV2 \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### aggregate_goal \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_aggregate_goal\}

##### GoalSpec \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_aggregate_goal_goalspec\}

###### max \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_aggregate_goal_goalspec_max\}

###### metric \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_aggregate_goal_goalspec_metric\}

###### min \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_aggregate_goal_goalspec_min\}

###### min_coverage \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_aggregate_goal_goalspec_min_coverage\}

###### operator \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_aggregate_goal_goalspec_operator\}

###### value \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_aggregate_goal_goalspec_value\}

###### values \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_aggregate_goal_goalspec_values\}

###### created_at \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_created_at\}

###### deleted_at \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_deleted_at\}

###### description \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_description\}

###### direction \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_direction\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### display \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_display\}

##### DisplaySpec \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_display_displayspec\}

How the UI renders an evaluator's numeric values (scores, score-scale statistics, goal thresholds).

Display only: stored values and computed statistics never change. ``percent`` reads the value as a
fraction (0.63 renders as 63%), ``integer`` rounds it, ``number`` renders ``decimals`` decimals.
``unit`` is a free suffix ("s", "ms", "chars"), not allowed with ``percent`` (its ``%`` is the unit).
All fields unset = the default rendering.

``metric`` (run evaluators only) names the run evaluator metric this format applies to. Without it, the
spec formats the main value and is the default format of every metric.

###### decimals \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_display_displayspec_decimals\}

###### format \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_display_displayspec_format\}

How an evaluator's numeric values render: ``percent``, ``integer`` or ``number``.

###### metric \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_display_displayspec_metric\}

###### unit \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_display_displayspec_unit\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_goal\}

##### GoalSpec \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_goal_goalspec\}

###### max \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_goal_goalspec_max\}

###### metric \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_goal_goalspec_metric\}

###### min \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_goal_goalspec_min\}

###### min_coverage \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_goal_goalspec_min_coverage\}

###### operator \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_goal_goalspec_operator\}

###### value \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_goal_goalspec_value\}

###### values \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_goal_goalspec_values\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goals \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_goals\}

##### GoalSpec \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_goals_goalspec\}

###### max \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_goals_goalspec_max\}

###### metric \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_goals_goalspec_metric\}

###### min \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_goals_goalspec_min\}

###### min_coverage \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_goals_goalspec_min_coverage\}

###### operator \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_goals_goalspec_operator\}

###### value \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_goals_goalspec_value\}

###### values \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_goals_goalspec_values\}

###### id \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_id\}

###### max_value \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_max_value\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### metric_directions \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_metric_directions\}

##### MetricDirectionSpec \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_metric_directions_metricdirectionspec\}

Which way a run evaluator metric improves. The main value's direction stays the evaluator's ``direction``.

###### direction \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_metric_directions_metricdirectionspec_direction\}

###### metric \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_metric_directions_metricdirectionspec_metric\}

###### min_value \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_min_value\}

###### name \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_name\}

###### num_scores \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_num_scores\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### statistics \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics\}

##### SimpleNumericStatisticSpec \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_simplenumericstatisticspec\}

A scalar numeric reduction (``avg``/``sum``/``min``/``max``/``std``/``count``).

``weight_key`` (``avg`` only) turns the mean into a weighted mean, ``sum(w * x) / sum(w)``, where
each score's weight ``w`` is read from its ``metadata`` under that key. Scores whose weight is
missing, non-numeric or negative are left out of that statistic.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal\}

##### GoalSpec \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec\}

###### max \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_max\}

###### metric \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_metric\}

###### min \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_min\}

###### min_coverage \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_min_coverage\}

###### operator \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_operator\}

###### value \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_value\}

###### values \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_values\}

###### kind \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_kind\}

###### weight_key \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_weight_key\}

##### PercentileStatisticSpec \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_percentilestatisticspec\}

The ``p``-th percentile (``0 &lt;= p &lt;= 100``), computed with the type-7 algorithm.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal\}

##### GoalSpec \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec\}

###### max \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_max\}

###### metric \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_metric\}

###### min \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_min\}

###### min_coverage \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_min_coverage\}

###### operator \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_operator\}

###### value \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_value\}

###### values \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_values\}

###### kind \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_percentilestatisticspec_kind\}

_Default Value:_ `"percentile"`

###### percentile \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_percentilestatisticspec_percentile\}

##### ClassificationStatisticSpec \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_classificationstatisticspec\}

A classification metric (``precision``/``recall``/``f1``) over ``(expected, predicted)`` pairs.

The predicted label is the score ``value``; the expected label is read from the score ``metadata``
under ``expected_key`` (default ``"expected"``). Provide **exactly one** of ``positive_label`` (a
binary metric scored against that one class) or ``average`` (a multi-class averaging scheme).

``labels`` pins the class universe so filtered views keep a stable, comparable denominator.

###### average \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_classificationstatisticspec_average\}

###### expected_key \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_classificationstatisticspec_expected_key\}

_Default Value:_ `"expected"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal\}

##### GoalSpec \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec\}

###### max \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_max\}

###### metric \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_metric\}

###### min \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_min\}

###### min_coverage \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_min_coverage\}

###### operator \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_operator\}

###### value \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_value\}

###### values \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_values\}

###### kind \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_classificationstatisticspec_kind\}

###### labels \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_classificationstatisticspec_labels\}

###### positive_label \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_classificationstatisticspec_positive_label\}

##### PassStatisticSpec \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_passstatisticspec\}

A pass statistic over the generations of each output record (``pass_at`` = pass@k,
``pass_k`` = pass^k).

A pass statistic counts GENERATIONS, not scores (the recompute path carries each score's
``output_record_id`` and its generation id). A generation scored several times
(``num_scores > 1``) takes the mean of its successful numeric scores and passes when that mean is
``>= threshold``. With ``n`` generations that have a successful score and ``c`` passing ones on
one record, ``pass_at`` contributes ``1 - C(n-c, k)/C(n, k)`` and ``pass_k`` contributes
``C(c, k)/C(n, k)`` (the unbiased Codex / tau-bench estimators; with ``n = k`` they reduce to
"any passed" / "all passed"). Records with ``n &lt; k`` are excluded, so a record with an errored
generation (no successful score) drops out when ``k = num_generations``. The value is the mean
over the included records, with ``sample_count`` = their number (``None`` when none).

``k`` must be an explicit integer >= 1: the SDKs resolve ``k=None`` (the run's
``num_generations``) before the declaration reaches the backend.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_passstatisticspec_goal\}

##### GoalSpec \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec\}

###### max \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_max\}

###### metric \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_metric\}

###### min \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_min\}

###### min_coverage \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_min_coverage\}

###### operator \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_operator\}

###### value \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_value\}

###### values \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_values\}

###### k \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_passstatisticspec_k\}

###### kind \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_passstatisticspec_kind\}

###### threshold \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_statistics_passstatisticspec_threshold\}

###### tags \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_tags\}

###### updated_at \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_updated_at\}

###### weight \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_evaluators_evaluatorv2_weight\}

_Default Value:_ `1`

###### failed_record_count \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_failed_record_count\}

Records whose task or at least one score failed, out of `record_count`. Failed tasks and scores are left out of `statistics`, `goal_results` and `passed`. Null for runs created before this counter existed.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### goal_results \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_goal_results\}

##### GoalResult \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_goal_results_goalresult\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### missing \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_goal_results_goalresult_missing\}

##### MissingGoalItem \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_goal_results_goalresult_missing_missinggoalitem\}

A goal that fails with no number to show: a run evaluator goal on a metric the scorer did not return,
or a goal whose statistic has no value and whose coverage is below its ``min_coverage``.

Kept out of ``results`` so ``GoalResultItem.actual`` stays a number for clients that require one.

###### message \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_goal_results_goalresult_missing_missinggoalitem_message\}

###### metric \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_goal_results_goalresult_missing_missinggoalitem_metric\}

###### operator \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_goal_results_goalresult_missing_missinggoalitem_operator\}

###### target \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_goal_results_goalresult_missing_missinggoalitem_target\}

###### target_max \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_goal_results_goalresult_missing_missinggoalitem_target_max\}

###### target_min \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_goal_results_goalresult_missing_missinggoalitem_target_min\}

###### passed \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_goal_results_goalresult_passed\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### results \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_goal_results_goalresult_results\}

##### GoalResultItem \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_goal_results_goalresult_results_goalresultitem\}

###### actual \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_goal_results_goalresult_results_goalresultitem_actual\}

###### coverage \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_goal_results_goalresult_results_goalresultitem_coverage\}

###### direction \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_goal_results_goalresult_results_goalresultitem_direction\}

###### metric \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_goal_results_goalresult_results_goalresultitem_metric\}

###### min_coverage \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_goal_results_goalresult_results_goalresultitem_min_coverage\}

###### operator \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_goal_results_goalresult_results_goalresultitem_operator\}

###### passed \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_goal_results_goalresult_results_goalresultitem_passed\}

###### target \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_goal_results_goalresult_results_goalresultitem_target\}

###### target_max \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_goal_results_goalresult_results_goalresultitem_target_max\}

###### target_min \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_goal_results_goalresult_results_goalresultitem_target_min\}

###### id \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_id\}

###### metadata_ \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_metadata_\}

###### name \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_name\}

###### num_generations \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_num_generations\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### optimization \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_optimization\}

Typed run→optimization back-ref, derived at read from the optimization_run link.

Not stored on the run (single source of truth = optimization_run); lets a run row show
its optimization (id + name) without an extra request per run.

##### RunOptimizationRef \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_optimization_runoptimizationref\}

Typed run→optimization back-ref, derived at read from the optimization_run link.

Not stored on the run (single source of truth = optimization_run); lets a run row show
its optimization (id + name) without an extra request per run.

###### name \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_optimization_runoptimizationref_name\}

###### optimization_id \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_optimization_runoptimizationref_optimization_id\}

###### organization_id \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_organization_id\}

###### passed \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_passed\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### project \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_project\}

##### RunProjectSummary \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_project_runprojectsummary\}

###### id \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_project_runprojectsummary_id\}

###### name \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_project_runprojectsummary_name\}

###### slug \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_project_runprojectsummary_slug\}

###### record_count \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_record_count\}

Records whose results were uploaded so far, failed or not. Null for runs created before this counter existed.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### run_evaluators \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators\}

##### EvaluatorV2 \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### aggregate_goal \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_aggregate_goal\}

##### GoalSpec \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_aggregate_goal_goalspec\}

###### max \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_aggregate_goal_goalspec_max\}

###### metric \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_aggregate_goal_goalspec_metric\}

###### min \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_aggregate_goal_goalspec_min\}

###### min_coverage \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_aggregate_goal_goalspec_min_coverage\}

###### operator \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_aggregate_goal_goalspec_operator\}

###### value \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_aggregate_goal_goalspec_value\}

###### values \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_aggregate_goal_goalspec_values\}

###### created_at \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_created_at\}

###### deleted_at \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_deleted_at\}

###### description \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_description\}

###### direction \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_direction\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### display \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_display\}

##### DisplaySpec \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_display_displayspec\}

How the UI renders an evaluator's numeric values (scores, score-scale statistics, goal thresholds).

Display only: stored values and computed statistics never change. ``percent`` reads the value as a
fraction (0.63 renders as 63%), ``integer`` rounds it, ``number`` renders ``decimals`` decimals.
``unit`` is a free suffix ("s", "ms", "chars"), not allowed with ``percent`` (its ``%`` is the unit).
All fields unset = the default rendering.

``metric`` (run evaluators only) names the run evaluator metric this format applies to. Without it, the
spec formats the main value and is the default format of every metric.

###### decimals \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_display_displayspec_decimals\}

###### format \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_display_displayspec_format\}

How an evaluator's numeric values render: ``percent``, ``integer`` or ``number``.

###### metric \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_display_displayspec_metric\}

###### unit \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_display_displayspec_unit\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_goal\}

##### GoalSpec \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_goal_goalspec\}

###### max \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_goal_goalspec_max\}

###### metric \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_goal_goalspec_metric\}

###### min \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_goal_goalspec_min\}

###### min_coverage \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_goal_goalspec_min_coverage\}

###### operator \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_goal_goalspec_operator\}

###### value \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_goal_goalspec_value\}

###### values \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_goal_goalspec_values\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### goals \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_goals\}

##### GoalSpec \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_goals_goalspec\}

###### max \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_goals_goalspec_max\}

###### metric \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_goals_goalspec_metric\}

###### min \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_goals_goalspec_min\}

###### min_coverage \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_goals_goalspec_min_coverage\}

###### operator \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_goals_goalspec_operator\}

###### value \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_goals_goalspec_value\}

###### values \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_goals_goalspec_values\}

###### id \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_id\}

###### max_value \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_max_value\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### metric_directions \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_metric_directions\}

##### MetricDirectionSpec \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_metric_directions_metricdirectionspec\}

Which way a run evaluator metric improves. The main value's direction stays the evaluator's ``direction``.

###### direction \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_metric_directions_metricdirectionspec_direction\}

###### metric \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_metric_directions_metricdirectionspec_metric\}

###### min_value \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_min_value\}

###### name \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_name\}

###### num_scores \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_num_scores\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### statistics \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics\}

##### SimpleNumericStatisticSpec \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec\}

A scalar numeric reduction (``avg``/``sum``/``min``/``max``/``std``/``count``).

``weight_key`` (``avg`` only) turns the mean into a weighted mean, ``sum(w * x) / sum(w)``, where
each score's weight ``w`` is read from its ``metadata`` under that key. Scores whose weight is
missing, non-numeric or negative are left out of that statistic.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal\}

##### GoalSpec \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec\}

###### max \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_max\}

###### metric \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_metric\}

###### min \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_min\}

###### min_coverage \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_min_coverage\}

###### operator \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_operator\}

###### value \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_value\}

###### values \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_values\}

###### kind \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_kind\}

###### weight_key \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_weight_key\}

##### PercentileStatisticSpec \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_percentilestatisticspec\}

The ``p``-th percentile (``0 &lt;= p &lt;= 100``), computed with the type-7 algorithm.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal\}

##### GoalSpec \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec\}

###### max \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_max\}

###### metric \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_metric\}

###### min \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_min\}

###### min_coverage \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_min_coverage\}

###### operator \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_operator\}

###### value \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_value\}

###### values \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_values\}

###### kind \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_kind\}

_Default Value:_ `"percentile"`

###### percentile \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_percentile\}

##### ClassificationStatisticSpec \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_classificationstatisticspec\}

A classification metric (``precision``/``recall``/``f1``) over ``(expected, predicted)`` pairs.

The predicted label is the score ``value``; the expected label is read from the score ``metadata``
under ``expected_key`` (default ``"expected"``). Provide **exactly one** of ``positive_label`` (a
binary metric scored against that one class) or ``average`` (a multi-class averaging scheme).

``labels`` pins the class universe so filtered views keep a stable, comparable denominator.

###### average \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_average\}

###### expected_key \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_expected_key\}

_Default Value:_ `"expected"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal\}

##### GoalSpec \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec\}

###### max \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_max\}

###### metric \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_metric\}

###### min \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_min\}

###### min_coverage \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_min_coverage\}

###### operator \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_operator\}

###### value \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_value\}

###### values \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_values\}

###### kind \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_kind\}

###### labels \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_labels\}

###### positive_label \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_positive_label\}

##### PassStatisticSpec \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_passstatisticspec\}

A pass statistic over the generations of each output record (``pass_at`` = pass@k,
``pass_k`` = pass^k).

A pass statistic counts GENERATIONS, not scores (the recompute path carries each score's
``output_record_id`` and its generation id). A generation scored several times
(``num_scores > 1``) takes the mean of its successful numeric scores and passes when that mean is
``>= threshold``. With ``n`` generations that have a successful score and ``c`` passing ones on
one record, ``pass_at`` contributes ``1 - C(n-c, k)/C(n, k)`` and ``pass_k`` contributes
``C(c, k)/C(n, k)`` (the unbiased Codex / tau-bench estimators; with ``n = k`` they reduce to
"any passed" / "all passed"). Records with ``n &lt; k`` are excluded, so a record with an errored
generation (no successful score) drops out when ``k = num_generations``. The value is the mean
over the included records, with ``sample_count`` = their number (``None`` when none).

``k`` must be an explicit integer >= 1: the SDKs resolve ``k=None`` (the run's
``num_generations``) before the declaration reaches the backend.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal\}

##### GoalSpec \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec\}

###### max \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_max\}

###### metric \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_metric\}

###### min \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_min\}

###### min_coverage \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_min_coverage\}

###### operator \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_operator\}

###### value \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_value\}

###### values \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_values\}

###### k \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_passstatisticspec_k\}

###### kind \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_passstatisticspec_kind\}

###### threshold \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_statistics_passstatisticspec_threshold\}

###### tags \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_tags\}

###### updated_at \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_updated_at\}

###### weight \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_evaluators_evaluatorv2_weight\}

_Default Value:_ `1`

###### run_info \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_info\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### run_scores \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_scores\}

##### EvaluationRunRunScoreV2 \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_scores_evaluationrunrunscorev2\}

A run evaluator's score: a per-record score plus its metrics.

###### created_at \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_scores_evaluationrunrunscorev2_created_at\}

###### deleted_at \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_scores_evaluationrunrunscorev2_deleted_at\}

###### error \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_scores_evaluationrunrunscorev2_error\}

###### id \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_scores_evaluationrunrunscorev2_id\}

###### metadata_ \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_scores_evaluationrunrunscorev2_metadata_\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### metrics \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_scores_evaluationrunrunscorev2_metrics\}

##### ScoreMetric \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_scores_evaluationrunrunscorev2_metrics_scoremetric\}

One named number of a run evaluator score. Stored and sent as an ordered list (JSONB keeps no key order).

###### name \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_scores_evaluationrunrunscorev2_metrics_scoremetric_name\}

###### value \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_scores_evaluationrunrunscorev2_metrics_scoremetric_value\}

###### rationale \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_scores_evaluationrunrunscorev2_rationale\}

###### status \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_scores_evaluationrunrunscorev2_status\}

###### updated_at \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_scores_evaluationrunrunscorev2_updated_at\}

###### value \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_run_scores_evaluationrunrunscorev2_value\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### statistics \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics\}

##### NumericStatistics \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_numericstatistics\}

###### avg \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_numericstatistics_avg\}

###### count \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_numericstatistics_count\}

_Default Value:_ `0`

###### expected_count \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_numericstatistics_expected_count\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### histogram \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_numericstatistics_histogram\}

##### HistogramBin \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_numericstatistics_histogram_histogrambin\}

One bin of a numeric evaluator's score histogram: the scores from ``start`` up to ``end``.

A bin includes ``start`` and excludes ``end``, except the last bin, which includes ``end``. The
first and last bins also count the scores below and above the range.

###### count \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_numericstatistics_histogram_histogrambin_count\}

###### end \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_numericstatistics_histogram_histogrambin_end\}

###### start \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_numericstatistics_histogram_histogrambin_start\}

###### max \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_numericstatistics_max\}

###### min \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_numericstatistics_min\}

###### sample_count \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_numericstatistics_sample_count\}

_Default Value:_ `0`

###### scorer_error_count \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_numericstatistics_scorer_error_count\}

###### std \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_numericstatistics_std\}

###### std_error \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_numericstatistics_std_error\}

###### task_error_count \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_numericstatistics_task_error_count\}

###### type \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_numericstatistics_type\}

_Default Value:_ `"numeric"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### values \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_numericstatistics_values\}

##### ScalarStatisticValue \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_numericstatistics_values_scalarstatisticvalue\}

A single scalar computed run-level statistic: its canonical id and numeric value.

``value`` is ``None`` when the statistic is not evaluable (e.g. a ``sum`` or percentile over an
empty numeric sample). A declared ``count`` is always evaluable and is ``0`` on an empty sample.

The ``type`` discriminator lets future result shapes (e.g. a categorical ``categories`` or a
``distribution``) join a union without overloading this model; consumers dispatch on ``type``.

###### id \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_numericstatistics_values_scalarstatisticvalue_id\}

###### sample_count \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_numericstatistics_values_scalarstatisticvalue_sample_count\}

###### type \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_numericstatistics_values_scalarstatisticvalue_type\}

_Default Value:_ `"scalar"`

###### value \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_numericstatistics_values_scalarstatisticvalue_value\}

##### CategoricalStatistics \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_categoricalstatistics\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### confusion_matrix \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_categoricalstatistics_confusion_matrix\}

A confusion matrix over ``(expected, predicted)`` label pairs.

``matrix[i][j]`` is the number of samples whose expected label is ``labels[i]`` and predicted
label is ``labels[j]``. It is the complete, aggregatable representation: precision/recall/f1 for
any class derive from it, and matrices from several runs merge by element-wise sum.

##### ConfusionMatrix \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_categoricalstatistics_confusion_matrix_confusionmatrix\}

A confusion matrix over ``(expected, predicted)`` label pairs.

``matrix[i][j]`` is the number of samples whose expected label is ``labels[i]`` and predicted
label is ``labels[j]``. It is the complete, aggregatable representation: precision/recall/f1 for
any class derive from it, and matrices from several runs merge by element-wise sum.

###### labels \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_categoricalstatistics_confusion_matrix_confusionmatrix_labels\}

###### matrix \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_categoricalstatistics_confusion_matrix_confusionmatrix_matrix\}

###### count \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_categoricalstatistics_count\}

###### excluded_count \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_categoricalstatistics_excluded_count\}

_Default Value:_ `0`

###### expected_count \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_categoricalstatistics_expected_count\}

###### frequencies \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_categoricalstatistics_frequencies\}

###### mode \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_categoricalstatistics_mode\}

###### scorer_error_count \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_categoricalstatistics_scorer_error_count\}

###### task_error_count \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_categoricalstatistics_task_error_count\}

###### type \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_categoricalstatistics_type\}

_Default Value:_ `"categorical"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### values \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_categoricalstatistics_values\}

##### ScalarStatisticValue \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_categoricalstatistics_values_scalarstatisticvalue\}

A single scalar computed run-level statistic: its canonical id and numeric value.

``value`` is ``None`` when the statistic is not evaluable (e.g. a ``sum`` or percentile over an
empty numeric sample). A declared ``count`` is always evaluable and is ``0`` on an empty sample.

The ``type`` discriminator lets future result shapes (e.g. a categorical ``categories`` or a
``distribution``) join a union without overloading this model; consumers dispatch on ``type``.

###### id \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_categoricalstatistics_values_scalarstatisticvalue_id\}

###### sample_count \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_categoricalstatistics_values_scalarstatisticvalue_sample_count\}

###### type \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_categoricalstatistics_values_scalarstatisticvalue_type\}

_Default Value:_ `"scalar"`

###### value \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_categoricalstatistics_values_scalarstatisticvalue_value\}

##### UnsupportedStatistics \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_unsupportedstatistics\}

###### count \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_unsupportedstatistics_count\}

###### expected_count \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_unsupportedstatistics_expected_count\}

###### scorer_error_count \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_unsupportedstatistics_scorer_error_count\}

###### task_error_count \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_unsupportedstatistics_task_error_count\}

###### type \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_statistics_unsupportedstatistics_type\}

_Default Value:_ `"unsupported"`

###### status \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_status\}

_Default Value:_ `"completed"`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### system \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_system\}

##### SystemV2 \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_system_systemv2\}

###### created_at \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_system_systemv2_created_at\}

###### deleted_at \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_system_systemv2_deleted_at\}

###### id \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_system_systemv2_id\}

###### kind \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_system_systemv2_kind\}

_Default Value:_ `"custom"`

###### name \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_system_systemv2_name\}

###### params \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_system_systemv2_params\}

###### spec \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_system_systemv2_spec\}

###### updated_at \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_system_systemv2_updated_at\}

###### tags \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_tags\}

###### updated_at \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_updated_at\}

###### workspace_id \{#operation-get_evaluation_run_v2_v1_observability_evaluation_runs_v2_run_id_get_responses_200_application-json_workspace_id\}

### <b>GET</b> /v1/observability/evaluation-runs\_v2/\{run\_id\}/statistics \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get\}

_Get statistics for a specific evaluation run_

Get statistics for a specific evaluation run

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.evaluations.runs.getStatistics({
    runId: "a38473a2-532a-4cb8-9320-a7f617d16595",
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

    res = mistral.beta.observability.evaluations.runs.get_statistics(run_id="a38473a2-532a-4cb8-9320-a7f617d16595")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/evaluation-runs_v2/{run_id}/statistics \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_parameters\}

###### run_id \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_parameters_run_id\}

#### Responses Examples \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses-examples\}

200

```json
{
  "run_id": "ipsum eiusmod",
  "statistics": [
    {}
  ]
}
```

#### Responses \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal_results \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_goal_results\}

##### GoalResult \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_goal_results_goalresult\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### missing \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_goal_results_goalresult_missing\}

##### MissingGoalItem \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_goal_results_goalresult_missing_missinggoalitem\}

A goal that fails with no number to show: a run evaluator goal on a metric the scorer did not return,
or a goal whose statistic has no value and whose coverage is below its ``min_coverage``.

Kept out of ``results`` so ``GoalResultItem.actual`` stays a number for clients that require one.

###### message \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_goal_results_goalresult_missing_missinggoalitem_message\}

###### metric \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_goal_results_goalresult_missing_missinggoalitem_metric\}

###### operator \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_goal_results_goalresult_missing_missinggoalitem_operator\}

###### target \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_goal_results_goalresult_missing_missinggoalitem_target\}

###### target_max \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_goal_results_goalresult_missing_missinggoalitem_target_max\}

###### target_min \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_goal_results_goalresult_missing_missinggoalitem_target_min\}

###### passed \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_goal_results_goalresult_passed\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### results \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_goal_results_goalresult_results\}

##### GoalResultItem \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_goal_results_goalresult_results_goalresultitem\}

###### actual \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_goal_results_goalresult_results_goalresultitem_actual\}

###### coverage \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_goal_results_goalresult_results_goalresultitem_coverage\}

###### direction \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_goal_results_goalresult_results_goalresultitem_direction\}

###### metric \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_goal_results_goalresult_results_goalresultitem_metric\}

###### min_coverage \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_goal_results_goalresult_results_goalresultitem_min_coverage\}

###### operator \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_goal_results_goalresult_results_goalresultitem_operator\}

###### passed \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_goal_results_goalresult_results_goalresultitem_passed\}

###### target \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_goal_results_goalresult_results_goalresultitem_target\}

###### target_max \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_goal_results_goalresult_results_goalresultitem_target_max\}

###### target_min \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_goal_results_goalresult_results_goalresultitem_target_min\}

###### passed \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_passed\}

###### run_id \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_run_id\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### statistics \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics\}

##### NumericStatistics \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_numericstatistics\}

###### avg \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_numericstatistics_avg\}

###### count \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_numericstatistics_count\}

_Default Value:_ `0`

###### expected_count \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_numericstatistics_expected_count\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### histogram \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_numericstatistics_histogram\}

##### HistogramBin \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_numericstatistics_histogram_histogrambin\}

One bin of a numeric evaluator's score histogram: the scores from ``start`` up to ``end``.

A bin includes ``start`` and excludes ``end``, except the last bin, which includes ``end``. The
first and last bins also count the scores below and above the range.

###### count \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_numericstatistics_histogram_histogrambin_count\}

###### end \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_numericstatistics_histogram_histogrambin_end\}

###### start \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_numericstatistics_histogram_histogrambin_start\}

###### max \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_numericstatistics_max\}

###### min \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_numericstatistics_min\}

###### sample_count \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_numericstatistics_sample_count\}

_Default Value:_ `0`

###### scorer_error_count \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_numericstatistics_scorer_error_count\}

###### std \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_numericstatistics_std\}

###### std_error \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_numericstatistics_std_error\}

###### task_error_count \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_numericstatistics_task_error_count\}

###### type \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_numericstatistics_type\}

_Default Value:_ `"numeric"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### values \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_numericstatistics_values\}

##### ScalarStatisticValue \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_numericstatistics_values_scalarstatisticvalue\}

A single scalar computed run-level statistic: its canonical id and numeric value.

``value`` is ``None`` when the statistic is not evaluable (e.g. a ``sum`` or percentile over an
empty numeric sample). A declared ``count`` is always evaluable and is ``0`` on an empty sample.

The ``type`` discriminator lets future result shapes (e.g. a categorical ``categories`` or a
``distribution``) join a union without overloading this model; consumers dispatch on ``type``.

###### id \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_numericstatistics_values_scalarstatisticvalue_id\}

###### sample_count \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_numericstatistics_values_scalarstatisticvalue_sample_count\}

###### type \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_numericstatistics_values_scalarstatisticvalue_type\}

_Default Value:_ `"scalar"`

###### value \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_numericstatistics_values_scalarstatisticvalue_value\}

##### CategoricalStatistics \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_categoricalstatistics\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### confusion_matrix \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_categoricalstatistics_confusion_matrix\}

A confusion matrix over ``(expected, predicted)`` label pairs.

``matrix[i][j]`` is the number of samples whose expected label is ``labels[i]`` and predicted
label is ``labels[j]``. It is the complete, aggregatable representation: precision/recall/f1 for
any class derive from it, and matrices from several runs merge by element-wise sum.

##### ConfusionMatrix \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_categoricalstatistics_confusion_matrix_confusionmatrix\}

A confusion matrix over ``(expected, predicted)`` label pairs.

``matrix[i][j]`` is the number of samples whose expected label is ``labels[i]`` and predicted
label is ``labels[j]``. It is the complete, aggregatable representation: precision/recall/f1 for
any class derive from it, and matrices from several runs merge by element-wise sum.

###### labels \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_categoricalstatistics_confusion_matrix_confusionmatrix_labels\}

###### matrix \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_categoricalstatistics_confusion_matrix_confusionmatrix_matrix\}

###### count \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_categoricalstatistics_count\}

###### excluded_count \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_categoricalstatistics_excluded_count\}

_Default Value:_ `0`

###### expected_count \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_categoricalstatistics_expected_count\}

###### frequencies \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_categoricalstatistics_frequencies\}

###### mode \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_categoricalstatistics_mode\}

###### scorer_error_count \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_categoricalstatistics_scorer_error_count\}

###### task_error_count \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_categoricalstatistics_task_error_count\}

###### type \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_categoricalstatistics_type\}

_Default Value:_ `"categorical"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### values \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_categoricalstatistics_values\}

##### ScalarStatisticValue \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_categoricalstatistics_values_scalarstatisticvalue\}

A single scalar computed run-level statistic: its canonical id and numeric value.

``value`` is ``None`` when the statistic is not evaluable (e.g. a ``sum`` or percentile over an
empty numeric sample). A declared ``count`` is always evaluable and is ``0`` on an empty sample.

The ``type`` discriminator lets future result shapes (e.g. a categorical ``categories`` or a
``distribution``) join a union without overloading this model; consumers dispatch on ``type``.

###### id \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_categoricalstatistics_values_scalarstatisticvalue_id\}

###### sample_count \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_categoricalstatistics_values_scalarstatisticvalue_sample_count\}

###### type \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_categoricalstatistics_values_scalarstatisticvalue_type\}

_Default Value:_ `"scalar"`

###### value \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_categoricalstatistics_values_scalarstatisticvalue_value\}

##### UnsupportedStatistics \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_unsupportedstatistics\}

###### count \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_unsupportedstatistics_count\}

###### expected_count \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_unsupportedstatistics_expected_count\}

###### scorer_error_count \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_unsupportedstatistics_scorer_error_count\}

###### task_error_count \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_unsupportedstatistics_task_error_count\}

###### type \{#operation-get_single_evaluation_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_get_responses_200_application-json_statistics_unsupportedstatistics_type\}

_Default Value:_ `"unsupported"`

### <b>POST</b> /v1/observability/evaluation-runs\_v2/\{run\_id\}/statistics/compute \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post\}

_Compute statistics for a specific evaluation run with optional filters_

Compute statistics for a specific evaluation run with optional filters

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.evaluations.runs.computeStatistics({
    runId: "c5e1142f-de29-45b2-b29c-fe37e6509c8a",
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

    res = mistral.beta.observability.evaluations.runs.compute_statistics(run_id="c5e1142f-de29-45b2-b29c-fe37e6509c8a")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/evaluation-runs_v2/{run_id}/statistics/compute \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d 'null'
```

#### Parameters \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_parameters\}

###### run_id \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_parameters_run_id\}

#### Request Example \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request-examples\}

```json
null
```

#### Request Body \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request\}

<FrontMatterDisplayType
/>

##### EvaluationRunRecordFilterInput \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal_filters \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_goal_filters\}

##### GoalStatusFilterGroup \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_goal_filters_goalstatusfiltergroup\}

###### combinator \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_goal_filters_goalstatusfiltergroup_combinator\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filters \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_goal_filters_goalstatusfiltergroup_filters\}

##### GoalStatusFilter \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_goal_filters_goalstatusfiltergroup_filters_goalstatusfilter\}

###### evaluator_name \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_goal_filters_goalstatusfiltergroup_filters_goalstatusfilter_evaluator_name\}

###### values \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_goal_filters_goalstatusfiltergroup_filters_goalstatusfilter_values\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### input_filters \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_input_filters\}

##### ContentSearchFilterGroup \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_input_filters_contentsearchfiltergroup\}

###### combinator \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_input_filters_contentsearchfiltergroup_combinator\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filters \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_input_filters_contentsearchfiltergroup_filters\}

##### ContentSearchFilter \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_input_filters_contentsearchfiltergroup_filters_contentsearchfilter\}

###### operator \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_input_filters_contentsearchfiltergroup_filters_contentsearchfilter_operator\}

###### path \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_input_filters_contentsearchfiltergroup_filters_contentsearchfilter_path\}

###### value \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_input_filters_contentsearchfiltergroup_filters_contentsearchfilter_value\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### output_filters \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_output_filters\}

##### ContentSearchFilterGroup \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_output_filters_contentsearchfiltergroup\}

###### combinator \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_output_filters_contentsearchfiltergroup_combinator\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filters \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_output_filters_contentsearchfiltergroup_filters\}

##### ContentSearchFilter \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_output_filters_contentsearchfiltergroup_filters_contentsearchfilter\}

###### operator \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_output_filters_contentsearchfiltergroup_filters_contentsearchfilter_operator\}

###### path \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_output_filters_contentsearchfiltergroup_filters_contentsearchfilter_path\}

###### value \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_output_filters_contentsearchfiltergroup_filters_contentsearchfilter_value\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### score_filters \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_score_filters\}

##### ScoreFilterGroup \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_score_filters_scorefiltergroup\}

###### combinator \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_score_filters_scorefiltergroup_combinator\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filters \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_score_filters_scorefiltergroup_filters\}

##### ScoreFilter \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_score_filters_scorefiltergroup_filters_scorefilter\}

###### evaluator_name \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_score_filters_scorefiltergroup_filters_scorefilter_evaluator_name\}

###### metric \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_score_filters_scorefiltergroup_filters_scorefilter_metric\}

###### operator \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_score_filters_scorefiltergroup_filters_scorefilter_operator\}

###### value \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_score_filters_scorefiltergroup_filters_scorefilter_value\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### sort \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_sort\}

##### FieldSortInput \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_sort_fieldsortinput\}

###### direction \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_sort_fieldsortinput_direction\}

###### field \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_sort_fieldsortinput_field\}

###### kind \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_sort_fieldsortinput_kind\}

_Default Value:_ `"field"`

##### ScoreSortInput \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_sort_scoresortinput\}

###### direction \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_sort_scoresortinput_direction\}

###### evaluator_name \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_sort_scoresortinput_evaluator_name\}

###### kind \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_sort_scoresortinput_kind\}

_Default Value:_ `"score"`

###### metric \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_request_evaluationrunrecordfilterinput_sort_scoresortinput_metric\}

_Default Value:_ `"avg"`

#### Responses Examples \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses-examples\}

200

```json
{
  "run_id": "ipsum eiusmod",
  "statistics": [
    {}
  ]
}
```

#### Responses \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal_results \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_goal_results\}

##### GoalResult \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_goal_results_goalresult\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### missing \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_goal_results_goalresult_missing\}

##### MissingGoalItem \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_goal_results_goalresult_missing_missinggoalitem\}

A goal that fails with no number to show: a run evaluator goal on a metric the scorer did not return,
or a goal whose statistic has no value and whose coverage is below its ``min_coverage``.

Kept out of ``results`` so ``GoalResultItem.actual`` stays a number for clients that require one.

###### message \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_goal_results_goalresult_missing_missinggoalitem_message\}

###### metric \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_goal_results_goalresult_missing_missinggoalitem_metric\}

###### operator \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_goal_results_goalresult_missing_missinggoalitem_operator\}

###### target \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_goal_results_goalresult_missing_missinggoalitem_target\}

###### target_max \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_goal_results_goalresult_missing_missinggoalitem_target_max\}

###### target_min \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_goal_results_goalresult_missing_missinggoalitem_target_min\}

###### passed \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_goal_results_goalresult_passed\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### results \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_goal_results_goalresult_results\}

##### GoalResultItem \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_goal_results_goalresult_results_goalresultitem\}

###### actual \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_goal_results_goalresult_results_goalresultitem_actual\}

###### coverage \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_goal_results_goalresult_results_goalresultitem_coverage\}

###### direction \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_goal_results_goalresult_results_goalresultitem_direction\}

###### metric \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_goal_results_goalresult_results_goalresultitem_metric\}

###### min_coverage \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_goal_results_goalresult_results_goalresultitem_min_coverage\}

###### operator \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_goal_results_goalresult_results_goalresultitem_operator\}

###### passed \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_goal_results_goalresult_results_goalresultitem_passed\}

###### target \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_goal_results_goalresult_results_goalresultitem_target\}

###### target_max \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_goal_results_goalresult_results_goalresultitem_target_max\}

###### target_min \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_goal_results_goalresult_results_goalresultitem_target_min\}

###### passed \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_passed\}

###### run_id \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_run_id\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### statistics \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics\}

##### NumericStatistics \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_numericstatistics\}

###### avg \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_numericstatistics_avg\}

###### count \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_numericstatistics_count\}

_Default Value:_ `0`

###### expected_count \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_numericstatistics_expected_count\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### histogram \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_numericstatistics_histogram\}

##### HistogramBin \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_numericstatistics_histogram_histogrambin\}

One bin of a numeric evaluator's score histogram: the scores from ``start`` up to ``end``.

A bin includes ``start`` and excludes ``end``, except the last bin, which includes ``end``. The
first and last bins also count the scores below and above the range.

###### count \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_numericstatistics_histogram_histogrambin_count\}

###### end \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_numericstatistics_histogram_histogrambin_end\}

###### start \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_numericstatistics_histogram_histogrambin_start\}

###### max \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_numericstatistics_max\}

###### min \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_numericstatistics_min\}

###### sample_count \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_numericstatistics_sample_count\}

_Default Value:_ `0`

###### scorer_error_count \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_numericstatistics_scorer_error_count\}

###### std \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_numericstatistics_std\}

###### std_error \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_numericstatistics_std_error\}

###### task_error_count \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_numericstatistics_task_error_count\}

###### type \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_numericstatistics_type\}

_Default Value:_ `"numeric"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### values \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_numericstatistics_values\}

##### ScalarStatisticValue \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_numericstatistics_values_scalarstatisticvalue\}

A single scalar computed run-level statistic: its canonical id and numeric value.

``value`` is ``None`` when the statistic is not evaluable (e.g. a ``sum`` or percentile over an
empty numeric sample). A declared ``count`` is always evaluable and is ``0`` on an empty sample.

The ``type`` discriminator lets future result shapes (e.g. a categorical ``categories`` or a
``distribution``) join a union without overloading this model; consumers dispatch on ``type``.

###### id \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_numericstatistics_values_scalarstatisticvalue_id\}

###### sample_count \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_numericstatistics_values_scalarstatisticvalue_sample_count\}

###### type \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_numericstatistics_values_scalarstatisticvalue_type\}

_Default Value:_ `"scalar"`

###### value \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_numericstatistics_values_scalarstatisticvalue_value\}

##### CategoricalStatistics \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_categoricalstatistics\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### confusion_matrix \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_categoricalstatistics_confusion_matrix\}

A confusion matrix over ``(expected, predicted)`` label pairs.

``matrix[i][j]`` is the number of samples whose expected label is ``labels[i]`` and predicted
label is ``labels[j]``. It is the complete, aggregatable representation: precision/recall/f1 for
any class derive from it, and matrices from several runs merge by element-wise sum.

##### ConfusionMatrix \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_categoricalstatistics_confusion_matrix_confusionmatrix\}

A confusion matrix over ``(expected, predicted)`` label pairs.

``matrix[i][j]`` is the number of samples whose expected label is ``labels[i]`` and predicted
label is ``labels[j]``. It is the complete, aggregatable representation: precision/recall/f1 for
any class derive from it, and matrices from several runs merge by element-wise sum.

###### labels \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_categoricalstatistics_confusion_matrix_confusionmatrix_labels\}

###### matrix \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_categoricalstatistics_confusion_matrix_confusionmatrix_matrix\}

###### count \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_categoricalstatistics_count\}

###### excluded_count \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_categoricalstatistics_excluded_count\}

_Default Value:_ `0`

###### expected_count \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_categoricalstatistics_expected_count\}

###### frequencies \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_categoricalstatistics_frequencies\}

###### mode \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_categoricalstatistics_mode\}

###### scorer_error_count \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_categoricalstatistics_scorer_error_count\}

###### task_error_count \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_categoricalstatistics_task_error_count\}

###### type \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_categoricalstatistics_type\}

_Default Value:_ `"categorical"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### values \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_categoricalstatistics_values\}

##### ScalarStatisticValue \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_categoricalstatistics_values_scalarstatisticvalue\}

A single scalar computed run-level statistic: its canonical id and numeric value.

``value`` is ``None`` when the statistic is not evaluable (e.g. a ``sum`` or percentile over an
empty numeric sample). A declared ``count`` is always evaluable and is ``0`` on an empty sample.

The ``type`` discriminator lets future result shapes (e.g. a categorical ``categories`` or a
``distribution``) join a union without overloading this model; consumers dispatch on ``type``.

###### id \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_categoricalstatistics_values_scalarstatisticvalue_id\}

###### sample_count \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_categoricalstatistics_values_scalarstatisticvalue_sample_count\}

###### type \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_categoricalstatistics_values_scalarstatisticvalue_type\}

_Default Value:_ `"scalar"`

###### value \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_categoricalstatistics_values_scalarstatisticvalue_value\}

##### UnsupportedStatistics \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_unsupportedstatistics\}

###### count \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_unsupportedstatistics_count\}

###### expected_count \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_unsupportedstatistics_expected_count\}

###### scorer_error_count \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_unsupportedstatistics_scorer_error_count\}

###### task_error_count \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_unsupportedstatistics_task_error_count\}

###### type \{#operation-compute_filtered_run_statistics_v2_v1_observability_evaluation_runs_v2_run_id_statistics_compute_post_responses_200_application-json_statistics_unsupportedstatistics_type\}

_Default Value:_ `"unsupported"`

### <b>GET</b> /v1/observability/evaluation-runs\_v2/\{run\_id\}/records/\{record\_id\} \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get\}

_Get a specific record from an evaluation run_

Get a specific record from an evaluation run

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.evaluations.records.get({
    runId: "4561f251-c638-4a33-8739-db876b032f73",
    recordId: "24b40e66-4e0d-4788-bb5a-df09239c7ba9",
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

    res = mistral.beta.observability.evaluations.records.get(run_id="4561f251-c638-4a33-8739-db876b032f73", record_id="24b40e66-4e0d-4788-bb5a-df09239c7ba9")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/evaluation-runs_v2/{run_id}/records/{record_id} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_parameters\}

###### run_id \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_parameters_run_id\}

###### record_id \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_parameters_record_id\}

#### Responses Examples \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "deleted_at": null,
  "id": "ipsum eiusmod",
  "input": null,
  "updated_at": "2025-10-07T20:56:01.974Z"
}
```

#### Responses \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses\}

200

Successful Response

###### created_at \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_created_at\}

###### dataset_record_id \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_dataset_record_id\}

###### deleted_at \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_deleted_at\}

###### id \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_id\}

###### input \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_input\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### output_record \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record\}

##### EvaluationRunOutputRecordV2 \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2\}

###### created_at \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_created_at\}

###### deleted_at \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_deleted_at\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### generations \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations\}

##### EvaluationRunGenerationV2 \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2\}

###### created_at \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_created_at\}

###### deleted_at \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_deleted_at\}

###### error \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_error\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal_results \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results\}

##### GoalResult \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results_goalresult\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### missing \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results_goalresult_missing\}

##### MissingGoalItem \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results_goalresult_missing_missinggoalitem\}

A goal that fails with no number to show: a run evaluator goal on a metric the scorer did not return,
or a goal whose statistic has no value and whose coverage is below its ``min_coverage``.

Kept out of ``results`` so ``GoalResultItem.actual`` stays a number for clients that require one.

###### message \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results_goalresult_missing_missinggoalitem_message\}

###### metric \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results_goalresult_missing_missinggoalitem_metric\}

###### operator \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results_goalresult_missing_missinggoalitem_operator\}

###### target \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results_goalresult_missing_missinggoalitem_target\}

###### target_max \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results_goalresult_missing_missinggoalitem_target_max\}

###### target_min \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results_goalresult_missing_missinggoalitem_target_min\}

###### passed \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results_goalresult_passed\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### results \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results_goalresult_results\}

##### GoalResultItem \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results_goalresult_results_goalresultitem\}

###### actual \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results_goalresult_results_goalresultitem_actual\}

###### coverage \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results_goalresult_results_goalresultitem_coverage\}

###### direction \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results_goalresult_results_goalresultitem_direction\}

###### metric \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results_goalresult_results_goalresultitem_metric\}

###### min_coverage \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results_goalresult_results_goalresultitem_min_coverage\}

###### operator \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results_goalresult_results_goalresultitem_operator\}

###### passed \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results_goalresult_results_goalresultitem_passed\}

###### target \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results_goalresult_results_goalresultitem_target\}

###### target_max \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results_goalresult_results_goalresultitem_target_max\}

###### target_min \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results_goalresult_results_goalresultitem_target_min\}

###### id \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_id\}

###### metadata_ \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_metadata_\}

###### output \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_output\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### scores \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_scores\}

##### EvaluationRunScoreV2 \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_scores_evaluationrunscorev2\}

###### created_at \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_scores_evaluationrunscorev2_created_at\}

###### deleted_at \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_scores_evaluationrunscorev2_deleted_at\}

###### error \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_scores_evaluationrunscorev2_error\}

###### id \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_scores_evaluationrunscorev2_id\}

###### metadata_ \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_scores_evaluationrunscorev2_metadata_\}

###### rationale \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_scores_evaluationrunscorev2_rationale\}

###### status \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_scores_evaluationrunscorev2_status\}

###### updated_at \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_scores_evaluationrunscorev2_updated_at\}

###### value \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_scores_evaluationrunscorev2_value\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### statistics \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics\}

##### NumericStatistics \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics\}

###### avg \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_avg\}

###### count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_count\}

_Default Value:_ `0`

###### expected_count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_expected_count\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### histogram \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_histogram\}

##### HistogramBin \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_histogram_histogrambin\}

One bin of a numeric evaluator's score histogram: the scores from ``start`` up to ``end``.

A bin includes ``start`` and excludes ``end``, except the last bin, which includes ``end``. The
first and last bins also count the scores below and above the range.

###### count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_histogram_histogrambin_count\}

###### end \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_histogram_histogrambin_end\}

###### start \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_histogram_histogrambin_start\}

###### max \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_max\}

###### min \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_min\}

###### sample_count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_sample_count\}

_Default Value:_ `0`

###### scorer_error_count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_scorer_error_count\}

###### std \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_std\}

###### std_error \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_std_error\}

###### task_error_count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_task_error_count\}

###### type \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_type\}

_Default Value:_ `"numeric"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### values \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_values\}

##### ScalarStatisticValue \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_values_scalarstatisticvalue\}

A single scalar computed run-level statistic: its canonical id and numeric value.

``value`` is ``None`` when the statistic is not evaluable (e.g. a ``sum`` or percentile over an
empty numeric sample). A declared ``count`` is always evaluable and is ``0`` on an empty sample.

The ``type`` discriminator lets future result shapes (e.g. a categorical ``categories`` or a
``distribution``) join a union without overloading this model; consumers dispatch on ``type``.

###### id \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_values_scalarstatisticvalue_id\}

###### sample_count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_values_scalarstatisticvalue_sample_count\}

###### type \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_values_scalarstatisticvalue_type\}

_Default Value:_ `"scalar"`

###### value \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_values_scalarstatisticvalue_value\}

##### CategoricalStatistics \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### confusion_matrix \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_confusion_matrix\}

A confusion matrix over ``(expected, predicted)`` label pairs.

``matrix[i][j]`` is the number of samples whose expected label is ``labels[i]`` and predicted
label is ``labels[j]``. It is the complete, aggregatable representation: precision/recall/f1 for
any class derive from it, and matrices from several runs merge by element-wise sum.

##### ConfusionMatrix \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_confusion_matrix_confusionmatrix\}

A confusion matrix over ``(expected, predicted)`` label pairs.

``matrix[i][j]`` is the number of samples whose expected label is ``labels[i]`` and predicted
label is ``labels[j]``. It is the complete, aggregatable representation: precision/recall/f1 for
any class derive from it, and matrices from several runs merge by element-wise sum.

###### labels \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_confusion_matrix_confusionmatrix_labels\}

###### matrix \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_confusion_matrix_confusionmatrix_matrix\}

###### count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_count\}

###### excluded_count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_excluded_count\}

_Default Value:_ `0`

###### expected_count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_expected_count\}

###### frequencies \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_frequencies\}

###### mode \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_mode\}

###### scorer_error_count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_scorer_error_count\}

###### task_error_count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_task_error_count\}

###### type \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_type\}

_Default Value:_ `"categorical"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### values \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_values\}

##### ScalarStatisticValue \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_values_scalarstatisticvalue\}

A single scalar computed run-level statistic: its canonical id and numeric value.

``value`` is ``None`` when the statistic is not evaluable (e.g. a ``sum`` or percentile over an
empty numeric sample). A declared ``count`` is always evaluable and is ``0`` on an empty sample.

The ``type`` discriminator lets future result shapes (e.g. a categorical ``categories`` or a
``distribution``) join a union without overloading this model; consumers dispatch on ``type``.

###### id \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_values_scalarstatisticvalue_id\}

###### sample_count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_values_scalarstatisticvalue_sample_count\}

###### type \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_values_scalarstatisticvalue_type\}

_Default Value:_ `"scalar"`

###### value \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_values_scalarstatisticvalue_value\}

##### UnsupportedStatistics \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_unsupportedstatistics\}

###### count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_unsupportedstatistics_count\}

###### expected_count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_unsupportedstatistics_expected_count\}

###### scorer_error_count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_unsupportedstatistics_scorer_error_count\}

###### task_error_count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_unsupportedstatistics_task_error_count\}

###### type \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_unsupportedstatistics_type\}

_Default Value:_ `"unsupported"`

###### status \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_status\}

###### updated_at \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_updated_at\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### goal_results \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_goal_results\}

##### GoalResult \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_goal_results_goalresult\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### missing \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_goal_results_goalresult_missing\}

##### MissingGoalItem \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_goal_results_goalresult_missing_missinggoalitem\}

A goal that fails with no number to show: a run evaluator goal on a metric the scorer did not return,
or a goal whose statistic has no value and whose coverage is below its ``min_coverage``.

Kept out of ``results`` so ``GoalResultItem.actual`` stays a number for clients that require one.

###### message \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_goal_results_goalresult_missing_missinggoalitem_message\}

###### metric \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_goal_results_goalresult_missing_missinggoalitem_metric\}

###### operator \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_goal_results_goalresult_missing_missinggoalitem_operator\}

###### target \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_goal_results_goalresult_missing_missinggoalitem_target\}

###### target_max \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_goal_results_goalresult_missing_missinggoalitem_target_max\}

###### target_min \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_goal_results_goalresult_missing_missinggoalitem_target_min\}

###### passed \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_goal_results_goalresult_passed\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### results \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_goal_results_goalresult_results\}

##### GoalResultItem \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_goal_results_goalresult_results_goalresultitem\}

###### actual \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_goal_results_goalresult_results_goalresultitem_actual\}

###### coverage \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_goal_results_goalresult_results_goalresultitem_coverage\}

###### direction \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_goal_results_goalresult_results_goalresultitem_direction\}

###### metric \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_goal_results_goalresult_results_goalresultitem_metric\}

###### min_coverage \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_goal_results_goalresult_results_goalresultitem_min_coverage\}

###### operator \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_goal_results_goalresult_results_goalresultitem_operator\}

###### passed \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_goal_results_goalresult_results_goalresultitem_passed\}

###### target \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_goal_results_goalresult_results_goalresultitem_target\}

###### target_max \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_goal_results_goalresult_results_goalresultitem_target_max\}

###### target_min \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_goal_results_goalresult_results_goalresultitem_target_min\}

###### id \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_id\}

###### metadata_ \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_metadata_\}

###### record_info \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_record_info\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### statistics \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics\}

##### NumericStatistics \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics\}

###### avg \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_avg\}

###### count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_count\}

_Default Value:_ `0`

###### expected_count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_expected_count\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### histogram \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_histogram\}

##### HistogramBin \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_histogram_histogrambin\}

One bin of a numeric evaluator's score histogram: the scores from ``start`` up to ``end``.

A bin includes ``start`` and excludes ``end``, except the last bin, which includes ``end``. The
first and last bins also count the scores below and above the range.

###### count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_histogram_histogrambin_count\}

###### end \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_histogram_histogrambin_end\}

###### start \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_histogram_histogrambin_start\}

###### max \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_max\}

###### min \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_min\}

###### sample_count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_sample_count\}

_Default Value:_ `0`

###### scorer_error_count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_scorer_error_count\}

###### std \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_std\}

###### std_error \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_std_error\}

###### task_error_count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_task_error_count\}

###### type \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_type\}

_Default Value:_ `"numeric"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### values \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_values\}

##### ScalarStatisticValue \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_values_scalarstatisticvalue\}

A single scalar computed run-level statistic: its canonical id and numeric value.

``value`` is ``None`` when the statistic is not evaluable (e.g. a ``sum`` or percentile over an
empty numeric sample). A declared ``count`` is always evaluable and is ``0`` on an empty sample.

The ``type`` discriminator lets future result shapes (e.g. a categorical ``categories`` or a
``distribution``) join a union without overloading this model; consumers dispatch on ``type``.

###### id \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_values_scalarstatisticvalue_id\}

###### sample_count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_values_scalarstatisticvalue_sample_count\}

###### type \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_values_scalarstatisticvalue_type\}

_Default Value:_ `"scalar"`

###### value \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_values_scalarstatisticvalue_value\}

##### CategoricalStatistics \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### confusion_matrix \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_confusion_matrix\}

A confusion matrix over ``(expected, predicted)`` label pairs.

``matrix[i][j]`` is the number of samples whose expected label is ``labels[i]`` and predicted
label is ``labels[j]``. It is the complete, aggregatable representation: precision/recall/f1 for
any class derive from it, and matrices from several runs merge by element-wise sum.

##### ConfusionMatrix \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_confusion_matrix_confusionmatrix\}

A confusion matrix over ``(expected, predicted)`` label pairs.

``matrix[i][j]`` is the number of samples whose expected label is ``labels[i]`` and predicted
label is ``labels[j]``. It is the complete, aggregatable representation: precision/recall/f1 for
any class derive from it, and matrices from several runs merge by element-wise sum.

###### labels \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_confusion_matrix_confusionmatrix_labels\}

###### matrix \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_confusion_matrix_confusionmatrix_matrix\}

###### count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_count\}

###### excluded_count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_excluded_count\}

_Default Value:_ `0`

###### expected_count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_expected_count\}

###### frequencies \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_frequencies\}

###### mode \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_mode\}

###### scorer_error_count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_scorer_error_count\}

###### task_error_count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_task_error_count\}

###### type \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_type\}

_Default Value:_ `"categorical"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### values \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_values\}

##### ScalarStatisticValue \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_values_scalarstatisticvalue\}

A single scalar computed run-level statistic: its canonical id and numeric value.

``value`` is ``None`` when the statistic is not evaluable (e.g. a ``sum`` or percentile over an
empty numeric sample). A declared ``count`` is always evaluable and is ``0`` on an empty sample.

The ``type`` discriminator lets future result shapes (e.g. a categorical ``categories`` or a
``distribution``) join a union without overloading this model; consumers dispatch on ``type``.

###### id \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_values_scalarstatisticvalue_id\}

###### sample_count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_values_scalarstatisticvalue_sample_count\}

###### type \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_values_scalarstatisticvalue_type\}

_Default Value:_ `"scalar"`

###### value \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_values_scalarstatisticvalue_value\}

##### UnsupportedStatistics \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_unsupportedstatistics\}

###### count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_unsupportedstatistics_count\}

###### expected_count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_unsupportedstatistics_expected_count\}

###### scorer_error_count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_unsupportedstatistics_scorer_error_count\}

###### task_error_count \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_unsupportedstatistics_task_error_count\}

###### type \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_statistics_unsupportedstatistics_type\}

_Default Value:_ `"unsupported"`

###### updated_at \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_output_record_evaluationrunoutputrecordv2_updated_at\}

###### updated_at \{#operation-get_evaluation_run_record_v2_v1_observability_evaluation_runs_v2_run_id_records_record_id_get_responses_200_application-json_updated_at\}

### <b>POST</b> /v1/observability/evaluation-runs\_v2/\{run\_id\}/records/search \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post\}

_Search records for an evaluation run with content filters_

Search records for an evaluation run with content filters

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.evaluations.records.search({
    runId: "3ec2a158-4bb7-4020-8a52-0f64a2745094",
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

    res = mistral.beta.observability.evaluations.records.search(run_id="3ec2a158-4bb7-4020-8a52-0f64a2745094", page_size=50, page=1)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/evaluation-runs_v2/{run_id}/records/search \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d 'null'
```

#### Parameters \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_parameters\}

###### run_id \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_parameters_run_id\}

###### page_size \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_parameters_page_size\}

###### page \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_parameters_page\}

#### Request Example \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request-examples\}

```json
null
```

#### Request Body \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request\}

<FrontMatterDisplayType
/>

##### EvaluationRunRecordFilterInput \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal_filters \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_goal_filters\}

##### GoalStatusFilterGroup \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_goal_filters_goalstatusfiltergroup\}

###### combinator \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_goal_filters_goalstatusfiltergroup_combinator\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filters \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_goal_filters_goalstatusfiltergroup_filters\}

##### GoalStatusFilter \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_goal_filters_goalstatusfiltergroup_filters_goalstatusfilter\}

###### evaluator_name \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_goal_filters_goalstatusfiltergroup_filters_goalstatusfilter_evaluator_name\}

###### values \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_goal_filters_goalstatusfiltergroup_filters_goalstatusfilter_values\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### input_filters \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_input_filters\}

##### ContentSearchFilterGroup \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_input_filters_contentsearchfiltergroup\}

###### combinator \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_input_filters_contentsearchfiltergroup_combinator\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filters \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_input_filters_contentsearchfiltergroup_filters\}

##### ContentSearchFilter \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_input_filters_contentsearchfiltergroup_filters_contentsearchfilter\}

###### operator \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_input_filters_contentsearchfiltergroup_filters_contentsearchfilter_operator\}

###### path \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_input_filters_contentsearchfiltergroup_filters_contentsearchfilter_path\}

###### value \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_input_filters_contentsearchfiltergroup_filters_contentsearchfilter_value\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### output_filters \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_output_filters\}

##### ContentSearchFilterGroup \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_output_filters_contentsearchfiltergroup\}

###### combinator \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_output_filters_contentsearchfiltergroup_combinator\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filters \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_output_filters_contentsearchfiltergroup_filters\}

##### ContentSearchFilter \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_output_filters_contentsearchfiltergroup_filters_contentsearchfilter\}

###### operator \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_output_filters_contentsearchfiltergroup_filters_contentsearchfilter_operator\}

###### path \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_output_filters_contentsearchfiltergroup_filters_contentsearchfilter_path\}

###### value \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_output_filters_contentsearchfiltergroup_filters_contentsearchfilter_value\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### score_filters \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_score_filters\}

##### ScoreFilterGroup \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_score_filters_scorefiltergroup\}

###### combinator \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_score_filters_scorefiltergroup_combinator\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filters \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_score_filters_scorefiltergroup_filters\}

##### ScoreFilter \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_score_filters_scorefiltergroup_filters_scorefilter\}

###### evaluator_name \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_score_filters_scorefiltergroup_filters_scorefilter_evaluator_name\}

###### metric \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_score_filters_scorefiltergroup_filters_scorefilter_metric\}

###### operator \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_score_filters_scorefiltergroup_filters_scorefilter_operator\}

###### value \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_score_filters_scorefiltergroup_filters_scorefilter_value\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### sort \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_sort\}

##### FieldSortInput \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_sort_fieldsortinput\}

###### direction \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_sort_fieldsortinput_direction\}

###### field \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_sort_fieldsortinput_field\}

###### kind \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_sort_fieldsortinput_kind\}

_Default Value:_ `"field"`

##### ScoreSortInput \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_sort_scoresortinput\}

###### direction \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_sort_scoresortinput_direction\}

###### evaluator_name \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_sort_scoresortinput_evaluator_name\}

###### kind \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_sort_scoresortinput_kind\}

_Default Value:_ `"score"`

###### metric \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_request_evaluationrunrecordfilterinput_sort_scoresortinput_metric\}

_Default Value:_ `"avg"`

#### Responses Examples \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses-examples\}

200

```json
{
  "records": {
    "count": 87
  }
}
```

#### Responses \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### records \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records\}

##### PaginatedResultEvaluationRunRecordV2Response \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response\}

###### count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_count\}

###### next \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_next\}

###### previous \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_previous\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### results \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results\}

##### EvaluationRunRecordV2Response \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response\}

###### created_at \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_created_at\}

###### dataset_record_id \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_dataset_record_id\}

###### deleted_at \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_deleted_at\}

###### id \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_id\}

###### input \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_input\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### output_record \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record\}

##### EvaluationRunOutputRecordV2 \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2\}

###### created_at \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_created_at\}

###### deleted_at \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_deleted_at\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### generations \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations\}

##### EvaluationRunGenerationV2 \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2\}

###### created_at \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_created_at\}

###### deleted_at \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_deleted_at\}

###### error \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_error\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal_results \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results\}

##### GoalResult \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results_goalresult\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### missing \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results_goalresult_missing\}

##### MissingGoalItem \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results_goalresult_missing_missinggoalitem\}

A goal that fails with no number to show: a run evaluator goal on a metric the scorer did not return,
or a goal whose statistic has no value and whose coverage is below its ``min_coverage``.

Kept out of ``results`` so ``GoalResultItem.actual`` stays a number for clients that require one.

###### message \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results_goalresult_missing_missinggoalitem_message\}

###### metric \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results_goalresult_missing_missinggoalitem_metric\}

###### operator \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results_goalresult_missing_missinggoalitem_operator\}

###### target \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results_goalresult_missing_missinggoalitem_target\}

###### target_max \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results_goalresult_missing_missinggoalitem_target_max\}

###### target_min \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results_goalresult_missing_missinggoalitem_target_min\}

###### passed \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_goal_results_goalresult_passed\}

###### id \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_id\}

###### metadata_ \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_metadata_\}

###### output \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_output\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### scores \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_scores\}

##### EvaluationRunScoreV2 \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_scores_evaluationrunscorev2\}

###### created_at \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_scores_evaluationrunscorev2_created_at\}

###### deleted_at \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_scores_evaluationrunscorev2_deleted_at\}

###### error \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_scores_evaluationrunscorev2_error\}

###### id \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_scores_evaluationrunscorev2_id\}

###### metadata_ \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_scores_evaluationrunscorev2_metadata_\}

###### rationale \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_scores_evaluationrunscorev2_rationale\}

###### status \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_scores_evaluationrunscorev2_status\}

###### updated_at \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_scores_evaluationrunscorev2_updated_at\}

###### value \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_scores_evaluationrunscorev2_value\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### statistics \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics\}

##### NumericStatistics \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics\}

###### avg \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_avg\}

###### count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_count\}

_Default Value:_ `0`

###### expected_count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_expected_count\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### histogram \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_histogram\}

##### HistogramBin \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_histogram_histogrambin\}

One bin of a numeric evaluator's score histogram: the scores from ``start`` up to ``end``.

A bin includes ``start`` and excludes ``end``, except the last bin, which includes ``end``. The
first and last bins also count the scores below and above the range.

###### count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_histogram_histogrambin_count\}

###### end \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_histogram_histogrambin_end\}

###### start \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_histogram_histogrambin_start\}

###### max \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_max\}

###### min \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_min\}

###### sample_count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_sample_count\}

_Default Value:_ `0`

###### scorer_error_count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_scorer_error_count\}

###### std \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_std\}

###### std_error \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_std_error\}

###### task_error_count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_task_error_count\}

###### type \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_type\}

_Default Value:_ `"numeric"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### values \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_values\}

##### ScalarStatisticValue \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_values_scalarstatisticvalue\}

A single scalar computed run-level statistic: its canonical id and numeric value.

``value`` is ``None`` when the statistic is not evaluable (e.g. a ``sum`` or percentile over an
empty numeric sample). A declared ``count`` is always evaluable and is ``0`` on an empty sample.

The ``type`` discriminator lets future result shapes (e.g. a categorical ``categories`` or a
``distribution``) join a union without overloading this model; consumers dispatch on ``type``.

###### id \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_values_scalarstatisticvalue_id\}

###### sample_count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_values_scalarstatisticvalue_sample_count\}

###### type \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_values_scalarstatisticvalue_type\}

_Default Value:_ `"scalar"`

###### value \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_numericstatistics_values_scalarstatisticvalue_value\}

##### CategoricalStatistics \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### confusion_matrix \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_confusion_matrix\}

A confusion matrix over ``(expected, predicted)`` label pairs.

``matrix[i][j]`` is the number of samples whose expected label is ``labels[i]`` and predicted
label is ``labels[j]``. It is the complete, aggregatable representation: precision/recall/f1 for
any class derive from it, and matrices from several runs merge by element-wise sum.

##### ConfusionMatrix \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_confusion_matrix_confusionmatrix\}

A confusion matrix over ``(expected, predicted)`` label pairs.

``matrix[i][j]`` is the number of samples whose expected label is ``labels[i]`` and predicted
label is ``labels[j]``. It is the complete, aggregatable representation: precision/recall/f1 for
any class derive from it, and matrices from several runs merge by element-wise sum.

###### labels \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_confusion_matrix_confusionmatrix_labels\}

###### matrix \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_confusion_matrix_confusionmatrix_matrix\}

###### count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_count\}

###### excluded_count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_excluded_count\}

_Default Value:_ `0`

###### expected_count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_expected_count\}

###### frequencies \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_frequencies\}

###### mode \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_mode\}

###### scorer_error_count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_scorer_error_count\}

###### task_error_count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_task_error_count\}

###### type \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_type\}

_Default Value:_ `"categorical"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### values \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_values\}

##### ScalarStatisticValue \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_values_scalarstatisticvalue\}

A single scalar computed run-level statistic: its canonical id and numeric value.

``value`` is ``None`` when the statistic is not evaluable (e.g. a ``sum`` or percentile over an
empty numeric sample). A declared ``count`` is always evaluable and is ``0`` on an empty sample.

The ``type`` discriminator lets future result shapes (e.g. a categorical ``categories`` or a
``distribution``) join a union without overloading this model; consumers dispatch on ``type``.

###### id \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_values_scalarstatisticvalue_id\}

###### sample_count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_values_scalarstatisticvalue_sample_count\}

###### type \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_values_scalarstatisticvalue_type\}

_Default Value:_ `"scalar"`

###### value \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_categoricalstatistics_values_scalarstatisticvalue_value\}

##### UnsupportedStatistics \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_unsupportedstatistics\}

###### count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_unsupportedstatistics_count\}

###### expected_count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_unsupportedstatistics_expected_count\}

###### scorer_error_count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_unsupportedstatistics_scorer_error_count\}

###### task_error_count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_unsupportedstatistics_task_error_count\}

###### type \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_statistics_unsupportedstatistics_type\}

_Default Value:_ `"unsupported"`

###### status \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_status\}

###### updated_at \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_generations_evaluationrungenerationv2_updated_at\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal_results \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_goal_results\}

##### GoalResult \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_goal_results_goalresult\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### missing \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_goal_results_goalresult_missing\}

##### MissingGoalItem \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_goal_results_goalresult_missing_missinggoalitem\}

A goal that fails with no number to show: a run evaluator goal on a metric the scorer did not return,
or a goal whose statistic has no value and whose coverage is below its ``min_coverage``.

Kept out of ``results`` so ``GoalResultItem.actual`` stays a number for clients that require one.

###### message \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_goal_results_goalresult_missing_missinggoalitem_message\}

###### metric \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_goal_results_goalresult_missing_missinggoalitem_metric\}

###### operator \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_goal_results_goalresult_missing_missinggoalitem_operator\}

###### target \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_goal_results_goalresult_missing_missinggoalitem_target\}

###### target_max \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_goal_results_goalresult_missing_missinggoalitem_target_max\}

###### target_min \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_goal_results_goalresult_missing_missinggoalitem_target_min\}

###### passed \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_goal_results_goalresult_passed\}

###### id \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_id\}

###### metadata_ \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_metadata_\}

###### record_info \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_record_info\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### statistics \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics\}

##### NumericStatistics \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics\}

###### avg \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_avg\}

###### count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_count\}

_Default Value:_ `0`

###### expected_count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_expected_count\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### histogram \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_histogram\}

##### HistogramBin \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_histogram_histogrambin\}

One bin of a numeric evaluator's score histogram: the scores from ``start`` up to ``end``.

A bin includes ``start`` and excludes ``end``, except the last bin, which includes ``end``. The
first and last bins also count the scores below and above the range.

###### count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_histogram_histogrambin_count\}

###### end \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_histogram_histogrambin_end\}

###### start \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_histogram_histogrambin_start\}

###### max \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_max\}

###### min \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_min\}

###### sample_count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_sample_count\}

_Default Value:_ `0`

###### scorer_error_count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_scorer_error_count\}

###### std \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_std\}

###### std_error \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_std_error\}

###### task_error_count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_task_error_count\}

###### type \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_type\}

_Default Value:_ `"numeric"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### values \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_values\}

##### ScalarStatisticValue \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_values_scalarstatisticvalue\}

A single scalar computed run-level statistic: its canonical id and numeric value.

``value`` is ``None`` when the statistic is not evaluable (e.g. a ``sum`` or percentile over an
empty numeric sample). A declared ``count`` is always evaluable and is ``0`` on an empty sample.

The ``type`` discriminator lets future result shapes (e.g. a categorical ``categories`` or a
``distribution``) join a union without overloading this model; consumers dispatch on ``type``.

###### id \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_values_scalarstatisticvalue_id\}

###### sample_count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_values_scalarstatisticvalue_sample_count\}

###### type \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_values_scalarstatisticvalue_type\}

_Default Value:_ `"scalar"`

###### value \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_numericstatistics_values_scalarstatisticvalue_value\}

##### CategoricalStatistics \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### confusion_matrix \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_confusion_matrix\}

A confusion matrix over ``(expected, predicted)`` label pairs.

``matrix[i][j]`` is the number of samples whose expected label is ``labels[i]`` and predicted
label is ``labels[j]``. It is the complete, aggregatable representation: precision/recall/f1 for
any class derive from it, and matrices from several runs merge by element-wise sum.

##### ConfusionMatrix \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_confusion_matrix_confusionmatrix\}

A confusion matrix over ``(expected, predicted)`` label pairs.

``matrix[i][j]`` is the number of samples whose expected label is ``labels[i]`` and predicted
label is ``labels[j]``. It is the complete, aggregatable representation: precision/recall/f1 for
any class derive from it, and matrices from several runs merge by element-wise sum.

###### labels \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_confusion_matrix_confusionmatrix_labels\}

###### matrix \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_confusion_matrix_confusionmatrix_matrix\}

###### count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_count\}

###### excluded_count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_excluded_count\}

_Default Value:_ `0`

###### expected_count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_expected_count\}

###### frequencies \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_frequencies\}

###### mode \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_mode\}

###### scorer_error_count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_scorer_error_count\}

###### task_error_count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_task_error_count\}

###### type \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_type\}

_Default Value:_ `"categorical"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### values \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_values\}

##### ScalarStatisticValue \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_values_scalarstatisticvalue\}

A single scalar computed run-level statistic: its canonical id and numeric value.

``value`` is ``None`` when the statistic is not evaluable (e.g. a ``sum`` or percentile over an
empty numeric sample). A declared ``count`` is always evaluable and is ``0`` on an empty sample.

The ``type`` discriminator lets future result shapes (e.g. a categorical ``categories`` or a
``distribution``) join a union without overloading this model; consumers dispatch on ``type``.

###### id \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_values_scalarstatisticvalue_id\}

###### sample_count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_values_scalarstatisticvalue_sample_count\}

###### type \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_values_scalarstatisticvalue_type\}

_Default Value:_ `"scalar"`

###### value \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_categoricalstatistics_values_scalarstatisticvalue_value\}

##### UnsupportedStatistics \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_unsupportedstatistics\}

###### count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_unsupportedstatistics_count\}

###### expected_count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_unsupportedstatistics_expected_count\}

###### scorer_error_count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_unsupportedstatistics_scorer_error_count\}

###### task_error_count \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_unsupportedstatistics_task_error_count\}

###### type \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_statistics_unsupportedstatistics_type\}

_Default Value:_ `"unsupported"`

###### updated_at \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_output_record_evaluationrunoutputrecordv2_updated_at\}

###### updated_at \{#operation-search_evaluation_run_records_v2_v1_observability_evaluation_runs_v2_run_id_records_search_post_responses_200_application-json_records_paginatedresultevaluationrunrecordv2response_results_evaluationrunrecordv2response_updated_at\}

### <b>GET</b> /v1/observability/optimizations \{#operation-list_optimizations_v1_observability_optimizations_get\}

_List optimizations with optional filters_

List optimizations with optional filters

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.evaluations.optimizations.list({});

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

    res = mistral.beta.observability.evaluations.optimizations.list(page_size=50, page=1)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/optimizations \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-list_optimizations_v1_observability_optimizations_get_parameters\}

###### project \{#operation-list_optimizations_v1_observability_optimizations_get_parameters_project\}

Filter by project slug

###### evaluation \{#operation-list_optimizations_v1_observability_optimizations_get_parameters_evaluation\}

Filter by evaluation slug

###### status \{#operation-list_optimizations_v1_observability_optimizations_get_parameters_status\}

Filter by lifecycle status

###### algorithm \{#operation-list_optimizations_v1_observability_optimizations_get_parameters_algorithm\}

Filter by algorithm

###### tags \{#operation-list_optimizations_v1_observability_optimizations_get_parameters_tags\}

Filter by tags

###### page_size \{#operation-list_optimizations_v1_observability_optimizations_get_parameters_page_size\}

###### page \{#operation-list_optimizations_v1_observability_optimizations_get_parameters_page\}

#### Responses Examples \{#operation-list_optimizations_v1_observability_optimizations_get_responses-examples\}

200

```json
{
  "optimizations": {
    "count": 87
  }
}
```

#### Responses \{#operation-list_optimizations_v1_observability_optimizations_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### optimizations \{#operation-list_optimizations_v1_observability_optimizations_get_responses_200_application-json_optimizations\}

##### PaginatedResultOptimization \{#operation-list_optimizations_v1_observability_optimizations_get_responses_200_application-json_optimizations_paginatedresultoptimization\}

###### count \{#operation-list_optimizations_v1_observability_optimizations_get_responses_200_application-json_optimizations_paginatedresultoptimization_count\}

###### next \{#operation-list_optimizations_v1_observability_optimizations_get_responses_200_application-json_optimizations_paginatedresultoptimization_next\}

###### previous \{#operation-list_optimizations_v1_observability_optimizations_get_responses_200_application-json_optimizations_paginatedresultoptimization_previous\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### results \{#operation-list_optimizations_v1_observability_optimizations_get_responses_200_application-json_optimizations_paginatedresultoptimization_results\}

##### Optimization \{#operation-list_optimizations_v1_observability_optimizations_get_responses_200_application-json_optimizations_paginatedresultoptimization_results_optimization\}

###### algorithm \{#operation-list_optimizations_v1_observability_optimizations_get_responses_200_application-json_optimizations_paginatedresultoptimization_results_optimization_algorithm\}

###### config \{#operation-list_optimizations_v1_observability_optimizations_get_responses_200_application-json_optimizations_paginatedresultoptimization_results_optimization_config\}

###### created_at \{#operation-list_optimizations_v1_observability_optimizations_get_responses_200_application-json_optimizations_paginatedresultoptimization_results_optimization_created_at\}

###### creator_id \{#operation-list_optimizations_v1_observability_optimizations_get_responses_200_application-json_optimizations_paginatedresultoptimization_results_optimization_creator_id\}

###### creator_type \{#operation-list_optimizations_v1_observability_optimizations_get_responses_200_application-json_optimizations_paginatedresultoptimization_results_optimization_creator_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### deleted_at \{#operation-list_optimizations_v1_observability_optimizations_get_responses_200_application-json_optimizations_paginatedresultoptimization_results_optimization_deleted_at\}

###### description \{#operation-list_optimizations_v1_observability_optimizations_get_responses_200_application-json_optimizations_paginatedresultoptimization_results_optimization_description\}

###### evaluation_id \{#operation-list_optimizations_v1_observability_optimizations_get_responses_200_application-json_optimizations_paginatedresultoptimization_results_optimization_evaluation_id\}

###### id \{#operation-list_optimizations_v1_observability_optimizations_get_responses_200_application-json_optimizations_paginatedresultoptimization_results_optimization_id\}

###### name \{#operation-list_optimizations_v1_observability_optimizations_get_responses_200_application-json_optimizations_paginatedresultoptimization_results_optimization_name\}

###### objective_spec \{#operation-list_optimizations_v1_observability_optimizations_get_responses_200_application-json_optimizations_paginatedresultoptimization_results_optimization_objective_spec\}

###### outcome \{#operation-list_optimizations_v1_observability_optimizations_get_responses_200_application-json_optimizations_paginatedresultoptimization_results_optimization_outcome\}

###### project_id \{#operation-list_optimizations_v1_observability_optimizations_get_responses_200_application-json_optimizations_paginatedresultoptimization_results_optimization_project_id\}

###### source \{#operation-list_optimizations_v1_observability_optimizations_get_responses_200_application-json_optimizations_paginatedresultoptimization_results_optimization_source\}

###### status \{#operation-list_optimizations_v1_observability_optimizations_get_responses_200_application-json_optimizations_paginatedresultoptimization_results_optimization_status\}

###### steer \{#operation-list_optimizations_v1_observability_optimizations_get_responses_200_application-json_optimizations_paginatedresultoptimization_results_optimization_steer\}

###### tags \{#operation-list_optimizations_v1_observability_optimizations_get_responses_200_application-json_optimizations_paginatedresultoptimization_results_optimization_tags\}

###### updated_at \{#operation-list_optimizations_v1_observability_optimizations_get_responses_200_application-json_optimizations_paginatedresultoptimization_results_optimization_updated_at\}

###### workflow_execution_id \{#operation-list_optimizations_v1_observability_optimizations_get_responses_200_application-json_optimizations_paginatedresultoptimization_results_optimization_workflow_execution_id\}

###### workflow_run_id \{#operation-list_optimizations_v1_observability_optimizations_get_responses_200_application-json_optimizations_paginatedresultoptimization_results_optimization_workflow_run_id\}

### <b>GET</b> /v1/observability/optimizations/\{optimization\_id\} \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get\}

_Get an optimization by id (with its anchored evaluation + project)_

Get an optimization by id (with its anchored evaluation + project)

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.evaluations.optimizations.get({
    optimizationId: "fd7cc96b-0c32-4b79-b7e4-63786d9dcfea",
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

    res = mistral.beta.observability.evaluations.optimizations.get(optimization_id="fd7cc96b-0c32-4b79-b7e4-63786d9dcfea")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/optimizations/{optimization_id} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_parameters\}

###### optimization_id \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_parameters_optimization_id\}

#### Responses Examples \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses-examples\}

200

```json
{
  "algorithm": "ipsum eiusmod",
  "created_at": "2025-10-07T20:56:01.974Z",
  "creator_id": "consequat do",
  "deleted_at": null,
  "id": "reprehenderit ut dolore",
  "name": "occaecat dolor sit",
  "project_id": "nostrud",
  "source": "aute aliqua aute commodo",
  "status": "irure",
  "updated_at": "2025-10-07T20:56:01.974Z"
}
```

#### Responses \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses\}

200

Successful Response

###### algorithm \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses_200_application-json_algorithm\}

###### config \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses_200_application-json_config\}

###### created_at \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses_200_application-json_created_at\}

###### creator_id \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses_200_application-json_creator_id\}

###### creator_type \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses_200_application-json_creator_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### deleted_at \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses_200_application-json_deleted_at\}

###### description \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses_200_application-json_description\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### evaluation \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses_200_application-json_evaluation\}

##### OptimizationReference \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses_200_application-json_evaluation_optimizationreference\}

###### id \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses_200_application-json_evaluation_optimizationreference_id\}

###### name \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses_200_application-json_evaluation_optimizationreference_name\}

###### slug \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses_200_application-json_evaluation_optimizationreference_slug\}

###### evaluation_id \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses_200_application-json_evaluation_id\}

###### id \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses_200_application-json_id\}

###### name \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses_200_application-json_name\}

###### objective_spec \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses_200_application-json_objective_spec\}

###### outcome \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses_200_application-json_outcome\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### project \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses_200_application-json_project\}

##### OptimizationReference \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses_200_application-json_project_optimizationreference\}

###### id \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses_200_application-json_project_optimizationreference_id\}

###### name \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses_200_application-json_project_optimizationreference_name\}

###### slug \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses_200_application-json_project_optimizationreference_slug\}

###### project_id \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses_200_application-json_project_id\}

###### source \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses_200_application-json_source\}

###### status \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses_200_application-json_status\}

###### steer \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses_200_application-json_steer\}

###### tags \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses_200_application-json_tags\}

###### updated_at \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses_200_application-json_updated_at\}

###### workflow_execution_id \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses_200_application-json_workflow_execution_id\}

###### workflow_run_id \{#operation-get_optimization_v1_observability_optimizations_optimization_id_get_responses_200_application-json_workflow_run_id\}

### <b>GET</b> /v1/observability/optimizations/\{optimization\_id\}/trials \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get\}

_List an optimization's trials with their observation runs (paginated)_

List an optimization's trials with their observation runs (paginated)

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.observability.evaluations.optimizations.listTrials({
    optimizationId: "54622d5d-6e77-4a86-9908-87b1f8f16424",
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

    res = mistral.beta.observability.evaluations.optimizations.list_trials(optimization_id="54622d5d-6e77-4a86-9908-87b1f8f16424", page_size=50, page=1)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/observability/optimizations/{optimization_id}/trials \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_parameters\}

###### optimization_id \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_parameters_optimization_id\}

###### page_size \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_parameters_page_size\}

###### page \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_parameters_page\}

#### Responses Examples \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses-examples\}

200

```json
{
  "trials": {
    "count": 87
  }
}
```

#### Responses \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### trials \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials\}

##### PaginatedResultOptimizationTrialWithObservations \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations\}

###### count \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_count\}

###### next \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_next\}

###### previous \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_previous\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### results \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results\}

##### OptimizationTrialWithObservations \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations\}

###### algorithm_trial_key \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_algorithm_trial_key\}

###### created_at \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_created_at\}

###### deleted_at \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_deleted_at\}

###### hypothesis \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_hypothesis\}

###### id \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_id\}

###### metadata_ \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_metadata_\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### observations \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations\}

##### OptimizationTrialObservation \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation\}

###### metadata \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_metadata\}

###### observation_type \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_observation_type\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### run \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run\}

##### EvaluationRunV2Response \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response\}

###### created_at \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_created_at\}

###### creator_id \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_creator_id\}

###### creator_type \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_creator_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### dataset_id \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_dataset_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### dataset_query \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_dataset_query\}

The part of its dataset a run evaluated: a `split`, a range (`offset`, `limit`), both (a range
within the split), or a list of `record_ids`.

Null on a run that covers the whole dataset, or that has no dataset.

##### DatasetQuery \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_dataset_query_datasetquery\}

The part of its dataset a run evaluated: a `split`, a range (`offset`, `limit`), both (a range
within the split), or a list of `record_ids`.

Null on a run that covers the whole dataset, or that has no dataset.

###### dataset_record_count \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_dataset_query_datasetquery_dataset_record_count\}

Range or split selection: records in the dataset when the run started. Set by the server.

###### limit \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_dataset_query_datasetquery_limit\}

Range selection: most records selected from `offset`. Null means up to the end of the dataset.

###### offset \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_dataset_query_datasetquery_offset\}

Range selection: index of the first record, in the order the dataset lists its records (within the split when there is one).

###### record_ids \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_dataset_query_datasetquery_record_ids\}

Record selection: the dataset records the run evaluated, in the order it evaluated them.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### split \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_dataset_query_datasetquery_split\}

The split a run evaluated: the records whose label at `path` equals `key`.

##### DatasetQuerySplit \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_dataset_query_datasetquery_split_datasetquerysplit\}

The split a run evaluated: the records whose label at `path` equals `key`.

###### key \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_dataset_query_datasetquery_split_datasetquerysplit_key\}

The split the selected records carry as their label, e.g. `test`.

###### path \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_dataset_query_datasetquery_split_datasetquerysplit_path\}

Where the label is read in each record: `payload` or `properties`, then the nested keys.

_Default Value:_ `"properties.split"`

###### record_count \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_dataset_query_datasetquery_split_datasetquerysplit_record_count\}

Records in the split when the run started. Set by the server.

###### deleted_at \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_deleted_at\}

###### description \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_description\}

###### evaluation_id \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluation_id\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### evaluators \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators\}

##### EvaluatorV2 \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### aggregate_goal \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_aggregate_goal\}

##### GoalSpec \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_aggregate_goal_goalspec\}

###### max \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_aggregate_goal_goalspec_max\}

###### metric \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_aggregate_goal_goalspec_metric\}

###### min \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_aggregate_goal_goalspec_min\}

###### min_coverage \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_aggregate_goal_goalspec_min_coverage\}

###### operator \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_aggregate_goal_goalspec_operator\}

###### value \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_aggregate_goal_goalspec_value\}

###### values \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_aggregate_goal_goalspec_values\}

###### created_at \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_created_at\}

###### deleted_at \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_deleted_at\}

###### description \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_description\}

###### direction \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_direction\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### display \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_display\}

##### DisplaySpec \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_display_displayspec\}

How the UI renders an evaluator's numeric values (scores, score-scale statistics, goal thresholds).

Display only: stored values and computed statistics never change. ``percent`` reads the value as a
fraction (0.63 renders as 63%), ``integer`` rounds it, ``number`` renders ``decimals`` decimals.
``unit`` is a free suffix ("s", "ms", "chars"), not allowed with ``percent`` (its ``%`` is the unit).
All fields unset = the default rendering.

``metric`` (run evaluators only) names the run evaluator metric this format applies to. Without it, the
spec formats the main value and is the default format of every metric.

###### decimals \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_display_displayspec_decimals\}

###### format \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_display_displayspec_format\}

How an evaluator's numeric values render: ``percent``, ``integer`` or ``number``.

###### metric \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_display_displayspec_metric\}

###### unit \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_display_displayspec_unit\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_goal\}

##### GoalSpec \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_goal_goalspec\}

###### max \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_goal_goalspec_max\}

###### metric \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_goal_goalspec_metric\}

###### min \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_goal_goalspec_min\}

###### min_coverage \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_goal_goalspec_min_coverage\}

###### operator \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_goal_goalspec_operator\}

###### value \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_goal_goalspec_value\}

###### values \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_goal_goalspec_values\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goals \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_goals\}

##### GoalSpec \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_goals_goalspec\}

###### max \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_goals_goalspec_max\}

###### metric \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_goals_goalspec_metric\}

###### min \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_goals_goalspec_min\}

###### min_coverage \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_goals_goalspec_min_coverage\}

###### operator \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_goals_goalspec_operator\}

###### value \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_goals_goalspec_value\}

###### values \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_goals_goalspec_values\}

###### id \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_id\}

###### max_value \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_max_value\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### metric_directions \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_metric_directions\}

##### MetricDirectionSpec \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_metric_directions_metricdirectionspec\}

Which way a run evaluator metric improves. The main value's direction stays the evaluator's ``direction``.

###### direction \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_metric_directions_metricdirectionspec_direction\}

###### metric \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_metric_directions_metricdirectionspec_metric\}

###### min_value \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_min_value\}

###### name \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_name\}

###### num_scores \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_num_scores\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### statistics \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics\}

##### SimpleNumericStatisticSpec \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_simplenumericstatisticspec\}

A scalar numeric reduction (``avg``/``sum``/``min``/``max``/``std``/``count``).

``weight_key`` (``avg`` only) turns the mean into a weighted mean, ``sum(w * x) / sum(w)``, where
each score's weight ``w`` is read from its ``metadata`` under that key. Scores whose weight is
missing, non-numeric or negative are left out of that statistic.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal\}

##### GoalSpec \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec\}

###### max \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_max\}

###### metric \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_metric\}

###### min \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_min\}

###### min_coverage \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_min_coverage\}

###### operator \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_operator\}

###### value \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_value\}

###### values \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_values\}

###### kind \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_kind\}

###### weight_key \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_weight_key\}

##### PercentileStatisticSpec \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_percentilestatisticspec\}

The ``p``-th percentile (``0 &lt;= p &lt;= 100``), computed with the type-7 algorithm.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal\}

##### GoalSpec \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec\}

###### max \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_max\}

###### metric \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_metric\}

###### min \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_min\}

###### min_coverage \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_min_coverage\}

###### operator \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_operator\}

###### value \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_value\}

###### values \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_values\}

###### kind \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_percentilestatisticspec_kind\}

_Default Value:_ `"percentile"`

###### percentile \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_percentilestatisticspec_percentile\}

##### ClassificationStatisticSpec \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_classificationstatisticspec\}

A classification metric (``precision``/``recall``/``f1``) over ``(expected, predicted)`` pairs.

The predicted label is the score ``value``; the expected label is read from the score ``metadata``
under ``expected_key`` (default ``"expected"``). Provide **exactly one** of ``positive_label`` (a
binary metric scored against that one class) or ``average`` (a multi-class averaging scheme).

``labels`` pins the class universe so filtered views keep a stable, comparable denominator.

###### average \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_classificationstatisticspec_average\}

###### expected_key \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_classificationstatisticspec_expected_key\}

_Default Value:_ `"expected"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal\}

##### GoalSpec \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec\}

###### max \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_max\}

###### metric \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_metric\}

###### min \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_min\}

###### min_coverage \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_min_coverage\}

###### operator \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_operator\}

###### value \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_value\}

###### values \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_values\}

###### kind \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_classificationstatisticspec_kind\}

###### labels \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_classificationstatisticspec_labels\}

###### positive_label \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_classificationstatisticspec_positive_label\}

##### PassStatisticSpec \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_passstatisticspec\}

A pass statistic over the generations of each output record (``pass_at`` = pass@k,
``pass_k`` = pass^k).

A pass statistic counts GENERATIONS, not scores (the recompute path carries each score's
``output_record_id`` and its generation id). A generation scored several times
(``num_scores > 1``) takes the mean of its successful numeric scores and passes when that mean is
``>= threshold``. With ``n`` generations that have a successful score and ``c`` passing ones on
one record, ``pass_at`` contributes ``1 - C(n-c, k)/C(n, k)`` and ``pass_k`` contributes
``C(c, k)/C(n, k)`` (the unbiased Codex / tau-bench estimators; with ``n = k`` they reduce to
"any passed" / "all passed"). Records with ``n &lt; k`` are excluded, so a record with an errored
generation (no successful score) drops out when ``k = num_generations``. The value is the mean
over the included records, with ``sample_count`` = their number (``None`` when none).

``k`` must be an explicit integer >= 1: the SDKs resolve ``k=None`` (the run's
``num_generations``) before the declaration reaches the backend.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_passstatisticspec_goal\}

##### GoalSpec \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec\}

###### max \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_max\}

###### metric \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_metric\}

###### min \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_min\}

###### min_coverage \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_min_coverage\}

###### operator \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_operator\}

###### value \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_value\}

###### values \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_values\}

###### k \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_passstatisticspec_k\}

###### kind \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_passstatisticspec_kind\}

###### threshold \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_statistics_passstatisticspec_threshold\}

###### tags \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_tags\}

###### updated_at \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_updated_at\}

###### weight \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_evaluators_evaluatorv2_weight\}

_Default Value:_ `1`

###### failed_record_count \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_failed_record_count\}

Records whose task or at least one score failed, out of `record_count`. Failed tasks and scores are left out of `statistics`, `goal_results` and `passed`. Null for runs created before this counter existed.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal_results \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_goal_results\}

##### GoalResult \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_goal_results_goalresult\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### missing \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_goal_results_goalresult_missing\}

##### MissingGoalItem \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_goal_results_goalresult_missing_missinggoalitem\}

A goal that fails with no number to show: a run evaluator goal on a metric the scorer did not return,
or a goal whose statistic has no value and whose coverage is below its ``min_coverage``.

Kept out of ``results`` so ``GoalResultItem.actual`` stays a number for clients that require one.

###### message \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_goal_results_goalresult_missing_missinggoalitem_message\}

###### metric \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_goal_results_goalresult_missing_missinggoalitem_metric\}

###### operator \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_goal_results_goalresult_missing_missinggoalitem_operator\}

###### target \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_goal_results_goalresult_missing_missinggoalitem_target\}

###### target_max \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_goal_results_goalresult_missing_missinggoalitem_target_max\}

###### target_min \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_goal_results_goalresult_missing_missinggoalitem_target_min\}

###### passed \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_goal_results_goalresult_passed\}

###### id \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_id\}

###### metadata_ \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_metadata_\}

###### name \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_name\}

###### num_generations \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_num_generations\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### optimization \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_optimization\}

Typed run→optimization back-ref, derived at read from the optimization_run link.

Not stored on the run (single source of truth = optimization_run); lets a run row show
its optimization (id + name) without an extra request per run.

##### RunOptimizationRef \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_optimization_runoptimizationref\}

Typed run→optimization back-ref, derived at read from the optimization_run link.

Not stored on the run (single source of truth = optimization_run); lets a run row show
its optimization (id + name) without an extra request per run.

###### name \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_optimization_runoptimizationref_name\}

###### optimization_id \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_optimization_runoptimizationref_optimization_id\}

###### passed \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_passed\}

###### record_count \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_record_count\}

Records whose results were uploaded so far, failed or not. Null for runs created before this counter existed.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### run_evaluators \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators\}

##### EvaluatorV2 \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### aggregate_goal \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_aggregate_goal\}

##### GoalSpec \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_aggregate_goal_goalspec\}

###### max \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_aggregate_goal_goalspec_max\}

###### metric \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_aggregate_goal_goalspec_metric\}

###### min \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_aggregate_goal_goalspec_min\}

###### min_coverage \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_aggregate_goal_goalspec_min_coverage\}

###### operator \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_aggregate_goal_goalspec_operator\}

###### value \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_aggregate_goal_goalspec_value\}

###### values \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_aggregate_goal_goalspec_values\}

###### created_at \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_created_at\}

###### deleted_at \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_deleted_at\}

###### description \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_description\}

###### direction \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_direction\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### display \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_display\}

##### DisplaySpec \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_display_displayspec\}

How the UI renders an evaluator's numeric values (scores, score-scale statistics, goal thresholds).

Display only: stored values and computed statistics never change. ``percent`` reads the value as a
fraction (0.63 renders as 63%), ``integer`` rounds it, ``number`` renders ``decimals`` decimals.
``unit`` is a free suffix ("s", "ms", "chars"), not allowed with ``percent`` (its ``%`` is the unit).
All fields unset = the default rendering.

``metric`` (run evaluators only) names the run evaluator metric this format applies to. Without it, the
spec formats the main value and is the default format of every metric.

###### decimals \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_display_displayspec_decimals\}

###### format \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_display_displayspec_format\}

How an evaluator's numeric values render: ``percent``, ``integer`` or ``number``.

###### metric \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_display_displayspec_metric\}

###### unit \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_display_displayspec_unit\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_goal\}

##### GoalSpec \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_goal_goalspec\}

###### max \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_goal_goalspec_max\}

###### metric \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_goal_goalspec_metric\}

###### min \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_goal_goalspec_min\}

###### min_coverage \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_goal_goalspec_min_coverage\}

###### operator \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_goal_goalspec_operator\}

###### value \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_goal_goalspec_value\}

###### values \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_goal_goalspec_values\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goals \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_goals\}

##### GoalSpec \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_goals_goalspec\}

###### max \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_goals_goalspec_max\}

###### metric \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_goals_goalspec_metric\}

###### min \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_goals_goalspec_min\}

###### min_coverage \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_goals_goalspec_min_coverage\}

###### operator \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_goals_goalspec_operator\}

###### value \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_goals_goalspec_value\}

###### values \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_goals_goalspec_values\}

###### id \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_id\}

###### max_value \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_max_value\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### metric_directions \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_metric_directions\}

##### MetricDirectionSpec \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_metric_directions_metricdirectionspec\}

Which way a run evaluator metric improves. The main value's direction stays the evaluator's ``direction``.

###### direction \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_metric_directions_metricdirectionspec_direction\}

###### metric \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_metric_directions_metricdirectionspec_metric\}

###### min_value \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_min_value\}

###### name \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_name\}

###### num_scores \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_num_scores\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### statistics \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics\}

##### SimpleNumericStatisticSpec \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec\}

A scalar numeric reduction (``avg``/``sum``/``min``/``max``/``std``/``count``).

``weight_key`` (``avg`` only) turns the mean into a weighted mean, ``sum(w * x) / sum(w)``, where
each score's weight ``w`` is read from its ``metadata`` under that key. Scores whose weight is
missing, non-numeric or negative are left out of that statistic.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal\}

##### GoalSpec \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec\}

###### max \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_max\}

###### metric \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_metric\}

###### min \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_min\}

###### min_coverage \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_min_coverage\}

###### operator \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_operator\}

###### value \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_value\}

###### values \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_goal_goalspec_values\}

###### kind \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_kind\}

###### weight_key \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_simplenumericstatisticspec_weight_key\}

##### PercentileStatisticSpec \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_percentilestatisticspec\}

The ``p``-th percentile (``0 &lt;= p &lt;= 100``), computed with the type-7 algorithm.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal\}

##### GoalSpec \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec\}

###### max \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_max\}

###### metric \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_metric\}

###### min \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_min\}

###### min_coverage \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_min_coverage\}

###### operator \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_operator\}

###### value \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_value\}

###### values \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_goal_goalspec_values\}

###### kind \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_kind\}

_Default Value:_ `"percentile"`

###### percentile \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_percentilestatisticspec_percentile\}

##### ClassificationStatisticSpec \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_classificationstatisticspec\}

A classification metric (``precision``/``recall``/``f1``) over ``(expected, predicted)`` pairs.

The predicted label is the score ``value``; the expected label is read from the score ``metadata``
under ``expected_key`` (default ``"expected"``). Provide **exactly one** of ``positive_label`` (a
binary metric scored against that one class) or ``average`` (a multi-class averaging scheme).

``labels`` pins the class universe so filtered views keep a stable, comparable denominator.

###### average \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_average\}

###### expected_key \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_expected_key\}

_Default Value:_ `"expected"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal\}

##### GoalSpec \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec\}

###### max \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_max\}

###### metric \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_metric\}

###### min \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_min\}

###### min_coverage \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_min_coverage\}

###### operator \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_operator\}

###### value \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_value\}

###### values \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_goal_goalspec_values\}

###### kind \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_kind\}

###### labels \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_labels\}

###### positive_label \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_classificationstatisticspec_positive_label\}

##### PassStatisticSpec \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_passstatisticspec\}

A pass statistic over the generations of each output record (``pass_at`` = pass@k,
``pass_k`` = pass^k).

A pass statistic counts GENERATIONS, not scores (the recompute path carries each score's
``output_record_id`` and its generation id). A generation scored several times
(``num_scores > 1``) takes the mean of its successful numeric scores and passes when that mean is
``>= threshold``. With ``n`` generations that have a successful score and ``c`` passing ones on
one record, ``pass_at`` contributes ``1 - C(n-c, k)/C(n, k)`` and ``pass_k`` contributes
``C(c, k)/C(n, k)`` (the unbiased Codex / tau-bench estimators; with ``n = k`` they reduce to
"any passed" / "all passed"). Records with ``n &lt; k`` are excluded, so a record with an errored
generation (no successful score) drops out when ``k = num_generations``. The value is the mean
over the included records, with ``sample_count`` = their number (``None`` when none).

``k`` must be an explicit integer >= 1: the SDKs resolve ``k=None`` (the run's
``num_generations``) before the declaration reaches the backend.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### goal \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal\}

##### GoalSpec \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec\}

###### max \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_max\}

###### metric \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_metric\}

###### min \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_min\}

###### min_coverage \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_min_coverage\}

###### operator \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_operator\}

###### value \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_value\}

###### values \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_passstatisticspec_goal_goalspec_values\}

###### k \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_passstatisticspec_k\}

###### kind \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_passstatisticspec_kind\}

###### threshold \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_statistics_passstatisticspec_threshold\}

###### tags \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_tags\}

###### updated_at \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_updated_at\}

###### weight \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_evaluators_evaluatorv2_weight\}

_Default Value:_ `1`

###### run_info \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_info\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### run_scores \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_scores\}

##### EvaluationRunRunScoreV2 \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_scores_evaluationrunrunscorev2\}

A run evaluator's score: a per-record score plus its metrics.

###### created_at \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_scores_evaluationrunrunscorev2_created_at\}

###### deleted_at \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_scores_evaluationrunrunscorev2_deleted_at\}

###### error \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_scores_evaluationrunrunscorev2_error\}

###### id \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_scores_evaluationrunrunscorev2_id\}

###### metadata_ \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_scores_evaluationrunrunscorev2_metadata_\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### metrics \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_scores_evaluationrunrunscorev2_metrics\}

##### ScoreMetric \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_scores_evaluationrunrunscorev2_metrics_scoremetric\}

One named number of a run evaluator score. Stored and sent as an ordered list (JSONB keeps no key order).

###### name \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_scores_evaluationrunrunscorev2_metrics_scoremetric_name\}

###### value \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_scores_evaluationrunrunscorev2_metrics_scoremetric_value\}

###### rationale \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_scores_evaluationrunrunscorev2_rationale\}

###### status \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_scores_evaluationrunrunscorev2_status\}

###### updated_at \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_scores_evaluationrunrunscorev2_updated_at\}

###### value \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_run_scores_evaluationrunrunscorev2_value\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### statistics \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics\}

##### NumericStatistics \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_numericstatistics\}

###### avg \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_numericstatistics_avg\}

###### count \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_numericstatistics_count\}

_Default Value:_ `0`

###### expected_count \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_numericstatistics_expected_count\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### histogram \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_numericstatistics_histogram\}

##### HistogramBin \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_numericstatistics_histogram_histogrambin\}

One bin of a numeric evaluator's score histogram: the scores from ``start`` up to ``end``.

A bin includes ``start`` and excludes ``end``, except the last bin, which includes ``end``. The
first and last bins also count the scores below and above the range.

###### count \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_numericstatistics_histogram_histogrambin_count\}

###### end \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_numericstatistics_histogram_histogrambin_end\}

###### start \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_numericstatistics_histogram_histogrambin_start\}

###### max \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_numericstatistics_max\}

###### min \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_numericstatistics_min\}

###### sample_count \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_numericstatistics_sample_count\}

_Default Value:_ `0`

###### scorer_error_count \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_numericstatistics_scorer_error_count\}

###### std \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_numericstatistics_std\}

###### std_error \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_numericstatistics_std_error\}

###### task_error_count \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_numericstatistics_task_error_count\}

###### type \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_numericstatistics_type\}

_Default Value:_ `"numeric"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### values \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_numericstatistics_values\}

##### ScalarStatisticValue \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_numericstatistics_values_scalarstatisticvalue\}

A single scalar computed run-level statistic: its canonical id and numeric value.

``value`` is ``None`` when the statistic is not evaluable (e.g. a ``sum`` or percentile over an
empty numeric sample). A declared ``count`` is always evaluable and is ``0`` on an empty sample.

The ``type`` discriminator lets future result shapes (e.g. a categorical ``categories`` or a
``distribution``) join a union without overloading this model; consumers dispatch on ``type``.

###### id \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_numericstatistics_values_scalarstatisticvalue_id\}

###### sample_count \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_numericstatistics_values_scalarstatisticvalue_sample_count\}

###### type \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_numericstatistics_values_scalarstatisticvalue_type\}

_Default Value:_ `"scalar"`

###### value \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_numericstatistics_values_scalarstatisticvalue_value\}

##### CategoricalStatistics \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_categoricalstatistics\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### confusion_matrix \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_categoricalstatistics_confusion_matrix\}

A confusion matrix over ``(expected, predicted)`` label pairs.

``matrix[i][j]`` is the number of samples whose expected label is ``labels[i]`` and predicted
label is ``labels[j]``. It is the complete, aggregatable representation: precision/recall/f1 for
any class derive from it, and matrices from several runs merge by element-wise sum.

##### ConfusionMatrix \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_categoricalstatistics_confusion_matrix_confusionmatrix\}

A confusion matrix over ``(expected, predicted)`` label pairs.

``matrix[i][j]`` is the number of samples whose expected label is ``labels[i]`` and predicted
label is ``labels[j]``. It is the complete, aggregatable representation: precision/recall/f1 for
any class derive from it, and matrices from several runs merge by element-wise sum.

###### labels \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_categoricalstatistics_confusion_matrix_confusionmatrix_labels\}

###### matrix \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_categoricalstatistics_confusion_matrix_confusionmatrix_matrix\}

###### count \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_categoricalstatistics_count\}

###### excluded_count \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_categoricalstatistics_excluded_count\}

_Default Value:_ `0`

###### expected_count \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_categoricalstatistics_expected_count\}

###### frequencies \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_categoricalstatistics_frequencies\}

###### mode \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_categoricalstatistics_mode\}

###### scorer_error_count \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_categoricalstatistics_scorer_error_count\}

###### task_error_count \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_categoricalstatistics_task_error_count\}

###### type \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_categoricalstatistics_type\}

_Default Value:_ `"categorical"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### values \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_categoricalstatistics_values\}

##### ScalarStatisticValue \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_categoricalstatistics_values_scalarstatisticvalue\}

A single scalar computed run-level statistic: its canonical id and numeric value.

``value`` is ``None`` when the statistic is not evaluable (e.g. a ``sum`` or percentile over an
empty numeric sample). A declared ``count`` is always evaluable and is ``0`` on an empty sample.

The ``type`` discriminator lets future result shapes (e.g. a categorical ``categories`` or a
``distribution``) join a union without overloading this model; consumers dispatch on ``type``.

###### id \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_categoricalstatistics_values_scalarstatisticvalue_id\}

###### sample_count \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_categoricalstatistics_values_scalarstatisticvalue_sample_count\}

###### type \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_categoricalstatistics_values_scalarstatisticvalue_type\}

_Default Value:_ `"scalar"`

###### value \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_categoricalstatistics_values_scalarstatisticvalue_value\}

##### UnsupportedStatistics \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_unsupportedstatistics\}

###### count \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_unsupportedstatistics_count\}

###### expected_count \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_unsupportedstatistics_expected_count\}

###### scorer_error_count \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_unsupportedstatistics_scorer_error_count\}

###### task_error_count \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_unsupportedstatistics_task_error_count\}

###### type \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_statistics_unsupportedstatistics_type\}

_Default Value:_ `"unsupported"`

###### status \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_status\}

_Default Value:_ `"completed"`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### system \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_system\}

##### SystemV2 \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_system_systemv2\}

###### created_at \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_system_systemv2_created_at\}

###### deleted_at \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_system_systemv2_deleted_at\}

###### id \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_system_systemv2_id\}

###### kind \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_system_systemv2_kind\}

_Default Value:_ `"custom"`

###### name \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_system_systemv2_name\}

###### params \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_system_systemv2_params\}

###### spec \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_system_systemv2_spec\}

###### updated_at \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_system_systemv2_updated_at\}

###### tags \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_tags\}

###### updated_at \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_run_evaluationrunv2response_updated_at\}

###### score \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_observations_optimizationtrialobservation_score\}

###### optimization_id \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_optimization_id\}

###### parent_trial_id \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_parent_trial_id\}

###### resolution \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_resolution\}

###### status \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_status\}

###### updated_at \{#operation-list_optimization_trials_v1_observability_optimizations_optimization_id_trials_get_responses_200_application-json_trials_paginatedresultoptimizationtrialwithobservations_results_optimizationtrialwithobservations_updated_at\}

### <b>GET</b> /v1/observability/scorers \{#operation-list_scorers_v1_observability_scorers_get\}

_List scorers_

List scorers

cURL

```curl
curl https://api.mistral.ai/v1/observability/scorers \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-list_scorers_v1_observability_scorers_get_parameters\}

###### created_by_me \{#operation-list_scorers_v1_observability_scorers_get_parameters_created_by_me\}

Only return scorers created by the current user

###### ootb \{#operation-list_scorers_v1_observability_scorers_get_parameters_ootb\}

Only return out-of-the-box scorers

###### q \{#operation-list_scorers_v1_observability_scorers_get_parameters_q\}

Case-insensitive filter on scorer slug, name, or description

###### page_size \{#operation-list_scorers_v1_observability_scorers_get_parameters_page_size\}

###### page \{#operation-list_scorers_v1_observability_scorers_get_parameters_page\}

#### Responses Examples \{#operation-list_scorers_v1_observability_scorers_get_responses-examples\}

200

```json
{
  "scorers": {
    "count": 87
  }
}
```

#### Responses \{#operation-list_scorers_v1_observability_scorers_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### scorers \{#operation-list_scorers_v1_observability_scorers_get_responses_200_application-json_scorers\}

##### PaginatedResultScorerSummary \{#operation-list_scorers_v1_observability_scorers_get_responses_200_application-json_scorers_paginatedresultscorersummary\}

###### count \{#operation-list_scorers_v1_observability_scorers_get_responses_200_application-json_scorers_paginatedresultscorersummary_count\}

###### next \{#operation-list_scorers_v1_observability_scorers_get_responses_200_application-json_scorers_paginatedresultscorersummary_next\}

###### previous \{#operation-list_scorers_v1_observability_scorers_get_responses_200_application-json_scorers_paginatedresultscorersummary_previous\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### results \{#operation-list_scorers_v1_observability_scorers_get_responses_200_application-json_scorers_paginatedresultscorersummary_results\}

##### ScorerSummary \{#operation-list_scorers_v1_observability_scorers_get_responses_200_application-json_scorers_paginatedresultscorersummary_results_scorersummary\}

###### created_at \{#operation-list_scorers_v1_observability_scorers_get_responses_200_application-json_scorers_paginatedresultscorersummary_results_scorersummary_created_at\}

###### creator_id \{#operation-list_scorers_v1_observability_scorers_get_responses_200_application-json_scorers_paginatedresultscorersummary_results_scorersummary_creator_id\}

###### creator_type \{#operation-list_scorers_v1_observability_scorers_get_responses_200_application-json_scorers_paginatedresultscorersummary_results_scorersummary_creator_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### description \{#operation-list_scorers_v1_observability_scorers_get_responses_200_application-json_scorers_paginatedresultscorersummary_results_scorersummary_description\}

###### is_ootb \{#operation-list_scorers_v1_observability_scorers_get_responses_200_application-json_scorers_paginatedresultscorersummary_results_scorersummary_is_ootb\}

###### kind \{#operation-list_scorers_v1_observability_scorers_get_responses_200_application-json_scorers_paginatedresultscorersummary_results_scorersummary_kind\}

###### name \{#operation-list_scorers_v1_observability_scorers_get_responses_200_application-json_scorers_paginatedresultscorersummary_results_scorersummary_name\}

###### slug \{#operation-list_scorers_v1_observability_scorers_get_responses_200_application-json_scorers_paginatedresultscorersummary_results_scorersummary_slug\}

###### updated_at \{#operation-list_scorers_v1_observability_scorers_get_responses_200_application-json_scorers_paginatedresultscorersummary_results_scorersummary_updated_at\}

### <b>POST</b> /v1/observability/scorers \{#operation-create_scorer_v1_observability_scorers_post\}

_Create a scorer_

Create a scorer

cURL

```curl
curl https://api.mistral.ai/v1/observability/scorers \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "config": {
    "model": "ipsum eiusmod",
    "output_spec": {},
    "prompt_template": "consequat do"
  },
  "kind": "llm_judge",
  "name": "reprehenderit ut dolore"
}'
```

#### Request Example \{#operation-create_scorer_v1_observability_scorers_post_request-examples\}

```json
{
  "config": {
    "model": "ipsum eiusmod",
    "output_spec": {},
    "prompt_template": "consequat do"
  },
  "kind": "llm_judge",
  "name": "reprehenderit ut dolore"
}
```

#### Request Body \{#operation-create_scorer_v1_observability_scorers_post_request\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### config \{#operation-create_scorer_v1_observability_scorers_post_request_config\}

##### LlmJudgeConfig \{#operation-create_scorer_v1_observability_scorers_post_request_config_llmjudgeconfig\}

###### model \{#operation-create_scorer_v1_observability_scorers_post_request_config_llmjudgeconfig_model\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### output_spec \{#operation-create_scorer_v1_observability_scorers_post_request_config_llmjudgeconfig_output_spec\}

##### EvaluationBooleanResultSpec \{#operation-create_scorer_v1_observability_scorers_post_request_config_llmjudgeconfig_output_spec_evaluationbooleanresultspec\}

###### type \{#operation-create_scorer_v1_observability_scorers_post_request_config_llmjudgeconfig_output_spec_evaluationbooleanresultspec_type\}

_Default Value:_ `"boolean"`

##### EvaluationCategoricalResultSpec \{#operation-create_scorer_v1_observability_scorers_post_request_config_llmjudgeconfig_output_spec_evaluationcategoricalresultspec\}

###### labels \{#operation-create_scorer_v1_observability_scorers_post_request_config_llmjudgeconfig_output_spec_evaluationcategoricalresultspec_labels\}

###### type \{#operation-create_scorer_v1_observability_scorers_post_request_config_llmjudgeconfig_output_spec_evaluationcategoricalresultspec_type\}

_Default Value:_ `"categorical"`

##### EvaluationNumericResultSpec \{#operation-create_scorer_v1_observability_scorers_post_request_config_llmjudgeconfig_output_spec_evaluationnumericresultspec\}

###### max \{#operation-create_scorer_v1_observability_scorers_post_request_config_llmjudgeconfig_output_spec_evaluationnumericresultspec_max\}

###### min \{#operation-create_scorer_v1_observability_scorers_post_request_config_llmjudgeconfig_output_spec_evaluationnumericresultspec_min\}

###### type \{#operation-create_scorer_v1_observability_scorers_post_request_config_llmjudgeconfig_output_spec_evaluationnumericresultspec_type\}

_Default Value:_ `"numeric"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### params \{#operation-create_scorer_v1_observability_scorers_post_request_config_llmjudgeconfig_params\}

##### LlmJudgeParams \{#operation-create_scorer_v1_observability_scorers_post_request_config_llmjudgeconfig_params_llmjudgeparams\}

###### max_tokens \{#operation-create_scorer_v1_observability_scorers_post_request_config_llmjudgeconfig_params_llmjudgeparams_max_tokens\}

###### random_seed \{#operation-create_scorer_v1_observability_scorers_post_request_config_llmjudgeconfig_params_llmjudgeparams_random_seed\}

###### temperature \{#operation-create_scorer_v1_observability_scorers_post_request_config_llmjudgeconfig_params_llmjudgeparams_temperature\}

###### top_p \{#operation-create_scorer_v1_observability_scorers_post_request_config_llmjudgeconfig_params_llmjudgeparams_top_p\}

###### prompt_template \{#operation-create_scorer_v1_observability_scorers_post_request_config_llmjudgeconfig_prompt_template\}

###### description \{#operation-create_scorer_v1_observability_scorers_post_request_description\}

###### kind \{#operation-create_scorer_v1_observability_scorers_post_request_kind\}

###### name \{#operation-create_scorer_v1_observability_scorers_post_request_name\}

#### Responses Examples \{#operation-create_scorer_v1_observability_scorers_post_responses-examples\}

201

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "description": null,
  "kind": "llm_judge",
  "latest_version": {
    "config": {
      "model": "ipsum eiusmod",
      "output_spec": {},
      "prompt_template": "consequat do"
    },
    "created_at": "2025-10-07T20:56:01.974Z",
    "creator_id": "reprehenderit ut dolore",
    "variables": [
      "occaecat dolor sit"
    ],
    "version": 87
  },
  "name": "nostrud",
  "slug": "aute aliqua aute commodo",
  "updated_at": "2025-10-07T20:56:01.974Z"
}
```

#### Server-Side Events \{#operation-create_scorer_v1_observability_scorers_post_responses\}

201

Successful Response

###### created_at \{#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_created_at\}

###### description \{#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_description\}

###### kind \{#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_kind\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### latest_version \{#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_latest_version\}

##### ScorerVersion \{#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_latest_version_scorerversion\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### config \{#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_latest_version_scorerversion_config\}

##### LlmJudgeConfig \{#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_latest_version_scorerversion_config_llmjudgeconfig\}

###### model \{#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_latest_version_scorerversion_config_llmjudgeconfig_model\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### output_spec \{#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_latest_version_scorerversion_config_llmjudgeconfig_output_spec\}

##### EvaluationBooleanResultSpec \{#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_latest_version_scorerversion_config_llmjudgeconfig_output_spec_evaluationbooleanresultspec\}

###### type \{#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_latest_version_scorerversion_config_llmjudgeconfig_output_spec_evaluationbooleanresultspec_type\}

_Default Value:_ `"boolean"`

##### EvaluationCategoricalResultSpec \{#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_latest_version_scorerversion_config_llmjudgeconfig_output_spec_evaluationcategoricalresultspec\}

###### labels \{#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_latest_version_scorerversion_config_llmjudgeconfig_output_spec_evaluationcategoricalresultspec_labels\}

###### type \{#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_latest_version_scorerversion_config_llmjudgeconfig_output_spec_evaluationcategoricalresultspec_type\}

_Default Value:_ `"categorical"`

##### EvaluationNumericResultSpec \{#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_latest_version_scorerversion_config_llmjudgeconfig_output_spec_evaluationnumericresultspec\}

###### max \{#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_latest_version_scorerversion_config_llmjudgeconfig_output_spec_evaluationnumericresultspec_max\}

###### min \{#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_latest_version_scorerversion_config_llmjudgeconfig_output_spec_evaluationnumericresultspec_min\}

###### type \{#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_latest_version_scorerversion_config_llmjudgeconfig_output_spec_evaluationnumericresultspec_type\}

_Default Value:_ `"numeric"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### params \{#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_latest_version_scorerversion_config_llmjudgeconfig_params\}

##### LlmJudgeParams \{#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_latest_version_scorerversion_config_llmjudgeconfig_params_llmjudgeparams\}

###### max_tokens \{#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_latest_version_scorerversion_config_llmjudgeconfig_params_llmjudgeparams_max_tokens\}

###### random_seed \{#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_latest_version_scorerversion_config_llmjudgeconfig_params_llmjudgeparams_random_seed\}

###### temperature \{#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_latest_version_scorerversion_config_llmjudgeconfig_params_llmjudgeparams_temperature\}

###### top_p \{#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_latest_version_scorerversion_config_llmjudgeconfig_params_llmjudgeparams_top_p\}

###### prompt_template \{#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_latest_version_scorerversion_config_llmjudgeconfig_prompt_template\}

###### created_at \{#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_latest_version_scorerversion_created_at\}

###### creator_id \{#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_latest_version_scorerversion_creator_id\}

###### creator_type \{#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_latest_version_scorerversion_creator_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### variables \{#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_latest_version_scorerversion_variables\}

###### version \{#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_latest_version_scorerversion_version\}

###### name \{#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_name\}

###### slug \{#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_slug\}

###### updated_at \{#operation-create_scorer_v1_observability_scorers_post_responses_201_application-json_updated_at\}

### <b>GET</b> /v1/observability/scorers/\{scorer\_slug\} \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get\}

_Get a scorer by slug_

Get a scorer by slug

cURL

```curl
curl https://api.mistral.ai/v1/observability/scorers/{scorer_slug} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_parameters\}

###### scorer_slug \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_parameters_scorer_slug\}

#### Responses Examples \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "description": null,
  "kind": "llm_judge",
  "latest_version": {
    "config": {
      "model": "ipsum eiusmod",
      "output_spec": {},
      "prompt_template": "consequat do"
    },
    "created_at": "2025-10-07T20:56:01.974Z",
    "creator_id": "reprehenderit ut dolore",
    "variables": [
      "occaecat dolor sit"
    ],
    "version": 87
  },
  "name": "nostrud",
  "slug": "aute aliqua aute commodo",
  "updated_at": "2025-10-07T20:56:01.974Z"
}
```

#### Responses \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses\}

200

Successful Response

###### created_at \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_created_at\}

###### description \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_description\}

###### kind \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_kind\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### latest_version \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_latest_version\}

##### ScorerVersion \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_latest_version_scorerversion\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### config \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_latest_version_scorerversion_config\}

##### LlmJudgeConfig \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig\}

###### model \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_model\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### output_spec \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_output_spec\}

##### EvaluationBooleanResultSpec \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_output_spec_evaluationbooleanresultspec\}

###### type \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_output_spec_evaluationbooleanresultspec_type\}

_Default Value:_ `"boolean"`

##### EvaluationCategoricalResultSpec \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_output_spec_evaluationcategoricalresultspec\}

###### labels \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_output_spec_evaluationcategoricalresultspec_labels\}

###### type \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_output_spec_evaluationcategoricalresultspec_type\}

_Default Value:_ `"categorical"`

##### EvaluationNumericResultSpec \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_output_spec_evaluationnumericresultspec\}

###### max \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_output_spec_evaluationnumericresultspec_max\}

###### min \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_output_spec_evaluationnumericresultspec_min\}

###### type \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_output_spec_evaluationnumericresultspec_type\}

_Default Value:_ `"numeric"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### params \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_params\}

##### LlmJudgeParams \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_params_llmjudgeparams\}

###### max_tokens \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_params_llmjudgeparams_max_tokens\}

###### random_seed \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_params_llmjudgeparams_random_seed\}

###### temperature \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_params_llmjudgeparams_temperature\}

###### top_p \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_params_llmjudgeparams_top_p\}

###### prompt_template \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_prompt_template\}

###### created_at \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_latest_version_scorerversion_created_at\}

###### creator_id \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_latest_version_scorerversion_creator_id\}

###### creator_type \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_latest_version_scorerversion_creator_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### variables \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_latest_version_scorerversion_variables\}

###### version \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_latest_version_scorerversion_version\}

###### name \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_name\}

###### slug \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_slug\}

###### updated_at \{#operation-get_scorer_v1_observability_scorers_scorer_slug_get_responses_200_application-json_updated_at\}

### <b>DELETE</b> /v1/observability/scorers/\{scorer\_slug\} \{#operation-delete_scorer_v1_observability_scorers_scorer_slug_delete\}

_Delete a scorer_

Delete a scorer

cURL

```curl
curl https://api.mistral.ai/v1/observability/scorers/{scorer_slug} \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-delete_scorer_v1_observability_scorers_scorer_slug_delete_parameters\}

###### scorer_slug \{#operation-delete_scorer_v1_observability_scorers_scorer_slug_delete_parameters_scorer_slug\}

### <b>PATCH</b> /v1/observability/scorers/\{scorer\_slug\} \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch\}

_Edit a scorer_

Edit a scorer

cURL

```curl
curl https://api.mistral.ai/v1/observability/scorers/{scorer_slug} \
 -X PATCH \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Parameters \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_parameters\}

###### scorer_slug \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_parameters_scorer_slug\}

#### Request Example \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_request-examples\}

```json
{}
```

#### Request Body \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_request\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### config \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_request_config\}

##### LlmJudgeConfig \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_request_config_llmjudgeconfig\}

###### model \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_request_config_llmjudgeconfig_model\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### output_spec \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_request_config_llmjudgeconfig_output_spec\}

##### EvaluationBooleanResultSpec \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_request_config_llmjudgeconfig_output_spec_evaluationbooleanresultspec\}

###### type \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_request_config_llmjudgeconfig_output_spec_evaluationbooleanresultspec_type\}

_Default Value:_ `"boolean"`

##### EvaluationCategoricalResultSpec \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_request_config_llmjudgeconfig_output_spec_evaluationcategoricalresultspec\}

###### labels \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_request_config_llmjudgeconfig_output_spec_evaluationcategoricalresultspec_labels\}

###### type \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_request_config_llmjudgeconfig_output_spec_evaluationcategoricalresultspec_type\}

_Default Value:_ `"categorical"`

##### EvaluationNumericResultSpec \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_request_config_llmjudgeconfig_output_spec_evaluationnumericresultspec\}

###### max \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_request_config_llmjudgeconfig_output_spec_evaluationnumericresultspec_max\}

###### min \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_request_config_llmjudgeconfig_output_spec_evaluationnumericresultspec_min\}

###### type \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_request_config_llmjudgeconfig_output_spec_evaluationnumericresultspec_type\}

_Default Value:_ `"numeric"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### params \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_request_config_llmjudgeconfig_params\}

##### LlmJudgeParams \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_request_config_llmjudgeconfig_params_llmjudgeparams\}

###### max_tokens \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_request_config_llmjudgeconfig_params_llmjudgeparams_max_tokens\}

###### random_seed \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_request_config_llmjudgeconfig_params_llmjudgeparams_random_seed\}

###### temperature \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_request_config_llmjudgeconfig_params_llmjudgeparams_temperature\}

###### top_p \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_request_config_llmjudgeconfig_params_llmjudgeparams_top_p\}

###### prompt_template \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_request_config_llmjudgeconfig_prompt_template\}

###### description \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_request_description\}

###### name \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_request_name\}

#### Responses Examples \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "description": null,
  "kind": "llm_judge",
  "latest_version": {
    "config": {
      "model": "ipsum eiusmod",
      "output_spec": {},
      "prompt_template": "consequat do"
    },
    "created_at": "2025-10-07T20:56:01.974Z",
    "creator_id": "reprehenderit ut dolore",
    "variables": [
      "occaecat dolor sit"
    ],
    "version": 87
  },
  "name": "nostrud",
  "slug": "aute aliqua aute commodo",
  "updated_at": "2025-10-07T20:56:01.974Z"
}
```

#### Responses \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses\}

200

Successful Response

###### created_at \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_created_at\}

###### description \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_description\}

###### kind \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_kind\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### latest_version \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_latest_version\}

##### ScorerVersion \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_latest_version_scorerversion\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### config \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_latest_version_scorerversion_config\}

##### LlmJudgeConfig \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig\}

###### model \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_model\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### output_spec \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_output_spec\}

##### EvaluationBooleanResultSpec \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_output_spec_evaluationbooleanresultspec\}

###### type \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_output_spec_evaluationbooleanresultspec_type\}

_Default Value:_ `"boolean"`

##### EvaluationCategoricalResultSpec \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_output_spec_evaluationcategoricalresultspec\}

###### labels \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_output_spec_evaluationcategoricalresultspec_labels\}

###### type \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_output_spec_evaluationcategoricalresultspec_type\}

_Default Value:_ `"categorical"`

##### EvaluationNumericResultSpec \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_output_spec_evaluationnumericresultspec\}

###### max \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_output_spec_evaluationnumericresultspec_max\}

###### min \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_output_spec_evaluationnumericresultspec_min\}

###### type \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_output_spec_evaluationnumericresultspec_type\}

_Default Value:_ `"numeric"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### params \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_params\}

##### LlmJudgeParams \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_params_llmjudgeparams\}

###### max_tokens \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_params_llmjudgeparams_max_tokens\}

###### random_seed \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_params_llmjudgeparams_random_seed\}

###### temperature \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_params_llmjudgeparams_temperature\}

###### top_p \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_params_llmjudgeparams_top_p\}

###### prompt_template \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_latest_version_scorerversion_config_llmjudgeconfig_prompt_template\}

###### created_at \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_latest_version_scorerversion_created_at\}

###### creator_id \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_latest_version_scorerversion_creator_id\}

###### creator_type \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_latest_version_scorerversion_creator_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### variables \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_latest_version_scorerversion_variables\}

###### version \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_latest_version_scorerversion_version\}

###### name \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_name\}

###### slug \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_slug\}

###### updated_at \{#operation-edit_scorer_v1_observability_scorers_scorer_slug_patch_responses_200_application-json_updated_at\}

### <b>GET</b> /v1/observability/scorers/\{scorer\_slug\}/versions/\{version\} \{#operation-get_scorer_version_v1_observability_scorers_scorer_slug_versions_version_get\}

_Get one version of a scorer_

Get one version of a scorer

cURL

```curl
curl https://api.mistral.ai/v1/observability/scorers/{scorer_slug}/versions/{version} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_scorer_version_v1_observability_scorers_scorer_slug_versions_version_get_parameters\}

###### scorer_slug \{#operation-get_scorer_version_v1_observability_scorers_scorer_slug_versions_version_get_parameters_scorer_slug\}

###### version \{#operation-get_scorer_version_v1_observability_scorers_scorer_slug_versions_version_get_parameters_version\}

#### Responses Examples \{#operation-get_scorer_version_v1_observability_scorers_scorer_slug_versions_version_get_responses-examples\}

200

```json
{
  "config": {
    "model": "ipsum eiusmod",
    "output_spec": {},
    "prompt_template": "consequat do"
  },
  "created_at": "2025-10-07T20:56:01.974Z",
  "creator_id": "reprehenderit ut dolore",
  "variables": [
    "occaecat dolor sit"
  ],
  "version": 87
}
```

#### Responses \{#operation-get_scorer_version_v1_observability_scorers_scorer_slug_versions_version_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### config \{#operation-get_scorer_version_v1_observability_scorers_scorer_slug_versions_version_get_responses_200_application-json_config\}

##### LlmJudgeConfig \{#operation-get_scorer_version_v1_observability_scorers_scorer_slug_versions_version_get_responses_200_application-json_config_llmjudgeconfig\}

###### model \{#operation-get_scorer_version_v1_observability_scorers_scorer_slug_versions_version_get_responses_200_application-json_config_llmjudgeconfig_model\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### output_spec \{#operation-get_scorer_version_v1_observability_scorers_scorer_slug_versions_version_get_responses_200_application-json_config_llmjudgeconfig_output_spec\}

##### EvaluationBooleanResultSpec \{#operation-get_scorer_version_v1_observability_scorers_scorer_slug_versions_version_get_responses_200_application-json_config_llmjudgeconfig_output_spec_evaluationbooleanresultspec\}

###### type \{#operation-get_scorer_version_v1_observability_scorers_scorer_slug_versions_version_get_responses_200_application-json_config_llmjudgeconfig_output_spec_evaluationbooleanresultspec_type\}

_Default Value:_ `"boolean"`

##### EvaluationCategoricalResultSpec \{#operation-get_scorer_version_v1_observability_scorers_scorer_slug_versions_version_get_responses_200_application-json_config_llmjudgeconfig_output_spec_evaluationcategoricalresultspec\}

###### labels \{#operation-get_scorer_version_v1_observability_scorers_scorer_slug_versions_version_get_responses_200_application-json_config_llmjudgeconfig_output_spec_evaluationcategoricalresultspec_labels\}

###### type \{#operation-get_scorer_version_v1_observability_scorers_scorer_slug_versions_version_get_responses_200_application-json_config_llmjudgeconfig_output_spec_evaluationcategoricalresultspec_type\}

_Default Value:_ `"categorical"`

##### EvaluationNumericResultSpec \{#operation-get_scorer_version_v1_observability_scorers_scorer_slug_versions_version_get_responses_200_application-json_config_llmjudgeconfig_output_spec_evaluationnumericresultspec\}

###### max \{#operation-get_scorer_version_v1_observability_scorers_scorer_slug_versions_version_get_responses_200_application-json_config_llmjudgeconfig_output_spec_evaluationnumericresultspec_max\}

###### min \{#operation-get_scorer_version_v1_observability_scorers_scorer_slug_versions_version_get_responses_200_application-json_config_llmjudgeconfig_output_spec_evaluationnumericresultspec_min\}

###### type \{#operation-get_scorer_version_v1_observability_scorers_scorer_slug_versions_version_get_responses_200_application-json_config_llmjudgeconfig_output_spec_evaluationnumericresultspec_type\}

_Default Value:_ `"numeric"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### params \{#operation-get_scorer_version_v1_observability_scorers_scorer_slug_versions_version_get_responses_200_application-json_config_llmjudgeconfig_params\}

##### LlmJudgeParams \{#operation-get_scorer_version_v1_observability_scorers_scorer_slug_versions_version_get_responses_200_application-json_config_llmjudgeconfig_params_llmjudgeparams\}

###### max_tokens \{#operation-get_scorer_version_v1_observability_scorers_scorer_slug_versions_version_get_responses_200_application-json_config_llmjudgeconfig_params_llmjudgeparams_max_tokens\}

###### random_seed \{#operation-get_scorer_version_v1_observability_scorers_scorer_slug_versions_version_get_responses_200_application-json_config_llmjudgeconfig_params_llmjudgeparams_random_seed\}

###### temperature \{#operation-get_scorer_version_v1_observability_scorers_scorer_slug_versions_version_get_responses_200_application-json_config_llmjudgeconfig_params_llmjudgeparams_temperature\}

###### top_p \{#operation-get_scorer_version_v1_observability_scorers_scorer_slug_versions_version_get_responses_200_application-json_config_llmjudgeconfig_params_llmjudgeparams_top_p\}

###### prompt_template \{#operation-get_scorer_version_v1_observability_scorers_scorer_slug_versions_version_get_responses_200_application-json_config_llmjudgeconfig_prompt_template\}

###### created_at \{#operation-get_scorer_version_v1_observability_scorers_scorer_slug_versions_version_get_responses_200_application-json_created_at\}

###### creator_id \{#operation-get_scorer_version_v1_observability_scorers_scorer_slug_versions_version_get_responses_200_application-json_creator_id\}

###### creator_type \{#operation-get_scorer_version_v1_observability_scorers_scorer_slug_versions_version_get_responses_200_application-json_creator_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### variables \{#operation-get_scorer_version_v1_observability_scorers_scorer_slug_versions_version_get_responses_200_application-json_variables\}

###### version \{#operation-get_scorer_version_v1_observability_scorers_scorer_slug_versions_version_get_responses_200_application-json_version\}

### <b>GET</b> /v1/observability/scorer-templates \{#operation-list_scorer_templates_v1_observability_scorer_templates_get\}

_List Mistral scorer templates_

List Mistral scorer templates

cURL

```curl
curl https://api.mistral.ai/v1/observability/scorer-templates \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Responses Examples \{#operation-list_scorer_templates_v1_observability_scorer_templates_get_responses-examples\}

200

```json
{
  "data": [
    {
      "config": {
        "model": "ipsum eiusmod",
        "output_spec": {},
        "prompt_template": "consequat do"
      },
      "description": "reprehenderit ut dolore",
      "name": "occaecat dolor sit",
      "slug": "nostrud",
      "variables": [
        {
          "description": "aute aliqua aute commodo",
          "name": "irure"
        }
      ]
    }
  ]
}
```

#### Responses \{#operation-list_scorer_templates_v1_observability_scorer_templates_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-list_scorer_templates_v1_observability_scorer_templates_get_responses_200_application-json_data\}

##### ScorerTemplate \{#operation-list_scorer_templates_v1_observability_scorer_templates_get_responses_200_application-json_data_scorertemplate\}

A Mistral judge template, read from a reviewed YAML file shipped with Dora.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### config \{#operation-list_scorer_templates_v1_observability_scorer_templates_get_responses_200_application-json_data_scorertemplate_config\}

##### LlmJudgeConfig \{#operation-list_scorer_templates_v1_observability_scorer_templates_get_responses_200_application-json_data_scorertemplate_config_llmjudgeconfig\}

###### model \{#operation-list_scorer_templates_v1_observability_scorer_templates_get_responses_200_application-json_data_scorertemplate_config_llmjudgeconfig_model\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### output_spec \{#operation-list_scorer_templates_v1_observability_scorer_templates_get_responses_200_application-json_data_scorertemplate_config_llmjudgeconfig_output_spec\}

##### EvaluationBooleanResultSpec \{#operation-list_scorer_templates_v1_observability_scorer_templates_get_responses_200_application-json_data_scorertemplate_config_llmjudgeconfig_output_spec_evaluationbooleanresultspec\}

###### type \{#operation-list_scorer_templates_v1_observability_scorer_templates_get_responses_200_application-json_data_scorertemplate_config_llmjudgeconfig_output_spec_evaluationbooleanresultspec_type\}

_Default Value:_ `"boolean"`

##### EvaluationCategoricalResultSpec \{#operation-list_scorer_templates_v1_observability_scorer_templates_get_responses_200_application-json_data_scorertemplate_config_llmjudgeconfig_output_spec_evaluationcategoricalresultspec\}

###### labels \{#operation-list_scorer_templates_v1_observability_scorer_templates_get_responses_200_application-json_data_scorertemplate_config_llmjudgeconfig_output_spec_evaluationcategoricalresultspec_labels\}

###### type \{#operation-list_scorer_templates_v1_observability_scorer_templates_get_responses_200_application-json_data_scorertemplate_config_llmjudgeconfig_output_spec_evaluationcategoricalresultspec_type\}

_Default Value:_ `"categorical"`

##### EvaluationNumericResultSpec \{#operation-list_scorer_templates_v1_observability_scorer_templates_get_responses_200_application-json_data_scorertemplate_config_llmjudgeconfig_output_spec_evaluationnumericresultspec\}

###### max \{#operation-list_scorer_templates_v1_observability_scorer_templates_get_responses_200_application-json_data_scorertemplate_config_llmjudgeconfig_output_spec_evaluationnumericresultspec_max\}

###### min \{#operation-list_scorer_templates_v1_observability_scorer_templates_get_responses_200_application-json_data_scorertemplate_config_llmjudgeconfig_output_spec_evaluationnumericresultspec_min\}

###### type \{#operation-list_scorer_templates_v1_observability_scorer_templates_get_responses_200_application-json_data_scorertemplate_config_llmjudgeconfig_output_spec_evaluationnumericresultspec_type\}

_Default Value:_ `"numeric"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### params \{#operation-list_scorer_templates_v1_observability_scorer_templates_get_responses_200_application-json_data_scorertemplate_config_llmjudgeconfig_params\}

##### LlmJudgeParams \{#operation-list_scorer_templates_v1_observability_scorer_templates_get_responses_200_application-json_data_scorertemplate_config_llmjudgeconfig_params_llmjudgeparams\}

###### max_tokens \{#operation-list_scorer_templates_v1_observability_scorer_templates_get_responses_200_application-json_data_scorertemplate_config_llmjudgeconfig_params_llmjudgeparams_max_tokens\}

###### random_seed \{#operation-list_scorer_templates_v1_observability_scorer_templates_get_responses_200_application-json_data_scorertemplate_config_llmjudgeconfig_params_llmjudgeparams_random_seed\}

###### temperature \{#operation-list_scorer_templates_v1_observability_scorer_templates_get_responses_200_application-json_data_scorertemplate_config_llmjudgeconfig_params_llmjudgeparams_temperature\}

###### top_p \{#operation-list_scorer_templates_v1_observability_scorer_templates_get_responses_200_application-json_data_scorertemplate_config_llmjudgeconfig_params_llmjudgeparams_top_p\}

###### prompt_template \{#operation-list_scorer_templates_v1_observability_scorer_templates_get_responses_200_application-json_data_scorertemplate_config_llmjudgeconfig_prompt_template\}

###### description \{#operation-list_scorer_templates_v1_observability_scorer_templates_get_responses_200_application-json_data_scorertemplate_description\}

###### name \{#operation-list_scorer_templates_v1_observability_scorer_templates_get_responses_200_application-json_data_scorertemplate_name\}

###### selector_hint \{#operation-list_scorer_templates_v1_observability_scorer_templates_get_responses_200_application-json_data_scorertemplate_selector_hint\}

###### slug \{#operation-list_scorer_templates_v1_observability_scorer_templates_get_responses_200_application-json_data_scorertemplate_slug\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### variables \{#operation-list_scorer_templates_v1_observability_scorer_templates_get_responses_200_application-json_data_scorertemplate_variables\}

##### ScorerTemplateVariable \{#operation-list_scorer_templates_v1_observability_scorer_templates_get_responses_200_application-json_data_scorertemplate_variables_scorertemplatevariable\}

###### description \{#operation-list_scorer_templates_v1_observability_scorer_templates_get_responses_200_application-json_data_scorertemplate_variables_scorertemplatevariable_description\}

###### name \{#operation-list_scorer_templates_v1_observability_scorer_templates_get_responses_200_application-json_data_scorertemplate_variables_scorertemplatevariable_name\}

### <b>GET</b> /v1/observability/scorer-templates/\{slug\} \{#operation-get_scorer_template_v1_observability_scorer_templates_slug_get\}

_Get a Mistral scorer template by slug_

Get a Mistral scorer template by slug

cURL

```curl
curl https://api.mistral.ai/v1/observability/scorer-templates/{slug} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_scorer_template_v1_observability_scorer_templates_slug_get_parameters\}

###### slug \{#operation-get_scorer_template_v1_observability_scorer_templates_slug_get_parameters_slug\}

#### Responses Examples \{#operation-get_scorer_template_v1_observability_scorer_templates_slug_get_responses-examples\}

200

```json
{
  "config": {
    "model": "ipsum eiusmod",
    "output_spec": {},
    "prompt_template": "consequat do"
  },
  "description": "reprehenderit ut dolore",
  "name": "occaecat dolor sit",
  "slug": "nostrud",
  "variables": [
    {
      "description": "aute aliqua aute commodo",
      "name": "irure"
    }
  ]
}
```

#### Responses \{#operation-get_scorer_template_v1_observability_scorer_templates_slug_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### config \{#operation-get_scorer_template_v1_observability_scorer_templates_slug_get_responses_200_application-json_config\}

##### LlmJudgeConfig \{#operation-get_scorer_template_v1_observability_scorer_templates_slug_get_responses_200_application-json_config_llmjudgeconfig\}

###### model \{#operation-get_scorer_template_v1_observability_scorer_templates_slug_get_responses_200_application-json_config_llmjudgeconfig_model\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### output_spec \{#operation-get_scorer_template_v1_observability_scorer_templates_slug_get_responses_200_application-json_config_llmjudgeconfig_output_spec\}

##### EvaluationBooleanResultSpec \{#operation-get_scorer_template_v1_observability_scorer_templates_slug_get_responses_200_application-json_config_llmjudgeconfig_output_spec_evaluationbooleanresultspec\}

###### type \{#operation-get_scorer_template_v1_observability_scorer_templates_slug_get_responses_200_application-json_config_llmjudgeconfig_output_spec_evaluationbooleanresultspec_type\}

_Default Value:_ `"boolean"`

##### EvaluationCategoricalResultSpec \{#operation-get_scorer_template_v1_observability_scorer_templates_slug_get_responses_200_application-json_config_llmjudgeconfig_output_spec_evaluationcategoricalresultspec\}

###### labels \{#operation-get_scorer_template_v1_observability_scorer_templates_slug_get_responses_200_application-json_config_llmjudgeconfig_output_spec_evaluationcategoricalresultspec_labels\}

###### type \{#operation-get_scorer_template_v1_observability_scorer_templates_slug_get_responses_200_application-json_config_llmjudgeconfig_output_spec_evaluationcategoricalresultspec_type\}

_Default Value:_ `"categorical"`

##### EvaluationNumericResultSpec \{#operation-get_scorer_template_v1_observability_scorer_templates_slug_get_responses_200_application-json_config_llmjudgeconfig_output_spec_evaluationnumericresultspec\}

###### max \{#operation-get_scorer_template_v1_observability_scorer_templates_slug_get_responses_200_application-json_config_llmjudgeconfig_output_spec_evaluationnumericresultspec_max\}

###### min \{#operation-get_scorer_template_v1_observability_scorer_templates_slug_get_responses_200_application-json_config_llmjudgeconfig_output_spec_evaluationnumericresultspec_min\}

###### type \{#operation-get_scorer_template_v1_observability_scorer_templates_slug_get_responses_200_application-json_config_llmjudgeconfig_output_spec_evaluationnumericresultspec_type\}

_Default Value:_ `"numeric"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### params \{#operation-get_scorer_template_v1_observability_scorer_templates_slug_get_responses_200_application-json_config_llmjudgeconfig_params\}

##### LlmJudgeParams \{#operation-get_scorer_template_v1_observability_scorer_templates_slug_get_responses_200_application-json_config_llmjudgeconfig_params_llmjudgeparams\}

###### max_tokens \{#operation-get_scorer_template_v1_observability_scorer_templates_slug_get_responses_200_application-json_config_llmjudgeconfig_params_llmjudgeparams_max_tokens\}

###### random_seed \{#operation-get_scorer_template_v1_observability_scorer_templates_slug_get_responses_200_application-json_config_llmjudgeconfig_params_llmjudgeparams_random_seed\}

###### temperature \{#operation-get_scorer_template_v1_observability_scorer_templates_slug_get_responses_200_application-json_config_llmjudgeconfig_params_llmjudgeparams_temperature\}

###### top_p \{#operation-get_scorer_template_v1_observability_scorer_templates_slug_get_responses_200_application-json_config_llmjudgeconfig_params_llmjudgeparams_top_p\}

###### prompt_template \{#operation-get_scorer_template_v1_observability_scorer_templates_slug_get_responses_200_application-json_config_llmjudgeconfig_prompt_template\}

###### description \{#operation-get_scorer_template_v1_observability_scorer_templates_slug_get_responses_200_application-json_description\}

###### name \{#operation-get_scorer_template_v1_observability_scorer_templates_slug_get_responses_200_application-json_name\}

###### selector_hint \{#operation-get_scorer_template_v1_observability_scorer_templates_slug_get_responses_200_application-json_selector_hint\}

###### slug \{#operation-get_scorer_template_v1_observability_scorer_templates_slug_get_responses_200_application-json_slug\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### variables \{#operation-get_scorer_template_v1_observability_scorer_templates_slug_get_responses_200_application-json_variables\}

##### ScorerTemplateVariable \{#operation-get_scorer_template_v1_observability_scorer_templates_slug_get_responses_200_application-json_variables_scorertemplatevariable\}

###### description \{#operation-get_scorer_template_v1_observability_scorer_templates_slug_get_responses_200_application-json_variables_scorertemplatevariable_description\}

###### name \{#operation-get_scorer_template_v1_observability_scorer_templates_slug_get_responses_200_application-json_variables_scorertemplatevariable_name\}
