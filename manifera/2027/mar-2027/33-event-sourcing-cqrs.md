---
title: "Event Sourcing and CQRS: When These Architecture Patterns Pay Off and When They Do Not"
keywords: "event sourcing and cqrs, event sourcing architecture, cqrs pattern, event store, audit trail software design"
buyer_stage: "Consideration"
target_persona: "Software Architect / CTO / Lead Developer"
---

# Event Sourcing and CQRS: When These Architecture Patterns Pay Off and When They Do Not

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Event Sourcing and CQRS: When These Architecture Patterns Pay Off and When They Do Not",
  "description": "A practical guide to event sourcing and CQRS: what each pattern means, how they relate, events, aggregates and projections, event stores, snapshots, event versioning, eventual consistency, GDPR and the right to erasure, testing, operations, when the patterns fit and when they add unnecessary complexity, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-17",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/event-sourcing-cqrs"},
  "about": [{"@type": "Thing", "name": "Event sourcing"}, {"@type": "Thing", "name": "CQRS"}, {"@type": "Thing", "name": "Software architecture"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Martin Fowler: Event Sourcing", "url": "https://martinfowler.com/eaaDev/EventSourcing.html"},
    {"@type": "CreativeWork", "name": "Martin Fowler: CQRS", "url": "https://martinfowler.com/bliki/CQRS.html"},
    {"@type": "CreativeWork", "name": "Microsoft Azure Architecture Center: Event Sourcing pattern", "url": "https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing"},
    {"@type": "CreativeWork", "name": "Microsoft Azure Architecture Center: CQRS pattern", "url": "https://learn.microsoft.com/en-us/azure/architecture/patterns/cqrs"},
    {"@type": "CreativeWork", "name": "Microservices.io: Event sourcing", "url": "https://microservices.io/patterns/data/event-sourcing.html"},
    {"@type": "CreativeWork", "name": "Microservices.io: CQRS", "url": "https://microservices.io/patterns/data/cqrs.html"},
    {"@type": "CreativeWork", "name": "Kurrent: Event sourcing explained", "url": "https://kurrentdb.kurrent.io/event-sourcing/"},
    {"@type": "CreativeWork", "name": "Microservices.io: Transactional outbox", "url": "https://microservices.io/patterns/data/transactional-outbox.html"},
    {"@type": "CreativeWork", "name": "GDPR Article 17: Right to erasure", "url": "https://gdpr-info.eu/art-17-gdpr/"},
    {"@type": "CreativeWork", "name": "GDPR Article 25: Data protection by design and by default", "url": "https://gdpr-info.eu/art-25-gdpr/"}
  ]
}
</script>

A Dutch fintech company builds a platform for managing employee expense budgets. Every budget change must be traceable: who approved what, when, and on the basis of which rules. Auditors ask for the state of a budget on a specific date three months ago, and customers dispute balances they believe were different last week. The current system stores only the latest balance in a database row, with a separate audit table that developers sometimes forget to update. Reconstructing history involves detective work across logs and backups. An architect proposes event sourcing and CQRS. Half the team is enthusiastic; the other half has read stories about projects that drowned in complexity.

Both reactions are justified. Event sourcing and CQRS, short for Command Query Responsibility Segregation, are powerful patterns that solve specific problems very well and create significant complexity when applied where they do not belong. This guide explains how the patterns work, what they cost and how to decide whether they fit your system.

## Key Takeaways

- **Event sourcing stores every change as an immutable event**, and the current state is derived by replaying those events.
- **CQRS separates the model for changing data from the model for reading it**, so each can be optimised independently.
- **The patterns are often combined but are independent**; you can use CQRS without event sourcing and vice versa.
- **Strengths include complete history, auditability, temporal queries and flexible read models.**
- **Costs include eventual consistency, event versioning, more infrastructure and a steeper learning curve.**
- **Personal data in immutable events needs a deliberate GDPR strategy**, such as crypto-shredding or separating personal data from events.
- **Apply the patterns to the parts of a system that need them**, not to the whole application by default.

## What Event Sourcing Is

In a conventional application, the database holds the current state. When a customer changes their address, the old address is overwritten. If history matters, developers add audit tables, history columns or logs, which are often incomplete.

Event sourcing turns this around. As Martin Fowler describes it, every change to application state is captured as an event object, and these events are stored in the sequence they were applied. The event log is the source of truth. The current state of an entity is computed by replaying its events from the beginning, or from a recent snapshot.

