---
title: "Exact Online API Integration: Connecting Custom Software to Dutch Accounting Without Data Drift"
keywords: "exact online api integration, exact online koppeling, exact online rest api, exact online maatwerk koppeling, accounting software integration netherlands"
buyer_stage: "Consideration"
target_persona: "CFO / IT Manager"
---

# Exact Online API Integration: Connecting Custom Software to Dutch Accounting Without Data Drift

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Exact Online API Integration: Connecting Custom Software to Dutch Accounting Without Data Drift",
  "description": "A practical guide to Exact Online API integration for Dutch companies: when a custom koppeling makes sense, how the REST API, OAuth, divisions, sync and bulk endpoints and webhooks work, rate limits, data mapping for customers, items, sales orders, invoices and VAT, error handling, reconciliation, security and how to plan the project.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-01",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/exact-online-api-integration"},
  "about": [{"@type": "SoftwareApplication", "name": "Exact Online"}, {"@type": "Thing", "name": "REST API integration"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Exact Online Developers", "url": "https://developers.exactonline.com/"},
    {"@type": "CreativeWork", "name": "Exact Online Knowledge Base: REST API", "url": "https://support.exactonline.com/community/s/knowledge-base#All-All-DNO-Content-rest-api"},
    {"@type": "CreativeWork", "name": "OData protocol", "url": "https://www.odata.org/"},
    {"@type": "CreativeWork", "name": "OWASP Secrets Management Cheat Sheet", "url": "https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html"}
  ]
}
</script>

Ask a Dutch finance team what slows down month-end and the answer is rarely the accounting software itself. It is the gap between systems. Orders live in a webshop or a custom order platform, hours in a planning tool, contracts in a CRM, and invoices must end up in Exact Online with the right customer, the right VAT code and the right general ledger account. Someone exports a CSV, someone else fixes the columns, and a third person chases differences that appear because a credit note was entered twice.

An Exact Online API integration, often called an Exact Online koppeling, closes that gap. Standard connectors from the Exact App Center work well for common platforms. But when your core process runs on custom software, or when standard connectors cannot handle your pricing, projects or multi-company structure, a custom integration is the cleaner route. This guide explains how the Exact Online API works, what to design carefully and how to avoid the slow data drift that undermines trust in financial figures.

## Key Takeaways

- **Check the App Center first.** If a maintained connector fits your process, it is usually cheaper than custom work.
- **Custom integrations pay off** when your source system is custom, your process is non-standard or you need full control over mapping and error handling.
- **The Exact Online REST API** uses OAuth 2.0, works per division (administration) and supports OData-style queries.
- **Use sync and bulk endpoints** for large data volumes and incremental updates, and webhooks where available for near-instant reactions.
- **Respect rate limits** with queues, batching and caching; they are the most common cause of stalled integrations.
- **Design ownership and reconciliation** explicitly, so finance always knows which system is right.

## Why Integrate Exact Online With Custom Software?

Exact Online is one of the most widely used cloud accounting and ERP platforms in the Netherlands and Belgium, used by small businesses, accounting firms and mid-sized companies with multiple administrations. Many of these companies also run software built for their own processes: a field service platform, a rental system, a subscription billing engine, a B2B portal or a production planning tool.

Without integration, these systems stay islands. Typical consequences:

- **Double data entry** of customers, items and invoices.
- **Delayed invoicing**, because invoices are created in batches when someone finds time.
- **Errors in VAT and ledger coding**, especially for foreign customers or reverse-charge situations.
- **No single view of a customer's outstanding balance** in the operational system.
- **Slow month-end close**, because differences must be traced manually.

A well-designed integration automates these flows and turns Exact Online into the reliable financial backbone it is meant to be.

## App Center Connector or Custom Koppeling?

Before building, compare the options honestly:

| Situation | Best fit |
| --- | --- |
| Standard webshop platform, simple invoicing | App Center connector |
| Common CRM with standard customer sync | App Center connector or integration platform |
| Custom order, rental or project software | Custom integration |
| Complex pricing, projects, cost centres or multiple divisions | Custom integration |
| Many systems besides Exact needing integration | Integration platform or custom middleware |
| Strict requirements on logging, error handling and audit | Custom integration |

Connectors are built for the average case. When your business rules deviate, you end up adapting your process to the connector, or adding manual steps. A custom koppeling adapts to your process instead.

## How the Exact Online API Works

