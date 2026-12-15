---
title: "HubSpot CRM Integration: Syncing Your Own Software With HubSpot Without Data Chaos"
keywords: "hubspot crm integration, hubspot api integration, hubspot custom objects, hubspot erp integration, hubspot koppeling"
buyer_stage: "Consideration"
target_persona: "Revenue Operations Lead / CTO of a B2B Company Using HubSpot"
---

# HubSpot CRM Integration: Syncing Your Own Software With HubSpot Without Data Chaos

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "HubSpot CRM Integration: Syncing Your Own Software With HubSpot Without Data Chaos",
  "description": "A practical guide to a HubSpot CRM integration with your own platform, ERP or customer portal: when native integrations fall short, the HubSpot data model with objects, properties and associations, custom objects, app types and authentication after the sunset of legacy private apps, rate limits per 10 seconds and per day, webhooks with v3 signature validation, data ownership and deduplication, GDPR, architecture, testing and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-04-02",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/hubspot-crm-integration"},
  "about": [{"@type": "Thing", "name": "HubSpot"}, {"@type": "Thing", "name": "CRM integration"}, {"@type": "Thing", "name": "Revenue operations"}],
  "citation": [
    {"@type": "CreativeWork", "name": "HubSpot docs: Understanding the CRM APIs", "url": "https://developers.hubspot.com/docs/guides/crm/understanding-the-crm"},
    {"@type": "CreativeWork", "name": "HubSpot docs: API usage guidelines and limits", "url": "https://developers.hubspot.com/docs/api/usage-details"},
    {"@type": "CreativeWork", "name": "HubSpot docs: Legacy private apps", "url": "https://developers.hubspot.com/docs/guides/apps/private-apps/overview"},
    {"@type": "CreativeWork", "name": "HubSpot docs: Authentication overview", "url": "https://developers.hubspot.com/docs/guides/apps/authentication/intro-to-auth"},
    {"@type": "CreativeWork", "name": "HubSpot docs: Validating requests", "url": "https://developers.hubspot.com/docs/guides/apps/authentication/validating-requests"},
    {"@type": "CreativeWork", "name": "HubSpot docs: Webhooks API", "url": "https://developers.hubspot.com/docs/api/webhooks"},
    {"@type": "CreativeWork", "name": "HubSpot developer changelog", "url": "https://developers.hubspot.com/changelog"},
    {"@type": "CreativeWork", "name": "GDPR Article 5: Principles relating to processing of personal data", "url": "https://gdpr-info.eu/art-5-gdpr/"}
  ]
}
</script>

A Dutch SaaS company selling planning software to healthcare organisations runs sales and marketing in HubSpot. The product itself has its own database with customer accounts, users, subscriptions and usage. Sales reps cannot see in HubSpot which customers actively use the product, customer success tracks renewals in a spreadsheet and marketing sends upgrade campaigns to customers who already upgraded. Finance invoices from the ERP, which knows nothing about deals. The revenue operations lead wants a HubSpot CRM integration that brings product and billing data into HubSpot and sends closed deals to the platform and ERP automatically.

HubSpot offers hundreds of ready-made integrations, but your own platform, portal or industry-specific ERP rarely has one. A custom integration connects them through HubSpot's APIs. Done well, it gives sales, marketing and customer success a complete picture of each customer. Done badly, it creates duplicates, overwritten data and workflows firing on wrong information. This guide explains how to design a HubSpot integration that teams can trust.

## Key Takeaways

- **Start with the data model**: decide which objects, properties and associations HubSpot needs, and which system owns each piece of data.
- **HubSpot's CRM is built on objects** such as contacts, companies and deals, connected through associations, with custom objects for data that does not fit.
- **Legacy private apps can no longer be created**; new integrations are built on HubSpot's current developer platform.
- **Rate limits apply per 10 seconds and per day**, with stricter limits for some APIs such as CRM search and associations.
- **Use webhooks for changes in HubSpot** and validate their v3 signatures with a timestamp check.
- **Deduplication and data ownership rules** prevent the most common integration failures.
- **Product and customer data is personal data** when it relates to individuals; send only what teams need.

## When a Custom Integration Makes Sense

The HubSpot marketplace covers many common tools. A custom integration is usually needed when:

- Your own SaaS platform or customer portal holds data sales and success teams need: accounts, users, plans, usage and health signals.
- An industry-specific ERP or billing system has no native HubSpot connector.
- Closed deals should trigger provisioning in your platform or orders in your ERP.
- You need custom objects such as subscriptions, locations, contracts or licences.
- Native connectors exist but cannot implement your rules for matching, ownership or timing.

## Understanding HubSpot's Data Model

HubSpot's documentation describes the CRM as a system for managing customer relationships and data, built on objects. Each object type has an identifier; for example contacts, companies and deals are standard objects, and custom objects have their own type IDs. Every object has a schema that defines its name, its properties and its relationships with other objects, called associations. The schemas API can be used to create custom objects with their display properties, searchable properties and required properties.

For integration design, this means three questions per piece of data:

| Question | Example |
|---|---|
| Which object does it belong to? | Plan and MRR belong to a subscription custom object, not the contact |
| Which properties are needed? | Plan name, start date, renewal date, seats, usage score |
| Which associations connect it? | Subscription associated with company and with the primary contact |

Model data as it is used by people in HubSpot. Sales reps need a few meaningful fields, such as "active users last 30 days", not a raw copy of your product database.

## Custom Objects or Properties?

Use properties on standard objects when data has a one-to-one relationship with the record, such as a company's customer ID in your platform. Use custom objects when there are several records per company or contact, such as subscriptions, locations, projects or devices, or when the data has its own lifecycle. Custom objects make reporting and automation more precise, but they add complexity; do not create them for data nobody will use.

## Identifiers and Matching

The most important design decision is how records in your systems are matched to records in HubSpot:

- **Store external IDs in HubSpot**: a unique property holding your platform's customer or account ID.
- **Store HubSpot record IDs in your systems** after the first sync, for fast and unambiguous updates.
- **Define matching rules for new records**: email address for contacts, a customer number or domain for companies, with clear rules for edge cases such as shared email domains.
- **Handle merges**: when users merge duplicate records in HubSpot, your integration must cope with record IDs that change.

Without stable identifiers, integrations create duplicates that sales teams then clean up by hand.

## Data Ownership: Who Wins?

For each property, define a single owning system:

| Data | Owning system | Direction |
|---|---|---|
| Company name, address, VAT number | ERP | ERP to HubSpot |
| Plan, seats, MRR, renewal date | Billing system or platform | Platform to HubSpot |
| Product usage and health score | Platform | Platform to HubSpot |
| Deal stage, close date, deal amount | HubSpot | HubSpot to platform and ERP |
| Marketing consent | HubSpot or consent platform | Out to systems that send email |
| Lifecycle stage | HubSpot, with rules fed by platform data | Mostly within HubSpot |

Two-way sync of the same property is a frequent source of loops and overwritten data. When it is unavoidable, use timestamps and clear conflict rules.

## Authentication and App Types

HubSpot integrations authenticate through apps. HubSpot's documentation states that, as of October 26, 2026, legacy private apps can no longer be created, and it documents apps on the current developer platform with private or marketplace distribution. Existing legacy private apps continue to work under their own rules, but new integrations should be built on the current platform. HubSpot also notes practical details for existing private apps: tokens lose access to scopes when the account loses the related functionality, and removing the user who created a private app can cause some calls to fail with permission errors. Assign ownership of integration apps to a stable administrative account and document it.

Request only the scopes your integration needs. An app that can read and write everything in the CRM is a security risk if its token leaks.

## Rate Limits

HubSpot's API usage guidelines describe limits per 10 seconds and per day. For privately distributed apps, the burst limit applies per app and the daily limit is shared across all apps in the HubSpot account. The documented limits vary by subscription tier, from 100 requests per 10 seconds per app and 250,000 per day per account for Free and Starter, to 190 per 10 seconds and up to 1,000,000 per day for higher tiers, with an API limit increase add-on available. Apps distributed through the marketplace using OAuth are limited per installing account. Some APIs, including the CRM search API and the associations API, have their own stricter limits.

Design implications:

- Use batch endpoints for creating and updating records instead of single calls.
- Avoid using the search API in tight loops; store HubSpot IDs locally instead.
- Queue updates and spread them over time, especially for nightly full syncs.
- Remember that all integrations in one account share the daily budget.
- Handle 429 responses with back-off, and treat high volumes of 5xx errors similarly.

