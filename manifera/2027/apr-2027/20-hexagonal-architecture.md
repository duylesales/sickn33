---
title: "Hexagonal Architecture: Ports and Adapters for Testable, Long-Lived Business Software"
keywords: "hexagonal architecture, ports and adapters, clean architecture business software, testable architecture, decoupled business logic"
buyer_stage: "Consideration"
target_persona: "Software Architect / Lead Developer of a Long-Lived Business Application"
---

# Hexagonal Architecture: Ports and Adapters for Testable, Long-Lived Business Software

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Hexagonal Architecture: Ports and Adapters for Testable, Long-Lived Business Software",
  "description": "A practical guide to hexagonal architecture, also called ports and adapters: the problem of business logic leaking into user interfaces and databases, Alistair Cockburn's original intent, ports, adapters, driving and driven sides, how it differs from layered architecture, testing benefits, a project structure, dependency rules, mapping and transactions, when it is worth it, how to introduce it in existing code and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-04-10",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/hexagonal-architecture"},
  "about": [{"@type": "Thing", "name": "Hexagonal architecture"}, {"@type": "Thing", "name": "Ports and adapters"}, {"@type": "Thing", "name": "Software architecture"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Alistair Cockburn: Hexagonal Architecture", "url": "https://alistair.cockburn.us/hexagonal-architecture/"},
    {"@type": "CreativeWork", "name": "Martin Fowler: Strangler Fig Application", "url": "https://martinfowler.com/bliki/StranglerFigApplication.html"}
  ]
}
</script>

A Dutch company built a subsidy management application for regional governments ten years ago. Business rules for eligibility and payment are spread across controllers, database queries and frontend code. When the customer asks for an API so municipalities can submit applications automatically, the team discovers that much of the logic only exists in the web screens. When the database needs to be replaced, almost every module is affected. And automated tests are rare because testing anything requires a running database and a browser. The architect proposes restructuring the application around hexagonal architecture.

Hexagonal architecture, also known as ports and adapters, was described by Alistair Cockburn in 2005. It remains one of the most practical ideas for keeping business software testable and adaptable over many years. This guide explains the original idea, how to apply it in modern applications and when it is worth the effort.

## Key Takeaways

- **The core problem is entanglement**: business logic mixed with user interface and database code, which Cockburn identifies as the same design error on both sides.
- **The key distinction is inside versus outside**, not top versus bottom: the application inside communicates with the outside world through ports.
- **A port is a purposeful conversation**, defined as an API; **an adapter** translates between that API and a specific technology.
- **The same port can have many adapters**: a web interface, a test harness, a batch driver, a real database or an in-memory mock.
- **The main payoff is testability and adaptability**: business logic can be tested without databases or user interfaces, and technologies can be replaced.
- **It is not free**: more interfaces and mapping code. It pays off for long-lived applications with substantial business logic.
- **Existing applications can move towards it gradually**, one use case at a time.

## The Problem Cockburn Described

In his original article, Cockburn calls the infiltration of business logic into user interface code one of the great bugaboos of software applications. He lists three consequences: the system cannot be tested neatly with automated test suites because the logic depends on changing visual details, it becomes impossible to shift from human-driven use to batch use, and it becomes difficult to let another program drive the application.

He notes that organisations repeatedly try to fix this by adding a new layer with the promise that no business logic will go into it, but with no mechanism to detect violations, the layer is cluttered with business logic a few years later.

On the other side, application logic tied to a database causes similar problems: when the database is down or replaced, developers cannot work. Cockburn's insight is that both problems are caused by the same error: entanglement between business logic and interaction with external entities.

## The Intent of the Pattern

Cockburn states the intent of ports and adapters as allowing an application to be equally driven by users, programs, automated tests or batch scripts, and to be developed and tested in isolation from its eventual run-time devices and databases.

When events arrive from the outside world at a port, a technology-specific adapter converts them into a procedure call or message for the application. The application is unaware of the nature of the input device. When the application has something to send out, it sends it through a port to an adapter, which creates the signals needed by the receiving technology.

## Inside and Outside, Not Layers

Cockburn criticises the traditional layered drawing for two reasons: people do not take the lines seriously and let logic leak across layers, and applications often have more than two ports, which do not fit a one-dimensional stack. The hexagon is a visual device to show the inside-outside asymmetry and leave room for as many ports as needed. As he explains, the number six is not important; the shape simply gives room to draw ports and adapters.

| Layered view | Hexagonal view |
|---|---|
| Presentation, business, data layers stacked | Application core surrounded by ports |
| Dependencies flow downward, often to the database | Dependencies point inward to the core |
| Database at the bottom, treated as foundation | Database is one adapter among others |
| Easy to let logic leak across layers | Leaks are detectable through tests against ports |

## Ports and Adapters Explained

