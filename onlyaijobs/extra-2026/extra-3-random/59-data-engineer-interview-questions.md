---
Title: "Data Engineer Interview Questions: Pipelines, Modelling, Spark, Streaming and System Design Explained"
Keywords: data engineer interview questions, data engineering interview, data pipeline interview questions, data modelling interview, spark interview questions, OnlyAIJobs
Buyer Stage: Decision
Target Persona: A (Student or recent graduate)
Content Format: Interview Guide
---

# Data Engineer Interview Questions: Pipelines, Modelling, Spark, Streaming and System Design Explained

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Data Engineer Interview Questions: Pipelines, Modelling, Spark, Streaming and System Design Explained",
  "description": "An interview guide to data engineer interview questions for junior and early-career candidates in Europe: the interview loop, questions on pipelines, data modelling, file and table formats, distributed processing, orchestration, streaming, data quality, system design and behaviour, with what strong answers contain.",
  "author": {"@type": "Organization", "name": "OnlyAIJobs", "url": "https://onlyaijobs.eu"},
  "publisher": {"@type": "Organization", "name": "OnlyAIJobs", "url": "https://onlyaijobs.eu"},
  "datePublished": "2028-01-28",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://onlyaijobs.eu/blog/data-engineer-interview-questions"},
  "inLanguage": "en",
  "citation": [
    {"@type": "CreativeWork", "name": "Kimball Group: Dimensional Modeling Techniques", "url": "https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/"},
    {"@type": "CreativeWork", "name": "Apache Spark documentation", "url": "https://spark.apache.org/docs/latest/"},
    {"@type": "CreativeWork", "name": "Apache Airflow documentation", "url": "https://airflow.apache.org/docs/"},
    {"@type": "CreativeWork", "name": "Apache Kafka documentation", "url": "https://kafka.apache.org/documentation/"},
    {"@type": "CreativeWork", "name": "Apache Flink", "url": "https://flink.apache.org/"},
    {"@type": "CreativeWork", "name": "Apache Parquet documentation", "url": "https://parquet.apache.org/docs/"},
    {"@type": "CreativeWork", "name": "Apache Iceberg documentation", "url": "https://iceberg.apache.org/docs/latest/"},
    {"@type": "CreativeWork", "name": "Delta Lake documentation", "url": "https://docs.delta.io/latest/index.html"},
    {"@type": "CreativeWork", "name": "dbt documentation", "url": "https://docs.getdbt.com/"},
    {"@type": "CreativeWork", "name": "Great Expectations documentation", "url": "https://docs.greatexpectations.io/docs/"},
    {"@type": "CreativeWork", "name": "PostgreSQL documentation", "url": "https://www.postgresql.org/docs/current/"},
    {"@type": "CreativeWork", "name": "DuckDB documentation", "url": "https://duckdb.org/docs/"},
    {"@type": "CreativeWork", "name": "Regulation (EU) 2016/679 (GDPR) on EUR-Lex", "url": "https://eur-lex.europa.eu/eli/reg/2016/679/oj"}
  ],
  "mentions": [
    {"@type": "Organization", "name": "OnlyAIJobs"},
    {"@type": "Thing", "name": "Data engineering"},
    {"@type": "Thing", "name": "Data pipelines"},
    {"@type": "Thing", "name": "Dimensional modelling"},
    {"@type": "Thing", "name": "Stream processing"},
    {"@type": "Thing", "name": "Technical interviews"}
  ]
}
</script>

Data engineering is one of the most consistently hired roles in European data and AI teams. Every machine learning model, dashboard and analytics product depends on pipelines that move, clean and organise data, and someone has to build and run them. For students and early-career candidates, that is good news: there are many openings, and the skills transfer across industries. The challenge is the interview. Data engineer interview questions span SQL, Python, data modelling, distributed processing, orchestration, streaming, cloud infrastructure and system design, and job ads rarely say which of these will be tested.

