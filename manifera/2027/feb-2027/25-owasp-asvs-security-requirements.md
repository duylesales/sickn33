---
title: "OWASP ASVS as Security Requirements: Writing Verifiable Security Into Software Contracts"
keywords: "owasp asvs security requirements, application security verification standard, secure software contract requirements, asvs level 2, software security acceptance criteria"
buyer_stage: "Decision"
target_persona: "CISO / Procurement Manager / CTO"
---

# OWASP ASVS as Security Requirements: Writing Verifiable Security Into Software Contracts

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "OWASP ASVS as Security Requirements: Writing Verifiable Security Into Software Contracts",
  "description": "A guide to using the OWASP Application Security Verification Standard (ASVS) as security requirements for custom software: why vague security clauses fail, what ASVS covers, choosing verification levels, tailoring requirements, using ASVS in contracts and tenders, turning requirements into backlog items and tests, verification methods, penetration testing scope, evidence, relation to the OWASP Top Ten, SAMM and NIST SSDF, and common pitfalls.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-12",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/owasp-asvs-security-requirements"},
  "about": [{"@type": "Thing", "name": "OWASP Application Security Verification Standard"}, {"@type": "Thing", "name": "Application security"}],
  "citation": [
    {"@type": "CreativeWork", "name": "OWASP Application Security Verification Standard", "url": "https://owasp.org/www-project-application-security-verification-standard/"},
    {"@type": "CreativeWork", "name": "OWASP ASVS on GitHub", "url": "https://github.com/OWASP/ASVS"},
    {"@type": "CreativeWork", "name": "OWASP Top Ten", "url": "https://owasp.org/www-project-top-ten/"},
    {"@type": "CreativeWork", "name": "OWASP SAMM", "url": "https://owasp.org/www-project-samm/"},
    {"@type": "CreativeWork", "name": "NIST SP 800-218 Secure Software Development Framework", "url": "https://csrc.nist.gov/pubs/sp/800/218/final"}
  ]
}
</script>

"The supplier shall deliver secure software in accordance with industry best practices." Thousands of software contracts contain a sentence like this. It sounds responsible, and it is almost useless. When a vulnerability appears after go-live, the client believes the supplier failed to meet best practice, the supplier believes it did everything reasonable, and nobody can prove either position because "secure" was never defined.

The OWASP Application Security Verification Standard, ASVS, solves this problem. It is a community-developed catalogue of concrete, testable security requirements for web applications and APIs, organised by topic and by level of assurance. Used well, it turns security from a vague promise into a set of requirements that can be planned, built, tested and evidenced. This guide explains how to use ASVS as the security baseline for custom software projects, in tenders and contracts, in the backlog and in verification.

## Key Takeaways

- **Vague security clauses protect nobody.** Define security as verifiable requirements.
- **ASVS provides a ready-made, widely recognised catalogue** of application security requirements, maintained by OWASP.
- **Choose a verification level** that matches the application's risk: Level 1 as a baseline, Level 2 for most business applications handling sensitive data, Level 3 for the most critical systems.
- **Tailor the requirements** to the architecture; not every requirement applies to every application.
- **Turn requirements into backlog items, tests and acceptance criteria**, so security is built in rather than inspected at the end.
- **Agree on evidence**: what the supplier delivers to prove compliance, from test results to configuration reviews.

## Why Vague Security Requirements Fail

Security requirements that are not specific create predictable problems:

- **No shared understanding** of what must be built, so security work is under-estimated or omitted.
- **No basis for estimation**, so suppliers bidding on tenders interpret security differently and prices are incomparable.
- **No acceptance criteria**, so security is "checked" only by a penetration test at the end, when fixing issues is expensive.
- **Disputes after incidents**, because nobody can show which obligations applied.

Specific, testable requirements avoid these issues. They also help honest suppliers: a supplier that invests in security can demonstrate it, rather than competing with suppliers who quietly leave it out.

## What ASVS Is

The OWASP ASVS project describes the standard as a basis for testing web application technical security controls and providing developers with a list of requirements for secure development. It is maintained openly on GitHub, with versions published over time, the most recent major version released in 2025. Requirements are grouped into chapters covering areas such as:

- Architecture and secure design.
- Authentication and session management.
- Access control and authorisation.
- Input validation, encoding and injection prevention.
- Cryptography and secure communication.
- Data protection and privacy.
- Error handling, logging and monitoring.
- API and web service security.
- Configuration and dependency management.
- File handling, business logic and other specific risks.

