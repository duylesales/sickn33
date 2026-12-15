---
title: "The Saga Pattern: Managing Distributed Transactions Across Microservices"
keywords: "saga pattern, distributed transactions microservices, choreography vs orchestration, compensating transactions, data consistency microservices"
buyer_stage: "Consideration"
target_persona: "Software Architect / CTO Designing Business Processes Across Multiple Services"
---

# The Saga Pattern: Managing Distributed Transactions Across Microservices

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "The Saga Pattern: Managing Distributed Transactions Across Microservices",
  "description": "A practical guide to the saga pattern for distributed transactions: why ACID transactions do not span services, local transactions and compensating transactions, compensable, pivot and retryable steps, choreography versus orchestration, data anomalies and countermeasures, reliable messaging, workflow engines, monitoring, testing and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-04-07",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/saga-pattern-distributed-transactions"},
  "about": [{"@type": "Thing", "name": "Saga pattern"}, {"@type": "Thing", "name": "Microservices"}, {"@type": "Thing", "name": "Distributed transactions"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Pattern: Saga", "url": "https://microservices.io/patterns/data/saga.html"},
    {"@type": "CreativeWork", "name": "Saga design pattern - Azure Architecture Center", "url": "https://learn.microsoft.com/en-us/azure/architecture/patterns/saga"},
    {"@type": "CreativeWork", "name": "Compensating Transaction pattern", "url": "https://learn.microsoft.com/en-us/azure/architecture/patterns/compensating-transaction"},
    {"@type": "CreativeWork", "name": "Pattern: Transactional outbox", "url": "https://microservices.io/patterns/data/transactional-outbox.html"}
  ]
}
</script>

A Dutch travel company sells package holidays combining flights, hotels and car rental through its own platform. Each part is handled by a separate service that talks to a different supplier. When a customer books, the platform must reserve the flight, reserve the hotel, reserve the car, take payment and confirm. If the car rental supplier rejects the reservation after the flight and hotel are already reserved, the customer should not end up with half a holiday and a charged credit card. In the old monolith a database transaction handled this. In the new service architecture, there is no single transaction, and the team needs a different approach: the saga pattern.

This guide explains what sagas are, how compensating transactions work, the difference between choreography and orchestration, the anomalies to watch for and how to build sagas that are reliable in production.

## Key Takeaways

- **ACID transactions do not span services** that each own their database; two-phase commit is usually not an option.
- **A saga is a sequence of local transactions**, each updating one service and triggering the next step, with compensating transactions to undo completed steps when a later step fails.
- **Steps fall into three types**: compensable, pivot and retryable. The pivot is the point of no return.
- **Choreography** uses events between services without a central controller; **orchestration** uses an orchestrator that tells participants what to do.
- **Sagas lack isolation**, which can cause lost updates, dirty reads and fuzzy reads; countermeasures such as semantic locks reduce the risk.
- **Reliable messaging is a prerequisite**: each step must update its database and publish its event atomically, typically with the transactional outbox pattern.
- **Monitoring and testing failures** are essential, because sagas are harder to debug than local transactions.

## Why Distributed Transactions Are Hard

Within one database, a transaction guarantees atomicity, consistency, isolation and durability. Microsoft's Azure Architecture Center explains that microservices architectures typically assign a dedicated database to each service, which brings benefits such as encapsulation, independent scaling and isolated failures, but complicates cross-service consistency because traditional ACID guarantees do not apply across independently managed data stores.

Distributed transactions using two-phase commit could coordinate several databases, but microservices.io lists 2PC as not an option for most service architectures: many databases and brokers do not support it, it couples services tightly and it reduces availability. The saga pattern is the standard alternative.

## What a Saga Is

Microservices.io defines a saga as a reliably coordinated sequence of local transactions. The coordination mechanism, often asynchronous messaging, ensures the saga finishes: either all steps complete successfully, or if a local transaction fails because it violates a business rule, the changes made by completed steps are undone by compensating transactions.

