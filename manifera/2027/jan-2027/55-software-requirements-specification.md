---
title: "Software Requirements Specification for Outsourced Projects: What to Write Before Sprint One"
keywords: "software requirements specification, srs for outsourced projects, requirements document template, non-functional requirements, acceptance criteria"
buyer_stage: "Consideration"
target_persona: "Product Owner / Project Manager"
---

# Software Requirements Specification for Outsourced Projects: What to Write Before Sprint One

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Software Requirements Specification for Outsourced Projects: What to Write Before Sprint One",
  "description": "A practical guide to writing a software requirements specification for outsourced development: why requirements matter more across organisations, how much to specify before starting in an agile project, the structure of a lean SRS, business goals and scope, users and roles, user journeys, functional requirements and acceptance criteria, business rules, data and integrations, non-functional requirements using ISO 25010 quality characteristics, constraints, compliance, prototypes, keeping requirements alive during development and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-01-28",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/software-requirements-specification"},
  "citation": [
    {"@type": "CreativeWork", "name": "ISO/IEC/IEEE 29148: Requirements engineering", "url": "https://www.iso.org/standard/72089.html"},
    {"@type": "CreativeWork", "name": "ISO/IEC 25010 product quality model", "url": "https://iso25000.com/index.php/en/iso-25000-standards/iso-25010"},
    {"@type": "CreativeWork", "name": "Cucumber: Gherkin reference", "url": "https://cucumber.io/docs/gherkin/reference/"},
    {"@type": "CreativeWork", "name": "The C4 model for visualising software architecture", "url": "https://c4model.com/"}
  ]
}
</script>

The first weeks of an outsourced software project often decide its outcome. If the development team starts with a vague idea, a handful of screenshots and a deadline, they will fill gaps with assumptions. Some assumptions will be wrong, and the client will discover this at the first demo, or worse, after launch. On the other hand, a two-hundred-page specification written months before development is outdated by the time the team reads it, and it gives a false sense of certainty.

A good software requirements specification for an outsourced project sits between those extremes. It captures what must be understood before the first sprint: goals, scope, users, key flows, business rules, integrations, quality requirements and constraints. Details evolve during development. This guide explains what to write before sprint one and how to keep it useful.

## Key Takeaways

- **Requirements matter more across organisations**, because informal knowledge does not travel.
- **Write a lean SRS**: enough to start with shared understanding, not every detail upfront.
- **Start with goals, scope and users**, then describe key user journeys and business rules.
- **Specify non-functional requirements explicitly**: performance, security, availability, accessibility and compliance.
- **Document data and integrations early**, because they often carry the largest risks.
- **Use acceptance criteria and examples** to make requirements testable.
- **Keep the specification alive** in the backlog and shared documentation throughout the project.

## Why Requirements Matter More in Outsourced Projects

In an in-house team, developers can walk to the sales department, overhear conversations about customers and absorb context over years. An outsourced team, especially one working in another country and time zone, lacks that context. Every unstated assumption becomes a risk:

- **Domain knowledge**: industry terms, regulations and edge cases that seem obvious to insiders.
- **Implicit expectations**: performance, design quality, browser support or language requirements nobody wrote down.
- **Existing systems**: integrations, data quirks and legacy constraints.
- **Decision authority**: who can approve changes, priorities and trade-offs.

A specification makes this explicit. It also forms the basis for estimates, contracts and acceptance, which matter more when two organisations are involved.

## How Much to Specify in an Agile Project

Agile development does not mean no documentation. It means specifying at the right time and level of detail. Before sprint one, aim for:

- **Complete at the top level**: goals, scope, users, main journeys, key business rules, integrations and non-functional requirements.
- **Detailed for the first releases**: user stories and acceptance criteria for the first few sprints.
- **Outline for later work**: epics and open questions, to be refined closer to development.

The ISO/IEC/IEEE 29148 standard describes requirements engineering processes and the characteristics of good requirements, such as being necessary, unambiguous, consistent, feasible and verifiable. These characteristics apply regardless of format.

## Structure of a Lean SRS

A practical structure for outsourced projects:

1. Purpose and business goals
2. Scope and out of scope
3. Stakeholders, users and roles
4. User journeys and key scenarios
5. Functional requirements and acceptance criteria
6. Business rules
7. Data model and data migration
8. Integrations
9. Non-functional requirements
10. Constraints and assumptions
11. Compliance and legal requirements
12. Open questions and decisions log

The document may be twenty to fifty pages for a medium-sized project, supported by designs, diagrams and a backlog.

## Purpose, Goals and Scope

Start with why the software is being built:

- **Business goals**, such as reducing order processing time, enabling self-service for customers or replacing an end-of-life system.
- **Success measures**, such as processing time per order, share of self-service requests or user adoption.
- **Scope**: the processes, users and functions included in this project.
- **Out of scope**: what will explicitly not be built now, which prevents scope creep and misunderstandings.

