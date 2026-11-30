---
title: "Architecture Decision Records and Technical Documentation: Handover-Ready Software From Day One"
keywords: "architecture decision records, adr software architecture, c4 model documentation, technical documentation for software handover, software documentation best practices"
buyer_stage: "Consideration"
target_persona: "CTO / Software Architect"
---

# Architecture Decision Records and Technical Documentation: Handover-Ready Software From Day One

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Architecture Decision Records and Technical Documentation: Handover-Ready Software From Day One",
  "description": "A practical guide to lightweight, useful technical documentation for custom software: why documentation fails, architecture decision records (ADRs) and templates such as MADR, the C4 model for architecture diagrams, arc42 as a structure, runbooks and operational docs, documentation as code, the Diataxis framework for user and developer docs, keeping docs current, documentation for outsourced projects and handovers, AI assistance and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-28",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/architecture-decision-records"},
  "about": [{"@type": "Thing", "name": "Architecture decision records"}, {"@type": "Thing", "name": "Software documentation"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Michael Nygard: Documenting Architecture Decisions", "url": "https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions"},
    {"@type": "CreativeWork", "name": "ADR GitHub organisation", "url": "https://adr.github.io/"},
    {"@type": "CreativeWork", "name": "MADR template", "url": "https://adr.github.io/madr/"},
    {"@type": "CreativeWork", "name": "Thoughtworks Technology Radar: Lightweight Architecture Decision Records", "url": "https://www.thoughtworks.com/radar/techniques/lightweight-architecture-decision-records"},
    {"@type": "CreativeWork", "name": "The C4 model", "url": "https://c4model.com/"},
    {"@type": "CreativeWork", "name": "arc42", "url": "https://arc42.org/overview"},
    {"@type": "CreativeWork", "name": "Diataxis documentation framework", "url": "https://diataxis.fr/"}
  ]
}
</script>

"Why did we choose this message broker?" "Why is customer data split across two databases?" "Why does this service call the ERP directly instead of going through the integration layer?" In every codebase older than a year, developers ask questions like these. Often nobody knows the answer. The architect who made the decision has left, the reasoning lived in a meeting and a chat thread, and the team is left with two options: keep the decision without understanding it, or change it and risk breaking something that existed for a good reason.

Good technical documentation answers these questions without burying teams in paperwork. Architecture decision records capture the why behind important choices in a few paragraphs. Architecture diagrams at the right level of detail explain the what. Runbooks explain the how of operating the system. Together, they make software understandable, maintainable and transferable, whether to a new team member, a new development partner or a future you. This guide explains how to set up documentation that stays useful.

## Key Takeaways

- **Document decisions, not just structures.** Architecture decision records capture context, options and consequences.
- **Keep ADRs short, numbered and immutable**; supersede rather than edit old decisions.
- **Use the C4 model** for diagrams at system context, container and component levels.
- **Store documentation with the code**, versioned and reviewed in pull requests.
- **Write runbooks** for operations: deployment, recovery, common incidents.
- **Organise documentation by purpose**, for example with the Diataxis framework.
- **Make documentation part of the definition of done**, especially in outsourced and distributed teams.

## Why Documentation Fails

- **Too much, too early**: large documents written upfront become outdated quickly.
- **Stored far from the code**, in wikis nobody updates.
- **No ownership**: everyone assumes someone else maintains it.
- **Wrong focus**: describing what the code already shows instead of why decisions were made.
- **Unclear audience**: mixing user guides, API references and architecture rationale.

The answer is not more documentation, but the right documentation, kept close to the code and updated as part of normal work.

## Architecture Decision Records

Michael Nygard proposed architecture decision records in a widely referenced 2011 article: short documents capturing a single architecturally significant decision, with its context and consequences. The ADR community site collects templates and tools, and the Thoughtworks Technology Radar has long recommended lightweight ADRs as a technique.

A typical ADR contains:

| Section | Content |
| --- | --- |
| Title and number | "ADR-014: Use PostgreSQL row-level security for tenant isolation" |
| Status | Proposed, accepted, deprecated, superseded by ADR-xxx |
| Context | The situation, forces and constraints that require a decision |
| Decision | What was decided |
| Options considered | Alternatives and why they were not chosen |
| Consequences | Positive and negative effects, trade-offs, follow-up actions |
| Date and participants | When and by whom |

The MADR template, Markdown Architectural Decision Records, is a popular format with sections for considered options and their pros and cons.

