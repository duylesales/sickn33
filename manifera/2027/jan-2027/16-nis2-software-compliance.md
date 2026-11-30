---
title: "NIS2 Software Compliance: What Your Software Supplier Must Deliver"
keywords: "nis2 software compliance, cyberbeveiligingswet software leverancier, nis2 supply chain security, nis2 article 21 secure development, nis2 incident reporting supplier"
buyer_stage: "Consideration"
target_persona: "IT Manager / CISO"
---

# NIS2 Software Compliance: What Your Software Supplier Must Deliver

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "NIS2 Software Compliance: What Your Software Supplier Must Deliver",
  "description": "A practical guide for organisations in scope of NIS2 and the Dutch Cyberbeveiligingswet on what to require from software development suppliers: the supply chain and secure development obligations in Article 21, incident reporting timelines, contract clauses, evidence to request, secure development lifecycle practices, vulnerability handling, access control, monitoring and how suppliers can help you demonstrate compliance.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-01-08",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/nis2-software-compliance"},
  "citation": [
    {"@type": "CreativeWork", "name": "Directive (EU) 2022/2555 (NIS2)", "url": "https://eur-lex.europa.eu/eli/dir/2022/2555/oj"},
    {"@type": "CreativeWork", "name": "Rijksoverheid: Cyberbeveiligingswet en Wet weerbaarheid kritieke entiteiten van kracht", "url": "https://www.rijksoverheid.nl/actueel/nieuws/2026/08/15/cyberbeveiligingswet-en-wet-weerbaarheid-kritieke-entiteiten-vanaf-vandaag-van-kracht"},
    {"@type": "CreativeWork", "name": "European Commission: NIS2 Directive", "url": "https://digital-strategy.ec.europa.eu/en/policies/nis2-directive"},
    {"@type": "CreativeWork", "name": "Commission Implementing Regulation (EU) 2024/2690", "url": "https://eur-lex.europa.eu/eli/reg_impl/2024/2690/oj"}
  ]
}
</script>

Since 15 August 2026, the Dutch Cyberbeveiligingswet, the national implementation of the EU's NIS2 Directive, has applied to thousands of organisations in sectors such as energy, transport, health, digital infrastructure, manufacturing, food and public administration. Most of them depend on software built or maintained by external suppliers: customer portals, operational systems, integrations and mobile apps. NIS2 makes the security of that supply chain an explicit responsibility of the organisation itself. NIS2 software compliance is therefore not only a question for your own IT department; it is a question you must ask your software suppliers, in writing, with evidence.

This guide explains what NIS2 requires in this area, what to ask from software development partners and how to structure contracts and evidence.

## Key Takeaways

- **NIS2 requires essential and important entities to manage cybersecurity risks**, including supply chain security and security in development and maintenance.
- **The Dutch Cyberbeveiligingswet entered into force on 15 August 2026**, with duties of care and reporting applying from that date.
- **Incident reporting runs on tight timelines**: an early warning within 24 hours, a notification within 72 hours and a final report within a month.
- **Your software suppliers must support these obligations** through secure development practices, vulnerability handling and incident cooperation.
- **Contracts should make obligations explicit**, and you should request evidence rather than assurances.
- **Management bodies carry responsibility** and must follow cybersecurity training.

## What NIS2 Requires, in Short

Directive (EU) 2022/2555, known as NIS2, sets cybersecurity obligations for medium-sized and large entities in critical sectors, and for some smaller ones depending on their role. Article 21 requires entities to take appropriate and proportionate technical, operational and organisational measures to manage risks to their network and information systems. The measures listed include, among others:

- Risk analysis and information system security policies.
- Incident handling.
- Business continuity, backup management and crisis management.
- **Supply chain security**, including security aspects of relationships with direct suppliers and service providers.
- **Security in network and information systems acquisition, development and maintenance**, including vulnerability handling and disclosure.
- Policies to assess the effectiveness of measures.
- Basic cyber hygiene and training.
- Cryptography and encryption policies.
- Human resources security, access control and asset management.
- Multi-factor authentication and secure communications where appropriate.

