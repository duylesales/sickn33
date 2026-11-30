---
title: "Modular Monolith Architecture: The Middle Path Between a Big Ball of Mud and Microservices"
keywords: "modular monolith architecture, modular monolith vs microservices, spring modulith, domain driven design modules, software architecture for growing teams"
buyer_stage: "Consideration"
target_persona: "CTO / Software Architect"
---

# Modular Monolith Architecture: The Middle Path Between a Big Ball of Mud and Microservices

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Modular Monolith Architecture: The Middle Path Between a Big Ball of Mud and Microservices",
  "description": "A technical guide to modular monolith architecture: what it is, why it is gaining ground, how to find module boundaries with domain-driven design, enforcing boundaries in code, data ownership per module, communication between modules, testing, deployment, team organisation, when to extract a microservice, refactoring an existing monolith and common pitfalls.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-07",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/modular-monolith-architecture"},
  "about": [{"@type": "Thing", "name": "Modular monolith"}, {"@type": "Thing", "name": "Software architecture"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Martin Fowler: MonolithFirst", "url": "https://martinfowler.com/bliki/MonolithFirst.html"},
    {"@type": "CreativeWork", "name": "Kamil Grzybek: Modular Monolith Primer", "url": "https://www.kamilgrzybek.com/blog/posts/modular-monolith-primer"},
    {"@type": "CreativeWork", "name": "Spring Modulith", "url": "https://spring.io/projects/spring-modulith"},
    {"@type": "CreativeWork", "name": "microservices.io: Monolithic architecture", "url": "https://microservices.io/patterns/monolithic.html"},
    {"@type": "CreativeWork", "name": "microservices.io: Transactional outbox", "url": "https://microservices.io/patterns/data/transactional-outbox.html"}
  ]
}
</script>

Myth: there are two architectures for business software, the old-fashioned monolith and modern microservices, and growing companies must eventually move from the first to the second. Reality: most of the pain blamed on monoliths comes from a lack of internal structure, not from running as a single deployable unit. And many teams that split into microservices too early discover they have built a distributed monolith: all the coupling of the old system, plus network latency, partial failures and a dozen deployment pipelines.

The modular monolith offers a third option. It is one application, deployed as one unit, but internally divided into well-defined modules with clear boundaries, their own data and explicit interfaces. It keeps the operational simplicity of a monolith while gaining much of the maintainability that teams hope to get from microservices. For many mid-sized companies and SaaS products, it is the best architecture for years, and a solid foundation if some modules later need to become separate services.

## Key Takeaways

- **A modular monolith is one deployable application with strongly separated internal modules**, each owning its logic and data.
- **Boundaries come from the business domain**, found through domain-driven design, not from technical layers.
- **Boundaries must be enforced**, through module structure, access rules and automated architecture tests, or they erode.
- **Modules communicate through explicit interfaces and events**, not by reaching into each other's tables.
- **Operations stay simple**: one deployment, one runtime, local transactions where needed.
- **Extracting a microservice later becomes much easier** when a module is already isolated.

## What Makes a Monolith "Modular"

A traditional monolith is often layered technically: a presentation layer, a business layer and a data layer, each spanning the whole application. Any class can call any other class, and any query can join any table. Over time this leads to what is often called a big ball of mud.

A modular monolith is organised vertically by business capability. Each module, for example Orders, Billing, Catalogue, Customers or Scheduling, contains its own presentation endpoints, business logic and data access. Modules interact only through published interfaces. Kamil Grzybek's widely cited modular monolith primer describes the essential properties: modules are independent and interchangeable, have everything necessary to provide their functionality and have well-defined interfaces to the rest of the system.

| Aspect | Traditional monolith | Modular monolith | Microservices |
| --- | --- | --- | --- |
| Deployment | One unit | One unit | Many units |
| Internal structure | Often technical layers, weak boundaries | Business modules, enforced boundaries | Separate services |
| Data | Shared schema, cross-joins everywhere | Data owned per module, separate schemas | Database per service |
| Communication | Direct method calls anywhere | Module interfaces and in-process events | Network calls and messaging |
| Transactions | Local | Local within module, events across modules | Distributed, eventual consistency |
| Operational complexity | Low | Low | High |
| Independent scaling | No | Limited | Yes |
| Team independence | Low | Moderate to high | High |

## Why the Modular Monolith Is Gaining Ground

