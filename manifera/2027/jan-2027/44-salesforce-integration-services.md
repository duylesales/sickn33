---
title: "Salesforce Integration Services: Connecting Custom Apps Without Breaking Your CRM"
keywords: "salesforce integration services, salesforce api integration, salesforce erp integration, salesforce change data capture, salesforce integration partner"
buyer_stage: "Consideration"
target_persona: "Head of Sales Operations / CTO"
---

# Salesforce Integration Services: Connecting Custom Apps Without Breaking Your CRM

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Salesforce Integration Services: Connecting Custom Apps Without Breaking Your CRM",
  "description": "A guide to Salesforce integration for companies connecting custom applications, ERP systems, portals and data platforms to Salesforce: integration patterns, choosing between REST, Bulk, SOAP and event APIs, Change Data Capture and Platform Events, authentication with connected apps and OAuth flows, API limits, data ownership and master data, error handling and idempotency, middleware choices, security and GDPR, testing with sandboxes, monitoring and a delivery approach.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-01-22",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/salesforce-integration-services"},
  "citation": [
    {"@type": "CreativeWork", "name": "Salesforce Developers: REST API Developer Guide", "url": "https://developer.salesforce.com/docs/atlas.en-us.api_rest.meta/api_rest/intro_rest.htm"},
    {"@type": "CreativeWork", "name": "Salesforce Developers: Bulk API 2.0 and Bulk API Developer Guide", "url": "https://developer.salesforce.com/docs/atlas.en-us.api_asynch.meta/api_asynch/asynch_api_intro.htm"},
    {"@type": "CreativeWork", "name": "Salesforce Developers: Change Data Capture Developer Guide", "url": "https://developer.salesforce.com/docs/atlas.en-us.change_data_capture.meta/change_data_capture/cdc_intro.htm"},
    {"@type": "CreativeWork", "name": "Salesforce Developers: API Request Limits and Allocations", "url": "https://developer.salesforce.com/docs/atlas.en-us.salesforce_app_limits_cheatsheet.meta/salesforce_app_limits_cheatsheet/salesforce_app_limits_platform_api.htm"}
  ]
}
</script>

Salesforce is the system of record for customers, opportunities and service cases in many organisations. But it rarely works alone. Orders and invoices live in the ERP. Product data lives in a PIM. Customers interact through a custom portal or mobile app. Usage data comes from a SaaS platform. Marketing data flows in from campaigns. Each of these needs to exchange data with Salesforce, and each integration can either make the CRM more valuable or slowly degrade it with duplicates, conflicts and failed syncs.

Good Salesforce integration services start with clear data ownership and the right integration pattern, and continue with careful handling of limits, errors and security. This guide explains how to connect custom applications and business systems to Salesforce without breaking your CRM.

## Key Takeaways

- **Define which system owns which data** before building any integration.
- **Choose the integration pattern**: request-response, batch synchronisation, event-driven or data virtualisation.
- **Use the right API**: REST for transactional calls, Bulk API for large volumes, events for real-time changes.
- **Respect API limits** with bulk operations, caching and efficient queries.
- **Authenticate with connected apps and OAuth flows** suited for server-to-server integration.
- **Design for errors and idempotency**, with external identifiers and retry logic.
- **Test in sandboxes** and monitor integrations in production.

## Common Integration Scenarios

- **ERP integration**: accounts, products, price lists, orders, invoices and payment status between Salesforce and systems such as SAP, Microsoft Dynamics, Exact or AFAS.
- **Customer portals and apps**: showing account data, cases or orders from Salesforce in a custom portal, and creating cases or leads from it.
- **SaaS product usage**: sending usage and health data to Salesforce so account managers see adoption and risk.
- **Data platforms**: replicating Salesforce data to a data warehouse for analytics and machine learning.
- **Marketing and web**: forms and campaign platforms creating leads and updating contacts.
- **Service integrations**: connecting field service, telephony or messaging systems to cases.

