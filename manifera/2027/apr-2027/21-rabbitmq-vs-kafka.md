---
title: "RabbitMQ vs Kafka: Choosing the Right Messaging Platform for Your Architecture"
keywords: "rabbitmq vs kafka, message broker comparison, event streaming platform, message queue vs event log, rabbitmq streams"
buyer_stage: "Consideration"
target_persona: "Software Architect / CTO Choosing Messaging Infrastructure for Services and Integrations"
---

# RabbitMQ vs Kafka: Choosing the Right Messaging Platform for Your Architecture

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "RabbitMQ vs Kafka: Choosing the Right Messaging Platform for Your Architecture",
  "description": "A practical comparison of RabbitMQ vs Kafka: queues versus event logs, destructive versus non-destructive consumption, Kafka topics, partitions, retention and replication, RabbitMQ queues, exchanges, quorum queues and streams, ordering, delivery guarantees, routing, replay, throughput, operations, typical use cases, combining both and how to decide.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-04-11",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/rabbitmq-vs-kafka"},
  "about": [{"@type": "Thing", "name": "RabbitMQ"}, {"@type": "Thing", "name": "Apache Kafka"}, {"@type": "Thing", "name": "Messaging"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Apache Kafka: Introduction", "url": "https://kafka.apache.org/intro"},
    {"@type": "CreativeWork", "name": "RabbitMQ: Queues", "url": "https://www.rabbitmq.com/docs/queues"},
    {"@type": "CreativeWork", "name": "RabbitMQ: Streams", "url": "https://www.rabbitmq.com/docs/streams"},
    {"@type": "CreativeWork", "name": "Pattern: Transactional outbox", "url": "https://microservices.io/patterns/data/transactional-outbox.html"}
  ]
}
</script>

A Dutch logistics platform connects shippers, carriers and warehouses. It processes shipment updates, label requests, invoicing jobs and tracking events from thousands of vehicles. Some of these are tasks that one worker must handle exactly once, such as generating a label. Others are facts that many systems need, such as "parcel delivered", which tracking, invoicing, customer notifications and analytics all consume, sometimes days later. The architecture team is debating whether to standardise on RabbitMQ, which some teams already use, or Kafka, which the data team wants.

RabbitMQ and Apache Kafka are the two most widely used open source messaging platforms, and they are frequently compared as if they were interchangeable. They are not. RabbitMQ is at heart a message broker built around queues; Kafka is an event streaming platform built around a durable log. Both have evolved towards each other, but their core models still determine where each fits best. This guide explains the differences and how to choose.

## Key Takeaways

- **RabbitMQ queues deliver messages to consumers and remove them once processed**; Kafka stores events durably and consumers read them as often as needed.
- **Kafka describes itself as an event streaming platform** for publishing, storing and processing streams of events.
- **Kafka keeps order per partition**: events with the same key go to the same partition and are read in the order written.
- **RabbitMQ shines at task distribution and flexible routing**, with exchanges, per-message acknowledgements and features like priorities and dead lettering.
- **RabbitMQ Streams add a log-based option to RabbitMQ**, with non-destructive consumption and replay, as a complement to queues.
- **Kafka shines at high-volume event streams, replay and feeding many consumers**, including data platforms.
- **Many architectures use both**: queues for work, logs for facts.

## Two Different Models: Queue and Log

The RabbitMQ documentation defines a queue as an ordered collection of messages, enqueued at the tail and dequeued from the head in first-in, first-out manner. When a consumer has processed a message and acknowledged it, the message is removed. The RabbitMQ Streams documentation calls this the destructive consume behaviour of queues: once consumed, messages cannot be re-read.

Kafka works differently. Its documentation explains that events are organised and durably stored in topics, and that unlike traditional messaging systems, events are not deleted after consumption. Retention is configured per topic, after which old events are discarded. Consumers track their own position and can re-read events.

| Aspect | Queue (RabbitMQ classic and quorum queues) | Log (Kafka, RabbitMQ Streams) |
|---|---|---|
| After consumption | Message removed | Event stays until retention expires |
| Multiple consumers of same message | One queue per consumer group, via exchanges | Any number of consumers read the same log |
| Replay | Not possible once consumed | Consumers can rewind |
| Typical use | Tasks, commands, work distribution | Events, facts, streams, data integration |
| Backlog behaviour | Optimised to stay near empty | Designed to store large volumes |

