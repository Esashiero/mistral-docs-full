# Beta Admin Vibe Code Analytics

Source: /api/endpoint/beta/admin/vibe-code-analytics

> Admin usage analytics for Vibe Code.

## Beta Admin Vibe Code Analytics Endpoints

Admin usage analytics for Vibe Code.

### <b>GET</b> /v1/admin/analytics/vibe/code/usage/by\_workspace \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace\}

_Usage by workspace_

Get Vibe Code usage for a Workspace.

cURL

```curl
curl https://api.mistral.ai/v1/admin/analytics/vibe/code/usage/by_workspace \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_security\}

###### AdminApiKey \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_security_adminapikey\}

#### Parameters \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_parameters\}

###### start_time \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_parameters_start_time\}

Start of the queried window, as a Unix timestamp in seconds.

###### end_time \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_parameters_end_time\}

End of the queried window, as a Unix timestamp in seconds.

###### workspace_id \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_parameters_workspace_id\}

Workspace ID to filter results.

#### Responses Examples \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses-examples\}

200

```json
{
  "active_users": [
    {
      "day": "2025-12-17",
      "nb_active_users_acp": "40",
      "nb_active_users_cli": "96",
      "nb_active_users_programmatic": "12",
      "nb_active_users_total": "148"
    }
  ],
  "consumed_tokens": [
    {
      "cached_tokens": "128000",
      "day": "2025-12-17",
      "input_tokens": "512000",
      "model": "codestral-latest",
      "output_tokens": "98000"
    }
  ],
  "end_time": "1767225600",
  "session_durations": [
    {
      "day": "2025-12-17",
      "total_duration_hours": "214.5"
    }
  ],
  "sessions": [
    {
      "day": "2025-12-17",
      "nb_sessions": "342",
      "nb_sessions_acp": "98",
      "nb_sessions_cli": "210",
      "nb_sessions_programmatic": "34"
    }
  ],
  "start_time": "1764547200",
  "tool_calls": [
    {
      "approval_always": "700",
      "approval_ask": "120",
      "approval_never": "70",
      "day": "2025-12-17",
      "status_failure": "62",
      "status_skipped": "48",
      "status_success": "780",
      "total": "890"
    }
  ],
  "tool_calls_by_name": [
    {
      "count": "342",
      "day": "2025-12-17",
      "tool_name": "run_command"
    }
  ],
  "user_prompts": [
    {
      "day": "2025-12-17",
      "nb_prompts_acp": "720",
      "nb_prompts_cli": "1500",
      "nb_prompts_programmatic": "230",
      "nb_prompts_total": "2450"
    }
  ]
}
```

#### Responses \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### active_users \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_active_users\}

##### VibeActiveUsersStat \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_active_users_vibeactiveusersstat\}

###### day \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_active_users_vibeactiveusersstat_day\}

_Example:_

```
2025-12-17
```

###### nb_active_users_acp \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_active_users_vibeactiveusersstat_nb_active_users_acp\}

_Example:_

```
40
```

###### nb_active_users_cli \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_active_users_vibeactiveusersstat_nb_active_users_cli\}

_Example:_

```
96
```

###### nb_active_users_programmatic \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_active_users_vibeactiveusersstat_nb_active_users_programmatic\}

_Example:_

```
12
```

###### nb_active_users_total \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_active_users_vibeactiveusersstat_nb_active_users_total\}

_Example:_

```
148
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### consumed_tokens \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_consumed_tokens\}

##### VibeConsumedTokensStat \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_consumed_tokens_vibeconsumedtokensstat\}

###### cached_tokens \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_consumed_tokens_vibeconsumedtokensstat_cached_tokens\}

_Example:_

```
128000
```

###### day \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_consumed_tokens_vibeconsumedtokensstat_day\}

_Example:_

```
2025-12-17
```

###### input_tokens \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_consumed_tokens_vibeconsumedtokensstat_input_tokens\}

_Example:_

```
512000
```

###### model \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_consumed_tokens_vibeconsumedtokensstat_model\}

_Example:_

```
codestral-latest
```

###### output_tokens \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_consumed_tokens_vibeconsumedtokensstat_output_tokens\}

_Example:_

```
98000
```

###### end_time \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_end_time\}

End of the queried window, as a Unix timestamp in seconds.

_Example:_

