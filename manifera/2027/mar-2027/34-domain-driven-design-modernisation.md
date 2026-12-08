---
title: "Domain-Driven Design for Legacy Modernisation: Bounded Contexts, Event Storming and Safe Migration"
keywords: "domain-driven design, ddd legacy modernisation, bounded context, event storming workshop, anti-corruption layer"
buyer_stage: "Consideration"
target_persona: "CTO / Software Architect / IT Director"
---

# Domain-Driven Design for Legacy Modernisation: Bounded Contexts, Event Storming and Safe Migration

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Domain-Driven Design for Legacy Modernisation: Bounded Contexts, Event Storming and Safe Migration",
  "description": "A practical guide to applying domain-driven design to legacy modernisation: strategic and tactical DDD, ubiquitous language, subdomains and bounded contexts, context mapping, event storming, the Strangler Fig and anti-corruption layer patterns, team organisation, prioritising what to modernise, measuring progress, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-18",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/domain-driven-design-modernisation"},
  "about": [{"@type": "Thing", "name": "Domain-driven design"}, {"@type": "Thing", "name": "Legacy modernisation"}, {"@type": "Thing", "name": "Software architecture"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Martin Fowler: Domain Driven Design", "url": "https://martinfowler.com/bliki/DomainDrivenDesign.html"},
    {"@type": "CreativeWork", "name": "Martin Fowler: Bounded Context", "url": "https://martinfowler.com/bliki/BoundedContext.html"},
    {"@type": "CreativeWork", "name": "Martin Fowler: Ubiquitous Language", "url": "https://martinfowler.com/bliki/UbiquitousLanguage.html"},
    {"@type": "CreativeWork", "name": "Martin Fowler: Strangler Fig Application", "url": "https://martinfowler.com/bliki/StranglerFigApplication.html"},
    {"@type": "CreativeWork", "name": "Microsoft: Using domain analysis to model microservices", "url": "https://learn.microsoft.com/en-us/azure/architecture/microservices/model/domain-analysis"},
    {"@type": "CreativeWork", "name": "Microsoft: Anti-corruption Layer pattern", "url": "https://learn.microsoft.com/en-us/azure/architecture/patterns/anti-corruption-layer"},
    {"@type": "CreativeWork", "name": "Microsoft: Strangler Fig pattern", "url": "https://learn.microsoft.com/en-us/azure/architecture/patterns/strangler-fig"},
    {"@type": "CreativeWork", "name": "Domain Language: What is DDD", "url": "https://www.domainlanguage.com/ddd/"},
    {"@type": "CreativeWork", "name": "EventStorming", "url": "https://www.eventstorming.com/"},
    {"@type": "CreativeWork", "name": "DDD Crew: DDD Starter Modelling Process", "url": "https://github.com/ddd-crew/ddd-starter-modelling-process"}
  ]
}
</script>

An insurance intermediary in Rotterdam has a core system that started life as a small policy administration tool in 2006. Over the years it grew to handle quotes, policies, claims, commissions, customer communication and reporting. Today it has more than a thousand database tables, business logic in stored procedures and screens, and a handful of developers who understand parts of it. Every change takes weeks, because nobody knows what else it will break. The board approves a modernisation programme, and the first proposal from a vendor is to rewrite everything as microservices in eighteen months.

The IT director has seen such big-bang rewrites fail before. They want a way to understand the system's business domains, decide what to modernise first and replace the old system piece by piece while the business keeps running. Domain-driven design, usually shortened to DDD, offers exactly that set of tools. This guide explains how DDD applies to legacy modernisation, with a focus on the strategic practices that matter most for decisions.

## Key Takeaways

- **Domain-driven design aligns software structure with business domains**, using a shared language between experts and developers.
- **Strategic DDD**, with subdomains, bounded contexts and context maps, is the most valuable part for modernisation decisions.
- **Event storming workshops** quickly reveal how the business really works and where boundaries lie.
- **Core, supporting and generic subdomains** deserve different investments: build where you differentiate, buy or reuse where you do not.
- **The Strangler Fig pattern** replaces legacy functionality gradually, and an **anti-corruption layer** protects new models from old ones.
- **Team boundaries should follow context boundaries** to avoid constant coordination.
- **Measure progress by business capability migrated**, not by lines of code rewritten.

## What Domain-Driven Design Is

