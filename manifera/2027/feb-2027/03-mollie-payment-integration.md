---
title: "Mollie Payment Integration: iDEAL, Recurring Billing and Reconciliation for Dutch Platforms"
keywords: "mollie payment integration, mollie api integration, ideal payment integration, mollie recurring payments, payment reconciliation software"
buyer_stage: "Consideration"
target_persona: "CTO / Product Owner"
---

# Mollie Payment Integration: iDEAL, Recurring Billing and Reconciliation for Dutch Platforms

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Mollie Payment Integration: iDEAL, Recurring Billing and Reconciliation for Dutch Platforms",
  "description": "A technical and business guide to Mollie payment integration for custom platforms: payment methods including iDEAL and the move towards Wero, the Payments API and status lifecycle, webhooks, recurring payments with mandates, refunds and chargebacks, marketplaces with Mollie Connect, settlements and reconciliation, security, testing and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-02",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/mollie-payment-integration"},
  "about": [{"@type": "Organization", "name": "Mollie"}, {"@type": "Thing", "name": "iDEAL"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Mollie API documentation", "url": "https://docs.mollie.com/"},
    {"@type": "CreativeWork", "name": "Mollie: Payments API", "url": "https://docs.mollie.com/reference/payments-api"},
    {"@type": "CreativeWork", "name": "Mollie: Webhooks", "url": "https://docs.mollie.com/reference/webhooks"},
    {"@type": "CreativeWork", "name": "Mollie: iDEAL", "url": "https://docs.mollie.com/docs/ideal"},
    {"@type": "CreativeWork", "name": "iDEAL", "url": "https://www.ideal.nl/en/"},
    {"@type": "CreativeWork", "name": "Wero", "url": "https://www.wero-wallet.eu/"}
  ]
}
</script>

What does a failed payment cost a Dutch subscription platform? Not only the missed revenue of that month. It costs a support ticket, a manual check in the payment dashboard, a customer who may cancel out of frustration and, when the platform grants access before payment is confirmed, sometimes weeks of free service nobody notices. Payments look simple from the outside: a button, a redirect to the bank, a green check mark. Underneath sits a state machine with asynchronous updates, partial refunds, expired mandates and settlements that must match your bookkeeping to the cent.

Mollie is one of the most popular payment service providers for Dutch and Belgian businesses, largely because it makes local methods such as iDEAL and Bancontact easy to offer alongside cards and wallets. Integrating it into a webshop plugin takes minutes. Integrating it properly into custom software, a SaaS platform or a marketplace takes careful engineering. This guide covers the design decisions that make the difference.

## Key Takeaways

- **Treat payments as a state machine**, not a single event. Statuses change asynchronously, and your system must follow them.
- **Webhooks are signals, the API is the truth.** Mollie's webhook tells you something changed; you fetch the payment to learn what.
- **Recurring billing relies on mandates** created by a first payment, and mandates can become invalid.
- **Refunds, chargebacks and settlements** must flow into your own data and bookkeeping, not stay in the Mollie dashboard.
- **Marketplaces and platforms** need Mollie Connect and a clear model for who is the merchant of record.
- **Watch the iDEAL roadmap**, as the European Payments Initiative plans the transition of iDEAL towards Wero.

## Why Payment Integration Is More Than a Checkout Button

In a custom platform, payments touch many processes:

- **Order and access logic**: when does a customer get the product, the ticket or the account upgrade?
- **Invoicing**: which invoice belongs to which payment, and what if a payment is refunded partially?
- **Customer communication**: confirmation, failure and reminder messages.
- **Accounting**: revenue, fees, refunds and payouts in the general ledger.
- **Support**: staff need to see payment history without logging into the payment provider.
- **Fraud and risk**: chargebacks, suspicious patterns and blocked customers.

The integration must connect all of these consistently. A plugin hides this complexity behind its own conventions. A custom integration must make it explicit.

## Payment Methods for the Dutch and European Market

Mollie supports a wide range of payment methods, which can be enabled per profile in the dashboard. For Dutch platforms the most relevant are:

| Method | Typical use | Notes |
| --- | --- | --- |
| iDEAL | Most Dutch online payments, one-off and first payments for mandates | Bank redirect, immediate confirmation in most cases |
| Cards | International customers, subscriptions | 3-D Secure authentication, chargeback risk |
| Bancontact | Belgian customers | Common for Belgian B2C |
| SEPA Direct Debit | Recurring payments after mandate | Delayed confirmation, reversals possible |
| Bank transfer | Larger B2B amounts | Slow, manual matching by reference |
| Wallets (Apple Pay, PayPal) | Mobile and international convenience | Method-specific flows |
| Pay later methods | Higher-value B2C purchases | Additional order data often required |

