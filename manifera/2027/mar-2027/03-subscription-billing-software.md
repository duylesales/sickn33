---
title: "Subscription Billing Software: Proration, Dunning, Usage Pricing and Revenue Recognition Done Right"
keywords: "subscription billing software, recurring billing system development, saas billing proration, dunning management, usage based billing"
buyer_stage: "Consideration"
target_persona: "CFO / CTO of a subscription business"
---

# Subscription Billing Software: Proration, Dunning, Usage Pricing and Revenue Recognition Done Right

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Subscription Billing Software: Proration, Dunning, Usage Pricing and Revenue Recognition Done Right",
  "description": "A practical guide to subscription billing for SaaS and subscription businesses: billing models, the subscription lifecycle, plan changes and proration, usage-based pricing and metering, invoicing and taxes, payment collection and strong customer authentication, dunning, credits and refunds, revenue recognition under IFRS 15, build versus buy, integration with accounting and CRM, testing billing logic, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-02",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/subscription-billing-software"},
  "about": [{"@type": "Thing", "name": "Subscription billing"}, {"@type": "Thing", "name": "Recurring revenue"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Stripe: Billing", "url": "https://docs.stripe.com/billing"},
    {"@type": "CreativeWork", "name": "Stripe: How subscriptions work", "url": "https://docs.stripe.com/billing/subscriptions/overview"},
    {"@type": "CreativeWork", "name": "Mollie: Subscriptions API", "url": "https://docs.mollie.com/reference/subscriptions-api"},
    {"@type": "CreativeWork", "name": "IFRS 15 Revenue from Contracts with Customers", "url": "https://www.ifrs.org/issued-standards/list-of-standards/ifrs-15-revenue-from-contracts-with-customers/"},
    {"@type": "CreativeWork", "name": "OpenMeter", "url": "https://openmeter.io/"},
    {"@type": "CreativeWork", "name": "EBA: Payment services and electronic money", "url": "https://www.eba.europa.eu/regulation-and-policy/payment-services-and-electronic-money"}
  ]
}
</script>

A SaaS company launches with a simple price: one plan, billed monthly by card. Two years later it has three tiers, annual and monthly options, per-seat pricing, an add-on for advanced reporting, a usage-based component for API calls, discounts for non-profits, a reseller channel and enterprise customers who pay by invoice with custom terms. The billing logic lives in a mix of the payment provider's dashboard, spreadsheets and code written by a developer who left. Finance spends the first week of every month correcting invoices, customer success fields complaints about double charges, and nobody can say exactly how much revenue was earned last quarter versus merely invoiced.

Billing is where product, finance and engineering meet, and it is often underestimated. Every pricing decision becomes code, every edge case becomes a support ticket and every error affects revenue and trust directly. This guide explains how to design subscription billing that supports pricing changes, handles the subscription lifecycle correctly, collects payments reliably and gives finance accurate numbers.

## Key Takeaways

- **Billing is a domain, not a feature.** Model plans, subscriptions, usage, invoices and payments explicitly.
- **The subscription lifecycle** of trials, upgrades, downgrades, pauses, cancellations and renewals drives most complexity.
- **Proration rules** must be defined by the business and implemented consistently.
- **Usage-based pricing requires reliable metering** with auditable usage records.
- **Payment collection and dunning** recover revenue that would otherwise be lost to failed payments.
- **Invoiced is not earned**: revenue recognition under standards such as IFRS 15 needs separate treatment.
- **Buy the billing engine where possible, build the glue**: integrations, entitlements and business-specific rules.

## Billing Models

| Model | Description | Example |
| --- | --- | --- |
| Flat rate | Fixed price per period | Basic plan per month |
| Tiered plans | Feature or limit tiers | Starter, Professional, Enterprise |
| Per seat | Price per user | Per active user per month |
| Usage-based | Price per unit consumed | Per API call, per transaction, per gigabyte |
| Hybrid | Base fee plus usage | Platform fee plus per-transaction fee |
| Prepaid credits | Customers buy credits consumed by usage | Credit packs for AI features |
| Contract-based | Negotiated terms, often annual invoicing | Enterprise agreements |

Most growing SaaS businesses end up with hybrid models. Design the billing system so pricing can evolve without rewriting code each time.

## The Core Data Model

- **Products and prices**: what you sell and the price points, including currency, interval and tiers.
- **Customers and accounts**: legal entity, billing address, VAT number, payment methods, billing contacts.
- **Subscriptions**: which prices a customer has, quantities, start and end dates, status, billing anchor date.
- **Usage records**: metered events or aggregated quantities per subscription item and period.
- **Invoices and invoice lines**: what is charged, for which period, with taxes and discounts.
- **Payments, refunds and credit notes.**
- **Coupons and discounts**, with validity and conditions.
- **Entitlements**: what the customer may use in the product as a result of their subscription.

