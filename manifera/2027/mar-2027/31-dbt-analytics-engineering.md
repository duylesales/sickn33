---
title: "dbt Analytics Engineering: How to Build Trustworthy Data Models for Reporting and AI"
keywords: "dbt analytics engineering, dbt data modelling, data build tool, analytics engineering consultancy, data transformation pipeline"
buyer_stage: "Consideration"
target_persona: "Head of Data / BI Manager / CFO"
---

# dbt Analytics Engineering: How to Build Trustworthy Data Models for Reporting and AI

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "dbt Analytics Engineering: How to Build Trustworthy Data Models for Reporting and AI",
  "description": "A practical guide to dbt analytics engineering: what dbt is, the role of the analytics engineer, project structure with staging, intermediate and mart layers, tests, documentation and lineage, incremental models and snapshots, model contracts, semantic models and metrics, CI/CD and environments, cost control, governance, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-16",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/dbt-analytics-engineering"},
  "about": [{"@type": "Thing", "name": "dbt"}, {"@type": "Thing", "name": "Analytics engineering"}, {"@type": "Thing", "name": "Data modelling"}],
  "citation": [
    {"@type": "CreativeWork", "name": "dbt documentation: What is dbt?", "url": "https://docs.getdbt.com/docs/introduction"},
    {"@type": "CreativeWork", "name": "dbt documentation: Data tests", "url": "https://docs.getdbt.com/docs/build/data-tests"},
    {"@type": "CreativeWork", "name": "dbt documentation: Incremental models", "url": "https://docs.getdbt.com/docs/build/incremental-models"},
    {"@type": "CreativeWork", "name": "dbt documentation: Snapshots", "url": "https://docs.getdbt.com/docs/build/snapshots"},
    {"@type": "CreativeWork", "name": "dbt documentation: Documentation", "url": "https://docs.getdbt.com/docs/build/documentation"},
    {"@type": "CreativeWork", "name": "dbt documentation: Model contracts", "url": "https://docs.getdbt.com/docs/mesh/govern/model-contracts"},
    {"@type": "CreativeWork", "name": "dbt best practices: How we structure our dbt projects", "url": "https://docs.getdbt.com/best-practices/how-we-structure/1-guide-overview"},
    {"@type": "CreativeWork", "name": "dbt documentation: Semantic models", "url": "https://docs.getdbt.com/docs/build/semantic-models"},
    {"@type": "CreativeWork", "name": "dbt documentation: dbt Semantic Layer", "url": "https://docs.getdbt.com/docs/use-dbt-semantic-layer/dbt-sl"},
    {"@type": "CreativeWork", "name": "DAMA Data Management Body of Knowledge", "url": "https://dama.org/learning-resources/dama-data-management-body-of-knowledge-dmbok/"},
    {"@type": "CreativeWork", "name": "GDPR Article 5: Principles relating to processing of personal data", "url": "https://gdpr-info.eu/art-5-gdpr/"}
  ]
}
</script>

The finance director of a Dutch wholesaler opens the monthly board pack and sees three different revenue figures. The Power BI dashboard says one number, the Excel export from the ERP another, and the sales team's CRM report a third. Each was calculated by a different person with a slightly different definition: with or without returns, by invoice date or order date, including or excluding intercompany sales. The board meeting turns into a discussion about whose number is right, and the actual business question, why margins dropped in the south region, never gets answered.

Most organisations do not lack data. They lack a shared, tested and documented layer of business logic between raw data and the reports people use. Analytics engineering, and dbt in particular, has become a popular way to build that layer. This guide explains what dbt does, how to structure a dbt project, which practices make data trustworthy and how to introduce analytics engineering in a mid-sized organisation without building a large data department.

## Key Takeaways

- **dbt transforms data inside your warehouse using SQL**, with software engineering practices such as version control, testing, documentation and CI.
- **Analytics engineering sits between data engineering and analysis**, turning raw data into clean, documented models that analysts and tools can trust.
- **A layered project structure**, typically staging, intermediate and marts, keeps logic understandable and reusable.
- **Tests, documentation and lineage** make data quality visible and help people understand where numbers come from.
- **Incremental models, snapshots and contracts** handle large data, history and stable interfaces for consumers.
- **Semantic models and metrics** define key business numbers once, so every report uses the same definition.
- **Good analytics engineering also prepares data for AI**, because language models and machine learning need the same clean, well-defined data.

## What dbt Is