This guide maps the territory. It explains the typical interview loop, walks through the main themes with representative questions and describes what strong answers contain. SQL gets its own detailed treatment in our guide to SQL interview questions for data roles, so here we focus on everything around it. The questions below are illustrative, written to reflect common patterns rather than copied from any specific employer.

## The Typical Data Engineering Interview Loop

Most European employers use a combination of:

1. **Recruiter screen**: motivation, background, location, salary expectations and work authorisation.
2. **SQL assessment**: live or take-home, from joins and aggregations to window functions.
3. **Python or programming round**: data manipulation, file handling, APIs, sometimes classic algorithm questions.
4. **Data modelling discussion**: designing tables for a business scenario.
5. **Pipeline or system design**: designing an ingestion and transformation system end to end.
6. **Tooling questions**: Spark, orchestration, cloud services, warehouses and table formats.
7. **Behavioural interview**: collaboration, ownership, debugging and learning.

Junior candidates are usually tested more on fundamentals, SQL, Python and modelling, and less on large-scale system design. But even junior interviews often include a simplified design question to see how you think.

## Theme 1: Pipeline Fundamentals

**Representative questions:**

- "What is the difference between ETL and ELT? When would you use each?"
- "What does it mean for a pipeline to be idempotent, and why does it matter?"
- "How would you handle late-arriving data?"
- "How do you backfill a pipeline for the last six months?"
- "Batch or streaming: how do you decide?"

**What strong answers contain.** ETL transforms data before loading it into the target; ELT loads raw data first and transforms it inside the warehouse or lakehouse, which became common as cloud warehouses made compute cheaper and more flexible. Strong candidates explain trade-offs: ELT keeps raw data available for reprocessing, while ETL can reduce storage and enforce structure early.

Idempotency means running a pipeline twice produces the same result as running it once. It matters because pipelines fail and get retried. Techniques include overwriting partitions instead of appending, using merge or upsert operations with keys, and deduplicating on unique identifiers.

On late data, good answers discuss event time versus processing time, reprocessing windows, watermarks in streaming systems and how downstream consumers learn that numbers changed.

On backfills, strong candidates mention parameterising pipelines by date, running in chunks, checking resource limits and costs, validating results and communicating with data consumers.

On batch versus streaming, good answers tie the choice to freshness requirements, complexity and cost. Many use cases that sound real-time are fine with hourly batches; true streaming adds operational complexity.

## Theme 2: Data Modelling

**Representative questions:**

- "Design tables for an online shop's orders, customers and products."
- "What is a star schema? What are fact and dimension tables?"
- "How would you track changes to a customer's address over time?"
- "When would you denormalise?"

**What strong answers contain.** The Kimball Group's dimensional modelling techniques remain the standard vocabulary. Fact tables store measurable events, such as order lines, at a defined grain; dimension tables store descriptive context, such as customers, products and dates. Strong candidates start by stating the grain: "one row per order line" is a better opening than listing columns.

For tracking changes, candidates should know slowly changing dimension types. The Kimball techniques list several, from Type 0 (retain original) and Type 1 (overwrite) to Type 2 (add a new row), Type 3 (add a new attribute) and hybrid types. Type 2, with effective dates and a current flag, is the most commonly discussed in interviews.

On normalisation, good answers explain that transactional systems favour normalised designs to avoid update anomalies, while analytical systems often denormalise for simpler and faster queries. Strong candidates mention that modern tools such as dbt encourage layered models, from staging through intermediate to final marts, and that naming and documentation matter as much as structure.

## Theme 3: Storage, File Formats and Table Formats

**Representative questions:**

- "Why is Parquet commonly used for analytics?"
- "What is partitioning, and how do you choose partition keys?"
- "What problems do table formats like Iceberg or Delta Lake solve?"
- "What is the small files problem?"

**What strong answers contain.** Parquet is a columnar file format: storing data by column enables efficient compression and lets queries read only the columns they need, which suits analytical workloads. Row-based formats suit transactional writes and record-at-a-time processing.

Partitioning splits data by a key, often date, so queries can skip irrelevant data. Good partition keys match common filters and produce reasonably sized partitions; too many small partitions harm performance.