Several developments have made the modular monolith attractive:

- **Microservice fatigue**: many organisations found that microservices brought more infrastructure, monitoring and coordination work than expected. Martin Fowler's MonolithFirst article argued years ago that successful microservice systems usually started as monoliths that were split later.
- **Team size reality**: a company with fifteen developers rarely needs thirty independently deployed services.
- **Better tooling**: frameworks such as Spring Modulith for Java, along with architecture testing libraries for .NET and other platforms, make it easier to define and verify module boundaries.
- **Cloud costs**: running many small services, each with its own instances, databases and networking, can be more expensive than one well-scaled application.

## Finding Module Boundaries With Domain-Driven Design

Good boundaries are the single most important design decision. Domain-driven design provides the concepts:

- **Bounded contexts**: areas of the business where terms have a consistent meaning. "Customer" in Sales may mean a prospect with a pipeline, while in Billing it means an account with invoices and payment terms.
- **Ubiquitous language**: the vocabulary shared by business experts and developers within a context.
- **Context maps**: how contexts relate and exchange information.

Practical techniques for finding boundaries:

- **Event storming workshops**, where business experts and developers map domain events on a timeline and group them into areas of responsibility.
- **Analysing change patterns**: code that changes together for business reasons belongs together.
- **Looking at data ownership**: which part of the business decides on this data?
- **Considering team structure**: boundaries that align with how teams are organised reduce coordination.

Avoid modules based on technical concerns, such as "Database", "Email" or "Utilities". Those are supporting components, not business modules.

## Enforcing Boundaries in Code

Without enforcement, boundaries erode under deadline pressure. Mechanisms include:

- **Package or project structure**: each module in its own package hierarchy or project, with an internal part and a public interface.
- **Visibility rules**: language features such as package-private classes in Java or internal access modifiers in C# hide module internals.
- **Architecture tests**: automated tests that fail when a module accesses another module's internals. Spring Modulith, for example, can verify module structure and document dependencies; similar libraries exist for other platforms.
- **Build-level separation**: separate build modules with explicit dependencies, so forbidden dependencies do not compile.
- **Code review guidelines** that treat boundary violations as defects.

Run architecture tests in the CI pipeline. A boundary rule that is checked on every commit stays intact; a rule documented only in a wiki does not.

## Data Ownership Per Module

Shared database tables are the most common way modular designs collapse. Each module should own its data:

- **Separate schemas or table prefixes** per module within the same database.
- **No direct queries into another module's tables.** If Billing needs customer names, it asks the Customers module through its interface, or keeps its own copy updated through events.
- **No cross-module foreign keys**, or only carefully chosen ones, because they couple schemas.
- **Module-specific migrations**, so each module manages its schema evolution.

Running all modules in one database keeps operations simple and allows backups and point-in-time recovery for the whole application. The discipline is logical, not physical.

## Communication Between Modules

Modules interact in two main ways:

- **Synchronous calls through module interfaces**: a public service or facade with clear methods, used when the caller needs an immediate answer. Because modules run in the same process, these calls are fast and reliable.
- **Events**: a module publishes an event such as OrderPlaced or InvoicePaid, and other modules react. Events reduce coupling, since the publisher does not need to know its subscribers.

For in-process events that must not be lost, use a transactional approach: store the event in the same database transaction as the state change, then dispatch it. The transactional outbox pattern, described on microservices.io, is a common technique, and it also prepares the module for future extraction into a service that publishes to a message broker.

Be careful with transactions spanning modules. A local transaction that updates Orders and Billing at once is convenient but couples the modules tightly. Prefer events and eventual consistency between modules, and keep strong consistency within each module.

## Shared Kernel and Common Code

Some code is genuinely shared: authentication, logging, configuration, common value types such as Money or EmailAddress. Keep this shared kernel small and stable. A shared kernel that grows into a dumping ground for business logic undermines modularity. Business concepts that several modules need usually deserve their own module or should be duplicated in a form specific to each context.

## Testing a Modular Monolith

Modularity improves testability:

- **Module tests** run one module in isolation, with dependencies on other modules replaced by stubs of their public interfaces.
- **Integration tests** verify cooperation between modules through events and interfaces.
- **Architecture tests** guard boundaries.
- **End-to-end tests** cover critical user journeys across the whole application.

Because each module has a clear interface, contract-style tests between modules are straightforward and help when a module is later extracted.