The Exact Online developer portal documents a REST API with resources for most functional areas: CRM accounts and contacts, logistics items and stock, sales orders, sales invoices, purchase entries, financial transactions, projects and hours, and more. The API follows OData conventions, which means:

- **$filter** to select records, for example invoices modified after a certain date.
- **$select** to request only the fields you need.
- **$top and paging links** to retrieve data in pages.
- **JSON or XML** payloads.

A few concepts are specific to Exact Online and shape the integration design.

### Divisions

Each administration in Exact Online is a division with its own numeric identifier. API calls include the division in the URL. Companies with several legal entities, or accountants serving many clients, work with multiple divisions. The integration must know which division each transaction belongs to and must store mappings per division, because customer and item identifiers differ between administrations.

### OAuth 2.0 Authentication

Apps authenticate through OAuth 2.0. A user with the right permissions authorises the app once, after which the app receives an access token and a refresh token. Access tokens are short-lived, so the integration refreshes them regularly. Practical implications:

- **Store refresh tokens securely**, encrypted and in a secrets manager.
- **Handle refresh failures** gracefully and alert someone, because an expired or revoked authorisation stops all synchronisation.
- **Use a dedicated integration user** where possible, with permissions limited to what the integration needs, rather than the personal account of the finance manager.
- **Serialise token refresh**, so parallel workers do not invalidate each other's tokens.

### Sync, Bulk and Standard Endpoints

Besides standard endpoints, Exact Online provides specialised endpoints for larger data sets. Bulk endpoints return larger pages, reducing the number of calls for initial loads. Sync endpoints are designed for incremental synchronisation based on a timestamp, so you can ask for everything that changed since the last run without filtering on modification dates yourself. For integrations that keep a local copy of customers, items or transactions, sync endpoints are usually the most efficient choice.

### Webhooks

For selected topics, Exact Online can send webhook notifications when data changes. Webhooks reduce polling and make integrations more responsive. As with any webhook mechanism, design for duplicate and missing notifications: treat a webhook as a signal to fetch the latest state, and keep a periodic sync as a safety net.

## Rate Limits: Design for Them From Day One

Exact Online enforces limits on how many API calls an app may make per company within a minute and within a day. The exact values are documented in the developer portal and may change, so check the current figures when designing. What matters is the principle: an integration that makes one call per record will hit the ceiling as soon as volumes grow.

Strategies that keep integrations within limits:

- **Batch reads** with bulk and sync endpoints instead of fetching records one by one.
- **Cache reference data** such as VAT codes, general ledger accounts, payment conditions and item groups locally, refreshing them periodically.
- **Queue outgoing writes** and process them at a controlled pace, with priorities so that invoices go before less urgent updates.
- **Read the rate limit headers** returned by the API and slow down before limits are reached.
- **Avoid unnecessary lookups**, for example by storing the Exact identifier of each customer in your own system after the first match.

A good test is to simulate a peak day, such as the first working day of the month when many invoices are created, and verify that the integration completes within business expectations.

## Data Mapping: Where Integrations Succeed or Fail

The technical connection is the easy part. Mapping business data correctly is where most effort goes. Key objects and typical questions:

| Object | Mapping questions |
| --- | --- |
| Customers (accounts) | Which system creates customers? How are duplicates prevented? How are KvK number, VAT number and addresses matched? |
| Items | Are items maintained in Exact or in the source system? How are units, item groups and revenue accounts assigned? |
| Sales orders | Are orders needed in Exact, or only invoices? How are delivery dates and partial deliveries handled? |
| Sales invoices | Who generates invoice numbers? Which journal is used? How are discounts and rounding handled? |
| VAT | How are VAT codes chosen for domestic, EU and non-EU customers, reverse charge and exempt services? |
| General ledger and cost centres | How are revenue accounts, cost centres and cost units derived from the source data? |
| Payments | Does payment status flow back to the source system for dunning or access control? |
| Projects and hours | Are hours invoiced from Exact projects or from the source system? |

Write these decisions down in a mapping document agreed with finance. It becomes the reference for developers, testers and auditors.

### VAT Deserves Special Attention

VAT handling is the most frequent source of errors. A custom system may know that a customer is a business in Germany, but the integration must translate that into the correct Exact VAT code and ensure the invoice states the reverse-charge mention. Build explicit rules, test them with real examples from each customer category and involve your accountant in the review.

### Invoice Numbering and Ownership