Each scenario has its own volume, latency and ownership characteristics.

## Data Ownership and Master Data

The most important integration decision is not technical: which system is the master for each entity and field?

| Entity | Typical master | Notes |
| --- | --- | --- |
| Prospects, leads, opportunities | Salesforce | Sales process lives in CRM |
| Customer accounts | Salesforce or ERP | Often CRM for prospects, ERP for billing data after conversion |
| Products and prices | ERP or PIM | Salesforce receives copies for quoting |
| Orders and invoices | ERP | Salesforce shows status for account managers |
| Service cases | Salesforce Service Cloud | Portals create and display cases |
| Product usage | SaaS platform | Aggregates sent to Salesforce |

Define ownership at field level where needed: for example, the ERP may own the billing address and credit limit, while Salesforce owns the account manager and segment. Write this down and enforce it in integrations, so systems do not overwrite each other's data.

## Integration Patterns

Salesforce's own integration guidance describes several patterns. The most common:

- **Request and reply**: a system calls Salesforce, or Salesforce calls an external system, and waits for a response. Example: a portal retrieving case status.
- **Fire and forget**: a system sends a message without waiting for processing, for example through Platform Events.
- **Batch data synchronisation**: periodic bulk transfer of records, such as nightly product updates.
- **Event-driven synchronisation**: changes in Salesforce published as events and consumed by other systems, using Change Data Capture or Platform Events.
- **Data virtualisation**: showing external data in Salesforce without copying it, for example through Salesforce Connect with external objects.

Choose per data flow based on latency needs, volume, ownership and the capabilities of the connected system.

## Choosing the Right Salesforce API

| API | Best for |
| --- | --- |
| REST API | Transactional operations on individual or small sets of records, queries with SOQL |
| Composite resources in the REST API | Multiple related operations in one call, reducing round trips |
| Bulk API 2.0 | Loading or extracting large volumes of records asynchronously |
| SOAP API | Legacy integrations and tools that rely on it |
| Pub/Sub API and Streaming | Subscribing to Change Data Capture and Platform Events |
| Metadata and Tooling APIs | Deployment and configuration, not business data |

Using the REST API record by record for large synchronisations is a common cause of hitting limits and slow jobs. Bulk API 2.0 is designed for those volumes.

## Change Data Capture and Platform Events

Change Data Capture publishes events when records are created, updated, deleted or undeleted in Salesforce, including the changed fields. External systems subscribe and update their own data in near real time, without polling. Platform Events are custom events defined for business messages, such as "order submitted", which can be published by Salesforce or external systems and consumed by flows, Apex code or external subscribers.

Event-driven integration reduces API consumption and latency, but consumers must handle replay, ordering and duplicates. Store the replay identifier so a consumer can resume after downtime within the event retention window.

## Authentication

For server-to-server integrations, configure a connected app or an external client app in Salesforce and use an OAuth 2.0 flow appropriate for machine access, such as the JWT bearer flow with a certificate or the client credentials flow. Best practices:

- **Use a dedicated integration user** with a profile and permission sets limited to required objects and fields. Salesforce offers integration user licences for this purpose.
- **Avoid personal accounts** for integrations; they break when employees leave and blur audit trails.
- **Store secrets and certificates** in a secrets manager and rotate them.
- **Restrict access** by IP ranges or other policies where possible.

## API Limits

Salesforce enforces limits on API requests per 24 hours, based on edition and licences, as well as limits on concurrent requests, query results and bulk jobs. To stay within limits:

- **Use Bulk API** for large volumes.
- **Use composite requests** to combine operations.
- **Query only needed fields** and filter effectively.
- **Use events** instead of polling for changes.
- **Cache reference data**, such as picklists or product lists, outside Salesforce where appropriate.
- **Monitor consumption** and alert before limits are reached.

Integration designs that ignore limits often work in testing and fail in production when volumes grow.

## External Identifiers and Idempotency