For an expense budget, the events might be:

- BudgetCreated with an initial amount and owner.
- BudgetIncreased by a manager with a reason.
- ExpenseApproved for a specific amount.
- ExpenseRejected with a reason.
- BudgetFrozen at the end of a period.

The balance at any moment is the result of applying these events in order. To know the balance on 15 March, you replay events up to that date. To understand why the balance changed, you read the events. History is not a side effect; it is the data model.

## What CQRS Is

CQRS, as described by Greg Young and summarised by Martin Fowler, separates commands, which change state, from queries, which read state, into different models. In a conventional application, the same data model and often the same database tables serve both purposes. That is simple, but it forces compromises: a normalised model that is good for consistent updates is often awkward for complex queries, dashboards and search.

With CQRS, the write side focuses on validating commands and enforcing business rules, while the read side provides one or more models optimised for specific queries, such as a denormalised table for a dashboard or a search index for full-text search. The read models are updated from the write side, often asynchronously.

## How the Patterns Work Together

Event sourcing and CQRS are natural partners. An event-sourced write model is excellent for recording changes and enforcing rules, but poor for queries such as "all budgets over 80 percent consumed, sorted by department". Replaying events for every query would be slow. CQRS solves this by building read models, often called projections, from the event stream.

| Component | Role | Example |
| --- | --- | --- |
| Command | A request to change state | ApproveExpense for expense 123 |
| Aggregate | Enforces business rules and emits events | Budget aggregate checks remaining balance |
| Event | Immutable fact about what happened | ExpenseApproved with amount and approver |
| Event store | Durable, append-only log of events | A dedicated event store database or relational tables |
| Projection | Builds a read model from events | Budget overview table per department |
| Query | Reads from a read model | Show all budgets over 80 percent consumed |

The Microsoft Azure Architecture Center describes both patterns separately and notes that they are often used together, but each can be applied without the other. CQRS without event sourcing might simply mean separate read tables updated by the application or by change data capture. Event sourcing without CQRS is possible for small aggregates that are cheap to replay, though in practice most event-sourced systems use projections.

## Aggregates, Commands and Events

In domain-driven design terms, an aggregate is a cluster of objects treated as a unit for consistency. In an event-sourced system, an aggregate loads its past events, receives a command, checks business rules against its current state and, if the command is valid, emits new events. Those events are appended to the aggregate's stream in the event store, typically with optimistic concurrency: the append succeeds only if no other events were added since the aggregate was loaded.

Good events are named in the past tense and in business language: InvoiceSent, PaymentReceived, SubscriptionCancelled. They describe facts, not instructions. They carry enough information to be meaningful on their own, but not the entire state of the aggregate. Designing events is domain modelling work and benefits from close collaboration with business experts, for example in event storming workshops.

## Event Stores

An event store needs to append events efficiently, read a stream of events for one aggregate in order, support optimistic concurrency and allow subscriptions so that projections and other consumers can process new events. Options include dedicated event store databases, which are designed for exactly these operations, and relational databases with a well-designed events table, which many teams already know how to operate and back up.

Streaming platforms such as Kafka are sometimes proposed as event stores. They are excellent for distributing events between services, but they are not ideal as the primary store for aggregates, because reading all events for a single aggregate efficiently and enforcing optimistic concurrency per aggregate are not their strengths. A common architecture stores events in a database-backed event store and publishes them, for example through the transactional outbox pattern, to a streaming platform for integration with other systems.

## Snapshots

For aggregates with long histories, replaying thousands of events on every command becomes slow. Snapshots store the computed state of an aggregate at a point in time, so that loading starts from the snapshot and replays only later events. Snapshots are an optimisation, not a source of truth: they can be discarded and rebuilt from events. Many aggregates never need snapshots because their streams stay short, so it is wise to measure before adding them.

## Projections and Read Models

Projections listen to events and update read models. One event stream can feed many projections: a table for the budget overview, a search index for expenses, a materialised report for finance and a notification service. Because read models are derived data, they can be rebuilt by replaying all events. This is one of event sourcing's most valuable properties: when a new reporting requirement appears, you can build a new projection and populate it with complete history, something that is impossible if history was never stored.

Projections must be idempotent and track their position in the event stream. Rebuilding a large projection can take time, so teams often build a new version alongside the old one and switch over when it has caught up.

## Eventual Consistency