### What Deserves an ADR?

Decisions that are significant, hard to reverse or likely to be questioned later:

- Choice of frameworks, databases, messaging and cloud services.
- Architectural patterns: modular monolith, microservices, event-driven integration.
- Security approaches: authentication, authorisation, encryption.
- Data ownership and integration patterns.
- Hosting, deployment and environment strategies.
- Significant deviations from organisation-wide standards.

Not every choice needs an ADR. Naming conventions or minor library choices can live in coding guidelines. A useful test is to ask whether a future developer would be tempted to reverse the decision without knowing its reasons.

### ADR Practices

- **Store ADRs in the repository**, for example in a docs/adr folder, as Markdown files.
- **Number them sequentially** and never delete them.
- **Make them immutable once accepted**: if a decision changes, write a new ADR that supersedes the old one, preserving history.
- **Review ADRs in pull requests**, like code, inviting comment from relevant people.
- **Keep them short**: one to two pages is usually enough.
- **Link ADRs** from code, diagrams and tickets where relevant.

## Architecture Diagrams With the C4 Model

The C4 model, created by Simon Brown, describes software architecture at four levels of abstraction:

1. **System context**: the system, its users and the external systems it interacts with.
2. **Containers**: the deployable units such as web applications, APIs, databases and message brokers, and how they communicate.
3. **Components**: the major building blocks inside a container.
4. **Code**: classes and functions, rarely drawn manually.

For most business applications, context and container diagrams provide the most value, with component diagrams for complex containers. Tools such as Structurizr support diagrams as code, which keeps diagrams versioned and consistent; general diagramming tools work as well if diagrams are kept up to date.

## A Structure for Architecture Documentation

For larger systems, a structured architecture document helps. The arc42 template offers sections such as goals and constraints, context and scope, solution strategy, building block view, runtime view, deployment view, crosscutting concepts, architecture decisions, quality requirements, risks and technical debt, and glossary. Use it selectively; many sections can be short or link to ADRs and diagrams.

## Operational Documentation: Runbooks

Operations teams and on-call engineers need practical documentation:

- **Deployment**: how to deploy, roll back and verify a release.
- **Environments**: what exists, how they differ, how to access them.
- **Monitoring and alerts**: what each alert means and what to do.
- **Common incidents**: symptoms, diagnosis steps and fixes.
- **Recovery**: restoring backups, failover procedures, disaster recovery steps.
- **Routine tasks**: certificate renewal, key rotation, data clean-up.
- **Contacts and escalation.**

Runbooks should be tested: walk through them during exercises and update them after every incident. A runbook that worked last year may reference servers, commands or contacts that no longer exist, and the middle of an outage is the worst moment to find out.

## Documentation as Code

Treating documentation like code keeps it alive:

- **Markdown or similar formats** in the repository, next to the code they describe.
- **Pull request reviews** for documentation changes.
- **Automated publishing** to an internal documentation site.
- **Generated documentation** where possible: API references from OpenAPI specifications, database schemas from migrations, dependency lists from build files.
- **Link checking** and linting in CI.

When documentation changes in the same pull request as the code, it stays accurate.

## Organising Documentation by Purpose

The Diataxis framework distinguishes four types of documentation, each serving a different need:

| Type | Purpose | Examples |
| --- | --- | --- |
| Tutorials | Learning by doing | "Set up the project and make your first change" |
| How-to guides | Solving specific problems | "How to add a new integration endpoint" |
| Reference | Accurate technical information | API reference, configuration options |
| Explanation | Understanding concepts and reasoning | Architecture overview, ADRs |

Separating these types makes documentation easier to write and to find. ADRs and architecture overviews belong to explanation; runbooks and onboarding guides are how-to guides and tutorials.

## Keeping Documentation Current

- **Definition of done** includes updating relevant documentation and ADRs.
- **Ownership** per document or folder, for example through code owners.
- **Periodic reviews**, such as quarterly checks of onboarding guides and runbooks.
- **Feedback loops**: new team members note what was unclear during onboarding, and the guide is improved.
- **Delete outdated documents** rather than leaving them to mislead.

## Documentation in Outsourced and Distributed Teams

When development is outsourced or spread across locations, documentation is the bridge:

- **Shared understanding** of architecture and decisions across client and partner teams.
- **Reduced dependency** on individual developers or a single supplier.
- **Faster onboarding** of new team members, a recurring need in long-term partnerships.
- **Smoother handovers**, whether to the client's internal team or to another partner.

