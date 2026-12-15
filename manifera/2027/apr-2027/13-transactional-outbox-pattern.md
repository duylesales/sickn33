---
title: "The Transactional Outbox Pattern: Reliable Events Without Distributed Transactions"
keywords: "transactional outbox pattern, outbox pattern, reliable event publishing, change data capture outbox, debezium outbox"
buyer_stage: "Consideration"
target_persona: "Software Architect / Lead Developer Building Event-Driven Systems"
---

# The Transactional Outbox Pattern: Reliable Events Without Distributed Transactions

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "The Transactional Outbox Pattern: Reliable Events Without Distributed Transactions",
  "description": "A practical guide to the transactional outbox pattern: the dual-write problem between a database and a message broker, why two-phase commit is rarely an option, how the outbox table and message relay work, polling publisher versus transaction log tailing with Debezium, ordering, idempotent consumers, outbox table design, cleanup, monitoring, testing and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-04-07",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/transactional-outbox-pattern"},
  "about": [{"@type": "Thing", "name": "Transactional outbox"}, {"@type": "Thing", "name": "Event-driven architecture"}, {"@type": "Thing", "name": "Change data capture"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Pattern: Transactional outbox", "url": "https://microservices.io/patterns/data/transactional-outbox.html"},
    {"@type": "CreativeWork", "name": "Debezium Outbox Event Router", "url": "https://debezium.io/documentation/reference/stable/transformations/outbox-event-router.html"},
    {"@type": "CreativeWork", "name": "Pattern: Saga", "url": "https://microservices.io/patterns/data/saga.html"},
    {"@type": "CreativeWork", "name": "Apache Kafka introduction", "url": "https://kafka.apache.org/intro"}
  ]
}
</script>

A Dutch subscription platform for meal boxes splits its monolith into services. When a customer changes a subscription, the subscription service updates its database and publishes an event so the planning, invoicing and email services can react. In testing everything works. In production, a few times a week, a subscription change is saved but the planning service never hears about it, and boxes are packed for customers who paused their subscription. Occasionally the opposite happens: an event is published for a change that was rolled back. The team has run into the dual-write problem, and the standard solution is the transactional outbox pattern.

This guide explains why updating a database and publishing a message is harder than it looks, how the outbox pattern solves it, the implementation options and the operational details that make it reliable in production.

## Key Takeaways

- **The dual-write problem**: a service that updates its database and sends a message to a broker cannot do both atomically without distributed transactions.
- **Two-phase commit is rarely an option**: as microservices.io notes, the database or broker may not support it, and it couples the service to both.
- **The outbox pattern stores messages in the database in the same transaction** as the business change; a separate message relay publishes them.
- **Messages are sent if and only if the transaction commits**, and in the order the service produced them.
- **The relay may publish a message more than once**, so consumers must be idempotent.
- **Two relay implementations exist**: polling the outbox table, or tailing the transaction log, for example with Debezium.
- **Operational details matter**: outbox cleanup, monitoring of relay lag, ordering per aggregate and schema evolution of events.

## The Dual-Write Problem

A typical command in an event-driven system does two things: change business data and notify others. Consider the naive implementations:

- **Publish inside the transaction**: the message is sent before the commit. If the transaction rolls back, consumers have already received an event for a change that never happened.
- **Publish after the commit**: the commit succeeds, then the service crashes, loses its connection to the broker or times out before publishing. The change exists but nobody is notified.

Microservices.io describes exactly this: sending a message in the middle of a transaction is not reliable because there is no guarantee the transaction commits, and sending after committing offers no guarantee the service will not crash first. Retrying helps with transient broker errors but not with crashes.

## Why Not Two-Phase Commit?

Distributed transactions using two-phase commit (2PC) could in theory make the database update and message send atomic. In practice microservices.io lists the forces against it: the database or the broker might not support 2PC, and even if they do, coupling a service to both through a distributed transaction is often undesirable. 2PC also reduces availability, because all participants must be available for a transaction to complete.

## How the Outbox Pattern Works

The solution described by microservices.io is for the service to store the message in the database as part of the same transaction that updates the business entities. A separate process then sends the stored messages to the message broker. The participants are:

| Participant | Role |
|---|---|
| Sender | The service that changes data and produces messages |
| Database | Stores business entities and the outbox |
| Message outbox | A table in a relational database, or a property of each record in a NoSQL database |
| Message relay | Reads the outbox and publishes messages to the broker |

Because the business change and the outbox record are written in one local transaction, they either both commit or both roll back. The relay then publishes from the outbox, retrying until it succeeds.

The benefits listed are that 2PC is not used, messages are guaranteed to be sent if and only if the database transaction commits, and messages are sent in the order the application produced them.

## The Catch: At-Least-Once Delivery

The relay might publish a message more than once, for example when it crashes after publishing but before recording that it did so. After restarting, it publishes the message again. Microservices.io therefore notes that consumers must be idempotent, perhaps by tracking the IDs of messages already processed, and points out that this is usually needed anyway because brokers themselves can deliver messages more than once.