Microsoft describes each local transaction as completing its work atomically within one service, updating that service's database and initiating the next transaction via an event or message.

## Compensable, Pivot and Retryable Steps

Microsoft's description distinguishes three kinds of steps, which is the most useful tool for designing a saga:

| Step type | Meaning | Travel example |
|---|---|---|
| Compensable | Can be undone by a compensating transaction with the opposite effect | Reserve flight, reserve hotel, reserve car |
| Pivot | The point of no return; after it succeeds, the saga must complete | Capture payment and issue tickets |
| Retryable | Follows the pivot, idempotent, retried until it succeeds | Send confirmation email, update loyalty points |

Ordering steps around a pivot simplifies failure handling: before the pivot, failures trigger compensation; after the pivot, failures trigger retries. Put risky steps that are likely to fail before the pivot, and steps that cannot be undone at or after it.

## Compensating Transactions

A compensating transaction semantically undoes a previous step. It is not a database rollback: the original change has been committed and may already be visible to others. Examples:

- Cancel a hotel reservation after reserving it.
- Refund a payment after capturing it.
- Release stock after allocating it.

Microsoft's Compensating Transaction pattern notes that you cannot always simply restore the original state, because concurrent instances may have changed the data, and that undoing a step can require business-specific rules. Compensating steps can themselves fail, so they should be retryable and idempotent, and the business must define what "undo" means. Some actions cannot be compensated, such as an email already sent, which is another reason to place them after the pivot.

## Choreography

In choreography, services exchange events without a central controller. Microservices.io gives the example of an order service that creates an order in a pending state and emits an Order Created event; a customer service reacts by reserving credit and emits an event with the outcome; the order service then approves or rejects the order.

Microsoft lists the trade-offs:

| Benefits | Drawbacks |
|---|---|
| Good for simple workflows with few services | The workflow becomes confusing as steps are added |
| No extra coordination service | Hard to track which commands each participant responds to |
| No single point of failure | Risk of cyclic dependencies between participants |
| | Integration testing requires all services running |

## Orchestration

In orchestration, a central orchestrator tells participants which local transaction to execute. In microservices.io's example, the order service creates a saga orchestrator, which creates the order in a pending state, sends a Reserve Credit command to the customer service, receives the reply and approves or rejects the order.

| Benefits | Drawbacks |
|---|---|
| Better for complex workflows and adding services | Requires implementing coordination logic |
| Avoids cyclic dependencies | The orchestrator is a critical component |
| Clear separation of responsibilities | Centralises workflow knowledge in one place |

For the travel company, with five steps, several suppliers and complex failure handling, orchestration is the natural choice. A simple two-step process between two services may be fine with choreography.

## The Isolation Problem

Microservices.io lists lack of isolation as a key drawback of sagas: concurrent sagas and transactions can cause data anomalies. Microsoft names the typical problems:

- **Lost updates**: one saga overwrites changes made by another.
- **Dirty reads**: a saga reads data another saga has changed but not yet completed, and that change may still be compensated.
- **Fuzzy or nonrepeatable reads**: different steps read inconsistent data because updates happen in between.

Countermeasures described by Microsoft include:

| Countermeasure | Idea |
|---|---|
| Semantic lock | An application-level flag, such as a pending state, signals an update in progress |
| Commutative updates | Updates that give the same result in any order |
| Pessimistic view | Reorder steps so updates happen in retryable transactions, reducing dirty reads |
| Reread values | Check data has not changed before updating; restart the step if it has |
| Version files | Log operations on a record to apply them in the correct sequence |
| Risk-based concurrency | Choose mechanisms by business risk |

The pending state in microservices.io's order example is a semantic lock: other processes can see that the order is not final yet.

## Reliable Messaging Is a Prerequisite