## How Kafka Works

Kafka's introduction describes three key capabilities: publishing and subscribing to streams of events, storing streams durably and reliably for as long as you want, and processing streams as they occur or retrospectively, all in a distributed, scalable, fault-tolerant and secure manner.

Core concepts from the documentation:

- **Events** have a key, a value, a timestamp and optional headers.
- **Producers and consumers are fully decoupled**; producers never wait for consumers.
- **Topics** are multi-producer and multi-subscriber.
- **Partitions** spread a topic over brokers for scalability. Events with the same key, such as a customer or vehicle ID, go to the same partition, and consumers read a partition's events in exactly the order they were written.
- **Replication** keeps copies of data on multiple brokers; the documentation mentions a replication factor of three as a common production setting.
- **Kafka Connect** imports and exports data between Kafka and other systems such as databases.

The documentation also notes that Kafka's performance is effectively constant with respect to data size, so storing data for a long time is fine, and that Kafka provides guarantees such as the ability to process events exactly once.

## How RabbitMQ Works

RabbitMQ is a message broker. Producers publish messages to exchanges, which route them to queues based on bindings and routing keys; consumers read from queues and acknowledge messages. The RabbitMQ documentation covers features that make it strong for messaging between applications:

- **Flexible routing** through exchanges, so one message can be routed to one or many queues based on rules.
- **Replicated queue types**, notably quorum queues, for durability and availability.
- **Consumer acknowledgements and publisher confirms** for reliable delivery.
- **Priorities, time-to-live, length limits and dead lettering** for controlling work queues.
- **Multiple protocols**, including AMQP, MQTT and STOMP.

## RabbitMQ Streams: The Log Inside RabbitMQ

RabbitMQ added streams, described in its documentation as a persistent, replicated data structure that models an append-only log of messages that can be read repeatedly until they expire, with non-destructive consumer semantics. RabbitMQ states that streams were introduced to complement queues, not to replace them, and lists four use cases they were designed for:

- **Large fan-outs**: many consumers reading the same messages without a queue per consumer.
- **Replay**: consumers can attach at any point in the log.
- **Throughput**: designed with performance as a major goal.
- **Large backlogs**: storing large amounts of data efficiently, whereas most queues are optimised to stay near empty.

RabbitMQ also supports partitioned super streams. This narrows the gap with Kafka for teams that already run RabbitMQ and need some log-based use cases.

## Ordering

Ordering requirements often decide the design:

- **Kafka** guarantees order within a partition. Choose keys so that events that must be ordered, such as all events of one shipment, share a key.
- **RabbitMQ queues** deliver in FIFO order, but the documentation notes that features such as priorities and requeueing can affect the ordering observed by consumers. With multiple competing consumers, processing order across consumers is not guaranteed.

If strict ordering per entity matters, both can achieve it with the right design, but Kafka's key-based partitioning makes it explicit.

## Delivery Guarantees and Idempotency

Both platforms support at-least-once delivery with acknowledgements or committed offsets. In practice, duplicates can occur in any distributed messaging system, for example when a consumer crashes after processing but before acknowledging. Design consumers to be idempotent, and use reliable publishing patterns such as the transactional outbox when a database change and a message must go together. Kafka's exactly-once capabilities apply within specific processing scenarios; they do not remove the need for idempotent side effects in external systems.

## Routing and Integration Patterns

RabbitMQ's exchanges make complex routing easy: route by type, by region or by header to different queues without changing producers. This suits integration scenarios where messages go to specific handlers.

Kafka's routing is simpler: producers write to topics, consumers subscribe to topics. Filtering and transformation happen in consumers or stream processing applications. This suits architectures where many consumers independently decide what they need from shared streams.

## Replay and Event History

Replay is a decisive difference. With Kafka or RabbitMQ Streams, a new service can read historical events to build its own state, a bug in a consumer can be fixed and events reprocessed, and analytics can be backfilled. With RabbitMQ queues, once a message is consumed it is gone, so these scenarios require separate storage.

