# Billing

Source: /admin/billing-usage/billing

> Manage payment methods, billing information, prepaid credits, and invoices for your Organization.

Use Billing to manage how your Organization pays for Mistral services. This includes payment methods, billing information, credits, and invoices.

You need the **Admin** or **Billing** Organization role to manage billing.

### Open Billing

Open [Admin Panel › Billing › Billing](https://admin.mistral.ai/organization/billing).

### Payment methods

Use **Payment methods** to add or update the payment method for your Organization. If no payment method is configured, the Billing page shows that no payment method has been added.

### Billing information

Use **Billing information** to update the billing profile for your Organization. This information appears on future invoices.

### Credits

Prepaid credits are an amount in your billing currency that you pay in advance for Mistral usage. Credits pay for pay-as-you-go usage, and you need them to enable pay-as-you-go. While pay-as-you-go is enabled, subscription invoices are charged to your payment method, not to your credits.

The **Credits** section shows the following information:

- the current credit balance;
- pending pay-as-you-go usage;
- the credit history, including grants, purchases, remaining balance, expiration, and status.

To buy credits with your payment method, select **Add credits**. You can also redeem a gift code from this section.

To avoid interruptions, we recommend that you turn on auto recharge in the **Auto Recharge** section. When your balance falls below the threshold that you set, we charge your payment method and add the chosen amount to your balance.

#### Credits and usage consumption

Your included monthly usage is consumed first. To use the API and Vibe beyond it, your Organization needs pay-as-you-go enabled.

- When your Organization has used 80% of the credits from its last top-up, members with the **Admin** or **Billing** Organization role receive an email.
- When your prepaid credit balance reaches zero, requests beyond your included monthly usage fail with HTTP status `402` (code `2308`). To restore access, add credits in the **Credits** section of [Admin Panel › Billing › Billing](https://admin.mistral.ai/organization/billing). You don't need to take any other action. To avoid running out, turn on auto recharge.
- Enterprise Organizations keep access at zero balance and are invoiced for this usage, unless they asked for a hard stop at zero credits.

> **Note:**
>
> - Your balance can go slightly below zero because usage takes a short time to process. Your next invoice includes this overage.
> - Credits are deducted including tax, while spending limits apply before tax. As a result, your credits can run out before you reach your spending limit.
> - Spending limits still apply when you have credits.

### Spending limits

The **Monthly overage spending cap** caps the pay-as-you-go spend billed after your included monthly usage. Set it on the Subscription page. See [Monthly overage spending cap](/admin/billing-usage/subscriptions#monthly-overage-spending-cap).

To cap all spend per Organization, Workspace, user, or API key, see [Limits](/admin/billing-usage/limits).

### Current usage

To review your current usage, open [Admin Panel › API › Usage](https://admin.mistral.ai/organization/usage). For detailed usage breakdowns by day, model, capability, and Workspace, see [Usage and rate limits](/admin/billing-usage/usage-limits).

### Invoices

The **Invoices** section lists past invoices with their invoice ID, date, amount, payment status, type, and download action.

To learn how to read and download invoices, see [Invoices](/admin/billing-usage/invoices).
