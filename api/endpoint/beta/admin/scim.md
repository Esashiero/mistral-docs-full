# Beta Admin SCIM

Source: /api/endpoint/beta/admin/scim

> (beta) Admin - Scim API.

## Beta Admin SCIM Endpoints

(beta) Admin - Scim API.

### <b>POST</b> /v1/admin/scim/sync \{#operation-users_api_admin_scim_sync_trigger_scim_sync\}

_Trigger Scim Sync_

Trigger an on-demand SCIM synchronization for the Organization.

Requires SAML authentication to be enabled and the Organization to be in SCIM
user provisioning mode. A dry run previews every change without applying it;
a real run applies the categories selected in `sync_config`. Only one run may
be active at a time — a conflicting request returns the already-active run.

cURL

```curl
curl https://api.mistral.ai/v1/admin/scim/sync \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Security \{#operation-users_api_admin_scim_sync_trigger_scim_sync_security\}

###### AdminApiKey \{#operation-users_api_admin_scim_sync_trigger_scim_sync_security_adminapikey\}

#### Request Example \{#operation-users_api_admin_scim_sync_trigger_scim_sync_request-examples\}

```json
{}
```

#### Request Body \{#operation-users_api_admin_scim_sync_trigger_scim_sync_request\}

###### dry_run \{#operation-users_api_admin_scim_sync_trigger_scim_sync_request_dry_run\}

Preview all synchronization changes without applying them.

_Example:_

```
true
```

_Default Value:_ `true`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### sync_config \{#operation-users_api_admin_scim_sync_trigger_scim_sync_request_sync_config\}

Categories to synchronize. Required when dry_run is false; ignored for dry runs.

##### AdminScimSyncConfig \{#operation-users_api_admin_scim_sync_trigger_scim_sync_request_sync_config_adminscimsyncconfig\}

Categories to synchronize. Required when dry_run is false; ignored for dry runs.

###### delete_missing_groups \{#operation-users_api_admin_scim_sync_trigger_scim_sync_request_sync_config_adminscimsyncconfig_delete_missing_groups\}

Delete Organization groups that are absent from the SCIM provider.

_Example:_

```
false
```

_Default Value:_ `false`

###### deprovision_users \{#operation-users_api_admin_scim_sync_trigger_scim_sync_request_sync_config_adminscimsyncconfig_deprovision_users\}

Remove Organization users that are inactive or absent from the SCIM provider.

_Example:_

```
false
```

_Default Value:_ `false`

###### sync_groups \{#operation-users_api_admin_scim_sync_trigger_scim_sync_request_sync_config_adminscimsyncconfig_sync_groups\}

Synchronize group metadata from the SCIM provider.

_Example:_

```
true
```

###### sync_memberships \{#operation-users_api_admin_scim_sync_trigger_scim_sync_request_sync_config_adminscimsyncconfig_sync_memberships\}

Synchronize additions and removals of users in SCIM groups.

_Example:_

```
true
```

###### sync_users \{#operation-users_api_admin_scim_sync_trigger_scim_sync_request_sync_config_adminscimsyncconfig_sync_users\}

Add users found in the SCIM provider to the Organization.

_Example:_

```
true
```

#### Responses Examples \{#operation-users_api_admin_scim_sync_trigger_scim_sync_responses-examples\}

202

```json
{
  "run_id": "6f9619ff-8b86-d011-b42d-00cf4fc964ff"
}
```

#### Server-Side Events \{#operation-users_api_admin_scim_sync_trigger_scim_sync_responses\}

202

Accepted

###### run_id \{#operation-users_api_admin_scim_sync_trigger_scim_sync_responses_202_application-json_run_id\}

Unique identifier of the created SCIM synchronization run.

_Example:_

```
6f9619ff-8b86-d011-b42d-00cf4fc964ff
```

### <b>GET</b> /v1/admin/scim/sync/\{run\_id\} \{#operation-users_api_admin_scim_sync_get_scim_sync_run\}

_Get Scim Sync Run_

Retrieve an on-demand SCIM synchronization run for the Organization.

Returns the run's lifecycle status along with the preview or result summary
once the synchronization plan has been built.

cURL

```curl
curl https://api.mistral.ai/v1/admin/scim/sync/{run_id} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-users_api_admin_scim_sync_get_scim_sync_run_security\}

###### AdminApiKey \{#operation-users_api_admin_scim_sync_get_scim_sync_run_security_adminapikey\}

#### Parameters \{#operation-users_api_admin_scim_sync_get_scim_sync_run_parameters\}

