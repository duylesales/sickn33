---
title: "Threat Modeling for Software Projects: A Practical STRIDE Workshop for Product Teams"
keywords: "threat modeling stride, threat modeling for software projects, stride threat model example, secure design review, threat modeling workshop"
buyer_stage: "Consideration"
target_persona: "Software Architect / Security Lead"
---

# Threat Modeling for Software Projects: A Practical STRIDE Workshop for Product Teams

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Threat Modeling for Software Projects: A Practical STRIDE Workshop for Product Teams",
  "description": "A hands-on guide to threat modeling for software projects using STRIDE: the four key questions, when to threat model, preparing a data flow diagram with trust boundaries, applying STRIDE per element, a worked example for a B2B ordering portal, rating and prioritising threats, choosing mitigations, turning results into backlog items, keeping models current, tooling, distributed teams and common pitfalls.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-13",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/threat-modeling-stride"},
  "about": [{"@type": "Thing", "name": "Threat modeling"}, {"@type": "Thing", "name": "STRIDE"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Threat Modeling Manifesto", "url": "https://www.threatmodelingmanifesto.org/"},
    {"@type": "CreativeWork", "name": "OWASP: Threat Modeling", "url": "https://owasp.org/www-community/Threat_Modeling"},
    {"@type": "CreativeWork", "name": "OWASP Threat Modeling Cheat Sheet", "url": "https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html"},
    {"@type": "CreativeWork", "name": "Microsoft Learn: Threat Modeling Tool threats (STRIDE)", "url": "https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-threats"},
    {"@type": "CreativeWork", "name": "OWASP ASVS", "url": "https://owasp.org/www-project-application-security-verification-standard/"}
  ]
}
</script>

Most security problems found in penetration tests were visible on a whiteboard months earlier. The admin panel reachable from the internet, the integration account with full database rights, the export function that anyone logged in could call, the webhook endpoint that trusted every request: none of these are subtle coding errors. They are design decisions that nobody questioned from an attacker's point of view.

Threat modeling is the structured practice of asking that question before the code is written, and again when the design changes. It does not require a security department or expensive tools. A product team with a whiteboard, a diagram and ninety minutes can identify the threats that matter most and decide what to do about them. This guide explains how to run a practical threat modeling workshop with STRIDE, using a realistic example, and how to turn the results into backlog items rather than a document that nobody reads.

## Key Takeaways

- **Threat modeling answers four questions**: what are we working on, what can go wrong, what are we going to do about it, and did we do a good enough job?
- **Start from a data flow diagram** with trust boundaries; most threats appear where data crosses a boundary.
- **STRIDE gives structure**: spoofing, tampering, repudiation, information disclosure, denial of service and elevation of privilege.
- **Prioritise by risk** and choose proportionate mitigations; not every threat needs a fix.
- **Results belong in the backlog** as stories, acceptance criteria and tests.
- **Keep it lightweight and repeated**: update the model when the design changes.

## The Four Questions

The Threat Modeling Manifesto, written by a group of practitioners, summarises threat modeling in four questions:

1. **What are we working on?** A shared understanding of the system, usually as a diagram.
2. **What can go wrong?** Systematic identification of threats.
3. **What are we going to do about it?** Decisions on mitigations, acceptance or transfer.
4. **Did we do a good enough job?** Reflection and validation.

These questions keep the exercise practical. You do not need a perfect model; you need a useful one.

## When to Threat Model

Good moments include:

- **At the start of a project**, during architecture design.
- **Before building a significant new feature**, especially one involving authentication, payments, personal data, file handling, integrations or administrative functions.
- **When the architecture changes**, such as moving to the cloud, adding a public API or introducing AI components.
- **After an incident**, to understand what the design missed.
- **Before a penetration test**, to focus testing on the riskiest areas.

The OWASP threat modeling resources recommend integrating threat modeling into the development lifecycle rather than treating it as a one-off audit.

## Preparing: The Data Flow Diagram

A data flow diagram shows how data moves through the system. It uses a few element types:

| Element | Represents | Examples |
| --- | --- | --- |
| External entity | People or systems outside your control | Customers, administrators, ERP, payment provider |
| Process | Code that handles data | Web frontend, API, background worker |
| Data store | Where data rests | Database, file storage, cache, logs |
| Data flow | Movement of data | HTTPS request, message on a queue, file transfer |
| Trust boundary | Where trust level changes | Internet to application, application to database, company to partner |