iDEAL has been the dominant online payment method in the Netherlands for many years. The iDEAL scheme is now owned by the European Payments Initiative, which is building Wero as a pan-European payment solution and has announced a gradual transition of iDEAL towards Wero. For merchants using Mollie, much of this transition should be handled by the payment provider, but your checkout labels, logos, customer communication and testing plans should follow the official announcements on the iDEAL and Wero websites.

## The Payments API and the Status Lifecycle

Mollie's Payments API is the core of most integrations. Your backend creates a payment with an amount, currency, description, redirect URL and webhook URL, and receives a checkout URL to send the customer to. After the customer completes or abandons the payment, Mollie updates the payment status.

A payment moves through statuses such as open, pending, authorized, paid, canceled, expired and failed, with details depending on the method. Your system needs a clear mapping from these statuses to your own order or subscription states:

| Mollie status | Meaning for your platform |
| --- | --- |
| open | Customer has not completed payment yet; do not deliver |
| pending | Payment started, final result unknown; do not deliver yet |
| authorized | Funds reserved (certain methods); capture or ship according to method rules |
| paid | Payment successful; deliver product or service |
| canceled | Customer or merchant canceled; release reserved stock |
| expired | Customer did not complete in time; release stock, possibly remind |
| failed | Payment failed; inform customer, offer retry |

Never base delivery on the redirect alone. A customer can return to your success page without a completed payment, or close the browser after paying and never return. Only the status retrieved from the API is reliable.

### Store the Payment Object Locally

Keep a local payments table with the Mollie payment ID, your own order or invoice reference, amount, method, status, timestamps and metadata. Update it whenever you fetch the payment. This allows support staff to see payment history in your own back office and makes reconciliation possible.

### Use Metadata and References

Mollie lets you attach metadata to a payment. Store your internal order ID or invoice number there. When a webhook arrives or a settlement report is processed, the reference allows you to link the payment to your own records unambiguously.

## Webhooks: Signals, Not Truth

Mollie's webhook documentation describes a simple, robust mechanism: when the status of a payment changes, Mollie calls your webhook URL with the ID of the object. Your application then retrieves the object from the API to learn its current status. This design has an important security benefit: an attacker who calls your webhook with a fake ID gains nothing, because your system always fetches the real status from Mollie using your API key.

Implementation guidelines:

- **Respond quickly** with a success status, and process the update asynchronously if your logic is heavy.
- **Be idempotent.** The same webhook can arrive more than once. Processing a paid status twice must not deliver the product twice or send two confirmation emails.
- **Handle out-of-order updates.** Compare the fetched status with your stored state and apply only valid transitions.
- **Log every webhook** with the payment ID and the resulting status change.
- **Poll as a fallback.** A scheduled job that checks payments still in open or pending status after a certain time catches missed webhooks.

## Recurring Payments and Subscriptions

SaaS platforms, memberships and service contracts need recurring billing. Mollie supports this through customers and mandates:

1. **Create a customer** object in Mollie for each of your customers.
2. **Take a first payment**, for example a small iDEAL payment or the first subscription fee, with the sequence type set to first. This creates a mandate, an authorisation to charge the customer again.
3. **Create recurring payments** against that mandate, either through Mollie's Subscriptions API or by triggering payments from your own billing engine.

Choosing between Mollie subscriptions and your own billing logic is an important decision:

| Approach | Pros | Cons |
| --- | --- | --- |
| Mollie Subscriptions API | Fast to implement, Mollie schedules charges | Less flexible for usage-based pricing, proration, complex plans |
| Own billing engine with recurring payments | Full control over plans, proration, credits, invoices | More development and testing effort |

For simple fixed monthly plans, Mollie subscriptions work well. For usage-based pricing, seat changes mid-period, annual contracts with monthly payment or combined invoices, an own billing engine that creates recurring payments is usually more maintainable.

### Handling Failed Recurring Payments

Recurring payments fail for many reasons: insufficient funds, expired cards, revoked mandates or direct debit reversals that arrive days later. Design a dunning process:

- **Notify the customer** with a clear message and a link to update the payment method through a new first payment.
- **Retry** according to a defined schedule.
- **Restrict access** after a grace period, in line with your terms.
- **Track mandate validity** and request a new mandate when cards expire.

SEPA Direct Debit deserves special attention because a payment that appears paid can be reversed later. Your system must be able to reopen the related invoice and inform finance.

## Refunds and Chargebacks