Table formats add database-like features on top of files in object storage. Apache Iceberg describes itself as an open table format for huge analytic datasets that works with engines including Spark, Trino, Flink and others. Delta Lake provides ACID transactions and versioning on data lakes. Strong candidates mention features such as schema evolution, time travel and safe concurrent writes, and explain why these matter for reliability.

The small files problem arises when pipelines write many tiny files, which slows reads and strains metadata. Solutions include compaction, adjusting write batch sizes and table format maintenance operations.

## Theme 4: Distributed Processing and Spark

**Representative questions:**

- "Explain how Spark executes a job."
- "What is the difference between a transformation and an action?"
- "What causes a shuffle, and why is it expensive?"
- "How do you handle data skew?"
- "When would you not use Spark?"

**What strong answers contain.** Spark builds a plan of transformations lazily and executes it when an action, such as writing or collecting results, is called. Jobs are split into stages at shuffle boundaries, and stages into tasks that run in parallel across executors. The Apache Spark documentation covers these concepts and is worth reviewing.

Shuffles move data across the network, for example during joins and group-bys on non-partitioned keys, and are expensive because of network and disk I/O. Strong candidates mention broadcast joins for small tables, partitioning strategies and reducing data early with filters.

Data skew occurs when some keys have far more data than others, so a few tasks run much longer. Techniques include salting keys, handling hot keys separately and using adaptive query execution features.

On when not to use Spark, good answers mention that many datasets fit comfortably on one machine, where tools such as DuckDB, pandas or a warehouse query are simpler and cheaper. Showing this judgment impresses interviewers.

## Theme 5: Orchestration

**Representative questions:**

- "What does an orchestrator do?"
- "How would you structure dependencies between pipelines?"
- "How do you handle retries and failures?"
- "How do you test pipelines?"

**What strong answers contain.** Orchestrators such as Apache Airflow schedule and run workflows defined as directed acyclic graphs (DAGs) of tasks, manage dependencies, retries and backfills, and provide visibility into runs. Strong candidates distinguish orchestration from computation: the orchestrator should trigger work in Spark, a warehouse or a container, not do heavy processing itself.

On failures, good answers cover retries with backoff for transient errors, alerting for persistent ones, idempotent tasks so retries are safe and clear ownership for responding to failures.

On testing, strong candidates mention unit tests for transformation logic, data tests such as uniqueness, not-null and accepted values (which dbt supports natively), integration tests on sample data and validation checks in production.

## Theme 6: Streaming

**Representative questions:**

- "What is Kafka and how does it work?"
- "What are delivery guarantees, such as at-least-once and exactly-once?"
- "What is a watermark?"
- "How would you build a real-time dashboard of orders?"

**What strong answers contain.** Apache Kafka is a distributed event streaming platform. Candidates should explain topics, partitions, producers, consumers, consumer groups and offsets, and how partitioning enables parallelism and ordering within a partition.

Delivery guarantees describe how many times a message may be processed: at-most-once may lose messages, at-least-once may duplicate them, and exactly-once semantics require coordination between processing and output. Strong candidates explain that in practice, at-least-once delivery combined with idempotent processing is a common pattern.

Watermarks in stream processors such as Apache Flink or Spark Structured Streaming track event-time progress and determine when windows can be closed despite late events.

For a real-time dashboard, a good answer covers ingestion from the order system into a topic, stream processing for aggregations, a serving store suited to fast reads and a clear statement of latency requirements and acceptable staleness.

## Theme 7: Data Quality and Observability

**Representative questions:**

- "How do you ensure data quality in a pipeline?"
- "A dashboard shows revenue doubled overnight. How do you investigate?"
- "What are data contracts?"

**What strong answers contain.** Layered checks: schema validation at ingestion, tests on transformations, expectations on distributions and volumes, and reconciliation against source systems. Tools such as Great Expectations and dbt tests support this. Data observability adds monitoring of freshness, volume, schema and distribution over time.