Keep the diagram at a level where the whole team can understand it. One page is ideal. Mark trust boundaries clearly: they are where threats concentrate.

## STRIDE in Brief

STRIDE, originally developed at Microsoft and described in Microsoft's threat modeling documentation, is a mnemonic for six threat categories:

| Category | Violated property | Question to ask | Typical mitigations |
| --- | --- | --- | --- |
| Spoofing | Authentication | Can someone pretend to be another user or system? | Strong authentication, MFA, mutual TLS, signed requests |
| Tampering | Integrity | Can someone modify data or code in transit or at rest? | Input validation, integrity checks, TLS, access control on stores |
| Repudiation | Non-repudiation | Can someone deny an action because there is no trustworthy record? | Audit logs, tamper-resistant logging, signed transactions |
| Information disclosure | Confidentiality | Can someone read data they should not? | Authorisation, encryption, data minimisation, error handling |
| Denial of service | Availability | Can someone make the system unavailable? | Rate limiting, quotas, autoscaling, timeouts |
| Elevation of privilege | Authorisation | Can someone gain rights they should not have? | Least privilege, role checks on every action, sandboxing |

Apply STRIDE to each element and flow, especially where flows cross trust boundaries.

## A Worked Example: B2B Ordering Portal

Consider a portal where business customers place orders, view invoices and manage users. Components:

- **Customer users** in browsers, and **customer administrators** who manage their company's users.
- **Web frontend** and **API** hosted in the cloud.
- **Database** with customers, orders and invoices.
- **File storage** for invoice PDFs.
- **ERP integration** through a background worker exchanging orders and invoices.
- **Payment provider** for card payments, sending webhooks.
- **Internal administrators** who support customers.

Trust boundaries: internet to frontend and API; API to database and storage; worker to ERP; payment provider to webhook endpoint; internal admin access.

Applying STRIDE produces a list such as:

| Element or flow | STRIDE | Threat | Mitigation idea |
| --- | --- | --- | --- |
| Customer login | Spoofing | Credential stuffing with leaked passwords | Rate limiting, breached-password checks, MFA option, SSO for large customers |
| Invoice download | Information disclosure | User accesses another company's invoice by changing an identifier | Authorisation check on organisation for every request; non-guessable identifiers |
| Customer admin user management | Elevation of privilege | Customer admin grants themselves internal admin role | Separate role models for customer and internal admins; server-side validation |
| Order API | Tampering | Manipulated prices or quantities in requests | Recalculate prices server-side; validate quantities |
| Payment webhook | Spoofing | Forged webhook marks orders as paid | Verify signatures or fetch status from provider API |
| Order changes | Repudiation | Customer disputes having placed an order | Audit log with user, time, IP and order details |
| ERP worker | Elevation of privilege | Compromised worker credentials give full ERP access | Least-privilege integration account, secrets in vault, network restrictions |
| Search endpoint | Denial of service | Expensive queries overload database | Pagination limits, query timeouts, rate limiting |
| Internal admin access | Information disclosure | Support staff view more customer data than needed | Role-based access, access logging, just-in-time elevation |
| Error messages | Information disclosure | Stack traces reveal internal details | Generic error responses, detailed logs server-side only |

This list is the raw material for prioritisation and backlog items.

## Rating and Prioritising Threats

Not every threat deserves equal effort. Prioritise by:

- **Likelihood**: how easy is the attack, and how exposed is the component?
- **Impact**: what happens if it succeeds: data breach, financial loss, regulatory consequences, reputational damage?
- **Existing controls**: what is already in place?

A simple high, medium, low rating for likelihood and impact is usually sufficient for product teams. More formal schemes exist, but precision matters less than consistency and discussion. The authorisation flaw on invoice downloads, for example, is highly likely to be found and has high impact, so it is a top priority.

## Choosing Responses

For each prioritised threat, decide:

- **Mitigate**: implement controls that reduce likelihood or impact.
- **Eliminate**: remove the feature or data that creates the risk, such as not storing card data at all.
- **Transfer**: shift responsibility, for example by using a payment provider's hosted checkout.
- **Accept**: consciously accept low risks, documented with the risk owner's agreement.

Mitigations should be specific and testable. "Improve security of downloads" is not a mitigation; "every download request verifies that the invoice belongs to the user's organisation, covered by automated tests for two organisations" is.

## Turning Results Into Backlog Items

A threat model that ends as a document is wasted effort. Turn results into work:

- **Security stories** for new controls, such as implementing webhook signature verification.
- **Acceptance criteria** added to existing stories, such as authorisation checks on invoice endpoints.
- **Automated tests** that prove mitigations work, including negative tests for unauthorised access.
- **Architecture decisions** recorded, such as separating internal and customer admin roles.
- **Accepted risks** logged with owners and review dates.

Link threats to standard requirements where helpful. OWASP ASVS requirements, for instance, provide ready-made, testable formulations for many mitigations.

## Running the Workshop

A practical format for a product team:

1. **Preparation (30 minutes, architect)**: draft the data flow diagram and list assets.
2. **Walkthrough (15 minutes)**: the team confirms and corrects the diagram.
3. **Threat identification (45 minutes)**: go through elements and flows, applying STRIDE, writing threats on sticky notes or in a shared board.
4. **Prioritisation (20 minutes)**: rate likelihood and impact, select top threats.
5. **Responses (20 minutes)**: agree mitigations for top threats, assign owners.
6. **Follow-up (after the session)**: create backlog items and update documentation.

Include developers, testers, the product owner and, where possible, someone with security experience. Developers often know where the weak spots are; product owners understand business impact.

## Facilitation Tips That Make Sessions Work

The quality of a threat modeling session depends heavily on facilitation. A few practices help. Start by stating the scope clearly and writing it on the board, so the discussion does not drift into unrelated systems. Ask open questions per element rather than reading the STRIDE list mechanically: "how does the API know this request really comes from the ERP worker?" invites better answers than "any spoofing threats here?". Encourage quieter participants, often junior developers or testers, who frequently spot practical weaknesses. Park long technical debates and resolve them after the session. Capture threats in the language of the system, with concrete examples, so they can be turned into stories without reinterpretation. And end on time with a clear list of owners; a session that overruns tends to lose its follow-up.

## Assumptions and Dependencies

Every threat model rests on assumptions: that the identity provider enforces multi-factor authentication, that the cloud provider encrypts storage, that the ERP only accepts connections from a fixed network, that the payment provider signs webhooks. Write these assumptions down explicitly. They are part of the security design, and if one of them turns out to be false, several threats may become relevant at once. Assumptions about third-party services are particularly important to verify, because they are outside the team's control and can change with a contract or configuration update. Reviewing the assumption list is one of the quickest ways to check whether a threat model is still valid.

## Measuring the Value of Threat Modeling

Teams sometimes ask whether threat modeling is worth the time. Useful indicators include the number of design-level issues found before implementation, the share of penetration test findings that were already identified in the threat model, the time spent fixing security issues late in projects and the number of security stories created from sessions and completed. Over time, teams that threat model regularly see fewer serious findings in penetration tests, because the most obvious design weaknesses never reach production. Share these results with management to sustain support for the practice.

## Linking Threat Models to Compliance

Regulations and standards increasingly expect organisations to show that security was considered during design. NIS2 requires appropriate cybersecurity risk management measures, ISO/IEC 27001 includes secure development controls and privacy legislation requires data protection by design. A lightweight but documented threat model, linked to backlog items and tests, provides concrete evidence of this design-time consideration without creating a separate compliance bureaucracy.

## Keeping Threat Models Current

Systems evolve. Keep the model useful:

- **Store the diagram and threat list with the code or architecture documentation**, versioned.
- **Review when significant changes are planned**, as part of design discussions.
- **Add a threat modeling question to the definition of ready** for high-risk stories: does this change cross a trust boundary or affect sensitive data?
- **Update after incidents and penetration tests**, comparing findings with the model.

Small, frequent updates are better than large, rare reviews.

## Tooling

Simple tools work well: a whiteboard or online diagramming tool, a shared spreadsheet or board for threats and the issue tracker for follow-up. Dedicated threat modeling tools, such as Microsoft's Threat Modeling Tool and open-source alternatives, can generate threat lists from diagrams, which helps consistency in larger organisations. The OWASP Threat Modeling Cheat Sheet lists approaches and tools. Choose the lightest tooling that your teams will actually use.

## Threat Modeling in Distributed Teams

For teams spread across locations, such as product owners in Amsterdam and developers in Ho Chi Minh City, threat modeling works well online with a shared diagram and board. Schedule sessions within overlapping working hours, prepare diagrams in advance so time is spent on discussion and record decisions in writing. The written threat list becomes a shared reference that reduces misunderstandings about security expectations across teams.

## Threat Modeling Integrations and APIs

