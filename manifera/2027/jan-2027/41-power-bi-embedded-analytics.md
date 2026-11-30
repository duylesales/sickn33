---
title: "Power BI Embedded Analytics: Customer-Facing Reports in Your SaaS"
keywords: "power bi embedded analytics, power bi embedded, embedded analytics saas, customer facing dashboards, power bi row level security"
buyer_stage: "Consideration"
target_persona: "Product Manager / CTO of a SaaS company"
---

# Power BI Embedded Analytics: Customer-Facing Reports in Your SaaS

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Power BI Embedded Analytics: Customer-Facing Reports in Your SaaS",
  "description": "How SaaS companies and B2B platforms can use Power BI embedded analytics to offer customer-facing reports and dashboards: embedding scenarios, the app-owns-data model, capacity and licensing considerations, multi-tenant data architecture, row-level security with effective identities, authentication through service principals, data modelling and refresh, performance, branding and user experience, self-service and export features, GDPR, cost control, alternatives and a delivery plan.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-01-21",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/power-bi-embedded-analytics"},
  "citation": [
    {"@type": "CreativeWork", "name": "Microsoft Learn: What is Power BI embedded analytics?", "url": "https://learn.microsoft.com/en-us/power-bi/developer/embedded/embedded-analytics-power-bi"},
    {"@type": "CreativeWork", "name": "Microsoft Learn: Embed Power BI content for your customers", "url": "https://learn.microsoft.com/en-us/power-bi/developer/embedded/embed-sample-for-customers"},
    {"@type": "CreativeWork", "name": "Microsoft Learn: Row-level security with Power BI embedded analytics", "url": "https://learn.microsoft.com/en-us/power-bi/developer/embedded/embedded-row-level-security"},
    {"@type": "CreativeWork", "name": "Microsoft Learn: Microsoft Fabric licenses", "url": "https://learn.microsoft.com/en-us/fabric/enterprise/licenses"}
  ]
}
</script>

Customers of B2B platforms increasingly expect insight, not just transactions. A logistics customer wants to see delivery performance per region. A wholesale customer wants purchase history and spend per category. A facility management client wants to track ticket resolution times. Building such reporting from scratch, with charts, filters, drill-downs and exports, is a significant development effort, and maintaining it as requirements grow is even larger.

Power BI embedded analytics lets software companies embed Microsoft Power BI reports and dashboards into their own applications, so customers see rich analytics inside the product without needing Power BI licences of their own. This guide explains how it works, how to design a secure multi-tenant setup and what to consider before choosing it.

## Key Takeaways

- **Power BI embedded analytics places Power BI reports inside your application**, branded as part of your product.
- **For SaaS products, the "embed for your customers" model** lets users view reports without Power BI licences, with capacity paid by you.
- **Multi-tenancy requires careful design**: row-level security, separate datasets or workspaces per tenant.
- **Use service principals for authentication** and generate embed tokens per user session.
- **Capacity sizing and licensing determine cost**; check Microsoft's current licensing, which has moved toward Fabric capacities.
- **Design data models, refresh and performance** for customer-facing expectations.

## Embedding Scenarios

Microsoft distinguishes two main scenarios:

- **Embed for your organisation**, also called "user owns data": users sign in with their own Microsoft Entra ID accounts and need appropriate Power BI licences. This suits internal portals and applications for employees.
- **Embed for your customers**, also called "app owns data": your application authenticates with Power BI on behalf of users, who do not need Power BI accounts or licences. This is the typical model for SaaS products and customer portals.

This article focuses on the second scenario.

## How "App Owns Data" Works

In the app-owns-data model:

1. Your application authenticates to Power BI with a service principal, an application identity in Microsoft Entra ID.
2. When a user opens a report page, your backend determines which report and data the user may see.
3. The backend calls the Power BI REST API to generate an embed token, optionally including an effective identity for row-level security.
4. The frontend uses the Power BI JavaScript client library to render the report with that token.
5. Power BI enforces the permissions and filters encoded in the token.

Your application remains responsible for user authentication and deciding what each user may access; Power BI enforces it during report rendering.

## Capacity and Licensing

Embedding for customers requires dedicated capacity. Historically, Power BI Embedded A SKUs purchased in Azure and Power BI Premium capacity P SKUs were the main options. Microsoft has since moved capacity licensing toward Microsoft Fabric F SKUs, which also support embedding. Licensing details and pricing change over time, so check Microsoft's current documentation and pricing when planning. Key points:

- **Capacity size** determines how many concurrent report renders and refreshes the system can handle.
- **Capacities can often be scaled up, down or paused**, which allows cost control for non-production environments and seasonal patterns.
- **Developers creating content** need appropriate Power BI licences.
- **Region selection** matters for data residency; choose EU regions for EU customer data.

Start with a small capacity in development and test with realistic load before choosing production size. Revisit the sizing after launch, when real usage patterns, such as Monday morning peaks or month-end reporting, become visible in capacity metrics.

## Multi-Tenant Data Architecture

The core design question is how to separate tenants:

| Approach | Description | When it fits |
| --- | --- | --- |
| Shared dataset with row-level security | One semantic model for all tenants, filtered by tenant identifier | Many tenants with similar data and reports, moderate data volumes |
| Dataset per tenant | Separate semantic models, possibly in shared workspaces | Large tenants, custom reports, stricter isolation |
| Workspace per tenant | Separate workspaces containing reports and datasets per tenant | Strong isolation, per-tenant customisation, larger operational overhead |

Many SaaS companies start with a shared dataset and row-level security for most customers, and use dedicated datasets for large or regulated customers. Automate provisioning through the Power BI REST APIs if you create artefacts per tenant, because manual management does not scale.

## Row-Level Security

Row-level security, or RLS, filters data based on the user's identity. In the app-owns-data model, the backend passes an effective identity when generating the embed token, including roles and a username value that RLS rules use, for example to filter by tenant or customer identifier. Best practices:

- **Derive the tenant identifier on the server** from the authenticated user, never from parameters the browser can change.
- **Test RLS thoroughly**, including attempts to access other tenants' data.
- **Combine tenant filters with role filters**, for example limiting regional managers to their region within a tenant.
- **Keep RLS logic simple and documented**, because complex rules are hard to audit.

A mistake in RLS can expose one customer's data to another, so treat it as a security-critical component and include it in penetration tests.

## Authentication With Service Principals

Use a service principal rather than a master user account for production. Service principals are application identities that can be granted access to workspaces, and their credentials, ideally certificates, can be rotated and stored in a secrets manager. Limit their permissions to the workspaces they need. For larger setups, multiple service principals can be used, for example per group of tenants, to spread limits and isolate risk.

## Data Modelling and Refresh

Reports are only as good as the underlying semantic model:

- **Design a star schema** with fact tables, such as orders or tickets, and dimension tables, such as customers, products and dates.
- **Prepare data in a data warehouse or lakehouse** rather than connecting Power BI directly to operational databases, to protect application performance and enable transformations.
- **Choose storage mode**: import mode for performance with scheduled refresh, DirectQuery for near real-time data with more load on the source, or newer options available in Fabric.
- **Plan refresh schedules** that meet customer expectations, and communicate data freshness in the report.
- **Use incremental refresh** for large fact tables.

## Performance

Customer-facing analytics must feel fast. Performance depends on model design, measure complexity, visual count per page, data volume, storage mode and capacity size. Tips:

- Limit the number of visuals per page.
- Optimise DAX measures and avoid unnecessary calculated columns.
- Pre-aggregate data where detail is not needed.
- Use the Performance Analyzer in Power BI Desktop to find slow visuals.
- Monitor capacity utilisation and scale before users notice slowdowns.

## Branding and User Experience

Embedded reports should feel like part of your product:

- **Apply your theme**: colours, fonts and visual styles through Power BI themes.
- **Hide Power BI chrome** such as filter panes or navigation where your application provides its own controls.
- **Integrate filters with your UI**, using the JavaScript API to set filters from your application's controls.
- **Handle loading and errors gracefully**, with clear messages if a report cannot load.
- **Design for mobile** with Power BI's mobile layouts where customers use phones or tablets.

## Self-Service, Export and Subscriptions

Customers often ask for more than viewing:

- **Export to Excel, PDF or PowerPoint**, which can be enabled or restricted per report.
- **Personal bookmarks** to save filter combinations.
- **Self-service report editing** for advanced customers, possible in embedded scenarios with appropriate permissions.
- **Scheduled email reports**, which may require custom implementation through the export APIs.

Decide which features to offer per plan, as they can differentiate pricing tiers.

## GDPR and Data Residency

Customer analytics often include personal data, such as contact names, users or end customers. Ensure:

- **Processing in EU regions** for EU data, choosing capacity and data storage locations accordingly.
- **Data minimisation**: include only fields needed for analytics.
- **Data processing agreements** covering your use of Microsoft services, building on Microsoft's commitments such as the EU Data Boundary.
- **Retention and deletion** aligned with your contracts and privacy policy.
- **Access logging** in your application, so you can show who viewed what.

## Cost Control

Costs come mainly from capacity and development:

- **Right-size capacity** based on load tests and monitoring.
- **Pause or scale down** non-production capacities outside working hours.
- **Optimise models and refreshes** to reduce capacity consumption.
- **Align features with pricing tiers**, so heavier usage is reflected in customer pricing.

Compare total cost with alternatives, including building custom dashboards or other embedded analytics tools.

## Choosing the First Reports

Customers rarely need dozens of reports at launch. Start with two or three reports that answer the questions customers ask most often, for example in support tickets, account reviews or sales conversations. A wholesale platform might start with spend per category and supplier, order frequency and delivery reliability. A service platform might start with ticket volumes, resolution times and service level compliance. Interview a handful of customers, review what account managers currently prepare manually in spreadsheets and prioritise reports that replace that work. Each report should have a clear audience, a small number of key measures and obvious next actions. Launching a focused set and iterating based on usage data produces better results than trying to anticipate every possible question.

## Governance of Report Changes

