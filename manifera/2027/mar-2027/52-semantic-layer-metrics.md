---
title: "Semantic Layer for Business Metrics: One Definition of Revenue for Dashboards, Spreadsheets and AI"
keywords: "semantic layer, metrics layer, headless bi, consistent kpi definitions, semantic layer for ai"
buyer_stage: "Consideration"
target_persona: "Head of Data / BI Manager / CFO"
---

# Semantic Layer for Business Metrics: One Definition of Revenue for Dashboards, Spreadsheets and AI

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Semantic Layer for Business Metrics: One Definition of Revenue for Dashboards, Spreadsheets and AI",
  "description": "A practical guide to semantic layers for business metrics: the problem of inconsistent KPIs, what a semantic layer is, core concepts such as entities, dimensions, measures and metrics, options including the dbt Semantic Layer, Cube, LookML and Power BI semantic models, access control, caching and performance, serving dashboards, spreadsheets, applications and AI assistants, governance and change management, implementation steps, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-27",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/semantic-layer-metrics"},
  "about": [{"@type": "Thing", "name": "Semantic layer"}, {"@type": "Thing", "name": "Business intelligence"}, {"@type": "Thing", "name": "Metrics"}],
  "citation": [
    {"@type": "CreativeWork", "name": "dbt: Semantic Layer", "url": "https://www.getdbt.com/product/semantic-layer"},
    {"@type": "CreativeWork", "name": "dbt documentation: dbt Semantic Layer", "url": "https://docs.getdbt.com/docs/use-dbt-semantic-layer/dbt-sl"},
    {"@type": "CreativeWork", "name": "dbt documentation: Semantic models", "url": "https://docs.getdbt.com/docs/build/semantic-models"},
    {"@type": "CreativeWork", "name": "dbt documentation: Creating metrics", "url": "https://docs.getdbt.com/docs/build/metrics-overview"},
    {"@type": "CreativeWork", "name": "Cube documentation", "url": "https://cube.dev/docs/product/introduction"},
    {"@type": "CreativeWork", "name": "Google Cloud: What is LookML", "url": "https://cloud.google.com/looker/docs/what-is-lookml"},
    {"@type": "CreativeWork", "name": "Microsoft: Semantic models in the Power BI service", "url": "https://learn.microsoft.com/en-us/power-bi/connect-data/service-datasets-understand"},
    {"@type": "CreativeWork", "name": "Microsoft: Work with Model view in Power BI Desktop", "url": "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-modeling-view"},
    {"@type": "CreativeWork", "name": "DAMA Data Management Body of Knowledge", "url": "https://dama.org/learning-resources/dama-data-management-body-of-knowledge-dmbok/"},
    {"@type": "CreativeWork", "name": "GDPR Article 5: Principles relating to processing of personal data", "url": "https://gdpr-info.eu/art-5-gdpr/"}
  ]
}
</script>

The CFO of a Dutch subscription software company prepares for an investor meeting. Monthly recurring revenue appears in five places: the finance dashboard in Power BI, a spreadsheet the CFO maintains, the board deck built by the strategy team, the product analytics tool and, since last month, an AI assistant that answers questions about company data. The numbers differ by up to four percent. One includes annual contracts divided by twelve, another excludes customers in their trial month, a third converts foreign currencies at the current rate rather than the contract rate. Every definition is defensible, but investors expect one number, and the CFO cannot explain the differences without a long investigation.

The underlying problem is not data quality but the absence of a single place where business metrics are defined. A semantic layer provides that place. This guide explains what a semantic layer is, which options exist, how it serves dashboards, spreadsheets, applications and AI assistants, and how to introduce one without disrupting existing reporting.

## Key Takeaways

- **A semantic layer defines business metrics, dimensions and relationships once**, so every tool calculates them the same way.
- **It translates business questions into correct queries** on the underlying warehouse.
- **Options include the dbt Semantic Layer, Cube, LookML in Looker and Power BI semantic models**, each with different reach and trade-offs.
- **Serving many tools from one definition** is the main benefit; a semantic layer inside one BI tool only helps that tool's users.
- **AI assistants benefit greatly**, because they can query governed metrics instead of improvising SQL.
- **Access control, caching and performance** must be designed into the layer.
- **Governance of definitions**, with owners and change processes, matters as much as technology.

## The Problem of Inconsistent Metrics

In many organisations, metrics are defined wherever they are used. Analysts write SQL for each report, BI developers create calculated measures in dashboards, finance maintains spreadsheet formulas and product teams configure metrics in analytics tools. Each definition is created with good intentions, but over time they diverge. Small differences, such as how refunds, trials, currencies, time zones or cancellations are handled, produce different numbers for what everyone calls by the same name.