Billing platforms such as Stripe Billing, documented in detail, provide many of these objects out of the box; their documentation on how subscriptions work is a useful reference even if you use another platform.

## The Subscription Lifecycle

Typical states and transitions:

- **Trial**: access without charge, converting to paid or expiring.
- **Active**: billed according to the plan.
- **Past due**: payment failed, in dunning.
- **Paused**: temporarily not billed, with or without access.
- **Cancelled**: at period end or immediately, with or without refunds.
- **Renewed**: automatically at the end of a term, possibly with price changes.

Define for each transition what happens to access, invoicing, credits and communication. Many billing bugs come from undefined transitions, such as an upgrade during a trial or a cancellation while past due.

## Plan Changes and Proration

When customers upgrade, downgrade or change quantities mid-period, proration determines what they pay:

- **Immediate proration**: credit for unused time on the old plan, charge for remaining time on the new plan, invoiced now or on the next invoice.
- **Change at period end**: the new plan starts at the next renewal, common for downgrades.
- **No proration**: simple but can feel unfair.
- **Seat changes**: added seats prorated immediately, removed seats credited or effective at renewal.

Decide these rules with finance and product, document them and apply them consistently. Show customers a preview of the financial effect before confirming a change, which reduces support questions considerably.

## Usage-Based Pricing and Metering

Usage pricing requires trustworthy measurement:

- **Define billable events** precisely: what counts as an API call, a processed document or an active user.
- **Capture usage events** at the source, with unique identifiers to prevent double counting.
- **Aggregate** usage per customer, subscription item and billing period.
- **Store raw events** for audit and dispute resolution.
- **Expose usage** to customers in dashboards and through APIs, with alerts as they approach limits.
- **Handle late events** arriving after a period closed, with clear rules.

Dedicated metering tools, such as the open-source OpenMeter, and metering features in billing platforms help with ingestion and aggregation at scale. Whatever the tooling, idempotent event handling and reconciliation between product usage and billed usage are essential.

## Invoicing, Taxes and Compliance

- **Invoice requirements** vary by country: invoice numbering, mandatory fields, VAT numbers, reverse charge mentions for B2B cross-border sales.
- **VAT rules** for digital services in the EU depend on whether the customer is a business or consumer and where they are located; consumer sales across EU countries typically follow destination-based VAT with the One Stop Shop scheme.
- **E-invoicing** obligations are expanding in Europe, so invoices may need to be delivered in structured formats.
- **Credit notes** for refunds and corrections, linked to original invoices.
- **Currency handling** and rounding rules.

Tax engines and billing platforms with tax features reduce effort, but tax decisions should be reviewed with advisers.

## Payment Collection

Options include card payments, SEPA direct debit, local methods such as iDEAL for first payments, bank transfer for invoiced customers and wallets. Considerations:

- **Strong customer authentication** under PSD2, whose implementation is overseen in the EU by the European Banking Authority and national authorities, affects card payments; recurring merchant-initiated transactions follow specific exemption rules, but initial authentication and some later payments may require customer action.
- **Mandates** for recurring payments, created through a first payment.
- **Payment method updates**, such as expiring cards.
- **Invoice payment** for enterprise customers, with payment terms and reminders.

Payment providers such as Stripe and Mollie offer subscription and recurring payment features, described in their documentation, including Mollie's Subscriptions API for recurring charges.

## Dunning: Recovering Failed Payments

Failed payments are a significant source of involuntary churn. A dunning process recovers much of it:

- **Smart retries**, scheduled at times when payments are more likely to succeed.
- **Customer notifications** by email and in-app, with a simple way to update payment details.
- **Grace periods** with continued access, followed by restricted access.
- **Escalation** to customer success for valuable accounts.
- **Card updater services** where available.
- **Clear cancellation rules** after the dunning period ends.

Measure recovery rates and adjust schedules and messages. Tone matters: a friendly reminder that a card has expired, with a one-click update link, recovers more payments and goodwill than a stern warning about suspension. Pre-dunning emails, sent before a card expires, prevent many failures from happening at all.

## Credits, Refunds and Adjustments

- **Account credits** for goodwill, service issues or prepayments, applied to future invoices.
- **Refunds** to the original payment method, with credit notes.
- **Manual adjustments** with approval and audit trails.

Restrict who can issue refunds and credits, and log every action with reason codes. Reviewing reason codes monthly often reveals product or billing issues worth fixing at the source.

## Revenue Recognition

