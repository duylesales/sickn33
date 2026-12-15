---
Title: "How to Pause a Subscription in Stripe: Pause Collection vs a Real Pause"
Keywords: pause a subscription in stripe, stripe pause_collection, stripe paused subscription status, subscription pause retention saas, stripe customer portal pause, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: AI-Native Founder (Non-Technical)
---

# How to Pause a Subscription in Stripe: Pause Collection vs a Real Pause

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "How to Pause a Subscription in Stripe: Pause Collection vs a Real Pause",
  "description": "How to pause a subscription in Stripe for an AI-built SaaS: the difference between pausing payment collection and pausing the subscription itself, keep_as_draft, mark_uncollectible and void, billing for unused time and metered usage, resume behaviour, webhooks for access control and using pauses for retention.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-03-19",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/pause-subscription-stripe" },
  "citation": [
    { "@type": "CreativeWork", "name": "Stripe Docs: Pause subscriptions", "url": "https://docs.stripe.com/billing/subscriptions/pause" },
    { "@type": "CreativeWork", "name": "Stripe Docs: Pause payment collection", "url": "https://docs.stripe.com/billing/subscriptions/pause-payment" },
    { "@type": "CreativeWork", "name": "Stripe Docs: Cancel subscriptions", "url": "https://docs.stripe.com/billing/subscriptions/cancel" },
    { "@type": "CreativeWork", "name": "Stripe Docs: Configure the customer portal", "url": "https://docs.stripe.com/customer-management/configure-portal" },
    { "@type": "CreativeWork", "name": "Stripe Docs: Subscription webhooks", "url": "https://docs.stripe.com/billing/subscriptions/webhooks" }
  ]
}
</script>

If you want to pause a subscription in Stripe, you first need to decide what "pause" means for your business. Does the customer keep using your product while you stop charging them for a while? Or do they stop using it, and stop paying, until they come back? Stripe offers two different features for these situations, and AI-generated SaaS code built with Lovable, Bolt or Cursor frequently uses the wrong one, or invents its own "paused" flag in the database that Stripe knows nothing about. The result is customers who are charged while paused, or who keep full access for free indefinitely.

This guide explains both Stripe features, when to use each, how billing and access should behave and how to offer pauses as a retention tool.

## Key Takeaways

- **Pause payment collection** keeps the subscription active and the customer's access intact, but stops collecting payment, for example as a grace period.
- **Pause subscription** sets the status to `paused`, stops invoice generation and is meant for suspending service delivery, such as a customer on holiday.
- **Pause collection has three invoice behaviours**: keep as draft, mark uncollectible or void.
- **A real pause can credit unused time and bill outstanding metered usage**, controlled by the `bill_for` options.
- **Use webhooks to remove and restore access**: `customer.subscription.paused` and `customer.subscription.resumed`.
- **A pause option can reduce cancellations** when customers only need a temporary break.

## Two Different Features

Stripe's documentation draws the line clearly.

**Pause payment collection** is for situations where a customer needs more time to pay or cannot pay for one or more billing periods, sometimes called a grace period. The subscription remains active, invoices continue to generate, but Stripe does not collect payment, and the customer keeps access to the service.

**Pause subscriptions** temporarily suspends service delivery and invoice generation without cancelling, which Stripe describes as useful for customers who are on vacation, will not use the service for an extended period or need a temporary hold. The subscription status changes to `paused`.

| Aspect | Pause payment collection | Pause subscription |
| --- | --- | --- |
| Subscription status | Unchanged, usually active | `paused` |
| Invoices | Still created, handled per chosen behaviour | Invoice generation stops |
| Customer access | Continues | Should be removed via webhooks |
| Typical use | Grace period, payment difficulties, goodwill | Holidays, seasonal businesses, temporary breaks |
| Customer can trigger | Usually through your support team | Can be enabled in the customer portal |
| API | `pause_collection` on the subscription | Pause and resume endpoints |

If you want to stop renewal permanently, neither is right; Stripe points to cancellation instead.

## Pause Payment Collection in Detail

When you pause payment collection, you choose how invoices created during the pause are handled:

- **Keep invoices as drafts (`keep_as_draft`)**: invoices are created in draft with automatic advancement switched off. You can finalise and collect them later, which means the customer still owes the money.
- **Mark invoices uncollectible (`mark_uncollectible`)**: no payment is collected for these periods. Stripe still applies any existing customer balance first; if the balance covers the invoice, it is marked paid.
- **Void invoices (`void`)**: invoices are voided and no record of charges is created for these periods.

You can pause indefinitely or until a specific date, after which collection resumes automatically. During the pause, Stripe does not send upcoming invoice emails or webhooks for these invoices. Two details are easy to miss:

- **Invoices created before the pause continue to be retried** unless you void them. A customer in payment trouble may still be charged for last month.
- **Custom invoice logic can conflict.** If your code finalises invoices itself, Stripe warns that you may need to adjust it so it does not override the pause.