The costs are significant: time spent reconciling numbers, loss of trust in data, slower decisions and embarrassment in front of boards and investors. Data management frameworks such as the DAMA body of knowledge emphasise consistent metadata and definitions as foundations of trustworthy data. A semantic layer is the technical mechanism that enforces that consistency at the point where numbers are calculated.

## What a Semantic Layer Is

A semantic layer sits between the data warehouse and the tools people use. It describes the data in business terms: which tables represent customers, subscriptions and invoices, how they relate, which dimensions can be used to slice data and how each metric is calculated. When a tool asks for "monthly recurring revenue by region for the last twelve months", the semantic layer generates the correct SQL, including joins, filters and aggregation rules, and returns the result.

The term "headless BI" is sometimes used for semantic layers that are independent of any visualisation tool, serving many front ends through APIs.

## Core Concepts

| Concept | Meaning | Example |
| --- | --- | --- |
| Entity | A business object with an identifier, used to join data | Customer, subscription, invoice |
| Dimension | An attribute to group or filter by | Region, plan, sales channel, month |
| Measure | An aggregation of a column | Sum of invoice amount, count of subscriptions |
| Metric | A business calculation built from measures, possibly with filters, ratios or time logic | Monthly recurring revenue, churn rate, average revenue per account |
| Time grain | The level of time aggregation | Day, week, month, quarter |
| Relationship | How entities connect | Subscription belongs to customer |

The dbt documentation on semantic models and metrics describes this structure: semantic models define entities, dimensions and measures on top of dbt models, and metrics combine measures into business calculations such as simple sums, ratios, cumulative metrics and derived metrics.

## Options

| Option | How it works | Reach | Considerations |
| --- | --- | --- | --- |
| dbt Semantic Layer | Metrics defined in the dbt project, queried through APIs and integrations | Many BI tools, spreadsheets and applications through integrations | Fits teams already using dbt; requires dbt's cloud platform for the hosted query service |
| Cube | Open-source and cloud semantic layer with data modelling, caching and APIs | Many tools through SQL, REST and GraphQL APIs | Strong for embedded analytics and applications; separate system to operate |
| LookML in Looker | Modelling language defining dimensions, measures and relationships | Looker and connected tools | Mature, but tied mainly to the Looker ecosystem |
| Power BI semantic models | Shared models with measures in DAX, reused across reports | Power BI reports and Excel | Excellent for Microsoft-centric organisations; less reach beyond Microsoft tools |
| Custom metric definitions in SQL views | Views or tables implementing metrics | Any SQL client | Simple start, but limited flexibility for dimensions and time logic |

Google's documentation on LookML describes it as a language for describing dimensions, aggregates, calculations and data relationships in a SQL database. Microsoft's documentation on Power BI semantic models explains how a shared model can serve many reports. Cube's documentation describes a universal semantic layer serving BI tools, applications and AI through several APIs.

The choice depends largely on your existing stack and on how many different tools need the same metrics. An organisation that uses only Power BI may achieve most benefits with well-governed shared semantic models. An organisation with several BI tools, spreadsheets, embedded analytics in its product and AI assistants benefits from a tool-independent layer.

## Serving Many Consumers

The main value of a semantic layer is reach: one definition, many consumers.

- **Dashboards** in BI tools query metrics through native integrations or SQL interfaces.
- **Spreadsheets**, still the favourite tool of finance teams, connect through add-ins or connectors, so the CFO's spreadsheet pulls governed metrics instead of exported data.
- **Applications**, such as customer-facing analytics in a SaaS product, call APIs to retrieve metrics per customer.
- **Notebooks and data science tools** query metrics programmatically.
- **AI assistants** use the semantic layer as a tool to answer questions with governed definitions.

Each integration should be tested to confirm it returns the same numbers as the others for the same query.

## Semantic Layers and AI

Natural language interfaces to data are attractive: ask "what was our churn in the south region last quarter?" and receive an answer. When a language model generates SQL directly against warehouse tables, however, it must guess joins, filters and definitions, and it may produce plausible but wrong numbers. With a semantic layer, the AI translates the question into a request for a defined metric with specific dimensions and filters, and the semantic layer generates the SQL. The definition of churn is the governed one, not an improvised one.

This approach also improves explainability: the answer can state which metric definition and filters were used. Access control in the semantic layer ensures that the AI assistant cannot reveal data the user is not allowed to see. For organisations deploying AI assistants on company data, a semantic layer is one of the most effective safeguards against confident but incorrect answers.

