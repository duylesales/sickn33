---
title: "Change Data Capture with Debezium: Real-Time Data Integration Without Touching Legacy Code"
keywords: "change data capture, debezium cdc, real-time data integration, outbox pattern, database replication kafka"
buyer_stage: "Consideration"
target_persona: "CTO / Head of Data / Integration Architect"
---

# Change Data Capture with Debezium: Real-Time Data Integration Without Touching Legacy Code

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Change Data Capture with Debezium: Real-Time Data Integration Without Touching Legacy Code",
  "description": "A practical guide to change data capture with Debezium: what CDC is, log-based versus query-based capture, how Debezium works with PostgreSQL, SQL Server and other databases, Kafka and Kafka Connect, the transactional outbox pattern, schema evolution, snapshots, ordering and delivery guarantees, operations, security and the GDPR, use cases, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-15",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/change-data-capture-debezium"},
  "about": [{"@type": "Thing", "name": "Change data capture"}, {"@type": "Thing", "name": "Debezium"}, {"@type": "Thing", "name": "Data integration"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Debezium documentation", "url": "https://debezium.io/documentation/reference/stable/index.html"},
    {"@type": "CreativeWork", "name": "Debezium connector for PostgreSQL", "url": "https://debezium.io/documentation/reference/stable/connectors/postgresql.html"},
    {"@type": "CreativeWork", "name": "Debezium connector for SQL Server", "url": "https://debezium.io/documentation/reference/stable/connectors/sqlserver.html"},
    {"@type": "CreativeWork", "name": "Debezium outbox event router", "url": "https://debezium.io/documentation/reference/stable/transformations/outbox-event-router.html"},
    {"@type": "CreativeWork", "name": "Apache Kafka documentation", "url": "https://kafka.apache.org/documentation/"},
    {"@type": "CreativeWork", "name": "Confluent: Kafka Connect", "url": "https://docs.confluent.io/platform/current/connect/index.html"},
    {"@type": "CreativeWork", "name": "PostgreSQL: Logical replication", "url": "https://www.postgresql.org/docs/current/logical-replication.html"},
    {"@type": "CreativeWork", "name": "Microsoft: About change data capture in SQL Server", "url": "https://learn.microsoft.com/en-us/sql/relational-databases/track-changes/about-change-data-capture-sql-server"},
    {"@type": "CreativeWork", "name": "Microservices.io: Transactional outbox pattern", "url": "https://microservices.io/patterns/data/transactional-outbox.html"},
    {"@type": "CreativeWork", "name": "Microsoft: Strangler Fig pattern", "url": "https://learn.microsoft.com/en-us/azure/architecture/patterns/strangler-fig"},
    {"@type": "CreativeWork", "name": "GDPR Article 5: Principles relating to processing of personal data", "url": "https://gdpr-info.eu/art-5-gdpr/"}
  ]
}
</script>

A Dutch distribution company runs its order processing on an ERP system that is almost twenty years old. The system works, but every new requirement means another nightly export: a CSV file for the web shop, another for the warehouse dashboard, a third for the finance data warehouse. The web shop shows stock levels that are up to a day old, customers order products that are already sold out, and the data team spends Monday mornings repairing failed export jobs. The IT manager is asked to make data "real time" without rebuilding the ERP, which nobody dares to touch.

This is the classic situation where change data capture, usually shortened to CDC, earns its place. Instead of asking the old application to send data, CDC reads the changes the database itself already records and turns them into a stream of events that other systems can consume within seconds. Debezium, an open-source CDC platform, has become one of the most widely used tools for this. This guide explains how CDC works, where Debezium fits, which patterns make it reliable and which mistakes turn a promising integration into an operational burden.

## Key Takeaways

- **Change data capture turns database changes into events** that other systems can consume in near real time, without changing the source application.
- **Log-based CDC reads the database transaction log**, which is more complete and less intrusive than polling tables with queries.
- **Debezium is an open-source CDC platform** with connectors for PostgreSQL, MySQL, SQL Server, Oracle, MongoDB and other databases, usually running on Kafka Connect.
- **The transactional outbox pattern** lets new services publish reliable domain events without dual writes.
- **Schema changes, snapshots, ordering and duplicates** must be designed for from the start; consumers should be idempotent.
- **CDC streams often contain personal data**, so retention, access control and deletion need the same care as the source database.
- **CDC is an integration and modernisation tool**, not a replacement for good APIs; use it where it fits.

## What Change Data Capture Is

Every transactional database keeps track of changes. When a row is inserted, updated or deleted, the database writes that change to a log before applying it, so it can recover after a crash and replicate to standby servers. Change data capture uses this mechanism, or a similar one, to publish each change to other systems. A downstream consumer receives an event saying, in effect, "order 4711 changed status from picking to shipped at this moment", together with the old and new values of the row.

