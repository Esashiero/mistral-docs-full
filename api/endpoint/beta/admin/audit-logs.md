# Beta Admin Audit Logs

Source: /api/endpoint/beta/admin/audit-logs

> (beta) Admin API - access audit logs. Requires an admin API key.

## Beta Admin Audit Logs Endpoints

(beta) Admin API - access audit logs. Requires an admin API key.

### <b>GET</b> /v1/admin/audit-logs \{#operation-users_api_admin_audit_logs_get_audit_logs\}

_Get Audit Logs_

List audit log entries for the Organization.

**Deprecated.** Use `GET /v2/admin/audit-logs`, which pages with a cursor. Paging this route with
`before` or `after` skips or repeats entries that share a creation time.

Answers 500 with error code 16003 when the query exceeds its time limit; narrow the filters and retry.

cURL

```curl
curl https://api.mistral.ai/v1/admin/audit-logs \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-users_api_admin_audit_logs_get_audit_logs_security\}

###### AdminApiKey \{#operation-users_api_admin_audit_logs_get_audit_logs_security_adminapikey\}

#### Parameters \{#operation-users_api_admin_audit_logs_get_audit_logs_parameters\}

###### actor_type \{#operation-users_api_admin_audit_logs_get_audit_logs_parameters_actor_type\}

Actor types to include in the audit log results.

###### event_type \{#operation-users_api_admin_audit_logs_get_audit_logs_parameters_event_type\}

Event types to include in the audit log results.

###### target_type \{#operation-users_api_admin_audit_logs_get_audit_logs_parameters_target_type\}

Target resource types to include in the audit log results.

###### actor_user_uuid \{#operation-users_api_admin_audit_logs_get_audit_logs_parameters_actor_user_uuid\}

Filter logs by the UUID of the user who performed the action.

###### actor_service_account_id \{#operation-users_api_admin_audit_logs_get_audit_logs_parameters_actor_service_account_id\}

Filter logs by the service account recorded in actor_metadata.service_account_id. Logs from services that do not record it are not matched.

###### actor_api_key_id \{#operation-users_api_admin_audit_logs_get_audit_logs_parameters_actor_api_key_id\}

Filter logs by the ID of the API key that performed the action, whether a user or a service account used it.

###### sort \{#operation-users_api_admin_audit_logs_get_audit_logs_parameters_sort\}

Sort order for audit log entries.

###### after \{#operation-users_api_admin_audit_logs_get_audit_logs_parameters_after\}

Return audit log entries after this time.

###### before \{#operation-users_api_admin_audit_logs_get_audit_logs_parameters_before\}

Return audit log entries before this time.

###### limit \{#operation-users_api_admin_audit_logs_get_audit_logs_parameters_limit\}

Maximum number of results to return.

#### Responses Examples \{#operation-users_api_admin_audit_logs_get_audit_logs_responses-examples\}

200

```json
[
  {
    "actor_metadata": [
      "ipsum eiusmod"
    ],
    "actor_type": "HUMAN",
    "created_at": "2025-10-07T20:56:01.974Z",
    "event_metadata": [
      "consequat do"
    ],
    "event_type": "user.create",
    "log_id": 87,
    "target_metadata": [
      "reprehenderit ut dolore"
    ],
    "target_type": "USER"
  }
]
```

#### Responses \{#operation-users_api_admin_audit_logs_get_audit_logs_responses\}

200

<FrontMatterDisplayType
/>

OK

##### AuditLogOut \{#operation-users_api_admin_audit_logs_get_audit_logs_responses_200_application-json_auditlogout\}

###### actor_metadata \{#operation-users_api_admin_audit_logs_get_audit_logs_responses_200_application-json_auditlogout_actor_metadata\}

Details about who performed the action.

###### actor_type \{#operation-users_api_admin_audit_logs_get_audit_logs_responses_200_application-json_auditlogout_actor_type\}

###### created_at \{#operation-users_api_admin_audit_logs_get_audit_logs_responses_200_application-json_auditlogout_created_at\}

Time when the audit log entry was created.

###### event_metadata \{#operation-users_api_admin_audit_logs_get_audit_logs_responses_200_application-json_auditlogout_event_metadata\}

Details about the recorded action.

###### event_type \{#operation-users_api_admin_audit_logs_get_audit_logs_responses_200_application-json_auditlogout_event_type\}

###### log_id \{#operation-users_api_admin_audit_logs_get_audit_logs_responses_200_application-json_auditlogout_log_id\}

Audit log entry ID.

###### organization_uuid \{#operation-users_api_admin_audit_logs_get_audit_logs_responses_200_application-json_auditlogout_organization_uuid\}

Organization ID for the audit log entry.

###### target_metadata \{#operation-users_api_admin_audit_logs_get_audit_logs_responses_200_application-json_auditlogout_target_metadata\}

Details about the affected resource.

###### target_type \{#operation-users_api_admin_audit_logs_get_audit_logs_responses_200_application-json_auditlogout_target_type\}

###### workspace_uuid \{#operation-users_api_admin_audit_logs_get_audit_logs_responses_200_application-json_auditlogout_workspace_uuid\}

Workspace ID for the audit log entry.