## Webhooks and Change Detection

To react to changes in HubSpot, such as a deal moving to closed won, use webhook subscriptions rather than polling. HubSpot's webhook documentation covers subscriptions per object and property change; newer APIs add a webhooks journal and management APIs. When HubSpot calls your endpoint, validate the request. HubSpot's documentation describes the X-HubSpot-Signature-v3 header as an HMAC SHA-256 hash built with your app's client secret and request details, together with a request timestamp header, and instructs you to reject requests with a timestamp older than five minutes.

A reliable webhook receiver validates the signature and timestamp, stores the event, responds quickly and processes it asynchronously and idempotently. Because a property change can trigger several events, design processing so that repeated events produce the same result.

## Typical Integration Flows

**Platform to HubSpot**

- New customer account created in the platform: create or update the company and admin contact, create the subscription custom object and associate them.
- Daily usage summary: update usage properties and health score on the company or subscription.
- Plan change or cancellation: update the subscription and trigger customer success workflows in HubSpot.

**HubSpot to platform and ERP**

- Deal closed won: create the customer in the ERP, provision the account or upgrade the plan in the platform, and write back IDs.
- Renewal deal created: inform the billing system of expected changes.

**Consent and communication**

- Marketing consent changes: make sure every system that sends marketing email respects the current status.

## Data Quality and Deduplication

HubSpot data quality decays without active management. Include in the integration:

- Normalisation of company names, countries and phone numbers before sending data.
- Rules for personal email domains, which should not create companies.
- Reports on records without external IDs, so gaps are visible.
- A process for merges and for records deleted in one system but not the other.

## GDPR and Data Minimisation

Integrations often copy more personal data than necessary. Under the GDPR principle of data minimisation, send only what teams need for a defined purpose. Usage data about individual users can be sensitive; aggregate it at company level where possible. Document the integration in your records of processing, align retention between systems, and make sure deletion requests are applied in HubSpot and in connected systems.

## Sign-Ups, Trials and Portal Activity

Many B2B SaaS companies want HubSpot to know about trial sign-ups and important product moments, not only paying customers. Typical events worth sending:

- **Trial started**: create or update the contact and company, set the lifecycle stage and assign an owner according to territory rules.
- **Activation milestones**: for example the first project created or the first team member invited, stored as dates or simple flags rather than raw events.
- **Trial ending soon** without activation: a signal for sales follow-up.
- **Feature interest**: a request for an enterprise feature or a pricing page visit inside the app, if your consent setup allows it.

Keep this list short. Every event you send should drive a specific action by sales, success or marketing; if nobody acts on it, it adds noise and consumes rate limit budget.

## Governance After Go-Live

HubSpot accounts change constantly: new properties, new workflows, new pipelines and new team members with admin rights. Without governance, someone eventually renames a property the integration depends on, or builds a workflow that overwrites synchronised data. Practical safeguards:

- Mark integration-owned properties clearly, for example with a group named after the integration and a description stating "managed by integration, do not edit".
- Restrict who can change properties, pipelines and integration apps.
- Keep the mapping configuration and data ownership table in a shared document.
- Review sync errors and data quality reports monthly with the RevOps owner.
- Plan time for HubSpot API changes and deprecations, which HubSpot announces in its developer changelog.

## Architecture

A robust HubSpot integration is a small system of its own:

- **An integration service** with adapters for HubSpot, the platform and the ERP.
- **A mapping configuration** for objects, properties and associations, version-controlled.
- **Queues** for outbound updates with batching and rate limit handling.
- **A webhook receiver** with signature validation.
- **An ID mapping store** linking HubSpot IDs with platform and ERP IDs.
- **Monitoring and an exception list** for records that could not be synced.

Off-the-shelf integration platforms can host this logic, but complex matching and ownership rules are often easier to test and maintain in code. Whatever you choose, keep the integration's configuration and code under version control, with separate settings for test and production accounts, so changes can be reviewed and rolled back like any other software change.

## Testing and Rollout