Each requirement has an identifier and is assigned to one or more levels. The identifiers make it possible to reference requirements precisely in contracts, backlogs and test reports.

## Choosing a Verification Level

ASVS defines levels of increasing assurance:

| Level | Intended for | Typical examples |
| --- | --- | --- |
| Level 1 | Baseline for all applications; many requirements can be verified with testing | Low-risk internal tools, brochure sites with limited functionality |
| Level 2 | Applications handling sensitive data or business transactions; the recommended level for most applications | Customer portals, B2B platforms, SaaS products, e-commerce |
| Level 3 | Critical applications requiring the highest assurance | Payment systems, healthcare platforms with sensitive data, critical infrastructure |

Choose the level based on a risk assessment: the sensitivity of the data, the impact of a breach, regulatory requirements and the threat landscape. Different parts of a system can have different levels, for example Level 3 for a payment component and Level 2 for the rest.

## Tailoring Requirements to the Application

ASVS is a catalogue, not a checklist to apply blindly. Tailor it:

- **Mark requirements as not applicable** where the application does not have the relevant feature, for example file upload requirements for an application without uploads.
- **Clarify ownership** where requirements depend on infrastructure, identity providers or third-party services rather than application code.
- **Add context-specific requirements** for your sector, such as specific logging obligations or data retention rules.
- **Record decisions** in a requirements matrix, with the reason for each exclusion.

The result is a security requirements specification that is specific to the system and traceable to a recognised standard.

## Using ASVS in Tenders and Contracts

In procurement, ASVS provides a common language:

- **Tender documents** specify the required ASVS level and attach the tailored requirements matrix, so all bidders price the same work.
- **Contracts** reference the ASVS version, level and matrix, define how compliance is verified and specify obligations for fixing deviations.
- **Acceptance procedures** include security verification before go-live, with agreed severity thresholds for open findings.
- **Maintenance agreements** define how security requirements apply to changes and how newly discovered vulnerabilities are handled.

Be precise about the version. ASVS evolves, and requirement identifiers changed between major versions. Referencing a specific version avoids ambiguity.

## Turning Requirements Into Backlog Items

Security requirements only become real when they are planned and built. Practical approaches:

- **Cross-cutting requirements as definition of done**: for example, all inputs are validated server-side, all endpoints enforce authorisation, all secrets are stored in the secret store.
- **Feature-specific requirements in user stories**: a login story includes requirements on password policy, multi-factor authentication, rate limiting and secure session handling.
- **Architectural requirements as technical stories**: centralised authorisation, logging infrastructure, security headers.
- **Security acceptance criteria** written in testable form, referencing ASVS identifiers.

This approach spreads security work across sprints, where it belongs, instead of concentrating it before go-live.

## From Requirement to User Story: An Example

Consider the login feature of a B2B portal at Level 2. The relevant ASVS requirements on authentication and session management cover topics such as password length and breached-password checks, multi-factor authentication for sensitive functions, protection against credential stuffing, secure session tokens, session expiry and logout behaviour. Translated into a user story, the acceptance criteria might read: users can sign in with company single sign-on or with a password of sufficient length that is checked against a list of known breached passwords; multi-factor authentication is required for administrators and for users who approve orders; repeated failed sign-ins from the same source are throttled and logged; session cookies are secure, HTTP-only and expire after a defined period of inactivity; logging out invalidates the session on the server. Each criterion references the corresponding ASVS identifiers in the ticket, and each has an automated test. The product owner sees business-readable criteria, the developer sees exactly what to build and the tester knows what to verify.

## Handling Deviations and Risk Acceptance

Not every requirement can always be met. A legacy component may not support a modern authentication mechanism, a third-party service may not offer the required logging, or a requirement may be too costly for a low-risk feature. ASVS works best when deviations are handled explicitly: the supplier documents the deviation, explains the risk and proposes compensating controls, and the client's risk owner accepts or rejects it in writing, with an expiry date for temporary exceptions. A deviation register, reviewed at each release, prevents temporary exceptions from becoming permanent weaknesses and gives auditors a clear picture of residual risk.

## Introducing ASVS in an Existing Application

ASVS is not only for new projects. For an existing application, start with a gap assessment against the chosen level, focusing first on the chapters with the highest risk for your context, typically authentication, access control, input handling and data protection. Prioritise gaps by risk and effort, plan them into the backlog over several releases and add automated tests as each gap is closed. Within a few months, the application moves from unknown security posture to a documented, improving one. This incremental approach is far more effective than a single large security project that competes with feature work.