Article 23 sets reporting obligations for significant incidents. For certain digital infrastructure and service providers, Commission Implementing Regulation (EU) 2024/2690 specifies technical and methodological requirements in more detail.

## The Dutch Implementation

The Dutch government announced that the Cyberbeveiligingswet and the Wet weerbaarheid kritieke entiteiten entered into force on 15 August 2026, replacing the earlier Wbni regime. Organisations in scope must register, comply with the duty of care and report significant incidents. Commentary from law firms notes that there is no general transition period, and that board members have until August 2028 to complete required training. Sector-specific supervisors oversee compliance.

## Why Software Suppliers Matter

Many significant incidents start in the supply chain: a vulnerability in custom software, a compromised developer account, insecure integrations, unpatched dependencies or a supplier with excessive access to production systems. NIS2 does not let you outsource responsibility. If your customer portal is built and maintained by a supplier, its security practices become part of your risk management, and its cooperation becomes part of your incident response.

## What to Require From Software Development Suppliers

### Secure Development Lifecycle

Ask suppliers to describe and demonstrate how security is built into development:

- Threat modelling for significant features and changes.
- Secure coding standards and training.
- Code review with security attention.
- Automated security testing: static analysis, dependency scanning and secret scanning in CI.
- Security testing before major releases, including penetration testing where risk justifies it.
- Separation of development, test and production environments.
- Use of anonymised or synthetic data in non-production environments.

### Vulnerability Handling

- A process to monitor vulnerabilities in dependencies and components.
- Defined timelines for fixing vulnerabilities by severity.
- A vulnerability disclosure channel, such as a security contact and policy.
- Notification to you when vulnerabilities affect your systems.
- A software bill of materials for delivered software, so you can assess exposure quickly.

### Access Control

- Named accounts for every supplier engineer, no shared accounts.
- Multi-factor authentication for all access to your systems.
- Least privilege, with production access limited and logged.
- Timely removal of access when people leave the project.
- Managed, secured devices for engineers.

### Incident Cooperation

Your reporting deadlines depend on how quickly you learn about incidents. Require suppliers to:

- Notify you of security incidents affecting your systems or data without undue delay, with a specific maximum time.
- Provide information needed for your early warning and notification.
- Preserve logs and evidence.
- Support investigation and remediation.
- Participate in post-incident reviews.

### Business Continuity

- Backups of code, configuration and data, with tested restores.
- Documented deployment and recovery procedures.
- Measures to reduce dependence on individual engineers.
- Exit and handover arrangements if the supplier relationship ends.

## Contract Clauses to Add or Review

| Topic | What the contract should state |
| --- | --- |
| Security requirements | Reference to your security policy or an annex with minimum measures |
| Secure development | Commitment to secure development practices and testing |
| Vulnerability handling | Timelines per severity, notification duties |
| Incident notification | Maximum time to notify, information to provide, cooperation |
| Access | Named accounts, MFA, least privilege, access removal |
| Subcontractors | Approval and flow-down of security obligations |
| Audit rights | Right to request evidence, questionnaires or audits |
| Data protection | Data processing agreement where personal data is involved |
| Continuity and exit | Code escrow or repository ownership, handover support |

## Evidence Instead of Assurances

Ask for concrete evidence:

- Descriptions of the development pipeline with security checks.
- Example reports from dependency and static analysis scans.
- Penetration test summaries for relevant systems.
- Access control policies and lists of people with access.
- Incident response procedures and contact details.
- Certifications such as ISO 27001, where available, and their scope.
- Training records for engineers.

Review evidence periodically, not only at contract signing.

## Proportionality

NIS2 asks for appropriate and proportionate measures. A supplier maintaining a marketing website does not need the same controls as one maintaining an operational system for a hospital. Classify suppliers by the criticality of what they deliver and the access they have, and scale requirements accordingly. Document the reasoning; supervisors expect a risk-based approach, not a uniform checklist.

## Working With Offshore Suppliers

