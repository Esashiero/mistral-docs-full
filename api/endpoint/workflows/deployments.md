# Workflows Deployments

Source: /api/endpoint/workflows/deployments

> Workflows API - deployments.

## Workflows Deployments Endpoints

Workflows API - deployments.

### <b>POST</b> /v1/workflows/deployments/\{deployment\_id\}/unharden \{#operation-unharden_deployment_v1_workflows_deployments_deployment_id_unharden_post\}

_Unharden Deployment_

Unharden Deployment

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  await mistral.workflows.deployments.unhardenDeployment({
    deploymentId: "f88c4734-ec6d-4ded-bc49-47a41d4be24b",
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

    mistral.workflows.deployments.unharden_deployment(deployment_id="f88c4734-ec6d-4ded-bc49-47a41d4be24b")

    # Use the SDK ...

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/deployments/{deployment_id}/unharden \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-unharden_deployment_v1_workflows_deployments_deployment_id_unharden_post_parameters\}

###### deployment_id \{#operation-unharden_deployment_v1_workflows_deployments_deployment_id_unharden_post_parameters_deployment_id\}

###### workspace_id \{#operation-unharden_deployment_v1_workflows_deployments_deployment_id_unharden_post_parameters_workspace_id\}

Workspace ID to scope the request to. Defaults to the caller's context.

### <b>GET</b> /v1/workflows/deployments \{#operation-list_deployments_v1_workflows_deployments_get\}

_List Deployments_

List Deployments

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.deployments.listDeployments({});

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

    res = mistral.workflows.deployments.list_deployments(active_only=True, order="desc")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/deployments \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-list_deployments_v1_workflows_deployments_get_parameters\}

###### active_only \{#operation-list_deployments_v1_workflows_deployments_get_parameters_active_only\}

###### is_hardened \{#operation-list_deployments_v1_workflows_deployments_get_parameters_is_hardened\}

Filter deployments by hardened status

###### workflow_name \{#operation-list_deployments_v1_workflows_deployments_get_parameters_workflow_name\}

###### created_by \{#operation-list_deployments_v1_workflows_deployments_get_parameters_created_by\}

Filter deployments by creator's user id

###### owner \{#operation-list_deployments_v1_workflows_deployments_get_parameters_owner\}

Filter deployments by owner's user id

###### location_types \{#operation-list_deployments_v1_workflows_deployments_get_parameters_location_types\}

Filter deployments with at least one worker on any of these location types (OR)

###### search \{#operation-list_deployments_v1_workflows_deployments_get_parameters_search\}

Filter deployments by name or ID prefix

###### order_by \{#operation-list_deployments_v1_workflows_deployments_get_parameters_order_by\}

Field to sort by. When omitted, active and managed deployments are grouped first, then sorted by created_at. When set, results are sorted purely by the specified field with no grouping.

###### order \{#operation-list_deployments_v1_workflows_deployments_get_parameters_order\}

Sort direction. Applied to order_by when set, or within each activity group when omitted.

###### limit \{#operation-list_deployments_v1_workflows_deployments_get_parameters_limit\}

Maximum number of deployments to return

###### cursor \{#operation-list_deployments_v1_workflows_deployments_get_parameters_cursor\}

Cursor from a previous response for pagination

###### workspace_id \{#operation-list_deployments_v1_workflows_deployments_get_parameters_workspace_id\}

Workspace ID to scope the request to. Defaults to the caller's context.

###### repository_url \{#operation-list_deployments_v1_workflows_deployments_get_parameters_repository_url\}

Filter managed deployments by source repository URL (exact match)

###### dockerfile_path \{#operation-list_deployments_v1_workflows_deployments_get_parameters_dockerfile_path\}

Filter managed deployments by Dockerfile path (exact match)

#### Responses Examples \{#operation-list_deployments_v1_workflows_deployments_get_responses-examples\}

200

```json
{
  "deployments": [
    {
      "created_at": "2025-10-07T20:56:01.974Z",
      "id": "ipsum eiusmod",
      "is_active": false,
      "last_heartbeat": "2025-10-07T20:56:01.974Z",
      "name": "consequat do",
      "updated_at": "2025-10-07T20:56:01.974Z"
    }
  ],
  "next_cursor": null,
  "workspace_id": "reprehenderit ut dolore"
}
```

#### Responses \{#operation-list_deployments_v1_workflows_deployments_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### deployments \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments\}

List of deployments

##### DeploymentResponse \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse\}

###### active_worker_count \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_active_worker_count\}

Number of workers currently live within the liveness cutoff

_Default Value:_ `0`

###### created_at \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_created_at\}

When the deployment was first registered

###### id \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_id\}

Unique identifier of the deployment

###### is_active \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_is_active\}

Whether at least one worker is currently live

###### is_hardened \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_is_hardened\}

Whether the deployment only accepts registrations from authorized principals

_Default Value:_ `false`

###### last_heartbeat \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_last_heartbeat\}

When the deployment last saw a worker registration

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### location \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_location\}

Where the deployment is running

##### DeploymentLocation \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_location_deploymentlocation\}

Where the deployment is running

###### k8s_cluster \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_location_deploymentlocation_k8s_cluster\}

K8s cluster name, if applicable

###### k8s_namespace \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_location_deploymentlocation_k8s_namespace\}

K8s namespace, if applicable

###### location_type \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_location_deploymentlocation_location_type\}

###### locations \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_locations\}

Filter deployments with at least one worker on any of these location types (OR)

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### managed \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed\}

Live managed service state for managed deployments; null for self-hosted deployments or when managed services are unavailable

##### ManagedDeploymentResponse \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse\}

Live managed service state for managed deployments; null for self-hosted deployments or when managed services are unavailable

###### created_at \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_created_at\}

###### created_by \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_created_by\}

###### deployed_at \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_deployed_at\}

###### deployed_by \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_deployed_by\}

###### is_hardened \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_is_hardened\}

_Default Value:_ `false`

###### name \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_name\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### resources \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_resources\}

##### DeploymentResourceConfig \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_resources_deploymentresourceconfig\}

###### replicas \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_resources_deploymentresourceconfig_replicas\}

###### rollout_status \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_rollout_status\}

###### runtime_credential_id \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_runtime_credential_id\}

###### runtime_principal_type \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_runtime_principal_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### service_id \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_service_id\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### spec \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec\}

##### DeploymentWorkerSpecResponse \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse\}

###### archive_id \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_archive_id\}

Archive the worker builds from, if any.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### backend_spec \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec\}

Deprecated: read 'build_directory', 'dockerfile_path' and 'secrets' on the spec instead. Always 'mistral_cloud'.

##### DeploymentMistralCloudBackendSpec \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec\}

Deprecated nested form of the spec's 'build_directory', 'dockerfile_path' and 'secrets'.

###### build_directory \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_build_directory\}

Docker build context, as a path in the repo. Defaults to the repo root.

###### dockerfile_path \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_dockerfile_path\}

Path to the Dockerfile, relative to 'build_directory'. Defaults to 'Dockerfile'.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### secrets \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_secrets\}

Secrets to bind to the worker, as 'secret:workspace:&lt;NAME&gt;' references. Each is available during build and run: as a Dockerfile build arg (declare a matching 'ARG') and as an env var. On update, the field carries the complete set: send the full list to rebind, an empty list to unbind all, omit it to leave the bindings unchanged.

##### DeploymentSecretBinding \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_secrets_deploymentsecretbinding\}

Binds one env var to one platform secret; the value is resolved at boot, never stored.

###### env_var_name \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_secrets_deploymentsecretbinding_env_var_name\}

Environment variable the worker process reads; the secret's name lives in 'reference'.

###### reference \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_secrets_deploymentsecretbinding_reference\}

Secret reference as 'secret:workspace:&lt;NAME&gt;'. Resolved at boot by the runtime-init container; the value never reaches the control plane.

###### type \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_type\}

_Default Value:_ `"mistral_cloud"`

##### DeploymentK8sBackendSpec \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentk8sbackendspec\}

Deprecated: no managed deployment runs on Kubernetes any more, and abraxas never returns this arm.

###### entrypoint \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentk8sbackendspec_entrypoint\}

Either a 'module:function' reference (e.g. 'worker:main') or a '.py' script path relative to 'working_dir'.

###### type \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentk8sbackendspec_type\}

_Default Value:_ `"kubernetes"`

###### working_dir \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentk8sbackendspec_working_dir\}

Path in the repo holding the worker's pyproject.toml, for monorepo layouts. Leave empty for single-package repos.

###### build_directory \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_build_directory\}

Docker build context, as a path in the repo. Defaults to the repo root.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### commit \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit\}

##### GitCommitMetadata \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### author \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author\}

##### GitCommitAuthor \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author_gitcommitauthor\}

###### html_url \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author_gitcommitauthor_html_url\}

###### name \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author_gitcommitauthor_name\}

###### username \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author_gitcommitauthor_username\}

###### html_url \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_html_url\}

###### message \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_message\}

###### sha \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_sha\}

###### dockerfile_path \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_dockerfile_path\}

Path to the Dockerfile, relative to 'build_directory'. Defaults to 'Dockerfile'.

###### github_url \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_github_url\}

Deprecated: read 'repository_url'. The GitHub repository the worker builds from, empty for any other source.

###### image \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_image\}

Prebuilt Docker image the worker runs, if any.

###### registry_secret \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_registry_secret\}

Secret the image is pulled with, as 'secret:workspace:&lt;name&gt;', if any.

###### repository_url \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_repository_url\}

Repository the worker builds from, on GitHub or the git server, if any.

###### requested_roles \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_requested_roles\}

###### restarted_at \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_restarted_at\}

###### revision \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_revision\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### secrets \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_secrets\}

Secrets to bind to the worker, as 'secret:workspace:&lt;NAME&gt;' references. Each is available during build and run: as a Dockerfile build arg (declare a matching 'ARG') and as an env var. On update, the field carries the complete set: send the full list to rebind, an empty list to unbind all, omit it to leave the bindings unchanged.

##### DeploymentSecretBinding \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_secrets_deploymentsecretbinding\}

Binds one env var to one platform secret; the value is resolved at boot, never stored.

###### env_var_name \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_secrets_deploymentsecretbinding_env_var_name\}

Environment variable the worker process reads; the secret's name lives in 'reference'.

###### reference \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_secrets_deploymentsecretbinding_reference\}

Secret reference as 'secret:workspace:&lt;NAME&gt;'. Resolved at boot by the runtime-init container; the value never reaches the control plane.

###### skip_submodules \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_skip_submodules\}

Skip initializing git submodules when the builder clones the repository. Set it when the repository has private submodules the build cannot fetch. Applies to a repository source only: an archive is the build context, with no submodules to skip.

###### type \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_type\}

_Default Value:_ `"workflows_worker"`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### status \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_status\}

##### DeploymentObservedState \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_status_deploymentobservedstate\}

###### available_replicas \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_status_deploymentobservedstate_available_replicas\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### build_state \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_status_deploymentobservedstate_build_state\}

##### DeploymentBuildState \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate\}

###### commit_sha \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_commit_sha\}

###### finished_at \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_finished_at\}

###### image \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_image\}

###### message \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_message\}

###### phase \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_phase\}

###### started_at \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_started_at\}

###### deployed_revision \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_status_deploymentobservedstate_deployed_revision\}

###### endpoint \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_status_deploymentobservedstate_endpoint\}

###### generation \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_status_deploymentobservedstate_generation\}

###### last_phase_changed_at \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_status_deploymentobservedstate_last_phase_changed_at\}

###### last_seen \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_status_deploymentobservedstate_last_seen\}

###### message \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_status_deploymentobservedstate_message\}

###### phase \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_status_deploymentobservedstate_phase\}

###### ready_replicas \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_status_deploymentobservedstate_ready_replicas\}

_Default Value:_ `0`

###### stopped \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_stopped\}

_Default Value:_ `false`

###### updated_at \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_updated_at\}