Refunds can be full or partial and are created through the API. Your system should create refunds from your own back office, so the refund is linked to the original order and the credit note in your bookkeeping. Typical rules:

- **Partial refunds** for returned items, with the refund amount calculated by your order logic.
- **Refund limits**, so staff cannot refund more than was paid.
- **Credit notes** generated automatically in your invoicing or accounting system.

Chargebacks are initiated by the customer's bank or card issuer. They arrive as status changes on the payment and must be handled: mark the order, notify finance, restrict access where appropriate and keep evidence for disputes. Many platforms only notice chargebacks in the monthly settlement. Integrating them into your system lets you respond quickly.

## Marketplaces and Platforms: Mollie Connect

If your platform processes payments on behalf of other businesses, such as a booking platform for independent studios or a marketplace for sellers, the question of who the merchant of record is becomes central. Mollie Connect allows platforms to onboard merchants, act on their behalf through OAuth and, depending on the setup, route funds to connected accounts and take a platform fee.

Design questions for platforms:

- **Who contracts with the end customer** and issues the invoice?
- **How are platform fees calculated** and collected?
- **How are refunds and chargebacks split** between platform and merchant?
- **How are merchants onboarded**, including identity verification required by the payment provider?
- **Which regulatory obligations apply** to your model? Handling funds for others can trigger licensing requirements, so involve legal advice early.

## Settlements and Reconciliation

Mollie pays out collected funds in settlements, minus fees, refunds and chargebacks. Finance needs to reconcile each settlement with the payments, refunds and invoices in your systems and with the bank statement.

A robust reconciliation process:

- **Import settlement data** through the API rather than downloading reports manually.
- **Match each settlement line** to a payment, refund, chargeback or fee in your local payments table.
- **Post to accounting**: revenue on the payment, fees as costs, the payout as a transfer to the bank account.
- **Flag differences**: payments in a settlement that your system does not know, or payments marked paid in your system that never appear in a settlement.
- **Report** daily or weekly to finance.

Integrations with accounting systems such as Exact Online or Business Central can then post settlements automatically, with a clearing account that should balance to zero after each payout.

## Security and Compliance

Using a hosted checkout from Mollie keeps card data out of your systems and greatly reduces your PCI DSS scope. Still, your integration has security responsibilities:

- **Protect API keys** in a secrets manager and separate live and test keys strictly.
- **Never trust client-side data** for amounts; calculate amounts on the server.
- **Validate redirect parameters** and never mark orders paid based on URL parameters.
- **Restrict back-office refund permissions** and log who initiated each refund.
- **Apply GDPR principles**: store only the payment data you need and define retention periods.

## Testing Payment Flows

Mollie provides a test mode in which you can simulate statuses for each payment method. Build a test suite that covers:

- **Successful payments** for each enabled method.
- **Canceled, expired and failed payments**, including stock release.
- **Duplicate and delayed webhooks.**
- **Recurring payment failures** and mandate renewal.
- **Partial and full refunds**, including credit note creation.
- **Chargebacks**, simulated where possible.
- **Settlement reconciliation** with test data.

Automate the core scenarios so every release is checked. Payment bugs are among the most expensive defects a platform can ship.

## Designing the Checkout Experience

Payment conversion depends as much on user experience as on technology. A few principles help:

- **Show the methods your customers expect**, ordered by relevance for their country. Dutch consumers look for iDEAL first, Belgian customers for Bancontact, international customers for cards and wallets. Mollie's methods endpoint can return the methods available for a given amount and locale.
- **Explain failures clearly.** "Payment failed" without guidance leads to abandoned orders. Tell the customer what happened and offer a retry or alternative method.
- **Keep the order reserved** for a reasonable time while the customer completes payment, and release stock automatically when the payment expires.
- **Send confirmation only after the paid status**, not when the customer returns to your site.
- **Make the return page resilient**: if the status is still pending when the customer returns, show a waiting state and update when the webhook arrives, instead of an error.

For B2B platforms, offer payment on invoice with clear terms for known customers, and online payment for new or small customers. The payment integration should know which customers are allowed which methods.

## Multi-Currency and International Customers

Platforms selling outside the eurozone must decide which currencies to accept and how amounts are presented. Not every payment method supports every currency, and settlement currency may differ from the payment currency. Decide upfront:

- **Which currencies you price in**, and whether prices are converted or set per market.
- **Which methods are offered per currency.**
- **How exchange differences are booked** in your accounting.
- **How VAT and invoices** are generated for customers in other countries, especially under the EU's One Stop Shop rules for distance sales.