Goals help the development team make sensible decisions when details are unclear, and they give everyone a shared reference when priorities must be traded off later.

## Users and Roles

Describe who will use the system:

- **User groups**, such as customers, account managers, warehouse staff, administrators and partners.
- **Their goals and context**: devices, frequency of use, technical skill, language and accessibility needs.
- **Roles and permissions**: what each role may see and do.

A role and permission matrix prevents later surprises, especially in B2B systems with complex access rules.

## User Journeys and Key Scenarios

Describe the most important journeys end to end, for example:

- A customer registers, places an order, pays and tracks delivery.
- An account manager approves a special price request.
- A warehouse employee picks and ships an order.
- An administrator onboards a new partner.

For each journey, describe the steps, the information involved, decision points and exceptions. Journeys give the team a picture of how features fit together, which individual user stories cannot provide.

## Functional Requirements and Acceptance Criteria

Express functional requirements as user stories or feature descriptions with acceptance criteria. Acceptance criteria make requirements testable. Examples in the Given-When-Then format, used in behaviour-driven development and described in the Gherkin reference, work well:

- Given a customer with an open credit limit of 5,000 euros, when they place an order of 6,000 euros, then the order is placed on hold and the account manager is notified.

Include edge cases and error situations: what happens with missing data, cancelled payments, duplicate submissions or unavailable external systems. Edge cases are where outsourced teams most need guidance.

## Business Rules

Business rules deserve their own section, because they often span many features:

- Pricing and discount rules.
- Approval thresholds and workflows.
- Validation rules for data.
- Calculation rules for taxes, fees or commissions.
- Status transitions, such as when an order may be cancelled.

Write rules precisely, with examples, and name an owner who can answer questions. Decision tables are useful for rules with many conditions.

## Data Model and Data Migration

Describe the main entities and their relationships, such as customers, contacts, products, orders and invoices, with key attributes and identifiers. If data must be migrated from existing systems, document:

- Source systems and data volumes.
- Data quality issues known today.
- Mapping rules and transformations.
- Historical data to migrate and what can be archived.
- Validation and reconciliation expectations.

Data migration is frequently underestimated; including it in the specification prompts early analysis.

## Integrations

For each integration with other systems, document:

- The system, owner and contact.
- The direction and type of data exchanged.
- Frequency or triggers, such as real time, hourly or nightly.
- Technical interface, such as REST API, file exchange or events, with documentation.
- Error handling expectations.
- Test environments available.

Integrations often carry the largest technical risks and dependencies on third parties, so identify them before development starts.

## Non-Functional Requirements

Non-functional requirements describe how well the system must work. They are often forgotten, which leads to disputes later. The ISO/IEC 25010 quality model lists characteristics such as functional suitability, performance efficiency, compatibility, usability, reliability, security, maintainability and portability. Translate them into concrete, measurable requirements:

| Area | Example requirement |
| --- | --- |
| Performance | Search results appear within one second for 95 percent of requests with up to 200 concurrent users |
| Availability | The customer portal is available 99.5 percent of the time per month, excluding agreed maintenance |
| Security | All users authenticate with SSO via the company identity provider; customers use MFA |
| Accessibility | Public pages meet WCAG 2.1 level AA |
| Browser and device support | Latest two versions of major browsers; responsive design for tablets and phones |
| Localisation | Dutch and English interface; dates and currency in Dutch format |
| Data retention | Order data retained for seven years; logs for 90 days |
| Recovery | RTO four hours, RPO one hour for order processing |

Vague statements like "the system must be fast and secure" are not requirements. Measurable ones can be designed, tested and accepted.

## Constraints and Assumptions

Document constraints that limit solutions:

- Technology standards, such as preferred cloud provider, languages or frameworks.
- Hosting and data residency requirements, such as EU regions only.
- Budget and timeline constraints.
- Existing licences and systems that must be used.

List assumptions explicitly, such as "the ERP vendor will provide API access by month two", so that risks are visible and can be monitored.

## Compliance and Legal Requirements

Identify applicable regulations early:

- **GDPR**: personal data processed, legal bases, retention, data subject rights, processor agreements.
- **Accessibility**: the European Accessibility Act for many consumer-facing products and services since 28 June 2025.
- **Sector rules**: such as NIS2 obligations for entities in scope, DORA for financial entities, or medical device regulation.
- **E-invoicing and tax rules**, where financial documents are generated.
- **AI Act**, if AI functionality is included.

Compliance requirements often translate into functional and non-functional requirements, such as consent management, audit logging or data export functions.

## Prototypes, Designs and Diagrams

Words alone are not enough. Supplement the specification with:

- **Wireframes or clickable prototypes** for key screens and journeys.
- **Process diagrams** for workflows and approvals.
- **Context and container diagrams**, for example using the C4 model, showing the system, users and external systems.
- **Example documents**, such as invoices, reports or emails.

Prototypes tested with real users before development starts reduce rework significantly and expose missing requirements early.