Domain-driven design was introduced by Eric Evans in his 2003 book of the same name. As Martin Fowler summarises it, DDD centres software development on programming a domain model that has a rich understanding of the processes and rules of a domain. Its central idea is that the hardest part of business software is not technology but understanding the business domain, and that software should reflect that understanding directly.

DDD has two levels.

| Level | Focus | Main concepts |
| --- | --- | --- |
| Strategic design | How the overall system is divided and how parts relate | Domain, subdomains, bounded contexts, ubiquitous language, context maps |
| Tactical design | How to model inside one bounded context | Entities, value objects, aggregates, domain events, repositories, domain services |

For legacy modernisation, strategic design is where the biggest decisions are made: which parts to replace, in what order, with which boundaries and owned by which teams. Tactical patterns matter when building new components, but a project that gets the boundaries wrong will struggle no matter how elegant its aggregates are.

## Ubiquitous Language

A ubiquitous language is a shared vocabulary used by domain experts and developers alike, in conversations, documents and code. In legacy systems, language has usually drifted. The database calls a customer a "relation", the screens call it "client", the sales team says "account" and finance says "debtor". Worse, the same word may mean different things in different departments: a "policy" for the underwriting team includes draft quotes, while for the claims team it means only active, paid contracts.

Making language explicit is one of the quickest wins in modernisation. When teams write down terms, definitions and examples, misunderstandings surface early, and the new software can use names that business experts recognise. Fowler notes that a ubiquitous language is valid within a bounded context; trying to force one universal vocabulary across a whole organisation usually fails.

## Subdomains: Core, Supporting and Generic

Not every part of a business deserves the same investment. DDD distinguishes three types of subdomain.

- **Core subdomains** are where the organisation differentiates itself: its unique pricing, underwriting rules, matching algorithms or service model. These deserve the best people, custom software and continuous improvement.
- **Supporting subdomains** are necessary and specific to the business, but not a source of competitive advantage. They often justify custom software, but simpler and with less investment.
- **Generic subdomains** are problems every company has, such as accounting, payroll, identity management and email. These are usually best solved with standard products or services.

Applying this classification to a legacy system is illuminating. Many old systems contain home-grown implementations of generic capabilities, such as user management, document generation or bookkeeping, that could be replaced with standard products, freeing effort for the core domain. Conversely, core logic is often buried and undocumented, and deserves careful extraction rather than replacement with a generic package.

## Bounded Contexts

A bounded context is an explicit boundary within which a particular model and language apply. Inside the boundary, terms have one meaning and the model is consistent. Across boundaries, the same real-world concept may be modelled differently, and that is intentional. A customer in the sales context has leads and opportunities; in the billing context, a customer has payment terms and invoices; in the support context, a customer has tickets and service levels.

Bounded contexts are the natural unit for modernisation. Each can be analysed, replaced and owned separately. Microsoft's guidance on domain analysis for microservices uses bounded contexts as the starting point for identifying service boundaries, though a bounded context does not have to be a microservice. It can be a module in a modular monolith, a separate application or a configured standard product.

## Context Mapping

A context map shows the bounded contexts and the relationships between them. DDD names several relationship patterns that describe how teams and models interact.

| Relationship | Meaning | Typical use in modernisation |
| --- | --- | --- |
| Customer-supplier | Downstream team's needs influence the upstream team's priorities | New services depending on each other within one organisation |
| Conformist | Downstream simply adopts the upstream model | Integrating with a standard product you cannot change |
| Anti-corruption layer | Downstream translates the upstream model into its own | New context consuming data from the legacy system |
| Open host service and published language | Upstream offers a well-defined, documented interface | Exposing a new context to many consumers |
| Shared kernel | Two contexts share a small, jointly owned part of the model | Rare; used sparingly for tightly coupled teams |
| Separate ways | No integration, duplication accepted | Where integration costs more than it saves |

Drawing the current context map of a legacy landscape, even roughly, reveals dependencies and integration points that will shape the migration plan. Drawing the target context map clarifies where the organisation wants to go.

## Event Storming

Event storming, created by Alberto Brandolini, is a workshop format for exploring business domains quickly. Participants, including domain experts and developers, place orange sticky notes representing domain events, such as "Quote requested", "Policy issued" or "Claim reported", on a long timeline. They then add commands, actors, policies, external systems and hot spots where questions or conflicts arise.