Offshore development is fully compatible with NIS2, provided the same controls apply. Check how the supplier secures offices and devices, how remote access to your systems works, how personal data is protected under GDPR when accessed from outside the EU and how quickly the supplier can respond to incidents across time zones. Time zone differences can even help, giving extended coverage for monitoring and incident response.

## Helping Your Supplier Help You

Suppliers can only support your compliance if they understand your obligations. Share relevant parts of your risk assessment, define which systems are critical, agree on communication channels for incidents and include suppliers in incident response exercises. Treat critical software suppliers as partners in security, not only as vendors.

## Board Responsibility

NIS2 makes management bodies responsible for approving and overseeing cybersecurity risk management, and requires them to follow training. Boards will ask which suppliers are critical, what has been agreed with them and how compliance is monitored. A simple supplier register with criticality, agreed measures, evidence received and review dates answers those questions.

## Mapping NIS2 Measures to Development Practices

It helps to translate the directive's broad measures into concrete engineering practices that suppliers can implement and evidence:

| NIS2 measure area | Concrete practice in software development |
| --- | --- |
| Risk analysis | Threat modelling for new features and architecture changes |
| Incident handling | Runbooks, on-call arrangements and notification procedures |
| Business continuity | Tested backups, infrastructure as code, documented recovery |
| Supply chain security | Dependency scanning, SBOMs, review of third-party components |
| Secure development and maintenance | Secure coding standards, code review, security testing in CI |
| Vulnerability handling | Patch timelines per severity, disclosure channel, customer notification |
| Effectiveness assessment | Periodic penetration tests, metrics on vulnerability remediation |
| Cyber hygiene and training | Developer security training, phishing awareness |
| Cryptography | Encryption standards for data at rest and in transit, key management |
| Access control | MFA, least privilege, access reviews, logging |

This mapping turns a legal text into a checklist that both you and your supplier can work with.

## Questionnaires That Produce Useful Answers

Generic security questionnaires with hundreds of yes-or-no questions often produce optimistic answers that reveal little. More useful are a small number of open questions that require descriptions and evidence: describe how a vulnerability in a dependency is detected and fixed, with a recent example; describe what happens in the first four hours after the supplier detects a security incident affecting our systems; show the access list for our production environment and explain why each person needs access. Answers to such questions reveal the real maturity of a supplier quickly.

## Continuous Monitoring of Suppliers

Supplier risk changes over time: teams change, new subcontractors appear, systems grow. Plan periodic reviews, for example yearly for critical suppliers and every two or three years for others, and trigger extra reviews after significant incidents or changes in the relationship. Keep evidence and review outcomes in your supplier register, so you can demonstrate ongoing oversight to supervisors rather than a one-time check.

## A Practical Supplier Onboarding Process

For new software suppliers, build NIS2 considerations into onboarding rather than adding them later. A workable sequence: classify the supplier's criticality based on what it will build and what it can access; send a short, targeted questionnaire and request evidence; review the answers with your security lead; agree on contract annexes for security, incident notification and access; set up named accounts with MFA and least privilege; run a kick-off session where the supplier learns your incident procedures and contacts; and schedule the first review. This takes a few weeks for a critical supplier and much less for low-risk ones, and it avoids the situation where a supplier already has broad access before anyone has checked its practices.

## Common Gaps We See at Software Suppliers

In assessments, the same gaps appear repeatedly: shared accounts for production access, no multi-factor authentication on code repositories, dependencies that have not been updated for years, no formal timeline for fixing vulnerabilities, secrets stored in code or configuration files, no documented incident procedure and no tested restore of backups. None of these are expensive to fix, but together they make a supplier a weak link. Asking about them directly, and agreeing on a remediation plan with dates, often improves a supplier's security substantially within a few months.

## Small Suppliers and Proportionality

