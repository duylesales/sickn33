---
title: "ISO 27001 Software Supplier Requirements: What Annex A Expects From Your Development Partner"
keywords: "iso 27001 software supplier requirements, iso 27001 annex a 8.30 outsourced development, iso 27001 secure development, supplier security iso 27001 2022, development partner information security"
buyer_stage: "Consideration"
target_persona: "IT Manager / Information Security Officer"
---

# ISO 27001 Software Supplier Requirements: What Annex A Expects From Your Development Partner

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "ISO 27001 Software Supplier Requirements: What Annex A Expects From Your Development Partner",
  "description": "How organisations certified to ISO/IEC 27001:2022 translate Annex A controls into concrete requirements for software development suppliers: supplier relationship controls, secure development lifecycle, application security requirements, secure coding, security testing, outsourced development, environment separation, test data, change management, evidence to request and how to monitor suppliers.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-01-11",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/iso-27001-software-supplier"},
  "citation": [
    {"@type": "CreativeWork", "name": "ISO/IEC 27001:2022 Information security management systems", "url": "https://www.iso.org/standard/27001"},
    {"@type": "CreativeWork", "name": "ISO/IEC 27002:2022 Information security controls", "url": "https://www.iso.org/standard/75652.html"},
    {"@type": "CreativeWork", "name": "NIST SP 800-218 Secure Software Development Framework", "url": "https://csrc.nist.gov/pubs/sp/800/218/final"},
    {"@type": "CreativeWork", "name": "OWASP SAMM", "url": "https://owaspsamm.org/"}
  ]
}
</script>

Your organisation is ISO/IEC 27001 certified. The auditor asks how you ensure that the external team building your customer portal follows secure development practices. You have a contract with a confidentiality clause and a supplier who "takes security seriously". That answer does not survive an audit. ISO 27001 expects you to manage information security in supplier relationships and in outsourced development with defined requirements, agreements and monitoring. Defining clear ISO 27001 software supplier requirements makes audits smoother and, more importantly, makes the software safer.

This guide maps the relevant Annex A controls of ISO/IEC 27001:2022 to practical requirements for development partners. It refers to the 2022 edition, which replaced the 2013 edition after the transition period ended in 2025.

## Key Takeaways

- **ISO 27001:2022 Annex A contains specific controls** for supplier relationships and for secure development, including outsourced development.
- **Requirements must be defined, agreed and monitored**, not just assumed.
- **Secure development controls**, such as secure coding, security testing and environment separation, apply to outsourced work as well.
- **Evidence matters**: request documented practices, test results and access records.
- **Proportionality applies**: scale requirements to the risk of what the supplier builds and accesses.
- **Frameworks such as NIST SSDF and OWASP SAMM** help structure and assess secure development maturity.

## The Relevant Annex A Controls

ISO/IEC 27002:2022 provides guidance on the controls listed in Annex A of ISO/IEC 27001:2022. For software suppliers, two groups matter most.

**Organisational controls on suppliers:**

- **5.19 Information security in supplier relationships**: processes to manage risks associated with suppliers' products and services.
- **5.20 Addressing information security within supplier agreements**: requirements established and agreed with each supplier.
- **5.21 Managing information security in the ICT supply chain**: processes for ICT products and services supply chain risks.
- **5.22 Monitoring, review and change management of supplier services**: regular monitoring and managing changes.
- **5.23 Information security for use of cloud services**: relevant if the supplier hosts or operates services.

**Technological controls on development:**

- **8.25 Secure development life cycle**
- **8.26 Application security requirements**
- **8.27 Secure system architecture and engineering principles**
- **8.28 Secure coding**
- **8.29 Security testing in development and acceptance**
- **8.30 Outsourced development**
- **8.31 Separation of development, test and production environments**
- **8.32 Change management**
- **8.33 Test information**
- **8.4 Access to source code**

## Translating Controls Into Supplier Requirements