## Open Questions and Decisions

Every specification has gaps. Make them visible in a list of open questions with owners and target dates, and record decisions with dates and rationale. This log becomes valuable during development, when people ask why something was decided.

## Keeping Requirements Alive

Once development starts, requirements evolve:

- **Move detailed requirements into the backlog** as user stories with acceptance criteria.
- **Keep the SRS as an overview** of goals, scope, journeys, business rules, integrations and non-functional requirements, updated when decisions change.
- **Link backlog items** to relevant sections.
- **Review changes** with the product owner and assess impact on budget and timeline.
- **Use demos** to validate understanding continuously.

A specification that is never updated after sprint one quickly becomes misleading.

## Running a Discovery Phase

Many outsourced projects begin with a discovery phase of two to six weeks dedicated to producing the specification together. A typical discovery includes stakeholder interviews, workshops on user journeys and business rules, analysis of existing systems and data, technical spikes for risky integrations, prototype design and testing with users, and an architecture outline. The partner's business analyst, architect and designer work with your product owner and domain experts. The outcome is the lean SRS, a prioritised backlog for the first releases, an architecture sketch, a risk list and an estimate with ranges. Discovery is also a low-risk way to test collaboration with a new partner before committing to a full build: you see how they ask questions, challenge assumptions and document decisions.

## Writing Requirements That Travel Well

Requirements for an international team should be easy to understand for readers whose first language may not be English or Dutch. Use short sentences, consistent terminology from a glossary, concrete examples and visual aids. Avoid internal abbreviations without explanation, ambiguous words such as "fast", "user-friendly" or "etc." and references to knowledge that exists only in people's heads. A glossary of domain terms with definitions and translations, for example Dutch terms used in your business alongside English equivalents, prevents many misunderstandings.

## Using the SRS for Estimates and Contracts

A good specification enables better estimates. Partners can identify complexity, risks and unknowns, and propose phased plans. For contracts, the specification can serve as the basis for scope, with change procedures for evolving requirements. Avoid treating it as a rigid fixed-scope contract in agile projects; instead, use it to agree on goals, priorities and a budget framework.

## Common Mistakes

- Starting development with only a few slides and verbal explanations.
- Writing exhaustive specifications that nobody reads or updates.
- Omitting non-functional requirements.
- Describing solutions instead of needs, which limits better alternatives.
- Ignoring data migration and integrations.
- No clear owner for answering questions.

## How Manifera Helps Specify Outsourced Projects

Manifera starts projects with a discovery phase in which we work with your stakeholders to define goals, scope, users, journeys, business rules, integrations and non-functional requirements, supported by prototypes and architecture diagrams. Since 2014 we have delivered more than 160 projects for over 120 clients. Our business analysts and architects work from our office at Herengracht 420 in Amsterdam and our development centre in Ho Chi Minh City, turning the specification into a backlog the team can deliver. Learn more about our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Product owner preparing a project) How detailed should our requirements be before development starts?

Complete at the top level, detailed for the first few sprints and outlined for later work. Goals, scope, journeys, business rules, integrations and non-functional requirements should be clear before sprint one.

### (Scenario: Project manager using agile) Do we still need an SRS if we use Scrum?

Yes, in a lean form. It provides shared understanding and context that individual user stories cannot, especially for an outsourced team.

### (Scenario: IT manager worried about performance) How do we specify non-functional requirements?

Make them measurable, such as response times under defined load, availability percentages, security controls and accessibility levels, using ISO 25010 characteristics as a checklist.

### (Scenario: CFO reviewing proposals) Can a specification reduce project costs?

Yes. Clear requirements improve estimates, reduce rework and prevent disputes. A short discovery phase is usually much cheaper than correcting misunderstandings later.

### (Scenario: Marketing director focused on AI visibility) Should SEO and AI visibility be in the requirements?

Yes, for public-facing systems. Include requirements for server-rendered content, structured data, metadata and performance. CEO Herre Roelevink recommends specifying these from the start, because retrofitting visibility features is more expensive.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Product owner preparing a project) How detailed should our requirements be before development starts?", "acceptedAnswer": {"@type": "Answer", "text": "Complete at top level, detailed for the first sprints, outlined for later work."}},
    {"@type": "Question", "name": "(Scenario: Project manager using agile) Do we still need an SRS if we use Scrum?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, in a lean form."}},
    {"@type": "Question", "name": "(Scenario: IT manager worried about performance) How do we specify non-functional requirements?", "acceptedAnswer": {"@type": "Answer", "text": "Make them measurable using ISO 25010 as a checklist."}},
    {"@type": "Question", "name": "(Scenario: CFO reviewing proposals) Can a specification reduce project costs?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, through better estimates and less rework."}},
    {"@type": "Question", "name": "(Scenario: Marketing director focused on AI visibility) Should SEO and AI visibility be in the requirements?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, for public-facing systems."}}
  ]
}
</script>