For the revenue question, strong candidates check whether data was duplicated, for example by a re-run that appended instead of overwriting, whether a join fanned out rows, whether a currency or unit changed, and whether an upstream source changed its logic. They mention communicating with stakeholders before the number spreads.

Data contracts are agreements between data producers and consumers about schema, semantics and quality, helping prevent breaking changes from upstream systems.

## Theme 8: Privacy and Governance

**Representative questions:**

- "How would you handle personal data in a pipeline?"
- "How would you implement a GDPR deletion request across your data platform?"
- "How do you manage access to sensitive tables?"

**What strong answers contain.** European interviewers increasingly ask about privacy. Strong candidates mention data minimisation, pseudonymisation, access controls, retention policies and audit logs, and acknowledge that deletion requests under the GDPR are hard when personal data is copied into many tables, files and backups. Good designs keep personal data in clearly identified places, use stable identifiers and rely on table formats that support efficient deletes and rewrites. Candidates should know when to involve privacy or legal colleagues.

## Theme 9: System Design

**Representative questions:**

- "Design a data platform for a mid-size e-commerce company."
- "Design a pipeline that ingests data from 50 SaaS tools daily."
- "How would you support both analytics and machine learning on the same data?"

**What strong answers contain.** Start with requirements: data sources, volumes, freshness, consumers, team size, budget and compliance. Then sketch layers: ingestion, raw storage, transformation, modelled data, serving to BI and ML, orchestration, quality checks, access control and monitoring. Explain trade-offs between managed services and self-hosted tools, warehouses and lakehouses, and batch and streaming. For junior candidates, a clear, simple design with good reasoning beats a complex one with buzzwords.

## Theme 10: Behavioural Questions

**Representative questions:**

- "Tell me about a time a pipeline you owned broke."
- "How do you handle a stakeholder who wants data urgently?"
- "Describe something you automated."

**What strong answers contain.** Specific situations, actions and results. For early-career candidates, university projects, internships, side projects and part-time jobs all count. Show ownership, clear communication and learning from mistakes.

## The Python Round: What It Usually Looks Like

Python rounds for data engineers tend to be practical. Common tasks include reading a large CSV or JSON file and producing aggregates without loading everything into memory, parsing nested JSON from an API into flat records, deduplicating records by key while keeping the latest version, calling a paginated API with retries, and writing unit tests for a transformation function. Some employers add a classic algorithm question on lists, dictionaries or strings.

Interviewers watch for clear structure, sensible names, handling of edge cases such as empty files or missing fields, and awareness of memory and performance. Using generators for streaming through large files, choosing the right data structures and explaining complexity briefly all signal maturity. Practise by writing small utilities with tests rather than only solving puzzle sites.

## An Illustrative Walkthrough: Designing a Daily Ingestion Pipeline

Consider the question "Design a pipeline that loads daily sales files from 200 shops into the warehouse." A structured junior answer might go like this. First, clarify: file format, arrival time, size, whether files can arrive late or be corrected, and who uses the data. Second, land raw files unchanged in object storage, partitioned by date and shop, so they can be reprocessed. Third, validate each file: schema, row counts and basic value checks, quarantining files that fail. Fourth, load validated data into a staging table and transform it into a fact table at the grain of one row per sale line, joined with shop and product dimensions. Fifth, make the load idempotent by overwriting the partition for each date and shop. Sixth, orchestrate the steps with retries and alerts, and report which shops have not delivered by a cut-off time. Finally, mention monitoring of volumes and freshness, and how corrections are reprocessed. This walkthrough is illustrative, but its order, from requirements through landing, validation, modelling, idempotency, orchestration and monitoring, works for many design questions.

## A Preparation Plan for Early-Career Candidates

**Weeks 1 and 2: SQL and Python.** Practise joins, aggregations, window functions and Python data manipulation daily.

**Week 3: modelling.** Read the Kimball techniques overview and model two business scenarios with fact and dimension tables.