The idea is not new. Databases have had replication features for decades, and data warehouses have long used incremental loads based on timestamps. What has changed is the ecosystem around it: streaming platforms such as Apache Kafka, standard connector frameworks and open-source CDC tools have made it practical for ordinary organisations to stream changes from operational databases into search indexes, caches, analytics platforms and new services.

There are two broad approaches to capturing changes.

| Approach | How it works | Strengths | Weaknesses |
| --- | --- | --- | --- |
| Query-based CDC | Periodically query tables for rows changed since the last run, using a timestamp or version column | Simple, works on almost any database | Misses deletes, adds load to the source, latency depends on polling interval, needs reliable change columns |
| Log-based CDC | Read the database transaction log or a change feed derived from it | Captures every insert, update and delete in order, low latency, little load on queries | Needs database configuration and privileges, more moving parts |
| Trigger-based CDC | Database triggers write changes to shadow tables | Works where logs are not accessible | Adds write overhead, triggers must be maintained, risk of slowing transactions |

Log-based CDC has become the preferred approach for most new integrations, because it sees every change, including deletes, in the order in which transactions committed, without requiring changes to the application.

## How Debezium Works

Debezium is an open-source project that provides log-based CDC connectors for a range of databases. Its documentation describes connectors for PostgreSQL, MySQL and MariaDB, SQL Server, Oracle, MongoDB, Db2 and others. Each connector reads the database's change mechanism and emits a structured change event for every row-level change.

Most deployments run Debezium connectors on Kafka Connect, the framework for moving data between Apache Kafka and other systems. Kafka Connect handles scaling, offset tracking and fault tolerance; the Debezium connector handles the database-specific details. Change events are written to Kafka topics, typically one topic per table, from where any number of consumers can read them independently. Debezium can also run as a standalone server that sends events to other messaging systems, or embedded as a library inside an application, which can be useful for smaller setups.

Each change event contains the state of the row before and after the change, the type of operation, metadata about the source such as the database, table and transaction position, and a timestamp. Because consumers receive both before and after states, they can compute what changed without querying the source database again.

### Database-Specific Mechanisms

The capture mechanism differs per database, and understanding it matters for operations.

- **PostgreSQL** uses logical decoding, the same foundation as its logical replication feature. The Debezium PostgreSQL connector reads changes through a replication slot. A slot retains write-ahead log on the server until the connector confirms it has processed it, which guarantees nothing is lost but also means that a stopped connector causes log files to accumulate on disk.
- **SQL Server** has a built-in change data capture feature that copies changes from the transaction log into change tables. The Debezium SQL Server connector reads those change tables. CDC must be enabled for the database and for each captured table, and the SQL Server Agent jobs that populate and clean up the change tables must run.
- **MySQL and MariaDB** expose changes through the binary log, which must be enabled in row-based format.
- **Oracle** offers several options, each with licensing and configuration considerations that should be checked with the database team early.

These details are where many CDC projects lose time, because they require database administrator involvement, changes to server configuration and sometimes maintenance windows.

## Snapshots and Initial Loads

When a CDC connector starts for the first time, downstream systems usually need the current state of the data, not only changes from now on. Debezium handles this with snapshots: it reads the existing rows of the captured tables and emits them as events before switching to streaming changes from the log. For large tables, an initial snapshot can take hours and put read load on the source.

Debezium supports incremental snapshots, which read tables in chunks while streaming continues, and ad hoc snapshots that can be triggered later, for example when a new table is added to the capture list. Planning the initial load, including when to run it and how consumers handle a large burst of events, is part of designing the integration.

## Delivery Guarantees, Ordering and Duplicates

CDC pipelines are distributed systems, and distributed systems have failure modes. A connector can restart after processing some events but before recording its offset, and it will then send those events again. Consumers can crash halfway through processing. Network partitions and rebalances happen.

In practice this means at-least-once delivery: every change is delivered, but some may be delivered more than once. Consumers must therefore be idempotent, which means that processing the same event twice gives the same result as processing it once. Common techniques include using the source primary key and the log position or transaction identifier to detect duplicates, and applying changes as upserts rather than blind inserts.

Ordering is guaranteed per Kafka partition. Debezium uses the primary key of the row as the message key by default, so all changes to one row land in the same partition and arrive in order. Changes to different rows, or to different tables, can arrive in a different order than they were committed. If a consumer needs a consistent view across tables, for example an order header and its order lines, it must handle that explicitly, for instance by using transaction metadata that Debezium can emit, or by designing events at a higher level with the outbox pattern.

## The Transactional Outbox Pattern

Raw table changes are low-level. A row change in an order table tells you a column changed, not that a business event happened. Exposing internal tables as public events also couples every consumer to the database schema of the source application: rename a column and downstream systems break.

