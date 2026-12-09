---
title: "ClickHouse for Real-Time Analytics: When Your Product Dashboards Outgrow PostgreSQL"
keywords: "clickhouse for real-time analytics, clickhouse vs postgresql, customer-facing analytics, olap database, columnar database for saas"
buyer_stage: "Consideration"
target_persona: "CTO / Head of Engineering / Product Manager"
---

# ClickHouse for Real-Time Analytics: When Your Product Dashboards Outgrow PostgreSQL

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "ClickHouse for Real-Time Analytics: When Your Product Dashboards Outgrow PostgreSQL",
  "description": "A practical guide to ClickHouse for real-time and customer-facing analytics: why transactional databases struggle with analytics, how columnar OLAP databases work, MergeTree tables, sorting keys and partitions, ingestion patterns, materialized views, deduplication, multi-tenancy, managed versus self-hosted, alternatives, costs, data protection, a migration approach, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-20",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/clickhouse-real-time-analytics"},
  "about": [{"@type": "Thing", "name": "ClickHouse"}, {"@type": "Thing", "name": "Real-time analytics"}, {"@type": "Thing", "name": "OLAP databases"}],
  "citation": [
    {"@type": "CreativeWork", "name": "ClickHouse: What is ClickHouse", "url": "https://clickhouse.com/docs/get-started/about/intro"},
    {"@type": "CreativeWork", "name": "ClickHouse: MergeTree table engine", "url": "https://clickhouse.com/docs/reference/engines/table-engines/mergetree-family/mergetree"},
    {"@type": "CreativeWork", "name": "ClickHouse: Materialized views", "url": "https://clickhouse.com/docs/concepts/features/materialized-views"},
    {"@type": "CreativeWork", "name": "ClickHouse: Deduplicating inserts", "url": "https://clickhouse.com/docs/concepts/features/operations/insert/deduplication"},
    {"@type": "CreativeWork", "name": "ClickHouse: What is OLAP", "url": "https://clickhouse.com/docs/resources/support-center/knowledge-base/general-faqs/olap"},
    {"@type": "CreativeWork", "name": "ClickHouse Cloud best practices", "url": "https://clickhouse.com/docs/products/cloud/guides/best-practices"},
    {"@type": "CreativeWork", "name": "Apache Druid: Design", "url": "https://druid.apache.org/docs/latest/design/"},
    {"@type": "CreativeWork", "name": "DuckDB", "url": "https://duckdb.org/"},
    {"@type": "CreativeWork", "name": "Tiger Data (TimescaleDB)", "url": "https://www.tigerdata.com/"},
    {"@type": "CreativeWork", "name": "Debezium documentation", "url": "https://debezium.io/documentation/reference/stable/index.html"},
    {"@type": "CreativeWork", "name": "GDPR Article 5: Principles relating to processing of personal data", "url": "https://gdpr-info.eu/art-5-gdpr/"}
  ]
}
</script>

A Dutch SaaS company offers a fleet telematics platform. Thousands of vehicles send positions, speeds and engine data every few seconds, and customers want dashboards showing trips, fuel use and driver behaviour over days, months and years. In the early days, PostgreSQL handled everything. Now the events table holds several billion rows, monthly reports take minutes, dashboards time out for the largest customers and the database's CPU spikes every morning when fleet managers log in. The team has added indexes, summary tables and caches, but each fix buys only a few months.

This is a familiar pattern: a transactional database that is excellent for running the application gradually becomes the bottleneck for analytics. Columnar analytical databases such as ClickHouse are designed for exactly this workload. This guide explains when it is time to move analytics to a dedicated engine, how ClickHouse works, how to design tables and ingestion for it and what to consider before migrating.

## Key Takeaways

- **Transactional databases are optimised for many small reads and writes**, while analytics needs fast scans and aggregations over large volumes.
- **ClickHouse is a columnar OLAP database** designed for real-time analytical queries over billions of rows.
- **Table design revolves around the MergeTree engine**, with sorting keys, partitions and appropriate data types determining performance.
- **Insert in batches**, not row by row, and use materialized views to pre-aggregate common queries.
- **Deduplication and updates work differently** from PostgreSQL and must be designed for.
- **Customer-facing analytics needs tenant isolation, quotas and predictable latency.**
- **Keep the transactional database for the application** and stream data into ClickHouse for analytics.

## Why Transactional Databases Struggle with Analytics

Databases such as PostgreSQL and MySQL store data row by row. That is ideal for transactional workloads: fetching a customer record, inserting an order or updating a status touches a few rows, and all columns of each row are stored together. Analytical queries are different. "Average speed per vehicle per day over the last six months" touches millions or billions of rows but only three or four columns. A row store must read entire rows from disk to get those columns, wasting input and output on data the query does not need.

