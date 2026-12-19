# Beta Billing

Source: /api/endpoint/beta/billing

> (beta) Billing API.

## Beta Billing Endpoints

(beta) Billing API.

### <b>GET</b> /v1/billing/subscription \{#operation-billing_api_public_get_subscription\}

_Get Subscription_

Return the organization's plan and whether pay-as-you-go is enabled.

cURL

```curl
curl https://api.mistral.ai/v1/billing/subscription \
 -X GET \
 -H 'DashboardContextAuth: YOUR_DASHBOARDCONTEXTAUTH_HERE' \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-billing_api_public_get_subscription_security\}

###### DashboardContextAuth \{#operation-billing_api_public_get_subscription_security_dashboardcontextauth\}

#### Responses Examples \{#operation-billing_api_public_get_subscription_responses-examples\}

200

```json
{
  "enterprise": "false",
  "payg_enabled": "false",
  "plan_name": "INDIVIDUAL",
  "vibe_payg_enabled": "false"
}
```

#### Responses \{#operation-billing_api_public_get_subscription_responses\}

200

OK

###### enterprise \{#operation-billing_api_public_get_subscription_responses_200_application-json_enterprise\}

Whether the organization is on the Enterprise tier (org_tier == ENTERPRISE).

_Example:_

```
false
```

###### payg_enabled \{#operation-billing_api_public_get_subscription_responses_200_application-json_payg_enabled\}

Whether pay-as-you-go is active (an API subscription is active).

_Example:_

```
false
```

###### plan_name \{#operation-billing_api_public_get_subscription_responses_200_application-json_plan_name\}

Unified plan name. One of: FREE, INDIVIDUAL, EDU, TEAM. Reflects the active Mistral licence (chat subscription) or FREE when no subscription exists.

_Examples:_

```
INDIVIDUAL
```

```
FREE
```

###### vibe_payg_enabled \{#operation-billing_api_public_get_subscription_responses_200_application-json_vibe_payg_enabled\}

Whether pay-as-you-go is enabled for Vibe Code specifically.

_Example:_

```
false
```

### <b>GET</b> /v1/billing/budget \{#operation-billing_api_public_get_budget\}

_Get Budget_

Return the API and Vibe budgets for the current billing period.

With the `see_org_inference_usage` permission, the organization's budgets. Without it, the user's own on a plan
with seats, once each seat's month applies: each budget is the month of the seat they hold, as on a plan without
seats. A user with no seat, or none to show yet, gets a 403.

cURL

```curl
curl https://api.mistral.ai/v1/billing/budget \
 -X GET \
 -H 'DashboardContextAuth: YOUR_DASHBOARDCONTEXTAUTH_HERE' \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-billing_api_public_get_budget_security\}

###### DashboardContextAuth \{#operation-billing_api_public_get_budget_security_dashboardcontextauth\}

#### Responses Examples \{#operation-billing_api_public_get_budget_responses-examples\}

200

```json
{
  "api_budget": {
    "initial_budget": "300",
    "reset_at": "2026-08-01T00:00:00Z",
    "usage_percentage": "42.5"
  },
  "vibe_budget": {
    "initial_budget": "300",
    "reset_at": "2026-08-01T00:00:00Z",
    "usage_percentage": "42.5"
  }
}
```

#### Responses \{#operation-billing_api_public_get_budget_responses\}

200

OK

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### api_budget \{#operation-billing_api_public_get_budget_responses_200_application-json_api_budget\}

##### BudgetDetail \{#operation-billing_api_public_get_budget_responses_200_application-json_api_budget_budgetdetail\}

###### currency \{#operation-billing_api_public_get_budget_responses_200_application-json_api_budget_budgetdetail_currency\}

ISO 4217 currency code of the budget (e.g. EUR, USD). The applicable budget is lazily materialized for the requested period, so this is only null when no budget could be derived.

_Example:_

```
EUR
```

###### initial_budget \{#operation-billing_api_public_get_budget_responses_200_application-json_api_budget_budgetdetail_initial_budget\}

Initial budget allocated for the billing period, expressed in the budget currency.

_Example:_

```
300
```

###### payg_enabled \{#operation-billing_api_public_get_budget_responses_200_application-json_api_budget_budgetdetail_payg_enabled\}

Whether pay-as-you-go overage is enabled for this budget type. Only meaningful for the Vibe budget.

_Example:_

```
false
```

_Default Value:_ `false`

###### reset_at \{#operation-billing_api_public_get_budget_responses_200_application-json_api_budget_budgetdetail_reset_at\}

Timestamp at which the requested billing period resets (start of the next period).

_Example:_