For the logistics platform, the ability to let a new analytics service read the past month of tracking events is a strong argument for a log.

## Throughput and Scale

Both platforms handle high volumes when designed and operated well. Kafka is designed for very high throughput and large data volumes, scaling through partitions across brokers. RabbitMQ handles high message rates for queue-based workloads, and streams were introduced partly to deliver log-like throughput. Benchmark with your own message sizes, rates, persistence settings and consumer patterns rather than relying on published comparisons.

## Operations

Operating either platform in production requires skill:

| Aspect | RabbitMQ | Kafka |
|---|---|---|
| Cluster concepts | Nodes, queues, exchanges, quorum queues | Brokers, topics, partitions, replication, consumer groups |
| Typical tuning | Queue types, prefetch, memory and disk alarms | Partitions, retention, replication, consumer lag |
| Monitoring focus | Queue depth, unacknowledged messages, node health | Consumer lag, under-replicated partitions, broker health |
| Managed offerings | Available from several vendors | Available from several vendors |

Managed services reduce operational burden for both. Factor in the team's existing knowledge, because operating an unfamiliar platform well takes time.

## Error Handling and Retries

How failed messages are handled differs considerably and affects day-to-day operations:

- **In RabbitMQ**, a consumer can reject a message, which can be requeued or routed to a dead-letter exchange. Combined with time-to-live settings, this enables delayed retries and parking queues for messages that keep failing. Each message is handled individually.
- **In Kafka**, a consumer processes a partition sequentially. A message that cannot be processed blocks the partition unless the consumer skips it, typically by writing it to a separate retry or dead-letter topic and continuing. Retry topics with increasing delays are a common pattern, but they are built in the application or framework, not by the broker itself.

For workloads where individual messages frequently fail and need retries, such as calls to unreliable external APIs, RabbitMQ's per-message model is often simpler. For event streams where failures are rare and order matters, Kafka's sequential model is natural, provided poison messages are handled deliberately.

## Schemas and Message Contracts

Messages are contracts between teams. Whatever platform you choose, define schemas for message payloads, version them and validate them in producers and consumers. In Kafka ecosystems, schema registries are commonly used to store schemas and enforce compatibility rules as events evolve. In RabbitMQ setups, schemas are often managed in shared repositories or contract tests. The principle is the same: add fields in a backward-compatible way, never change the meaning of existing fields and coordinate removals. Contract discipline prevents more incidents than any broker setting.

## Security

Both platforms support authentication, authorisation and encrypted connections. In shared environments:

- Give each service its own credentials with least-privilege permissions on queues, exchanges or topics.
- Encrypt traffic with TLS, also inside private networks.
- Separate environments and tenants with virtual hosts in RabbitMQ or naming and access rules in Kafka.
- Keep personal data in messages to a minimum and set retention periods that match their purpose, which matters especially for Kafka topics with long retention.

## Cost Considerations

Costs come from infrastructure, storage and people. Kafka's long retention and replication consume storage that grows with volume and retention period. RabbitMQ deployments are often smaller for task workloads but can grow with large backlogs. Managed services shift costs from people to subscription fees. Estimate total cost for your expected volumes and retention over three years, including the engineering time to operate and support the platform.

## Typical Use Cases

| Use case | Better fit |
|---|---|
| Background jobs, task queues, work distribution | RabbitMQ queues |
| Request-reply and RPC-style messaging | RabbitMQ |
| Complex routing to specific handlers | RabbitMQ |
| IoT protocols such as MQTT | RabbitMQ |
| Domain events consumed by many services | Kafka or RabbitMQ Streams |
| Event sourcing and replay | Kafka |
| Data integration with databases and data platforms | Kafka with Kafka Connect |
| Real-time stream processing and analytics | Kafka |
| High-volume telemetry and tracking | Kafka |

## Using Both

Many organisations run both, each for what it does best: RabbitMQ for commands and work queues within or between services, Kafka for domain events and data streams shared across the organisation. The cost is operating two platforms and teaching teams when to use which. A clear guideline helps: "If it is a task for one handler, use a queue. If it is a fact others may need now or later, publish an event to the log."