dbt, originally short for data build tool, is a framework for transforming data that already sits in a data warehouse or lakehouse. Its documentation describes it as a way for data teams to work like software engineers: models are written as SQL select statements, dbt compiles them and runs them in the right order against the warehouse, and the whole project lives in version control.

dbt does not extract data from source systems, and it is not a visualisation tool. It focuses on the "T" in ELT: data is first loaded raw into the warehouse by ingestion tools, then dbt transforms it into analysis-ready tables and views. This division of labour is deliberate. Ingestion tools handle connectivity to sources, the warehouse provides scalable compute, and dbt provides structure, testing and documentation for business logic.

dbt is available as an open-source command-line tool, often called dbt Core, and as a commercial cloud platform with a web IDE, scheduling, a semantic layer and other features. It supports major warehouses and query engines, including Snowflake, BigQuery, Databricks, Redshift, PostgreSQL and Microsoft Fabric, through adapters.

## The Role of the Analytics Engineer

Traditionally, data work was split between data engineers who built pipelines and analysts who built reports. Business logic ended up in many places: in ETL jobs, in report-level calculations, in spreadsheets and in people's heads. The analytics engineer role emerged to own the middle layer: modelling data so that it reflects the business accurately and consistently.

An analytics engineer typically:

- Understands the business domain well enough to define entities such as customer, order, invoice and product consistently.
- Writes modular SQL models with clear naming and documentation.
- Adds tests that catch data quality problems before they reach dashboards.
- Works with version control, code review and automated deployment.
- Collaborates with finance, sales and operations on definitions of key metrics.

In smaller organisations, this role is often combined with BI development or data engineering. What matters is that someone owns the modelling layer and treats it as a product.

## Structuring a dbt Project

The dbt best practice guide recommends a layered structure. While teams adapt it to their needs, the core idea is stable.

| Layer | Purpose | Typical content |
| --- | --- | --- |
| Sources | Declare raw tables loaded by ingestion tools | Source definitions with freshness checks |
| Staging | One model per source table, light cleaning | Renaming columns, casting types, basic filtering, no joins between sources |
| Intermediate | Reusable building blocks combining staging models | Joins, deduplication, business rules that serve several marts |
| Marts | Business-facing models for specific domains | Fact and dimension tables for finance, sales, operations |
| Semantic layer | Business metrics on top of marts | Definitions of revenue, margin, active customers and similar |

This structure has practical benefits. When a source system changes, only its staging models need adjustment. When finance asks why revenue changed, lineage shows exactly which models and sources contributed. New analysts can find the right model by domain instead of searching through hundreds of SQL files.

Naming conventions matter more than they seem. Consistent prefixes such as stg_, int_, fct_ and dim_, clear column names, and one way of representing dates, currencies and identifiers make the project understandable for everyone who joins later.

## Testing Data Quality

In dbt, tests are assertions about data. The documentation distinguishes generic tests, such as unique, not null, accepted values and relationships between tables, from singular tests written as custom SQL that should return no rows. Tests run as part of the build, and failures can stop the pipeline before bad data reaches reports.

Useful tests in a typical business project include:

- Primary keys are unique and not null in every model.
- Every order line refers to an existing order and product.
- Status fields contain only known values.
- Monetary amounts fall within plausible ranges.
- Revenue in the mart reconciles with the general ledger within an agreed tolerance.
- Source data is fresh, for example the ERP extract is less than a day old.

Unit tests for complex transformation logic, which dbt supports in recent versions, let you test calculations with small, hand-written input data. This is particularly valuable for business rules such as commission calculations, revenue recognition and allocation keys, where a subtle error can go unnoticed for months.

Not every test needs to block the pipeline. A good practice is to classify tests by severity: critical tests stop the build, while warnings are reported and reviewed. Overly strict testing that constantly fails leads people to ignore failures, which defeats the purpose.

## Documentation and Lineage

dbt generates documentation from the project: descriptions of models and columns written in YAML, the SQL of each model and a lineage graph showing how sources flow through models to marts and exposures such as dashboards. This documentation is not an afterthought written in a separate wiki; it lives next to the code and is updated in the same pull request.

For business users, the most valuable documentation describes meaning rather than mechanics. "Net revenue: invoiced amount excluding VAT, minus credit notes, by invoice date, excluding intercompany customers" is more useful than "sum of amount column". When definitions are documented this precisely, the debate about which number is right becomes a debate about which definition the business wants, which is a much better conversation.