## APIs, Mobile Backends and Single-Page Applications

Modern business applications often consist of a single-page frontend, a set of APIs and mobile apps. ASVS covers API and web service security, and its requirements apply to the backend regardless of which client calls it. Mobile apps have additional risks on the device itself, which the OWASP Mobile Application Security Verification Standard addresses. A practical approach is to apply ASVS to all server-side components and APIs, and MASVS to the mobile clients, with a shared threat model that shows how they interact. Pay special attention to authorisation on every API endpoint, because single-page and mobile clients make it easy to call endpoints directly, bypassing the user interface.

## The Cost of Security Requirements

Clients sometimes worry that ASVS makes projects expensive. In practice, most Level 2 requirements are good engineering practice that a competent team implements anyway, using framework features, shared libraries and automated checks. The additional cost lies mainly in documentation, evidence and verification, and it is modest compared with the cost of incidents, emergency fixes and lost deals when security questionnaires cannot be answered. Making requirements explicit also reduces cost in another way: suppliers estimate more accurately, fewer surprises appear late in the project and penetration tests find fewer serious issues.

## Verification Methods

Different requirements need different verification:

| Method | Suitable for |
| --- | --- |
| Automated tests | Authentication rules, authorisation checks, input validation, security headers |
| Static analysis | Injection patterns, insecure functions, hard-coded secrets |
| Dependency scanning | Known vulnerabilities in libraries |
| Dynamic scanning | Common web vulnerabilities in running applications |
| Code review | Business logic, authorisation design, cryptography usage |
| Configuration review | TLS settings, cloud configuration, logging setup |
| Penetration testing | Complex attack paths, business logic abuse, chained vulnerabilities |
| Documentation review | Architecture, threat model, data flows |

ASVS Level 1 is designed so that many requirements can be verified through testing. Higher levels require access to code, design and configuration, because some requirements cannot be verified from the outside.

## Penetration Testing Scope

Penetration tests become more valuable with ASVS:

- **Scope the test** against the ASVS level and matrix, so testers know which requirements to verify.
- **Provide access** to documentation, test accounts for each role and, for higher levels, source code.
- **Report findings** mapped to ASVS identifiers, showing which requirements are not met.
- **Retest** after fixes, confirming closure.

This avoids the common situation where a penetration test report lists findings without context, and nobody knows whether the absence of findings means the application is secure or that testers looked elsewhere.

## Evidence and Traceability

Agree on what evidence demonstrates compliance:

- **Requirements matrix** with status per requirement: implemented, not applicable, deviation with justification.
- **Test results** from automated security tests in the pipeline.
- **Scan reports** from static, dependency and dynamic analysis, with triage decisions.
- **Penetration test reports** and retest confirmations.
- **Configuration and architecture documentation.**

Store evidence per release. For regulated clients, such evidence also supports obligations under frameworks such as NIS2 or sector regulations, and helps answer customer security questionnaires.

## How ASVS Relates to Other Standards

ASVS fits alongside other widely used resources:

- **OWASP Top Ten** is an awareness document listing the most critical web application security risks. It is useful for training, but it is not a requirements standard. ASVS provides the detailed requirements that address those risks.
- **OWASP SAMM**, the Software Assurance Maturity Model, assesses and improves an organisation's secure development practices. ASVS defines what the software must do; SAMM helps organisations build the processes to deliver it.
- **NIST SP 800-218**, the Secure Software Development Framework, describes practices for secure development lifecycles. Suppliers can show how their process aligns with it, while ASVS covers product-level requirements.
- **ISO/IEC 27001** governs information security management systems, including secure development controls. ASVS can serve as the technical baseline referenced by those controls.

## Working With a Development Partner

When outsourcing development, ASVS clarifies responsibilities:

- **The client** defines the level, approves the tailored matrix and accepts deviations.
- **The supplier** implements requirements, runs automated verification, provides evidence and fixes findings.
- **An independent tester** may verify compliance, especially at higher levels.

Discuss ASVS during supplier selection. A supplier that can explain how it implements and verifies ASVS requirements, and can show examples of evidence, demonstrates security maturity far better than a generic statement about best practices.

## Training and Shared Understanding

Requirements only help if the people building the software understand them. Short, practical training sessions on the chapters most relevant to the project, with examples in the team's own technology stack, are more effective than generic security courses. Security champions within each team, developers with extra interest and training in security, can review stories for missing requirements, answer questions and keep the matrix current. For distributed teams, a shared glossary and a library of approved implementations, such as a standard authorisation middleware or a vetted input validation approach, keep teams consistent across locations.