Testing international scenarios early avoids surprises when a new market is launched.

## Monitoring Payments in Production

Once live, payment flows need their own monitoring, separate from general application health. Useful indicators include the conversion rate from created payment to paid payment per method, the number of payments stuck in open or pending status beyond their expected duration, the webhook processing delay, the number of failed recurring payments per billing run, refunds and chargebacks per week and unmatched lines in settlement reconciliation. Sudden changes are early warnings: a drop in iDEAL conversion may point to a checkout bug or a bank outage, a spike in pending payments may indicate that webhooks no longer reach your servers after an infrastructure change. Set alerts on these indicators and review them weekly with product and finance. Payment issues found within an hour cost a few support tickets. Found after a month, they cost revenue, reputation and many hours of manual correction.

## Common Mistakes

- Delivering products based on the redirect instead of the API status.
- Processing webhooks non-idempotently and sending duplicate confirmations.
- Building recurring billing without a dunning process.
- Handling refunds only in the payment dashboard, breaking the link with invoices.
- Ignoring direct debit reversals and chargebacks.
- Reconciling settlements manually in spreadsheets every month.
- Mixing test and live API keys across environments, so test orders reach real customers or live payments land in a test database.
- Giving every support agent unlimited refund rights without approval or logging.

Most of these mistakes share one cause: the payment integration was treated as a small technical task at the end of the project instead of a core business process designed together with finance, support and product.

## How Manifera Builds Payment Integrations

Manifera integrates Mollie and other payment providers into custom platforms, SaaS products and marketplaces, including recurring billing, refunds, chargeback handling and automated reconciliation with accounting systems. We design the payment state machine first, test every status transition and give finance a clear view of settlements. Our team works from Amsterdam, at Herengracht 420, and Ho Chi Minh City, and since 2014 we have delivered more than 160 projects for over 120 clients. See how we approach [web app development](https://www.manifera.com/services/web-app-develop/) for platforms that handle payments.

## Frequently Asked Questions (FAQ)

### (Scenario: Product owner launching subscriptions) Should we use Mollie subscriptions or build our own billing?

Use Mollie subscriptions for simple fixed plans. Build your own billing engine that creates recurring payments when you need usage-based pricing, proration, seat changes or combined invoices.

### (Scenario: Developer reviewing security) Are Mollie webhooks safe if they are not signed?

The classic webhook only sends an object ID, and your system fetches the actual status from the API with your key. A forged webhook therefore cannot mark a payment as paid, as long as you never trust data in the request itself.

### (Scenario: Finance manager closing the month) How do we reconcile Mollie payouts with our bookkeeping?

Import settlements through the API, match lines to payments, refunds, chargebacks and fees in your system, post them to a clearing account and investigate any difference that remains.

### (Scenario: Platform founder onboarding sellers) Can our marketplace collect payments for other merchants?

Mollie Connect supports platform models with connected merchants and platform fees. Clarify who is merchant of record, how refunds are split and which regulatory obligations apply before building.

### (Scenario: Marketing lead updating checkout) Do we need to change our checkout for Wero?

Follow the announcements from iDEAL, Wero and your payment provider, and plan updates to labels, logos and customer messaging. CEO Herre Roelevink advises keeping payment information pages accurate, because customers and AI assistants increasingly look up which methods a shop accepts before buying.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Product owner launching subscriptions) Should we use Mollie subscriptions or build our own billing?", "acceptedAnswer": {"@type": "Answer", "text": "Mollie subscriptions for simple fixed plans; an own billing engine for usage-based pricing, proration and complex plans."}},
    {"@type": "Question", "name": "(Scenario: Developer reviewing security) Are Mollie webhooks safe if they are not signed?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, because the webhook only carries an ID and your system fetches the real status from the API."}},
    {"@type": "Question", "name": "(Scenario: Finance manager closing the month) How do we reconcile Mollie payouts with our bookkeeping?", "acceptedAnswer": {"@type": "Answer", "text": "Import settlements via the API, match lines to local records, post to a clearing account and investigate differences."}},
    {"@type": "Question", "name": "(Scenario: Platform founder onboarding sellers) Can our marketplace collect payments for other merchants?", "acceptedAnswer": {"@type": "Answer", "text": "Mollie Connect supports platform models; clarify merchant of record, refunds and regulation first."}},
    {"@type": "Question", "name": "(Scenario: Marketing lead updating checkout) Do we need to change our checkout for Wero?", "acceptedAnswer": {"@type": "Answer", "text": "Follow official announcements and plan updates to labels, logos and messaging."}}
  ]
}
</script>