```
1767225600
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### session_durations \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_session_durations\}

##### VibeSessionDurationStat \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_session_durations_vibesessiondurationstat\}

###### day \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_session_durations_vibesessiondurationstat_day\}

_Example:_

```
2025-12-17
```

###### total_duration_hours \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_session_durations_vibesessiondurationstat_total_duration_hours\}

_Example:_

```
214.5
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### sessions \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_sessions\}

##### VibeSessionStat \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_sessions_vibesessionstat\}

###### day \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_sessions_vibesessionstat_day\}

_Example:_

```
2025-12-17
```

###### nb_sessions \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_sessions_vibesessionstat_nb_sessions\}

_Example:_

```
342
```

###### nb_sessions_acp \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_sessions_vibesessionstat_nb_sessions_acp\}

_Example:_

```
98
```

###### nb_sessions_cli \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_sessions_vibesessionstat_nb_sessions_cli\}

_Example:_

```
210
```

###### nb_sessions_programmatic \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_sessions_vibesessionstat_nb_sessions_programmatic\}

_Example:_

```
34
```

###### start_time \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_start_time\}

Start of the queried window, as a Unix timestamp in seconds.

_Example:_

```
1764547200
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_calls \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_tool_calls\}

##### VibeToolCallsStat \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_tool_calls_vibetoolcallsstat\}

###### approval_always \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_tool_calls_vibetoolcallsstat_approval_always\}

_Example:_

```
700
```

###### approval_ask \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_tool_calls_vibetoolcallsstat_approval_ask\}

_Example:_

```
120
```

###### approval_never \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_tool_calls_vibetoolcallsstat_approval_never\}

_Example:_

```
70
```

###### day \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_tool_calls_vibetoolcallsstat_day\}

_Example:_

```
2025-12-17
```

###### status_failure \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_tool_calls_vibetoolcallsstat_status_failure\}

_Example:_

```
62
```

###### status_skipped \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_tool_calls_vibetoolcallsstat_status_skipped\}

_Example:_

```
48
```

###### status_success \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_tool_calls_vibetoolcallsstat_status_success\}

_Example:_

```
780
```

###### total \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_tool_calls_vibetoolcallsstat_total\}

_Example:_

```
890
```

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tool_calls_by_name \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_tool_calls_by_name\}

##### VibeToolCallsByNameStat \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_tool_calls_by_name_vibetoolcallsbynamestat\}

###### count \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_tool_calls_by_name_vibetoolcallsbynamestat_count\}

_Example:_

```
342
```

###### day \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_tool_calls_by_name_vibetoolcallsbynamestat_day\}

_Example:_

```
2025-12-17
```

###### tool_name \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_tool_calls_by_name_vibetoolcallsbynamestat_tool_name\}

_Example:_

```
run_command
```

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### user_prompts \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_user_prompts\}

##### VibeUserPromptsStat \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_user_prompts_vibeuserpromptsstat\}

###### day \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_user_prompts_vibeuserpromptsstat_day\}

_Example:_

```
2025-12-17
```

###### nb_prompts_acp \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_user_prompts_vibeuserpromptsstat_nb_prompts_acp\}

_Example:_

```
720
```

###### nb_prompts_cli \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_user_prompts_vibeuserpromptsstat_nb_prompts_cli\}

_Example:_

```
1500
```

###### nb_prompts_programmatic \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_user_prompts_vibeuserpromptsstat_nb_prompts_programmatic\}

_Example:_

```
230
```

###### nb_prompts_total \{#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_user_prompts_vibeuserpromptsstat_nb_prompts_total\}

_Example:_

```
2450
```

### <b>GET</b> /v1/admin/analytics/vibe/code/usage/by\_organization \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization\}

_Usage by organization_

Get Vibe Code usage for the Organization.

cURL

```curl
curl https://api.mistral.ai/v1/admin/analytics/vibe/code/usage/by_organization \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_security\}

###### AdminApiKey \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_security_adminapikey\}

#### Parameters \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_parameters\}

###### start_time \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_parameters_start_time\}

Start of the queried window, as a Unix timestamp in seconds.

###### end_time \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_parameters_end_time\}

End of the queried window, as a Unix timestamp in seconds.

#### Responses Examples \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses-examples\}

200