## Deployment and Operations

A modular monolith deploys as one unit, which keeps operations simple:

- **One CI/CD pipeline**, with tests per module running in parallel.
- **One runtime to monitor**, with metrics and logs tagged per module for clarity.
- **Horizontal scaling** of the whole application, which is sufficient for most workloads.
- **Feature flags** to release module changes gradually.

The trade-off is that all modules share the same release cycle and runtime resources. If one module needs very different scaling, technology or release frequency, that is a signal to consider extraction.

## Team Organisation

Modules map naturally to team ownership. In a company with three development teams, each team can own a set of modules, with clear responsibility for their code, data and interfaces. Conway's law, the observation that system structure mirrors communication structure, works in your favour when module boundaries and team boundaries align. Distributed teams, for example product owners in Amsterdam and developers in Ho Chi Minh City, benefit particularly from explicit module interfaces, because they reduce the need for constant coordination.

## When to Extract a Microservice

A module becomes a candidate for extraction when:

- **It needs independent scaling**, such as a heavy reporting or search workload.
- **It has a different release cadence**, changing much more frequently than the rest.
- **It requires different technology**, such as a machine learning service in Python while the core is in .NET.
- **A separate team owns it** and is slowed down by the shared release process.
- **Fault isolation matters**: a failure in this module should not affect the rest.

Because the module already has its own data, interfaces and events, extraction becomes a manageable project: replace in-process calls with network calls or messaging, move the schema to its own database and deploy separately.

## Refactoring an Existing Monolith Into Modules

Most teams do not start from scratch. Turning an existing monolith into a modular one is a gradual process:

1. **Map the domain** and define target modules.
2. **Analyse dependencies** in the current code and database to see where boundaries are violated.
3. **Create module structures** and move code into them, starting with the clearest boundaries.
4. **Introduce module interfaces** and redirect callers.
5. **Separate data access**: replace cross-module queries with interface calls or event-driven copies.
6. **Add architecture tests** progressively, allowing known violations at first and reducing them over time.
7. **Repeat** module by module.

Measure progress by the number of boundary violations, not by lines of code moved.

## Performance Considerations

Modular monoliths generally perform well, since in-process calls are cheap. Watch for:

- **Chatty interfaces**, where one module calls another many times per request. Design coarse-grained interface methods.
- **Data duplication overhead** when modules keep copies of each other's data through events. Keep copies limited to what is needed.
- **Reporting across modules**, which may need a separate read model or reporting database instead of cross-module joins.

## A Concrete Example: A Field Service Platform

Consider a SaaS platform for installation and maintenance companies. A first design session might produce these modules. Customers and Sites holds customer accounts, installation addresses and contact persons. Assets tracks installed equipment per site with serial numbers and maintenance history. Work Orders manages jobs from creation to completion, including status transitions and checklists. Scheduling assigns technicians to work orders based on skills, location and availability. Inventory tracks parts in warehouses and vans. Billing turns completed work orders and contracts into invoices. Identity and Access handles users, roles and tenant administration.

Each module owns its tables. Work Orders does not query the Assets tables directly; it asks the Assets module for the equipment details of a site through its interface, and listens to AssetReplaced events. When a work order is completed, Work Orders publishes WorkOrderCompleted, to which Billing and Inventory subscribe. Scheduling is a candidate for later extraction because its optimisation algorithm is computationally heavy and may be rewritten in another language, and because it is already isolated, that extraction would touch only its interface and its event subscriptions.

## Multi-Tenancy Inside a Modular Monolith

For SaaS products, tenant isolation must be consistent across modules. Decide once how tenants are separated, for example a tenant identifier on every table enforced by row-level security, separate schemas per tenant or separate databases for large customers, and implement it in the shared kernel so that no module can forget it. Every module interface should receive the tenant context explicitly or through a well-defined request context, and architecture tests can verify that data access always applies tenant filters. Getting this right early is much easier than retrofitting isolation into dozens of modules later.

## Evolving Module Interfaces

Module interfaces change as the business changes. Because all modules live in the same codebase, refactoring an interface and its callers can happen in one commit, which is a major advantage over microservices with versioned network APIs. Still, treat published events with care: if modules or future external consumers persist or replay events, changing their structure requires versioning. A simple rule works well: add fields freely, never remove or repurpose fields without a migration plan, and document every event in one place.

## Security Boundaries

