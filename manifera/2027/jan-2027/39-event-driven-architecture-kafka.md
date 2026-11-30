---
title: "Event-Driven Architecture With Kafka: When a Mid-Sized Company Really Needs It"
keywords: "event-driven architecture with kafka, apache kafka consulting, event driven architecture, kafka vs rabbitmq, outbox pattern"
buyer_stage: "Consideration"
target_persona: "CTO / Software Architect"
---

# Event-Driven Architecture With Kafka: When a Mid-Sized Company Really Needs It

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Event-Driven Architecture With Kafka: When a Mid-Sized Company Really Needs It",
  "description": "A practical guide for mid-sized companies considering event-driven architecture with Apache Kafka: what event-driven means, Kafka's core concepts, signals that you need it and signs that you do not, alternatives such as RabbitMQ and cloud queues, event design and schemas, the outbox pattern, ordering and idempotency, consumer design, operations and managed services, monitoring, security and GDPR, costs, a phased adoption path and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-01-20",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/event-driven-architecture-kafka"},
  "citation": [
    {"@type": "CreativeWork", "name": "Apache Kafka documentation", "url": "https://kafka.apache.org/documentation/"},
    {"@type": "CreativeWork", "name": "Martin Fowler: What do you mean by Event-Driven?", "url": "https://martinfowler.com/articles/201701-event-driven.html"},
    {"@type": "CreativeWork", "name": "microservices.io: Transactional outbox pattern", "url": "https://microservices.io/patterns/data/transactional-outbox.html"},
    {"@type": "CreativeWork", "name": "CloudEvents specification", "url": "https://cloudevents.io/"}
  ]
}
</script>

Event-driven architecture is often presented as the modern way to build systems: services publish events, other services react, everything is decoupled and scalable. Apache Kafka, the distributed event streaming platform, is the best-known technology behind it, used by large companies to process enormous volumes of data in real time. It is natural for a CTO of a mid-sized company to wonder whether their platform should move in this direction too.

The honest answer is: sometimes. Event-driven architecture with Kafka solves real problems, but it also introduces complexity in design, operations and debugging. This guide explains what event-driven architecture means, when Kafka is the right tool, when simpler options are better and how to adopt it without creating a distributed mess.

## Key Takeaways

- **Event-driven architecture means systems communicate by publishing and reacting to events**, rather than calling each other directly.
- **Kafka is a durable, replayable event log**, strong for high throughput, multiple consumers and data streaming.
- **Signals you may need it**: many systems reacting to the same events, high volumes, real-time data pipelines or the need to replay history.
- **Signals you may not**: a single application, modest volumes and simple background jobs, where a queue or database is enough.
- **Design events carefully**: clear names, schemas, versioning and ownership.
- **Use the outbox pattern and idempotent consumers** to avoid lost or duplicated effects.
- **Consider managed Kafka services** to reduce operational burden.

## What Event-Driven Means

Martin Fowler's article "What do you mean by Event-Driven?" distinguishes several patterns that are often mixed up:

- **Event notification**: a service announces that something happened, such as "order placed", and others decide what to do.
- **Event-carried state transfer**: events contain enough data for consumers to keep their own copy, reducing calls back to the source.
- **Event sourcing**: the state of an entity is stored as a sequence of events, from which current state is derived.
- **CQRS**: separating write and read models, often combined with events.

Most mid-sized companies benefit from event notification and event-carried state transfer. Event sourcing and CQRS are powerful but add significant complexity and should be adopted only where their benefits are clear, such as audit-heavy domains.

## Kafka's Core Concepts

Apache Kafka stores events in topics, which are append-only logs split into partitions for parallelism. Producers write events to topics; consumers read them at their own pace, tracking their position with offsets. Consumer groups allow multiple instances of a service to share the work. Events are retained for a configured period or size, or compacted to keep the latest value per key, which allows new consumers to read history and existing consumers to replay events after a bug fix.

Since Kafka 4.0, released in 2025, clusters run in KRaft mode without the separate ZooKeeper coordination service, which simplifies operations. Kafka Connect provides connectors to databases, storage and SaaS systems, and stream processing libraries such as Kafka Streams allow transformations and aggregations on event streams.

## Signals That You Need Event-Driven Architecture

Consider an event-driven approach with Kafka when several of these apply:

- **Many systems react to the same business events**: an order must update stock, trigger invoicing, notify the warehouse, feed analytics and inform the customer portal.
- **Point-to-point integrations are multiplying**, creating fragile chains of synchronous calls.
- **High event volumes**, such as IoT telemetry, clickstreams or transaction streams.
- **Real-time data pipelines** to analytics, search or machine learning systems.
- **Need for replay**: rebuilding a read model, backfilling a new service or recovering after a consumer bug.
- **Independent teams** that should be able to add consumers without changing producers.

In these situations, an event backbone reduces coupling and makes the architecture easier to extend.

## Signals That You Probably Do Not

Kafka is likely overkill when:

- **You have one main application** and a few background jobs.
- **Volumes are modest**, such as thousands of events per day.
- **Only one consumer** needs each message.
- **Your team lacks operational capacity** for a distributed platform.
- **The real problem is a slow synchronous call**, which a simple job queue would solve.

For these cases, a job queue in the database or a lightweight broker gives most of the benefits with far less complexity.

## Alternatives to Kafka

| Option | Strengths | Typical use |
| --- | --- | --- |
| Database-backed job queues | Simple, transactional with application data | Background jobs in a single application |
| RabbitMQ | Flexible routing, mature, easy to start | Task queues, request-reply, moderate volumes |
| Cloud queues and topics, such as Amazon SQS and SNS or Azure Service Bus | Fully managed, pay per use | Integration between cloud services |
| Redis Streams | Lightweight streams with existing Redis | Small-scale event streams |
| Apache Kafka | High throughput, retention, replay, many consumers, ecosystem | Event backbone, data streaming, analytics pipelines |

The choice depends on volume, retention needs, number of consumers and operational capacity. Many companies start with a managed queue and adopt Kafka when event volumes and consumers grow.

## Designing Events

Events are contracts between teams. Good event design includes:

- **Clear names in business language**, in the past tense: "OrderPlaced", "InvoicePaid", "ShipmentDelivered".
- **A defined schema**, using formats such as Avro, Protobuf or JSON Schema, stored in a schema registry.
- **Metadata**: event identifier, type, source, timestamp and correlation identifiers; the CloudEvents specification offers a common structure.
- **Appropriate payload size**: enough data for typical consumers, without dumping entire database rows.
- **Versioning rules**: additive changes are compatible; breaking changes require a new event type or version.
- **Ownership**: each event type has a producing team responsible for its meaning and quality.

Avoid publishing internal database changes as "events" without design; consumers then depend on your internal schema.

## The Outbox Pattern

A classic problem: a service updates its database and publishes an event. If the database commit succeeds but publishing fails, or the reverse, systems become inconsistent. The transactional outbox pattern solves this: the service writes the event to an outbox table in the same database transaction as the business change, and a separate process reads the outbox and publishes to Kafka. Change data capture tools, such as Debezium with Kafka Connect, can publish outbox entries reliably. This guarantees that every committed change produces its event, at least once.

## Ordering, Delivery Guarantees and Idempotency

Kafka guarantees order within a partition, not across a topic. Choose partition keys so that related events, such as all events for one order, go to the same partition. Delivery is typically at least once, meaning consumers may see duplicates after failures or rebalances. Consumers must therefore be idempotent: processing the same event twice must have the same effect as processing it once, for example by tracking processed event identifiers or using upserts. Kafka offers exactly-once semantics for certain processing patterns within Kafka, but end-to-end effects in external systems still require idempotent design.

## Consumer Design

Well-designed consumers:

- **Handle failures gracefully**, with retries and backoff for temporary errors.
- **Use dead-letter topics** for events that cannot be processed, with alerting and tools to inspect and replay them.
- **Process events in bounded time**, so consumer groups do not rebalance constantly.
- **Commit offsets after processing**, not before, to avoid losing events.
- **Are observable**, exposing lag, error rates and processing times.

Document what each consumer does with each event type, so the impact of changes is visible.

## Operating Kafka

Running Kafka yourself requires expertise in cluster sizing, partition planning, replication, upgrades, security configuration and monitoring. For most mid-sized companies, a managed service is the sensible choice. Options include Amazon MSK, Confluent Cloud, Aiven for Apache Kafka and other providers, several of which offer EU regions. Managed services handle broker operations and upgrades, while your team focuses on topics, schemas, producers and consumers. Compare pricing models carefully, because costs depend on throughput, storage, partitions and network traffic.

## Monitoring and Observability

Event-driven systems are harder to debug than synchronous calls, because a business process spans several services and time. Monitor:

- **Consumer lag** per group and topic, the most important health indicator.
- **Throughput and error rates** for producers and consumers.
- **Dead-letter topic volumes.**
- **End-to-end latency** for critical flows, such as from order placed to warehouse notified.

Use correlation identifiers in events and distributed tracing, for example with OpenTelemetry, to follow a business transaction across services.

## Security and GDPR

Secure Kafka with encryption in transit, authentication of clients and access control lists per topic. Events often contain personal data, which raises GDPR questions:

- **Minimise personal data** in events; reference identifiers where possible.
- **Define retention** per topic in line with data protection requirements.
- **Plan for erasure requests**: data in immutable logs is hard to delete. Techniques include short retention, compacted topics where a deletion marker removes the value, or encrypting personal data with per-person keys that can be destroyed.
- **Choose EU regions** for managed services processing EU personal data.

## Costs

Costs include the platform, whether managed or self-hosted, development effort for event design and consumers, monitoring and the learning curve. Benefits include reduced integration coupling, easier extension with new consumers and real-time data. For mid-sized companies, the business case is strongest when several systems and teams benefit from the same events.

## Testing Event-Driven Systems