```
2026-08-01T00:00:00Z
```

###### usage_percentage \{#operation-billing_api_public_get_budget_responses_200_application-json_api_budget_budgetdetail_usage_percentage\}

Percentage of the budget consumed for the requested billing period (0-100).

_Example:_

```
42.5
```

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### windows \{#operation-billing_api_public_get_budget_responses_200_application-json_api_budget_budgetdetail_windows\}

The budget's windows: its billing period (`month`), then, on the Vibe budget for a user whose plan applies them, their own windows inside it (`week`, `5h`).

##### BudgetWindow \{#operation-billing_api_public_get_budget_responses_200_application-json_api_budget_budgetdetail_windows_budgetwindow\}

###### amount \{#operation-billing_api_public_get_budget_responses_200_application-json_api_budget_budgetdetail_windows_budgetwindow_amount\}

What the budget pays at most in the window, in the budget currency.

_Example:_

```
300
```

###### counts_for \{#operation-billing_api_public_get_budget_responses_200_application-json_api_budget_budgetdetail_windows_budgetwindow_counts_for\}

Whose usage the window counts: `customer` (the organization), `seat` (one seat, on a plan with seats: the seat the user asking holds, or the seat listed) or `user` (the user asking, alone).

_Example:_

```
user
```

###### name \{#operation-billing_api_public_get_budget_responses_200_application-json_api_budget_budgetdetail_windows_budgetwindow_name\}

The window: `month` for the budget's billing period (a member's seat month included, there), `seat_month` for a seat's own month in the list of the organization's seats, or a window inside the month, such as `week` or `5h`. A name this list doesn't show today may come later.

_Example:_

```
week
```

###### resets_at \{#operation-billing_api_public_get_budget_responses_200_application-json_api_budget_budgetdetail_windows_budgetwindow_resets_at\}

When the window resets. Null for a user's window that starts with their next request.

_Example:_

```
2026-12-14T09:00:00Z
```

###### usage_percentage \{#operation-billing_api_public_get_budget_responses_200_application-json_api_budget_budgetdetail_windows_budgetwindow_usage_percentage\}

Percentage of the window's amount used (0-100).

_Example:_

```
40
```

###### used \{#operation-billing_api_public_get_budget_responses_200_application-json_api_budget_budgetdetail_windows_budgetwindow_used\}

What the budget has paid in the window, in the budget currency.

_Example:_

```
120
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### vibe_budget \{#operation-billing_api_public_get_budget_responses_200_application-json_vibe_budget\}

##### BudgetDetail \{#operation-billing_api_public_get_budget_responses_200_application-json_vibe_budget_budgetdetail\}

###### currency \{#operation-billing_api_public_get_budget_responses_200_application-json_vibe_budget_budgetdetail_currency\}

ISO 4217 currency code of the budget (e.g. EUR, USD). The applicable budget is lazily materialized for the requested period, so this is only null when no budget could be derived.

_Example:_

```
EUR
```

###### initial_budget \{#operation-billing_api_public_get_budget_responses_200_application-json_vibe_budget_budgetdetail_initial_budget\}

Initial budget allocated for the billing period, expressed in the budget currency.

_Example:_

```
300
```

###### payg_enabled \{#operation-billing_api_public_get_budget_responses_200_application-json_vibe_budget_budgetdetail_payg_enabled\}

Whether pay-as-you-go overage is enabled for this budget type. Only meaningful for the Vibe budget.

_Example:_

```
false
```

_Default Value:_ `false`

###### reset_at \{#operation-billing_api_public_get_budget_responses_200_application-json_vibe_budget_budgetdetail_reset_at\}

Timestamp at which the requested billing period resets (start of the next period).

_Example:_

```
2026-08-01T00:00:00Z
```

###### usage_percentage \{#operation-billing_api_public_get_budget_responses_200_application-json_vibe_budget_budgetdetail_usage_percentage\}

Percentage of the budget consumed for the requested billing period (0-100).

_Example:_

```
42.5
```

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### windows \{#operation-billing_api_public_get_budget_responses_200_application-json_vibe_budget_budgetdetail_windows\}

The budget's windows: its billing period (`month`), then, on the Vibe budget for a user whose plan applies them, their own windows inside it (`week`, `5h`).

##### BudgetWindow \{#operation-billing_api_public_get_budget_responses_200_application-json_vibe_budget_budgetdetail_windows_budgetwindow\}

###### amount \{#operation-billing_api_public_get_budget_responses_200_application-json_vibe_budget_budgetdetail_windows_budgetwindow_amount\}

What the budget pays at most in the window, in the budget currency.

_Example:_

```
300
```

###### counts_for \{#operation-billing_api_public_get_budget_responses_200_application-json_vibe_budget_budgetdetail_windows_budgetwindow_counts_for\}

Whose usage the window counts: `customer` (the organization), `seat` (one seat, on a plan with seats: the seat the user asking holds, or the seat listed) or `user` (the user asking, alone).

_Example:_

```
user
```

###### name \{#operation-billing_api_public_get_budget_responses_200_application-json_vibe_budget_budgetdetail_windows_budgetwindow_name\}

The window: `month` for the budget's billing period (a member's seat month included, there), `seat_month` for a seat's own month in the list of the organization's seats, or a window inside the month, such as `week` or `5h`. A name this list doesn't show today may come later.

_Example:_

```
week
```

###### resets_at \{#operation-billing_api_public_get_budget_responses_200_application-json_vibe_budget_budgetdetail_windows_budgetwindow_resets_at\}

When the window resets. Null for a user's window that starts with their next request.

_Example:_

```
2026-12-14T09:00:00Z
```

###### usage_percentage \{#operation-billing_api_public_get_budget_responses_200_application-json_vibe_budget_budgetdetail_windows_budgetwindow_usage_percentage\}

Percentage of the window's amount used (0-100).

_Example:_

```
40
```

###### used \{#operation-billing_api_public_get_budget_responses_200_application-json_vibe_budget_budgetdetail_windows_budgetwindow_used\}

What the budget has paid in the window, in the budget currency.

_Example:_

```
120
```

### <b>GET</b> /v1/billing/spending-limits/me \{#operation-billing_api_public_get_my_spending_limits\}

_Get My Spending Limits_

Return the spending limits that apply to the caller, with what was spent toward each.

With an API key: the key's limits and its owner's. Not the organization's, workspaces' or user groups' shared
limits, though `blocked` says when one of them refuses requests.

cURL

```curl
curl https://api.mistral.ai/v1/billing/spending-limits/me \
 -X GET \
 -H 'DashboardContextAuth: YOUR_DASHBOARDCONTEXTAUTH_HERE' \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-billing_api_public_get_my_spending_limits_security\}