For legacy modernisation, event storming has several advantages. It focuses on how the business works rather than how the old system is built. It surfaces knowledge that lives only in people's heads. It reveals natural boundaries, because clusters of events tend to belong to the same bounded context. And it generates energy and shared understanding across departments. A big-picture session of one or two days often produces more insight than weeks of reading legacy code.

The DDD Crew's starter modelling process combines event storming with other techniques into a sequence: understand the business model, discover the domain, decompose it into subdomains, connect the parts, define strategy and organise teams. It is a useful checklist for structuring a modernisation discovery phase.

## Prioritising What to Modernise

With subdomains and bounded contexts identified, the next question is order. Useful criteria include:

- **Business value**: which context, if modernised, enables the most important strategic goals, such as new products or channels?
- **Pain**: which context causes the most incidents, delays or manual work today?
- **Risk**: which context depends on obsolete technology or knowledge held by one person?
- **Coupling**: which context can be separated with the fewest integration points?
- **Type of subdomain**: can generic capabilities be replaced quickly with standard products, creating early wins?

A good first candidate often combines clear value with limited coupling. Starting with the most tangled core of the system is tempting but risky; starting with a peripheral context lets the team build skills, tooling and integration patterns before tackling the hardest parts.

## The Strangler Fig Pattern

Martin Fowler named the Strangler Fig pattern after vines that grow around a host tree and gradually replace it. In software, new functionality is built around the legacy system, and traffic or responsibilities are redirected piece by piece until the old system can be retired. Microsoft's architecture guidance describes using a facade or proxy that routes requests either to the legacy system or to new components, depending on which functionality has been migrated.

The pattern reduces risk because each step is small and reversible. Users may not notice that a screen or API now comes from a new service. The business keeps running on the old system for everything not yet migrated. The challenge is data: while both systems are live, they often need to share or synchronise data, which requires careful design of ownership and integration, sometimes using change data capture or events.

## The Anti-Corruption Layer

When a new bounded context needs data or functionality from the legacy system, there is a risk that the old model leaks into the new one. Column names, status codes, odd conventions and workarounds creep into the new code, and soon the new system is as hard to understand as the old one.

The anti-corruption layer pattern, described in Microsoft's architecture guidance, places a translation layer between the two. The new context speaks its own clean language; the anti-corruption layer converts requests and data to and from the legacy model. When the legacy system is eventually retired, only the anti-corruption layer needs to change. This layer costs effort to build and maintain, but it protects the most valuable asset of the modernisation: a clean, understandable new model.

## Tactical Design Inside New Contexts

Once a bounded context is chosen for modernisation, tactical DDD helps build it well. Entities represent things with identity that persists over time, such as a policy or a claim. Value objects represent descriptive concepts without identity, such as a money amount, a date range or an address, and are best made immutable. Aggregates group entities and value objects that must stay consistent together, with one root entity through which all changes pass. Domain events record important things that happened, such as ClaimApproved, and are a natural way to inform other contexts. Repositories hide persistence details, so that business logic does not depend on database structure.

These patterns are not goals in themselves. In a supporting context with little business logic, a straightforward design with simple data access may be perfectly adequate. In a core context with complex rules, such as insurance pricing or claims assessment, a rich domain model with well-designed aggregates pays off, because it keeps rules explicit, testable and close to the language of the experts. Tests written in business terms, reviewed with domain experts, are one of the most valuable outcomes.

## Working with Standard Products

Modernisation does not always mean writing new code. For generic subdomains, the best answer is often a standard product: an accounting package, a document generation service, an identity provider or a CRM. DDD still helps here. Treat the product as its own bounded context with its own model, decide whether your other contexts conform to its model or translate through an anti-corruption layer, and avoid heavy customisation that turns a standard product into another legacy system. Integrating standard products well, with clear ownership of data and clean interfaces, frees capacity for the core domain where custom software makes the difference.

## Teams and Ownership

Conway's law observes that systems tend to mirror the communication structures of the organisations that build them. If one team owns three bounded contexts and three teams share one context, boundaries will erode. Modernisation programmes therefore benefit from aligning teams with bounded contexts: each team owns one or a few contexts end to end, including their data, interfaces and operations.

For organisations working with external development partners, the same principle applies. A partner team that owns a whole context, with a product owner from the business, can work more autonomously than one that implements tasks across many parts of the system.

## Measuring Progress