The transactional outbox pattern addresses both problems. When a service handles a business operation, it writes its normal data changes and, in the same database transaction, inserts a record into an outbox table describing the domain event, such as "OrderShipped" with a well-defined payload. Because both writes happen in one transaction, the event is recorded if and only if the business change is committed. A CDC connector then reads the outbox table and publishes its records to the right topics.

This avoids the dual-write problem, where a service writes to its database and then separately publishes a message, and one of the two fails. Debezium provides an outbox event router transformation that routes outbox records to topics based on aggregate type and uses the aggregate identifier as message key. The outbox pattern is especially useful for new services and for legacy applications where you can add a small amount of code at the point where business operations complete.

## Schema Evolution

Databases change. Columns are added, renamed, retyped or dropped. In a CDC pipeline, each schema change affects every consumer. Without a plan, a seemingly harmless migration in the source system can break the web shop, the search index and the data warehouse at the same time.

Good practice includes:

- **Using a schema format and registry**, such as Avro, Protobuf or JSON Schema with a schema registry, so that event structure is explicit and compatibility can be checked automatically.
- **Agreeing compatibility rules**, for example that only backward-compatible changes such as adding optional fields are allowed without coordination.
- **Including schema changes in the release process** of the source application, with a checklist that asks which CDC consumers are affected.
- **Preferring outbox events for public contracts**, so that internal table changes do not leak to every consumer.

## Common Use Cases

| Use case | What CDC provides | Typical consumers |
| --- | --- | --- |
| Real-time stock and price updates | Immediate propagation of inventory and pricing changes | Web shop, marketplace connectors, mobile apps |
| Search index synchronisation | Changes flow into the search engine without batch reindexing | Elasticsearch, OpenSearch, database full-text search |
| Cache invalidation | Caches are updated or cleared when source data changes | Redis and application caches |
| Analytics and data warehouse loading | Incremental, low-latency loads without heavy exports | Data warehouse, lakehouse, streaming analytics |
| Legacy modernisation | New services receive data from the old system while it remains in operation | New microservices or modules built alongside the legacy application |
| Audit and history | A complete record of changes over time | Audit stores, compliance reporting |

The modernisation use case deserves special attention. In the Strangler Fig approach to replacing legacy systems, new functionality is built around the old system and gradually takes over. CDC allows the new components to stay in sync with data that the old system still owns, without modifying the old code. Over time, ownership of data moves to the new services, and the CDC streams can be reversed or retired.

## Operations and Monitoring

A CDC pipeline is a production system and needs to be operated like one. The most important signals to watch are:

- **Connector status and errors**: a failed task means changes are not flowing.
- **Lag**: the delay between a change being committed in the source and being processed by consumers.
- **Source-side retention**: for PostgreSQL, the size of retained write-ahead log for each replication slot; for SQL Server, the growth of change tables and the health of agent jobs.
- **Consumer lag on Kafka topics**, showing which downstream systems are falling behind.
- **Dead letter queues** for events that consumers could not process.

Runbooks should cover what to do when a connector stops for a long time, when the source database fails over to a replica, when a table must be resnapshotted and when a consumer needs to replay events from a specific point. Testing these scenarios before go-live, rather than during the first incident, saves a lot of stress.

Kafka itself also needs care: topic retention settings, partition counts, replication factors, broker capacity and upgrades. Organisations without Kafka experience often choose a managed service for the streaming platform, so that their team can focus on connectors and consumers.

## Security, Privacy and the GDPR

A CDC stream is a copy of your operational data, often including personal data such as names, addresses, email addresses and order histories. Everything that applies to the source database applies to the stream as well.

- **Least privilege**: the CDC user in the source database needs replication or change table access, but not broad write access.
- **Encryption** in transit between database, connectors, Kafka and consumers, and at rest where the data is stored.
- **Access control on topics**, so that a marketing analytics consumer cannot read payroll changes.
- **Filtering and masking**: Debezium can include or exclude tables and columns, and transformations can mask sensitive fields before they reach topics that do not need them.
- **Retention**: the GDPR principles of data minimisation and storage limitation apply. Topics should not keep personal data longer than needed, and compacted topics need a strategy for deletions.
- **Right to erasure**: when personal data is deleted in the source, the delete event should propagate to downstream copies, and long-retained topics or archives need a process to honour erasure requests.

Documenting CDC flows in the record of processing activities and data flow diagrams helps privacy officers understand where personal data travels.

## When CDC Is Not the Right Tool

CDC is powerful, but it is not a universal integration solution. It works best for propagating state changes from a system you cannot or do not want to change. It is less suitable when:

- Consumers need to trigger actions in the source system; that requires an API, not a change feed.
- The source schema is highly normalised and cryptic, so consumers would need to reconstruct business meaning from dozens of tables.
- Change volumes are tiny and latency requirements are relaxed; a simple scheduled export may be cheaper to run.
- The organisation has no capacity to operate streaming infrastructure and no managed alternative.

In many architectures, CDC complements APIs and events rather than replacing them: APIs for commands and queries, outbox events for business events and table-level CDC for data synchronisation and analytics.

## A Worked Example: Real-Time Stock for a Distributor

Return to the distribution company. Together with its database administrator, the team enables CDC on the SQL Server tables for stock levels, prices and order status, and deploys the Debezium SQL Server connector on a managed Kafka service. An initial snapshot loads current stock into a small inventory service that the web shop reads from. From then on, every stock change in the ERP reaches the web shop within seconds. Consumers apply changes as idempotent upserts keyed on product and warehouse. Customer tables are excluded from the topics consumed by the web shop, and personal fields are masked in the topics used for analytics. For new order events from the web shop, the team adds an outbox table to its new order service, so that the warehouse dashboard receives clear "OrderPlaced" and "OrderCancelled" events instead of raw table changes. Monitoring alerts when connector lag exceeds two minutes or when change tables grow unexpectedly. The nightly CSV exports are switched off one by one, and the data team stops spending Monday mornings on failed jobs.

## Common Mistakes

- Choosing query-based polling where deletes and ordering matter.
- Forgetting that a stopped PostgreSQL connector makes write-ahead log accumulate until the disk fills.
- Exposing raw internal tables as public event contracts for many teams.
- Building consumers that are not idempotent and break on duplicate events.
- Ignoring schema changes in the source application's release process.
- Streaming every table and column, including personal data nobody downstream needs.
- No monitoring of lag, connector status and dead letter queues.
- Running a large initial snapshot during business hours without informing the database team.
- Treating CDC as a replacement for APIs when consumers really need to trigger actions.

## How Manifera Builds Real-Time Data Integrations

Manifera designs and builds data integrations that connect legacy and modern systems: change data capture with Debezium, outbox-based domain events, streaming pipelines on Kafka and managed alternatives, idempotent consumers, schema governance and monitoring. We work with your database administrators and data team to choose the right capture method for each source, and we plan modernisation paths in which new services grow alongside your existing systems. Our engineers in Ho Chi Minh City build, test and operate these pipelines, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: IT manager) Do we need to change our legacy application to use CDC?

Usually not. Log-based CDC reads the database's own change mechanism, so the application code stays as it is. You do need database configuration, such as enabling CDC or logical decoding, and a database user with the right privileges.

### (Scenario: CTO) Do we need Kafka to use Debezium?

Kafka Connect is the most common runtime, but Debezium can also run as a standalone server that sends events to other messaging systems, or embedded in an application. For production workloads with several consumers, a streaming platform such as Kafka, possibly as a managed service, is usually the most robust choice.

### (Scenario: Data engineer) How do we handle duplicate events?

Assume at-least-once delivery and make consumers idempotent. Use primary keys and source positions to detect duplicates, and apply changes as upserts so that processing an event twice gives the same result.

### (Scenario: Privacy officer) Is a CDC stream subject to the GDPR?

Yes. If it contains personal data, the stream is a processing activity like any other. Apply data minimisation, access control, encryption and retention limits, and make sure deletions in the source reach downstream copies.

### (Scenario: E-commerce manager) Will real-time stock data improve our web shop?

It usually reduces overselling and cancellations, because customers see current availability. CEO Herre Roelevink notes that accurate, up-to-date product and availability data also helps search engines and AI shopping assistants present your products correctly.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: IT manager) Do we need to change our legacy application to use CDC?", "acceptedAnswer": {"@type": "Answer", "text": "Usually not; log-based CDC reads the database change log, though database configuration is needed."}},
    {"@type": "Question", "name": "(Scenario: CTO) Do we need Kafka to use Debezium?", "acceptedAnswer": {"@type": "Answer", "text": "Kafka is the most common runtime, but Debezium Server and embedded mode are alternatives."}},
    {"@type": "Question", "name": "(Scenario: Data engineer) How do we handle duplicate events?", "acceptedAnswer": {"@type": "Answer", "text": "Make consumers idempotent and apply changes as upserts keyed on primary keys and source positions."}},
    {"@type": "Question", "name": "(Scenario: Privacy officer) Is a CDC stream subject to the GDPR?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; minimisation, access control, encryption, retention and deletion propagation apply."}},
    {"@type": "Question", "name": "(Scenario: E-commerce manager) Will real-time stock data improve our web shop?", "acceptedAnswer": {"@type": "Answer", "text": "Usually yes; current availability reduces overselling and improves how products are presented."}}
  ]
}
</script>