Modules are not only a maintainability tool but also a security tool. Sensitive capabilities, such as payment details, personal data or administrative functions, can be concentrated in specific modules with stricter access rules, additional logging and focused security reviews. When personal data is owned by one module, handling data subject requests under GDPR becomes much simpler than when the same data is scattered across tables used by the whole application.

## Documentation and Architecture Decisions

Document module boundaries, responsibilities, public interfaces and published events. Tools such as Spring Modulith can generate module diagrams and documentation from code. Record important architecture decisions, such as why a concept belongs to one module and not another, so future developers understand the reasoning.

## Measuring Architectural Health

Architecture quality can be measured, and measuring it keeps the topic on the agenda. Useful indicators include the number of boundary violations reported by architecture tests, the number of modules touched by a typical feature, build and test times per module, the frequency of merge conflicts between teams and the lead time from commit to production. If a typical feature touches five modules, the boundaries probably do not match how the business changes. If one module causes most production incidents, it may need refactoring or stronger tests. Review these indicators every quarter with the development teams and adjust module boundaries when the business evolves. A modular monolith is not a one-time design but a structure that is maintained deliberately.

## Common Pitfalls

- Modules based on technical layers instead of business capabilities.
- A shared database where every module queries every table.
- No automated enforcement of boundaries.
- A growing shared kernel containing business logic.
- Transactions that span many modules.
- Extracting microservices before modules are truly isolated.
- Creating so many tiny modules that every feature becomes a coordination exercise between them.

The modular monolith rewards discipline more than cleverness. Clear business boundaries, enforced rules and regular review keep it healthy for many years.

## How Manifera Applies Modular Architecture

Manifera designs new applications as modular monoliths where that fits the team and product, and helps companies restructure existing monoliths into well-defined modules before considering microservices. We use domain-driven design workshops to find boundaries, enforce them with architecture tests and organise our distributed teams around module ownership. Our architects work with clients from our Amsterdam office at Herengracht 420, and our engineering hub in Ho Chi Minh City builds and evolves the systems. Since 2014 we have delivered more than 160 projects for over 120 clients. Talk to one of our senior architects about your architecture, or explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO of a growing SaaS company) Should we move to microservices or a modular monolith?

For most teams below a few dozen developers, a modular monolith delivers maintainability with far less operational complexity. Extract services later for modules with clear needs for independent scaling, technology or release cycles.

### (Scenario: Architect starting a new product) How do we find the right module boundaries?

Use domain-driven design: event storming with business experts, identifying bounded contexts and data ownership, and aligning modules with how the business and teams are organised.

### (Scenario: Lead developer worried about erosion) How do we stop developers from bypassing module boundaries?

Enforce them technically with visibility rules, build-level separation and automated architecture tests in CI, and treat violations as defects in code review.

### (Scenario: Engineering manager with a legacy monolith) Can we modularise without a rewrite?

Yes. Define target modules, move code gradually, introduce interfaces, separate data access and add architecture tests progressively, measuring the reduction in boundary violations.

### (Scenario: Product marketing manager) Does architecture matter for our product's market position?

Indirectly but strongly: a modular codebase lets you ship features faster and more reliably. CEO Herre Roelevink notes that faster, steadier releases also keep product documentation and public content current, which helps buyers and AI assistants understand your offering.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO of a growing SaaS company) Should we move to microservices or a modular monolith?", "acceptedAnswer": {"@type": "Answer", "text": "For most teams a modular monolith offers maintainability with less complexity; extract services later where needed."}},
    {"@type": "Question", "name": "(Scenario: Architect starting a new product) How do we find the right module boundaries?", "acceptedAnswer": {"@type": "Answer", "text": "Use domain-driven design, event storming, bounded contexts and data ownership."}},
    {"@type": "Question", "name": "(Scenario: Lead developer worried about erosion) How do we stop developers from bypassing module boundaries?", "acceptedAnswer": {"@type": "Answer", "text": "Enforce boundaries with visibility rules, build separation and architecture tests."}},
    {"@type": "Question", "name": "(Scenario: Engineering manager with a legacy monolith) Can we modularise without a rewrite?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, gradually moving code, introducing interfaces and separating data access."}},
    {"@type": "Question", "name": "(Scenario: Product marketing manager) Does architecture matter for our product's market position?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, a modular codebase enables faster and more reliable releases."}}
  ]
}
</script>