## Decision Guide

Ask these questions:

1. **Are messages tasks or facts?** Tasks favour queues; facts favour logs.
2. **Do consumers need replay or history?** If yes, choose a log.
3. **How many independent consumers?** Many favour a log.
4. **Is complex routing needed?** RabbitMQ exchanges help.
5. **What volumes and retention?** High volume and long retention favour Kafka.
6. **What does the team know?** Existing expertise reduces risk.
7. **Is the data team involved?** Kafka integrates naturally with data platforms.

## Migrating Between Platforms

Changing messaging platforms affects every producer and consumer. If you migrate, introduce an abstraction in services for publishing and consuming, run both platforms in parallel with a bridge for a period, migrate consumers before producers where possible and monitor end-to-end delivery. Often the better choice is not migration but adding the second platform for new use cases.

## A Worked Example: Tasks and Facts in Logistics

Return to the logistics platform. The team applies the tasks-versus-facts guideline. Label generation, document rendering and invoice runs remain on RabbitMQ quorum queues with dead lettering, where each job is processed by one worker and retried on failure. Shipment and tracking events move to Kafka topics keyed by shipment ID, so all events for a shipment stay in order. Tracking, invoicing, notifications and analytics consume these topics independently, and a new carrier performance service replays a month of history to build its initial state. Services use the transactional outbox to publish events reliably. Both platforms run as managed services with dashboards for queue depth and consumer lag.

## Common Mistakes

- Treating RabbitMQ and Kafka as interchangeable.
- Using Kafka as a task queue with complex per-message retry logic.
- Using RabbitMQ queues where consumers later need history and replay.
- Choosing random Kafka keys and losing per-entity ordering.
- Assuming exactly-once delivery and building non-idempotent consumers.
- Ignoring consumer lag and queue depth monitoring.
- Adopting a platform the team cannot operate.

## How Manifera Builds Messaging and Event-Driven Systems

Manifera designs and builds systems with RabbitMQ and Kafka: platform selection, event and message design, reliable publishing with the outbox pattern, idempotent consumers, routing, stream processing, monitoring and migrations between platforms. Our engineers in Ho Chi Minh City build these systems, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Architect) Is Kafka a replacement for RabbitMQ?

No. Kafka is an event streaming platform built on a log; RabbitMQ is a broker built around queues and routing. They fit different needs and often coexist.

### (Scenario: Developer) Can RabbitMQ replay messages?

Not from regular queues, where consumed messages are removed. RabbitMQ Streams do support replay.

### (Scenario: Tech lead) How do we keep events in order?

In Kafka, use a key such as the entity ID so related events go to one partition. In RabbitMQ, avoid features that reorder and be careful with competing consumers.

### (Scenario: CTO) Should we run both platforms?

If you have both task workloads and shared event streams, yes, with clear guidelines. Otherwise standardise on the one that fits your main use cases.

### (Scenario: Operations engineer) What should we monitor?

Queue depth and unacknowledged messages in RabbitMQ; consumer lag and under-replicated partitions in Kafka.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Architect) Is Kafka a replacement for RabbitMQ?", "acceptedAnswer": {"@type": "Answer", "text": "No; they fit different needs and often coexist."}},
    {"@type": "Question", "name": "(Scenario: Developer) Can RabbitMQ replay messages?", "acceptedAnswer": {"@type": "Answer", "text": "Not from queues; RabbitMQ Streams support replay."}},
    {"@type": "Question", "name": "(Scenario: Tech lead) How do we keep events in order?", "acceptedAnswer": {"@type": "Answer", "text": "Use entity keys in Kafka; avoid reordering features in RabbitMQ."}},
    {"@type": "Question", "name": "(Scenario: CTO) Should we run both platforms?", "acceptedAnswer": {"@type": "Answer", "text": "If you have both tasks and shared event streams."}},
    {"@type": "Question", "name": "(Scenario: Operations engineer) What should we monitor?", "acceptedAnswer": {"@type": "Answer", "text": "Queue depth in RabbitMQ; consumer lag in Kafka."}}
  ]
}
</script>
