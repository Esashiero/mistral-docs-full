# Workflows

Source: /api/endpoint/workflows

> Workflows API.

## Workflows Endpoints

Workflows API.

### <b>GET</b> /v1/workflows \{#operation-get_workflows_v1_workflows_get\}

_Get Workflows_

Get Workflows

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.getWorkflows({});

  for await (const page of result) {
    console.log(page);
  }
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

    res = mistral.workflows.get_workflows(include_shared=True, order="asc", limit=50, active_only=False)

    while res is not None:
        # Handle items

        res = res.next()

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_workflows_v1_workflows_get_parameters\}

###### status \{#operation-get_workflows_v1_workflows_get_parameters_status\}

Filter by workflow status

###### include_shared \{#operation-get_workflows_v1_workflows_get_parameters_include_shared\}

Whether to include shared workflows

###### available_in_chat_assistant \{#operation-get_workflows_v1_workflows_get_parameters_available_in_chat_assistant\}

Whether to only return workflows available in chat assistant

###### deployment_name \{#operation-get_workflows_v1_workflows_get_parameters_deployment_name\}

Filter by deployment name(s)

###### deployment_status \{#operation-get_workflows_v1_workflows_get_parameters_deployment_status\}

Filter by deployment activity. active=only active, inactive=only inactive, None=no filter

###### archived \{#operation-get_workflows_v1_workflows_get_parameters_archived\}

Filter by archived state. False=exclude archived, True=only archived, None=include all

###### tags \{#operation-get_workflows_v1_workflows_get_parameters_tags\}

Filter to workflows tagged with all listed tags (AND).

###### exclude_tags \{#operation-get_workflows_v1_workflows_get_parameters_exclude_tags\}

Exclude workflows tagged with any of the listed tags.

###### order \{#operation-get_workflows_v1_workflows_get_parameters_order\}

Sort direction

###### cursor \{#operation-get_workflows_v1_workflows_get_parameters_cursor\}

The cursor for pagination

###### limit \{#operation-get_workflows_v1_workflows_get_parameters_limit\}

The maximum number of workflows to return

###### active_only \{#operation-get_workflows_v1_workflows_get_parameters_active_only\}

Deprecated: use deployment_status instead

###### search \{#operation-get_workflows_v1_workflows_get_parameters_search\}

Fuzzy search query for workflow name, display name, description, or ID

#### Responses Examples \{#operation-get_workflows_v1_workflows_get_responses-examples\}

200

```json
{
  "next_cursor": null,
  "workflows": [
    {
      "archived": false,
      "display_name": "ipsum eiusmod",
      "id": "consequat do",
      "name": "reprehenderit ut dolore"
    }
  ]
}
```

#### Responses \{#operation-get_workflows_v1_workflows_get_responses\}

200

Successful Response

###### next_cursor \{#operation-get_workflows_v1_workflows_get_responses_200_application-json_next_cursor\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### workflows \{#operation-get_workflows_v1_workflows_get_responses_200_application-json_workflows\}

A list of workflows

##### WorkflowBasicDefinition \{#operation-get_workflows_v1_workflows_get_responses_200_application-json_workflows_workflowbasicdefinition\}

###### archived \{#operation-get_workflows_v1_workflows_get_responses_200_application-json_workflows_workflowbasicdefinition_archived\}

Whether the workflow is archived

###### description \{#operation-get_workflows_v1_workflows_get_responses_200_application-json_workflows_workflowbasicdefinition_description\}

A description of the workflow

###### display_name \{#operation-get_workflows_v1_workflows_get_responses_200_application-json_workflows_workflowbasicdefinition_display_name\}

The display name of the workflow

###### id \{#operation-get_workflows_v1_workflows_get_responses_200_application-json_workflows_workflowbasicdefinition_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### metadata \{#operation-get_workflows_v1_workflows_get_responses_200_application-json_workflows_workflowbasicdefinition_metadata\}

##### WorkflowMetadata \{#operation-get_workflows_v1_workflows_get_responses_200_application-json_workflows_workflowbasicdefinition_metadata_workflowmetadata\}

###### shared_namespace \{#operation-get_workflows_v1_workflows_get_responses_200_application-json_workflows_workflowbasicdefinition_metadata_workflowmetadata_shared_namespace\}

Namespace for shared workflows, None if user-owned

###### name \{#operation-get_workflows_v1_workflows_get_responses_200_application-json_workflows_workflowbasicdefinition_name\}

The name of the workflow

###### tags \{#operation-get_workflows_v1_workflows_get_responses_200_application-json_workflows_workflowbasicdefinition_tags\}

Workflow tags

### <b>GET</b> /v1/workflows/registrations \{#operation-get_workflow_registrations_v1_workflows_registrations_get\}

_Get Workflow Registrations_

Get Workflow Registrations

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.getWorkflowRegistrations({});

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

    res = mistral.workflows.get_workflow_registrations(active_only=False, include_shared=True, with_workflow=False, limit=50)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/registrations \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_workflow_registrations_v1_workflows_registrations_get_parameters\}

###### workflow_id \{#operation-get_workflow_registrations_v1_workflows_registrations_get_parameters_workflow_id\}

The workflow ID to filter by

###### task_queue \{#operation-get_workflow_registrations_v1_workflows_registrations_get_parameters_task_queue\}

The task queue to filter by

###### active_only \{#operation-get_workflow_registrations_v1_workflows_registrations_get_parameters_active_only\}

Whether to only return active workflows versions

###### include_shared \{#operation-get_workflow_registrations_v1_workflows_registrations_get_parameters_include_shared\}

Whether to include shared workflow versions

###### workflow_name \{#operation-get_workflow_registrations_v1_workflows_registrations_get_parameters_workflow_name\}

Exact workflow name to filter by

###### workflow_search \{#operation-get_workflow_registrations_v1_workflows_registrations_get_parameters_workflow_search\}

The workflow name to filter by

###### archived \{#operation-get_workflow_registrations_v1_workflows_registrations_get_parameters_archived\}

Filter by archived state. False=exclude archived, True=only archived, None=include all

###### with_workflow \{#operation-get_workflow_registrations_v1_workflows_registrations_get_parameters_with_workflow\}

Whether to include the workflow definition

###### available_in_chat_assistant \{#operation-get_workflow_registrations_v1_workflows_registrations_get_parameters_available_in_chat_assistant\}

Whether to only return workflows available in chat assistant

###### exclude_tags \{#operation-get_workflow_registrations_v1_workflows_registrations_get_parameters_exclude_tags\}

Exclude registrations of workflows tagged with any of the listed tags.

###### limit \{#operation-get_workflow_registrations_v1_workflows_registrations_get_parameters_limit\}

The maximum number of workflows versions to return

###### cursor \{#operation-get_workflow_registrations_v1_workflows_registrations_get_parameters_cursor\}

The cursor for pagination

#### Responses Examples \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses-examples\}

200

```json
{
  "next_cursor": null,
  "workflow_registrations": [
    {
      "definition": {
        "input_schema": [
          null
        ]
      },
      "id": "ipsum eiusmod",
      "workflow_id": "consequat do"
    }
  ],
  "workflow_versions": [
    {
      "definition": {
        "input_schema": [
          null
        ]
      },
      "id": "reprehenderit ut dolore",
      "workflow_id": "occaecat dolor sit"
    }
  ]
}
```

#### Responses \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses\}

200

Successful Response

###### next_cursor \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_next_cursor\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### workflow_registrations \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations\}

A list of workflow registrations

##### WorkflowRegistration \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration\}

###### compatible_with_chat_assistant \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_compatible_with_chat_assistant\}

Whether the workflow is compatible with chat assistant

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### definition \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_definition\}

##### WorkflowCodeDefinition \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_definition_workflowcodedefinition\}

###### enforce_determinism \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_definition_workflowcodedefinition_enforce_determinism\}