- Use a HubSpot sandbox or test account with realistic data, including duplicates and edge cases.
- Test initial loads separately from incremental syncs; initial loads often hit rate limits and data quality issues.
- Run the integration read-only first, comparing what it would change with actual data.
- Roll out per object: companies first, then contacts, then custom objects and deals.
- Train sales and success teams on what the new fields mean and which system owns them.

## Making the Data Useful

An integration delivers value only when teams use the data. Build HubSpot views and reports with the new properties, such as companies with declining usage, upcoming renewals with low health scores or trial accounts with high activity. Use workflows carefully: test them with integration data before enabling them, because a wrong value synchronised to thousands of records can trigger thousands of emails or tasks.

Measure the effect as well. Before go-live, record a baseline: time spent by sales and success on manual lookups, the number of duplicate records, renewal forecast accuracy and the share of campaigns sent to the wrong segment. Compare these figures three and six months later. Concrete improvements make it easier to justify the next phase, such as adding support tickets or billing events to the integration.

## A Worked Example: Product Usage in the CRM

Return to the planning software company. The team builds an integration service that creates and updates companies, admin contacts and a subscription custom object from the platform, with platform customer IDs stored in HubSpot and HubSpot IDs stored in the platform. A nightly job sends aggregated usage per customer, batched to respect rate limits. When a deal is closed won, a validated webhook triggers provisioning in the platform and customer creation in the ERP. Data ownership is documented per property, and a dashboard lists records that failed to sync. Sales reps now see active users and renewal dates in HubSpot, customer success works from HubSpot views instead of spreadsheets and marketing stops sending upgrade campaigns to customers who already upgraded.

## Common Mistakes

- Syncing everything instead of what teams actually use.
- No stable external IDs, leading to duplicates.
- Two-way sync of the same property without conflict rules.
- Using the search API for every update and hitting its stricter limits.
- Building new integrations on deprecated app types.
- Requesting broad scopes for convenience.
- Accepting webhook calls without signature and timestamp validation.
- Enabling workflows on synchronised data without testing.
- Copying individual usage data when company-level aggregates would suffice.

## How Manifera Builds CRM Integrations

Manifera builds integrations between HubSpot and SaaS platforms, customer portals, ERPs and billing systems. We design data models with custom objects and associations, ID mapping and deduplication, ownership rules, rate limit aware batching, validated webhook receivers and monitoring, so sales, marketing and customer success can trust their CRM. Our engineers in Ho Chi Minh City build and maintain these integrations, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: RevOps lead) Should product data go into HubSpot at all?

Yes, in aggregated, meaningful form such as plan, seats, usage and health. Raw event data belongs in your product analytics, not the CRM.

### (Scenario: Developer) Can we still create a private app for our integration?

Legacy private apps can no longer be created; build new integrations on HubSpot's current developer platform.

### (Scenario: CTO) How do we avoid HubSpot rate limits?

Use batch endpoints, store HubSpot IDs instead of searching, queue updates and handle 429 responses with back-off.

### (Scenario: Sales director) Why do we have so many duplicate companies?

Usually because the integration matches on names instead of stable IDs. Store external IDs and define matching rules.

### (Scenario: Data protection officer) Is syncing product usage to HubSpot allowed?

It can be, for a clear purpose and with data minimisation. Aggregate at company level where possible and document the processing.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: RevOps lead) Should product data go into HubSpot at all?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, aggregated and meaningful; raw events belong in analytics."}},
    {"@type": "Question", "name": "(Scenario: Developer) Can we still create a private app for our integration?", "acceptedAnswer": {"@type": "Answer", "text": "Legacy private apps can no longer be created; use the current platform."}},
    {"@type": "Question", "name": "(Scenario: CTO) How do we avoid HubSpot rate limits?", "acceptedAnswer": {"@type": "Answer", "text": "Batch, store IDs, queue updates and back off on 429."}},
    {"@type": "Question", "name": "(Scenario: Sales director) Why do we have so many duplicate companies?", "acceptedAnswer": {"@type": "Answer", "text": "Matching on names instead of stable external IDs."}},
    {"@type": "Question", "name": "(Scenario: Data protection officer) Is syncing product usage to HubSpot allowed?", "acceptedAnswer": {"@type": "Answer", "text": "With a clear purpose and minimisation, preferably aggregated."}}
  ]
}
</script>