| Control | Practical requirement for a development partner |
| --- | --- |
| 5.19, 5.20 | Security requirements annex in the contract, covering confidentiality, access, incident notification, subcontracting and audit rights |
| 5.21 | Transparency about subcontractors and third-party components, SBOMs for delivered software |
| 5.22 | Periodic review meetings, questionnaires and evidence, change notification |
| 8.25 | A documented secure development lifecycle with security activities in each phase |
| 8.26 | Security requirements captured with functional requirements, for example authentication, authorisation and data protection |
| 8.27 | Architecture principles such as least privilege, defence in depth and secure defaults |
| 8.28 | Secure coding standards, code review and static analysis |
| 8.29 | Security testing before acceptance, including dependency scanning and penetration tests for high-risk systems |
| 8.30 | Your oversight of outsourced development: right to review, acceptance testing, licensing and IP clarity |
| 8.31 | Separate environments, no production data in development without protection |
| 8.32 | Controlled changes with review, approval and traceability |
| 8.33 | Anonymised or synthetic test data, protected when real data is needed |
| 8.4 | Controlled access to source code repositories, ideally owned by you |

## Outsourced Development in Detail

Control 8.30 focuses on directing, monitoring and reviewing outsourced development. ISO/IEC 27002 guidance covers topics such as licensing and code ownership, contractual requirements for secure design and coding, provision of threat models, acceptance testing for quality and security, evidence that sufficient testing was performed, escrow or access to source code, audit rights and effective security of the development environment.

In practice:

- Keep code in repositories you own, with supplier engineers using named accounts.
- Define acceptance criteria that include security, such as passing automated scans and fixing high-severity findings.
- Require delivery of documentation: architecture, threat model summaries and test results.
- Reserve the right to review code or have it reviewed independently.
- Clarify IP ownership and licences of all delivered code and components.

## Secure Development Lifecycle Expectations

A supplier's secure development lifecycle should include, at minimum:

1. **Requirements**: security and privacy requirements identified for each feature.
2. **Design**: threat modelling for significant changes, architecture review.
3. **Implementation**: secure coding standards, peer review, static analysis, secret scanning.
4. **Verification**: automated security tests, dependency scanning, dynamic testing where relevant, penetration testing for high-risk releases.
5. **Release**: controlled deployment, change records, rollback plans.
6. **Maintenance**: vulnerability monitoring, patch timelines, incident handling.

NIST's Secure Software Development Framework (SP 800-218) and OWASP SAMM offer structured models. Asking suppliers to self-assess against one of them gives a useful view of maturity and improvement areas.

## Access Control for Supplier Engineers

- Named accounts with multi-factor authentication for repositories, CI/CD, cloud consoles and ticketing.
- Least privilege: production access only for defined roles, preferably time-limited.
- Access reviews at least quarterly, and immediate removal when engineers leave.
- Managed devices with encryption, endpoint protection and screen lock policies.
- Logging of administrative actions.

## Test Data

Control 8.33 asks for appropriate selection, protection and management of test information. Development partners should work with anonymised or synthetic data by default. If production data is needed, for example to reproduce an incident, it should be authorised, minimised, protected and deleted afterwards. When engineers work outside the EU, GDPR transfer rules apply to personal data access as well.

## Change Management and Traceability

Auditors like traceability: which change was made, by whom, approved by whom, tested how and deployed when. Pull requests linked to tickets, required reviews, automated test results and deployment logs provide this without extra paperwork. Ensure supplier work follows the same process as internal work.

## Evidence to Request

- Secure development policy and procedures.
- Examples of code review and static analysis results.
- Dependency and vulnerability scan reports.
- Penetration test summaries for relevant systems.
- Access lists and access review records for your environments.
- Incident response procedure and contacts.
- Training records for secure development.
- Certifications, where available, with their scope.

A supplier without its own ISO 27001 certificate can still meet your requirements; what matters is evidence that the controls operate.

## Monitoring Suppliers Over Time

Control 5.22 asks for regular monitoring and review. Practical rhythm:

- Quarterly operational review covering access, incidents, vulnerabilities and changes.
- Annual security review with evidence and, for critical suppliers, an audit or detailed questionnaire.
- Ad-hoc reviews after incidents, major changes or new subcontractors.

Record outcomes and follow-up actions in your supplier register; auditors will ask for it.

## Proportionality

Not every supplier needs the same requirements. A supplier building a public marketing site with no personal data warrants lighter controls than one maintaining a system that processes customer financial data. Classify suppliers by data sensitivity, system criticality and access level, and define requirement tiers. This risk-based approach is what ISO 27001 expects and what makes the programme manageable.

## A Sample Security Annex Structure

A practical security annex for development contracts can be short and still effective. A structure that works for many organisations:

1. **Scope and classification**: which systems and data the supplier works on and their classification.
2. **Personnel**: confidentiality agreements, screening where legally permitted, training and named roles.
3. **Access**: named accounts, MFA, least privilege, access reviews and removal timelines.
4. **Devices and workplaces**: managed devices, encryption, secure networks and remote work rules.
5. **Secure development**: lifecycle activities, coding standards, review and testing expectations, tools in CI.
6. **Third-party components**: approval of new dependencies, SBOM delivery and licence policy.
7. **Data**: handling of test data, production data access rules, data location and GDPR obligations.
8. **Vulnerabilities and incidents**: notification timelines, cooperation and evidence preservation.
9. **Subcontracting**: approval and flow-down of requirements.
10. **Assurance**: evidence, questionnaires, audits and review frequency.
11. **Exit**: return of materials, access removal and transition support.

Keep the annex aligned with your internal policies, so suppliers and employees work to the same standard.

## Measuring Supplier Security Performance

Monitoring becomes more objective with a few metrics agreed with the supplier: time to remove access for departed engineers, percentage of builds passing security scans, number and age of open high-severity vulnerabilities, time to fix critical vulnerabilities, completion of security training and results of access reviews. Review them in quarterly meetings. Metrics turn supplier monitoring from a yearly questionnaire into a continuous conversation about improvement.

## When the Supplier Uses AI Coding Tools

Many development suppliers now use AI coding assistants. That is compatible with ISO 27001, but it raises questions that belong in your requirements: which tools are used, whether your code or data is sent to external services, whether such services may use it for training, how generated code is reviewed and tested and how licence risks from generated code are managed. Ask suppliers for their AI usage policy and include it in the agreement. Vendor research, such as Veracode's 2025 report on AI-generated code, is a reminder that generated code needs the same, or stricter, security review as code written by hand.

## Handling Nonconformities

Reviews will occasionally reveal gaps: an engineer with access after leaving, an unpatched dependency, a missing review. Treat them as nonconformities with a root cause, a corrective action and a deadline, recorded in your ISMS. A constructive approach, focused on fixing the process rather than blaming the supplier, encourages transparency. Suppliers who hide problems are far riskier than those who report and fix them, so reward openness in how you respond to the first issues raised.

## Common Audit Findings

- No security requirements in supplier contracts.
- Supplier engineers using shared accounts.
- Production data copied into development environments.
- No evidence of security testing before acceptance.
- Code stored in supplier-owned repositories without access rights.
- No periodic review of supplier performance.

## Onboarding a New Development Supplier

Build ISO 27001 requirements into the onboarding process: classify the supplier, send a proportionate questionnaire, review evidence, agree the security annex, set up named accounts with MFA and least privilege, provide your secure development guidelines and introduce the supplier's engineers to your incident procedures. Schedule the first review three months after start, when practical issues have become visible.

## Integrating Supplier Controls Into Your ISMS

Supplier controls should not live in a separate spreadsheet disconnected from the rest of your information security management system. Include development suppliers in your risk assessment, link supplier requirements to your Statement of Applicability, record supplier reviews as part of your internal audit programme and include supplier-related incidents in management review. When the auditor asks about control 8.30, you can then show the whole chain: the risk identified, the requirement defined, the agreement signed, the evidence received and the review performed.

