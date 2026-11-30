---
title: "Replatforming Legacy Software: Rehost, Replatform or Rebuild?"
keywords: "replatforming legacy software, legacy application modernization services, legacy software migration company, rehost vs replatform vs refactor, strangler fig migration"
buyer_stage: "Consideration"
target_persona: "IT Manager / CIO"
---

# Replatforming Legacy Software: Rehost, Replatform or Rebuild?

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Replatforming Legacy Software: Rehost, Replatform or Rebuild?",
  "description": "A decision framework for IT managers and CIOs facing ageing business applications: the migration strategies from retire to rebuild, what replatforming really means, how to assess business value and technical health, the strangler fig approach for incremental change, data migration, risk management, cost and timeline expectations and how to choose a modernisation partner.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-01-05",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/replatforming-legacy-software"},
  "citation": [
    {"@type": "CreativeWork", "name": "AWS Prescriptive Guidance: Migration strategies", "url": "https://docs.aws.amazon.com/prescriptive-guidance/latest/large-migration-guide/migration-strategies.html"},
    {"@type": "CreativeWork", "name": "Martin Fowler: Strangler Fig Application", "url": "https://martinfowler.com/bliki/StranglerFigApplication.html"},
    {"@type": "CreativeWork", "name": "Microsoft Cloud Adoption Framework", "url": "https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/"}
  ]
}
</script>

Every organisation has one: the application that runs a core process, was built ten or fifteen years ago, works mostly, and that everyone is slightly afraid of. It runs on an operating system nobody wants to patch, uses a framework that lost support years ago and depends on two people who know where the bodies are buried. Leadership asks whether it should be "moved to the cloud" or "rebuilt". The honest answer is that replatforming legacy software is not one decision but several, and the best path is rarely the most dramatic one.

This guide gives IT managers and CIOs a framework to decide between the options, and a way to modernise without betting the business on a big-bang rewrite.

## Key Takeaways

- **There are more options than rehost or rebuild**: retire, retain, rehost, relocate, repurchase, replatform and refactor.
- **Replatforming changes the foundation**, such as runtime, database or hosting, without rewriting the application.
- **Decide per application, and sometimes per component**, based on business value and technical health.
- **Incremental modernisation**, such as the strangler fig approach, reduces risk compared to big-bang rewrites.
- **Data migration and integrations** are usually the hardest parts.
- **Fund modernisation as a programme** with measurable milestones, not as one large project.

## The Migration Strategies

AWS Prescriptive Guidance describes a set of migration strategies commonly referred to as the "7 Rs". Microsoft's Cloud Adoption Framework uses similar concepts. In plain terms:

| Strategy | What it means | Typical use |
| --- | --- | --- |
| Retire | Switch off the application | Low-value systems, duplicated functionality |
| Retain | Keep as is, for now | Stable systems with low risk, or awaiting a later decision |
| Rehost | Move to new infrastructure with minimal changes | Data centre exit, quick wins |
| Relocate | Move to another hosting platform without changes | Specific platform moves, such as virtualisation platforms |
| Repurchase | Replace with a SaaS or commercial product | Commodity processes such as HR or CRM |
| Replatform | Change runtime, database or hosting model with limited code changes | Unsupported runtimes, managed databases, containers |
| Refactor or rebuild | Change architecture or rewrite | Strategic systems that limit the business |

Most organisations use several strategies across their portfolio. The mistake is to pick one label for everything.

## What Replatforming Really Involves

Replatforming sits between rehosting and rebuilding. Typical replatforming changes:

- Moving from an unsupported runtime to a supported version, such as an old framework version to a current long-term-support release.
- Moving a self-managed database to a managed database service.
- Containerising an application so it can run on modern infrastructure.
- Replacing a proprietary component, such as a message queue or search engine, with a managed or open alternative.
- Introducing a CI/CD pipeline and infrastructure as code.

The application's business logic stays largely the same. That makes replatforming less risky than a rebuild, while still removing many of the operational and security problems of legacy systems.

## Assessing Each Application

Score each application on two dimensions.

**Business value.** How critical is the process it supports? How often does it need to change? Is it a differentiator or a commodity? What would happen if it were unavailable for a day?

**Technical health.** Are the runtime, framework and operating system supported? How good are tests, documentation and code quality? How hard is it to deploy changes? Are there security vulnerabilities that cannot be fixed? How many people understand it?

The combination suggests a direction:

- **High value, good health**: retain and invest incrementally.
- **High value, poor health**: replatform first, then refactor the parts that limit the business.
- **Low value, good health**: retain or repurchase when convenient.
- **Low value, poor health**: retire or repurchase.

## Why Big-Bang Rewrites Fail

Rewriting a large system from scratch is tempting: start clean, use modern technology, fix all past mistakes. In practice, rewrites often take far longer than planned, because the old system contains years of business rules nobody documented. While the rewrite runs, the old system still needs changes, which must be implemented twice. The new system goes live late, with missing features, and users lose confidence.