Each saga step must update its database and publish its event or reply atomically. Microservices.io points out that a service cannot use a distributed transaction spanning database and broker for this, and refers to patterns such as the transactional outbox. Without reliable messaging, a step may commit without notifying the next step, and the saga stalls silently. Messages may also be delivered more than once, so every participant must handle duplicates idempotently, as Microsoft also stresses.

## Responding to the Client

Sagas are asynchronous, but clients often start them with a synchronous request, such as submitting a booking. Microservices.io describes options: respond once the saga completes, respond immediately with an identifier and let the client poll for the outcome, or respond immediately and notify the client later, for example through a websocket or email. For a booking platform, returning a booking reference with a "processing" status and updating the page when the saga completes is a common, user-friendly approach.

## Implementing Orchestration: Code or Workflow Engine?

Orchestrators can be written as code within a service, as state machines persisted in a database, or using a workflow engine that handles state persistence, retries, timers and visibility. Workflow engines help with long-running sagas that wait for external events, such as a supplier confirming a reservation hours later. Whatever the implementation, the orchestrator's state must be durable so a crash does not lose track of in-flight sagas.

## Working With External Suppliers

Many sagas involve external systems that the team does not control: supplier APIs, payment providers and partner platforms. These bring extra concerns:

- **Holds and expiry**: some suppliers offer temporary holds that expire automatically. Using holds as compensable steps reduces the need for explicit cancellations, but the saga must complete before the hold expires.
- **Idempotency keys**: where a supplier API supports idempotency keys, use them so retries do not create duplicate reservations.
- **Unclear outcomes**: a timeout does not mean the request failed. Before compensating, query the supplier for the actual status, or the saga may cancel something that never existed or fail to cancel something that did.
- **Cancellation rules and fees**: compensation may cost money. Model this explicitly and inform customer service.
- **Asynchronous confirmations**: some suppliers confirm later via callback; the saga must wait in a well-defined state.

These details usually determine whether a saga works reliably, more than the choice between choreography and orchestration.

## Moving From a Monolith Transaction to a Saga

When a monolith is split into services, a process that used to be one database transaction often becomes a saga. Approach this deliberately:

1. Map the current transaction: which tables it changes, in what order and which validations can fail.
2. Decide which steps can be compensated and what compensation means for the business.
3. Choose the pivot and order the steps so that likely failures happen before it.
4. Introduce pending states that make intermediate states visible and safe.
5. Run the saga in parallel with the old process in a test environment and compare outcomes.

Not every process needs to be split at once. Keeping a tightly coupled process inside one service until boundaries are clear is often wiser than creating a fragile saga too early.

## Documenting Sagas

Sagas are easy to understand when they are visible. For each saga, document the steps, their types, the compensations, the pivot, timeouts and the events or commands exchanged. A simple sequence diagram per saga, kept next to the code, helps new team members and support staff understand what should happen and where to look when something goes wrong.

## Timeouts and Stuck Sagas

External suppliers may never respond. Every step needs a timeout and a defined action: retry, compensate or escalate to a human. Monitor sagas that stay in an intermediate state longer than expected; they indicate bugs, failed compensations or missing events. Provide operational tools to inspect and, when necessary, manually resolve stuck sagas, with an audit trail.

## Monitoring and Debugging

Microsoft notes that debugging sagas becomes complex as the number of participants grows, and that monitoring and tracking saga workflows is essential. Practical measures:

- Assign a saga ID and correlation ID to every message and log line.
- Use distributed tracing to follow a saga across services.
- Track counts of started, completed, compensated and stuck sagas.
- Alert on rising compensation rates or stuck sagas.
- Provide a view per saga instance showing its steps and status for support teams.

## Testing Sagas

Test beyond the happy path:

- Failure at each step, verifying the correct compensations.
- Failure of a compensation itself, verifying retries and escalation.
- Duplicate and out-of-order messages.
- Concurrent sagas touching the same data, verifying countermeasures.
- Timeouts of external participants.

Orchestrated sagas can be unit tested as state machines; end-to-end tests with all services verify the real interactions.