Indexes help find specific rows quickly but do little for queries that aggregate most of a table. Summary tables and materialised aggregates help for known queries but must be maintained and do not help with ad hoc exploration. Analytical queries also compete with the application for CPU, memory and input and output, so a heavy report can slow down the product for everyone.

ClickHouse's own explanation of OLAP describes the distinction: online analytical processing involves complex queries over large datasets for reporting and analysis, as opposed to online transaction processing focused on many small transactions.

## How Columnar Databases Work

A columnar database stores each column separately. A query that needs three columns reads only those three, often a small fraction of the data. Because values in a column are similar, they compress very well, reducing storage and input and output further. Query engines process data in vectors, applying operations to many values at once using modern CPU instructions.

ClickHouse's introduction describes it as a high-performance, column-oriented SQL database management system for online analytical processing. It combines columnar storage, compression, vectorised execution and parallel processing across CPU cores and servers. The result is that aggregations over billions of rows can return in seconds or less, on modest hardware.

| Property | Row-oriented transactional database | Columnar analytical database |
| --- | --- | --- |
| Storage layout | All columns of a row together | Each column separately |
| Best for | Point reads and writes, transactions | Scans and aggregations over many rows |
| Compression | Moderate | High |
| Updates and deletes | Cheap, frequent | Expensive, designed for appends |
| Transactions | Full ACID across tables | Limited |
| Typical query | Fetch order 4711 | Revenue per region per month for three years |

## When to Consider ClickHouse

Signals that a dedicated analytical engine is worth considering include:

- Event, log or time-series tables growing to hundreds of millions or billions of rows.
- Dashboards or reports that take many seconds or minutes.
- Analytics queries affecting application performance.
- Customers asking for self-service analytics with flexible filters.
- Summary tables and caches multiplying, each with its own maintenance burden.

If data volumes are moderate and queries few, PostgreSQL with good indexing, partitioning and perhaps a read replica may remain sufficient. A dedicated analytics engine adds infrastructure and skills, so the benefit should be clear.

## Table Design with MergeTree

The MergeTree family of table engines is the core of ClickHouse. Its documentation explains that data is written in parts, which are merged in the background, and sorted according to the table's sorting key. Several design choices have a large effect on performance.

- **Sorting key (ORDER BY)**: determines how data is physically ordered and forms the basis of the sparse primary index. Put the columns most often used in filters first, typically tenant or customer, then entity such as vehicle, then time. Queries filtering on these columns skip large parts of the data.
- **Partitioning (PARTITION BY)**: usually by month or day, to make dropping old data and managing parts efficient. Partitions are not a primary performance tool; too many small partitions hurt.
- **Data types**: use the smallest appropriate types, LowCardinality for strings with few distinct values, and avoid nullable columns where not needed.
- **TTL rules**: define how long data is kept, or when it moves to cheaper storage, directly in the table definition.
- **Specialised engines**: ReplacingMergeTree for deduplicating by key, SummingMergeTree and AggregatingMergeTree for pre-aggregation.

A good sorting key is the single most important decision. Getting it wrong means queries scan far more data than necessary.

## Ingestion Patterns

ClickHouse is designed for high-volume inserts, but in batches. Inserting rows one at a time creates many small parts and puts pressure on background merges. Recommended patterns include:

- **Batching** in the application or through a buffer, inserting thousands of rows at a time.
- **Asynchronous inserts**, where ClickHouse buffers small inserts on the server side.
- **Streaming from Kafka** using ClickHouse's Kafka integration or a connector, which naturally batches messages.
- **Change data capture** from the transactional database, for example with Debezium, to keep analytical copies of business tables in sync.
- **Bulk loads** from object storage in formats such as Parquet for historical backfills.

The ClickHouse Cloud best practices guide stresses batching inserts and avoiding too many partitions, which apply equally to self-hosted deployments.

## Materialized Views and Pre-Aggregation

Materialized views in ClickHouse work as insert triggers: when data is inserted into a source table, the view's query transforms it and writes results to a target table. This is a powerful way to maintain pre-aggregated tables in real time, such as daily statistics per vehicle, without batch jobs.

For example, raw telemetry events flow into an events table, and a materialized view aggregates them into hourly per-vehicle summaries in an AggregatingMergeTree table. Dashboards query the summary table and respond in milliseconds, while detailed drill-downs still query raw events. Designing a small number of well-chosen aggregates, matching the dashboards customers use most, often delivers dramatic improvements.

## Deduplication, Updates and Deletes

Analytical databases favour appends. In ClickHouse, updates and deletes are possible but are heavier operations than in PostgreSQL, and designs should minimise them. Common approaches include:

- **Insert deduplication**: ClickHouse can deduplicate retried inserts of identical blocks in replicated tables, as its documentation on deduplication explains, which helps with at-least-once delivery from pipelines.
- **ReplacingMergeTree**: keeps the latest version of rows with the same sorting key, eventually, during merges. Queries that need exact latest values use FINAL or aggregation logic.
- **Lightweight deletes and mutations**: available for corrections and GDPR deletion requests, but not for frequent row-level changes.
- **Modelling changes as new events** rather than updating old ones.

Understanding these behaviours early prevents surprises, such as duplicate counts after a pipeline retry.

## Customer-Facing Analytics

When analytics is part of the product, additional requirements apply.

- **Tenant isolation**: every query must filter by tenant. Enforce this in the query layer or API, and consider ClickHouse's row policies as an extra safeguard.
- **Predictable latency**: set query timeouts, limit result sizes and use pre-aggregated tables for dashboards.
- **Quotas and resource limits** per tenant or user, to prevent one heavy query from affecting others.
- **A semantic API**: rather than exposing SQL, provide an API with defined metrics, dimensions and filters, which simplifies security and caching.
- **Caching** of common dashboard queries for short periods.

Large tenants with very heavy usage may justify dedicated resources, similar to multi-tenant patterns in transactional databases.

## Managed or Self-Hosted

ClickHouse is open source and can be self-hosted on virtual machines or Kubernetes, with replication and sharding for scale and availability. Operating it well requires expertise in storage, merges, replication, upgrades and monitoring. Managed services, including ClickHouse Cloud and offerings from cloud providers, take over much of this work and often separate storage from compute, which helps with elastic workloads.

For European companies, data location and the provider's legal position matter. Check where data is stored and processed, what the data processing agreement says and whether the service meets your customers' requirements.

## Alternatives

ClickHouse is not the only option.

| Option | Strengths | Consider when |
| --- | --- | --- |
| ClickHouse | Very fast aggregations, flexible SQL, open source, strong for events and logs | High-volume events and customer-facing dashboards |
| PostgreSQL with partitioning or extensions | Familiar, one system, good for moderate volumes | Data volumes moderate, team wants one database |
| TimescaleDB | Time-series on PostgreSQL | Time-series workloads where PostgreSQL compatibility matters |
| Apache Druid | Real-time ingestion and low-latency queries at scale | Very large, streaming-heavy analytics |
| DuckDB | Embedded, in-process analytics, no server | Single-user analysis, local files, embedded use cases |
| Cloud data warehouses | Managed, broad ecosystem, governance | Internal BI and data team analytics rather than product dashboards |

Many organisations use more than one: a cloud data warehouse for internal BI and a fast OLAP engine for product analytics.

## Costs

ClickHouse's compression and efficiency often reduce storage and compute compared with running the same analytics on a transactional database. Costs still need management: retention policies with TTL, tiered storage for old data, right-sized clusters and monitoring of expensive queries. For managed services, understand how storage, compute and data transfer are billed, and estimate costs with realistic data volumes and query patterns.

## Data Protection

Analytical copies of data are subject to the same GDPR obligations as the source. Telemetry, behavioural events and logs may contain personal data, such as driver identities or IP addresses. Apply data minimisation by storing only the fields analytics needs, pseudonymise identifiers where possible, set retention with TTL rules and plan how to handle erasure requests, given that deletes are heavier operations. Document the analytical database in your records of processing activities.

## Operations and Monitoring

Once ClickHouse serves customers, it needs the same operational care as the primary database. Useful signals include query latency percentiles for dashboard queries, the number of active parts per table, merge activity and backlog, replication lag, disk usage per table and per storage tier, memory usage of heavy queries and insert rates from each pipeline. Built-in system tables expose most of this information, and standard monitoring stacks can collect it.

Backups deserve explicit attention. Analytical data can often be rebuilt from source systems or event logs, but rebuilding billions of rows can take days. Regular backups to object storage, and tested restores, shorten recovery considerably. Upgrades should be tested in a staging environment with realistic data, because changes in query behaviour or settings can affect performance. Runbooks for common situations, such as a slow query overloading the cluster, a pipeline sending duplicates or a disk filling up, help the on-call engineer act quickly.

## Skills and Team Readiness

Adopting ClickHouse also means adopting new habits. Developers used to PostgreSQL must learn to think in sorting keys rather than indexes, in batches rather than single-row writes and in appends rather than updates. SQL is familiar, but some functions, join behaviours and data types differ, and query plans reward different patterns. A short internal training, a set of table design guidelines and code review by someone experienced with columnar databases prevent the most common mistakes. Starting with one well-defined use case, such as the dashboards that hurt most, gives the team room to learn before analytics becomes business-critical across the product.

## Migration Approach

Moving analytics to ClickHouse works best incrementally:

1. **Identify the most painful queries and dashboards**, and the tables behind them.
2. **Design ClickHouse tables** with sorting keys and partitions matching those queries.
3. **Set up ingestion**, often through change data capture or the existing event stream, and backfill history.
4. **Run both systems in parallel**, comparing results for correctness.
5. **Switch dashboards one at a time** to ClickHouse, keeping a fallback.
6. **Remove analytical load from the transactional database** once the switch is complete, including obsolete summary tables.

Correctness checks in step four are essential, and they are easiest when both systems answer the same predefined set of reference queries every day during the parallel period, with differences reported automatically. Differences in time zones, null handling, deduplication and rounding commonly cause small discrepancies that customers will notice.

## A Worked Example: Telematics Dashboards at Scale

Return to the fleet telematics company. The team sets up ClickHouse Cloud in an EU region. Telemetry already flows through Kafka, so a connector inserts events into a MergeTree table sorted by customer, vehicle and timestamp, partitioned by month, with a TTL that moves data older than a year to cheaper storage and removes it after the contractual retention period. Materialized views build hourly and daily aggregates per vehicle and driver. Business tables such as vehicles and drivers are replicated from PostgreSQL with change data capture. A small analytics API exposes defined metrics with mandatory tenant filters, query timeouts and per-tenant quotas. After a month of parallel running and reconciliation, dashboards switch over. Monthly reports that took minutes now load in under a second, PostgreSQL's morning CPU spikes disappear and the product team starts planning new self-service analytics features that would have been impossible before.

## Common Mistakes

- Moving to an OLAP engine before trying sensible indexing and partitioning on moderate data volumes.
- Choosing a sorting key that does not match the most common filters.
- Too many partitions, such as partitioning by day and customer.
- Inserting rows one at a time.
- Expecting PostgreSQL-style updates and deletes.
- Exposing raw SQL to customers without tenant enforcement and limits.
- No reconciliation between old and new results before switching.
- Copying all personal data into analytics without minimisation or retention.
- Operating a self-hosted cluster without the necessary expertise.
- No backups or tested restores, assuming analytical data can always be rebuilt quickly.
- Letting dashboards query raw events when a pre-aggregated table would answer in milliseconds.

## How Manifera Builds Real-Time Analytics

Manifera builds analytics capabilities for SaaS and data-intensive products: ClickHouse table design, ingestion from Kafka and change data capture, materialized views for fast dashboards, analytics APIs with tenant isolation and quotas, migration from transactional databases and cost and retention management. We help you decide whether a dedicated analytics engine is needed and which one fits. Our engineers in Ho Chi Minh City design, build and operate these platforms, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO) Should we replace PostgreSQL with ClickHouse?

No. Keep PostgreSQL for the application's transactional work and use ClickHouse alongside it for analytics, fed by streaming or change data capture.

### (Scenario: Head of Engineering) How fast can ClickHouse be for our dashboards?

With a good sorting key and pre-aggregated tables, dashboard queries over billions of rows often return in under a second. Actual performance depends on data, queries and hardware.

### (Scenario: Data engineer) How do we avoid duplicates from our pipeline?

Use insert deduplication for retried batches, ReplacingMergeTree where appropriate and idempotent pipeline design.

### (Scenario: Privacy officer) Can we delete personal data from ClickHouse?

Yes, with deletes or mutations, but they are heavier than in transactional databases. Minimise personal data, pseudonymise and use TTL retention.

### (Scenario: Product manager) Can fast analytics become a selling point?

Yes. Responsive, self-service analytics is a strong differentiator. CEO Herre Roelevink notes that clearly describing such capabilities on your product pages helps buyers, search engines and AI assistants understand what sets your platform apart.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO) Should we replace PostgreSQL with ClickHouse?", "acceptedAnswer": {"@type": "Answer", "text": "No; use ClickHouse alongside PostgreSQL for analytics."}},
    {"@type": "Question", "name": "(Scenario: Head of Engineering) How fast can ClickHouse be for our dashboards?", "acceptedAnswer": {"@type": "Answer", "text": "Often sub-second with good table design, depending on data and queries."}},
    {"@type": "Question", "name": "(Scenario: Data engineer) How do we avoid duplicates from our pipeline?", "acceptedAnswer": {"@type": "Answer", "text": "Use insert deduplication, ReplacingMergeTree and idempotent pipelines."}},
    {"@type": "Question", "name": "(Scenario: Privacy officer) Can we delete personal data from ClickHouse?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, but minimise, pseudonymise and use TTL retention because deletes are heavy."}},
    {"@type": "Question", "name": "(Scenario: Product manager) Can fast analytics become a selling point?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; responsive self-service analytics is a strong differentiator."}}
  ]
}
</script>