Testing asynchronous systems requires different techniques than testing request-response APIs. At the unit level, test event handlers as pure functions where possible: given an event and current state, assert the resulting state and emitted events. At the integration level, run Kafka in containers, for example with Testcontainers, so tests produce and consume real events against a real broker. Contract tests verify that producers emit events matching the registered schema and that consumers can process every version they claim to support. For end-to-end scenarios, such as an order flowing through stock, invoicing and notification services, use correlation identifiers to wait for and assert outcomes, rather than fixed sleeps. Finally, test failure scenarios deliberately: consumer crashes mid-batch, duplicate events, out-of-order events across partitions and poison messages that always fail. Systems that pass these tests are far more robust in production.

## Organisational Impact

Event-driven architecture changes how teams collaborate. Producers no longer know all their consumers, which is the point, but it means event contracts must be documented and discoverable. Many organisations create an event catalogue listing event types, schemas, owners, producers and known consumers, generated from the schema registry where possible. Agree on how breaking changes are announced, how long old versions are supported and who decides on new shared events. Without this governance, the decoupling that events provide at the technical level becomes confusion at the organisational level.

## Integrating Legacy Systems

Older systems, such as an ERP that cannot publish events, can still participate. Change data capture reads the database transaction log and turns changes into events without modifying the application. Kafka Connect offers connectors for many databases and SaaS platforms. Treat these technical change events as raw input, and transform them into well-designed business events before other teams depend on them.

## A Phased Adoption Path

1. **Identify a domain** with clear events and multiple consumers, such as order lifecycle.
2. **Define events and schemas** with producer and consumer teams.
3. **Implement the outbox pattern** in the producing service.
4. **Start with a managed Kafka service** in an EU region.
5. **Build one or two consumers**, with idempotency, dead-letter handling and monitoring.
6. **Measure and learn**, then add more events and consumers gradually.
7. **Establish governance**: schema registry, naming conventions, ownership and documentation.

Avoid converting all integrations at once; let the backbone grow where it adds value.

## Common Mistakes

- Adopting Kafka for a single application with simple background jobs.
- Publishing raw database changes as public events without design.
- Ignoring duplicates and assuming exactly-once delivery everywhere.
- Missing schema management, causing consumers to break on changes.
- Storing personal data in long-retention topics without an erasure strategy.
- Running self-managed clusters without the necessary expertise.

## How Manifera Helps With Event-Driven Architecture With Kafka

Manifera designs integration and event-driven architectures for European companies, choosing between job queues, cloud messaging and Kafka based on real needs. Since 2014 we have delivered more than 160 projects for over 120 clients, including ERP, e-commerce and logistics integrations. We design events and schemas, implement outbox patterns and idempotent consumers, set up managed Kafka services in EU regions and build monitoring. Our team at Herengracht 420 in Amsterdam coordinates the work with engineers at our development centre in Ho Chi Minh City. See our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO of a growing company) Do we need Kafka to scale?

Not necessarily. Many systems scale well with databases, caches and simple queues. Kafka becomes valuable when many systems react to the same events, volumes are high or replay is needed.

### (Scenario: Architect comparing brokers) Should we choose Kafka or RabbitMQ?

RabbitMQ suits task queues and flexible routing at moderate volumes. Kafka suits high-throughput event streams, multiple independent consumers and retention with replay.

### (Scenario: Developer worried about consistency) How do we avoid losing events when the database and Kafka disagree?

Use the transactional outbox pattern: write events to an outbox table in the same transaction as the business change, then publish them reliably.

### (Scenario: Privacy officer reviewing events) How do we handle GDPR erasure in Kafka?

Minimise personal data in events, set appropriate retention, use compaction or per-person encryption keys and document the approach.

### (Scenario: Marketing manager interested in AI visibility) Can event-driven systems improve our customer experience and visibility?

Real-time updates to portals, stock information and order status improve customer experience. CEO Herre Roelevink notes that accurate, up-to-date public information, such as availability and delivery times, also helps search engines and AI answer engines present your offering correctly.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO of a growing company) Do we need Kafka to scale?", "acceptedAnswer": {"@type": "Answer", "text": "Not necessarily; it helps when many systems react to events or volumes are high."}},
    {"@type": "Question", "name": "(Scenario: Architect comparing brokers) Should we choose Kafka or RabbitMQ?", "acceptedAnswer": {"@type": "Answer", "text": "RabbitMQ for task queues; Kafka for high-throughput streams with replay."}},
    {"@type": "Question", "name": "(Scenario: Developer worried about consistency) How do we avoid losing events when the database and Kafka disagree?", "acceptedAnswer": {"@type": "Answer", "text": "Use the transactional outbox pattern."}},
    {"@type": "Question", "name": "(Scenario: Privacy officer reviewing events) How do we handle GDPR erasure in Kafka?", "acceptedAnswer": {"@type": "Answer", "text": "Minimise personal data, set retention, use compaction or per-person keys."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager interested in AI visibility) Can event-driven systems improve our customer experience and visibility?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, through real-time accurate information for customers and answer engines."}}
  ]
}
</script>