Idempotency techniques include:

- Storing processed message IDs and skipping duplicates, in the same transaction as the consumer's own changes.
- Designing operations to be naturally idempotent, such as setting a status rather than incrementing a counter.
- Using version numbers on aggregates so older or repeated events are ignored.

## Relay Option 1: Polling Publisher

The simplest relay periodically queries the outbox table for unpublished messages, publishes them in order and marks them as published or deletes them.

Advantages: easy to understand and implement, works with any relational database, no extra infrastructure.

Disadvantages: polling adds database load and latency; with multiple relay instances you need locking or partitioning to avoid duplicate work and preserve order; high volumes require careful indexing.

A polling publisher is often the right starting point for moderate volumes.

## Relay Option 2: Transaction Log Tailing

The alternative is to read the database's transaction log using change data capture. Every insert into the outbox table appears in the log and is turned into a message. Debezium is a widely used open source platform for this. Its documentation describes implementing the outbox pattern by configuring a Debezium connector to capture changes in an outbox table and applying the outbox event router single message transformation, which turns raw change events into clean messages. In Debezium's example, an outbox row with an aggregate type of Order and an aggregate ID produces a message on a topic named after the aggregate type, keyed by the aggregate ID, with the payload as message value.

Advantages: low latency, no polling load, ordering follows the commit order in the log.

Disadvantages: more infrastructure, typically Kafka Connect and Debezium, and operational knowledge of change data capture. The Debezium documentation also notes that a connector should capture changes only from outbox tables when the outbox transformation is applied, and that multiple outbox tables must share the same structure.

## Designing the Outbox Table

A practical outbox table includes:

| Column | Purpose |
|---|---|
| id | Unique message ID, used by consumers for deduplication |
| aggregate_type | Type of business entity, often used for routing to a topic |
| aggregate_id | Entity identifier, used as message key to preserve order per entity |
| event_type | Name of the event, such as SubscriptionPaused |
| payload | The event body, typically JSON |
| created_at | Timestamp for ordering and monitoring |
| published_at | For polling publishers, marks published messages |
| headers or metadata | Correlation IDs, trace context, schema version |

The Debezium example uses id, aggregatetype, aggregateid and payload fields, which maps well to this design.

## Ordering

Microservices.io stresses that messages must be published in the order the service produced them, and that ordering must hold across service instances updating the same aggregate. In practice:

- Use the aggregate ID as the message key, so brokers such as Kafka keep all events for one entity in one partition, where order is preserved.
- Do not guarantee global ordering across all entities; it is rarely needed and expensive.
- With polling publishers, publish in commit order per aggregate and avoid parallel relays processing the same aggregate.

## Event Design

The outbox is a good moment to think about event design:

- **Domain events with meaning**: SubscriptionPaused rather than SubscriptionRowUpdated.
- **Enough data for consumers**, but not the entire internal model; the outbox decouples internal schema from published contracts.
- **Versioning**: include a schema version and evolve events in a backward-compatible way.
- **Metadata**: correlation and causation IDs and trace context help debugging across services.

## The Outbox With Document and NoSQL Databases

Microservices.io notes that in a NoSQL database the outbox can be a property of each database record, such as a document or item, rather than a separate table. This matters because many document databases only guarantee atomic writes within a single document. Storing pending events inside the document that changes keeps the business change and the message atomic. The relay then reads pending events, for example through the database's change stream, publishes them and removes them from the document. The Debezium documentation notes that its standard outbox event router is not compatible with its MongoDB connector and that MongoDB users have a dedicated MongoDB outbox event router, which shows that the implementation details differ per database even though the principle is the same.

## Privacy and Security of Events

Events often contain personal data: customer names, addresses or order contents. Because events are copied to brokers, consumers and sometimes long-term storage, they multiply the places where personal data lives. Under the GDPR this affects retention, access and erasure requests. Good practices:

- Publish identifiers and the minimum data consumers need, and let consumers fetch details through APIs when necessary.
- Set retention periods on topics and outbox tables that match the purpose.
- Restrict access to topics by service, with authentication and authorisation on the broker.
- Encrypt traffic between services and the broker.
- Avoid putting secrets or tokens in event payloads or headers.

Deciding this during event design is far cheaper than cleaning up personal data that has already spread across systems.

## Cleanup and Retention

Outbox tables grow continuously. Delete or archive published messages after a retention period that allows troubleshooting and replays. With log tailing, some teams delete the outbox row in the same transaction right after inserting it, because the insert is already in the log; others keep rows briefly for diagnostics. Whatever you choose, make cleanup automatic and monitored, or the outbox becomes a performance problem.

## Monitoring

Operate the relay like any critical component:

- **Relay lag**: age of the oldest unpublished message, and the number of pending messages.
- **Error rates**: failed publish attempts and their causes.
- **Throughput**: messages per second, compared with normal patterns.
- **Consumer health**: duplicates detected, processing failures and dead-letter queues.

An alert on relay lag catches most problems before customers notice.