When read models are updated asynchronously, there is a short delay between a command succeeding and the read model reflecting it. A user approves an expense and, for a moment, the overview still shows the old balance. This eventual consistency is manageable but must be designed into the user experience.

Common techniques include returning the result of the command directly to the user interface, waiting briefly for the projection to catch up for the user's own changes, showing a pending state and using real-time updates to refresh views. Business stakeholders should understand which views can be slightly behind and for how long, and the system should be monitored for projection lag.

## Versioning Events

Events are stored forever, but software changes. A new version of the application may need additional fields, renamed concepts or different structures. Since stored events cannot simply be migrated like database rows, event versioning needs a strategy.

- **Additive changes**, such as new optional fields with defaults, are the easiest and should be preferred.
- **Upcasting** converts old event versions into the current shape when they are read, keeping stored events unchanged.
- **New event types** can replace old ones for new behaviour, while handlers still understand the old type for history.
- **Copy-and-transform migrations** create a new event stream from an old one in rare, major restructurings.

Clear naming, schema definitions and tests that replay real historical event shapes reduce surprises.

## GDPR and the Right to Erasure

Immutable events and the GDPR right to erasure seem to conflict. If personal data is stored in events that are never deleted, how can you honour a request to erase it? The GDPR also requires data protection by design, which means addressing this question before the first event is written, not after the first request arrives.

Common strategies include:

- **Keeping personal data out of events**, storing it in a separate, mutable store referenced by an identifier.
- **Crypto-shredding**, encrypting personal data in events with a key per person and deleting the key when erasure is required, making the data unreadable.
- **Retention-based stream deletion** for domains where entire streams can be deleted after a retention period.
- **Projection clean-up**, ensuring that read models, search indexes and caches derived from events also remove personal data.

Which strategy fits depends on legal obligations, such as tax retention requirements for financial records, which may require keeping some data for years. Legal advice and a data protection impact assessment are wise for systems with significant personal data.

## Testing Event-Sourced Systems

Event sourcing makes some testing easier. Aggregate behaviour can be tested in a clear given-when-then format: given these past events, when this command arrives, then these new events are emitted or this error occurs. Such tests read almost like business rules and are easy to discuss with domain experts.

Projections are tested by feeding events and checking the resulting read model. Integration tests should cover concurrency conflicts, replays, upcasting of old event versions and recovery from projection failures. Running a full replay of production events in a staging environment before major releases is a powerful check that new code still understands old history.

## When the Patterns Fit

| Situation | Fit for event sourcing and CQRS |
| --- | --- |
| Financial ledgers, budgets, payments and balances where history and audit matter | Strong fit |
| Complex domains with rich business rules and many state transitions | Good fit, especially for core domain parts |
| Systems needing temporal queries such as "state on a given date" | Strong fit |
| Many different read requirements from the same data | Good fit for CQRS, with or without event sourcing |
| Simple CRUD applications such as reference data management | Poor fit; adds complexity without benefit |
| Teams without experience and tight deadlines | Risky; consider a smaller pilot first |
| Reporting-heavy systems with simple writes | Often better served by a conventional model plus a data warehouse |

The most successful applications of these patterns limit them to a bounded context where they add clear value, such as the ledger inside a larger application, while other parts use a conventional architecture.

## Operational Considerations

Event-sourced systems have specific operational needs. The event store must be backed up and its growth monitored. Projections need monitoring for lag and errors, and runbooks for rebuilding. Tooling to inspect streams, replay events and diagnose problems saves time during incidents. Developers new to the codebase need onboarding in the patterns, because debugging means thinking in events rather than rows. These costs are manageable but real, and they should be part of the decision.

## Integrating with Other Systems

Events are not only useful inside the service that produces them. Other parts of the organisation, such as accounting, data warehouses and notification services, often want to know when something important happens. It is tempting to let every consumer subscribe directly to the internal event streams, but that couples them to the internal design of the aggregate. When the team refactors its events, every consumer is affected.

A cleaner approach distinguishes internal domain events from published integration events. Internal events can change with the domain model. Integration events form a stable, versioned contract, published through an outbox or a dedicated translator to a message broker. This gives the owning team freedom to evolve its model while giving consumers predictable data. The same principle applies to read access: external systems should query a published API or read model, not the event store itself.

## Introducing the Patterns into an Existing System