Whether the workflow enforces deterministic execution

_Default Value:_ `false`

###### execution_timeout \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_definition_workflowcodedefinition_execution_timeout\}

Maximum total execution time including retries and continue-as-new

###### input_schema \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_definition_workflowcodedefinition_input_schema\}

Input schema of the workflow's run method

###### on_behalf_of \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_definition_workflowcodedefinition_on_behalf_of\}

Whether the workflow must run associated to a user's identity

_Default Value:_ `false`

###### output_schema \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_definition_workflowcodedefinition_output_schema\}

Output schema of the workflow's run method

###### plugin_metadata \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_definition_workflowcodedefinition_plugin_metadata\}

Plugin-specific metadata (e.g. connector declarations)

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### queries \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_definition_workflowcodedefinition_queries\}

Query handlers defined by the workflow

##### QueryDefinition \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_definition_workflowcodedefinition_queries_querydefinition\}

###### description \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_definition_workflowcodedefinition_queries_querydefinition_description\}

Description of the query

###### input_schema \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_definition_workflowcodedefinition_queries_querydefinition_input_schema\}

Input JSON schema of the query's model

###### name \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_definition_workflowcodedefinition_queries_querydefinition_name\}

Name of the query

###### output_schema \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_definition_workflowcodedefinition_queries_querydefinition_output_schema\}

Output JSON schema of the query's model

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### signals \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_definition_workflowcodedefinition_signals\}

Signal handlers defined by the workflow

##### SignalDefinition \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_definition_workflowcodedefinition_signals_signaldefinition\}

###### description \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_definition_workflowcodedefinition_signals_signaldefinition_description\}

Description of the signal

###### input_schema \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_definition_workflowcodedefinition_signals_signaldefinition_input_schema\}

Input JSON schema of the signal's model

###### name \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_definition_workflowcodedefinition_signals_signaldefinition_name\}

Name of the signal

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### updates \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_definition_workflowcodedefinition_updates\}

Update handlers defined by the workflow

##### UpdateDefinition \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_definition_workflowcodedefinition_updates_updatedefinition\}

###### description \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_definition_workflowcodedefinition_updates_updatedefinition_description\}

Description of the update

###### input_schema \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_definition_workflowcodedefinition_updates_updatedefinition_input_schema\}

Input JSON schema of the update's model

###### name \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_definition_workflowcodedefinition_updates_updatedefinition_name\}

Name of the update

###### output_schema \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_definition_workflowcodedefinition_updates_updatedefinition_output_schema\}

Output JSON schema of the update's model

###### deployment_id \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_deployment_id\}

Deprecated. Use deployment_name instead. Will be removed in a future release.

###### deployment_name \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_deployment_name\}

Name of the deployment this registration belongs to

###### id \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_id\}

Unique identifier of the workflow registration

###### task_queue \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_task_queue\}

Deprecated. Use deployment_name instead. Will be removed in a future release.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### workflow \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_workflow\}

Workflow of the workflow registration

##### Workflow \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_workflow_workflow\}

Workflow of the workflow registration

###### archived \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_workflow_workflow_archived\}

Whether the workflow is archived

_Default Value:_ `false`

###### available_in_chat_assistant \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_workflow_workflow_available_in_chat_assistant\}

Whether the workflow is available in chat assistant

_Default Value:_ `false`

###### customer_id \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_workflow_workflow_customer_id\}

Customer ID of the workflow

###### description \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_workflow_workflow_description\}

Description of the workflow

###### display_name \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_workflow_workflow_display_name\}

Display name of the workflow

###### id \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_workflow_workflow_id\}

Unique identifier of the workflow

###### is_technical \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_workflow_workflow_is_technical\}

Whether the workflow is technical (e.g. SDK-managed)

_Default Value:_ `false`

###### name \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_workflow_workflow_name\}

Name of the workflow

###### shared_namespace \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_workflow_workflow_shared_namespace\}

Reserved namespace for shared workflows (e.g., 'shared:my-shared-workflow')

###### tags \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_workflow_workflow_tags\}

Tags for filtering and discovery

###### type \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_workflow_workflow_type\}

###### workspace_id \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_workflow_workflow_workspace_id\}

Workspace ID of the workflow

###### workflow_id \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_registrations_workflowregistration_workflow_id\}

Workflow ID of the workflow

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### workflow_versions \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions\}

A list of workflow registrations

##### WorkflowRegistration \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration\}

###### compatible_with_chat_assistant \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_compatible_with_chat_assistant\}

Whether the workflow is compatible with chat assistant

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### definition \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_definition\}

##### WorkflowCodeDefinition \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_definition_workflowcodedefinition\}

###### enforce_determinism \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_definition_workflowcodedefinition_enforce_determinism\}

Whether the workflow enforces deterministic execution

_Default Value:_ `false`

###### execution_timeout \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_definition_workflowcodedefinition_execution_timeout\}

Maximum total execution time including retries and continue-as-new

###### input_schema \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_definition_workflowcodedefinition_input_schema\}

Input schema of the workflow's run method

###### on_behalf_of \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_definition_workflowcodedefinition_on_behalf_of\}

Whether the workflow must run associated to a user's identity

_Default Value:_ `false`

###### output_schema \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_definition_workflowcodedefinition_output_schema\}

Output schema of the workflow's run method

###### plugin_metadata \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_definition_workflowcodedefinition_plugin_metadata\}

Plugin-specific metadata (e.g. connector declarations)

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### queries \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_definition_workflowcodedefinition_queries\}

Query handlers defined by the workflow

##### QueryDefinition \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_definition_workflowcodedefinition_queries_querydefinition\}

###### description \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_definition_workflowcodedefinition_queries_querydefinition_description\}

Description of the query

###### input_schema \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_definition_workflowcodedefinition_queries_querydefinition_input_schema\}

Input JSON schema of the query's model

###### name \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_definition_workflowcodedefinition_queries_querydefinition_name\}

Name of the query

###### output_schema \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_definition_workflowcodedefinition_queries_querydefinition_output_schema\}

Output JSON schema of the query's model

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### signals \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_definition_workflowcodedefinition_signals\}

Signal handlers defined by the workflow

##### SignalDefinition \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_definition_workflowcodedefinition_signals_signaldefinition\}

###### description \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_definition_workflowcodedefinition_signals_signaldefinition_description\}

Description of the signal

###### input_schema \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_definition_workflowcodedefinition_signals_signaldefinition_input_schema\}

Input JSON schema of the signal's model

###### name \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_definition_workflowcodedefinition_signals_signaldefinition_name\}

Name of the signal

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### updates \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_definition_workflowcodedefinition_updates\}

Update handlers defined by the workflow

##### UpdateDefinition \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_definition_workflowcodedefinition_updates_updatedefinition\}

###### description \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_definition_workflowcodedefinition_updates_updatedefinition_description\}

Description of the update

###### input_schema \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_definition_workflowcodedefinition_updates_updatedefinition_input_schema\}

Input JSON schema of the update's model

###### name \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_definition_workflowcodedefinition_updates_updatedefinition_name\}

Name of the update

###### output_schema \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_definition_workflowcodedefinition_updates_updatedefinition_output_schema\}

Output JSON schema of the update's model

###### deployment_id \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_deployment_id\}

Deprecated. Use deployment_name instead. Will be removed in a future release.

###### deployment_name \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_deployment_name\}

Name of the deployment this registration belongs to

###### id \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_id\}

Unique identifier of the workflow registration

###### task_queue \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_task_queue\}

Deprecated. Use deployment_name instead. Will be removed in a future release.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### workflow \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_workflow\}

Workflow of the workflow registration

##### Workflow \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_workflow_workflow\}

Workflow of the workflow registration

###### archived \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_workflow_workflow_archived\}

Whether the workflow is archived

_Default Value:_ `false`

###### available_in_chat_assistant \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_workflow_workflow_available_in_chat_assistant\}