###### DashboardContextAuth \{#operation-billing_api_public_get_my_spending_limits_security_dashboardcontextauth\}

#### Responses Examples \{#operation-billing_api_public_get_my_spending_limits_responses-examples\}

200

```json
{
  "api_keys": [
    {
      "api_key_id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
      "limits": [
        {
          "amount": "100",
          "anchor": "calendar",
          "currency": "EUR",
          "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
          "locked": "false",
          "period": "minute",
          "period_count": "1",
          "product": "all",
          "products": [
            "reprehenderit ut dolore"
          ],
          "reached": "false",
          "resets_at": null,
          "source": "override",
          "used": "42.17",
          "user_group_id": null
        }
      ]
    }
  ],
  "blocked": {
    "api": null,
    "vibe": null
  },
  "user": null
}
```

#### Responses \{#operation-billing_api_public_get_my_spending_limits_responses\}

200

OK

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### api_keys \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_api_keys\}

The limits of the caller's API keys, or of the key the request is made with: only the keys that have one.

##### MyApiKeySpendingLimits \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_api_keys_myapikeyspendinglimits\}

###### api_key_id \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_api_keys_myapikeyspendinglimits_api_key_id\}

The API key.

_Example:_

```
3fa85f64-5717-4562-b3fc-2c963f66afa6
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### limits \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_api_keys_myapikeyspendinglimits_limits\}

The limits that hold the user.

##### MySpendingLimit \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_api_keys_myapikeyspendinglimits_limits_myspendinglimit\}

###### amount \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_api_keys_myapikeyspendinglimits_limits_myspendinglimit_amount\}

The limit, a whole amount in `currency`.

_Example:_

```
100
```

###### anchor \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_api_keys_myapikeyspendinglimits_limits_myspendinglimit_anchor\}

Where a limit's windows are counted from.

###### currency \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_api_keys_myapikeyspendinglimits_limits_myspendinglimit_currency\}

###### id \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_api_keys_myapikeyspendinglimits_limits_myspendinglimit_id\}

The limit's ID.

_Example:_

```
3fa85f64-5717-4562-b3fc-2c963f66afa6
```

###### locked \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_api_keys_myapikeyspendinglimits_limits_myspendinglimit_locked\}

Whether Mistral set the limit: the organization's admins can't change or delete it.

_Example:_

```
false
```

###### period \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_api_keys_myapikeyspendinglimits_limits_myspendinglimit_period\}

The unit of a limit's window, in UTC: the window is period_count of them (six hours are hour×6, a quarter
month×3).

###### period_count \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_api_keys_myapikeyspendinglimits_limits_myspendinglimit_period_count\}

How many periods a window lasts.

_Example:_

```
1
```

###### product \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_api_keys_myapikeyspendinglimits_limits_myspendinglimit_product\}

###### products \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_api_keys_myapikeyspendinglimits_limits_myspendinglimit_products\}

The products `used` counts: fewer than `product` covers when a more specific limit holds the rest, such as the caller's own monthly limit on `api` beside a group's limit on `all`.

###### reached \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_api_keys_myapikeyspendinglimits_limits_myspendinglimit_reached\}

Whether `used` has reached `amount`.

_Example:_

```
false
```

###### resets_at \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_api_keys_myapikeyspendinglimits_limits_myspendinglimit_resets_at\}

When the current window ends. `null` for a fixed amount, which never resets, and for a window from first use that hasn't started.

_Example:_

```
2026-12-01T00:00:00Z
```

###### source \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_api_keys_myapikeyspendinglimits_limits_myspendinglimit_source\}

Where a limit that holds a user or an API key on their own comes from (see `resolve_holding`).

###### used \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_api_keys_myapikeyspendinglimits_limits_myspendinglimit_used\}

Spent in the current window, in `currency`.

_Example:_

```
42.17
```

###### user_group_id \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_api_keys_myapikeyspendinglimits_limits_myspendinglimit_user_group_id\}

For a group's allowance for each member: the user group.

_Example:_

```
null
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### blocked \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_blocked\}