```json
{
  "end_time": "1767225600",
  "next_edit_active_users": [
    {
      "day": "2025-12-17",
      "nb_active_users": "87"
    }
  ],
  "next_edit_modified_loc": [
    {
      "day": "2025-12-17",
      "lines_deleted": "1800",
      "lines_inserted": "4200",
      "lines_total": "18000",
      "lines_unchanged": "12000"
    }
  ],
  "next_edit_suggestions": [
    {
      "day": "2025-12-17",
      "force_generated_false": "4500",
      "force_generated_true": "900",
      "outcome_aborted": "250",
      "outcome_accepted": "3100",
      "outcome_dismissed": "150",
      "outcome_rejected": "1500",
      "outcome_timeout": "400",
      "surface_ghost_text": "3400",
      "surface_widget": "2000",
      "total_suggestions": "5400"
    }
  ],
  "start_time": "1764547200"
}
```

#### Responses \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses\}

200

Successful Response

###### end_time \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses_200_application-json_end_time\}

End of the queried window, as a Unix timestamp in seconds.

_Example:_

```
1767225600
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### next_edit_active_users \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses_200_application-json_next_edit_active_users\}

##### VibeNextEditActiveUsersStat \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses_200_application-json_next_edit_active_users_vibenexteditactiveusersstat\}

###### day \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses_200_application-json_next_edit_active_users_vibenexteditactiveusersstat_day\}

_Example:_

```
2025-12-17
```

###### nb_active_users \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses_200_application-json_next_edit_active_users_vibenexteditactiveusersstat_nb_active_users\}

_Example:_

```
87
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### next_edit_modified_loc \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses_200_application-json_next_edit_modified_loc\}

##### VibeNextEditModifiedLOCStat \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses_200_application-json_next_edit_modified_loc_vibenexteditmodifiedlocstat\}

###### day \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses_200_application-json_next_edit_modified_loc_vibenexteditmodifiedlocstat_day\}

_Example:_

```
2025-12-17
```

###### lines_deleted \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses_200_application-json_next_edit_modified_loc_vibenexteditmodifiedlocstat_lines_deleted\}

_Example:_

```
1800
```

###### lines_inserted \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses_200_application-json_next_edit_modified_loc_vibenexteditmodifiedlocstat_lines_inserted\}

_Example:_

```
4200
```

###### lines_total \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses_200_application-json_next_edit_modified_loc_vibenexteditmodifiedlocstat_lines_total\}

_Example:_

```
18000
```

###### lines_unchanged \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses_200_application-json_next_edit_modified_loc_vibenexteditmodifiedlocstat_lines_unchanged\}

_Example:_

```
12000
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### next_edit_suggestions \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses_200_application-json_next_edit_suggestions\}

##### VibeNextEditSuggestionStat \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses_200_application-json_next_edit_suggestions_vibenexteditsuggestionstat\}

###### day \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses_200_application-json_next_edit_suggestions_vibenexteditsuggestionstat_day\}

_Example:_

```
2025-12-17
```

###### force_generated_false \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses_200_application-json_next_edit_suggestions_vibenexteditsuggestionstat_force_generated_false\}

_Example:_

```
4500
```

###### force_generated_true \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses_200_application-json_next_edit_suggestions_vibenexteditsuggestionstat_force_generated_true\}

_Example:_

```
900
```

###### outcome_aborted \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses_200_application-json_next_edit_suggestions_vibenexteditsuggestionstat_outcome_aborted\}

_Example:_

```
250
```

###### outcome_accepted \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses_200_application-json_next_edit_suggestions_vibenexteditsuggestionstat_outcome_accepted\}

_Example:_

```
3100
```

###### outcome_dismissed \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses_200_application-json_next_edit_suggestions_vibenexteditsuggestionstat_outcome_dismissed\}

_Example:_

```
150
```

###### outcome_rejected \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses_200_application-json_next_edit_suggestions_vibenexteditsuggestionstat_outcome_rejected\}

_Example:_

```
1500
```

###### outcome_timeout \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses_200_application-json_next_edit_suggestions_vibenexteditsuggestionstat_outcome_timeout\}

_Example:_

```
400
```

###### surface_ghost_text \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses_200_application-json_next_edit_suggestions_vibenexteditsuggestionstat_surface_ghost_text\}

_Example:_

```
3400
```

###### surface_widget \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses_200_application-json_next_edit_suggestions_vibenexteditsuggestionstat_surface_widget\}

_Example:_

```
2000
```

###### total_suggestions \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses_200_application-json_next_edit_suggestions_vibenexteditsuggestionstat_total_suggestions\}

_Example:_

```
5400
```

###### start_time \{#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses_200_application-json_start_time\}

Start of the queried window, as a Unix timestamp in seconds.

_Example:_

```
1764547200
```