Lineage is equally valuable for engineers. Before changing a model, you can see every downstream model and dashboard affected. Combined with CI that builds only changed models and their dependents, this makes change safer.

## Incremental Models and Snapshots

As data grows, rebuilding every table from scratch on every run becomes slow and expensive. dbt's incremental models process only new or changed records since the last run, using a filter such as an updated timestamp, and merge them into the existing table. Incremental logic needs care: late-arriving data, deletes in the source and changes to business logic may require periodic full refreshes or lookback windows.

Snapshots address a different problem: many source systems overwrite records instead of keeping history. When a customer moves to a different account manager or a product changes category, the old value is lost. dbt snapshots record changes to mutable tables over time, implementing what data warehouse designers call slowly changing dimensions of type 2. This allows questions such as "what was the revenue per account manager, based on who managed the account at the time?"

## Model Contracts and Versions

When marts are consumed by many dashboards, applications and teams, they become interfaces. A renamed column can break a report the analytics team has never heard of. dbt model contracts let you declare the columns and data types a model guarantees; if a change would violate the contract, the build fails. Model versions allow introducing a new version of a model while keeping the old one available for a transition period.

Contracts and versions are particularly useful in larger organisations or when data products are shared across departments. For a small team with a handful of dashboards, simple naming conventions and code review may be enough.

## Semantic Models and Metrics

Even with clean marts, every BI tool and analyst can still calculate metrics differently. The dbt Semantic Layer allows defining semantic models and metrics, such as revenue, gross margin or active customers, once in the dbt project. Tools that integrate with the semantic layer then query metrics by name, and dbt generates the SQL. This way, the dashboard, the spreadsheet and the AI assistant answering a manager's question all use the same definition.

Not every organisation needs a separate semantic layer. Some define metrics in their BI tool's model, for example a Power BI semantic model shared across reports. What matters is that each key metric has one owner and one definition, and that this definition is documented and tested.

## CI/CD, Environments and Workflow

Analytics engineering borrows its workflow from software development:

- **Version control**: the dbt project lives in Git, with branches for changes and pull requests for review.
- **Development environments**: each developer works against their own schema or a development database, never directly in production.
- **Continuous integration**: on every pull request, changed models and their dependents are built and tested in a separate schema.
- **Deployment**: merged changes are deployed to production on a schedule or after approval.
- **Orchestration**: production runs are scheduled by dbt's cloud platform or an orchestrator such as Airflow or Dagster, often after ingestion jobs finish.

This workflow catches errors before they reach the board pack and creates an audit trail of who changed which definition and why, which finance and auditors appreciate.

## Cost and Performance

Because dbt runs transformations in the warehouse, every model run consumes warehouse compute, and on consumption-based platforms that means money. Common cost drivers are full rebuilds of large tables, models materialised as tables when views would suffice, frequent schedules that nobody needs and CI runs that build the whole project.

Practical cost controls include incremental models for large facts, building only changed models in CI, choosing materialisations deliberately, scheduling runs to match how often data is actually used, and monitoring query costs per model. A monthly review of the most expensive models often finds quick savings.

## Governance, Privacy and Security

The modelling layer often combines personal data from several systems, such as customer details from the CRM, orders from the ERP and behaviour from web analytics. That makes governance essential.

- **Access control**: separate schemas or roles for sensitive marts, such as HR or customer-level data.
- **Data minimisation**: models should carry only the personal fields that downstream use cases need; aggregated marts often need none.
- **Masking and pseudonymisation** in development and CI environments, so that developers do not work with real personal data unnecessarily.
- **Retention**: historical snapshots of personal data must respect retention periods.
- **Ownership**: each mart has a business owner who approves definitions and access.

Documenting this governance in the dbt project, through tags, meta fields and descriptions, keeps it visible next to the code.

## Preparing Data for AI

Organisations exploring AI assistants, natural language querying or machine learning quickly discover that their models are only as good as their data. A well-built dbt project helps in several ways: clean, documented marts give language models clear tables and descriptions to work with; semantic metrics prevent an AI assistant from inventing its own revenue calculation; and tests catch data problems before they propagate into predictions. Analytics engineering is therefore not only a reporting investment but a foundation for responsible AI use.

## Introducing Analytics Engineering Step by Step

Mid-sized organisations rarely need to model everything at once. A sensible start is one domain with visible pain, often finance or sales reporting. Load the relevant sources, build staging models, agree on a handful of key definitions with the business owners and replace one important report with one built on the new marts. This first slice proves the approach, reveals data quality problems in the sources and gives the team a template for the next domain.