Decide whether invoices are created in the source system and posted to Exact, or created in Exact from orders. Both approaches work, but mixing them leads to duplicate or missing invoices. Whichever system issues the legal invoice must also own its numbering and PDF.

## Error Handling and Monitoring

Finance teams lose trust in integrations that fail silently. Make failures visible and recoverable:

- **Log every message** with its status, the payload sent, the response received and the business key, such as order number or invoice number.
- **Classify errors**: temporary errors (timeouts, rate limits) are retried automatically; functional errors (missing VAT code, closed period, unknown customer) are routed to a person.
- **Provide a simple error screen** where finance or support staff can see failed items, correct the cause and resubmit.
- **Alert on stalled queues** and authorisation failures.
- **Avoid partial postings**: if an invoice cannot be posted completely, it should not be posted at all.

Closed financial periods are a common functional error. If an invoice from last month arrives after the period is closed, the integration needs a clear rule: post in the current period, or stop and ask finance.

## Reconciliation: Proving the Integration Works

Even with good error handling, periodic reconciliation is essential. Typical checks:

- **Count and total of invoices** per day in the source system versus Exact Online.
- **Outstanding balances** per customer in both systems.
- **Revenue per general ledger account** for the month.
- **Payment status** of invoices in the source system versus Exact.

Automate these checks and send a short daily or weekly report to finance. Differences that are detected the next day are easy to fix. Differences found at year-end are expensive.

## Security and Privacy

An Exact Online integration processes financial and personal data. Apply the basics consistently:

- **Encrypt tokens and secrets** and store them in a secrets manager, as recommended in the OWASP Secrets Management Cheat Sheet.
- **Limit permissions** of the integration user.
- **Host the integration in the EU**, in line with your GDPR obligations and customer expectations.
- **Log access and changes**, keeping logs free of unnecessary personal data.
- **Agree on data processing terms** with any partner building or operating the integration.

## Architecture Patterns

Most Exact Online integrations follow one of three patterns:

1. **Embedded integration module** inside the custom application, with background jobs and a queue. Simple and effective when only one source system integrates with Exact.
2. **Separate integration service** that connects several internal systems to Exact Online. Better when multiple applications need financial integration or when the source application is hard to change.
3. **Integration platform** such as an iPaaS, with custom logic where needed. Suitable when many systems must be connected and a central team manages integrations.

Whatever the pattern, keep business mapping rules in configuration or clearly structured code, separate from the API plumbing, so that changes in ledger accounts or VAT rules do not require a full development cycle.

## Testing Before Go-Live

Exact Online allows separate test administrations. Use one with a copy of the real chart of accounts, VAT codes and a sample of customers and items. Test:

- **Each document type**: invoices, credit notes, partial invoices, invoices with discounts and multi-line invoices with mixed VAT.
- **Each customer category**: domestic, EU business, non-EU, private individual.
- **Error scenarios**: unknown customer, missing item, closed period, rate limit reached, expired authorisation.
- **Volume**: a full peak day of transactions.

Have finance sign off the test results, not just IT. They are the users who must trust the numbers.

## Planning the Project

A typical custom Exact Online integration runs through these phases:

1. **Process and mapping workshop** with finance and operations, producing the mapping document.
2. **Technical design**: pattern, data flows, frequencies, error handling and reconciliation.
3. **Build and unit test** of each flow, starting with the highest-value one, usually invoices.
4. **Integration test** in a test administration with realistic data.
5. **Parallel run**: the integration posts to a test administration while the old manual process continues, and results are compared.
6. **Go-live** at the start of a period, with hypercare during the first month-end close.
7. **Maintenance**: monitoring, API changes and new requirements.

A focused integration covering customers and invoices can often be delivered in weeks. Integrations including orders, stock, projects, multiple divisions and payment feedback take longer. Be sceptical of quotes that do not mention mapping workshops, reconciliation or maintenance.

## Credit Notes, Corrections and Partial Invoices

Real invoicing is messy. Customers return goods, services are delivered in stages, prices are corrected after a dispute and sometimes an invoice is simply wrong. Each of these situations needs an agreed path through the integration:

- **Credit notes** should reference the original invoice, use the same VAT treatment and be created from the system that issued the original. Sending a negative invoice line without a reference makes reconciliation and VAT reporting harder.
- **Partial invoices**, for example for milestone billing or partial deliveries, need a clear link to the order or project, so the remaining amount to invoice is visible in both systems.
- **Corrections after posting** should never be done by editing the invoice in Exact Online while the source system still holds the old version. Use a credit note and a new invoice, created through the integration.
- **Cancelled orders** before invoicing should cancel related sales orders in Exact if those are synchronised.