Big modernisation programmes often report progress in technical terms: number of services built, percentage of code migrated. These metrics can look good while the business sees little change. More meaningful measures include:

- Business capabilities fully served by the new system.
- Legacy functions, screens and interfaces retired.
- Lead time for changes in migrated contexts compared with legacy.
- Incidents and manual workarounds in migrated areas.
- Knowledge risk reduced, such as dependencies on single experts.

Reporting these to the board keeps the programme grounded in business outcomes.

## A Worked Example: Modernising an Insurance Platform

Return to the insurance intermediary. Instead of an eighteen-month rewrite, the IT director runs a two-day big-picture event storming with underwriters, claims handlers, finance and developers. The result shows six bounded contexts: quoting, policy administration, claims, commissions, customer communication and reporting. Commissions and customer communication are classified as supporting, document generation and bookkeeping as generic, and quoting with its pricing rules as core. The team starts with customer communication: a new service with its own model, connected through an anti-corruption layer that translates legacy customer and policy data. A routing facade sends communication requests to the new service while everything else stays in the old system. Within four months, letters and emails come from the new service, and two legacy modules are switched off. Quoting is next, with the strongest team and close involvement of underwriters. Progress is reported to the board as capabilities migrated and legacy functions retired. Two years later, the old system handles only historical policies, and the board no longer hears that every change takes weeks.

## Common Mistakes

- Starting with tactical patterns and code structure while ignoring strategic boundaries.
- Trying to impose one universal data model across the whole organisation.
- Defining boundaries from the legacy database schema instead of from business capabilities.
- Big-bang rewrites that deliver nothing until the end.
- Letting the legacy model leak into new services without an anti-corruption layer.
- Building custom software for generic subdomains that standard products handle well.
- Teams whose responsibilities cut across many bounded contexts.
- Running event storming without domain experts in the room.
- Measuring progress only in technical milestones.
- Heavily customising standard products for generic subdomains, creating a new legacy system.
- Skipping the ubiquitous language work, so new code repeats old naming confusion.

## How Manifera Modernises Legacy Systems with DDD

Manifera helps organisations modernise complex legacy systems step by step: discovery workshops with event storming, subdomain and bounded context analysis, target architecture and migration roadmaps, and implementation using Strangler Fig, anti-corruption layers and clean domain models. Dedicated teams own bounded contexts end to end, working closely with your domain experts. Our engineers in Ho Chi Minh City build and test the new components, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: IT director) Is domain-driven design only for microservices?

No. Bounded contexts can be modules in a modular monolith, separate applications or configured standard products. DDD is about aligning software with the business domain, whatever the deployment model.

### (Scenario: CTO) How long does an event storming session take?

A big-picture session typically takes one or two days with the right people. More detailed process and design sessions follow for specific contexts as needed.

### (Scenario: Software architect) What is an anti-corruption layer?

A translation layer between a new bounded context and a legacy or external system, so that the new context keeps its own clean model and language.

### (Scenario: CFO) How do we know the modernisation is paying off?

Track business capabilities migrated, legacy functions retired, lead time for changes and incidents in migrated areas. These show value earlier than technical milestones.

### (Scenario: Marketing manager) Does modernising our core system affect our marketing?

It can. Modern systems make it easier to offer digital self-service, publish accurate product information and integrate with new channels. CEO Herre Roelevink notes that consistent, structured product and service data also helps search engines and AI assistants represent your offering correctly.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: IT director) Is domain-driven design only for microservices?", "acceptedAnswer": {"@type": "Answer", "text": "No; bounded contexts can be modules, applications or products as well as services."}},
    {"@type": "Question", "name": "(Scenario: CTO) How long does an event storming session take?", "acceptedAnswer": {"@type": "Answer", "text": "Typically one or two days for a big-picture session, with follow-up sessions per context."}},
    {"@type": "Question", "name": "(Scenario: Software architect) What is an anti-corruption layer?", "acceptedAnswer": {"@type": "Answer", "text": "A translation layer that protects a new model from a legacy or external model."}},
    {"@type": "Question", "name": "(Scenario: CFO) How do we know the modernisation is paying off?", "acceptedAnswer": {"@type": "Answer", "text": "Track capabilities migrated, legacy retired, lead time and incidents."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager) Does modernising our core system affect our marketing?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; modern systems enable digital channels and consistent product data."}}
  ]
}
</script>