After resuming with `keep_as_draft`, you must turn on automatic collection for each draft invoice, or use Stripe's Workflows template for resuming collection on draft invoices, if you want to charge for those periods.

## Pausing the Subscription in Detail

A real pause works differently. According to Stripe's documentation:

- The subscription must use flexible billing mode, and the pause takes effect immediately. To pause on a future date, you use a subscription schedule.
- The status changes to `paused`, and `current_period_end` moves to the moment of the pause.
- Stripe stops generating invoices until you resume. Existing invoices continue to advance.
- Stripe sends `customer.subscription.paused`, `customer.subscription.updated` and `entitlements.active_entitlement_summary.updated` webhooks so you can remove access.
- If the subscription uses a coupon, the coupon's duration continues to run during the pause.

You can also let customers pause their own subscriptions in the customer portal.

### Billing for the current period

The `bill_for` options control what happens with the part of the period already paid or used:

- **Unused licensed time**: by default, Stripe credits unused time from the pause until the end of the period. You can credit from the start of the item's period or not at all.
- **Outstanding metered usage**: by default, Stripe bills metered usage up to the moment of the pause. You can choose not to bill it.

The `invoicing_behavior` setting decides whether these credits and charges are invoiced immediately or added as pending items to the next invoice. Stripe's example: a $30 monthly subscription paused on day 15 creates a credit of $15 for the 15 unused days as a pending invoice item.

You can preview the resulting invoice before pausing, which is wise when metered usage is involved.

## Resuming a Paused Subscription

Resuming requires the subscription to use automatic charging. If resuming creates no invoice, the subscription becomes active immediately. If it creates an invoice, Stripe finalises it and the subscription becomes active only once the invoice is paid or marked uncollectible.

Stripe's `payment_behavior` parameter matters here. With `resume_on_payment_success`, which Stripe recommends, the resume attempt charges the default payment method; if payment fails, the subscription stays paused and normal retries apply. With the default `resume_on_payment_attempt`, payment is not collected by the resume request itself, and a failed payment moves the subscription to past due rather than back to paused.

Stripe also warns that a resume request can return success while the subscription remains paused pending payment, and if that pending update expires, the invoice is voided and the subscription stays paused. Always check the returned status rather than assuming success. When the subscription becomes active, Stripe sends `customer.subscription.resumed`, `customer.subscription.updated` and an entitlements update so you can restore access.

## Access Control: Let Stripe Drive It

The most common bug in AI-built SaaS apps is a separate `is_paused` column toggled by a button in the app, with no connection to Stripe. Customers pause in the app and keep getting charged, or pause in the customer portal and keep access.

A robust approach:

1. Store the Stripe subscription status in your database, updated only from verified webhooks.
2. Derive access from that status: `active` and `trialing` grant access, `paused` restricts it, `past_due` triggers a warning or grace period depending on your policy.
3. If you use Stripe Entitlements, use the entitlement summary events to switch features on and off.
4. Keep the customer's data intact during a pause, so they can return to exactly where they left off.

## Pauses as a Retention Tool

Many cancellations are temporary: a seasonal business, a project on hold, a holiday, a tight month. Offering a pause in the cancellation flow gives these customers an alternative to leaving.

Practical tips:

- **Offer a pause before cancellation** in your app or the customer portal, with clear options such as one, two or three months.
- **Set a resume date** where possible, so pauses do not silently become permanent.
- **Email a reminder** a few days before the pause ends.
- **Measure outcomes**: how many paused customers resume, and how many later cancel anyway.
- **Use pause payment collection for goodwill**, such as a customer in temporary financial difficulty who should keep access.

## Which Option Should You Use?

- A customer says "we will not use the product for two months": pause the subscription.
- A customer says "we need more time to pay this invoice": pause payment collection with `keep_as_draft`.
- You want to give a loyal customer a free month: pause collection with `void`, or use a coupon instead, which is usually clearer.
- A customer wants to leave: cancel, ideally at the end of the paid period.

## Communicating Pauses to Customers

A pause that surprises the customer creates support tickets. Make every pause visible:

- **Confirm the pause by email**, stating when it started, what changes, whether any credit or charge was created and when it ends.
- **Show the pause in the app**, for example with a banner on the billing page and a clear "resume now" button.
- **Explain what happens to data.** Customers worry that pausing deletes their work; say plainly that everything is kept.
- **Remind before resumption**, including the amount that will be charged and the date.
- **Keep the wording consistent** between your app, emails and the customer portal, so "paused", "on hold" and "suspended" do not appear to mean different things.

For B2B customers, check whether pauses affect invoices their finance teams expect. A credit for unused time, for example, should appear clearly on the next invoice, not as an unexplained adjustment.

## Pauses, Reporting and Revenue Metrics

Pauses affect the numbers you report to yourself and to investors. Decide how to count them before they become common:

- **Monthly recurring revenue**: a paused subscription brings in no revenue, so most founders exclude it from MRR while paused and report paused MRR separately.
- **Churn**: a pause is not a cancellation, but a pause that never resumes is churn in disguise. Track how many pauses end in cancellation.
- **Active customers**: count paused customers separately, so growth figures are not inflated.