**Ports** define conversations between the application and the outside, in the form of an API. Cockburn describes the protocol for a port as given by the purpose of the conversation.

**Adapters** convert between a port's API and a specific technology. Cockburn's examples include a graphical user interface, automated test harnesses, batch drivers, HTTP interfaces, program-to-program interfaces, a real database and an in-memory mock database.

Most applications have two kinds of ports, which Cockburn describes as the application-controlling side and the data-retrieval side. In modern terms these are often called driving (or primary) and driven (or secondary) ports:

| Side | Purpose | Example ports | Example adapters |
|---|---|---|---|
| Driving | The outside world uses the application | Submit application, approve payment | REST controller, web UI, CLI, message consumer, test |
| Driven | The application uses the outside world | Store applications, send notifications, query registry | PostgreSQL repository, email service, external API client, in-memory fake |

## Why Testability Improves

Cockburn describes the benefit directly: when every piece of functionality is available through an API, test departments can run automated scripts, business experts can create automated test cases before user interface details are finalised, and regression tests detect any violation of the promise to keep business logic out of the presentation layer.

In practice, hexagonal architecture enables:

- **Fast unit and use-case tests** against the core with in-memory adapters, running in milliseconds.
- **Adapter tests** that verify each adapter against the real technology, such as a database in a container.
- **Few end-to-end tests** for critical flows through real adapters.

Cockburn even describes a development order: first driving the application with a test harness and a mock database, then adding a user interface still on the mock database, then connecting the real database. That allows business logic to be built and validated before infrastructure decisions are final.

## Adaptability Improves Too

Because the core only knows ports, adapters can be added or replaced:

- Add a REST API or message consumer next to the web interface without touching business logic, exactly what the subsidy application needs for municipalities.
- Replace a database or an external service by writing a new adapter.
- Run the same use cases from a batch job for mass processing.

## A Practical Project Structure

One common structure for a service or module:

| Folder or module | Contents |
|---|---|
| domain | Entities, value objects and domain rules, no framework dependencies |
| application | Use cases (application services) and port interfaces |
| adapters/in | Web controllers, message listeners, CLI commands |
| adapters/out | Database repositories, API clients, email senders |
| configuration | Wiring of adapters to ports, framework set-up |

The dependency rule is the essential part: domain and application code do not depend on adapters or frameworks; adapters depend on the ports defined by the core. Automated architecture tests can enforce this rule, providing the detection mechanism Cockburn found missing in layered approaches.

## Mapping Between Models

Adapters translate between the outside representation and the core model: HTTP requests to commands, database rows to entities, external API responses to domain objects. This mapping code is the main cost of the pattern. Keep it simple and pragmatic:

- Do not create separate models for every adapter if they would be identical.
- Do keep database and API concerns, such as annotations or JSON naming, out of domain objects when they would otherwise leak into business logic.
- Use simple mapping functions rather than heavy mapping frameworks where possible.

## Transactions and Cross-Cutting Concerns

Transactions, security and logging touch both inside and outside. Common approaches:

- **Transactions** are controlled at the use-case level, often through a port or a framework mechanism configured outside the core.
- **Authorisation** checks that depend on business rules live in the core; authentication lives in driving adapters.
- **Logging and metrics** are added in adapters and through decorators around use cases.

The goal is that the core expresses business behaviour, while technical concerns are applied around it.

## Hidden Dependencies: Time, Identity and Configuration

Some outside dependencies are easy to overlook because they do not look like external systems. Business rules often depend on the current date, generated identifiers, random values or configuration. A subsidy rule that checks whether an application arrived before a deadline calls the system clock; if the core reads the clock directly, tests for deadline behaviour become fragile or impossible. Treat these as driven ports too:

- A clock port that the core asks for the current time, with a fixed clock in tests.
- An identifier generator port, so tests can predict identifiers.
- Configuration values passed into use cases explicitly rather than read from environment variables inside the core.

These small ports make the most error-prone rules, such as deadlines, periods and effective dates, fully testable.

## Ports for Messaging and Events

Modern applications are often driven by messages as well as by users. A message consumer is simply another driving adapter: it receives a message, converts it into a command and calls the same use case a web controller would call. Publishing events is a driven port: the core states that an event occurred, and an adapter publishes it to a broker. Combined with reliable messaging patterns such as a transactional outbox, this keeps messaging infrastructure out of the business logic while allowing the application to participate fully in event-driven architectures.

## A Code Review Checklist

Architecture erodes through small decisions in everyday code. Reviewers can use a short checklist:

- Does any class in the core import a framework, database or HTTP library?
- Are new ports named after business purposes rather than technologies?
- Is business logic added to a controller, listener or repository instead of a use case or domain object?
- Do new use cases come with fast tests using in-memory adapters?
- Is mapping code proportionate, or are we creating layers without benefit?

Combined with automated dependency checks, this keeps the structure intact years after the initial design.