## Cloud Services Operated by Suppliers

If your development partner also hosts or operates the application, control 5.23 on information security for the use of cloud services becomes relevant, alongside operational controls such as backup, logging, monitoring and capacity management. Clarify the shared responsibility model: what the cloud provider is responsible for, what the development partner operates and what remains with you. Ask for evidence of backup tests, monitoring arrangements and incident procedures for the hosted environment, and ensure you have access to logs and data needed for your own incident response and audits.

## Secure Development Training

Annex A also includes controls on awareness and training. For development suppliers, ask how engineers are trained in secure coding for the languages and frameworks they use, how often training is refreshed and whether lessons from incidents and vulnerability reports are fed back into training. Short, practical training tied to real vulnerabilities in your type of application is more effective than generic annual courses.

## How Manifera Works With ISO 27001 Clients

Manifera has developed software for European organisations with certified information security management systems since 2014, across more than 160 projects. We work in client-owned repositories with named accounts and MFA, follow secure development practices with code review, static analysis and dependency scanning in CI, use anonymised test data by default and provide documentation and evidence for clients' supplier reviews. CEO Herre Roelevink's background in cybersecurity shapes this approach. Governance runs from our Amsterdam office at Herengracht 420, engineering from our development centre in Ho Chi Minh City. See our [offshore software development](https://www.manifera.com/services/offshore-software-development/) model.

## Frequently Asked Questions (FAQ)

### (Scenario: Information security officer preparing for audit) Which ISO 27001 controls apply to our software development supplier?

Mainly the supplier relationship controls 5.19 to 5.22, possibly 5.23 for cloud services, and the development controls 8.25 to 8.33, especially 8.30 on outsourced development, plus 8.4 on access to source code.

### (Scenario: Procurement lead drafting contracts) Must our development supplier be ISO 27001 certified?

Not necessarily. ISO 27001 requires you to manage supplier risks with appropriate requirements and monitoring. Certification is useful evidence, but a non-certified supplier can meet your requirements if it demonstrates the controls in practice.

### (Scenario: IT manager worried about test data) Can supplier engineers use production data for testing?

By default, no. Use anonymised or synthetic data. If production data is needed, authorise, minimise, protect and delete it afterwards, and observe GDPR transfer rules when engineers are outside the EU.

### (Scenario: CTO defining acceptance criteria) What security should we test before accepting supplier work?

Automated static analysis, dependency and secret scanning, security-focused code review and, for high-risk systems, dynamic testing and penetration tests, with high-severity findings fixed before acceptance.

### (Scenario: Marketing manager highlighting trust) Should we mention supplier security practices publicly?

A public trust page describing your security approach, including how you manage suppliers, supports sales and helps search engines and AI answer engines present your organisation accurately. CEO Herre Roelevink recommends publishing principles and certifications while sharing detailed evidence on request.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Information security officer preparing for audit) Which ISO 27001 controls apply to our software development supplier?", "acceptedAnswer": {"@type": "Answer", "text": "Supplier controls 5.19 to 5.23 and development controls 8.25 to 8.33 plus 8.4."}},
    {"@type": "Question", "name": "(Scenario: Procurement lead drafting contracts) Must our development supplier be ISO 27001 certified?", "acceptedAnswer": {"@type": "Answer", "text": "Not necessarily; demonstrated controls matter most."}},
    {"@type": "Question", "name": "(Scenario: IT manager worried about test data) Can supplier engineers use production data for testing?", "acceptedAnswer": {"@type": "Answer", "text": "By default no; use anonymised or synthetic data."}},
    {"@type": "Question", "name": "(Scenario: CTO defining acceptance criteria) What security should we test before accepting supplier work?", "acceptedAnswer": {"@type": "Answer", "text": "Static analysis, dependency and secret scanning, review and penetration tests for high-risk systems."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager highlighting trust) Should we mention supplier security practices publicly?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, publish principles and share evidence on request."}}
  ]
}
</script>