##### SpendingBlocksByProduct \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_blocked_spendingblocksbyproduct\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### api \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_blocked_spendingblocksbyproduct_api\}

Why API requests are refused now. `null` when they aren't.

##### SpendingBlock \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_blocked_spendingblocksbyproduct_api_spendingblock\}

Why API requests are refused now. `null` when they aren't.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### limit \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_blocked_spendingblocksbyproduct_api_spendingblock_limit\}

The spending limit behind a `spend_limit_*` reason. `null` for the other reasons.

##### SpendingBlockLimit \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_blocked_spendingblocksbyproduct_api_spendingblock_limit_spendingblocklimit\}

The spending limit behind a `spend_limit_*` reason. `null` for the other reasons.

###### amount \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_blocked_spendingblocksbyproduct_api_spendingblock_limit_spendingblocklimit_amount\}

The limit, in `currency`.

_Example:_

```
100
```

###### currency \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_blocked_spendingblocksbyproduct_api_spendingblock_limit_spendingblocklimit_currency\}

The limit's currency.

_Example:_

```
EUR
```

###### locked \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_blocked_spendingblocksbyproduct_api_spendingblock_limit_spendingblocklimit_locked\}

Whether Mistral set the limit: the organization's admins can't raise it.

_Example:_

```
false
```

###### period \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_blocked_spendingblocksbyproduct_api_spendingblock_limit_spendingblocklimit_period\}

The unit of the limit's window.

_Example:_

```
month
```

###### product \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_blocked_spendingblocksbyproduct_api_spendingblock_limit_spendingblocklimit_product\}

The usage the limit counts.

_Example:_

```
all
```

###### resets_at \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_blocked_spendingblocksbyproduct_api_spendingblock_limit_spendingblocklimit_resets_at\}

When the limit's window ends. `null` for a limit that never resets.

_Example:_

```
2026-12-01T00:00:00Z
```

###### message \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_blocked_spendingblocksbyproduct_api_spendingblock_message\}

The message a refused request carries.

_Example:_

```
User spending limit of 40 EUR reached.
```

###### reason \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_blocked_spendingblocksbyproduct_api_spendingblock_reason\}

Why requests are refused, for example `spend_limit_user`, `spend_limit_api_key`, `spend_limit_workspace`, `spend_limit_org` or `api_budget_exhausted`. More reasons may be added.

_Example:_