## Relation to Clean and Onion Architecture

Clean architecture and onion architecture are closely related ideas that also put business logic at the centre and point dependencies inward. Their differences are mostly in naming and the number of rings. Teams do not need to choose a label; the principles that matter are the same: an independent core, explicit boundaries and dependencies pointing inward.

## Hexagonal Architecture and Domain-Driven Design

Hexagonal architecture combines naturally with domain-driven design. The domain model with its entities and rules sits in the core, use cases orchestrate them, and repositories are driven ports. For applications with rich business logic, such as subsidies, insurance or logistics, this combination keeps the most valuable knowledge of the organisation explicit and testable.

## When It Is Worth It

Hexagonal architecture pays off when:

- The application has substantial business logic, not just data entry.
- The application will live for many years and outlive technologies.
- Multiple ways of driving the application are needed: UI, API, batch, messaging.
- Automated testing of business rules is important.

It is overkill for simple CRUD applications, short-lived prototypes or thin integration services where there is little logic to protect. In those cases, a straightforward framework-based structure is fine.

## Introducing It in an Existing Application

A full rewrite is rarely needed. A gradual approach:

1. Pick one use case with important business logic, such as eligibility checking.
2. Extract the logic into a use-case class with no framework dependencies.
3. Define driven ports for the data it needs and implement adapters wrapping existing database code.
4. Let the existing controller call the use case.
5. Write fast tests for the use case with in-memory adapters.
6. Repeat for the next use cases, and add new driving adapters such as an API.

This is similar in spirit to the strangler fig approach described by Martin Fowler: new structure grows around the old until the old structure is no longer needed.

## Measuring Progress

Make the migration visible: the number of use cases extracted, the share of business logic covered by fast tests, the number of framework dependencies left in the core and the time it takes to run the test suite. These indicators show the team and stakeholders that the restructuring delivers value, not just different folders.

## A Worked Example: Subsidies via API

Return to the subsidy management application. The team starts with the eligibility and payment use cases, extracting logic from controllers and queries into a core with driven ports for applications, applicants and payment registers. Existing database code is wrapped in adapters, and in-memory adapters make the use cases testable in milliseconds. A REST adapter for municipalities is then added as a second driving adapter for the same ports, without duplicating any rules. Later, a batch adapter runs annual recalculations through the same use cases. When the database replacement comes, only the driven adapters change. The share of business logic covered by fast tests rises steadily, and regressions found in acceptance testing drop.

## Common Mistakes

- Creating ports and adapters for trivial CRUD with no business logic.
- Letting framework annotations and database concerns leak into the core.
- Defining ports around technologies instead of purposes.
- Adding so many mapping layers that simple changes take hours.
- Not enforcing the dependency rule, so violations creep back.
- Attempting a big-bang restructuring instead of migrating use case by use case.

## How Manifera Builds Long-Lived Business Applications

Manifera builds and modernises business applications with architectures designed to last: hexagonal and clean architecture, domain-driven design, extraction of business logic from legacy code, automated tests and new API, batch and messaging adapters. Our engineers in Ho Chi Minh City build these applications, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Architect) What is the difference between hexagonal and layered architecture?

Layers stack technology concerns; hexagonal architecture separates inside from outside, with dependencies pointing to the core and every external technology behind an adapter.

### (Scenario: Lead developer) Does hexagonal architecture slow us down?

There is extra mapping and interfaces, but faster tests and easier change pay this back in long-lived applications with real business logic.

### (Scenario: CTO) Do we need to rewrite our application?

No. Extract use cases one by one, wrap existing code in adapters and add tests as you go.

### (Scenario: Tester) How does it help testing?

Business logic can be tested through ports with in-memory adapters, without databases or user interfaces, so tests are fast and reliable.

### (Scenario: Product owner) Will it help us add an API for partners?

Yes. A new driving adapter can expose the same use cases without duplicating business rules.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Architect) What is the difference between hexagonal and layered architecture?", "acceptedAnswer": {"@type": "Answer", "text": "Hexagonal separates inside from outside with dependencies pointing to the core."}},
    {"@type": "Question", "name": "(Scenario: Lead developer) Does hexagonal architecture slow us down?", "acceptedAnswer": {"@type": "Answer", "text": "Some extra code, repaid by faster tests and easier change."}},
    {"@type": "Question", "name": "(Scenario: CTO) Do we need to rewrite our application?", "acceptedAnswer": {"@type": "Answer", "text": "No; extract use cases gradually."}},
    {"@type": "Question", "name": "(Scenario: Tester) How does it help testing?", "acceptedAnswer": {"@type": "Answer", "text": "Logic is tested through ports with in-memory adapters."}},
    {"@type": "Question", "name": "(Scenario: Product owner) Will it help us add an API for partners?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; a new adapter exposes the same use cases."}}
  ]
}
</script>