## Designing Good Metric Definitions

Writing a metric definition sounds simple, but the details decide whether people trust it. A good definition states what is counted or summed, which records are included and excluded, which date determines the period, how currencies and time zones are handled, how corrections such as refunds and credit notes are treated and at which grain the metric is valid. "Monthly recurring revenue: the sum of normalised monthly subscription fees for active paid subscriptions on the last day of the month, excluding trials and one-off fees, converted at the contract exchange rate" leaves little room for interpretation.

Some metrics are not additive. Ratios such as churn rate or conversion rate cannot be summed across regions or months; they must be recalculated from their components at each level of aggregation. Distinct counts, such as active customers, behave similarly: the number of active customers in a quarter is not the sum of the monthly numbers. A semantic layer handles these rules correctly only if they are modelled explicitly, which is one of the main advantages over spreadsheet formulas that silently add up percentages.

Time logic deserves attention as well. Period-to-date values, comparisons with the same period last year, rolling averages and cumulative totals are common in management reporting. Defining them centrally ensures that "year-to-date revenue" means the same in every report, including how partial periods and fiscal calendars are treated.

## Testing Metrics

Metrics should be tested like code. Useful tests compare semantic layer results with independently calculated reference values for a set of known periods, check that totals reconcile with the general ledger within agreed tolerances, verify that ratios stay within plausible ranges and confirm that access rules return only permitted data for test users. Running these tests automatically whenever metric definitions or underlying models change prevents silent errors from reaching board reports.

## Access Control

A semantic layer is a powerful access point to company data, so it needs strong access control:

- **Authentication** through the organisation's identity provider.
- **Row-level security**, for example restricting regional managers to their region or customers to their own data in embedded analytics.
- **Column and metric restrictions**, hiding sensitive measures such as salaries or margins from users without permission.
- **Audit logging** of queries, especially for sensitive metrics.

Where possible, security rules should be defined once in the semantic layer rather than separately in each tool. Personal data in underlying tables should be minimised; most metrics need aggregates, not individual records, in line with the GDPR data minimisation principle.

## Caching and Performance

Generating SQL for every request can strain the warehouse and slow down dashboards. Semantic layers address this with caching and pre-aggregation. Cube, for example, supports pre-aggregations that store summarised results for common query patterns. Warehouse-level materialisations, such as incremental summary tables built by dbt, serve a similar purpose. Monitoring query patterns shows which metrics and dimensions are used most and where pre-aggregation pays off. Cost control matters on consumption-based warehouses, where uncontrolled queries from many tools can raise bills significantly.

## Governance and Change Management

A semantic layer centralises definitions, which makes governance essential:

- **Owners per metric**: finance owns revenue metrics, customer success owns churn, and so on.
- **Documented definitions** in business language, visible in tools and catalogs.
- **Version control and review**: changes to metric definitions go through pull requests reviewed by owners.
- **Change communication**: when a definition changes, consumers are informed, and historical comparisons are explained.
- **Certified metrics**: a clear distinction between official metrics and experimental ones.

Without governance, a semantic layer can accumulate dozens of near-duplicate metrics, recreating the original problem in a new place.

## When a Semantic Layer Is Not Yet Needed

Not every organisation needs a dedicated semantic layer today. A small company with one BI tool, a handful of dashboards and a single analyst may get most of the benefits from a well-structured shared model in that tool and a short document of definitions. The signals that a dedicated layer is worth the investment are recurring disputes about numbers, several tools or teams calculating the same metrics, customer-facing analytics in the product and plans for AI assistants on company data. When two or more of these apply, the effort of building and governing a semantic layer usually pays for itself quickly.

## Implementation Steps

1. **Inventory key metrics** used in board reports, management dashboards and the product, and collect their current definitions.
2. **Resolve conflicts** with metric owners, agreeing on official definitions and naming variants explicitly where needed.
3. **Ensure clean models underneath**, typically marts built with dbt or similar, with tested entities and facts.
4. **Choose the semantic layer** based on your tools and reach requirements.
5. **Implement a first set of metrics**, ideally ten to twenty that matter most.
6. **Connect consumers** one by one, starting with the most visible, such as the board dashboard and finance spreadsheets.
7. **Reconcile numbers** between old and new reports, explaining and resolving differences.
8. **Retire old definitions** in reports and spreadsheets as consumers switch.
9. **Expand** to more metrics and consumers, with governance in place.

## Costs and Organisational Effort