Invoicing and revenue are different. Under IFRS 15, the international standard on revenue from contracts with customers, revenue is recognised when performance obligations are satisfied. For a subscription, that typically means spreading revenue over the service period: an annual subscription invoiced upfront is recognised monthly over twelve months. Complications include bundles, setup fees, usage components, discounts across periods and contract modifications.

Billing systems should provide the data finance needs: invoice lines with service periods, contract terms and changes. Revenue recognition itself may happen in the accounting system or in dedicated revenue tools. Involve finance early, because retrofitting revenue data is painful.

## Entitlements: Connecting Billing to the Product

The product must know what each customer has paid for:

- **Feature access** per plan and add-on.
- **Limits**, such as seats, projects or usage quotas.
- **Grace behaviour** during dunning.
- **Immediate effect** of upgrades and controlled effect of downgrades.

Keep entitlements in a dedicated service or module that reads subscription state from billing and serves the product quickly. Avoid scattering plan names throughout the codebase; check capabilities, not plan labels, so pricing can change without code changes.

## Build or Buy?

| Option | Fits when |
| --- | --- |
| Payment provider billing features | Simple to moderate plans, standard proration and dunning |
| Dedicated billing platform | Complex pricing, multiple currencies, usage pricing, revenue reporting needs |
| Custom billing engine | Unusual pricing models, deep integration requirements, high volumes where platform fees are significant |
| Hybrid | Billing platform for invoices and payments, custom metering, entitlements and integrations |

Building a billing engine from scratch is rarely justified for its own sake: proration, taxes, invoicing and dunning are hard to get right. Most companies benefit from buying the core and building the parts specific to their product.

## Integration With Accounting, CRM and Product

- **Accounting**: invoices, payments, credit notes, settlements and revenue data posted to the general ledger, for example Exact Online or Business Central.
- **CRM**: subscription status, plan, renewal dates and revenue per account for sales and customer success.
- **Product**: entitlements, usage metering and in-app billing pages.
- **Data warehouse**: subscription metrics such as recurring revenue, churn and expansion.

Design these integrations with clear ownership and reconciliation, as billing data feeds both revenue reporting and customer experience.

## Testing Billing Logic

Billing errors are expensive, so testing deserves investment:

- **Scenario tests** for lifecycle transitions: trial conversion, mid-period upgrade, downgrade at renewal, seat changes, cancellation, reactivation.
- **Proration calculations** verified against expected amounts.
- **Usage aggregation** with late and duplicate events.
- **Tax scenarios** per country and customer type.
- **Dunning flows** with simulated payment failures.
- **Time travel**: billing platforms often provide test clocks that simulate the passage of time, letting you test renewals and dunning without waiting weeks.
- **Reconciliation tests** between billing, payments and accounting.

## Migrating Existing Subscriptions

Moving from a home-grown or provider-dashboard setup to a proper billing system is a delicate migration, because every mistake is visible on a customer's invoice. Inventory all active subscriptions with their prices, quantities, discounts, billing anchors and payment methods. Map legacy prices to the new catalogue, keeping grandfathered prices where promised. Migrate payment methods and mandates according to the payment provider's procedures, so customers do not need to re-enter card details. Run a parallel calculation for one or two billing cycles, comparing invoices generated by the old and new systems, and investigate every difference before switching. Inform customers only if something visible changes, such as invoice layout or billing date.

## Self-Service Billing Portal

Customers expect to manage billing themselves: view and download invoices, update payment methods and billing details, change plans and seats, see usage and upcoming charges and cancel when they want to. A self-service portal reduces support load significantly and builds trust through transparency. Many billing platforms provide hosted portals that can be embedded; custom portals give more control over experience and branding. Whichever you choose, make cancellation as easy as sign-up, which consumer protection rules in several EU countries increasingly require, and use the cancellation flow to collect feedback rather than to obstruct.

## B2B Specifics: Contracts, Purchase Orders and Resellers

B2B subscriptions bring additional requirements: annual contracts with monthly or quarterly invoicing, purchase order numbers on invoices, custom payment terms, multiple billing entities under one customer group, consolidated invoicing for several subscriptions and reseller or partner channels where the partner is billed and resells to the end customer. Model these explicitly rather than handling them as manual exceptions, because enterprise accounts often represent a large share of revenue. Contract terms such as price caps on renewal or committed minimum spend should be stored in structured form, so renewals and usage invoices respect them automatically.

## Metrics

- **Monthly and annual recurring revenue.**
- **Churn**, voluntary and involuntary.
- **Expansion and contraction revenue.**
- **Net revenue retention.**
- **Payment failure and recovery rates.**
- **Days sales outstanding** for invoiced customers.
- **Billing-related support tickets.**

## A Worked Example: Untangling Hybrid Pricing