**Week 4: build a project.** Ingest a public dataset with an orchestrator, store it in Parquet or a table format, transform it with dbt, add tests and build a simple dashboard. Document decisions in a README.

**Week 5: distributed and streaming concepts.** Review Spark execution, shuffles and skew; Kafka concepts; and delivery guarantees.

**Week 6: design and stories.** Practise two design questions aloud and prepare five behavioural stories.

## Questions to Ask the Interviewer

- What does the data stack look like today?
- Who are the main consumers of the data?
- How are pipeline failures handled, and is there an on-call rotation?
- How much of the role is building new pipelines versus maintaining existing ones?
- How are juniors supported and mentored?

## What the Documentation and References Show

**The Kimball Group** documents dimensional modelling techniques, including slowly changing dimension types.

**Apache Spark, Airflow, Kafka and Flink documentation** describe core concepts tested in interviews.

**Apache Parquet, Iceberg and Delta Lake documentation** explain storage and table formats.

**dbt and Great Expectations documentation** describe transformation and data quality practices.

**PostgreSQL and DuckDB documentation** support SQL practice on real engines.

**The GDPR** sets obligations that shape how pipelines handle personal data.

## Common Mistakes

**Jumping into tools before requirements.** Clarify first.

**Ignoring grain in modelling.** State what one row represents.

**Overusing Spark.** Small data does not need distributed processing.

**Forgetting failure modes.** Retries, idempotency and late data are core topics.

**Neglecting privacy.** European interviewers increasingly ask about personal data.

## Key Takeaways

- Data engineer interview questions span pipelines, modelling, storage, Spark, orchestration, streaming, quality, privacy, design and behaviour.
- Strong answers start with requirements, use clear vocabulary and explain trade-offs.
- Kimball modelling, columnar formats, table formats and idempotent pipelines are recurring themes.
- A small, well-documented end-to-end project is the best preparation for junior candidates.
- Ask questions that reveal how the data team actually works.

## Where to Start

Build one end-to-end pipeline project over the next month, practise SQL daily and rehearse two design questions aloud. Then explore data engineering vacancies at [onlyaijobs.eu/jobs](https://onlyaijobs.eu/jobs). Employers hiring data engineers can list their first vacancy free via info@onlyaijobs.eu.

## Frequently Asked Questions

### (Scenario: computer science graduate) Do I need Spark experience for a junior data engineer role?
Not always. Understanding the concepts helps, but strong SQL, Python and modelling matter more for junior roles.

### (Scenario: data analyst switching careers) Which skills should I add first?
Python for data pipelines, orchestration basics, data modelling and version control.

### (Scenario: candidate with a take-home test) How much time should I spend?
Respect the suggested time, document assumptions and prioritise clean, tested code over extra features.

### (Scenario: international student) Do European employers ask about GDPR in data engineering interviews?
Increasingly, yes. Be ready to discuss personal data handling and deletion requests.

### (Scenario: employer) Can we list data engineering roles on OnlyAIJobs?
Yes. Your first vacancy is free via info@onlyaijobs.eu.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "Do I need Spark experience for a junior data engineer role?", "acceptedAnswer": {"@type": "Answer", "text": "Not always; SQL, Python and modelling matter more for junior roles."}},
    {"@type": "Question", "name": "Which skills should a data analyst add to become a data engineer?", "acceptedAnswer": {"@type": "Answer", "text": "Python pipelines, orchestration, data modelling and version control."}},
    {"@type": "Question", "name": "How much time should I spend on a data engineering take-home test?", "acceptedAnswer": {"@type": "Answer", "text": "Respect the suggested time and prioritise clean, tested, documented code."}},
    {"@type": "Question", "name": "Do European employers ask about GDPR in data engineering interviews?", "acceptedAnswer": {"@type": "Answer", "text": "Increasingly yes; be ready to discuss personal data and deletion."}},
    {"@type": "Question", "name": "Can we list data engineering roles on OnlyAIJobs?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; the first vacancy is free via info@onlyaijobs.eu."}}
  ]
}
</script>