###### updated_by \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_managed_manageddeploymentresponse_updated_by\}

###### name \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_name\}

Deployment name

###### owner \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_owner\}

User id that owns the deployment, or null when it is administrator-managed

###### updated_at \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_updated_at\}

Deprecated alias of last_heartbeat

###### worker_count \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_deployments_deploymentresponse_worker_count\}

Number of workers registered to the deployment

_Default Value:_ `0`

###### next_cursor \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_next_cursor\}

Cursor for the next page of results

###### workspace_id \{#operation-list_deployments_v1_workflows_deployments_get_responses_200_application-json_workspace_id\}

Workspace ID the results are scoped to

### <b>POST</b> /v1/workflows/deployments \{#operation-create_deployment_v1_workflows_deployments_post\}

_Create Deployment_

Create Deployment

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.deployments.createDeployment({
    name: "<value>",
    spec: {
      githubUrl: "https://ugly-parade.com",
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

    res = mistral.workflows.deployments.create_deployment(name="<value>", spec={
        "github_url": "https://ugly-parade.com",
    }, hardened=False)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/deployments \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "name": "ipsum eiusmod",
  "spec": {}
}'
```

#### Request Example \{#operation-create_deployment_v1_workflows_deployments_post_request-examples\}

```json
{
  "name": "ipsum eiusmod",
  "spec": {}
}
```

#### Request Body \{#operation-create_deployment_v1_workflows_deployments_post_request\}

###### hardened \{#operation-create_deployment_v1_workflows_deployments_post_request_hardened\}

_Default Value:_ `false`

###### name \{#operation-create_deployment_v1_workflows_deployments_post_request_name\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### resources \{#operation-create_deployment_v1_workflows_deployments_post_request_resources\}

##### DeploymentResourceConfig \{#operation-create_deployment_v1_workflows_deployments_post_request_resources_deploymentresourceconfig\}

###### replicas \{#operation-create_deployment_v1_workflows_deployments_post_request_resources_deploymentresourceconfig_replicas\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### spec \{#operation-create_deployment_v1_workflows_deployments_post_request_spec\}

##### DeploymentWorkerSpecInput \{#operation-create_deployment_v1_workflows_deployments_post_request_spec_deploymentworkerspecinput\}

###### archive_id \{#operation-create_deployment_v1_workflows_deployments_post_request_spec_deploymentworkerspecinput_archive_id\}

Mistral Cloud archive to build the worker from instead of a repository. The archive is the whole build context: 'dockerfile_path' is relative to its root, and 'build_directory' must be unset.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### backend_spec \{#operation-create_deployment_v1_workflows_deployments_post_request_spec_deploymentworkerspecinput_backend_spec\}

Deprecated nested form of the spec's 'build_directory', 'dockerfile_path' and 'secrets'.

##### DeploymentMistralCloudBackendSpec \{#operation-create_deployment_v1_workflows_deployments_post_request_spec_deploymentworkerspecinput_backend_spec_deploymentmistralcloudbackendspec\}

Deprecated nested form of the spec's 'build_directory', 'dockerfile_path' and 'secrets'.

###### build_directory \{#operation-create_deployment_v1_workflows_deployments_post_request_spec_deploymentworkerspecinput_backend_spec_deploymentmistralcloudbackendspec_build_directory\}

Docker build context, as a path in the repo. Defaults to the repo root.

###### dockerfile_path \{#operation-create_deployment_v1_workflows_deployments_post_request_spec_deploymentworkerspecinput_backend_spec_deploymentmistralcloudbackendspec_dockerfile_path\}

Path to the Dockerfile, relative to 'build_directory'. Defaults to 'Dockerfile'.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### secrets \{#operation-create_deployment_v1_workflows_deployments_post_request_spec_deploymentworkerspecinput_backend_spec_deploymentmistralcloudbackendspec_secrets\}

Secrets to bind to the worker, as 'secret:workspace:&lt;NAME&gt;' references. Each is available during build and run: as a Dockerfile build arg (declare a matching 'ARG') and as an env var. On update, the field carries the complete set: send the full list to rebind, an empty list to unbind all, omit it to leave the bindings unchanged.

##### DeploymentSecretBinding \{#operation-create_deployment_v1_workflows_deployments_post_request_spec_deploymentworkerspecinput_backend_spec_deploymentmistralcloudbackendspec_secrets_deploymentsecretbinding\}

Binds one env var to one platform secret; the value is resolved at boot, never stored.

###### env_var_name \{#operation-create_deployment_v1_workflows_deployments_post_request_spec_deploymentworkerspecinput_backend_spec_deploymentmistralcloudbackendspec_secrets_deploymentsecretbinding_env_var_name\}

Environment variable the worker process reads; the secret's name lives in 'reference'.

###### reference \{#operation-create_deployment_v1_workflows_deployments_post_request_spec_deploymentworkerspecinput_backend_spec_deploymentmistralcloudbackendspec_secrets_deploymentsecretbinding_reference\}

Secret reference as 'secret:workspace:&lt;NAME&gt;'. Resolved at boot by the runtime-init container; the value never reaches the control plane.

###### type \{#operation-create_deployment_v1_workflows_deployments_post_request_spec_deploymentworkerspecinput_backend_spec_deploymentmistralcloudbackendspec_type\}

_Default Value:_ `"mistral_cloud"`

###### build_directory \{#operation-create_deployment_v1_workflows_deployments_post_request_spec_deploymentworkerspecinput_build_directory\}

Docker build context, as a path in the repo. Defaults to the repo root.

###### dockerfile_path \{#operation-create_deployment_v1_workflows_deployments_post_request_spec_deploymentworkerspecinput_dockerfile_path\}

Path to the Dockerfile, relative to 'build_directory'. Defaults to 'Dockerfile'.

###### github_url \{#operation-create_deployment_v1_workflows_deployments_post_request_spec_deploymentworkerspecinput_github_url\}

Deprecated alias of 'repository_url' for a GitHub repository. Set only 'repository_url'.

###### image \{#operation-create_deployment_v1_workflows_deployments_post_request_spec_deploymentworkerspecinput_image\}

Prebuilt Docker image to run instead of building from a repository or an archive, with any tag or digest (pin a digest to control when it changes). The image's own ENTRYPOINT and CMD run, so 'revision', 'build_directory' and 'dockerfile_path' must be unset. Needs a platform version that supports prebuilt images: an older one rejects a create that sets it alone with a 422, and drops it on an update. Check your platform version before relying on it.

###### registry_secret \{#operation-create_deployment_v1_workflows_deployments_post_request_spec_deploymentworkerspecinput_registry_secret\}

Workspace secret, as 'secret:workspace:&lt;name&gt;', holding the Docker config JSON the image is pulled with. Omit it for a public image. Only valid with 'image'. Needs a platform version that supports prebuilt images: an older one rejects a create that sets it alone with a 422, and drops it on an update. Check your platform version before relying on it.

###### repository_url \{#operation-create_deployment_v1_workflows_deployments_post_request_spec_deploymentworkerspecinput_repository_url\}

Repository to build the worker from, set instead of 'archive_id': a GitHub repository (`https://github.com/&lt;owner&gt;/&lt;repo&gt;`) or a repository on the Mistral git server (`https://git.mistral.ai/&lt;workspace&gt;/&lt;repo&gt;.git`). Legacy `/v1/git` URLs are also accepted. On the git server you must be able to read the repository; the worker builds from an archive of 'revision' and 'build_directory'.

###### requested_roles \{#operation-create_deployment_v1_workflows_deployments_post_request_spec_deploymentworkerspecinput_requested_roles\}

Workspace roles, by name, that the deployment's service account holds beyond `workflow_executor`. Granted only if the deploying user holds them.

###### revision \{#operation-create_deployment_v1_workflows_deployments_post_request_spec_deploymentworkerspecinput_revision\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### secrets \{#operation-create_deployment_v1_workflows_deployments_post_request_spec_deploymentworkerspecinput_secrets\}

Secrets to bind to the worker, as 'secret:workspace:&lt;NAME&gt;' references. Each is available during build and run: as a Dockerfile build arg (declare a matching 'ARG') and as an env var. On update, the field carries the complete set: send the full list to rebind, an empty list to unbind all, omit it to leave the bindings unchanged.

##### DeploymentSecretBinding \{#operation-create_deployment_v1_workflows_deployments_post_request_spec_deploymentworkerspecinput_secrets_deploymentsecretbinding\}

Binds one env var to one platform secret; the value is resolved at boot, never stored.

###### env_var_name \{#operation-create_deployment_v1_workflows_deployments_post_request_spec_deploymentworkerspecinput_secrets_deploymentsecretbinding_env_var_name\}

Environment variable the worker process reads; the secret's name lives in 'reference'.

###### reference \{#operation-create_deployment_v1_workflows_deployments_post_request_spec_deploymentworkerspecinput_secrets_deploymentsecretbinding_reference\}

Secret reference as 'secret:workspace:&lt;NAME&gt;'. Resolved at boot by the runtime-init container; the value never reaches the control plane.

###### skip_submodules \{#operation-create_deployment_v1_workflows_deployments_post_request_spec_deploymentworkerspecinput_skip_submodules\}

Skip initializing git submodules when the builder clones the repository. Set it when the repository has private submodules the build cannot fetch. Applies to a repository source only: an archive is the build context, with no submodules to skip.

#### Responses Examples \{#operation-create_deployment_v1_workflows_deployments_post_responses-examples\}

202

```json
null
```

#### Server-Side Events \{#operation-create_deployment_v1_workflows_deployments_post_responses\}

202

<FrontMatterDisplayType
/>

Successful Response

##### ManagedDeploymentResponse \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse\}

Live managed service state for managed deployments; null for self-hosted deployments or when managed services are unavailable

###### created_at \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_created_at\}

###### created_by \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_created_by\}

###### deployed_at \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_deployed_at\}

###### deployed_by \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_deployed_by\}

###### is_hardened \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_is_hardened\}

_Default Value:_ `false`

###### name \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_name\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### resources \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_resources\}

##### DeploymentResourceConfig \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_resources_deploymentresourceconfig\}

###### replicas \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_resources_deploymentresourceconfig_replicas\}

###### rollout_status \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_rollout_status\}

###### runtime_credential_id \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_runtime_credential_id\}

###### runtime_principal_type \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_runtime_principal_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### service_id \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_service_id\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### spec \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec\}

##### DeploymentWorkerSpecResponse \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse\}

###### archive_id \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_archive_id\}

Archive the worker builds from, if any.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### backend_spec \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec\}

Deprecated: read 'build_directory', 'dockerfile_path' and 'secrets' on the spec instead. Always 'mistral_cloud'.

##### DeploymentMistralCloudBackendSpec \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec\}

Deprecated nested form of the spec's 'build_directory', 'dockerfile_path' and 'secrets'.

###### build_directory \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_build_directory\}

Docker build context, as a path in the repo. Defaults to the repo root.

###### dockerfile_path \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_dockerfile_path\}

Path to the Dockerfile, relative to 'build_directory'. Defaults to 'Dockerfile'.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### secrets \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_secrets\}

Secrets to bind to the worker, as 'secret:workspace:&lt;NAME&gt;' references. Each is available during build and run: as a Dockerfile build arg (declare a matching 'ARG') and as an env var. On update, the field carries the complete set: send the full list to rebind, an empty list to unbind all, omit it to leave the bindings unchanged.

##### DeploymentSecretBinding \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_secrets_deploymentsecretbinding\}

Binds one env var to one platform secret; the value is resolved at boot, never stored.

###### env_var_name \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_secrets_deploymentsecretbinding_env_var_name\}

Environment variable the worker process reads; the secret's name lives in 'reference'.

###### reference \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_secrets_deploymentsecretbinding_reference\}

Secret reference as 'secret:workspace:&lt;NAME&gt;'. Resolved at boot by the runtime-init container; the value never reaches the control plane.

###### type \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_type\}

_Default Value:_ `"mistral_cloud"`

##### DeploymentK8sBackendSpec \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentk8sbackendspec\}

Deprecated: no managed deployment runs on Kubernetes any more, and abraxas never returns this arm.

###### entrypoint \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentk8sbackendspec_entrypoint\}

Either a 'module:function' reference (e.g. 'worker:main') or a '.py' script path relative to 'working_dir'.

###### type \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentk8sbackendspec_type\}

_Default Value:_ `"kubernetes"`

###### working_dir \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentk8sbackendspec_working_dir\}

Path in the repo holding the worker's pyproject.toml, for monorepo layouts. Leave empty for single-package repos.

###### build_directory \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_build_directory\}

Docker build context, as a path in the repo. Defaults to the repo root.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### commit \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit\}

##### GitCommitMetadata \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### author \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author\}

##### GitCommitAuthor \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author_gitcommitauthor\}

###### html_url \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author_gitcommitauthor_html_url\}

###### name \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author_gitcommitauthor_name\}

###### username \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author_gitcommitauthor_username\}

###### html_url \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_html_url\}

###### message \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_message\}

###### sha \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_sha\}

###### dockerfile_path \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_dockerfile_path\}

Path to the Dockerfile, relative to 'build_directory'. Defaults to 'Dockerfile'.

###### github_url \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_github_url\}

Deprecated: read 'repository_url'. The GitHub repository the worker builds from, empty for any other source.

###### image \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_image\}

Prebuilt Docker image the worker runs, if any.

###### registry_secret \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_registry_secret\}

Secret the image is pulled with, as 'secret:workspace:&lt;name&gt;', if any.

###### repository_url \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_repository_url\}

Repository the worker builds from, on GitHub or the git server, if any.

###### requested_roles \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_requested_roles\}

###### restarted_at \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_restarted_at\}

###### revision \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_revision\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### secrets \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_secrets\}

Secrets to bind to the worker, as 'secret:workspace:&lt;NAME&gt;' references. Each is available during build and run: as a Dockerfile build arg (declare a matching 'ARG') and as an env var. On update, the field carries the complete set: send the full list to rebind, an empty list to unbind all, omit it to leave the bindings unchanged.

##### DeploymentSecretBinding \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_secrets_deploymentsecretbinding\}

Binds one env var to one platform secret; the value is resolved at boot, never stored.

###### env_var_name \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_secrets_deploymentsecretbinding_env_var_name\}

Environment variable the worker process reads; the secret's name lives in 'reference'.

###### reference \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_secrets_deploymentsecretbinding_reference\}

Secret reference as 'secret:workspace:&lt;NAME&gt;'. Resolved at boot by the runtime-init container; the value never reaches the control plane.

###### skip_submodules \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_skip_submodules\}

Skip initializing git submodules when the builder clones the repository. Set it when the repository has private submodules the build cannot fetch. Applies to a repository source only: an archive is the build context, with no submodules to skip.

###### type \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_type\}

_Default Value:_ `"workflows_worker"`

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### status \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_status\}

##### DeploymentObservedState \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate\}

###### available_replicas \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_available_replicas\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### build_state \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state\}

##### DeploymentBuildState \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate\}

###### commit_sha \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_commit_sha\}

###### finished_at \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_finished_at\}

###### image \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_image\}

###### message \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_message\}

###### phase \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_phase\}

###### started_at \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_started_at\}

###### deployed_revision \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_deployed_revision\}

###### endpoint \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_endpoint\}

###### generation \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_generation\}

###### last_phase_changed_at \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_last_phase_changed_at\}

###### last_seen \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_last_seen\}

###### message \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_message\}

###### phase \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_phase\}

###### ready_replicas \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_ready_replicas\}

_Default Value:_ `0`

###### stopped \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_stopped\}

_Default Value:_ `false`

###### updated_at \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_updated_at\}

###### updated_by \{#operation-create_deployment_v1_workflows_deployments_post_responses_202_application-json_manageddeploymentresponse_updated_by\}

### <b>GET</b> /v1/workflows/deployments/\{name\} \{#operation-get_deployment_v1_workflows_deployments_name_get\}

_Get Deployment_

Get Deployment

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.deployments.getDeployment({
    name: "<value>",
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

    res = mistral.workflows.deployments.get_deployment(name="<value>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/deployments/{name} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_deployment_v1_workflows_deployments_name_get_parameters\}

###### name \{#operation-get_deployment_v1_workflows_deployments_name_get_parameters_name\}

###### workflow_name \{#operation-get_deployment_v1_workflows_deployments_name_get_parameters_workflow_name\}

Scope serving status to this workflow

#### Responses Examples \{#operation-get_deployment_v1_workflows_deployments_name_get_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "id": "ipsum eiusmod",
  "is_active": false,
  "last_heartbeat": "2025-10-07T20:56:01.974Z",
  "name": "consequat do",
  "updated_at": "2025-10-07T20:56:01.974Z",
  "workers": [
    {
      "created_at": "2025-10-07T20:56:01.974Z",
      "is_active": false,
      "last_heartbeat": "2025-10-07T20:56:01.974Z",
      "name": "reprehenderit ut dolore",
      "updated_at": "2025-10-07T20:56:01.974Z"
    }
  ]
}
```

#### Responses \{#operation-get_deployment_v1_workflows_deployments_name_get_responses\}

200

Successful Response

###### active_worker_count \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_active_worker_count\}

Number of workers currently live within the liveness cutoff

_Default Value:_ `0`

###### created_at \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_created_at\}

When the deployment was first registered

###### id \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_id\}

Unique identifier of the deployment

###### is_active \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_is_active\}

Whether at least one worker is currently live

###### is_hardened \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_is_hardened\}

Whether the deployment only accepts registrations from authorized principals

_Default Value:_ `false`

###### last_heartbeat \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_last_heartbeat\}

When the deployment last saw a worker registration

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### location \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_location\}

Where the deployment is running

##### DeploymentLocation \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_location_deploymentlocation\}

Where the deployment is running

###### k8s_cluster \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_location_deploymentlocation_k8s_cluster\}

K8s cluster name, if applicable

###### k8s_namespace \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_location_deploymentlocation_k8s_namespace\}

K8s namespace, if applicable

###### location_type \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_location_deploymentlocation_location_type\}

###### locations \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_locations\}

Filter deployments with at least one worker on any of these location types (OR)

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### managed \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed\}

Live managed service state for managed deployments; null for self-hosted deployments or when managed services are unavailable

##### ManagedDeploymentResponse \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse\}

Live managed service state for managed deployments; null for self-hosted deployments or when managed services are unavailable

###### created_at \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_created_at\}

###### created_by \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_created_by\}

###### deployed_at \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_deployed_at\}

###### deployed_by \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_deployed_by\}

###### is_hardened \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_is_hardened\}

_Default Value:_ `false`

###### name \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_name\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### resources \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_resources\}

##### DeploymentResourceConfig \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_resources_deploymentresourceconfig\}

###### replicas \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_resources_deploymentresourceconfig_replicas\}

###### rollout_status \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_rollout_status\}

###### runtime_credential_id \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_runtime_credential_id\}

###### runtime_principal_type \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_runtime_principal_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### service_id \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_service_id\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### spec \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec\}

##### DeploymentWorkerSpecResponse \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse\}

###### archive_id \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_archive_id\}

Archive the worker builds from, if any.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### backend_spec \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec\}

Deprecated: read 'build_directory', 'dockerfile_path' and 'secrets' on the spec instead. Always 'mistral_cloud'.

##### DeploymentMistralCloudBackendSpec \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec\}

Deprecated nested form of the spec's 'build_directory', 'dockerfile_path' and 'secrets'.

###### build_directory \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_build_directory\}

Docker build context, as a path in the repo. Defaults to the repo root.

###### dockerfile_path \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_dockerfile_path\}

Path to the Dockerfile, relative to 'build_directory'. Defaults to 'Dockerfile'.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### secrets \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_secrets\}

Secrets to bind to the worker, as 'secret:workspace:&lt;NAME&gt;' references. Each is available during build and run: as a Dockerfile build arg (declare a matching 'ARG') and as an env var. On update, the field carries the complete set: send the full list to rebind, an empty list to unbind all, omit it to leave the bindings unchanged.

##### DeploymentSecretBinding \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_secrets_deploymentsecretbinding\}

Binds one env var to one platform secret; the value is resolved at boot, never stored.

###### env_var_name \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_secrets_deploymentsecretbinding_env_var_name\}

Environment variable the worker process reads; the secret's name lives in 'reference'.

###### reference \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_secrets_deploymentsecretbinding_reference\}

Secret reference as 'secret:workspace:&lt;NAME&gt;'. Resolved at boot by the runtime-init container; the value never reaches the control plane.

###### type \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_type\}

_Default Value:_ `"mistral_cloud"`

##### DeploymentK8sBackendSpec \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentk8sbackendspec\}

Deprecated: no managed deployment runs on Kubernetes any more, and abraxas never returns this arm.

###### entrypoint \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentk8sbackendspec_entrypoint\}

Either a 'module:function' reference (e.g. 'worker:main') or a '.py' script path relative to 'working_dir'.

###### type \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentk8sbackendspec_type\}

_Default Value:_ `"kubernetes"`

###### working_dir \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentk8sbackendspec_working_dir\}

Path in the repo holding the worker's pyproject.toml, for monorepo layouts. Leave empty for single-package repos.

###### build_directory \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_build_directory\}

Docker build context, as a path in the repo. Defaults to the repo root.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### commit \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit\}

##### GitCommitMetadata \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### author \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author\}

##### GitCommitAuthor \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author_gitcommitauthor\}

###### html_url \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author_gitcommitauthor_html_url\}

###### name \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author_gitcommitauthor_name\}

###### username \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author_gitcommitauthor_username\}

###### html_url \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_html_url\}

###### message \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_message\}

###### sha \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_sha\}

###### dockerfile_path \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_dockerfile_path\}

Path to the Dockerfile, relative to 'build_directory'. Defaults to 'Dockerfile'.

###### github_url \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_github_url\}

Deprecated: read 'repository_url'. The GitHub repository the worker builds from, empty for any other source.

###### image \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_image\}

Prebuilt Docker image the worker runs, if any.

###### registry_secret \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_registry_secret\}

Secret the image is pulled with, as 'secret:workspace:&lt;name&gt;', if any.

###### repository_url \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_repository_url\}

Repository the worker builds from, on GitHub or the git server, if any.

###### requested_roles \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_requested_roles\}

###### restarted_at \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_restarted_at\}

###### revision \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_revision\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### secrets \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_secrets\}

Secrets to bind to the worker, as 'secret:workspace:&lt;NAME&gt;' references. Each is available during build and run: as a Dockerfile build arg (declare a matching 'ARG') and as an env var. On update, the field carries the complete set: send the full list to rebind, an empty list to unbind all, omit it to leave the bindings unchanged.

##### DeploymentSecretBinding \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_secrets_deploymentsecretbinding\}

Binds one env var to one platform secret; the value is resolved at boot, never stored.

###### env_var_name \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_secrets_deploymentsecretbinding_env_var_name\}

Environment variable the worker process reads; the secret's name lives in 'reference'.

###### reference \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_secrets_deploymentsecretbinding_reference\}

Secret reference as 'secret:workspace:&lt;NAME&gt;'. Resolved at boot by the runtime-init container; the value never reaches the control plane.

###### skip_submodules \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_skip_submodules\}

Skip initializing git submodules when the builder clones the repository. Set it when the repository has private submodules the build cannot fetch. Applies to a repository source only: an archive is the build context, with no submodules to skip.

###### type \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_spec_deploymentworkerspecresponse_type\}

_Default Value:_ `"workflows_worker"`

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### status \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_status\}

##### DeploymentObservedState \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_status_deploymentobservedstate\}

###### available_replicas \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_status_deploymentobservedstate_available_replicas\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### build_state \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_status_deploymentobservedstate_build_state\}

##### DeploymentBuildState \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate\}

###### commit_sha \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_commit_sha\}

###### finished_at \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_finished_at\}

###### image \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_image\}

###### message \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_message\}

###### phase \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_phase\}

###### started_at \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_started_at\}

###### deployed_revision \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_status_deploymentobservedstate_deployed_revision\}

###### endpoint \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_status_deploymentobservedstate_endpoint\}

###### generation \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_status_deploymentobservedstate_generation\}

###### last_phase_changed_at \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_status_deploymentobservedstate_last_phase_changed_at\}

###### last_seen \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_status_deploymentobservedstate_last_seen\}

###### message \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_status_deploymentobservedstate_message\}

###### phase \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_status_deploymentobservedstate_phase\}

###### ready_replicas \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_status_deploymentobservedstate_ready_replicas\}

_Default Value:_ `0`

###### stopped \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_stopped\}

_Default Value:_ `false`

###### updated_at \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_updated_at\}

###### updated_by \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_managed_manageddeploymentresponse_updated_by\}

###### name \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_name\}

Deployment name

###### owner \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_owner\}

User id that owns the deployment, or null when it is administrator-managed

###### updated_at \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_updated_at\}

Deprecated alias of last_heartbeat

###### worker_count \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_worker_count\}

Number of workers registered to the deployment

_Default Value:_ `0`

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### workers \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_workers\}

Workers registered for the deployment

##### DeploymentWorkerResponse \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_workers_deploymentworkerresponse\}

###### created_at \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_workers_deploymentworkerresponse_created_at\}

When the worker first registered

###### is_active \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_workers_deploymentworkerresponse_is_active\}

Whether this worker's liveness key is currently alive

###### last_heartbeat \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_workers_deploymentworkerresponse_last_heartbeat\}

When the worker last registered

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### location \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_workers_deploymentworkerresponse_location\}

Where the deployment is running

##### DeploymentLocation \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_workers_deploymentworkerresponse_location_deploymentlocation\}

Where the deployment is running

###### k8s_cluster \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_workers_deploymentworkerresponse_location_deploymentlocation_k8s_cluster\}

K8s cluster name, if applicable

###### k8s_namespace \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_workers_deploymentworkerresponse_location_deploymentlocation_k8s_namespace\}

K8s namespace, if applicable

###### location_type \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_workers_deploymentworkerresponse_location_deploymentlocation_location_type\}

###### name \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_workers_deploymentworkerresponse_name\}

Worker name

###### updated_at \{#operation-get_deployment_v1_workflows_deployments_name_get_responses_200_application-json_workers_deploymentworkerresponse_updated_at\}

Deprecated alias of last_heartbeat

### <b>DELETE</b> /v1/workflows/deployments/\{name\} \{#operation-delete_deployment_v1_workflows_deployments_name_delete\}

_Delete Deployment_

Delete Deployment

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.deployments.deleteDeployment({
    name: "<value>",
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

    res = mistral.workflows.deployments.delete_deployment(name="<value>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/deployments/{name} \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-delete_deployment_v1_workflows_deployments_name_delete_parameters\}

###### name \{#operation-delete_deployment_v1_workflows_deployments_name_delete_parameters_name\}

#### Responses Examples \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses-examples\}

202

```json
null
```

#### Server-Side Events \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses\}

202

<FrontMatterDisplayType
/>

Successful Response

##### ManagedDeploymentResponse \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse\}

Live managed service state for managed deployments; null for self-hosted deployments or when managed services are unavailable

###### created_at \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_created_at\}

###### created_by \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_created_by\}

###### deployed_at \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_deployed_at\}

###### deployed_by \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_deployed_by\}

###### is_hardened \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_is_hardened\}

_Default Value:_ `false`

###### name \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_name\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### resources \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_resources\}

##### DeploymentResourceConfig \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_resources_deploymentresourceconfig\}

###### replicas \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_resources_deploymentresourceconfig_replicas\}

###### rollout_status \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_rollout_status\}

###### runtime_credential_id \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_runtime_credential_id\}

###### runtime_principal_type \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_runtime_principal_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### service_id \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_service_id\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### spec \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec\}

##### DeploymentWorkerSpecResponse \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse\}

###### archive_id \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_archive_id\}

Archive the worker builds from, if any.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### backend_spec \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec\}

Deprecated: read 'build_directory', 'dockerfile_path' and 'secrets' on the spec instead. Always 'mistral_cloud'.

##### DeploymentMistralCloudBackendSpec \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec\}

Deprecated nested form of the spec's 'build_directory', 'dockerfile_path' and 'secrets'.

###### build_directory \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_build_directory\}

Docker build context, as a path in the repo. Defaults to the repo root.

###### dockerfile_path \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_dockerfile_path\}

Path to the Dockerfile, relative to 'build_directory'. Defaults to 'Dockerfile'.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### secrets \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_secrets\}

Secrets to bind to the worker, as 'secret:workspace:&lt;NAME&gt;' references. Each is available during build and run: as a Dockerfile build arg (declare a matching 'ARG') and as an env var. On update, the field carries the complete set: send the full list to rebind, an empty list to unbind all, omit it to leave the bindings unchanged.

##### DeploymentSecretBinding \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_secrets_deploymentsecretbinding\}

Binds one env var to one platform secret; the value is resolved at boot, never stored.

###### env_var_name \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_secrets_deploymentsecretbinding_env_var_name\}

Environment variable the worker process reads; the secret's name lives in 'reference'.

###### reference \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_secrets_deploymentsecretbinding_reference\}

Secret reference as 'secret:workspace:&lt;NAME&gt;'. Resolved at boot by the runtime-init container; the value never reaches the control plane.

###### type \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_type\}

_Default Value:_ `"mistral_cloud"`

##### DeploymentK8sBackendSpec \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentk8sbackendspec\}

Deprecated: no managed deployment runs on Kubernetes any more, and abraxas never returns this arm.

###### entrypoint \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentk8sbackendspec_entrypoint\}

Either a 'module:function' reference (e.g. 'worker:main') or a '.py' script path relative to 'working_dir'.

###### type \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentk8sbackendspec_type\}

_Default Value:_ `"kubernetes"`

###### working_dir \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentk8sbackendspec_working_dir\}

Path in the repo holding the worker's pyproject.toml, for monorepo layouts. Leave empty for single-package repos.

###### build_directory \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_build_directory\}

Docker build context, as a path in the repo. Defaults to the repo root.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### commit \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit\}

##### GitCommitMetadata \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### author \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author\}

##### GitCommitAuthor \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author_gitcommitauthor\}

###### html_url \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author_gitcommitauthor_html_url\}

###### name \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author_gitcommitauthor_name\}

###### username \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author_gitcommitauthor_username\}

###### html_url \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_html_url\}

###### message \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_message\}

###### sha \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_sha\}

###### dockerfile_path \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_dockerfile_path\}

Path to the Dockerfile, relative to 'build_directory'. Defaults to 'Dockerfile'.

###### github_url \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_github_url\}

Deprecated: read 'repository_url'. The GitHub repository the worker builds from, empty for any other source.

###### image \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_image\}

Prebuilt Docker image the worker runs, if any.

###### registry_secret \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_registry_secret\}

Secret the image is pulled with, as 'secret:workspace:&lt;name&gt;', if any.

###### repository_url \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_repository_url\}

Repository the worker builds from, on GitHub or the git server, if any.

###### requested_roles \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_requested_roles\}

###### restarted_at \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_restarted_at\}

###### revision \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_revision\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### secrets \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_secrets\}

Secrets to bind to the worker, as 'secret:workspace:&lt;NAME&gt;' references. Each is available during build and run: as a Dockerfile build arg (declare a matching 'ARG') and as an env var. On update, the field carries the complete set: send the full list to rebind, an empty list to unbind all, omit it to leave the bindings unchanged.

##### DeploymentSecretBinding \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_secrets_deploymentsecretbinding\}

Binds one env var to one platform secret; the value is resolved at boot, never stored.

###### env_var_name \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_secrets_deploymentsecretbinding_env_var_name\}

Environment variable the worker process reads; the secret's name lives in 'reference'.

###### reference \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_secrets_deploymentsecretbinding_reference\}

Secret reference as 'secret:workspace:&lt;NAME&gt;'. Resolved at boot by the runtime-init container; the value never reaches the control plane.

###### skip_submodules \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_skip_submodules\}

Skip initializing git submodules when the builder clones the repository. Set it when the repository has private submodules the build cannot fetch. Applies to a repository source only: an archive is the build context, with no submodules to skip.

###### type \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_type\}

_Default Value:_ `"workflows_worker"`

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### status \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_status\}

##### DeploymentObservedState \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate\}

###### available_replicas \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_available_replicas\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### build_state \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state\}

##### DeploymentBuildState \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate\}

###### commit_sha \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_commit_sha\}

###### finished_at \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_finished_at\}

###### image \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_image\}

###### message \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_message\}

###### phase \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_phase\}

###### started_at \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_started_at\}

###### deployed_revision \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_deployed_revision\}

###### endpoint \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_endpoint\}

###### generation \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_generation\}

###### last_phase_changed_at \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_last_phase_changed_at\}

###### last_seen \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_last_seen\}

###### message \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_message\}

###### phase \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_phase\}

###### ready_replicas \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_ready_replicas\}

_Default Value:_ `0`

###### stopped \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_stopped\}

_Default Value:_ `false`

###### updated_at \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_updated_at\}

###### updated_by \{#operation-delete_deployment_v1_workflows_deployments_name_delete_responses_202_application-json_manageddeploymentresponse_updated_by\}

### <b>PATCH</b> /v1/workflows/deployments/\{name\} \{#operation-update_deployment_v1_workflows_deployments_name_patch\}

_Update Deployment_

Update Deployment

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.deployments.updateDeployment({
    name: "<value>",
    updateDeploymentRequest: {},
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

    res = mistral.workflows.deployments.update_deployment(name="<value>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/deployments/{name} \
 -X PATCH \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Parameters \{#operation-update_deployment_v1_workflows_deployments_name_patch_parameters\}

###### name \{#operation-update_deployment_v1_workflows_deployments_name_patch_parameters_name\}

#### Request Example \{#operation-update_deployment_v1_workflows_deployments_name_patch_request-examples\}

```json
{}
```

#### Request Body \{#operation-update_deployment_v1_workflows_deployments_name_patch_request\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### resources \{#operation-update_deployment_v1_workflows_deployments_name_patch_request_resources\}

##### DeploymentResourceConfigUpdate \{#operation-update_deployment_v1_workflows_deployments_name_patch_request_resources_deploymentresourceconfigupdate\}

###### replicas \{#operation-update_deployment_v1_workflows_deployments_name_patch_request_resources_deploymentresourceconfigupdate_replicas\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### spec \{#operation-update_deployment_v1_workflows_deployments_name_patch_request_spec\}

##### WorkflowsWorkerSpecUpdate \{#operation-update_deployment_v1_workflows_deployments_name_patch_request_spec_workflowsworkerspecupdate\}

###### archive_id \{#operation-update_deployment_v1_workflows_deployments_name_patch_request_spec_workflowsworkerspecupdate_archive_id\}

Rebuild the worker from this archive, dropping 'repository_url' and 'revision'. Sending 'repository_url' instead moves it back to a repository.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### backend_spec \{#operation-update_deployment_v1_workflows_deployments_name_patch_request_spec_workflowsworkerspecupdate_backend_spec\}

Deprecated nested form of the spec's 'build_directory', 'dockerfile_path' and 'secrets'.

##### DeploymentMistralCloudBackendSpec \{#operation-update_deployment_v1_workflows_deployments_name_patch_request_spec_workflowsworkerspecupdate_backend_spec_deploymentmistralcloudbackendspec\}

Deprecated nested form of the spec's 'build_directory', 'dockerfile_path' and 'secrets'.

###### build_directory \{#operation-update_deployment_v1_workflows_deployments_name_patch_request_spec_workflowsworkerspecupdate_backend_spec_deploymentmistralcloudbackendspec_build_directory\}

Docker build context, as a path in the repo. Defaults to the repo root.

###### dockerfile_path \{#operation-update_deployment_v1_workflows_deployments_name_patch_request_spec_workflowsworkerspecupdate_backend_spec_deploymentmistralcloudbackendspec_dockerfile_path\}

Path to the Dockerfile, relative to 'build_directory'. Defaults to 'Dockerfile'.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### secrets \{#operation-update_deployment_v1_workflows_deployments_name_patch_request_spec_workflowsworkerspecupdate_backend_spec_deploymentmistralcloudbackendspec_secrets\}

Secrets to bind to the worker, as 'secret:workspace:&lt;NAME&gt;' references. Each is available during build and run: as a Dockerfile build arg (declare a matching 'ARG') and as an env var. On update, the field carries the complete set: send the full list to rebind, an empty list to unbind all, omit it to leave the bindings unchanged.

##### DeploymentSecretBinding \{#operation-update_deployment_v1_workflows_deployments_name_patch_request_spec_workflowsworkerspecupdate_backend_spec_deploymentmistralcloudbackendspec_secrets_deploymentsecretbinding\}

Binds one env var to one platform secret; the value is resolved at boot, never stored.

###### env_var_name \{#operation-update_deployment_v1_workflows_deployments_name_patch_request_spec_workflowsworkerspecupdate_backend_spec_deploymentmistralcloudbackendspec_secrets_deploymentsecretbinding_env_var_name\}

Environment variable the worker process reads; the secret's name lives in 'reference'.

###### reference \{#operation-update_deployment_v1_workflows_deployments_name_patch_request_spec_workflowsworkerspecupdate_backend_spec_deploymentmistralcloudbackendspec_secrets_deploymentsecretbinding_reference\}

Secret reference as 'secret:workspace:&lt;NAME&gt;'. Resolved at boot by the runtime-init container; the value never reaches the control plane.

###### type \{#operation-update_deployment_v1_workflows_deployments_name_patch_request_spec_workflowsworkerspecupdate_backend_spec_deploymentmistralcloudbackendspec_type\}

_Default Value:_ `"mistral_cloud"`

###### build_directory \{#operation-update_deployment_v1_workflows_deployments_name_patch_request_spec_workflowsworkerspecupdate_build_directory\}

Docker build context, as a path in the repo. Defaults to the repo root.

###### dockerfile_path \{#operation-update_deployment_v1_workflows_deployments_name_patch_request_spec_workflowsworkerspecupdate_dockerfile_path\}

Path to the Dockerfile, relative to 'build_directory'. Defaults to 'Dockerfile'.

###### github_url \{#operation-update_deployment_v1_workflows_deployments_name_patch_request_spec_workflowsworkerspecupdate_github_url\}

Deprecated alias of 'repository_url' for a GitHub repository. Set only 'repository_url'.

###### image \{#operation-update_deployment_v1_workflows_deployments_name_patch_request_spec_workflowsworkerspecupdate_image\}

Run this prebuilt Docker image, dropping 'repository_url', 'archive_id' and 'revision'. Sending another source instead moves the worker back to a build and drops the image. Needs a platform version that supports prebuilt images: an older one rejects a create that sets it alone with a 422, and drops it on an update. Check your platform version before relying on it.

###### registry_secret \{#operation-update_deployment_v1_workflows_deployments_name_patch_request_spec_workflowsworkerspecupdate_registry_secret\}

Workspace secret, as 'secret:workspace:&lt;name&gt;', holding the Docker config JSON the image is pulled with. Omit it for a public image. Only valid with 'image'. Needs a platform version that supports prebuilt images: an older one rejects a create that sets it alone with a 422, and drops it on an update. Check your platform version before relying on it.

###### repository_url \{#operation-update_deployment_v1_workflows_deployments_name_patch_request_spec_workflowsworkerspecupdate_repository_url\}

Rebuild the worker from this repository, on GitHub or the git server, dropping 'archive_id'.

###### requested_roles \{#operation-update_deployment_v1_workflows_deployments_name_patch_request_spec_workflowsworkerspecupdate_requested_roles\}

The complete workspace-role set after the update, beyond `workflow_executor`. Replaces the current roles; omit it to leave them unchanged, send an empty list to drop all extras. Granted only if the deploying user holds them.

###### revision \{#operation-update_deployment_v1_workflows_deployments_name_patch_request_spec_workflowsworkerspecupdate_revision\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### secrets \{#operation-update_deployment_v1_workflows_deployments_name_patch_request_spec_workflowsworkerspecupdate_secrets\}

Secrets to bind to the worker, as 'secret:workspace:&lt;NAME&gt;' references. Each is available during build and run: as a Dockerfile build arg (declare a matching 'ARG') and as an env var. On update, the field carries the complete set: send the full list to rebind, an empty list to unbind all, omit it to leave the bindings unchanged.

##### DeploymentSecretBinding \{#operation-update_deployment_v1_workflows_deployments_name_patch_request_spec_workflowsworkerspecupdate_secrets_deploymentsecretbinding\}

Binds one env var to one platform secret; the value is resolved at boot, never stored.

###### env_var_name \{#operation-update_deployment_v1_workflows_deployments_name_patch_request_spec_workflowsworkerspecupdate_secrets_deploymentsecretbinding_env_var_name\}

Environment variable the worker process reads; the secret's name lives in 'reference'.

###### reference \{#operation-update_deployment_v1_workflows_deployments_name_patch_request_spec_workflowsworkerspecupdate_secrets_deploymentsecretbinding_reference\}

Secret reference as 'secret:workspace:&lt;NAME&gt;'. Resolved at boot by the runtime-init container; the value never reaches the control plane.

###### skip_submodules \{#operation-update_deployment_v1_workflows_deployments_name_patch_request_spec_workflowsworkerspecupdate_skip_submodules\}

Skip initializing git submodules when the builder clones the repository. Set it when the repository has private submodules the build cannot fetch. Applies to a repository source only: an archive is the build context, with no submodules to skip.

#### Responses Examples \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses-examples\}

202

```json
null
```

#### Server-Side Events \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses\}

202

<FrontMatterDisplayType
/>

Successful Response

##### ManagedDeploymentResponse \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse\}

Live managed service state for managed deployments; null for self-hosted deployments or when managed services are unavailable

###### created_at \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_created_at\}

###### created_by \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_created_by\}

###### deployed_at \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_deployed_at\}

###### deployed_by \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_deployed_by\}

###### is_hardened \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_is_hardened\}

_Default Value:_ `false`

###### name \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_name\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### resources \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_resources\}

##### DeploymentResourceConfig \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_resources_deploymentresourceconfig\}

###### replicas \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_resources_deploymentresourceconfig_replicas\}

###### rollout_status \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_rollout_status\}

###### runtime_credential_id \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_runtime_credential_id\}

###### runtime_principal_type \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_runtime_principal_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### service_id \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_service_id\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### spec \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec\}

##### DeploymentWorkerSpecResponse \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse\}

###### archive_id \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_archive_id\}

Archive the worker builds from, if any.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### backend_spec \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec\}

Deprecated: read 'build_directory', 'dockerfile_path' and 'secrets' on the spec instead. Always 'mistral_cloud'.

##### DeploymentMistralCloudBackendSpec \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec\}

Deprecated nested form of the spec's 'build_directory', 'dockerfile_path' and 'secrets'.

###### build_directory \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_build_directory\}

Docker build context, as a path in the repo. Defaults to the repo root.

###### dockerfile_path \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_dockerfile_path\}

Path to the Dockerfile, relative to 'build_directory'. Defaults to 'Dockerfile'.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### secrets \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_secrets\}

Secrets to bind to the worker, as 'secret:workspace:&lt;NAME&gt;' references. Each is available during build and run: as a Dockerfile build arg (declare a matching 'ARG') and as an env var. On update, the field carries the complete set: send the full list to rebind, an empty list to unbind all, omit it to leave the bindings unchanged.

##### DeploymentSecretBinding \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_secrets_deploymentsecretbinding\}

Binds one env var to one platform secret; the value is resolved at boot, never stored.

###### env_var_name \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_secrets_deploymentsecretbinding_env_var_name\}

Environment variable the worker process reads; the secret's name lives in 'reference'.

###### reference \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_secrets_deploymentsecretbinding_reference\}

Secret reference as 'secret:workspace:&lt;NAME&gt;'. Resolved at boot by the runtime-init container; the value never reaches the control plane.

###### type \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_type\}

_Default Value:_ `"mistral_cloud"`

##### DeploymentK8sBackendSpec \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentk8sbackendspec\}

Deprecated: no managed deployment runs on Kubernetes any more, and abraxas never returns this arm.

###### entrypoint \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentk8sbackendspec_entrypoint\}

Either a 'module:function' reference (e.g. 'worker:main') or a '.py' script path relative to 'working_dir'.

###### type \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentk8sbackendspec_type\}

_Default Value:_ `"kubernetes"`

###### working_dir \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentk8sbackendspec_working_dir\}

Path in the repo holding the worker's pyproject.toml, for monorepo layouts. Leave empty for single-package repos.

###### build_directory \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_build_directory\}

Docker build context, as a path in the repo. Defaults to the repo root.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### commit \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit\}

##### GitCommitMetadata \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### author \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author\}

##### GitCommitAuthor \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author_gitcommitauthor\}

###### html_url \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author_gitcommitauthor_html_url\}

###### name \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author_gitcommitauthor_name\}

###### username \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author_gitcommitauthor_username\}

###### html_url \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_html_url\}

###### message \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_message\}

###### sha \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_sha\}

###### dockerfile_path \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_dockerfile_path\}

Path to the Dockerfile, relative to 'build_directory'. Defaults to 'Dockerfile'.

###### github_url \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_github_url\}

Deprecated: read 'repository_url'. The GitHub repository the worker builds from, empty for any other source.

###### image \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_image\}

Prebuilt Docker image the worker runs, if any.

###### registry_secret \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_registry_secret\}

Secret the image is pulled with, as 'secret:workspace:&lt;name&gt;', if any.

###### repository_url \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_repository_url\}

Repository the worker builds from, on GitHub or the git server, if any.

###### requested_roles \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_requested_roles\}

###### restarted_at \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_restarted_at\}

###### revision \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_revision\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### secrets \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_secrets\}

Secrets to bind to the worker, as 'secret:workspace:&lt;NAME&gt;' references. Each is available during build and run: as a Dockerfile build arg (declare a matching 'ARG') and as an env var. On update, the field carries the complete set: send the full list to rebind, an empty list to unbind all, omit it to leave the bindings unchanged.

##### DeploymentSecretBinding \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_secrets_deploymentsecretbinding\}

Binds one env var to one platform secret; the value is resolved at boot, never stored.

###### env_var_name \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_secrets_deploymentsecretbinding_env_var_name\}

Environment variable the worker process reads; the secret's name lives in 'reference'.

###### reference \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_secrets_deploymentsecretbinding_reference\}

Secret reference as 'secret:workspace:&lt;NAME&gt;'. Resolved at boot by the runtime-init container; the value never reaches the control plane.

###### skip_submodules \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_skip_submodules\}

Skip initializing git submodules when the builder clones the repository. Set it when the repository has private submodules the build cannot fetch. Applies to a repository source only: an archive is the build context, with no submodules to skip.

###### type \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_type\}

_Default Value:_ `"workflows_worker"`

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### status \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_status\}

##### DeploymentObservedState \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate\}

###### available_replicas \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_available_replicas\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### build_state \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state\}

##### DeploymentBuildState \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate\}

###### commit_sha \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_commit_sha\}

###### finished_at \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_finished_at\}

###### image \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_image\}

###### message \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_message\}

###### phase \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_phase\}

###### started_at \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_started_at\}

###### deployed_revision \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_deployed_revision\}

###### endpoint \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_endpoint\}

###### generation \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_generation\}

###### last_phase_changed_at \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_last_phase_changed_at\}

###### last_seen \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_last_seen\}

###### message \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_message\}

###### phase \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_phase\}

###### ready_replicas \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_ready_replicas\}

_Default Value:_ `0`

###### stopped \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_stopped\}

_Default Value:_ `false`

###### updated_at \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_updated_at\}

###### updated_by \{#operation-update_deployment_v1_workflows_deployments_name_patch_responses_202_application-json_manageddeploymentresponse_updated_by\}

### <b>POST</b> /v1/workflows/deployments/\{name\}/stop \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post\}

_Stop Deployment_

Stop Deployment

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.deployments.stopDeployment({
    name: "<value>",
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

    res = mistral.workflows.deployments.stop_deployment(name="<value>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/deployments/{name}/stop \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_parameters\}

###### name \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_parameters_name\}

#### Responses Examples \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses-examples\}

202

```json
null
```

#### Server-Side Events \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses\}

202

<FrontMatterDisplayType
/>

Successful Response

##### ManagedDeploymentResponse \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse\}

Live managed service state for managed deployments; null for self-hosted deployments or when managed services are unavailable

###### created_at \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_created_at\}

###### created_by \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_created_by\}

###### deployed_at \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_deployed_at\}

###### deployed_by \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_deployed_by\}

###### is_hardened \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_is_hardened\}

_Default Value:_ `false`

###### name \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_name\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### resources \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_resources\}

##### DeploymentResourceConfig \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_resources_deploymentresourceconfig\}

###### replicas \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_resources_deploymentresourceconfig_replicas\}

###### rollout_status \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_rollout_status\}

###### runtime_credential_id \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_runtime_credential_id\}

###### runtime_principal_type \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_runtime_principal_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### service_id \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_service_id\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### spec \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec\}

##### DeploymentWorkerSpecResponse \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse\}

###### archive_id \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_archive_id\}

Archive the worker builds from, if any.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### backend_spec \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec\}

Deprecated: read 'build_directory', 'dockerfile_path' and 'secrets' on the spec instead. Always 'mistral_cloud'.

##### DeploymentMistralCloudBackendSpec \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec\}

Deprecated nested form of the spec's 'build_directory', 'dockerfile_path' and 'secrets'.

###### build_directory \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_build_directory\}

Docker build context, as a path in the repo. Defaults to the repo root.

###### dockerfile_path \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_dockerfile_path\}

Path to the Dockerfile, relative to 'build_directory'. Defaults to 'Dockerfile'.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### secrets \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_secrets\}

Secrets to bind to the worker, as 'secret:workspace:&lt;NAME&gt;' references. Each is available during build and run: as a Dockerfile build arg (declare a matching 'ARG') and as an env var. On update, the field carries the complete set: send the full list to rebind, an empty list to unbind all, omit it to leave the bindings unchanged.

##### DeploymentSecretBinding \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_secrets_deploymentsecretbinding\}

Binds one env var to one platform secret; the value is resolved at boot, never stored.

###### env_var_name \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_secrets_deploymentsecretbinding_env_var_name\}

Environment variable the worker process reads; the secret's name lives in 'reference'.

###### reference \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_secrets_deploymentsecretbinding_reference\}

Secret reference as 'secret:workspace:&lt;NAME&gt;'. Resolved at boot by the runtime-init container; the value never reaches the control plane.

###### type \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_type\}

_Default Value:_ `"mistral_cloud"`

##### DeploymentK8sBackendSpec \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentk8sbackendspec\}

Deprecated: no managed deployment runs on Kubernetes any more, and abraxas never returns this arm.

###### entrypoint \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentk8sbackendspec_entrypoint\}

Either a 'module:function' reference (e.g. 'worker:main') or a '.py' script path relative to 'working_dir'.

###### type \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentk8sbackendspec_type\}

_Default Value:_ `"kubernetes"`

###### working_dir \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentk8sbackendspec_working_dir\}

Path in the repo holding the worker's pyproject.toml, for monorepo layouts. Leave empty for single-package repos.

###### build_directory \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_build_directory\}

Docker build context, as a path in the repo. Defaults to the repo root.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### commit \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit\}

##### GitCommitMetadata \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### author \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author\}

##### GitCommitAuthor \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author_gitcommitauthor\}

###### html_url \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author_gitcommitauthor_html_url\}

###### name \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author_gitcommitauthor_name\}

###### username \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author_gitcommitauthor_username\}

###### html_url \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_html_url\}

###### message \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_message\}

###### sha \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_sha\}

###### dockerfile_path \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_dockerfile_path\}

Path to the Dockerfile, relative to 'build_directory'. Defaults to 'Dockerfile'.

###### github_url \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_github_url\}

Deprecated: read 'repository_url'. The GitHub repository the worker builds from, empty for any other source.

###### image \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_image\}

Prebuilt Docker image the worker runs, if any.

###### registry_secret \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_registry_secret\}

Secret the image is pulled with, as 'secret:workspace:&lt;name&gt;', if any.

###### repository_url \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_repository_url\}

Repository the worker builds from, on GitHub or the git server, if any.

###### requested_roles \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_requested_roles\}

###### restarted_at \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_restarted_at\}

###### revision \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_revision\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### secrets \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_secrets\}

Secrets to bind to the worker, as 'secret:workspace:&lt;NAME&gt;' references. Each is available during build and run: as a Dockerfile build arg (declare a matching 'ARG') and as an env var. On update, the field carries the complete set: send the full list to rebind, an empty list to unbind all, omit it to leave the bindings unchanged.

##### DeploymentSecretBinding \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_secrets_deploymentsecretbinding\}

Binds one env var to one platform secret; the value is resolved at boot, never stored.

###### env_var_name \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_secrets_deploymentsecretbinding_env_var_name\}

Environment variable the worker process reads; the secret's name lives in 'reference'.

###### reference \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_secrets_deploymentsecretbinding_reference\}

Secret reference as 'secret:workspace:&lt;NAME&gt;'. Resolved at boot by the runtime-init container; the value never reaches the control plane.

###### skip_submodules \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_skip_submodules\}

Skip initializing git submodules when the builder clones the repository. Set it when the repository has private submodules the build cannot fetch. Applies to a repository source only: an archive is the build context, with no submodules to skip.

###### type \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_type\}

_Default Value:_ `"workflows_worker"`

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### status \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_status\}

##### DeploymentObservedState \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate\}

###### available_replicas \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_available_replicas\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### build_state \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state\}

##### DeploymentBuildState \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate\}

###### commit_sha \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_commit_sha\}

###### finished_at \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_finished_at\}

###### image \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_image\}

###### message \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_message\}

###### phase \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_phase\}

###### started_at \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_started_at\}

###### deployed_revision \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_deployed_revision\}

###### endpoint \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_endpoint\}

###### generation \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_generation\}

###### last_phase_changed_at \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_last_phase_changed_at\}

###### last_seen \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_last_seen\}

###### message \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_message\}

###### phase \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_phase\}

###### ready_replicas \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_ready_replicas\}

_Default Value:_ `0`

###### stopped \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_stopped\}

_Default Value:_ `false`

###### updated_at \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_updated_at\}

###### updated_by \{#operation-stop_deployment_v1_workflows_deployments_name_stop_post_responses_202_application-json_manageddeploymentresponse_updated_by\}

### <b>POST</b> /v1/workflows/deployments/\{name\}/start \{#operation-start_deployment_v1_workflows_deployments_name_start_post\}

_Start Deployment_

Start Deployment

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.deployments.startDeployment({
    name: "<value>",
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

    res = mistral.workflows.deployments.start_deployment(name="<value>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/deployments/{name}/start \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-start_deployment_v1_workflows_deployments_name_start_post_parameters\}

###### name \{#operation-start_deployment_v1_workflows_deployments_name_start_post_parameters_name\}

#### Responses Examples \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses-examples\}

202

```json
null
```

#### Server-Side Events \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses\}

202

<FrontMatterDisplayType
/>

Successful Response

##### ManagedDeploymentResponse \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse\}

Live managed service state for managed deployments; null for self-hosted deployments or when managed services are unavailable

###### created_at \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_created_at\}

###### created_by \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_created_by\}

###### deployed_at \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_deployed_at\}

###### deployed_by \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_deployed_by\}

###### is_hardened \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_is_hardened\}

_Default Value:_ `false`

###### name \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_name\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### resources \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_resources\}

##### DeploymentResourceConfig \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_resources_deploymentresourceconfig\}

###### replicas \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_resources_deploymentresourceconfig_replicas\}

###### rollout_status \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_rollout_status\}

###### runtime_credential_id \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_runtime_credential_id\}

###### runtime_principal_type \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_runtime_principal_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### service_id \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_service_id\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### spec \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec\}

##### DeploymentWorkerSpecResponse \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse\}

###### archive_id \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_archive_id\}

Archive the worker builds from, if any.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### backend_spec \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec\}

Deprecated: read 'build_directory', 'dockerfile_path' and 'secrets' on the spec instead. Always 'mistral_cloud'.

##### DeploymentMistralCloudBackendSpec \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec\}

Deprecated nested form of the spec's 'build_directory', 'dockerfile_path' and 'secrets'.

###### build_directory \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_build_directory\}

Docker build context, as a path in the repo. Defaults to the repo root.

###### dockerfile_path \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_dockerfile_path\}

Path to the Dockerfile, relative to 'build_directory'. Defaults to 'Dockerfile'.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### secrets \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_secrets\}

Secrets to bind to the worker, as 'secret:workspace:&lt;NAME&gt;' references. Each is available during build and run: as a Dockerfile build arg (declare a matching 'ARG') and as an env var. On update, the field carries the complete set: send the full list to rebind, an empty list to unbind all, omit it to leave the bindings unchanged.

##### DeploymentSecretBinding \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_secrets_deploymentsecretbinding\}

Binds one env var to one platform secret; the value is resolved at boot, never stored.

###### env_var_name \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_secrets_deploymentsecretbinding_env_var_name\}

Environment variable the worker process reads; the secret's name lives in 'reference'.

###### reference \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_secrets_deploymentsecretbinding_reference\}

Secret reference as 'secret:workspace:&lt;NAME&gt;'. Resolved at boot by the runtime-init container; the value never reaches the control plane.

###### type \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_type\}

_Default Value:_ `"mistral_cloud"`

##### DeploymentK8sBackendSpec \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentk8sbackendspec\}

Deprecated: no managed deployment runs on Kubernetes any more, and abraxas never returns this arm.

###### entrypoint \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentk8sbackendspec_entrypoint\}

Either a 'module:function' reference (e.g. 'worker:main') or a '.py' script path relative to 'working_dir'.

###### type \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentk8sbackendspec_type\}

_Default Value:_ `"kubernetes"`

###### working_dir \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentk8sbackendspec_working_dir\}

Path in the repo holding the worker's pyproject.toml, for monorepo layouts. Leave empty for single-package repos.

###### build_directory \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_build_directory\}

Docker build context, as a path in the repo. Defaults to the repo root.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### commit \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit\}

##### GitCommitMetadata \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### author \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author\}

##### GitCommitAuthor \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author_gitcommitauthor\}

###### html_url \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author_gitcommitauthor_html_url\}

###### name \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author_gitcommitauthor_name\}

###### username \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author_gitcommitauthor_username\}

###### html_url \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_html_url\}

###### message \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_message\}

###### sha \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_sha\}

###### dockerfile_path \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_dockerfile_path\}

Path to the Dockerfile, relative to 'build_directory'. Defaults to 'Dockerfile'.

###### github_url \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_github_url\}

Deprecated: read 'repository_url'. The GitHub repository the worker builds from, empty for any other source.

###### image \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_image\}

Prebuilt Docker image the worker runs, if any.

###### registry_secret \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_registry_secret\}

Secret the image is pulled with, as 'secret:workspace:&lt;name&gt;', if any.

###### repository_url \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_repository_url\}

Repository the worker builds from, on GitHub or the git server, if any.

###### requested_roles \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_requested_roles\}

###### restarted_at \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_restarted_at\}

###### revision \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_revision\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### secrets \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_secrets\}

Secrets to bind to the worker, as 'secret:workspace:&lt;NAME&gt;' references. Each is available during build and run: as a Dockerfile build arg (declare a matching 'ARG') and as an env var. On update, the field carries the complete set: send the full list to rebind, an empty list to unbind all, omit it to leave the bindings unchanged.

##### DeploymentSecretBinding \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_secrets_deploymentsecretbinding\}

Binds one env var to one platform secret; the value is resolved at boot, never stored.

###### env_var_name \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_secrets_deploymentsecretbinding_env_var_name\}

Environment variable the worker process reads; the secret's name lives in 'reference'.

###### reference \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_secrets_deploymentsecretbinding_reference\}

Secret reference as 'secret:workspace:&lt;NAME&gt;'. Resolved at boot by the runtime-init container; the value never reaches the control plane.

###### skip_submodules \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_skip_submodules\}

Skip initializing git submodules when the builder clones the repository. Set it when the repository has private submodules the build cannot fetch. Applies to a repository source only: an archive is the build context, with no submodules to skip.

###### type \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_type\}

_Default Value:_ `"workflows_worker"`

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### status \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_status\}

##### DeploymentObservedState \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate\}

###### available_replicas \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_available_replicas\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### build_state \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state\}

##### DeploymentBuildState \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate\}

###### commit_sha \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_commit_sha\}

###### finished_at \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_finished_at\}

###### image \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_image\}

###### message \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_message\}

###### phase \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_phase\}

###### started_at \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_started_at\}

###### deployed_revision \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_deployed_revision\}

###### endpoint \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_endpoint\}

###### generation \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_generation\}

###### last_phase_changed_at \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_last_phase_changed_at\}

###### last_seen \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_last_seen\}

###### message \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_message\}

###### phase \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_phase\}

###### ready_replicas \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_ready_replicas\}

_Default Value:_ `0`

###### stopped \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_stopped\}

_Default Value:_ `false`

###### updated_at \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_updated_at\}

###### updated_by \{#operation-start_deployment_v1_workflows_deployments_name_start_post_responses_202_application-json_manageddeploymentresponse_updated_by\}

### <b>POST</b> /v1/workflows/deployments/\{name\}/restart \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post\}

_Restart Deployment_

Restart Deployment

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.deployments.restartDeployment({
    name: "<value>",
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

    res = mistral.workflows.deployments.restart_deployment(name="<value>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/deployments/{name}/restart \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_parameters\}

###### name \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_parameters_name\}

#### Responses Examples \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses-examples\}

202

```json
null
```

#### Server-Side Events \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses\}

202

<FrontMatterDisplayType
/>

Successful Response

##### ManagedDeploymentResponse \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse\}

Live managed service state for managed deployments; null for self-hosted deployments or when managed services are unavailable

###### created_at \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_created_at\}

###### created_by \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_created_by\}

###### deployed_at \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_deployed_at\}

###### deployed_by \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_deployed_by\}

###### is_hardened \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_is_hardened\}

_Default Value:_ `false`

###### name \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_name\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### resources \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_resources\}

##### DeploymentResourceConfig \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_resources_deploymentresourceconfig\}

###### replicas \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_resources_deploymentresourceconfig_replicas\}

###### rollout_status \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_rollout_status\}

###### runtime_credential_id \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_runtime_credential_id\}

###### runtime_principal_type \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_runtime_principal_type\}

Whether owner_id names a user or a service account; null when there is no owner.

###### service_id \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_service_id\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### spec \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec\}

##### DeploymentWorkerSpecResponse \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse\}

###### archive_id \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_archive_id\}

Archive the worker builds from, if any.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### backend_spec \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec\}

Deprecated: read 'build_directory', 'dockerfile_path' and 'secrets' on the spec instead. Always 'mistral_cloud'.

##### DeploymentMistralCloudBackendSpec \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec\}

Deprecated nested form of the spec's 'build_directory', 'dockerfile_path' and 'secrets'.

###### build_directory \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_build_directory\}

Docker build context, as a path in the repo. Defaults to the repo root.

###### dockerfile_path \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_dockerfile_path\}

Path to the Dockerfile, relative to 'build_directory'. Defaults to 'Dockerfile'.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### secrets \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_secrets\}

Secrets to bind to the worker, as 'secret:workspace:&lt;NAME&gt;' references. Each is available during build and run: as a Dockerfile build arg (declare a matching 'ARG') and as an env var. On update, the field carries the complete set: send the full list to rebind, an empty list to unbind all, omit it to leave the bindings unchanged.

##### DeploymentSecretBinding \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_secrets_deploymentsecretbinding\}

Binds one env var to one platform secret; the value is resolved at boot, never stored.

###### env_var_name \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_secrets_deploymentsecretbinding_env_var_name\}

Environment variable the worker process reads; the secret's name lives in 'reference'.

###### reference \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_secrets_deploymentsecretbinding_reference\}

Secret reference as 'secret:workspace:&lt;NAME&gt;'. Resolved at boot by the runtime-init container; the value never reaches the control plane.

###### type \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentmistralcloudbackendspec_type\}

_Default Value:_ `"mistral_cloud"`

##### DeploymentK8sBackendSpec \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentk8sbackendspec\}

Deprecated: no managed deployment runs on Kubernetes any more, and abraxas never returns this arm.

###### entrypoint \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentk8sbackendspec_entrypoint\}

Either a 'module:function' reference (e.g. 'worker:main') or a '.py' script path relative to 'working_dir'.

###### type \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentk8sbackendspec_type\}

_Default Value:_ `"kubernetes"`

###### working_dir \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_backend_spec_deploymentk8sbackendspec_working_dir\}

Path in the repo holding the worker's pyproject.toml, for monorepo layouts. Leave empty for single-package repos.

###### build_directory \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_build_directory\}

Docker build context, as a path in the repo. Defaults to the repo root.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### commit \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit\}

##### GitCommitMetadata \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### author \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author\}

##### GitCommitAuthor \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author_gitcommitauthor\}

###### html_url \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author_gitcommitauthor_html_url\}

###### name \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author_gitcommitauthor_name\}

###### username \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_author_gitcommitauthor_username\}

###### html_url \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_html_url\}

###### message \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_message\}

###### sha \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_commit_gitcommitmetadata_sha\}

###### dockerfile_path \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_dockerfile_path\}

Path to the Dockerfile, relative to 'build_directory'. Defaults to 'Dockerfile'.

###### github_url \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_github_url\}

Deprecated: read 'repository_url'. The GitHub repository the worker builds from, empty for any other source.

###### image \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_image\}

Prebuilt Docker image the worker runs, if any.

###### registry_secret \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_registry_secret\}

Secret the image is pulled with, as 'secret:workspace:&lt;name&gt;', if any.

###### repository_url \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_repository_url\}

Repository the worker builds from, on GitHub or the git server, if any.

###### requested_roles \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_requested_roles\}

###### restarted_at \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_restarted_at\}

###### revision \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_revision\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### secrets \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_secrets\}

Secrets to bind to the worker, as 'secret:workspace:&lt;NAME&gt;' references. Each is available during build and run: as a Dockerfile build arg (declare a matching 'ARG') and as an env var. On update, the field carries the complete set: send the full list to rebind, an empty list to unbind all, omit it to leave the bindings unchanged.

##### DeploymentSecretBinding \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_secrets_deploymentsecretbinding\}

Binds one env var to one platform secret; the value is resolved at boot, never stored.

###### env_var_name \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_secrets_deploymentsecretbinding_env_var_name\}

Environment variable the worker process reads; the secret's name lives in 'reference'.

###### reference \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_secrets_deploymentsecretbinding_reference\}

Secret reference as 'secret:workspace:&lt;NAME&gt;'. Resolved at boot by the runtime-init container; the value never reaches the control plane.

###### skip_submodules \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_skip_submodules\}

Skip initializing git submodules when the builder clones the repository. Set it when the repository has private submodules the build cannot fetch. Applies to a repository source only: an archive is the build context, with no submodules to skip.

###### type \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_spec_deploymentworkerspecresponse_type\}

_Default Value:_ `"workflows_worker"`

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### status \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_status\}

##### DeploymentObservedState \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate\}

###### available_replicas \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_available_replicas\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### build_state \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state\}

##### DeploymentBuildState \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate\}

###### commit_sha \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_commit_sha\}

###### finished_at \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_finished_at\}

###### image \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_image\}

###### message \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_message\}

###### phase \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_phase\}

###### started_at \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_build_state_deploymentbuildstate_started_at\}

###### deployed_revision \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_deployed_revision\}

###### endpoint \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_endpoint\}

###### generation \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_generation\}

###### last_phase_changed_at \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_last_phase_changed_at\}

###### last_seen \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_last_seen\}

###### message \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_message\}

###### phase \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_phase\}

###### ready_replicas \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_status_deploymentobservedstate_ready_replicas\}

_Default Value:_ `0`

###### stopped \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_stopped\}

_Default Value:_ `false`

###### updated_at \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_updated_at\}

###### updated_by \{#operation-restart_deployment_v1_workflows_deployments_name_restart_post_responses_202_application-json_manageddeploymentresponse_updated_by\}

### <b>GET</b> /v1/workflows/deployments/\{name\}/workers \{#operation-list_deployment_workers_v1_workflows_deployments_name_workers_get\}

_List Deployment Workers_

List Deployment Workers

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.deployments.listDeploymentWorkers({
    name: "<value>",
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

    res = mistral.workflows.deployments.list_deployment_workers(name="<value>", limit=50)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/deployments/{name}/workers \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-list_deployment_workers_v1_workflows_deployments_name_workers_get_parameters\}

###### name \{#operation-list_deployment_workers_v1_workflows_deployments_name_workers_get_parameters_name\}

###### worker_status \{#operation-list_deployment_workers_v1_workflows_deployments_name_workers_get_parameters_worker_status\}

Filter by worker activity. active=only active, inactive=only inactive, None=no filter

###### limit \{#operation-list_deployment_workers_v1_workflows_deployments_name_workers_get_parameters_limit\}

Maximum number of workers to return

###### cursor \{#operation-list_deployment_workers_v1_workflows_deployments_name_workers_get_parameters_cursor\}

Cursor from a previous response's `next_cursor`. Resend `worker_status` unchanged alongside it.

#### Responses Examples \{#operation-list_deployment_workers_v1_workflows_deployments_name_workers_get_responses-examples\}

200

```json
{
  "next_cursor": null,
  "workers": [
    {
      "created_at": "2025-10-07T20:56:01.974Z",
      "is_active": false,
      "last_heartbeat": "2025-10-07T20:56:01.974Z",
      "name": "ipsum eiusmod",
      "updated_at": "2025-10-07T20:56:01.974Z"
    }
  ]
}
```

#### Responses \{#operation-list_deployment_workers_v1_workflows_deployments_name_workers_get_responses\}

200

Successful Response

###### next_cursor \{#operation-list_deployment_workers_v1_workflows_deployments_name_workers_get_responses_200_application-json_next_cursor\}

Cursor for the next page of results

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### workers \{#operation-list_deployment_workers_v1_workflows_deployments_name_workers_get_responses_200_application-json_workers\}

Workers registered for the deployment

##### DeploymentWorkerResponse \{#operation-list_deployment_workers_v1_workflows_deployments_name_workers_get_responses_200_application-json_workers_deploymentworkerresponse\}

###### created_at \{#operation-list_deployment_workers_v1_workflows_deployments_name_workers_get_responses_200_application-json_workers_deploymentworkerresponse_created_at\}

When the worker first registered

###### is_active \{#operation-list_deployment_workers_v1_workflows_deployments_name_workers_get_responses_200_application-json_workers_deploymentworkerresponse_is_active\}

Whether this worker's liveness key is currently alive

###### last_heartbeat \{#operation-list_deployment_workers_v1_workflows_deployments_name_workers_get_responses_200_application-json_workers_deploymentworkerresponse_last_heartbeat\}

When the worker last registered

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### location \{#operation-list_deployment_workers_v1_workflows_deployments_name_workers_get_responses_200_application-json_workers_deploymentworkerresponse_location\}

Where the deployment is running

##### DeploymentLocation \{#operation-list_deployment_workers_v1_workflows_deployments_name_workers_get_responses_200_application-json_workers_deploymentworkerresponse_location_deploymentlocation\}

Where the deployment is running

###### k8s_cluster \{#operation-list_deployment_workers_v1_workflows_deployments_name_workers_get_responses_200_application-json_workers_deploymentworkerresponse_location_deploymentlocation_k8s_cluster\}

K8s cluster name, if applicable

###### k8s_namespace \{#operation-list_deployment_workers_v1_workflows_deployments_name_workers_get_responses_200_application-json_workers_deploymentworkerresponse_location_deploymentlocation_k8s_namespace\}

K8s namespace, if applicable

###### location_type \{#operation-list_deployment_workers_v1_workflows_deployments_name_workers_get_responses_200_application-json_workers_deploymentworkerresponse_location_deploymentlocation_location_type\}

###### name \{#operation-list_deployment_workers_v1_workflows_deployments_name_workers_get_responses_200_application-json_workers_deploymentworkerresponse_name\}

Worker name

###### updated_at \{#operation-list_deployment_workers_v1_workflows_deployments_name_workers_get_responses_200_application-json_workers_deploymentworkerresponse_updated_at\}

Deprecated alias of last_heartbeat

### <b>GET</b> /v1/workflows/deployments/\{name\}/archive \{#operation-get_deployment_archive_v1_workflows_deployments_name_archive_get\}

_Get Deployment Archive_

Get the archive a managed deployment builds from, with a signed URL to download it.

`download_url` expires within 24 hours, and is null once Mistral Cloud has deleted the archive.
A deployment that builds from a repository answers 404.

cURL

```curl
curl https://api.mistral.ai/v1/workflows/deployments/{name}/archive \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_deployment_archive_v1_workflows_deployments_name_archive_get_parameters\}

###### name \{#operation-get_deployment_archive_v1_workflows_deployments_name_archive_get_parameters_name\}

#### Responses Examples \{#operation-get_deployment_archive_v1_workflows_deployments_name_archive_get_responses-examples\}

200

```json
{
  "archive_id": "ipsum eiusmod"
}
```

#### Responses \{#operation-get_deployment_archive_v1_workflows_deployments_name_archive_get_responses\}

200

Successful Response

###### archive_id \{#operation-get_deployment_archive_v1_workflows_deployments_name_archive_get_responses_200_application-json_archive_id\}

Mistral Cloud archive the worker builds from

###### download_url \{#operation-get_deployment_archive_v1_workflows_deployments_name_archive_get_responses_200_application-json_download_url\}

A signed URL to download the archive, which expires within 24 hours. Null once Mistral Cloud has deleted the archive.

### <b>POST</b> /v1/workflows/deployments/archives \{#operation-create_deployment_archive_v1_workflows_deployments_archives_post\}

_Create Deployment Archive_

Create an empty archive, with a signed URL to upload the tarball a managed deployment builds from.

PUT the gzipped tar to `upload_url` with `upload_headers`, then pass `archive_id` in the spec on create or update.

cURL

```curl
curl https://api.mistral.ai/v1/workflows/deployments/archives \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "size": 87
}'
```

#### Request Example \{#operation-create_deployment_archive_v1_workflows_deployments_archives_post_request-examples\}

```json
{
  "size": 87
}
```

#### Request Body \{#operation-create_deployment_archive_v1_workflows_deployments_archives_post_request\}

The size of the gzipped tar a managed deployment will build from.

###### size \{#operation-create_deployment_archive_v1_workflows_deployments_archives_post_request_size\}

Size of the gzipped tar in bytes, at most 256 MiB. The upload URL accepts exactly this size.

#### Responses Examples \{#operation-create_deployment_archive_v1_workflows_deployments_archives_post_responses-examples\}

201

```json
{
  "archive_id": "ipsum eiusmod",
  "upload_headers": [
    "consequat do"
  ],
  "upload_url": "reprehenderit ut dolore"
}
```

#### Server-Side Events \{#operation-create_deployment_archive_v1_workflows_deployments_archives_post_responses\}

201

Successful Response

###### archive_id \{#operation-create_deployment_archive_v1_workflows_deployments_archives_post_responses_201_application-json_archive_id\}

Pass it as the spec's `archive_id` once the upload has finished.

###### upload_headers \{#operation-create_deployment_archive_v1_workflows_deployments_archives_post_responses_201_application-json_upload_headers\}

Headers the PUT must send for the signed URL to accept it.

###### upload_url \{#operation-create_deployment_archive_v1_workflows_deployments_archives_post_responses_201_application-json_upload_url\}

A signed URL to PUT the tarball to. It grants write access, so keep it secret.

### <b>GET</b> /v1/workflows/deployments/\{name\}/logs \{#operation-get_deployment_logs\}

_Get Deployment Logs_

Retrieve logs for a deployment (across all of its workers).

Use `after`/`before`/`order` on the first request to set the time range and sort order; for
the next pages pass the `cursor` from the previous response (it remembers the range and order).

`log_type=build` serves the managed build pipeline's output instead. It pages the same way,
and a null `next_cursor` means the window is drained.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.deployments.getDeploymentLogs({
    name: "<value>",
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

    res = mistral.workflows.deployments.get_deployment_logs(name="<value>", order="asc", limit=50)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/deployments/{name}/logs \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_deployment_logs_parameters\}

###### name \{#operation-get_deployment_logs_parameters_name\}

###### log_type \{#operation-get_deployment_logs_parameters_log_type\}

Which stream to read. 'runtime' is the workers' own logs; 'build' reads the image build output and requires a managed deployment.

###### worker_name \{#operation-get_deployment_logs_parameters_worker_name\}

Filter logs by worker name

###### workflow_name \{#operation-get_deployment_logs_parameters_workflow_name\}

Filter logs by workflow name

###### after \{#operation-get_deployment_logs_parameters_after\}

Only return logs at or after this timestamp

###### before \{#operation-get_deployment_logs_parameters_before\}

Only return logs before this timestamp

###### order \{#operation-get_deployment_logs_parameters_order\}

First-page sort order: 'asc' (oldest first) or 'desc'. Ignored when `cursor` is set.

###### cursor \{#operation-get_deployment_logs_parameters_cursor\}

Pagination cursor from a previous response's `next_cursor`; carries the window and order

###### limit \{#operation-get_deployment_logs_parameters_limit\}

Maximum number of logs to return

#### Responses Examples \{#operation-get_deployment_logs_responses-examples\}

200

```json
{
  "results": [
    {
      "body": "ipsum eiusmod",
      "log_attributes": [
        "consequat do"
      ],
      "severity_text": "reprehenderit ut dolore",
      "span_id": "occaecat dolor sit",
      "timestamp": "2025-10-07T20:56:01.974Z",
      "trace_id": "nostrud"
    }
  ]
}
```

#### Responses \{#operation-get_deployment_logs_responses\}

200

Successful Response

###### next_cursor \{#operation-get_deployment_logs_responses_200_application-json_next_cursor\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### results \{#operation-get_deployment_logs_responses_200_application-json_results\}

##### DeploymentLogRecord \{#operation-get_deployment_logs_responses_200_application-json_results_deploymentlogrecord\}

###### body \{#operation-get_deployment_logs_responses_200_application-json_results_deploymentlogrecord_body\}

###### log_attributes \{#operation-get_deployment_logs_responses_200_application-json_results_deploymentlogrecord_log_attributes\}

###### severity_text \{#operation-get_deployment_logs_responses_200_application-json_results_deploymentlogrecord_severity_text\}

###### span_id \{#operation-get_deployment_logs_responses_200_application-json_results_deploymentlogrecord_span_id\}

###### timestamp \{#operation-get_deployment_logs_responses_200_application-json_results_deploymentlogrecord_timestamp\}

###### trace_id \{#operation-get_deployment_logs_responses_200_application-json_results_deploymentlogrecord_trace_id\}

### <b>GET</b> /v1/workflows/deployments/\{name\}/logs/stream \{#operation-stream_deployment_logs\}

_Stream Deployment Logs_

Stream logs for a deployment (all of its workers) via SSE.

Resume cursor comes from the `Last-Event-ID` header or `last_event_id` query param (header wins)
and takes precedence over `after`; omit all to tail from the deployment start.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.workflows.deployments.streamDeploymentLogs({
    name: "<value>",
  });

  for await (const event of result) {
    console.log(event);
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

    res = mistral.workflows.deployments.stream_deployment_logs(name="<value>")

    with res as event_stream:
        for event in event_stream:
            # handle event
            print(event, flush=True)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/deployments/{name}/logs/stream \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-stream_deployment_logs_parameters\}

###### name \{#operation-stream_deployment_logs_parameters_name\}

###### worker_name \{#operation-stream_deployment_logs_parameters_worker_name\}

Filter logs by worker name

###### workflow_name \{#operation-stream_deployment_logs_parameters_workflow_name\}

Filter logs by workflow name

###### after \{#operation-stream_deployment_logs_parameters_after\}

Start a fresh stream at this timestamp (ignored when resuming via last_event_id)

###### last_event_id \{#operation-stream_deployment_logs_parameters_last_event_id\}

Resume from this cursor (a prior response's SSE id)

###### Last-Event-ID \{#operation-stream_deployment_logs_parameters_last-event-id\}

Resume from this cursor (a prior response's SSE id). Takes precedence over the query parameter.

#### Responses Examples \{#operation-stream_deployment_logs_responses-examples\}

200

```json
null
```

#### Server-Side Events \{#operation-stream_deployment_logs_responses\}

200

<FrontMatterDisplayType
/>

Stream of Server-Sent Events (SSE): `log` events carry a DeploymentLogRecord; `error` events carry a StreamError payload.

##### ResponseBody \{#operation-stream_deployment_logs_responses_200_text-event-stream_responsebody\}

Stream of Server-Sent Events (SSE): `log` events carry a DeploymentLogRecord; `error` events carry a StreamError payload.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-stream_deployment_logs_responses_200_text-event-stream_responsebody_data\}

##### DeploymentLogRecord \{#operation-stream_deployment_logs_responses_200_text-event-stream_responsebody_data_deploymentlogrecord\}

###### body \{#operation-stream_deployment_logs_responses_200_text-event-stream_responsebody_data_deploymentlogrecord_body\}

###### log_attributes \{#operation-stream_deployment_logs_responses_200_text-event-stream_responsebody_data_deploymentlogrecord_log_attributes\}

###### severity_text \{#operation-stream_deployment_logs_responses_200_text-event-stream_responsebody_data_deploymentlogrecord_severity_text\}

###### span_id \{#operation-stream_deployment_logs_responses_200_text-event-stream_responsebody_data_deploymentlogrecord_span_id\}

###### timestamp \{#operation-stream_deployment_logs_responses_200_text-event-stream_responsebody_data_deploymentlogrecord_timestamp\}

###### trace_id \{#operation-stream_deployment_logs_responses_200_text-event-stream_responsebody_data_deploymentlogrecord_trace_id\}

##### StreamError \{#operation-stream_deployment_logs_responses_200_text-event-stream_responsebody_data_streamerror\}

###### error \{#operation-stream_deployment_logs_responses_200_text-event-stream_responsebody_data_streamerror_error\}

###### reason \{#operation-stream_deployment_logs_responses_200_text-event-stream_responsebody_data_streamerror_reason\}

###### event \{#operation-stream_deployment_logs_responses_200_text-event-stream_responsebody_event\}

###### id \{#operation-stream_deployment_logs_responses_200_text-event-stream_responsebody_id\}