Contracts should specify documentation deliverables: ADRs for significant decisions, C4 diagrams, runbooks, onboarding guides and API documentation, kept current as part of each release. Clients should own the repositories in which this documentation lives.

## Handover Readiness

A system is handover-ready when a competent new team can, within a reasonable period:

- **Build and run** the system locally and in test environments using documented steps.
- **Understand the architecture** from diagrams and an overview.
- **Understand key decisions** from ADRs.
- **Deploy and operate** the system using runbooks.
- **Find known issues, technical debt and risks** in a maintained list.

Test handover readiness periodically, for example by asking a developer from another team to follow the onboarding guide and report gaps.

## Glossary and Domain Language

Many misunderstandings between business stakeholders, client teams and development partners come from words that mean different things to different people: "order" versus "delivery", "customer" versus "account", "active" in finance versus "active" in sales. A short glossary of domain terms, maintained alongside the architecture documentation, aligns language across teams and countries. It also helps translators, testers and new team members, and it feeds directly into naming in the code, so the software speaks the same language as the business. In distributed teams working in a second language, a shared glossary is one of the most effective tools against subtle miscommunication.

## An Example ADR

To make the format concrete, here is how a short ADR might read in prose. Title: ADR-014, use PostgreSQL row-level security for tenant isolation. Status: accepted. Context: the platform serves several hundred business customers from one database; a previous incident showed that a missing tenant filter in one query exposed data across tenants; the team needs isolation that does not depend on every developer remembering filters, without the operational cost of a database per tenant. Options considered: application-level filtering only, which is simple but relies on discipline; a schema per tenant, which isolates well but complicates migrations and connection pooling; a database per tenant, which offers the strongest isolation at the highest operational cost; and row-level security policies in PostgreSQL combined with a tenant context set per connection. Decision: use row-level security with the tenant set at connection level by the data access layer, while keeping application filters as defence in depth. Consequences: queries are protected even when a filter is forgotten; performance must be monitored because policies add conditions to queries; background jobs need explicit tenant context; large enterprise customers who require dedicated databases will be handled by a separate decision. Date and participants are listed at the end. The whole record fits on one page, and a developer joining two years later understands not only what was built but why.

## Documentation for APIs and Integrations

APIs and integrations deserve their own documentation, because they are used by people outside the team. Generate reference documentation from OpenAPI or AsyncAPI specifications, so it always matches the implementation, and complement it with how-to guides for common tasks, authentication instructions, error handling conventions, rate limits, versioning and deprecation policies and changelogs. For integrations with ERP, payment providers or partner systems, document data mappings, ownership of each data element, retry and reconciliation behaviour and who to contact when something goes wrong. Integration knowledge is among the first to disappear when people leave, and among the most expensive to rediscover.

## Measuring Documentation Quality

Documentation quality is hard to measure directly, but indirect signals help: time for a new developer to make a first production change, the number of questions in team channels that documentation should have answered, incidents where runbooks were missing or wrong, the age of key documents and the share of significant pull requests that include an ADR or documentation update. Ask new team members to rate onboarding documentation after their first month. These signals show where to invest, and they make documentation a visible part of engineering quality rather than an afterthought.

## AI and Documentation

AI assistants can help draft documentation: summarising modules, proposing diagram descriptions, writing first versions of runbooks from scripts or explaining code for onboarding. They cannot reliably supply the reasoning behind decisions, which only the people involved know. Use AI to reduce the effort of writing and updating descriptive documentation, and invest human attention in ADRs and explanations of trade-offs. Review AI-generated documentation for accuracy before publishing it, because confident but wrong documentation is worse than none.

## A Worked Example: Documenting a Platform in Six Weeks

A company has a SaaS platform built over four years by changing teams, with almost no documentation and a new development partner about to join. Rather than writing a large document, the teams agree on a six-week plan. In the first week, an architect draws a C4 context diagram and a container diagram with the current team, identifying ten deployable units, three databases and seven external systems. Over the next weeks, they write retrospective ADRs for the dozen most important existing decisions, such as tenant isolation, the choice of message broker and the payment provider, marking them as "accepted, documented retrospectively" and recording what is known about the original reasoning. Runbooks are written for deployment, rollback, database restore and the five most frequent incidents, each tested during a short exercise. An onboarding guide describes how to set up the project locally; the first developer from the new partner follows it and finds four gaps, which are fixed the same day. From then on, every significant decision gets an ADR in the same pull request that implements it, and the definition of done includes updating affected diagrams and runbooks.