That does not mean rewrites are never right. It means they should be split into smaller steps that deliver value along the way.

## The Strangler Fig Approach

Martin Fowler's description of the strangler fig application captures an incremental alternative: build new functionality around the edges of the old system, gradually route traffic and responsibilities to the new parts and retire the old system piece by piece. In practice:

1. **Put a facade in front** of the legacy system, such as an API gateway or routing layer.
2. **Choose a first slice** with clear boundaries and business value, for example customer self-service or reporting.
3. **Build the slice on the new platform**, integrated with the legacy system's data.
4. **Route users or requests** for that slice to the new implementation.
5. **Repeat** for the next slice, retiring legacy parts as they become unused.

Each step is small enough to test, release and roll back. The organisation sees progress every few months instead of waiting years.

## Building the Business Case

Modernisation competes with new features for budget, so the business case must be concrete. Quantify the cost of staying: extended support fees for outdated software, the time engineers spend on workarounds, incidents and their impact on revenue or operations, security risks that cannot be mitigated and features the business cannot launch because the system cannot change. Then quantify the benefits of each option: lower hosting and licence costs, faster delivery, reduced incident rates and improved compliance. Present ranges rather than single numbers, and be explicit about the assumptions. A business case that shows the cost of doing nothing usually makes the decision much easier for leadership.

## A Worked Decision for One Application

Consider a typical order management application: built on an old framework version, running on a self-managed server with an unsupported operating system, used daily by forty people, integrated with an ERP and a warehouse system and changed a few times per month. The business logic is valuable and mostly correct; the main problems are security patching, slow deployments and the dependence on one senior developer.

A sensible plan would replatform first: upgrade the framework to a supported long-term version, containerise the application, move the database to a managed service, add a CI/CD pipeline and characterisation tests around the most important flows. That removes the urgent risks within a few months. Only then would the team refactor the parts that limit the business, such as the integration with the warehouse system, using a strangler approach. A full rewrite would delay the security fixes by a year or more and add little value early on.

## Running Old and New Side by Side

During incremental modernisation, old and new components coexist for a while. That requires clear rules: which system is the source of truth for each type of data, how changes are synchronised, how users know which interface to use and how support teams handle issues that span both. Keep the coexistence period as short as practical, but plan it explicitly. Many modernisation problems come from coexistence that was never designed and simply happened.

## When Repurchasing Is the Better Answer

Sometimes the best modernisation is to stop maintaining custom software at all. If a legacy application supports a process that is no longer a differentiator, such as standard HR administration, time registration or basic CRM, a commercial SaaS product may serve it better and more cheaply. The work then shifts to configuration, data migration, integrations and change management. Be honest about which processes are truly unique to your business; custom software is most valuable where it supports what makes you different.

## Data Migration

Data is usually the hardest part. Legacy databases contain inconsistent records, undocumented codes, historical exceptions and integrations that write directly into tables. Plan data migration as its own workstream: profile the data early, define mapping and cleansing rules with business owners, rehearse migrations repeatedly, reconcile results with counts and checksums and define how long old and new data coexist. In incremental approaches, synchronising data between old and new components for a period is often necessary.

## Integrations

Legacy systems are often connected to many others through file exports, shared databases, custom interfaces and manual steps. Map every integration, including undocumented ones discovered through logs and interviews. Decide for each whether it moves, is replaced by an API or is retired. Integrations are a common source of surprises late in a project; discovering them early saves months.

## Security and Compliance Drivers

Unsupported runtimes and operating systems no longer receive security patches, which is a growing problem under regulations such as NIS2, implemented in the Netherlands through the Cyberbeveiligingswet since August 2026, and in customer security questionnaires. Replatforming to supported versions is often justified by security alone. Document the risk of staying, so the decision is made consciously by the business, not by default.

## Cost and Timeline Expectations

Rehosting can take weeks per application. Replatforming typically takes months, depending on code size and test coverage. Refactoring or rebuilding strategic systems is a multi-quarter programme, best delivered in slices. The biggest cost drivers are code size and complexity, test coverage, data quality, the number of integrations and how much the business wants to change at the same time. Separating "move to a modern platform" from "change how the business works" keeps scope manageable.

## Risk Management

- **Characterisation tests**: capture current behaviour before changing anything.
- **Parallel runs**: run old and new side by side and compare outputs for critical processes.
- **Feature toggles and routing**: switch traffic gradually and roll back quickly.
- **Rehearsed cut-overs**: practise migration and rollback in a test environment.
- **Business involvement**: users validate each slice before it replaces the old one.

## Organising the Programme

Treat modernisation as a programme with a roadmap, a steering group from business and IT, a backlog of slices with business value and technical risk, and regular reviews. Fund it in stages with clear milestones, such as "runtime supported", "customer portal migrated" or "legacy reporting retired", rather than one large budget for an undefined end state.

