# Beta Admin Vibe Code Analytics Endpoints

Admin usage analytics for Vibe Code.

### Examples

Real world code examples

_Usage by workspace_

**GET** /v1/admin/analytics/vibe/code/usage/by\_workspace

---

Get Vibe Code usage for a Workspace.

### Security

application/json

##### AdminApiKey

### Parameters

application/json

##### start\_time

\*integer

Start of the queried window, as a Unix timestamp in seconds.

##### end\_time

\*integer

End of the queried window, as a Unix timestamp in seconds.

##### workspace\_id

string|null

Workspace ID to filter results.

200

Successful Response

##### active\_users

\*[array](https://docs.mistral.ai/api/endpoint/beta/admin/vibe-code-analytics#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_active_users_vibeactiveusersstat)
<[VibeActiveUsersStat](https://docs.mistral.ai/api/endpoint/beta/admin/vibe-code-analytics#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_active_users_vibeactiveusersstat)
\>

##### consumed\_tokens

\*[array](https://docs.mistral.ai/api/endpoint/beta/admin/vibe-code-analytics#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_consumed_tokens_vibeconsumedtokensstat)
<[VibeConsumedTokensStat](https://docs.mistral.ai/api/endpoint/beta/admin/vibe-code-analytics#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_consumed_tokens_vibeconsumedtokensstat)
\>

##### end\_time

\*integer

End of the queried window, as a Unix timestamp in seconds.

##### session\_durations

\*[array](https://docs.mistral.ai/api/endpoint/beta/admin/vibe-code-analytics#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_session_durations_vibesessiondurationstat)
<[VibeSessionDurationStat](https://docs.mistral.ai/api/endpoint/beta/admin/vibe-code-analytics#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_session_durations_vibesessiondurationstat)
\>

##### sessions

\*[array](https://docs.mistral.ai/api/endpoint/beta/admin/vibe-code-analytics#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_sessions_vibesessionstat)
<[VibeSessionStat](https://docs.mistral.ai/api/endpoint/beta/admin/vibe-code-analytics#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_sessions_vibesessionstat)
\>

##### start\_time

\*integer

Start of the queried window, as a Unix timestamp in seconds.

##### tool\_calls

\*[array](https://docs.mistral.ai/api/endpoint/beta/admin/vibe-code-analytics#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_tool_calls_vibetoolcallsstat)
<[VibeToolCallsStat](https://docs.mistral.ai/api/endpoint/beta/admin/vibe-code-analytics#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_tool_calls_vibetoolcallsstat)
\>

##### tool\_calls\_by\_name

\*[array](https://docs.mistral.ai/api/endpoint/beta/admin/vibe-code-analytics#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_tool_calls_by_name_vibetoolcallsbynamestat)
<[VibeToolCallsByNameStat](https://docs.mistral.ai/api/endpoint/beta/admin/vibe-code-analytics#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_tool_calls_by_name_vibetoolcallsbynamestat)
\>

##### user\_prompts

\*[array](https://docs.mistral.ai/api/endpoint/beta/admin/vibe-code-analytics#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_user_prompts_vibeuserpromptsstat)
<[VibeUserPromptsStat](https://docs.mistral.ai/api/endpoint/beta/admin/vibe-code-analytics#operation-get_workspace_stats_v1_admin_analytics_vibe_code_usage_by_workspace_responses_200_application-json_user_prompts_vibeuserpromptsstat)
\>

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/analytics/vibe/code/usage/by_workspace \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/admin/analytics/vibe/code/usage/by_workspace \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "active_users": [\
        {\
          "day": "2025-12-17",\
          "nb_active_users_acp": "40",\
          "nb_active_users_cli": "96",\
          "nb_active_users_programmatic": "12",\
          "nb_active_users_total": "148"\
        }\
      ],
      "consumed_tokens": [\
        {\
          "cached_tokens": "128000",\
          "day": "2025-12-17",\
          "input_tokens": "512000",\
          "model": "codestral-latest",\
          "output_tokens": "98000"\
        }\
      ],
      "end_time": "1767225600",
      "session_durations": [\
        {\
          "day": "2025-12-17",\
          "total_duration_hours": "214.5"\
        }\
      ],
      "sessions": [\
        {\
          "day": "2025-12-17",\
          "nb_sessions": "342",\
          "nb_sessions_acp": "98",\
          "nb_sessions_cli": "210",\
          "nb_sessions_programmatic": "34"\
        }\
      ],
      "start_time": "1764547200",
      "tool_calls": [\
        {\
          "approval_always": "700",\
          "approval_ask": "120",\
          "approval_never": "70",\
          "day": "2025-12-17",\
          "status_failure": "62",\
          "status_skipped": "48",\
          "status_success": "780",\
          "total": "890"\
        }\
      ],
      "tool_calls_by_name": [\
        {\
          "count": "342",\
          "day": "2025-12-17",\
          "tool_name": "run_command"\
        }\
      ],
      "user_prompts": [\
        {\
          "day": "2025-12-17",\
          "nb_prompts_acp": "720",\
          "nb_prompts_cli": "1500",\
          "nb_prompts_programmatic": "230",\
          "nb_prompts_total": "2450"\
        }\
      ]
    }

    {
      "active_users": [\
        {\
          "day": "2025-12-17",\
          "nb_active_users_acp": "40",\
          "nb_active_users_cli": "96",\
          "nb_active_users_programmatic": "12",\
          "nb_active_users_total": "148"\
        }\
      ],
      "consumed_tokens": [\
        {\
          "cached_tokens": "128000",\
          "day": "2025-12-17",\
          "input_tokens": "512000",\
          "model": "codestral-latest",\
          "output_tokens": "98000"\
        }\
      ],
      "end_time": "1767225600",
      "session_durations": [\
        {\
          "day": "2025-12-17",\
          "total_duration_hours": "214.5"\
        }\
      ],
      "sessions": [\
        {\
          "day": "2025-12-17",\
          "nb_sessions": "342",\
          "nb_sessions_acp": "98",\
          "nb_sessions_cli": "210",\
          "nb_sessions_programmatic": "34"\
        }\
      ],
      "start_time": "1764547200",
      "tool_calls": [\
        {\
          "approval_always": "700",\
          "approval_ask": "120",\
          "approval_never": "70",\
          "day": "2025-12-17",\
          "status_failure": "62",\
          "status_skipped": "48",\
          "status_success": "780",\
          "total": "890"\
        }\
      ],
      "tool_calls_by_name": [\
        {\
          "count": "342",\
          "day": "2025-12-17",\
          "tool_name": "run_command"\
        }\
      ],
      "user_prompts": [\
        {\
          "day": "2025-12-17",\
          "nb_prompts_acp": "720",\
          "nb_prompts_cli": "1500",\
          "nb_prompts_programmatic": "230",\
          "nb_prompts_total": "2450"\
        }\
      ]
    }

_Usage by organization_

**GET** /v1/admin/analytics/vibe/code/usage/by\_organization

---

Get Vibe Code usage for the Organization.

### Security

application/json

##### AdminApiKey

### Parameters

application/json

##### start\_time

\*integer

Start of the queried window, as a Unix timestamp in seconds.

##### end\_time

\*integer

End of the queried window, as a Unix timestamp in seconds.

200

Successful Response

##### end\_time

\*integer

End of the queried window, as a Unix timestamp in seconds.

##### next\_edit\_active\_users

\*[array](https://docs.mistral.ai/api/endpoint/beta/admin/vibe-code-analytics#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses_200_application-json_next_edit_active_users_vibenexteditactiveusersstat)
<[VibeNextEditActiveUsersStat](https://docs.mistral.ai/api/endpoint/beta/admin/vibe-code-analytics#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses_200_application-json_next_edit_active_users_vibenexteditactiveusersstat)
\>

##### next\_edit\_modified\_loc

\*[array](https://docs.mistral.ai/api/endpoint/beta/admin/vibe-code-analytics#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses_200_application-json_next_edit_modified_loc_vibenexteditmodifiedlocstat)
<[VibeNextEditModifiedLOCStat](https://docs.mistral.ai/api/endpoint/beta/admin/vibe-code-analytics#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses_200_application-json_next_edit_modified_loc_vibenexteditmodifiedlocstat)
\>

##### next\_edit\_suggestions

\*[array](https://docs.mistral.ai/api/endpoint/beta/admin/vibe-code-analytics#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses_200_application-json_next_edit_suggestions_vibenexteditsuggestionstat)
<[VibeNextEditSuggestionStat](https://docs.mistral.ai/api/endpoint/beta/admin/vibe-code-analytics#operation-get_organization_stats_v1_admin_analytics_vibe_code_usage_by_organization_responses_200_application-json_next_edit_suggestions_vibenexteditsuggestionstat)
\>

##### start\_time

\*integer

Start of the queried window, as a Unix timestamp in seconds.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/analytics/vibe/code/usage/by_organization \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/admin/analytics/vibe/code/usage/by_organization \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "end_time": "1767225600",
      "next_edit_active_users": [\
        {\
          "day": "2025-12-17",\
          "nb_active_users": "87"\
        }\
      ],
      "next_edit_modified_loc": [\
        {\
          "day": "2025-12-17",\
          "lines_deleted": "1800",\
          "lines_inserted": "4200",\
          "lines_total": "18000",\
          "lines_unchanged": "12000"\
        }\
      ],
      "next_edit_suggestions": [\
        {\
          "day": "2025-12-17",\
          "force_generated_false": "4500",\
          "force_generated_true": "900",\
          "outcome_aborted": "250",\
          "outcome_accepted": "3100",\
          "outcome_dismissed": "150",\
          "outcome_rejected": "1500",\
          "outcome_timeout": "400",\
          "surface_ghost_text": "3400",\
          "surface_widget": "2000",\
          "total_suggestions": "5400"\
        }\
      ],
      "start_time": "1764547200"
    }

    {
      "end_time": "1767225600",
      "next_edit_active_users": [\
        {\
          "day": "2025-12-17",\
          "nb_active_users": "87"\
        }\
      ],
      "next_edit_modified_loc": [\
        {\
          "day": "2025-12-17",\
          "lines_deleted": "1800",\
          "lines_inserted": "4200",\
          "lines_total": "18000",\
          "lines_unchanged": "12000"\
        }\
      ],
      "next_edit_suggestions": [\
        {\
          "day": "2025-12-17",\
          "force_generated_false": "4500",\
          "force_generated_true": "900",\
          "outcome_aborted": "250",\
          "outcome_accepted": "3100",\
          "outcome_dismissed": "150",\
          "outcome_rejected": "1500",\
          "outcome_timeout": "400",\
          "surface_ghost_text": "3400",\
          "surface_widget": "2000",\
          "total_suggestions": "5400"\
        }\
      ],
      "start_time": "1764547200"
    }
