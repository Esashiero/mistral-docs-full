# Beta Admin Scim Endpoints

(beta) Admin - Scim API.

### Examples

Real world code examples

_Trigger Scim Sync_

**POST** /v1/admin/scim/sync

---

Trigger an on-demand SCIM synchronization for the Organization.

Requires SAML authentication to be enabled and the Organization to be in SCIM user provisioning mode. A dry run previews every change without applying it; a real run applies the categories selected in `sync_config`. Only one run may be active at a time — a conflicting request returns the already-active run.

### Security

application/json

##### AdminApiKey

### Request Body

application/json

##### dry\_run

boolean

_Default Value:_ `true`

Preview all synchronization changes without applying them.

##### sync\_config

[AdminScimSyncConfig](https://docs.mistral.ai/api/endpoint/beta/admin/scim#operation-users_api_admin_scim_sync_trigger_scim_sync_request_sync_config_adminscimsyncconfig)
|null

Categories to synchronize. Required when dry\_run is false; ignored for dry runs.

202

Accepted

##### run\_id

\*string

Unique identifier of the created SCIM synchronization run.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/scim/sync \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

    curl https://api.mistral.ai/v1/admin/scim/sync \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

202

    {
      "run_id": "6f9619ff-8b86-d011-b42d-00cf4fc964ff"
    }

    {
      "run_id": "6f9619ff-8b86-d011-b42d-00cf4fc964ff"
    }

_Get Scim Sync Run_

**GET** /v1/admin/scim/sync/{run\_id}

---

Retrieve an on-demand SCIM synchronization run for the Organization.

Returns the run's lifecycle status along with the preview or result summary once the synchronization plan has been built.

### Security

application/json

##### AdminApiKey

### Parameters

application/json

##### run\_id

\*string

Identifier of the SCIM synchronization run.

200

OK

##### created\_at

\*date-time

Time at which the synchronization run was created.

##### dry\_run

\*boolean

Whether the run only previewed changes.

##### error\_message

\*string|null

Failure detail when the synchronization run could not complete.

##### finished\_at

\*date-time|null

Time at which processing finished, if it has finished.

##### run\_id

\*string

Unique identifier of the SCIM synchronization run.

##### started\_at

\*date-time|null

Time at which processing started, if it has started.

##### status

\*"PENDING"|"RUNNING"|"SUCCESS"|"SKIPPED"|"FAILED"

##### summary

\*[ScimSyncSummaryOut](https://docs.mistral.ai/api/endpoint/beta/admin/scim#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout)
|null

Preview or result summary, available after the synchronization plan is built.

##### sync\_config

\*[AdminScimSyncConfig](https://docs.mistral.ai/api/endpoint/beta/admin/scim#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_sync_config_adminscimsyncconfig)
|null

Categories to synchronize. Required when dry\_run is false; ignored for dry runs.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/scim/sync/{run_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/admin/scim/sync/{run_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "created_at": "2026-07-28T10:00:00Z",
      "dry_run": "true",
      "error_message": null,
      "finished_at": null,
      "run_id": "6f9619ff-8b86-d011-b42d-00cf4fc964ff",
      "started_at": null,
      "status": "PENDING",
      "summary": null,
      "sync_config": null
    }

    {
      "created_at": "2026-07-28T10:00:00Z",
      "dry_run": "true",
      "error_message": null,
      "finished_at": null,
      "run_id": "6f9619ff-8b86-d011-b42d-00cf4fc964ff",
      "started_at": null,
      "status": "PENDING",
      "summary": null,
      "sync_config": null
    }