Whether the workflow is available in chat assistant

_Default Value:_ `false`

###### customer_id \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_workflow_workflow_customer_id\}

Customer ID of the workflow

###### description \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_workflow_workflow_description\}

Description of the workflow

###### display_name \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_workflow_workflow_display_name\}

Display name of the workflow

###### id \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_workflow_workflow_id\}

Unique identifier of the workflow

###### is_technical \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_workflow_workflow_is_technical\}

Whether the workflow is technical (e.g. SDK-managed)

_Default Value:_ `false`

###### name \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_workflow_workflow_name\}

Name of the workflow

###### shared_namespace \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_workflow_workflow_shared_namespace\}

Reserved namespace for shared workflows (e.g., 'shared:my-shared-workflow')

###### tags \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_workflow_workflow_tags\}

Tags for filtering and discovery

###### type \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_workflow_workflow_type\}

###### workspace_id \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_workflow_workflow_workspace_id\}

Workspace ID of the workflow

###### workflow_id \{#operation-get_workflow_registrations_v1_workflows_registrations_get_responses_200_application-json_workflow_versions_workflowregistration_workflow_id\}

Workflow ID of the workflow

### <b>POST</b> /v1/workflows/\{workflow\_identifier\}/execute \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post\}

_Execute Workflow_

Execute Workflow

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.executeWorkflow({
    workflowIdentifier: "<value>",
    workflowExecutionRequest: {},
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

    res = mistral.workflows.execute_workflow(workflow_identifier="<value>", wait_for_result=False, force_new_trace=False)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/{workflow_identifier}/execute \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Parameters \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_parameters\}

###### workflow_identifier \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_parameters_workflow_identifier\}

#### Request Example \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_request-examples\}

```json
{}
```

#### Request Body \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_request\}

###### call_context \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_request_call_context\}

Cleartext technical values (ids, flags) for the code this call runs, read with `get_call_context()`. Not covered by payload encryption: never put customer content here.

###### custom_tracing_attributes \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_request_custom_tracing_attributes\}

###### deployment_name \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_request_deployment_name\}

Name of the deployment to route this execution to

###### execution_id \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_request_execution_id\}

Allows you to specify a custom execution ID. If not provided, a random ID will be generated.

###### extensions \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_request_extensions\}

Plugin-specific data to propagate into WorkflowContext.extensions at execution time.

###### force_new_trace \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_request_force_new_trace\}

If true, ignore the caller's trace context and start a new, independent trace for this execution instead of joining the caller's trace.

_Default Value:_ `false`

###### input \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_request_input\}

The input to the workflow. This should be a dictionary or a BaseModel that matches the workflow's input schema.

###### task_queue \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_request_task_queue\}

Deprecated. Use deployment_name instead.

###### timeout_seconds \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_request_timeout_seconds\}

Maximum time to wait for completion when wait_for_result is true.

###### traceparent \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_request_traceparent\}

W3C trace context to join this execution to the caller's trace. Ignored when force_new_trace is set.

###### wait_for_result \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_request_wait_for_result\}

If true, wait for the workflow to complete and return the result directly.

_Default Value:_ `false`

#### Responses Examples \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_responses-examples\}

200

```json
{
  "end_time": null,
  "execution_id": "ipsum eiusmod",
  "result": null,
  "root_execution_id": "consequat do",
  "start_time": "2025-10-07T20:56:01.974Z",
  "status": "RUNNING",
  "workflow_name": "reprehenderit ut dolore"
}
```

#### Responses \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_responses\}

200

<FrontMatterDisplayType
/>

Successful Response

##### WorkflowExecutionResponse \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_responses_200_application-json_workflowexecutionresponse\}

###### deployment_name \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_responses_200_application-json_workflowexecutionresponse_deployment_name\}

The name of the deployment that ran this execution

###### end_time \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_responses_200_application-json_workflowexecutionresponse_end_time\}

The end time of the workflow execution, if available

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### error \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_responses_200_application-json_workflowexecutionresponse_error\}

Why the execution stopped, when the API can tell. Today only WF_1116: Billing's spend check terminated its latest run before any worker ran it.

##### ExecutionError \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_responses_200_application-json_workflowexecutionresponse_error_executionerror\}

Why the execution stopped, when the API can tell. Today only WF_1116: Billing's spend check terminated its latest run before any worker ran it.

###### code \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_responses_200_application-json_workflowexecutionresponse_error_executionerror_code\}

The error code, such as WF_1116

###### detail \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_responses_200_application-json_workflowexecutionresponse_error_executionerror_detail\}

What stopped the execution, and what to do about it

###### execution_id \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_responses_200_application-json_workflowexecutionresponse_execution_id\}

The ID of the workflow execution

###### parent_execution_id \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_responses_200_application-json_workflowexecutionresponse_parent_execution_id\}

The parent execution ID of the workflow execution

###### result \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_responses_200_application-json_workflowexecutionresponse_result\}

The result of the workflow execution, if available

###### root_execution_id \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_responses_200_application-json_workflowexecutionresponse_root_execution_id\}

The root execution ID of the workflow execution

###### run_id \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_responses_200_application-json_workflowexecutionresponse_run_id\}

The unique run identifier (database UUID)

###### search_keys \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_responses_200_application-json_workflowexecutionresponse_search_keys\}

The execution's search keys (metadata), if requested via include_search_keys.

###### start_time \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_responses_200_application-json_workflowexecutionresponse_start_time\}

The start time of the workflow execution

###### status \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_responses_200_application-json_workflowexecutionresponse_status\}

The status of the workflow execution

###### total_duration_ms \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_responses_200_application-json_workflowexecutionresponse_total_duration_ms\}

The total duration of the trace in milliseconds

###### user_id \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_responses_200_application-json_workflowexecutionresponse_user_id\}

The ID of the user who triggered the execution

###### workflow_id \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_responses_200_application-json_workflowexecutionresponse_workflow_id\}

The ID of the workflow

###### workflow_name \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_responses_200_application-json_workflowexecutionresponse_workflow_name\}

The name of the workflow

##### WorkflowExecutionSyncResponse \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_responses_200_application-json_workflowexecutionsyncresponse\}

Response model for synchronous workflow execution

###### execution_id \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_responses_200_application-json_workflowexecutionsyncresponse_execution_id\}

ID of the workflow execution

###### result \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_responses_200_application-json_workflowexecutionsyncresponse_result\}

The result of the workflow execution

###### workflow_name \{#operation-execute_workflow_v1_workflows_workflow_identifier_execute_post_responses_200_application-json_workflowexecutionsyncresponse_workflow_name\}

Name of the workflow that was executed

### <b>POST</b> /v1/workflows/registrations/\{workflow\_registration\_id\}/execute \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post\}

_Execute Workflow Registration_

Execute Workflow Registration

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.executeWorkflowRegistration({
    workflowRegistrationId: "de11d76a-e0fb-44dd-abd9-2e75fc275b94",
    workflowExecutionRequest: {},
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

    res = mistral.workflows.execute_workflow_registration(workflow_registration_id="de11d76a-e0fb-44dd-abd9-2e75fc275b94", wait_for_result=False, force_new_trace=False)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/registrations/{workflow_registration_id}/execute \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Parameters \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_parameters\}

###### workflow_registration_id \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_parameters_workflow_registration_id\}

#### Request Example \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_request-examples\}

```json
{}
```

#### Request Body \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_request\}

###### call_context \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_request_call_context\}

Cleartext technical values (ids, flags) for the code this call runs, read with `get_call_context()`. Not covered by payload encryption: never put customer content here.

###### custom_tracing_attributes \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_request_custom_tracing_attributes\}

###### deployment_name \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_request_deployment_name\}

Name of the deployment to route this execution to

###### execution_id \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_request_execution_id\}

Allows you to specify a custom execution ID. If not provided, a random ID will be generated.

###### extensions \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_request_extensions\}

Plugin-specific data to propagate into WorkflowContext.extensions at execution time.

###### force_new_trace \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_request_force_new_trace\}

If true, ignore the caller's trace context and start a new, independent trace for this execution instead of joining the caller's trace.

_Default Value:_ `false`

###### input \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_request_input\}

The input to the workflow. This should be a dictionary or a BaseModel that matches the workflow's input schema.

###### task_queue \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_request_task_queue\}

Deprecated. Use deployment_name instead.

###### timeout_seconds \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_request_timeout_seconds\}

Maximum time to wait for completion when wait_for_result is true.

###### traceparent \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_request_traceparent\}

W3C trace context to join this execution to the caller's trace. Ignored when force_new_trace is set.

###### wait_for_result \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_request_wait_for_result\}

If true, wait for the workflow to complete and return the result directly.

_Default Value:_ `false`

#### Responses Examples \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_responses-examples\}

200

```json
{
  "end_time": null,
  "execution_id": "ipsum eiusmod",
  "result": null,
  "root_execution_id": "consequat do",
  "start_time": "2025-10-07T20:56:01.974Z",
  "status": "RUNNING",
  "workflow_name": "reprehenderit ut dolore"
}
```

#### Responses \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_responses\}

200

<FrontMatterDisplayType
/>

Successful Response

##### WorkflowExecutionResponse \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_responses_200_application-json_workflowexecutionresponse\}

###### deployment_name \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_responses_200_application-json_workflowexecutionresponse_deployment_name\}

The name of the deployment that ran this execution

###### end_time \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_responses_200_application-json_workflowexecutionresponse_end_time\}

The end time of the workflow execution, if available

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### error \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_responses_200_application-json_workflowexecutionresponse_error\}

Why the execution stopped, when the API can tell. Today only WF_1116: Billing's spend check terminated its latest run before any worker ran it.

##### ExecutionError \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_responses_200_application-json_workflowexecutionresponse_error_executionerror\}

Why the execution stopped, when the API can tell. Today only WF_1116: Billing's spend check terminated its latest run before any worker ran it.

###### code \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_responses_200_application-json_workflowexecutionresponse_error_executionerror_code\}

The error code, such as WF_1116

###### detail \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_responses_200_application-json_workflowexecutionresponse_error_executionerror_detail\}

What stopped the execution, and what to do about it

###### execution_id \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_responses_200_application-json_workflowexecutionresponse_execution_id\}

The ID of the workflow execution

###### parent_execution_id \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_responses_200_application-json_workflowexecutionresponse_parent_execution_id\}

The parent execution ID of the workflow execution

###### result \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_responses_200_application-json_workflowexecutionresponse_result\}

The result of the workflow execution, if available

###### root_execution_id \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_responses_200_application-json_workflowexecutionresponse_root_execution_id\}

The root execution ID of the workflow execution

###### run_id \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_responses_200_application-json_workflowexecutionresponse_run_id\}

The unique run identifier (database UUID)

###### search_keys \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_responses_200_application-json_workflowexecutionresponse_search_keys\}

The execution's search keys (metadata), if requested via include_search_keys.

###### start_time \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_responses_200_application-json_workflowexecutionresponse_start_time\}

The start time of the workflow execution

###### status \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_responses_200_application-json_workflowexecutionresponse_status\}

The status of the workflow execution

###### total_duration_ms \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_responses_200_application-json_workflowexecutionresponse_total_duration_ms\}

The total duration of the trace in milliseconds

###### user_id \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_responses_200_application-json_workflowexecutionresponse_user_id\}

The ID of the user who triggered the execution

###### workflow_id \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_responses_200_application-json_workflowexecutionresponse_workflow_id\}

The ID of the workflow

###### workflow_name \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_responses_200_application-json_workflowexecutionresponse_workflow_name\}

The name of the workflow

##### WorkflowExecutionSyncResponse \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_responses_200_application-json_workflowexecutionsyncresponse\}

Response model for synchronous workflow execution

###### execution_id \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_responses_200_application-json_workflowexecutionsyncresponse_execution_id\}

ID of the workflow execution

###### result \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_responses_200_application-json_workflowexecutionsyncresponse_result\}

The result of the workflow execution

###### workflow_name \{#operation-execute_workflow_registration_v1_workflows_registrations_workflow_registration_id_execute_post_responses_200_application-json_workflowexecutionsyncresponse_workflow_name\}

Name of the workflow that was executed

### <b>GET</b> /v1/workflows/\{workflow\_identifier\} \{#operation-get_workflow_v1_workflows_workflow_identifier_get\}

_Get Workflow_

Get Workflow

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.getWorkflow({
    workflowIdentifier: "<value>",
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

    res = mistral.workflows.get_workflow(workflow_identifier="<value>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/{workflow_identifier} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_workflow_v1_workflows_workflow_identifier_get_parameters\}

###### workflow_identifier \{#operation-get_workflow_v1_workflows_workflow_identifier_get_parameters_workflow_identifier\}

#### Responses Examples \{#operation-get_workflow_v1_workflows_workflow_identifier_get_responses-examples\}

200

```json
{
  "workflow": {
    "active": false,
    "customer_id": "ipsum eiusmod",
    "display_name": "consequat do",
    "id": "reprehenderit ut dolore",
    "name": "occaecat dolor sit",
    "type": "code",
    "workspace_id": "nostrud"
  }
}
```

#### Responses \{#operation-get_workflow_v1_workflows_workflow_identifier_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### workflow \{#operation-get_workflow_v1_workflows_workflow_identifier_get_responses_200_application-json_workflow\}

##### WorkflowWithWorkerStatus \{#operation-get_workflow_v1_workflows_workflow_identifier_get_responses_200_application-json_workflow_workflowwithworkerstatus\}

###### active \{#operation-get_workflow_v1_workflows_workflow_identifier_get_responses_200_application-json_workflow_workflowwithworkerstatus_active\}

Whether the workflow is active

###### archived \{#operation-get_workflow_v1_workflows_workflow_identifier_get_responses_200_application-json_workflow_workflowwithworkerstatus_archived\}

Whether the workflow is archived

_Default Value:_ `false`

###### available_in_chat_assistant \{#operation-get_workflow_v1_workflows_workflow_identifier_get_responses_200_application-json_workflow_workflowwithworkerstatus_available_in_chat_assistant\}

Whether the workflow is available in chat assistant

_Default Value:_ `false`

###### customer_id \{#operation-get_workflow_v1_workflows_workflow_identifier_get_responses_200_application-json_workflow_workflowwithworkerstatus_customer_id\}

Customer ID of the workflow

###### description \{#operation-get_workflow_v1_workflows_workflow_identifier_get_responses_200_application-json_workflow_workflowwithworkerstatus_description\}

Description of the workflow

###### display_name \{#operation-get_workflow_v1_workflows_workflow_identifier_get_responses_200_application-json_workflow_workflowwithworkerstatus_display_name\}

Display name of the workflow

###### id \{#operation-get_workflow_v1_workflows_workflow_identifier_get_responses_200_application-json_workflow_workflowwithworkerstatus_id\}

Unique identifier of the workflow

###### is_technical \{#operation-get_workflow_v1_workflows_workflow_identifier_get_responses_200_application-json_workflow_workflowwithworkerstatus_is_technical\}

Whether the workflow is technical (e.g. SDK-managed)

_Default Value:_ `false`

###### name \{#operation-get_workflow_v1_workflows_workflow_identifier_get_responses_200_application-json_workflow_workflowwithworkerstatus_name\}

Name of the workflow

###### shared_namespace \{#operation-get_workflow_v1_workflows_workflow_identifier_get_responses_200_application-json_workflow_workflowwithworkerstatus_shared_namespace\}

Reserved namespace for shared workflows (e.g., 'shared:my-shared-workflow')

###### tags \{#operation-get_workflow_v1_workflows_workflow_identifier_get_responses_200_application-json_workflow_workflowwithworkerstatus_tags\}

Tags for filtering and discovery

###### type \{#operation-get_workflow_v1_workflows_workflow_identifier_get_responses_200_application-json_workflow_workflowwithworkerstatus_type\}

###### workspace_id \{#operation-get_workflow_v1_workflows_workflow_identifier_get_responses_200_application-json_workflow_workflowwithworkerstatus_workspace_id\}

Workspace ID of the workflow

### <b>PUT</b> /v1/workflows/\{workflow\_identifier\} \{#operation-update_workflow_v1_workflows_workflow_identifier_put\}

_Update Workflow_

Update Workflow

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.updateWorkflow({
    workflowIdentifier: "<value>",
    workflowUpdateRequest: {},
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

    res = mistral.workflows.update_workflow(workflow_identifier="<value>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/{workflow_identifier} \
 -X PUT \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Parameters \{#operation-update_workflow_v1_workflows_workflow_identifier_put_parameters\}

###### workflow_identifier \{#operation-update_workflow_v1_workflows_workflow_identifier_put_parameters_workflow_identifier\}

#### Request Example \{#operation-update_workflow_v1_workflows_workflow_identifier_put_request-examples\}

```json
{}
```

#### Request Body \{#operation-update_workflow_v1_workflows_workflow_identifier_put_request\}

###### available_in_chat_assistant \{#operation-update_workflow_v1_workflows_workflow_identifier_put_request_available_in_chat_assistant\}

Whether to make the workflow available in the chat assistant

###### description \{#operation-update_workflow_v1_workflows_workflow_identifier_put_request_description\}

New description value

###### display_name \{#operation-update_workflow_v1_workflows_workflow_identifier_put_request_display_name\}

New display name value

###### tags \{#operation-update_workflow_v1_workflows_workflow_identifier_put_request_tags\}

New tags. Replaces the existing tag list.

#### Responses Examples \{#operation-update_workflow_v1_workflows_workflow_identifier_put_responses-examples\}

200

```json
{
  "workflow": null
}
```

#### Responses \{#operation-update_workflow_v1_workflows_workflow_identifier_put_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### workflow \{#operation-update_workflow_v1_workflows_workflow_identifier_put_responses_200_application-json_workflow\}

Workflow of the workflow registration

##### Workflow \{#operation-update_workflow_v1_workflows_workflow_identifier_put_responses_200_application-json_workflow_workflow\}

Workflow of the workflow registration

###### archived \{#operation-update_workflow_v1_workflows_workflow_identifier_put_responses_200_application-json_workflow_workflow_archived\}

Whether the workflow is archived

_Default Value:_ `false`

###### available_in_chat_assistant \{#operation-update_workflow_v1_workflows_workflow_identifier_put_responses_200_application-json_workflow_workflow_available_in_chat_assistant\}

Whether the workflow is available in chat assistant

_Default Value:_ `false`

###### customer_id \{#operation-update_workflow_v1_workflows_workflow_identifier_put_responses_200_application-json_workflow_workflow_customer_id\}

Customer ID of the workflow

###### description \{#operation-update_workflow_v1_workflows_workflow_identifier_put_responses_200_application-json_workflow_workflow_description\}

Description of the workflow

###### display_name \{#operation-update_workflow_v1_workflows_workflow_identifier_put_responses_200_application-json_workflow_workflow_display_name\}

Display name of the workflow

###### id \{#operation-update_workflow_v1_workflows_workflow_identifier_put_responses_200_application-json_workflow_workflow_id\}

Unique identifier of the workflow

###### is_technical \{#operation-update_workflow_v1_workflows_workflow_identifier_put_responses_200_application-json_workflow_workflow_is_technical\}

Whether the workflow is technical (e.g. SDK-managed)

_Default Value:_ `false`

###### name \{#operation-update_workflow_v1_workflows_workflow_identifier_put_responses_200_application-json_workflow_workflow_name\}

Name of the workflow

###### shared_namespace \{#operation-update_workflow_v1_workflows_workflow_identifier_put_responses_200_application-json_workflow_workflow_shared_namespace\}

Reserved namespace for shared workflows (e.g., 'shared:my-shared-workflow')

###### tags \{#operation-update_workflow_v1_workflows_workflow_identifier_put_responses_200_application-json_workflow_workflow_tags\}

Tags for filtering and discovery

###### type \{#operation-update_workflow_v1_workflows_workflow_identifier_put_responses_200_application-json_workflow_workflow_type\}

###### workspace_id \{#operation-update_workflow_v1_workflows_workflow_identifier_put_responses_200_application-json_workflow_workflow_workspace_id\}

Workspace ID of the workflow

### <b>GET</b> /v1/workflows/registrations/\{workflow\_registration\_id\} \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get\}

_Get Workflow Registration_

Get Workflow Registration

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.getWorkflowRegistration({
    workflowRegistrationId: "c4d86c40-960f-4e9a-9d6f-ad8342d7aa83",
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

    res = mistral.workflows.get_workflow_registration(workflow_registration_id="c4d86c40-960f-4e9a-9d6f-ad8342d7aa83", with_workflow=False, include_shared=True)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/registrations/{workflow_registration_id} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_parameters\}

###### workflow_registration_id \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_parameters_workflow_registration_id\}

###### with_workflow \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_parameters_with_workflow\}

Whether to include the workflow definition

###### include_shared \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_parameters_include_shared\}

Whether to include shared workflow versions

#### Responses Examples \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses-examples\}

200

```json
{
  "workflow_registration": {
    "active": false,
    "definition": {
      "input_schema": [
        null
      ]
    },
    "id": "ipsum eiusmod",
    "workflow_id": "consequat do"
  },
  "workflow_version": {
    "active": false,
    "definition": {
      "input_schema": [
        null
      ]
    },
    "id": "reprehenderit ut dolore",
    "workflow_id": "occaecat dolor sit"
  }
}
```

#### Responses \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### workflow_registration \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration\}

##### WorkflowRegistrationWithWorkerStatus \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus\}

###### active \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_active\}

Whether the workflow registration is active

###### compatible_with_chat_assistant \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_compatible_with_chat_assistant\}

Whether the workflow is compatible with chat assistant

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### definition \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_definition\}

##### WorkflowCodeDefinition \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_definition_workflowcodedefinition\}

###### enforce_determinism \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_enforce_determinism\}

Whether the workflow enforces deterministic execution

_Default Value:_ `false`

###### execution_timeout \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_execution_timeout\}

Maximum total execution time including retries and continue-as-new

###### input_schema \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_input_schema\}

Input schema of the workflow's run method

###### on_behalf_of \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_on_behalf_of\}

Whether the workflow must run associated to a user's identity

_Default Value:_ `false`

###### output_schema \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_output_schema\}

Output schema of the workflow's run method

###### plugin_metadata \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_plugin_metadata\}

Plugin-specific metadata (e.g. connector declarations)

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### queries \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_queries\}

Query handlers defined by the workflow

##### QueryDefinition \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_queries_querydefinition\}

###### description \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_queries_querydefinition_description\}

Description of the query

###### input_schema \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_queries_querydefinition_input_schema\}

Input JSON schema of the query's model

###### name \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_queries_querydefinition_name\}

Name of the query

###### output_schema \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_queries_querydefinition_output_schema\}

Output JSON schema of the query's model

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### signals \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_signals\}

Signal handlers defined by the workflow

##### SignalDefinition \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_signals_signaldefinition\}

###### description \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_signals_signaldefinition_description\}

Description of the signal

###### input_schema \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_signals_signaldefinition_input_schema\}

Input JSON schema of the signal's model

###### name \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_signals_signaldefinition_name\}

Name of the signal

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### updates \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_updates\}

Update handlers defined by the workflow

##### UpdateDefinition \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_updates_updatedefinition\}

###### description \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_updates_updatedefinition_description\}

Description of the update

###### input_schema \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_updates_updatedefinition_input_schema\}

Input JSON schema of the update's model

###### name \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_updates_updatedefinition_name\}

Name of the update

###### output_schema \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_updates_updatedefinition_output_schema\}

Output JSON schema of the update's model

###### deployment_id \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_deployment_id\}

Deprecated. Use deployment_name instead. Will be removed in a future release.

###### deployment_name \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_deployment_name\}

Name of the deployment this registration belongs to

###### id \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_id\}

Unique identifier of the workflow registration

###### task_queue \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_task_queue\}

Deprecated. Use deployment_name instead. Will be removed in a future release.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### workflow \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_workflow\}

Workflow of the workflow registration

##### Workflow \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_workflow_workflow\}

Workflow of the workflow registration

###### archived \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_workflow_workflow_archived\}

Whether the workflow is archived

_Default Value:_ `false`

###### available_in_chat_assistant \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_workflow_workflow_available_in_chat_assistant\}

Whether the workflow is available in chat assistant

_Default Value:_ `false`

###### customer_id \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_workflow_workflow_customer_id\}

Customer ID of the workflow

###### description \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_workflow_workflow_description\}

Description of the workflow

###### display_name \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_workflow_workflow_display_name\}

Display name of the workflow

###### id \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_workflow_workflow_id\}

Unique identifier of the workflow

###### is_technical \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_workflow_workflow_is_technical\}

Whether the workflow is technical (e.g. SDK-managed)

_Default Value:_ `false`

###### name \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_workflow_workflow_name\}

Name of the workflow

###### shared_namespace \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_workflow_workflow_shared_namespace\}

Reserved namespace for shared workflows (e.g., 'shared:my-shared-workflow')

###### tags \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_workflow_workflow_tags\}

Tags for filtering and discovery

###### type \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_workflow_workflow_type\}

###### workspace_id \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_workflow_workflow_workspace_id\}

Workspace ID of the workflow

###### workflow_id \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_registration_workflowregistrationwithworkerstatus_workflow_id\}

Workflow ID of the workflow

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### workflow_version \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version\}

##### WorkflowRegistrationWithWorkerStatus \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus\}

###### active \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_active\}

Whether the workflow registration is active

###### compatible_with_chat_assistant \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_compatible_with_chat_assistant\}

Whether the workflow is compatible with chat assistant

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### definition \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_definition\}

##### WorkflowCodeDefinition \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_definition_workflowcodedefinition\}

###### enforce_determinism \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_enforce_determinism\}

Whether the workflow enforces deterministic execution

_Default Value:_ `false`

###### execution_timeout \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_execution_timeout\}

Maximum total execution time including retries and continue-as-new

###### input_schema \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_input_schema\}

Input schema of the workflow's run method

###### on_behalf_of \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_on_behalf_of\}

Whether the workflow must run associated to a user's identity

_Default Value:_ `false`

###### output_schema \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_output_schema\}

Output schema of the workflow's run method

###### plugin_metadata \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_plugin_metadata\}

Plugin-specific metadata (e.g. connector declarations)

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### queries \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_queries\}

Query handlers defined by the workflow

##### QueryDefinition \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_queries_querydefinition\}

###### description \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_queries_querydefinition_description\}

Description of the query

###### input_schema \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_queries_querydefinition_input_schema\}

Input JSON schema of the query's model

###### name \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_queries_querydefinition_name\}

Name of the query

###### output_schema \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_queries_querydefinition_output_schema\}

Output JSON schema of the query's model

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### signals \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_signals\}

Signal handlers defined by the workflow

##### SignalDefinition \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_signals_signaldefinition\}

###### description \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_signals_signaldefinition_description\}

Description of the signal

###### input_schema \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_signals_signaldefinition_input_schema\}

Input JSON schema of the signal's model

###### name \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_signals_signaldefinition_name\}

Name of the signal

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### updates \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_updates\}

Update handlers defined by the workflow

##### UpdateDefinition \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_updates_updatedefinition\}

###### description \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_updates_updatedefinition_description\}

Description of the update

###### input_schema \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_updates_updatedefinition_input_schema\}

Input JSON schema of the update's model

###### name \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_updates_updatedefinition_name\}

Name of the update

###### output_schema \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_definition_workflowcodedefinition_updates_updatedefinition_output_schema\}

Output JSON schema of the update's model

###### deployment_id \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_deployment_id\}

Deprecated. Use deployment_name instead. Will be removed in a future release.

###### deployment_name \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_deployment_name\}

Name of the deployment this registration belongs to

###### id \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_id\}

Unique identifier of the workflow registration

###### task_queue \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_task_queue\}

Deprecated. Use deployment_name instead. Will be removed in a future release.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### workflow \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_workflow\}

Workflow of the workflow registration

##### Workflow \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_workflow_workflow\}

Workflow of the workflow registration

###### archived \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_workflow_workflow_archived\}

Whether the workflow is archived

_Default Value:_ `false`

###### available_in_chat_assistant \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_workflow_workflow_available_in_chat_assistant\}

Whether the workflow is available in chat assistant

_Default Value:_ `false`

###### customer_id \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_workflow_workflow_customer_id\}

Customer ID of the workflow

###### description \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_workflow_workflow_description\}

Description of the workflow

###### display_name \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_workflow_workflow_display_name\}

Display name of the workflow

###### id \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_workflow_workflow_id\}

Unique identifier of the workflow

###### is_technical \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_workflow_workflow_is_technical\}

Whether the workflow is technical (e.g. SDK-managed)

_Default Value:_ `false`

###### name \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_workflow_workflow_name\}

Name of the workflow

###### shared_namespace \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_workflow_workflow_shared_namespace\}

Reserved namespace for shared workflows (e.g., 'shared:my-shared-workflow')

###### tags \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_workflow_workflow_tags\}

Tags for filtering and discovery

###### type \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_workflow_workflow_type\}

###### workspace_id \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_workflow_workflow_workspace_id\}

Workspace ID of the workflow

###### workflow_id \{#operation-get_workflow_registration_v1_workflows_registrations_workflow_registration_id_get_responses_200_application-json_workflow_version_workflowregistrationwithworkerstatus_workflow_id\}

Workflow ID of the workflow

### <b>PUT</b> /v1/workflows/archive \{#operation-bulk_archive_workflows_v1_workflows_archive_put\}

_Bulk Archive Workflows_

Bulk Archive Workflows

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.bulkArchiveWorkflows({
    workflowIds: [],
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

    res = mistral.workflows.bulk_archive_workflows(workflow_ids=[])

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/archive \
 -X PUT \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "workflow_ids": [
    "ipsum eiusmod"
  ]
}'
```

#### Request Example \{#operation-bulk_archive_workflows_v1_workflows_archive_put_request-examples\}

```json
{
  "workflow_ids": [
    "ipsum eiusmod"
  ]
}
```

#### Request Body \{#operation-bulk_archive_workflows_v1_workflows_archive_put_request\}

###### workflow_ids \{#operation-bulk_archive_workflows_v1_workflows_archive_put_request_workflow_ids\}

List of workflow IDs to archive

#### Responses Examples \{#operation-bulk_archive_workflows_v1_workflows_archive_put_responses-examples\}

200

```json
{
  "archived": [
    null
  ]
}
```

#### Responses \{#operation-bulk_archive_workflows_v1_workflows_archive_put_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### archived \{#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_archived\}

Workflows that were successfully archived or were already archived

##### Workflow \{#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_archived_workflow\}

Workflow of the workflow registration

###### available_in_chat_assistant \{#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_archived_workflow_available_in_chat_assistant\}

Whether the workflow is available in chat assistant

_Default Value:_ `false`

###### customer_id \{#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_archived_workflow_customer_id\}

Customer ID of the workflow

###### description \{#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_archived_workflow_description\}

Description of the workflow

###### display_name \{#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_archived_workflow_display_name\}

Display name of the workflow

###### id \{#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_archived_workflow_id\}

Unique identifier of the workflow

###### is_technical \{#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_archived_workflow_is_technical\}

Whether the workflow is technical (e.g. SDK-managed)

_Default Value:_ `false`

###### name \{#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_archived_workflow_name\}

Name of the workflow

###### shared_namespace \{#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_archived_workflow_shared_namespace\}

Reserved namespace for shared workflows (e.g., 'shared:my-shared-workflow')

###### tags \{#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_archived_workflow_tags\}

Tags for filtering and discovery

###### type \{#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_archived_workflow_type\}

###### workspace_id \{#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_archived_workflow_workspace_id\}

Workspace ID of the workflow

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### errored \{#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_errored\}

Workflows that could not be archived and the corresponding error messages

##### WorkflowBulkError \{#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_errored_workflowbulkerror\}

###### message \{#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_errored_workflowbulkerror_message\}

Error message describing why the operation failed

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### workflow \{#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_errored_workflowbulkerror_workflow\}

Workflow of the workflow registration

##### Workflow \{#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_errored_workflowbulkerror_workflow_workflow\}

Workflow of the workflow registration

###### archived \{#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_errored_workflowbulkerror_workflow_workflow_archived\}

Whether the workflow is archived

_Default Value:_ `false`

###### available_in_chat_assistant \{#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_errored_workflowbulkerror_workflow_workflow_available_in_chat_assistant\}

Whether the workflow is available in chat assistant

_Default Value:_ `false`

###### customer_id \{#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_errored_workflowbulkerror_workflow_workflow_customer_id\}

Customer ID of the workflow

###### description \{#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_errored_workflowbulkerror_workflow_workflow_description\}

Description of the workflow

###### display_name \{#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_errored_workflowbulkerror_workflow_workflow_display_name\}

Display name of the workflow

###### id \{#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_errored_workflowbulkerror_workflow_workflow_id\}

Unique identifier of the workflow

###### is_technical \{#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_errored_workflowbulkerror_workflow_workflow_is_technical\}

Whether the workflow is technical (e.g. SDK-managed)

_Default Value:_ `false`

###### name \{#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_errored_workflowbulkerror_workflow_workflow_name\}

Name of the workflow

###### shared_namespace \{#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_errored_workflowbulkerror_workflow_workflow_shared_namespace\}

Reserved namespace for shared workflows (e.g., 'shared:my-shared-workflow')

###### tags \{#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_errored_workflowbulkerror_workflow_workflow_tags\}

Tags for filtering and discovery

###### type \{#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_errored_workflowbulkerror_workflow_workflow_type\}

###### workspace_id \{#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_errored_workflowbulkerror_workflow_workflow_workspace_id\}

Workspace ID of the workflow

###### workflow_id \{#operation-bulk_archive_workflows_v1_workflows_archive_put_responses_200_application-json_errored_workflowbulkerror_workflow_id\}

The requested workflow ID

### <b>PUT</b> /v1/workflows/unarchive \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put\}

_Bulk Unarchive Workflows_

Bulk Unarchive Workflows

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.bulkUnarchiveWorkflows({
    workflowIds: [],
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

    res = mistral.workflows.bulk_unarchive_workflows(workflow_ids=[])

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/unarchive \
 -X PUT \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "workflow_ids": [
    "ipsum eiusmod"
  ]
}'
```

#### Request Example \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_request-examples\}

```json
{
  "workflow_ids": [
    "ipsum eiusmod"
  ]
}
```

#### Request Body \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_request\}

###### workflow_ids \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_request_workflow_ids\}

List of workflow IDs to unarchive

#### Responses Examples \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses-examples\}

200

```json
{
  "unarchived": [
    null
  ]
}
```

#### Responses \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### errored \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_errored\}

Workflows that could not be archived and the corresponding error messages

##### WorkflowBulkError \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_errored_workflowbulkerror\}

###### message \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_errored_workflowbulkerror_message\}

Error message describing why the operation failed

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### workflow \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_errored_workflowbulkerror_workflow\}

Workflow of the workflow registration

##### Workflow \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_errored_workflowbulkerror_workflow_workflow\}

Workflow of the workflow registration

###### archived \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_errored_workflowbulkerror_workflow_workflow_archived\}

Whether the workflow is archived

_Default Value:_ `false`

###### available_in_chat_assistant \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_errored_workflowbulkerror_workflow_workflow_available_in_chat_assistant\}

Whether the workflow is available in chat assistant

_Default Value:_ `false`

###### customer_id \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_errored_workflowbulkerror_workflow_workflow_customer_id\}

Customer ID of the workflow

###### description \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_errored_workflowbulkerror_workflow_workflow_description\}

Description of the workflow

###### display_name \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_errored_workflowbulkerror_workflow_workflow_display_name\}

Display name of the workflow

###### id \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_errored_workflowbulkerror_workflow_workflow_id\}

Unique identifier of the workflow

###### is_technical \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_errored_workflowbulkerror_workflow_workflow_is_technical\}

Whether the workflow is technical (e.g. SDK-managed)

_Default Value:_ `false`

###### name \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_errored_workflowbulkerror_workflow_workflow_name\}

Name of the workflow

###### shared_namespace \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_errored_workflowbulkerror_workflow_workflow_shared_namespace\}

Reserved namespace for shared workflows (e.g., 'shared:my-shared-workflow')

###### tags \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_errored_workflowbulkerror_workflow_workflow_tags\}

Tags for filtering and discovery

###### type \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_errored_workflowbulkerror_workflow_workflow_type\}

###### workspace_id \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_errored_workflowbulkerror_workflow_workflow_workspace_id\}

Workspace ID of the workflow

###### workflow_id \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_errored_workflowbulkerror_workflow_id\}

The requested workflow ID

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### unarchived \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_unarchived\}

Workflows that were successfully archived or were already archived

##### Workflow \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_unarchived_workflow\}

Workflow of the workflow registration

###### archived \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_unarchived_workflow_archived\}

Whether the workflow is archived

_Default Value:_ `false`

###### available_in_chat_assistant \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_unarchived_workflow_available_in_chat_assistant\}

Whether the workflow is available in chat assistant

_Default Value:_ `false`

###### customer_id \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_unarchived_workflow_customer_id\}

Customer ID of the workflow

###### description \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_unarchived_workflow_description\}

Description of the workflow

###### display_name \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_unarchived_workflow_display_name\}

Display name of the workflow

###### id \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_unarchived_workflow_id\}

Unique identifier of the workflow

###### is_technical \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_unarchived_workflow_is_technical\}

Whether the workflow is technical (e.g. SDK-managed)

_Default Value:_ `false`

###### name \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_unarchived_workflow_name\}

Name of the workflow

###### shared_namespace \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_unarchived_workflow_shared_namespace\}

Reserved namespace for shared workflows (e.g., 'shared:my-shared-workflow')

###### tags \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_unarchived_workflow_tags\}

Tags for filtering and discovery

###### type \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_unarchived_workflow_type\}

###### workspace_id \{#operation-bulk_unarchive_workflows_v1_workflows_unarchive_put_responses_200_application-json_unarchived_workflow_workspace_id\}

Workspace ID of the workflow

### <b>POST</b> /v1/workflows/\{workflow\_identifier\}/tags \{#operation-add_workflow_tags_v1_workflows_workflow_identifier_tags_post\}

_Add Workflow Tags_

Add Workflow Tags

cURL

```curl
curl https://api.mistral.ai/v1/workflows/{workflow_identifier}/tags \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "tags": [
    "ipsum eiusmod"
  ]
}'
```

#### Parameters \{#operation-add_workflow_tags_v1_workflows_workflow_identifier_tags_post_parameters\}

###### workflow_identifier \{#operation-add_workflow_tags_v1_workflows_workflow_identifier_tags_post_parameters_workflow_identifier\}

#### Request Example \{#operation-add_workflow_tags_v1_workflows_workflow_identifier_tags_post_request-examples\}

```json
{
  "tags": [
    "ipsum eiusmod"
  ]
}
```

#### Request Body \{#operation-add_workflow_tags_v1_workflows_workflow_identifier_tags_post_request\}

###### tags \{#operation-add_workflow_tags_v1_workflows_workflow_identifier_tags_post_request_tags\}

Tags to add to the workflow. Existing tags are kept.

### <b>PUT</b> /v1/workflows/\{workflow\_identifier\}/archive \{#operation-archive_workflow_v1_workflows_workflow_identifier_archive_put\}

_Archive Workflow_

Archive Workflow

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.archiveWorkflow({
    workflowIdentifier: "<value>",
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

    res = mistral.workflows.archive_workflow(workflow_identifier="<value>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/{workflow_identifier}/archive \
 -X PUT \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-archive_workflow_v1_workflows_workflow_identifier_archive_put_parameters\}

###### workflow_identifier \{#operation-archive_workflow_v1_workflows_workflow_identifier_archive_put_parameters_workflow_identifier\}

#### Responses Examples \{#operation-archive_workflow_v1_workflows_workflow_identifier_archive_put_responses-examples\}

200

```json
{
  "workflow": null
}
```

#### Responses \{#operation-archive_workflow_v1_workflows_workflow_identifier_archive_put_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### workflow \{#operation-archive_workflow_v1_workflows_workflow_identifier_archive_put_responses_200_application-json_workflow\}

Workflow of the workflow registration

##### Workflow \{#operation-archive_workflow_v1_workflows_workflow_identifier_archive_put_responses_200_application-json_workflow_workflow\}

Workflow of the workflow registration

###### archived \{#operation-archive_workflow_v1_workflows_workflow_identifier_archive_put_responses_200_application-json_workflow_workflow_archived\}

Whether the workflow is archived

_Default Value:_ `false`

###### available_in_chat_assistant \{#operation-archive_workflow_v1_workflows_workflow_identifier_archive_put_responses_200_application-json_workflow_workflow_available_in_chat_assistant\}

Whether the workflow is available in chat assistant

_Default Value:_ `false`

###### customer_id \{#operation-archive_workflow_v1_workflows_workflow_identifier_archive_put_responses_200_application-json_workflow_workflow_customer_id\}

Customer ID of the workflow

###### description \{#operation-archive_workflow_v1_workflows_workflow_identifier_archive_put_responses_200_application-json_workflow_workflow_description\}

Description of the workflow

###### display_name \{#operation-archive_workflow_v1_workflows_workflow_identifier_archive_put_responses_200_application-json_workflow_workflow_display_name\}

Display name of the workflow

###### id \{#operation-archive_workflow_v1_workflows_workflow_identifier_archive_put_responses_200_application-json_workflow_workflow_id\}

Unique identifier of the workflow

###### is_technical \{#operation-archive_workflow_v1_workflows_workflow_identifier_archive_put_responses_200_application-json_workflow_workflow_is_technical\}

Whether the workflow is technical (e.g. SDK-managed)

_Default Value:_ `false`

###### name \{#operation-archive_workflow_v1_workflows_workflow_identifier_archive_put_responses_200_application-json_workflow_workflow_name\}

Name of the workflow

###### shared_namespace \{#operation-archive_workflow_v1_workflows_workflow_identifier_archive_put_responses_200_application-json_workflow_workflow_shared_namespace\}

Reserved namespace for shared workflows (e.g., 'shared:my-shared-workflow')

###### tags \{#operation-archive_workflow_v1_workflows_workflow_identifier_archive_put_responses_200_application-json_workflow_workflow_tags\}

Tags for filtering and discovery

###### type \{#operation-archive_workflow_v1_workflows_workflow_identifier_archive_put_responses_200_application-json_workflow_workflow_type\}

###### workspace_id \{#operation-archive_workflow_v1_workflows_workflow_identifier_archive_put_responses_200_application-json_workflow_workflow_workspace_id\}

Workspace ID of the workflow

### <b>PUT</b> /v1/workflows/\{workflow\_identifier\}/unarchive \{#operation-unarchive_workflow_v1_workflows_workflow_identifier_unarchive_put\}

_Unarchive Workflow_

Unarchive Workflow

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.unarchiveWorkflow({
    workflowIdentifier: "<value>",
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

    res = mistral.workflows.unarchive_workflow(workflow_identifier="<value>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/{workflow_identifier}/unarchive \
 -X PUT \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-unarchive_workflow_v1_workflows_workflow_identifier_unarchive_put_parameters\}

###### workflow_identifier \{#operation-unarchive_workflow_v1_workflows_workflow_identifier_unarchive_put_parameters_workflow_identifier\}

#### Responses Examples \{#operation-unarchive_workflow_v1_workflows_workflow_identifier_unarchive_put_responses-examples\}

200

```json
{
  "workflow": null
}
```

#### Responses \{#operation-unarchive_workflow_v1_workflows_workflow_identifier_unarchive_put_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### workflow \{#operation-unarchive_workflow_v1_workflows_workflow_identifier_unarchive_put_responses_200_application-json_workflow\}

Workflow of the workflow registration

##### Workflow \{#operation-unarchive_workflow_v1_workflows_workflow_identifier_unarchive_put_responses_200_application-json_workflow_workflow\}

Workflow of the workflow registration

###### archived \{#operation-unarchive_workflow_v1_workflows_workflow_identifier_unarchive_put_responses_200_application-json_workflow_workflow_archived\}

Whether the workflow is archived

_Default Value:_ `false`

###### available_in_chat_assistant \{#operation-unarchive_workflow_v1_workflows_workflow_identifier_unarchive_put_responses_200_application-json_workflow_workflow_available_in_chat_assistant\}

Whether the workflow is available in chat assistant

_Default Value:_ `false`

###### customer_id \{#operation-unarchive_workflow_v1_workflows_workflow_identifier_unarchive_put_responses_200_application-json_workflow_workflow_customer_id\}

Customer ID of the workflow

###### description \{#operation-unarchive_workflow_v1_workflows_workflow_identifier_unarchive_put_responses_200_application-json_workflow_workflow_description\}

Description of the workflow

###### display_name \{#operation-unarchive_workflow_v1_workflows_workflow_identifier_unarchive_put_responses_200_application-json_workflow_workflow_display_name\}

Display name of the workflow

###### id \{#operation-unarchive_workflow_v1_workflows_workflow_identifier_unarchive_put_responses_200_application-json_workflow_workflow_id\}

Unique identifier of the workflow

###### is_technical \{#operation-unarchive_workflow_v1_workflows_workflow_identifier_unarchive_put_responses_200_application-json_workflow_workflow_is_technical\}

Whether the workflow is technical (e.g. SDK-managed)

_Default Value:_ `false`

###### name \{#operation-unarchive_workflow_v1_workflows_workflow_identifier_unarchive_put_responses_200_application-json_workflow_workflow_name\}

Name of the workflow

###### shared_namespace \{#operation-unarchive_workflow_v1_workflows_workflow_identifier_unarchive_put_responses_200_application-json_workflow_workflow_shared_namespace\}

Reserved namespace for shared workflows (e.g., 'shared:my-shared-workflow')

###### tags \{#operation-unarchive_workflow_v1_workflows_workflow_identifier_unarchive_put_responses_200_application-json_workflow_workflow_tags\}

Tags for filtering and discovery

###### type \{#operation-unarchive_workflow_v1_workflows_workflow_identifier_unarchive_put_responses_200_application-json_workflow_workflow_type\}

###### workspace_id \{#operation-unarchive_workflow_v1_workflows_workflow_identifier_unarchive_put_responses_200_application-json_workflow_workflow_workspace_id\}

Workspace ID of the workflow
