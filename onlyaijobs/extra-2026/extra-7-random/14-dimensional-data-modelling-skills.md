---
Title: "Dimensional Data Modelling Skills: Facts, Dimensions and Why Employers Still Ask About Kimball"
Keywords: dimensional data modelling, star schema skills, kimball modelling, analytics engineer data modelling, slowly changing dimensions
Buyer Stage: Consideration
Target Persona: B (Experienced AI or ML engineer)
Content Format: Skills Guide
---

# Dimensional Data Modelling Skills: Facts, Dimensions and Why Employers Still Ask About Kimball

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Dimensional Data Modelling Skills: Facts, Dimensions and Why Employers Still Ask About Kimball",
  "description": "A practical guide to dimensional data modelling skills for analytics engineers, data engineers and BI developers: grain, facts, dimensions, star schemas, slowly changing dimensions, conformed dimensions, modelling in modern lakehouses and how employers test modelling judgement.",
  "author": {
    "@type": "Organization",
    "name": "OnlyAIJobs",
    "url": "https://onlyaijobs.eu"
  },
  "publisher": {
    "@type": "Organization",
    "name": "OnlyAIJobs",
    "url": "https://onlyaijobs.eu"
  },
  "datePublished": "2028-03-23",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://onlyaijobs.eu/blog/dimensional-data-modelling-skills"
  },
  "inLanguage": "en",
  "about": [
    {
      "@type": "Thing",
      "name": "Dimensional modelling"
    },
    {
      "@type": "Thing",
      "name": "Star schema"
    },
    {
      "@type": "Thing",
      "name": "Analytics engineering"
    }
  ],
  "citation": [
    {
      "@type": "CreativeWork",
      "name": "Kimball Group: Dimensional modeling techniques",
      "url": "https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/"
    },
    {
      "@type": "CreativeWork",
      "name": "dbt documentation",
      "url": "https://docs.getdbt.com/"
    },
    {
      "@type": "CreativeWork",
      "name": "Delta Lake documentation",
      "url": "https://docs.delta.io/latest/index.html"
    },
    {
      "@type": "CreativeWork",
      "name": "Apache Iceberg",
      "url": "https://iceberg.apache.org/"
    },
    {
      "@type": "CreativeWork",
      "name": "DAMA International",
      "url": "https://www.dama.org/"
    },
    {
      "@type": "CreativeWork",
      "name": "Modern SQL",
      "url": "https://modern-sql.com/"
    },
    {
      "@type": "CreativeWork",
      "name": "Thoughtworks Technology Radar",
      "url": "https://www.thoughtworks.com/radar"
    }
  ],
  "mentions": [
    {
      "@type": "Organization",
      "name": "OnlyAIJobs"
    },
    {
      "@type": "Organization",
      "name": "Kimball Group"
    },
    {
      "@type": "Thing",
      "name": "Slowly changing dimension"
    },
    {
      "@type": "Thing",
      "name": "dbt"
    },
    {
      "@type": "Thing",
      "name": "Delta Lake"
    },
    {
      "@type": "Thing",
      "name": "Data vault"
    },
    {
      "@type": "Organization",
      "name": "DAMA International"
    }
  ]
}
</script>

Every few years, someone declares that data modelling is dead. Storage is cheap, warehouses are fast, and analysts can query raw data directly. Then organisations discover that their dashboards disagree, their metrics cannot be reconciled, and their analysts spend more time understanding tables than answering questions. Modelling returns, often under a new name.

Dimensional modelling, developed and popularised by Ralph Kimball and colleagues, remains one of the most widely used approaches for organising analytical data. Its concepts, facts, dimensions, grain and slowly changing dimensions, appear in interviews for analytics engineers, data engineers, BI developers and data architects across the Netherlands and Europe. Modern tools have changed how models are built, but not the underlying questions.

This guide explains dimensional data modelling skills in practical terms: the core concepts, the decisions that separate good models from bad ones, how modelling works in modern warehouses and lakehouses, and how employers test modelling judgement.

## Why Modelling Still Matters

Raw operational data is designed for running applications, not for analysis. An order system stores orders, order lines, payments, shipments and status changes in normalised tables optimised for transactions. Answering a question such as "what was our net revenue by product category and region last quarter, excluding returns?" requires joining many tables, applying business rules and handling history correctly.

If every analyst writes these joins and rules independently, results diverge. One excludes cancelled orders, another does not; one uses order date, another shipment date. Dimensional models solve this by encoding business logic once, in tables designed for analysis, so that everyone answers questions from the same foundation.

The Kimball Group's documentation of dimensional modelling techniques remains a standard reference. Professional bodies such as DAMA International also include data modelling as a core data management discipline.

## Grain: The First and Most Important Decision