Stripe's subscription status makes this straightforward if your reporting reads from synced Stripe data rather than an in-app flag.

## Testing Pauses Before Offering Them

Use Stripe's test mode and test clocks to simulate time passing:

- Pause a subscription mid-period and check the credit and any metered usage charge.
- Let a scheduled resume date pass and confirm access returns.
- Resume with a failing test card and confirm the status and access behaviour you expect.
- Pause collection with each invoice behaviour and inspect the invoices.
- Confirm your app reacts correctly to every webhook involved.

## Common Mistakes When You Pause a Subscription in Stripe

- Tracking pauses only in your own database, unsynchronised with Stripe.
- Using pause collection when the customer should lose access, or the reverse.
- Forgetting that invoices created before a collection pause are still retried.
- Assuming a resume succeeded without checking the status.
- Ignoring metered usage when pausing mid-period.
- Offering no resume date, so pauses never end.

## How LaunchStudio Helps

LaunchStudio implements pauses correctly in your Stripe integration: choosing the right feature for each case, enabling pauses in the customer portal or your own cancellation flow, driving access from verified webhooks, handling credits and metered usage, testing with Stripe test clocks and adding reminder emails. Your AI-built SaaS keeps customers who need a break without giving away free access.

LaunchStudio is powered by Manifera, a software development company with more than 11 years of experience, including subscription and billing platforms. Our engineers work from Manifera's development centre on Pho Quang Street in Ho Chi Minh City, with client meetings at Herengracht 420 in Amsterdam. Learn more about [Manifera's custom software development](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call with LaunchStudio](https://launchstudio.eu/en/).

## Example Scenario

### An AI-Native Founder in Action: Paused in the App, Charged by Stripe

*Illustrative scenario: a composite of issues LaunchStudio commonly finds in projects like this, not a specific client.*

A founder in 's-Hertogenbosch runs a booking tool for seasonal campsites, built with Lovable and Stripe. Many customers want to pause from November to March. The AI-generated "pause" button sets `is_paused = true` in Supabase and hides the dashboard. Stripe continues charging, and a wave of angry emails arrives in December. Meanwhile, some customers found the pause option in Stripe's customer portal, which the app ignores, so they kept full access while paying nothing.

The fix removes the custom flag, switches subscriptions to flexible billing mode, uses Stripe's pause subscription feature with a resume date chosen by the customer, enables the same option in the customer portal, drives access from `paused` and `resumed` webhooks, credits unused time and sends reminder emails a week before resumption. Customers charged during their "pause" receive refunds.

**Result:** pauses behave the same in the app and in Stripe, and seasonal customers return in spring instead of cancelling.

**Cost & Timeline:** within the Launch Ready range (from €800 to €3,500, fixed price), typically one to two weeks.

## Frequently Asked Questions

### (Scenario: a customer going on holiday) How do I pause a subscription in Stripe?

Use Stripe's pause subscription feature, through the API, the Dashboard or the customer portal. The status becomes paused, invoices stop and your app should remove access via the paused webhook.

### (Scenario: a customer with payment difficulties) What is the difference between pause collection and pausing a subscription?

Pause collection keeps the subscription active and access intact while Stripe stops collecting payment. Pausing the subscription stops invoices and service delivery.

### (Scenario: choosing invoice behaviour) What do keep_as_draft, mark_uncollectible and void do?

keep_as_draft creates draft invoices you can collect later, mark_uncollectible records them without collecting payment and void cancels them with no record of charges.

### (Scenario: improving SaaS retention) How does Manifera build subscription features for clients?

Manifera's engineers build billing flows with Stripe as the source of truth, webhook-driven access and tested edge cases. LaunchStudio applies this to AI-built SaaS products.

### (Scenario: resuming after a pause) Why is my subscription still paused after resuming?

If resuming creates an invoice, the subscription becomes active only after payment. Check the returned status; if payment fails or the pending update expires, the subscription can stay paused.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "How do I pause a subscription in Stripe?",
      "acceptedAnswer": { "@type": "Answer", "text": "Use the pause subscription feature; remove access via the paused webhook." }
    },
    {
      "@type": "Question",
      "name": "What is the difference between pause collection and pausing a subscription?",
      "acceptedAnswer": { "@type": "Answer", "text": "Pause collection keeps access but stops payment; pausing stops invoices and service." }
    },
    {
      "@type": "Question",
      "name": "What do keep_as_draft, mark_uncollectible and void do?",
      "acceptedAnswer": { "@type": "Answer", "text": "Draft for later collection, record without collecting, or cancel with no charge record." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera build subscription features for clients?",
      "acceptedAnswer": { "@type": "Answer", "text": "With Stripe as source of truth, webhook-driven access and tested edge cases." }
    },
    {
      "@type": "Question",
      "name": "Why is my subscription still paused after resuming?",
      "acceptedAnswer": { "@type": "Answer", "text": "The resume invoice must be paid first; check the returned status." }
    }
  ]
}
</script>