## When Not to Use a Saga

Microsoft states that sagas might not be suitable when transactions are tightly coupled, when compensating transactions occur in earlier participants or when there are cyclic dependencies. Often the better question is whether the service boundaries are right. If two services constantly need to change data together atomically, they may belong in one service with one database. Sagas are a tool for genuinely distributed business processes, not a fix for unfortunate service boundaries.

## Designing Sagas With the Business

Sagas are business processes, not only technical constructs. What does it mean to cancel a hotel reservation: free cancellation, a fee, or a manual check? Who is informed when a booking is partially compensated? How long may a customer wait for confirmation? Workshop these questions with product owners and operations, model the steps and their compensations explicitly, and document them. The result is a shared understanding that prevents surprises when failures happen in production.

## A Worked Example: Package Holidays

Return to the travel company. The team designs an orchestrated booking saga: reserve flight, reserve hotel and reserve car are compensable steps; capturing payment and issuing tickets is the pivot; sending the confirmation and updating loyalty points are retryable steps. Bookings are created in a pending state, acting as a semantic lock visible to customer service. Each service uses the transactional outbox for its replies and handles duplicates idempotently. Supplier calls have timeouts, and stuck sagas appear on an operations dashboard. When the car supplier rejects a reservation, the orchestrator cancels the hotel and flight, the customer sees a clear message with alternatives and no payment is captured.

## Common Mistakes

- Using sagas where a single service with one transaction would suffice.
- Forgetting to design compensations for each compensable step.
- Placing irreversible actions such as emails before the pivot.
- Ignoring isolation anomalies between concurrent sagas.
- Publishing events without reliable messaging, causing stalled sagas.
- Building non-idempotent participants.
- Missing timeouts, monitoring and tools for stuck sagas.
- Choosing choreography for complex workflows that become impossible to follow.

## How Manifera Builds Distributed Business Processes

Manifera designs and builds distributed systems in which business processes span multiple services: saga design with the business, orchestration and choreography implementations, reliable messaging with the outbox pattern, idempotent participants, monitoring and operational tooling. Our engineers in Ho Chi Minh City build these systems, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Architect) Should we use choreography or orchestration?

Choreography fits simple flows with few services; orchestration fits complex flows with many steps and clear failure handling.

### (Scenario: Developer) Is a compensating transaction the same as a rollback?

No. It is a new business action that semantically undoes a committed change, and it may not restore the exact original state.

### (Scenario: Product owner) What happens if a step fails after payment?

Design payment as the pivot. Steps after it are retryable and retried until they succeed, instead of being compensated.

### (Scenario: Tech lead) How do we prevent sagas from interfering with each other?

Use countermeasures such as semantic locks with pending states, commutative updates and rereading values before updates.

### (Scenario: CTO) Are sagas a sign our services are split wrongly?

Sometimes. If services must constantly change data together, reconsider the boundaries before adding sagas.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Architect) Should we use choreography or orchestration?", "acceptedAnswer": {"@type": "Answer", "text": "Choreography for simple flows; orchestration for complex flows."}},
    {"@type": "Question", "name": "(Scenario: Developer) Is a compensating transaction the same as a rollback?", "acceptedAnswer": {"@type": "Answer", "text": "No; it semantically undoes a committed change."}},
    {"@type": "Question", "name": "(Scenario: Product owner) What happens if a step fails after payment?", "acceptedAnswer": {"@type": "Answer", "text": "Make payment the pivot; later steps are retried."}},
    {"@type": "Question", "name": "(Scenario: Tech lead) How do we prevent sagas from interfering with each other?", "acceptedAnswer": {"@type": "Answer", "text": "Use semantic locks, commutative updates and rereads."}},
    {"@type": "Question", "name": "(Scenario: CTO) Are sagas a sign our services are split wrongly?", "acceptedAnswer": {"@type": "Answer", "text": "Sometimes; reconsider boundaries first."}}
  ]
}
</script>