The grain of a table defines what one row represents. "One row per order line", "one row per customer per day" and "one row per website session" are all grains. Declaring the grain explicitly, before choosing columns, is the most important modelling habit.

Many modelling mistakes are grain mistakes. A table that mixes order-level and order-line-level information, or that sometimes has one row per customer and sometimes several, produces wrong totals when aggregated. Interviewers frequently ask candidates to state the grain of a proposed table, and a candidate who does so immediately signals experience.

As a rule, choose the most detailed grain the source data supports for fact tables. Detailed facts can always be aggregated; aggregated facts cannot be broken down.

## Facts and Measures

Fact tables record business events or measurements: sales, payments, shipments, clicks, sensor readings. They contain foreign keys to dimensions and numeric measures such as quantity, amount and duration.

Measures differ in how they can be aggregated:

- **Additive** measures, such as sales amount, can be summed across all dimensions.
- **Semi-additive** measures, such as account balance, can be summed across some dimensions but not over time. Summing daily balances across a month is meaningless.
- **Non-additive** measures, such as ratios and percentages, cannot be summed and should usually be computed from additive components.

Understanding this distinction prevents common reporting errors. A dashboard that averages percentages instead of computing them from totals gives misleading results.

Kimball's techniques describe several types of fact tables: transaction facts for individual events, periodic snapshots for regular measurements such as monthly balances, and accumulating snapshots for processes with defined milestones, such as order fulfilment from placement to delivery.

## Dimensions

Dimensions provide context for facts: who, what, where, when and how. Typical dimensions include customer, product, store, date, employee and channel. Dimension tables contain descriptive attributes used for filtering and grouping, such as product category, customer segment or region.

Good dimensions are wide and descriptive. Rather than forcing analysts to join several lookup tables, a product dimension includes category, subcategory, brand and other attributes in one place. This denormalisation is intentional: it makes queries simpler and faster.

The date dimension deserves special mention. A table with one row per date and attributes such as weekday, week number, month, quarter, fiscal period and holiday flags makes time-based analysis consistent. In the Netherlands, attributes such as national holidays and school holiday regions can be valuable for retail and travel analysis.

## Star Schemas

A star schema places a fact table at the centre, connected to dimension tables around it. It is simple to understand, efficient to query and well supported by business intelligence tools. Most analytical questions can be answered by joining one fact table to a few dimensions and aggregating.

Snowflake schemas normalise dimensions into several related tables. They reduce redundancy but complicate queries. In modern columnar warehouses, where storage is cheap and joins can be costly, star schemas are usually preferred.

## Surrogate Keys

Dimensional models typically use surrogate keys, meaningless identifiers generated in the warehouse, rather than natural keys from source systems. Surrogate keys protect the model from changes in source systems, allow integration of data from several sources, and are essential for tracking history in slowly changing dimensions.

In modern tools, surrogate keys are often generated as hashes of natural keys and relevant attributes. Understanding why surrogate keys exist, and when natural keys are acceptable, is a common interview topic.

## Slowly Changing Dimensions

Dimension attributes change over time. A customer moves to another city, a product changes category, an employee changes department. How should the model handle this? Kimball's techniques describe several types of slowly changing dimensions.

- **Type 1** overwrites the old value. History is lost, but the model is simple. Suitable when history does not matter, such as correcting a spelling error.
- **Type 2** adds a new row for each change, with effective dates and a current flag. History is preserved, so facts can be analysed by the attribute values at the time they occurred.
- **Type 3** adds a column for the previous value, preserving limited history.

Type 2 is the most commonly discussed in interviews. You should be able to explain how to implement it: detecting changes, closing the old row by setting its end date, inserting a new row with a new surrogate key, and ensuring facts link to the correct version. In SQL, this often involves merge statements; table formats such as Delta Lake and Apache Iceberg support merges efficiently in lakehouses.

A classic interview question is: "Sales should be reported by the customer's region at the time of the sale, but also by their current region. How would you model this?" A good answer uses a Type 2 dimension for historical reporting and either a current-attribute column or a Type 1 view for current reporting.

## Conformed Dimensions and the Bus Matrix

In organisations with several business processes, such as sales, inventory and customer service, the same dimensions appear in many fact tables. Conformed dimensions are shared, consistent dimensions used across all of them. A single customer dimension used by sales, returns and support facts allows analysis across processes.

Kimball's bus matrix is a planning tool that lists business processes as rows and dimensions as columns, showing which dimensions each process uses. It helps teams prioritise and ensures consistency. Candidates for senior roles may be asked how they would plan a dimensional model for a whole domain; the bus matrix is a useful framework to mention.

## Modelling in Modern Warehouses and Lakehouses

Modern analytical platforms differ from the warehouses for which dimensional modelling was originally developed. Columnar storage, separation of storage and compute, and cheap storage change some trade-offs. Wide, denormalised tables that combine facts and dimension attributes are often practical for specific use cases. Nested and semi-structured data types allow different representations.