###### run_id \{#operation-users_api_admin_scim_sync_get_scim_sync_run_parameters_run_id\}

Identifier of the SCIM synchronization run.

#### Responses Examples \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses-examples\}

200

```json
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
```

#### Responses \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses\}

200

OK

###### created_at \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_created_at\}

Time at which the synchronization run was created.

_Example:_

```
2026-07-28T10:00:00Z
```

###### dry_run \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_dry_run\}

Whether the run only previewed changes.

_Example:_

```
true
```

###### error_message \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_error_message\}

Failure detail when the synchronization run could not complete.

###### finished_at \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_finished_at\}

Time at which processing finished, if it has finished.

_Example:_

```
2026-07-28T10:00:05Z
```

###### run_id \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_run_id\}

Unique identifier of the SCIM synchronization run.

_Example:_

```
6f9619ff-8b86-d011-b42d-00cf4fc964ff
```

###### started_at \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_started_at\}

Time at which processing started, if it has started.

_Example:_

```
2026-07-28T10:00:01Z
```

###### status \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_status\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### summary \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary\}

Preview or result summary, available after the synchronization plan is built.

##### ScimSyncSummaryOut \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout\}

Preview or result summary, available after the synchronization plan is built.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### groups \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_groups\}

##### ScimSyncGroupsSummaryOut \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_groups_scimsyncgroupssummaryout\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### create \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_groups_scimsyncgroupssummaryout_create\}

##### ScimSyncGroupActionOut \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_groups_scimsyncgroupssummaryout_create_scimsyncgroupactionout\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### group \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_groups_scimsyncgroupssummaryout_create_scimsyncgroupactionout_group\}

##### ScimSyncGroupRefOut \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_groups_scimsyncgroupssummaryout_create_scimsyncgroupactionout_group_scimsyncgrouprefout\}

###### groupName \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_groups_scimsyncgroupssummaryout_create_scimsyncgroupactionout_group_scimsyncgrouprefout_groupname\}

_Example:_

```
Platform Team
```

###### uuid \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_groups_scimsyncgroupssummaryout_create_scimsyncgroupactionout_group_scimsyncgrouprefout_uuid\}

_Example:_

```
33333333-3333-4333-8333-000000000001
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### delete \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_groups_scimsyncgroupssummaryout_delete\}

##### ScimSyncGroupActionOut \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_groups_scimsyncgroupssummaryout_delete_scimsyncgroupactionout\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### group \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_groups_scimsyncgroupssummaryout_delete_scimsyncgroupactionout_group\}

##### ScimSyncGroupRefOut \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_groups_scimsyncgroupssummaryout_delete_scimsyncgroupactionout_group_scimsyncgrouprefout\}

###### groupName \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_groups_scimsyncgroupssummaryout_delete_scimsyncgroupactionout_group_scimsyncgrouprefout_groupname\}

_Example:_

```
Platform Team
```

###### uuid \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_groups_scimsyncgroupssummaryout_delete_scimsyncgroupactionout_group_scimsyncgrouprefout_uuid\}

_Example:_

```
33333333-3333-4333-8333-000000000001
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### update \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_groups_scimsyncgroupssummaryout_update\}

##### ScimSyncGroupUpdateActionOut \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_groups_scimsyncgroupssummaryout_update_scimsyncgroupupdateactionout\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### group \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_groups_scimsyncgroupssummaryout_update_scimsyncgroupupdateactionout_group\}

##### ScimSyncGroupRefOut \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_groups_scimsyncgroupssummaryout_update_scimsyncgroupupdateactionout_group_scimsyncgrouprefout\}

###### groupName \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_groups_scimsyncgroupssummaryout_update_scimsyncgroupupdateactionout_group_scimsyncgrouprefout_groupname\}

_Example:_

```
Platform Team
```

###### uuid \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_groups_scimsyncgroupssummaryout_update_scimsyncgroupupdateactionout_group_scimsyncgrouprefout_uuid\}

_Example:_

```
33333333-3333-4333-8333-000000000001
```

###### previous_groupName \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_groups_scimsyncgroupssummaryout_update_scimsyncgroupupdateactionout_previous_groupname\}

_Example:_