```
spend_limit_user
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### vibe \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_blocked_spendingblocksbyproduct_vibe\}

Why API requests are refused now. `null` when they aren't.

##### SpendingBlock \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_blocked_spendingblocksbyproduct_vibe_spendingblock\}

Why API requests are refused now. `null` when they aren't.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### limit \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_blocked_spendingblocksbyproduct_vibe_spendingblock_limit\}

The spending limit behind a `spend_limit_*` reason. `null` for the other reasons.

##### SpendingBlockLimit \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_blocked_spendingblocksbyproduct_vibe_spendingblock_limit_spendingblocklimit\}

The spending limit behind a `spend_limit_*` reason. `null` for the other reasons.

###### amount \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_blocked_spendingblocksbyproduct_vibe_spendingblock_limit_spendingblocklimit_amount\}

The limit, in `currency`.

_Example:_

```
100
```

###### currency \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_blocked_spendingblocksbyproduct_vibe_spendingblock_limit_spendingblocklimit_currency\}

The limit's currency.

_Example:_

```
EUR
```

###### locked \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_blocked_spendingblocksbyproduct_vibe_spendingblock_limit_spendingblocklimit_locked\}

Whether Mistral set the limit: the organization's admins can't raise it.

_Example:_

```
false
```

###### period \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_blocked_spendingblocksbyproduct_vibe_spendingblock_limit_spendingblocklimit_period\}

The unit of the limit's window.

_Example:_

```
month
```

###### product \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_blocked_spendingblocksbyproduct_vibe_spendingblock_limit_spendingblocklimit_product\}

The usage the limit counts.

_Example:_

```
all
```

###### resets_at \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_blocked_spendingblocksbyproduct_vibe_spendingblock_limit_spendingblocklimit_resets_at\}

When the limit's window ends. `null` for a limit that never resets.

_Example:_

```
2026-12-01T00:00:00Z
```

###### message \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_blocked_spendingblocksbyproduct_vibe_spendingblock_message\}

The message a refused request carries.

_Example:_

```
User spending limit of 40 EUR reached.
```

###### reason \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_blocked_spendingblocksbyproduct_vibe_spendingblock_reason\}

Why requests are refused, for example `spend_limit_user`, `spend_limit_api_key`, `spend_limit_workspace`, `spend_limit_org` or `api_budget_exhausted`. More reasons may be added.

_Example:_

```
spend_limit_user
```

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### user \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_user\}

The user's limits: the caller's, or the API key's owner's. `null` for a service account's key.

##### MyUserSpendingLimits \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_user_myuserspendinglimits\}

The user's limits: the caller's, or the API key's owner's. `null` for a service account's key.

###### exempt \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_user_myuserspendinglimits_exempt\}

Whether an exemption, the user's own or a group's, frees them from the default every user gets, with no limit of their own instead.

_Example:_

```
false
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### limits \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_user_myuserspendinglimits_limits\}

The limits that hold the user.

##### MySpendingLimit \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_user_myuserspendinglimits_limits_myspendinglimit\}

###### amount \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_user_myuserspendinglimits_limits_myspendinglimit_amount\}

The limit, a whole amount in `currency`.

_Example:_

```
100
```

###### anchor \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_user_myuserspendinglimits_limits_myspendinglimit_anchor\}

Where a limit's windows are counted from.

###### currency \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_user_myuserspendinglimits_limits_myspendinglimit_currency\}

###### id \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_user_myuserspendinglimits_limits_myspendinglimit_id\}

The limit's ID.

_Example:_

```
3fa85f64-5717-4562-b3fc-2c963f66afa6
```

###### locked \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_user_myuserspendinglimits_limits_myspendinglimit_locked\}

Whether Mistral set the limit: the organization's admins can't change or delete it.

_Example:_

```
false
```

###### period \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_user_myuserspendinglimits_limits_myspendinglimit_period\}

The unit of a limit's window, in UTC: the window is period_count of them (six hours are hour×6, a quarter
month×3).

###### period_count \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_user_myuserspendinglimits_limits_myspendinglimit_period_count\}

How many periods a window lasts.

_Example:_

```
1
```

###### product \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_user_myuserspendinglimits_limits_myspendinglimit_product\}

###### products \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_user_myuserspendinglimits_limits_myspendinglimit_products\}

The products `used` counts: fewer than `product` covers when a more specific limit holds the rest, such as the caller's own monthly limit on `api` beside a group's limit on `all`.

###### reached \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_user_myuserspendinglimits_limits_myspendinglimit_reached\}

Whether `used` has reached `amount`.

_Example:_

```
false
```

###### resets_at \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_user_myuserspendinglimits_limits_myspendinglimit_resets_at\}

When the current window ends. `null` for a fixed amount, which never resets, and for a window from first use that hasn't started.

_Example:_

```
2026-12-01T00:00:00Z
```

###### source \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_user_myuserspendinglimits_limits_myspendinglimit_source\}

Where a limit that holds a user or an API key on their own comes from (see `resolve_holding`).

###### used \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_user_myuserspendinglimits_limits_myspendinglimit_used\}

Spent in the current window, in `currency`.

_Example:_

```
42.17
```

###### user_group_id \{#operation-billing_api_public_get_my_spending_limits_responses_200_application-json_user_myuserspendinglimits_limits_myspendinglimit_user_group_id\}

For a group's allowance for each member: the user group.

_Example:_

```
null
```