## Testing the Outbox

Test the failure cases explicitly:

- Roll back a transaction and confirm no message is published.
- Kill the relay after publishing but before marking messages, and confirm consumers handle the duplicate.
- Stop the broker for a while and confirm messages are delivered in order when it returns.
- Run concurrent updates on the same aggregate and verify ordering.

These tests are the difference between believing the system is reliable and knowing it.

## Alternatives and Related Patterns

The outbox is not the only answer. Microservices.io mentions event sourcing as an alternative, where the stored events are the source of truth. Some teams use database-specific features or frameworks that implement transactional messaging. The outbox is also a building block of the saga pattern, where services coordinate long-running business transactions through messages, and of domain event publishing in general.

## When You Need the Outbox

You need an outbox, or an equivalent mechanism, when:

- A service changes data and must reliably notify other services.
- Lost or phantom events lead to business errors, as in the meal box example.
- You cannot or do not want to use distributed transactions.

You may not need it for best-effort notifications where an occasional lost message is acceptable, such as analytics events with no business consequences.

## Implementation Effort and Frameworks

Implementing a basic outbox is a matter of days, not months, but production readiness takes longer: relay robustness, monitoring, cleanup, idempotent consumers and tests. Many frameworks and libraries implement the pattern for specific stacks, for example the Eventuate Tram framework mentioned by microservices.io. Using an established implementation reduces risk, but understand the underlying mechanics so you can operate and troubleshoot it. For teams already running Kafka, Debezium-based log tailing is often the natural choice; teams without streaming infrastructure usually start with a polling publisher.

## Migrating Existing Services to the Outbox

If services already publish events directly, introduce the outbox gradually. Start with the events where loss or phantom publication causes the most business damage. Replace direct publishing in the command handler with an insert into the outbox table in the same transaction, deploy the relay and run both mechanisms side by side only if consumers can deduplicate. Then remove direct publishing. Make sure consumers are idempotent before switching, because the outbox introduces at-least-once delivery where teams may previously have assumed at-most-once behaviour.

## A Worked Example: Paused Subscriptions

Return to the meal box platform. The subscription service now writes a SubscriptionPaused event to its outbox table in the same transaction as the subscription update. Because the company already runs Kafka, the team uses Debezium with the outbox event router, routing events to topics by aggregate type and keying them by subscription ID. The planning, invoicing and email services store processed event IDs to ignore duplicates. Relay lag is monitored with an alert after one minute. Since the change, every committed subscription change reaches planning, no events are published for rolled-back changes and the weekly packing errors have stopped.

## Common Mistakes

- Publishing to the broker inside or after the transaction and hoping for the best.
- Assuming exactly-once delivery and building non-idempotent consumers.
- Using random message keys, losing ordering per entity.
- Letting the outbox table grow without cleanup.
- Exposing internal database structures as event payloads.
- Running the relay without monitoring.
- Testing only the happy path.

## How Manifera Builds Event-Driven Systems

Manifera designs and builds event-driven systems with reliable messaging: outbox implementations with polling or change data capture, Kafka and RabbitMQ integrations, idempotent consumers, event design and monitoring, for both new products and monoliths being split into services. Our engineers in Ho Chi Minh City build and operate these systems, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Architect) Why can't we just publish the event after committing?

Because the service can crash between commit and publish, and the event is lost. The outbox stores the event in the same transaction.

### (Scenario: Developer) Does the outbox guarantee exactly-once delivery?

No. The relay may publish a message more than once, so consumers must be idempotent.

### (Scenario: Tech lead) Polling or Debezium?

Polling is simpler and fine for moderate volumes; log tailing with Debezium gives lower latency and fits teams already running Kafka.

### (Scenario: DBA) Will the outbox table slow down our database?

Not if it is indexed correctly and cleaned up automatically. Monitor its size and relay lag.

### (Scenario: Product owner) Do all events need an outbox?

No. Use it where lost or phantom events cause business errors; best-effort analytics events may not need it.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Architect) Why can't we just publish the event after committing?", "acceptedAnswer": {"@type": "Answer", "text": "A crash between commit and publish loses the event; the outbox avoids that."}},
    {"@type": "Question", "name": "(Scenario: Developer) Does the outbox guarantee exactly-once delivery?", "acceptedAnswer": {"@type": "Answer", "text": "No; consumers must be idempotent."}},
    {"@type": "Question", "name": "(Scenario: Tech lead) Polling or Debezium?", "acceptedAnswer": {"@type": "Answer", "text": "Polling for simplicity; Debezium for low latency with Kafka."}},
    {"@type": "Question", "name": "(Scenario: DBA) Will the outbox table slow down our database?", "acceptedAnswer": {"@type": "Answer", "text": "Not with proper indexing and automatic cleanup."}},
    {"@type": "Question", "name": "(Scenario: Product owner) Do all events need an outbox?", "acceptedAnswer": {"@type": "Answer", "text": "No; use it where lost events cause business errors."}}
  ]
}
</script>