## Common Mistakes

- Writing large documents upfront that are never updated.
- Storing documentation separately from the code.
- Documenting what the code does instead of why decisions were made.
- Editing old ADRs instead of superseding them.
- Diagrams with mixed abstraction levels that confuse readers.
- Runbooks that have never been tested.
- No ownership or definition of done for documentation.
- Leaving integration mappings and partner contacts undocumented.
- Publishing AI-generated documentation without review.

Documentation is a gift to the next person who works on the system, and very often that person is you, a year later, with no memory of why things are the way they are. Short decision records, clear diagrams and tested runbooks are the cheapest insurance against that moment.

## Compliance and Audit Benefits

Regulations and standards increasingly expect organisations to demonstrate how systems are designed and operated. ISO/IEC 27001 audits ask for documented secure development and change management, NIS2 and DORA require evidence of risk management and operational resilience, and the Cyber Resilience Act requires technical documentation for products in scope. A living set of ADRs, diagrams, runbooks and security documentation, versioned alongside the code, provides much of this evidence with little extra effort. Auditors appreciate seeing when and why a security-relevant decision was made, and teams avoid the stressful scramble of writing documentation just before an audit.

## Documentation Reviews in Practice

Make documentation review a normal part of code review. Reviewers ask a few simple questions: does this change affect an architecture decision, a diagram, a runbook or an API? If so, has the documentation been updated? Is a new ADR needed? Lightweight pull request templates with these questions remind authors and reviewers without adding bureaucracy. For larger architectural changes, a short design review meeting before implementation, with the draft ADR as the agenda, often saves weeks of rework.

## How Manifera Documents Software

Manifera builds documentation into delivery: ADRs for significant decisions, C4 diagrams, runbooks, onboarding guides and generated API references, all stored in client-owned repositories and updated as part of the definition of done. This keeps systems understandable for client teams and makes handovers straightforward. Our architects work with clients from our Amsterdam office at Herengracht 420, and our engineering teams in Ho Chi Minh City maintain documentation alongside the code. Since 2014 we have delivered more than 160 projects for over 120 clients. Talk to one of our senior architects, or explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO inheriting a codebase) Where should we start documenting an undocumented system?

Draw C4 context and container diagrams, write retrospective ADRs for the most important existing decisions, create runbooks for deployment and common incidents and test an onboarding guide with a new developer.

### (Scenario: Architect) How long should an ADR be?

Usually one to two pages: context, decision, options considered and consequences. Short enough to write in an hour and read in five minutes.

### (Scenario: Engineering manager) How do we keep documentation from going stale?

Store it with the code, update it in the same pull requests as code changes, assign owners, include it in the definition of done and review key documents periodically.

### (Scenario: Procurement manager outsourcing development) What documentation should we require from a supplier?

ADRs for significant decisions, architecture diagrams, runbooks, onboarding guides and API documentation, stored in repositories you own and updated with every release.

### (Scenario: Marketing manager of a software company) Does internal documentation affect our public image?

Indirectly. Teams with good documentation ship more reliably and can publish accurate technical content and API docs. CEO Herre Roelevink notes that clear public documentation also helps search engines and AI assistants explain your product correctly to prospective customers.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO inheriting a codebase) Where should we start documenting an undocumented system?", "acceptedAnswer": {"@type": "Answer", "text": "C4 diagrams, retrospective ADRs, runbooks and a tested onboarding guide."}},
    {"@type": "Question", "name": "(Scenario: Architect) How long should an ADR be?", "acceptedAnswer": {"@type": "Answer", "text": "Usually one to two pages."}},
    {"@type": "Question", "name": "(Scenario: Engineering manager) How do we keep documentation from going stale?", "acceptedAnswer": {"@type": "Answer", "text": "Store it with code, update in pull requests, assign owners and review periodically."}},
    {"@type": "Question", "name": "(Scenario: Procurement manager outsourcing development) What documentation should we require from a supplier?", "acceptedAnswer": {"@type": "Answer", "text": "ADRs, diagrams, runbooks, onboarding guides and API docs in client-owned repositories."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager of a software company) Does internal documentation affect our public image?", "acceptedAnswer": {"@type": "Answer", "text": "Indirectly, through reliable delivery and accurate public docs."}}
  ]
}
</script>