Write test cases for each of these flows. They are rare enough to be forgotten in development, but common enough to cause trouble every month.

## Who Maintains the Integration?

An integration is a living component. Exact Online adds and changes API resources, your chart of accounts evolves, new VAT situations arise when you sell in new countries, and your own software changes. Agree upfront who monitors the integration day to day, who handles functional errors, who changes mapping rules and who updates the code when APIs change. In many companies, finance owns the mapping rules and handles functional errors through the error screen, while a development partner maintains the code under a support agreement with defined response times. Document these responsibilities in a short runbook, including how to renew the OAuth authorisation, so the integration does not depend on one person's memory.

It also helps to review the integration every quarter with finance: which errors occurred most often, which manual corrections were needed and which improvements would save time. Small changes, such as deriving a cost centre automatically or adding a payment status field to the source system, often deliver more value than a large new feature.

## Common Mistakes

- Building one call per record and hitting rate limits on the first busy day.
- Using a personal user account for authorisation, which breaks when that person leaves.
- Letting both systems create customers, causing duplicates.
- Hard-coding VAT codes and ledger accounts in many places in the code.
- No error screen, so failures are discovered only when customers complain.
- Skipping reconciliation because the integration "has not failed yet".

## How Manifera Builds Exact Online Integrations

Manifera builds integrations between custom software and Dutch business platforms such as Exact Online, AFAS and Business Central, as part of larger custom applications or as standalone integration services. We start with a mapping workshop with your finance team, design for rate limits and reconciliation from the start and deliver monitoring screens your staff can use without developer help. Our Amsterdam office at Herengracht 420 works with your finance and IT stakeholders, while our engineering team in Ho Chi Minh City builds and maintains the integration. Since 2014 we have delivered more than 160 projects for over 120 clients. Learn more about our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: CFO comparing options) Should we use an App Center connector or a custom koppeling?

Use a maintained connector if it supports your process without manual workarounds. Choose a custom integration when your source system is custom, your mapping rules are complex or you need full control over error handling and reconciliation.

### (Scenario: IT manager worried about limits) What happens if the integration reaches Exact Online's API limits?

Calls are rejected until the limit resets, which can delay invoices. Prevent this with bulk and sync endpoints, cached reference data, queued writes and monitoring of the rate limit headers.

### (Scenario: Group with several entities) Can one integration handle multiple administrations?

Yes. Each administration is a division with its own identifier. The integration must route transactions to the right division and keep customer and item mappings per division.

### (Scenario: Controller preparing month-end) How do we know the integration posted everything correctly?

Automate reconciliation: compare invoice counts and totals, outstanding balances and revenue per ledger account between the source system and Exact Online, and review the report daily or weekly.

### (Scenario: Marketing team selling online) Does invoice integration affect our customer experience?

Yes. Faster, correct invoices and accurate payment status improve customer trust and reduce support questions. CEO Herre Roelevink notes that clear, consistent data across systems also makes it easier to publish accurate information that search engines and AI assistants can rely on.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CFO comparing options) Should we use an App Center connector or a custom koppeling?", "acceptedAnswer": {"@type": "Answer", "text": "Use a connector when it fits your process; choose custom integration for custom systems, complex mapping or strict error handling needs."}},
    {"@type": "Question", "name": "(Scenario: IT manager worried about limits) What happens if the integration reaches Exact Online's API limits?", "acceptedAnswer": {"@type": "Answer", "text": "Calls are rejected until the limit resets; prevent this with bulk and sync endpoints, caching, queues and monitoring."}},
    {"@type": "Question", "name": "(Scenario: Group with several entities) Can one integration handle multiple administrations?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, by routing transactions to the right division and keeping mappings per division."}},
    {"@type": "Question", "name": "(Scenario: Controller preparing month-end) How do we know the integration posted everything correctly?", "acceptedAnswer": {"@type": "Answer", "text": "Automate reconciliation of counts, totals, balances and revenue per ledger account."}},
    {"@type": "Question", "name": "(Scenario: Marketing team selling online) Does invoice integration affect our customer experience?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, faster and correct invoices improve trust and reduce support questions."}}
  ]
}
</script>