Few organisations start with a blank slate. When a legacy system already holds years of state, introducing event sourcing raises the question of history. One option is to start event streams with an initial "migrated" event that captures the state at the moment of transition, accepting that earlier history remains in the old audit tables. Another is to reconstruct historical events from existing audit data where it is reliable enough. A third is to apply event sourcing only to new aggregates or new business processes while the old system continues for existing ones.

Whichever route you choose, introduce the patterns gradually. Start with one bounded context, build the team's experience and tooling there and evaluate the results before expanding. This incremental approach limits risk and gives stakeholders evidence rather than promises.

## A Worked Example: An Auditable Expense Budget Platform

Return to the fintech company. The architect proposes event sourcing only for the budget and expense domain, where auditability is essential, while user management, settings and notifications remain conventional. Budgets become aggregates with events such as BudgetCreated, ExpenseApproved and BudgetFrozen, stored in a PostgreSQL-based event store with optimistic concurrency. Projections build a department overview, a per-employee balance view and an export for accountants. Personal data such as employee names lives in a separate store; events refer to employee identifiers only. Event schemas are versioned, with upcasters for older events. Aggregate tests are written in given-when-then form and reviewed with the finance product owner. When auditors ask for a budget's state three months ago, the team replays events to that date in seconds. When customers dispute a balance, support staff see the exact sequence of approvals that led to it. The rest of the team, initially sceptical, agrees that limiting the patterns to one domain kept complexity in check.

## Common Mistakes

- Applying event sourcing to an entire application, including simple CRUD parts.
- Designing events as database row changes instead of meaningful business facts.
- Using a streaming platform as the only event store for aggregates.
- Ignoring eventual consistency in the user interface.
- No strategy for event versioning, so old events break new code.
- Storing personal data in immutable events without an erasure strategy.
- Projections that are not idempotent and cannot be rebuilt.
- Underestimating onboarding and tooling needs for developers.
- Adding snapshots and other optimisations before measuring a real performance problem.

## How Manifera Designs Event-Driven Architectures

Manifera helps organisations choose and implement the right architecture patterns for their domain: event sourcing and CQRS where auditability and history matter, conventional designs where they do not, and pragmatic combinations with outbox-based integration and projections. We run domain modelling sessions with your experts, design event schemas and GDPR strategies, and build, test and operate the resulting systems. Our engineers in Ho Chi Minh City do the development, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO) Do we need event sourcing to get an audit trail?

Not necessarily. Audit tables or change data capture can provide audit trails for many systems. Event sourcing is most valuable when history is central to the domain and you need to reconstruct state at any point in time.

### (Scenario: Lead developer) Can we use CQRS without event sourcing?

Yes. CQRS can simply mean separate read models updated by the application or by change data capture. The two patterns are independent, even though they are often combined.

### (Scenario: Product owner) Why does the overview sometimes show old data for a moment?

Read models are often updated asynchronously, so there is a short delay. Good user interface design hides this for the user's own actions and makes delays visible where needed.

### (Scenario: Data protection officer) How can immutable events respect the right to erasure?

By keeping personal data out of events, by crypto-shredding with per-person keys, by deleting streams after retention periods and by cleaning projections. Choose the strategy with legal advice.

### (Scenario: Marketing manager) Is this architecture relevant to how we present our product?

Indirectly. A complete, reliable audit trail is a strong selling point for finance and compliance-sensitive buyers. CEO Herre Roelevink notes that clearly explaining such capabilities on your website helps buyers, search engines and AI assistants understand why your product is trustworthy.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO) Do we need event sourcing to get an audit trail?", "acceptedAnswer": {"@type": "Answer", "text": "Not necessarily; it is most valuable when history and temporal state are central to the domain."}},
    {"@type": "Question", "name": "(Scenario: Lead developer) Can we use CQRS without event sourcing?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; the patterns are independent and CQRS works with conventional storage."}},
    {"@type": "Question", "name": "(Scenario: Product owner) Why does the overview sometimes show old data for a moment?", "acceptedAnswer": {"@type": "Answer", "text": "Read models update asynchronously; good UI design handles the short delay."}},
    {"@type": "Question", "name": "(Scenario: Data protection officer) How can immutable events respect the right to erasure?", "acceptedAnswer": {"@type": "Answer", "text": "Keep personal data out of events or use crypto-shredding, plus retention and projection clean-up."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager) Is this architecture relevant to how we present our product?", "acceptedAnswer": {"@type": "Answer", "text": "Indirectly; a reliable audit trail is a selling point worth explaining clearly."}}
  ]
}
</script>