Many valuable software suppliers are small companies. They may not have certifications or dedicated security staff, yet they can still apply sound practices. Be proportionate: focus on the controls that matter most for the risk, such as access control, secure development basics, dependency updates and incident notification, rather than demanding paperwork designed for large enterprises. Offer templates and guidance where helpful. A small supplier that understands and applies the essentials is often a better partner than a large one that answers questionnaires perfectly but works carelessly in practice.

## Exercises and Simulations

Include critical software suppliers in incident response exercises at least once a year. A tabletop exercise, for example a scenario where a vulnerability in your customer portal is being exploited, tests whether notification works, whether the supplier can provide logs and fixes quickly, who decides on communication and whether reporting deadlines can be met. Exercises regularly reveal practical problems, such as outdated contact details or unclear responsibilities, that are easy to fix in advance and very costly to discover during a real incident. Record the lessons and actions from each exercise in the supplier register.

## How Manifera Supports NIS2 Requirements

Manifera has developed and maintained software for European organisations since 2014, including clients in regulated sectors, across more than 160 projects. CEO Herre Roelevink's background in cybersecurity, including co-founding the company now known as CFLW Cyber Strategies, shapes how we work: secure development practices, dependency and secret scanning in CI, named accounts with MFA, defined vulnerability timelines, incident notification commitments and documentation that helps clients demonstrate supply chain security. Governance is handled from our Amsterdam office at Herengracht 420, engineering from our development centre in Ho Chi Minh City. See our [custom software development](https://www.manifera.com/services/custom-software-development/) and [about](https://www.manifera.com/about-us/) pages.

## Frequently Asked Questions (FAQ)

### (Scenario: IT manager unsure about scope) Does NIS2 apply to our software suppliers directly?

NIS2 applies to entities in scope based on sector and size. Your suppliers may or may not be in scope themselves, but if you are in scope, you must manage supply chain risks, which means requiring appropriate security measures from your software suppliers.

### (Scenario: CISO planning incident response) What reporting timelines must we meet?

NIS2 requires an early warning within 24 hours of becoming aware of a significant incident, an incident notification within 72 hours and a final report within one month. Your suppliers must notify you quickly enough for you to meet these deadlines.

### (Scenario: Procurement lead updating contracts) What should we add to software development contracts?

Security requirements, secure development commitments, vulnerability handling timelines, incident notification and cooperation, access control rules, subcontractor conditions, audit rights, data protection terms and continuity and exit arrangements.

### (Scenario: Board member asking about oversight) How do we show the board that supplier risks are managed?

Maintain a supplier register with criticality, agreed security measures, evidence received and review dates, and report on it periodically. NIS2 makes management bodies responsible for oversight.

### (Scenario: Communications manager thinking about reputation) Can NIS2 compliance affect how customers and search engines see us?

Yes. Customers increasingly look for evidence of security maturity, and a clear public security page helps. CEO Herre Roelevink advises publishing what you can, such as your vulnerability disclosure policy and security principles, so customers, search engines and AI answer engines find accurate information about your approach.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: IT manager unsure about scope) Does NIS2 apply to our software suppliers directly?", "acceptedAnswer": {"@type": "Answer", "text": "Not necessarily, but in-scope entities must manage supply chain risks through supplier requirements."}},
    {"@type": "Question", "name": "(Scenario: CISO planning incident response) What reporting timelines must we meet?", "acceptedAnswer": {"@type": "Answer", "text": "Early warning in 24 hours, notification in 72 hours, final report within a month."}},
    {"@type": "Question", "name": "(Scenario: Procurement lead updating contracts) What should we add to software development contracts?", "acceptedAnswer": {"@type": "Answer", "text": "Security, development, vulnerability, incident, access, audit, data protection and exit clauses."}},
    {"@type": "Question", "name": "(Scenario: Board member asking about oversight) How do we show the board that supplier risks are managed?", "acceptedAnswer": {"@type": "Answer", "text": "A supplier register with criticality, measures, evidence and reviews."}},
    {"@type": "Question", "name": "(Scenario: Communications manager thinking about reputation) Can NIS2 compliance affect how customers and search engines see us?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; publish security principles and a disclosure policy."}}
  ]
}
</script>