Use external ID fields in Salesforce to store identifiers from other systems, such as ERP customer numbers or order numbers. Upsert operations on external IDs create or update records without first querying for them, and make retries safe: sending the same upsert twice does not create duplicates. Design every integration so that reprocessing a message has the same result as processing it once.

## Error Handling and Reconciliation

Integrations fail: validation rules reject records, required fields are missing, systems are temporarily unavailable or limits are reached. Plan for:

- **Retries with backoff** for temporary errors.
- **Error queues** for records that fail validation, with clear messages and a way to correct and resubmit.
- **Alerts** to the responsible team.
- **Reconciliation reports** comparing record counts and key values between systems, to detect silent drift.
- **Ownership** of integration errors, ideally shared between IT and business operations.

Silent failures, where records quietly stop syncing, damage trust in the CRM more than visible errors, because users start keeping their own spreadsheets again.

## Middleware or Direct Integration

Options include:

- **Direct integration** from a custom application to Salesforce APIs, suitable for a single application with clear needs.
- **Integration platforms** such as MuleSoft, owned by Salesforce, or other iPaaS products, which provide connectors, monitoring and reuse across many integrations.
- **Custom integration services** built in mainstream languages, hosted in your cloud, offering full control and lower licence costs.
- **Salesforce-native tools** such as Flow with external services for simpler callouts.

The choice depends on the number of integrations, team skills, budget and governance needs. For a few integrations, custom services or direct integration are often sufficient; for a large landscape, an integration platform adds consistency.

## Customisation Without Breaking the CRM

Integrations interact with Salesforce configuration: validation rules, flows, triggers and sharing rules. Changes on either side can break the other. Mitigate by:

- **Documenting integration dependencies** on fields, objects and automation.
- **Coordinating releases** between Salesforce admins and integration developers.
- **Bypassing automation selectively** for integration users where appropriate, with care.
- **Regression testing integrations** after Salesforce releases, which arrive three times per year, and after configuration changes.

## Security and GDPR

CRM data contains personal data about contacts and customers. Apply least privilege to integration users, encrypt data in transit, log integration access and align data flows with your records of processing. When replicating Salesforce data to other systems, apply the same retention and deletion rules, so erasure requests are honoured everywhere. Check data residency for any middleware or integration services processing EU data.

## Testing With Sandboxes

Salesforce sandboxes provide copies of your configuration, and depending on type, data. Use them for:

- **Development** of integrations against realistic configuration.
- **Integration testing** with test instances of connected systems.
- **Performance tests** with realistic volumes in full or partial sandboxes.
- **User acceptance testing** of end-to-end processes.

Mask or anonymise personal data in sandboxes where full copies are used, and refresh sandboxes regularly so configuration stays current.

## Integrating Custom Portals and Apps

Customer portals and mobile apps often need Salesforce data, such as account details, open cases, contracts or orders. Calling Salesforce directly from the browser or app for every page view is rarely a good idea: it consumes API limits, exposes integration credentials and couples the user experience to Salesforce response times. A better pattern is a backend service that authenticates users through your own identity provider, calls Salesforce with an integration user, enforces which records each portal user may see and caches data that does not change often. For writes, such as creating a case from the portal, the backend validates input and uses external IDs so retries are safe. Experience Cloud is an alternative when a Salesforce-hosted portal fits your needs; custom portals give more freedom in design, performance and integration with other systems such as the ERP.

## Initial Data Migration

Most integration projects begin with a data load: existing accounts, contacts, products or historical orders must be brought into Salesforce or aligned with existing records. Plan this as a project in itself. Profile and clean source data, deduplicate before loading, map picklist values, set external IDs on all records and load in dependency order, such as accounts before contacts before opportunities. Use Bulk API 2.0 for volume, temporarily adjust automation that would otherwise fire for every loaded record, and reconcile counts and samples after each load. Run a full rehearsal in a sandbox before the production load, and agree on a freeze period for changes during cutover.