```
Platform Engineering
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### memberships \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_memberships\}

##### ScimSyncMembershipActionOut \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_memberships_scimsyncmembershipactionout\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### group \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_memberships_scimsyncmembershipactionout_group\}

##### ScimSyncGroupRefOut \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_memberships_scimsyncmembershipactionout_group_scimsyncgrouprefout\}

###### groupName \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_memberships_scimsyncmembershipactionout_group_scimsyncgrouprefout_groupname\}

_Example:_

```
Platform Team
```

###### uuid \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_memberships_scimsyncmembershipactionout_group_scimsyncgrouprefout_uuid\}

_Example:_

```
33333333-3333-4333-8333-000000000001
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### users_added \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_memberships_scimsyncmembershipactionout_users_added\}

##### ScimSyncUserRefOut \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_memberships_scimsyncmembershipactionout_users_added_scimsyncuserrefout\}

###### userName \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_memberships_scimsyncmembershipactionout_users_added_scimsyncuserrefout_username\}

_Example:_

```
ada@example.com
```

###### uuid \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_memberships_scimsyncmembershipactionout_users_added_scimsyncuserrefout_uuid\}

_Example:_

```
11111111-1111-4111-8111-000000000001
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### users_removed \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_memberships_scimsyncmembershipactionout_users_removed\}

##### ScimSyncUserRefOut \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_memberships_scimsyncmembershipactionout_users_removed_scimsyncuserrefout\}

###### userName \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_memberships_scimsyncmembershipactionout_users_removed_scimsyncuserrefout_username\}

_Example:_

```
ada@example.com
```

###### uuid \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_memberships_scimsyncmembershipactionout_users_removed_scimsyncuserrefout_uuid\}

_Example:_

```
11111111-1111-4111-8111-000000000001
```

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### users \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_users\}

##### ScimSyncUsersSummaryOut \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_users_scimsyncuserssummaryout\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### deprovision \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_users_scimsyncuserssummaryout_deprovision\}

##### ScimSyncUserActionOut \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_users_scimsyncuserssummaryout_deprovision_scimsyncuseractionout\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### user \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_users_scimsyncuserssummaryout_deprovision_scimsyncuseractionout_user\}

##### ScimSyncUserRefOut \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_users_scimsyncuserssummaryout_deprovision_scimsyncuseractionout_user_scimsyncuserrefout\}

###### userName \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_users_scimsyncuserssummaryout_deprovision_scimsyncuseractionout_user_scimsyncuserrefout_username\}

_Example:_

```
ada@example.com
```

###### uuid \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_users_scimsyncuserssummaryout_deprovision_scimsyncuseractionout_user_scimsyncuserrefout_uuid\}

_Example:_

```
11111111-1111-4111-8111-000000000001
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### provision \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_users_scimsyncuserssummaryout_provision\}

##### ScimSyncUserActionOut \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_users_scimsyncuserssummaryout_provision_scimsyncuseractionout\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### user \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_users_scimsyncuserssummaryout_provision_scimsyncuseractionout_user\}

##### ScimSyncUserRefOut \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_users_scimsyncuserssummaryout_provision_scimsyncuseractionout_user_scimsyncuserrefout\}

###### userName \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_users_scimsyncuserssummaryout_provision_scimsyncuseractionout_user_scimsyncuserrefout_username\}

_Example:_

```
ada@example.com
```

###### uuid \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_summary_scimsyncsummaryout_users_scimsyncuserssummaryout_provision_scimsyncuseractionout_user_scimsyncuserrefout_uuid\}

_Example:_

```
11111111-1111-4111-8111-000000000001
```

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### sync_config \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_sync_config\}

Categories to synchronize. Required when dry_run is false; ignored for dry runs.

##### AdminScimSyncConfig \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_sync_config_adminscimsyncconfig\}

Categories to synchronize. Required when dry_run is false; ignored for dry runs.

###### delete_missing_groups \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_sync_config_adminscimsyncconfig_delete_missing_groups\}

Delete Organization groups that are absent from the SCIM provider.

_Example:_

```
false
```

_Default Value:_ `false`

###### deprovision_users \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_sync_config_adminscimsyncconfig_deprovision_users\}

Remove Organization users that are inactive or absent from the SCIM provider.

_Example:_

```
false
```

_Default Value:_ `false`

###### sync_groups \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_sync_config_adminscimsyncconfig_sync_groups\}

Synchronize group metadata from the SCIM provider.

_Example:_

```
true
```

###### sync_memberships \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_sync_config_adminscimsyncconfig_sync_memberships\}

Synchronize additions and removals of users in SCIM groups.

_Example:_

```
true
```

###### sync_users \{#operation-users_api_admin_scim_sync_get_scim_sync_run_responses_200_application-json_sync_config_adminscimsyncconfig_sync_users\}

Add users found in the SCIM provider to the Organization.

_Example:_

```
true
```