## The People Side

Legacy systems are often maintained by long-serving colleagues who understand them deeply. Involve them in the modernisation, recognise their knowledge and give them roles in the new platform. Their insight into business rules and edge cases is irreplaceable, and their support affects how the rest of the organisation views the change. Modernisation that sidelines these people risks losing knowledge and goodwill at the moment both are most needed.

## Licensing and Vendor Dependencies

Many legacy systems depend on commercial components: databases, reporting tools, middleware and libraries whose licences may be expensive, tied to specific hardware or no longer sold. Map these dependencies early. Replatforming can remove costly licences, for example by moving to an open-source database or a managed cloud service, but it can also introduce new subscription costs. Include licence changes in the business case and check contract terms for exit fees or notice periods.

## Measuring Progress

Use measurable indicators: percentage of functionality running on the new platform, number of legacy components retired, deployment frequency and lead time, incident rates, infrastructure and licence costs and user satisfaction. Report them to the steering group every quarter. Visible progress keeps funding and support stable over the multi-year horizon that larger modernisations require.

## Choosing a Modernisation Partner

Look for a partner who:

- Starts with an assessment of the portfolio and the specific application.
- Proposes incremental options, not only a rewrite.
- Has experience with your legacy technology as well as the target platform.
- Treats data migration and integrations as first-class workstreams.
- Builds tests and documentation as part of the work.
- Can work alongside your existing team and transfer knowledge.

## How Manifera Modernises Legacy Applications

Since 2014, Manifera has helped European organisations modernise business applications, from runtime upgrades and database migrations to incremental rebuilds of strategic systems, across more than 160 delivered projects. Our [custom software development](https://www.manifera.com/services/custom-software-development/) teams start with an assessment of business value and technical health, propose a strategy per application and deliver in slices with characterisation tests, parallel runs and rehearsed cut-overs. Programmes are governed from our Amsterdam office at Herengracht 420, with engineering from our development centre in Ho Chi Minh City. For infrastructure moves, see our [migration to NL and Euro cloud](https://www.manifera.com/services/migration-to-nl-euro-cloud-en/) service.

## Frequently Asked Questions (FAQ)

### (Scenario: CIO under pressure to move to the cloud) Is rehosting legacy software to the cloud enough?

It can be a sensible first step, for example to exit a data centre quickly. It does not fix unsupported runtimes, poor deployability or architectural limits. Many organisations rehost first and replatform or refactor afterwards.

### (Scenario: IT manager choosing between options) When should we replatform instead of rebuild?

When the business logic is still valuable and broadly correct, but the runtime, database or hosting is outdated. Replatforming removes operational and security risks with far less risk than a rewrite.

### (Scenario: CFO evaluating a rewrite proposal) Why do big-bang rewrites so often overrun?

Because legacy systems contain undocumented business rules, the old system keeps changing during the rewrite and value is delivered only at the end. Incremental approaches deliver value in slices and reduce risk.

### (Scenario: Operations director worried about data) How do we migrate decades of inconsistent data?

Profile data early, define mapping and cleansing rules with business owners, rehearse migrations repeatedly and reconcile results. Treat data migration as a dedicated workstream.

### (Scenario: Digital director considering customer-facing systems) Does modernising legacy applications help SEO and AI visibility?

For customer-facing parts, yes. Modern platforms make it easier to deliver fast pages, structured data and stable URLs. CEO Herre Roelevink advises planning URL redirects and content migration from the start, so search engines and AI answer engines keep finding your content while the platform underneath changes.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CIO under pressure to move to the cloud) Is rehosting legacy software to the cloud enough?", "acceptedAnswer": {"@type": "Answer", "text": "A sensible first step, but it does not fix unsupported runtimes or architecture."}},
    {"@type": "Question", "name": "(Scenario: IT manager choosing between options) When should we replatform instead of rebuild?", "acceptedAnswer": {"@type": "Answer", "text": "When business logic is valuable but the foundation is outdated."}},
    {"@type": "Question", "name": "(Scenario: CFO evaluating a rewrite proposal) Why do big-bang rewrites so often overrun?", "acceptedAnswer": {"@type": "Answer", "text": "Undocumented rules, parallel changes and value delivered only at the end."}},
    {"@type": "Question", "name": "(Scenario: Operations director worried about data) How do we migrate decades of inconsistent data?", "acceptedAnswer": {"@type": "Answer", "text": "Profile, define rules with business owners, rehearse and reconcile."}},
    {"@type": "Question", "name": "(Scenario: Digital director considering customer-facing systems) Does modernising legacy applications help SEO and AI visibility?", "acceptedAnswer": {"@type": "Answer", "text": "Yes for customer-facing parts; plan redirects and content migration."}}
  ]
}
</script>