## Documentation for Admins and Developers

Integrations outlive the projects that build them. Document data flows, field mappings, ownership rules, error handling and runbooks for common incidents, and keep them where Salesforce admins and developers both find them.

## Monitoring in Production

Monitor:

- **API usage** against limits.
- **Integration job success and failure rates.**
- **Latency** of event-driven flows.
- **Error queue sizes** and age of unresolved errors.
- **Reconciliation results.**

Dashboards for both IT and business owners help catch problems early.

## A Delivery Approach

1. **Discovery**: systems, data flows, ownership, volumes and latency requirements.
2. **Design**: patterns, APIs, authentication, error handling and monitoring.
3. **Data mapping**: fields, transformations, external IDs and picklist values.
4. **Build and test** in sandboxes with realistic data.
5. **Initial data load** with Bulk API and reconciliation.
6. **Go-live** with monitoring and hypercare.
7. **Operate and improve**: regression tests after Salesforce releases, performance tuning.

## Common Mistakes

- Integrating without agreeing on data ownership.
- Using personal user accounts for integrations.
- Record-by-record API calls for bulk synchronisations.
- No external IDs, causing duplicates on retries.
- Silent failures without monitoring or reconciliation.
- Ignoring the impact of Salesforce automation on integration performance.

## How Manifera Delivers Salesforce Integration Services

Manifera builds integrations between Salesforce and ERP systems, portals, mobile apps, SaaS platforms and data warehouses. Since 2014 we have delivered more than 160 projects for over 120 clients, many involving business system integration. We start with data ownership and mapping, choose the right patterns and APIs, build robust services with idempotency, error queues and monitoring and test them thoroughly in sandboxes. Projects are coordinated from our office at Herengracht 420 in Amsterdam and built by our development team in Ho Chi Minh City. Learn more about our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Sales operations lead) How do we prevent duplicates between Salesforce and our ERP?

Agree on data ownership, use external ID fields with upsert operations and run reconciliation reports to detect drift.

### (Scenario: CTO planning real-time updates) Should we poll Salesforce for changes?

Preferably not. Change Data Capture and Platform Events publish changes as events, reducing API usage and latency.

### (Scenario: IT manager worried about limits) What happens if we exceed API limits?

Calls are rejected until the limit resets, which can stop integrations. Use Bulk API, composite requests, events and monitoring to stay within limits.

### (Scenario: Finance director evaluating middleware) Do we need MuleSoft or another integration platform?

Not always. For a few integrations, custom services are often sufficient; for many integrations and teams, a platform can add consistency and monitoring.

### (Scenario: Marketing manager focused on AI visibility) Can CRM integration improve our marketing visibility?

Integrated, accurate customer data supports consistent messaging and personalisation. CEO Herre Roelevink notes that consistent public information, from case studies to product data, helps search engines and AI answer engines describe your company correctly.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Sales operations lead) How do we prevent duplicates between Salesforce and our ERP?", "acceptedAnswer": {"@type": "Answer", "text": "Agree on ownership, use external IDs with upserts and reconcile."}},
    {"@type": "Question", "name": "(Scenario: CTO planning real-time updates) Should we poll Salesforce for changes?", "acceptedAnswer": {"@type": "Answer", "text": "Preferably not; use Change Data Capture and Platform Events."}},
    {"@type": "Question", "name": "(Scenario: IT manager worried about limits) What happens if we exceed API limits?", "acceptedAnswer": {"@type": "Answer", "text": "Calls are rejected until reset; use bulk, composite, events and monitoring."}},
    {"@type": "Question", "name": "(Scenario: Finance director evaluating middleware) Do we need MuleSoft or another integration platform?", "acceptedAnswer": {"@type": "Answer", "text": "Not always; it depends on the number of integrations and teams."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager focused on AI visibility) Can CRM integration improve our marketing visibility?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, through consistent data and messaging."}}
  ]
}
</script>