Return to the SaaS company from the introduction. The project starts by documenting every price, plan, add-on, discount and contract variant in use, and agreeing with finance and product on lifecycle and proration rules. The company moves its catalogue and subscriptions into a billing platform, migrating existing subscriptions with their current billing dates so customers see no change. API usage is metered in a dedicated pipeline: each billable call emits an event with a unique identifier, aggregated hourly and reported to the billing platform, with raw events retained for disputes. An entitlements service reads subscription state and serves the product, which now checks capabilities such as "advanced reporting" rather than plan names. Dunning uses smart retries, emails and in-app banners, with a fourteen-day grace period before restricting access. Invoices with service periods flow to the accounting system, and finance recognises revenue from that data. Billing-related support tickets fall sharply, month-end corrections disappear and the product team can test a new pricing tier in weeks instead of months.

## Common Mistakes

- Hard-coding plan names and prices throughout the product.
- Undefined behaviour for lifecycle edge cases.
- Inconsistent proration between upgrades, downgrades and seat changes.
- Usage metering without idempotency or audit trail.
- Ignoring dunning, losing revenue to failed payments.
- Treating invoiced amounts as revenue.
- Building a full billing engine when a platform would suffice.
- No time-based testing of renewals and dunning.
- Migrating subscriptions without a parallel run, surprising customers with wrong invoices.
- Making cancellation harder than sign-up.
- Handling enterprise contract terms as manual exceptions outside the system.

Good billing is invisible to customers and reassuring to finance. It charges the right amount at the right time, recovers failed payments politely and produces numbers everyone trusts. Getting there requires treating billing as a core domain with clear rules, solid tooling and continuous testing.

## Pricing Experiments Without Breaking Billing

Product and marketing teams want to experiment with prices: new tiers, different annual discounts, introductory offers. Experiments are healthy, but they must not create untraceable variations in billing. Create new prices as new catalogue entries rather than editing existing ones, so historical invoices remain explainable. Record which customers received which offer and when it expires. Decide in advance what happens to experimental customers when the experiment ends: keep their price, migrate them or offer a choice. Tie experiments to the entitlement model, so features unlock correctly for each variant. This discipline lets the business learn quickly about willingness to pay while keeping billing and revenue reporting clean.

## How Manifera Builds Billing Systems

Manifera designs and integrates subscription billing for SaaS and subscription businesses: billing platform selection and configuration, usage metering pipelines, entitlement services, dunning flows, payment provider integration with Mollie and Stripe, and integration with accounting systems and CRM, all with scenario-based testing. Our engineers in Ho Chi Minh City build and maintain the integrations, and our Amsterdam office at Herengracht 420 works with your finance and product teams. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [web app development services](https://www.manifera.com/services/web-app-develop/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO of a growing SaaS) Should we build our own billing system?

Usually not entirely. Use a billing platform for invoicing, proration, taxes and dunning, and build product-specific parts such as metering, entitlements and integrations.

### (Scenario: CFO) Why do invoiced amounts differ from recognised revenue?

Because revenue is recognised as service is delivered. An annual subscription invoiced upfront is typically recognised over twelve months under standards such as IFRS 15.

### (Scenario: Product manager) How do we introduce usage-based pricing?

Define billable events precisely, meter them reliably with unique identifiers, show usage to customers, test aggregation and late events, and pilot with a segment before rolling out.

### (Scenario: Customer success manager) How can we reduce involuntary churn?

Implement dunning with smart retries, clear notifications, easy payment updates and grace periods, and track recovery rates.

### (Scenario: Marketing manager changing pricing) How should we communicate price changes?

Give clear advance notice, explain the value and show the effect for each customer. CEO Herre Roelevink advises keeping public pricing pages accurate and structured, because prospects and AI assistants compare offers based on what they find there.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO of a growing SaaS) Should we build our own billing system?", "acceptedAnswer": {"@type": "Answer", "text": "Usually not entirely; buy the core and build metering, entitlements and integrations."}},
    {"@type": "Question", "name": "(Scenario: CFO) Why do invoiced amounts differ from recognised revenue?", "acceptedAnswer": {"@type": "Answer", "text": "Revenue is recognised as service is delivered, for example over the subscription period."}},
    {"@type": "Question", "name": "(Scenario: Product manager) How do we introduce usage-based pricing?", "acceptedAnswer": {"@type": "Answer", "text": "Define events, meter reliably, show usage, test aggregation and pilot first."}},
    {"@type": "Question", "name": "(Scenario: Customer success manager) How can we reduce involuntary churn?", "acceptedAnswer": {"@type": "Answer", "text": "Dunning with smart retries, notifications, easy updates and grace periods."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager changing pricing) How should we communicate price changes?", "acceptedAnswer": {"@type": "Answer", "text": "Give advance notice, explain value and show the effect per customer."}}
  ]
}
</script>