Once customers rely on embedded reports, changes need the same care as product releases. Store Power BI files and semantic models in version control, using formats such as Power BI Projects that make changes reviewable. Use separate development, test and production workspaces, with deployment pipelines or scripted deployments between them. Test changes to measures and RLS rules before publishing, because a small change in a measure definition can alter numbers customers use for decisions. Communicate visible changes in release notes, and keep definitions of key measures documented so customer success teams can explain them.

## Measuring Adoption

Track which reports and pages customers open, how often and for how long, using Power BI usage metrics and your own application analytics. Low usage may indicate that a report answers the wrong question or is hard to find. High usage of exports may indicate that customers need data feeds or APIs rather than visual reports. Use these signals to guide the roadmap and to decide which analytics features belong in premium tiers.

## Localisation for European Customers

European SaaS platforms serve customers in several languages and locales. Power BI supports translations of report elements and metadata, and number, date and currency formats follow locale settings passed during embedding. Plan translations of report titles, measure names and tooltips, and test layouts in each language, because longer labels can break carefully designed pages.

## Alternatives to Power BI Embedded

Other options include embedded analytics platforms such as Looker, Tableau Embedded, Sisense or Metabase, and custom dashboards built with charting libraries. Power BI Embedded fits well when your organisation already uses the Microsoft ecosystem, your customers are familiar with Power BI-style reporting, and you need rich analytics quickly. Custom dashboards may fit better for a few simple, highly tailored visualisations tightly integrated into workflows.

## A Delivery Plan

1. **Discovery**: identify customer analytics needs, data sources, tenants and plans.
2. **Architecture**: data pipeline, semantic model, tenancy approach, security and capacity.
3. **Prototype**: one report with RLS embedded in a test environment.
4. **Build**: data pipeline, models, reports, embedding integration and provisioning automation.
5. **Test**: security, performance under load and user acceptance with selected customers.
6. **Launch and monitor**: capacity, usage, errors and feedback.
7. **Iterate**: new reports, self-service features and tier differentiation.

## Common Mistakes

- Passing tenant identifiers from the browser into embed token requests.
- Connecting reports directly to production databases.
- Underestimating capacity needs for peak usage.
- Manual creation of per-tenant artefacts without automation.
- Treating embedded reports as a separate product rather than part of the user experience.

## How Manifera Delivers Power BI Embedded Analytics

Manifera builds embedded analytics for SaaS platforms and customer portals, combining data pipelines, Power BI semantic models, secure embedding and application integration. Since 2014 we have delivered more than 160 projects for over 120 clients, including .NET and Azure-based platforms. We design tenancy and row-level security, automate provisioning and integrate reports into your product's look and feel. Our office at Herengracht 420 in Amsterdam coordinates projects, and our development centre in Ho Chi Minh City delivers them. See our [web application development services](https://www.manifera.com/services/web-app-develop/).

## Frequently Asked Questions (FAQ)

### (Scenario: SaaS product manager) Do our customers need Power BI licences to view embedded reports?

Not in the "embed for your customers" model. Your application authenticates with Power BI, and you pay for capacity.

### (Scenario: CTO concerned about data separation) How do we prevent customers from seeing each other's data?

Use row-level security with effective identities generated on the server, or separate datasets or workspaces per tenant for stronger isolation, and test it thoroughly.

### (Scenario: CFO estimating costs) What determines the cost of Power BI Embedded?

Mainly capacity size and hours of operation, plus development. Check Microsoft's current licensing, as capacity options have shifted toward Fabric.

### (Scenario: Data engineer planning architecture) Should reports connect directly to our application database?

Generally no. Use a data warehouse or lakehouse to protect application performance and enable proper modelling.

### (Scenario: Marketing director curious about AI visibility) Can embedded analytics help our marketing and visibility?

Customer-facing insights are a strong selling point that you can describe in case content and product pages. CEO Herre Roelevink recommends documenting analytics features clearly, which helps search engines and AI answer engines understand what your platform offers.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: SaaS product manager) Do our customers need Power BI licences to view embedded reports?", "acceptedAnswer": {"@type": "Answer", "text": "Not in the embed for your customers model."}},
    {"@type": "Question", "name": "(Scenario: CTO concerned about data separation) How do we prevent customers from seeing each other's data?", "acceptedAnswer": {"@type": "Answer", "text": "Server-side row-level security or separate datasets per tenant, thoroughly tested."}},
    {"@type": "Question", "name": "(Scenario: CFO estimating costs) What determines the cost of Power BI Embedded?", "acceptedAnswer": {"@type": "Answer", "text": "Mainly capacity size and operation hours, plus development."}},
    {"@type": "Question", "name": "(Scenario: Data engineer planning architecture) Should reports connect directly to our application database?", "acceptedAnswer": {"@type": "Answer", "text": "Generally no; use a warehouse or lakehouse."}},
    {"@type": "Question", "name": "(Scenario: Marketing director curious about AI visibility) Can embedded analytics help our marketing and visibility?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, clearly documented analytics features support visibility."}}
  ]
}
</script>