Integrations deserve special attention, because they cross organisational trust boundaries. For every integration, ask who initiates the connection, how each side authenticates the other, what happens if the partner system is compromised, what data the integration account can read or change beyond what it needs, how messages are validated and how failures are detected. Inbound webhooks, partner APIs and file drops are common entry points for attacks that bypass the user interface entirely. Outbound integrations matter too: if your system calls a URL provided by a user or partner, consider server-side request forgery, where an attacker tricks your server into calling internal resources. A short integration checklist, applied in every threat model, catches many of these issues.

## Starting a Threat Modeling Practice

Organisations new to threat modeling should start small. Pick one upcoming feature with clear security relevance, run a session with an experienced facilitator, turn the results into backlog items and review what happened at the end of the sprint. Then repeat with the next high-risk feature, gradually training team members to facilitate. Within a few months, threat modeling becomes a normal part of design discussions rather than a special event. Keep a simple template, with the diagram, the assumption list, the threat table and the follow-up links, so every team produces comparable results that are easy to review.

## Beyond STRIDE

STRIDE is a good starting point, but not the only lens:

- **Abuse cases** describe how a malicious user might misuse legitimate features, useful for business logic threats such as discount abuse or fake accounts.
- **Privacy threat modeling** focuses on personal data risks such as linkability and unawareness, complementing GDPR data protection impact assessments.
- **Attack trees** break down specific attacker goals into steps.
- **AI-specific threats**, such as prompt injection and data leakage, need consideration for systems using large language models.

Use the lens that fits the question.

## Common Pitfalls

- Trying to model the entire enterprise in one session.
- Diagrams so detailed that nobody can follow them.
- Endless threat lists without prioritisation.
- Mitigations that are vague and untestable.
- Results stored in documents that never reach the backlog.
- Treating threat modeling as a one-time compliance exercise.
- Leaving out integrations and administrative interfaces because they are "internal".
- Excluding the product owner, so business impact is guessed rather than known.

Threat modeling is most powerful when it feels ordinary: a regular conversation about how the system could be misused, held early enough that the answers still shape the design.

## How Manifera Integrates Threat Modeling

Manifera runs threat modeling workshops at the start of projects and before high-risk features, with architects and developers from our teams in Ho Chi Minh City and stakeholders coordinated through our Amsterdam office at Herengracht 420. Results become backlog items, acceptance criteria and automated tests, and models are updated as systems evolve. Since 2014 we have delivered more than 160 projects for over 120 clients. Talk to one of our senior architects about secure design, or explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Product owner new to security) Do we need a security expert to threat model?

It helps, but it is not required to start. A product team with a clear diagram, STRIDE as a guide and an experienced facilitator can identify the most important threats. Involve specialists for high-risk systems.

### (Scenario: Architect planning a project) How long does a threat modeling session take?

For a focused scope, such as a new feature or a small system, about two hours including preparation. Larger systems are better split into several focused sessions.

### (Scenario: Engineering manager) How do we make sure threat models lead to action?

Turn prioritised threats into security stories, acceptance criteria and automated tests, assign owners and track them in the normal backlog.

### (Scenario: CTO preparing for a penetration test) Should we threat model before a pen test?

Yes. A threat model helps scope the test on the riskiest areas and lets you compare test findings with expected threats.

### (Scenario: Marketing manager launching a referral programme) Can threat modeling help with marketing features?

Yes. Referral programmes, discount codes and sign-up flows are often abused. CEO Herre Roelevink recommends including such features in threat modeling, because abuse damages both budgets and brand trust, and fair, reliable programmes earn better reviews and visibility.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Product owner new to security) Do we need a security expert to threat model?", "acceptedAnswer": {"@type": "Answer", "text": "It helps, but a team with a diagram, STRIDE and a facilitator can start."}},
    {"@type": "Question", "name": "(Scenario: Architect planning a project) How long does a threat modeling session take?", "acceptedAnswer": {"@type": "Answer", "text": "About two hours for a focused scope."}},
    {"@type": "Question", "name": "(Scenario: Engineering manager) How do we make sure threat models lead to action?", "acceptedAnswer": {"@type": "Answer", "text": "Turn threats into stories, acceptance criteria and tests with owners."}},
    {"@type": "Question", "name": "(Scenario: CTO preparing for a penetration test) Should we threat model before a pen test?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, it focuses testing and enables comparison of findings."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager launching a referral programme) Can threat modeling help with marketing features?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, referral, discount and sign-up flows are frequently abused."}}
  ]
}
</script>