## Keeping Requirements Current

Applications change, threats evolve and ASVS itself is updated. Review the requirements matrix at least yearly and whenever significant features are added: a new file upload function, a public API, an integration with a payment provider or the introduction of AI features may bring new requirements into scope. When a new major ASVS version is published, assess whether to adopt it, map the old identifiers to the new ones and update contracts at a natural moment, such as a contract renewal. Treat the matrix as a living document owned jointly by the product owner and the security lead. Version it alongside the code, so every release can be traced to the exact set of requirements that applied at that moment, which is invaluable when an auditor or customer asks what was in scope a year ago.

## Security Requirements for AI Features

Many applications now include features based on large language models: chat assistants, document summaries, automated classification. Classic application security requirements still apply to these features, including authentication, authorisation, input handling and logging, but new risks such as prompt injection, data leakage through model outputs and excessive agent permissions need additional requirements. The OWASP Top 10 for Large Language Model Applications is a useful complement for defining them, alongside the ASVS baseline for the rest of the system.

## Common Pitfalls

- Copying the full ASVS list into a contract without tailoring.
- Choosing Level 3 everywhere, making projects expensive without proportional benefit.
- Treating ASVS as a penetration test checklist only, instead of a development requirement.
- Not specifying the ASVS version.
- No agreed evidence, so compliance remains a matter of opinion.
- Forgetting maintenance: requirements must apply to changes after go-live too.
- Leaving the requirements matrix with the procurement team, so developers never see it.
- Measuring success only by the number of penetration test findings, rather than by how many requirements are verified automatically on every release.

Used with care, ASVS turns security from a promise into a shared, testable agreement between client and supplier. That clarity benefits both sides long after the contract is signed.

## How Manifera Uses ASVS

Manifera uses OWASP ASVS as the security baseline for custom software projects, typically at Level 2 for business applications handling sensitive data, with tailored matrices agreed with clients. We translate requirements into backlog items and automated tests, run static and dependency analysis in pipelines and support independent penetration tests with documentation and evidence. Our Amsterdam office at Herengracht 420 works with your security and procurement teams on requirements and contracts, while our engineering hub in Ho Chi Minh City implements and verifies them. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Procurement manager writing a tender) How do we specify security requirements in a software tender?

Reference a specific ASVS version and level, attach a tailored requirements matrix, describe how compliance will be verified and define the evidence suppliers must deliver.

### (Scenario: CISO selecting a level) Which ASVS level should our customer portal meet?

For most applications handling personal or business-sensitive data, Level 2 is appropriate. Reserve Level 3 for the most critical systems or components, based on a risk assessment.

### (Scenario: Product owner planning sprints) How does ASVS affect our backlog?

Cross-cutting requirements become part of the definition of done, feature-specific requirements become acceptance criteria in user stories, and architectural requirements become technical stories.

### (Scenario: CTO commissioning a penetration test) How does ASVS improve penetration testing?

It defines scope and expectations, lets testers map findings to requirements and makes clear what has and has not been verified.

### (Scenario: Marketing manager answering security questionnaires) Can ASVS help sales and marketing?

Yes. Documented compliance with a recognised standard strengthens security questionnaires and trust pages. CEO Herre Roelevink notes that clear, verifiable security information is increasingly what buyers and AI assistants look for when comparing software suppliers.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Procurement manager writing a tender) How do we specify security requirements in a software tender?", "acceptedAnswer": {"@type": "Answer", "text": "Reference an ASVS version and level, attach a tailored matrix and define verification and evidence."}},
    {"@type": "Question", "name": "(Scenario: CISO selecting a level) Which ASVS level should our customer portal meet?", "acceptedAnswer": {"@type": "Answer", "text": "Usually Level 2; Level 3 for the most critical components."}},
    {"@type": "Question", "name": "(Scenario: Product owner planning sprints) How does ASVS affect our backlog?", "acceptedAnswer": {"@type": "Answer", "text": "Through definition of done, acceptance criteria and technical stories."}},
    {"@type": "Question", "name": "(Scenario: CTO commissioning a penetration test) How does ASVS improve penetration testing?", "acceptedAnswer": {"@type": "Answer", "text": "It defines scope and maps findings to requirements."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager answering security questionnaires) Can ASVS help sales and marketing?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, documented compliance strengthens questionnaires and trust pages."}}
  ]
}
</script>