Transformation frameworks such as dbt, documented in detail by their maintainers, have made modelling a code-based, version-controlled and tested activity. Analytics engineers typically organise models in layers: staging models that clean source data, intermediate models that apply business logic, and mart models that present facts and dimensions to users. Dimensional concepts usually guide the design of the mart layer.

In lakehouses using table formats such as Delta Lake or Apache Iceberg, the same principles apply, with additional considerations around partitioning, file sizes and merge performance.

The Thoughtworks Technology Radar and practitioner discussions regularly debate the balance between rigorous modelling and flexible approaches. The emerging consensus in many teams is pragmatic: use dimensional principles for core business entities and metrics, and allow flexibility for exploratory or specialised data.

## Alternatives and Complements

Dimensional modelling is not the only approach. Data vault modelling focuses on integrating data from many sources with full history and auditability, often used as an integration layer beneath dimensional marts. Normalised enterprise data models emphasise consistency across the organisation. Wide tables and one-big-table approaches prioritise simplicity for specific dashboards or machine learning features.

Strong candidates can explain these alternatives and when each fits. For example, a bank with strict audit requirements and many source systems might use a data vault for integration and dimensional marts for reporting.

## Modelling for Machine Learning

Machine learning features often build on dimensional models. Customer dimensions provide attributes; fact tables provide behavioural history from which features such as purchase frequency or average order value are derived. Point-in-time correctness matters here: features for training must use dimension attributes as they were at prediction time, which Type 2 dimensions make possible.

Data scientists and ML engineers who understand dimensional models can build features more reliably and avoid leakage. This is a useful point to raise in interviews for roles at the boundary of analytics and ML.

## SQL Skills That Support Modelling

Dimensional modelling relies on strong SQL. Window functions for deduplication and change detection, merge statements for slowly changing dimensions, date arithmetic for effective dates, and careful join logic are all essential. Resources such as Modern SQL explain advanced SQL features that make modelling code cleaner and more efficient.

## A Worked Example: Modelling Orders for an Online Retailer

Imagine an online retailer with an order system, a product catalogue, a customer database and a returns process. The analytics team needs revenue, margin and return rates by product, customer segment, channel and time.

First, declare the grain of the main fact table: one row per order line. Measures include quantity, gross amount, discount, net amount and cost. Foreign keys link to date, customer, product, channel and promotion dimensions.

Second, design dimensions. The product dimension includes category, subcategory, brand and supplier, with Type 2 history for category changes because the merchandising team reorganises categories periodically. The customer dimension includes segment and region with Type 2 history. The date dimension includes Dutch holidays.

Third, model returns as a separate fact table at the grain of one row per returned order line, linked to the same conformed dimensions, so that return rates can be analysed by the same attributes as sales.

Fourth, consider an accumulating snapshot for order fulfilment, with milestones for placement, payment, shipment and delivery, to analyse delivery times.

Finally, add tests: uniqueness of surrogate keys, referential integrity between facts and dimensions, and reconciliation of total revenue with the finance system for a sample period.

Walking through a design like this, explaining each choice, is exactly what modelling interviews look for.

## How Employers Test Modelling Skills

**Design exercises.** Given a business process and source tables, design a dimensional model. Interviewers look for an explicit grain, appropriate facts and dimensions, handling of history and awareness of edge cases.

**SQL exercises.** Implement a Type 2 slowly changing dimension or deduplicate a messy source table.

**Critique exercises.** Review an existing model and identify problems, such as mixed grain, missing history or non-additive measures summed incorrectly.

**Conceptual questions.** Star versus snowflake, surrogate versus natural keys, types of fact tables, conformed dimensions.

**Scenario questions.** Two dashboards show different revenue figures. How would you investigate?

## Building Evidence

Take a public dataset with transactional data and build a small dimensional model using a transformation framework: staging, intermediate and mart layers, a Type 2 dimension, tests and documentation. Include a short design document explaining the grain, facts, dimensions and history choices. Publish it on a code hosting platform with a clear README. This shows both conceptual understanding and practical skill.

## Naming, Documentation and the Semantic Layer

A model is only useful if people can understand it. Clear naming conventions, such as prefixing fact tables and dimension tables consistently and using business-friendly column names, make models self-explanatory. Every table should have a description of its grain and purpose, and important columns should have definitions, especially measures with business rules attached. Transformation frameworks allow this documentation to live next to the code and be published as browsable documentation.

Many organisations add a semantic layer on top of their dimensional models: a central definition of metrics such as revenue, active customers or churn rate, which business intelligence tools and other consumers query consistently. Dimensional models make semantic layers easier to build, because facts and dimensions map naturally to measures and attributes. Analytics engineers who understand both layers can ensure that a metric means the same thing in every dashboard.