A semantic layer adds a component to the data platform, with licences or hosting, configuration and maintenance. The bigger effort is organisational: agreeing on definitions across departments, changing habits in finance and analytics teams and maintaining governance over time. Organisations that underestimate this effort often end up with a technically sound layer that people bypass. Treating the semantic layer as a product, with an owner, a roadmap, user support and regular communication, increases the chance that it becomes the default way people get their numbers.

## Embedded Analytics in Products

For SaaS companies, the semantic layer can also power analytics inside the product. Customers see dashboards and reports about their own usage, performance or finances, calculated with the same definitions the company uses internally. A tool-independent semantic layer with APIs and row-level security per customer avoids building a separate analytics backend. Performance and caching become particularly important here, because customer-facing dashboards must respond quickly for many concurrent users. Consistency also helps customer success teams, who can discuss the same numbers with customers that customers see in the product.

## A Worked Example: One Number for Investors

Return to the subscription software company. The finance and data teams list twelve metrics used in board and investor reporting and agree official definitions, with the CFO as owner of revenue metrics. The data team, already using dbt, defines semantic models for customers, subscriptions and invoices and implements the twelve metrics in the dbt Semantic Layer, including rules for annual contracts, trials and contract-rate currency conversion. Power BI dashboards, the CFO's spreadsheet and the board deck connect to these metrics. The AI assistant is reconfigured to query governed metrics instead of generating raw SQL, and it now cites the metric definition in each answer. A month of reconciliation explains remaining differences, mostly caused by old spreadsheet formulas. At the next investor meeting, monthly recurring revenue is the same everywhere, and the CFO can explain exactly how it is calculated.

## Common Mistakes

- Implementing a semantic layer before agreeing on metric definitions.
- Defining metrics on top of messy, untested tables.
- Choosing a semantic layer that serves only one tool when many tools need the metrics.
- Letting near-duplicate metrics multiply without governance.
- Allowing AI assistants to bypass the semantic layer and generate raw SQL on sensitive tables.
- Defining access rules separately in each tool.
- Ignoring caching and query costs.
- Switching reports over without reconciling old and new numbers.
- Summing ratios and distinct counts across periods or regions.
- No automated tests comparing metrics with reference values.

## How Manifera Builds Semantic Layers

Manifera helps organisations make business metrics consistent across dashboards, spreadsheets, products and AI: metric inventories and definition workshops, clean data models with dbt, semantic layers with dbt, Cube or Power BI, access control and caching, embedded analytics and AI assistants that use governed metrics. Our engineers in Ho Chi Minh City design, build and maintain these platforms, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: CFO) Why do our revenue figures differ between reports?

Because each tool or report calculates revenue with its own definition. A semantic layer defines it once and serves the same calculation everywhere.

### (Scenario: BI manager) Is a Power BI semantic model a semantic layer?

Yes, within the Power BI and Excel ecosystem. If other tools, applications or AI assistants need the same metrics, a tool-independent layer may be needed.

### (Scenario: Head of data) Do we need dbt to have a semantic layer?

No. Options such as Cube, LookML and Power BI semantic models exist. If you already use dbt, its semantic layer integrates naturally with your models.

### (Scenario: AI product owner) How does a semantic layer improve AI answers?

The AI requests governed metrics instead of improvising SQL, so answers use official definitions and respect access controls.

### (Scenario: Marketing manager) Do consistent metrics matter for marketing?

Yes. Campaign, pipeline and revenue figures must match across teams. CEO Herre Roelevink notes that consistent figures in public communication also help search engines and AI assistants cite your organisation accurately.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CFO) Why do our revenue figures differ between reports?", "acceptedAnswer": {"@type": "Answer", "text": "Each report uses its own definition; a semantic layer unifies them."}},
    {"@type": "Question", "name": "(Scenario: BI manager) Is a Power BI semantic model a semantic layer?", "acceptedAnswer": {"@type": "Answer", "text": "Yes within Power BI and Excel; broader reach may need a tool-independent layer."}},
    {"@type": "Question", "name": "(Scenario: Head of data) Do we need dbt to have a semantic layer?", "acceptedAnswer": {"@type": "Answer", "text": "No; dbt's layer is convenient if you already use dbt, but alternatives exist."}},
    {"@type": "Question", "name": "(Scenario: AI product owner) How does a semantic layer improve AI answers?", "acceptedAnswer": {"@type": "Answer", "text": "AI uses governed metrics and access rules instead of improvised SQL."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager) Do consistent metrics matter for marketing?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; consistent figures across teams and in public communication."}}
  ]
}
</script>