From there, expand domain by domain, retiring old spreadsheets and report-level calculations as their replacements become available. Keep a simple backlog of definitions that still differ between departments and resolve them one at a time with the people who own them. Invest early in a shared style guide, a pull request template and a small set of mandatory tests, because these habits are much harder to introduce once the project has hundreds of models. Finally, measure progress in terms business users care about: fewer reconciliation discussions, faster month-end reporting and fewer questions about which number is correct.

## A Worked Example: One Revenue Number for the Board

Return to the wholesaler. With a small analytics engineering team, it loads raw ERP, CRM and webshop data into its cloud warehouse with an ingestion tool. A dbt project defines staging models per source, intermediate models for order and invoice logic and marts for finance and sales. The finance director and sales director agree on written definitions of gross revenue, net revenue and margin, which are documented in the project and defined as metrics. Tests check uniqueness, referential integrity and a daily reconciliation of net revenue with the general ledger. Snapshots record account manager assignments over time. Pull requests are reviewed by a second engineer and tested automatically in CI. Within three months, the board pack, the Power BI dashboards and the sales team's reports all show the same numbers, and the board meeting finally discusses why margins dropped in the south region.

## Common Mistakes

- Treating dbt as a place to move existing messy SQL without rethinking structure.
- Joining sources directly in staging models, mixing cleaning and business logic.
- No tests, or tests so strict and noisy that everyone ignores failures.
- Documentation of columns without definitions of business meaning.
- Defining the same metric differently in dbt, the BI tool and spreadsheets.
- Rebuilding large tables fully on every run, driving up warehouse costs.
- Carrying personal data into marts that do not need it.
- No business owner for key definitions, so disputes are never resolved.
- Developers working directly in the production schema.

## How Manifera Builds Analytics Engineering Foundations

Manifera helps organisations build reliable data foundations: ingestion from ERP, CRM and e-commerce systems, dbt projects with layered models, tests, documentation and metrics, CI/CD for data, cost optimisation and governance. We work with your finance and operations teams to agree definitions, and with your BI developers to connect dashboards to trusted models. Our engineers in Ho Chi Minh City build and maintain these data platforms, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: CFO) Why do our reports show different revenue figures?

Usually because each report calculates revenue with its own definition and logic. A shared, tested modelling layer with documented metric definitions ensures that every report uses the same numbers.

### (Scenario: Head of Data) Do we need dbt Cloud or is dbt Core enough?

dbt Core is enough for teams comfortable with the command line and an orchestrator. The cloud platform adds a web IDE, scheduling, a hosted semantic layer and other conveniences. The choice depends on team skills, budget and requirements.

### (Scenario: BI manager) Can dbt work with Power BI?

Yes. dbt builds the tables and views in your warehouse, and Power BI connects to those marts. Metric definitions can live in dbt or in a shared Power BI semantic model, as long as there is one agreed source.

### (Scenario: Data protection officer) How do we keep personal data under control in dbt?

Minimise personal fields in marts, restrict access to sensitive schemas, mask data in development environments and apply retention to snapshots. Document owners and sensitivity in the project.

### (Scenario: Marketing manager) Does better data modelling help our marketing reporting?

Yes. Consistent definitions of customers, campaigns and revenue make attribution and reporting comparable over time. CEO Herre Roelevink notes that trustworthy, well-defined data also makes it easier to publish accurate figures that search engines and AI assistants can rely on.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CFO) Why do our reports show different revenue figures?", "acceptedAnswer": {"@type": "Answer", "text": "Different definitions and logic per report; a shared, tested model layer fixes this."}},
    {"@type": "Question", "name": "(Scenario: Head of Data) Do we need dbt Cloud or is dbt Core enough?", "acceptedAnswer": {"@type": "Answer", "text": "Core suits engineering-led teams; the cloud platform adds IDE, scheduling and semantic layer features."}},
    {"@type": "Question", "name": "(Scenario: BI manager) Can dbt work with Power BI?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; Power BI reads dbt-built marts, with one agreed home for metric definitions."}},
    {"@type": "Question", "name": "(Scenario: Data protection officer) How do we keep personal data under control in dbt?", "acceptedAnswer": {"@type": "Answer", "text": "Minimise fields, restrict access, mask in development, apply retention and document ownership."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager) Does better data modelling help our marketing reporting?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; consistent definitions make reporting comparable and figures more reliable."}}
  ]
}
</script>