## Common Modelling Mistakes

Experienced reviewers look for a familiar set of mistakes. Mixed grain, where one table contains rows at different levels of detail, produces double counting. Fan-out joins, where joining a fact to a table with several rows per key silently multiplies measures, inflate totals. Missing history, where a Type 1 dimension is used for an attribute that business users analyse historically, makes past reports change unexpectedly. Summing non-additive measures, such as averaging percentages, produces misleading numbers. Overusing nulls in foreign keys, rather than pointing to an "unknown" dimension row, causes facts to disappear from reports when joined.

Each of these mistakes is easy to make and easy to catch with review and tests. Candidates who can list them and explain how to prevent them demonstrate practical experience.

## Reconciliation and Trust

A dimensional model earns trust when its numbers reconcile with source systems and with finance. Analytics engineers build reconciliation checks that compare totals in the model with totals in source systems or financial reports for the same period. Differences are investigated and explained, for example by timing differences or exclusions agreed with the business.

Without reconciliation, stakeholders often build their own spreadsheets, and the organisation ends up with competing versions of the truth. With it, the model becomes the reference everyone uses. Interviewers in finance-heavy organisations, such as banks, insurers and retailers, often ask how you would ensure that model figures match the general ledger, and a good answer includes reconciliation tests and clear documentation of known differences.

## Performance Considerations

Even in fast modern warehouses, model design affects performance and cost. Very wide fact tables with many rarely used columns increase scan costs. Partitioning or clustering fact tables by date helps queries that filter on recent periods. Incremental builds, which process only new or changed data, reduce compute for large fact tables. Pre-aggregated tables can serve frequently used dashboards efficiently, provided they are built from the detailed facts and reconcile with them.

Senior candidates are expected to balance these considerations with simplicity, choosing optimisations where they deliver real benefit rather than by default.

## Key Takeaways

- Dimensional data modelling remains central to analytics engineering, BI and data engineering interviews.
- Always declare the grain first; most modelling errors are grain errors.
- Understand additive, semi-additive and non-additive measures, and types of fact tables.
- Know slowly changing dimensions, especially Type 2, and how to implement them with merges.
- Apply dimensional principles pragmatically in modern warehouses and lakehouses, alongside alternatives such as data vault.

## Where to Start

Read the Kimball Group's dimensional modelling techniques, then build a small star schema with a Type 2 dimension and tests on a public dataset.

When you are ready, browse analytics engineering, BI and data engineering roles across the Netherlands, filtered by city and distance, free and without an account, at [onlyaijobs.eu/jobs](https://onlyaijobs.eu/jobs).

## Frequently Asked Questions

### (Scenario: analyst moving into analytics engineering) Is Kimball modelling still relevant with modern warehouses?
Yes. Tools have changed, but the questions of grain, facts, dimensions and history remain. Many teams use dimensional principles for their core marts.

### (Scenario: candidate preparing for a modelling interview) What is the most common modelling interview mistake?
Not declaring the grain. Stating what one row represents before choosing columns prevents many errors and signals experience.

### (Scenario: engineer implementing history) How do I implement a Type 2 slowly changing dimension?
Detect changed attributes, close the current row with an end date, insert a new row with a new surrogate key and effective dates, and link facts to the correct version.

### (Scenario: data engineer comparing approaches) When should I use data vault instead of dimensional modelling?
Data vault suits integration of many sources with strong audit and history needs, often as a layer beneath dimensional marts used for reporting.

### (Scenario: data scientist) Why should ML practitioners care about dimensional models?
They provide consistent entities and history, which makes feature engineering more reliable and helps prevent leakage through point-in-time attributes.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Is Kimball modelling still relevant with modern warehouses?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes. Tools have changed, but the questions of grain, facts, dimensions and history remain. Many teams use dimensional principles for their core marts."
      }
    },
    {
      "@type": "Question",
      "name": "What is the most common modelling interview mistake?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Not declaring the grain. Stating what one row represents before choosing columns prevents many errors and signals experience."
      }
    },
    {
      "@type": "Question",
      "name": "How do I implement a Type 2 slowly changing dimension?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Detect changed attributes, close the current row with an end date, insert a new row with a new surrogate key and effective dates, and link facts to the correct version."
      }
    },
    {
      "@type": "Question",
      "name": "When should I use data vault instead of dimensional modelling?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Data vault suits integration of many sources with strong audit and history needs, often as a layer beneath dimensional marts used for reporting."
      }
    },
    {
      "@type": "Question",
      "name": "Why should ML practitioners care about dimensional models?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "They provide consistent entities and history, which makes feature engineering more reliable and helps prevent leakage through point-in-time attributes."
      }
    }
  ]
}
</script>
