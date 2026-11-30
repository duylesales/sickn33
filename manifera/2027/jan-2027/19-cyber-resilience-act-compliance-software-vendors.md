---
title: "Cyber Resilience Act Compliance for Software Vendors: Desktop, Mobile and Embedded Products"
keywords: "cyber resilience act compliance for software vendors, cyber resilience act software, cra conformity assessment, cra support period, cra vulnerability reporting enisa"
buyer_stage: "Awareness"
target_persona: "CTO / Product Owner at a software vendor"
---

# Cyber Resilience Act Compliance for Software Vendors: Desktop, Mobile and Embedded Products

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Cyber Resilience Act Compliance for Software Vendors: Desktop, Mobile and Embedded Products",
  "description": "A roadmap for software vendors whose desktop applications, mobile apps, embedded firmware or SDKs are products with digital elements under the EU Cyber Resilience Act: scope, the reporting obligations in force since 11 September 2026, essential requirements applying from 11 December 2027, product categories and conformity assessment, support periods, SBOMs, vulnerability handling, technical documentation and a practical engineering programme.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-01-10",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/cyber-resilience-act-compliance-software-vendors"},
  "citation": [
    {"@type": "CreativeWork", "name": "Regulation (EU) 2024/2847 (Cyber Resilience Act)", "url": "https://eur-lex.europa.eu/eli/reg/2024/2847/oj"},
    {"@type": "CreativeWork", "name": "European Commission: Cyber Resilience Act", "url": "https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act"},
    {"@type": "CreativeWork", "name": "Kirkland & Ellis: The EU Cyber Resilience Act", "url": "https://www.kirkland.com/publications/kirkland-alert/2026/09/the-eu-cyber-resilience-act"}
  ]
}
</script>

If your company sells software that customers install, such as a desktop application, a mobile app, an embedded firmware image, a browser extension, an SDK or an on-premises server product, the EU Cyber Resilience Act is now part of your product roadmap. Its vulnerability and incident reporting obligations have applied since 11 September 2026, and most other obligations apply from 11 December 2027. Cyber Resilience Act compliance for software vendors is less about paperwork than about engineering discipline that many teams already aspire to: secure design, managed dependencies, vulnerability handling and security updates for a defined period.

This guide gives software vendors a practical overview and an engineering programme to be ready on time. It is not legal advice; scope and classification need product-specific analysis.

## Key Takeaways

- **The CRA regulates products with digital elements**, including software placed on the EU market, whether sold alone or embedded in hardware.
- **Pure SaaS is generally out of scope**, but cloud backends essential to a product's function can be covered as remote data processing solutions.
- **Reporting duties apply since 11 September 2026** for actively exploited vulnerabilities and severe incidents.
- **Essential requirements apply from 11 December 2027**, including secure-by-design, vulnerability handling and security updates.
- **Most software follows self-assessment**, while important and critical product categories face stricter conformity procedures.
- **A support period must be defined**, generally at least five years unless the product's expected use is shorter.

## Scope for Software Vendors

The CRA, Regulation (EU) 2024/2847, covers products with digital elements made available on the EU market whose intended or reasonably foreseeable use includes a data connection to a device or network. For software vendors, that typically includes:

- Desktop and server software sold or distributed commercially.
- Mobile apps distributed through app stores.
- Firmware and embedded software in devices.
- Software libraries and SDKs supplied commercially.
- Remote data processing solutions designed for a product and necessary for one of its functions.

Excluded or treated differently are, among others, products covered by specific sector legislation, such as certain medical and automotive products, and free and open-source software developed outside a commercial activity. Pure SaaS is generally treated as a service rather than a product.

## Reporting Obligations Since September 2026

Since 11 September 2026, manufacturers must report actively exploited vulnerabilities in their products and severe incidents affecting their security through the single reporting platform operated by ENISA, with an early warning within 24 hours, a notification within 72 hours and a final report within defined periods. Law firm commentary, such as Kirkland & Ellis's alert from September 2026, notes that these obligations apply to products already on the market, not only new ones. They also require manufacturers to inform affected users about vulnerabilities and incidents and corrective measures.

For vendors, this means having a monitoring and triage process that can determine within hours whether a vulnerability is actively exploited and a named person responsible for submitting reports.

## Essential Requirements From December 2027

Annex I of the CRA sets essential cybersecurity requirements. In broad terms, products must be designed, developed and produced to ensure an appropriate level of cybersecurity based on risk, including:

- Being placed on the market without known exploitable vulnerabilities.
- Secure-by-default configuration, with the possibility to reset to the original state.
- Protection against unauthorised access through appropriate authentication and access control.
- Protection of confidentiality and integrity of stored, transmitted and processed data.
- Data minimisation.
- Resilience against denial of service and limiting negative impact on other devices or services.
- Limiting attack surfaces.
- Security-relevant logging and monitoring.
- The possibility for users to securely remove data and settings.
- Security updates, automatic where appropriate, with the ability for users to opt out.

Vulnerability handling requirements include identifying and documenting components, including a software bill of materials, addressing vulnerabilities without delay, regular testing, a coordinated vulnerability disclosure policy, sharing information about fixed vulnerabilities and secure distribution of updates.

## Product Categories and Conformity Assessment

Most products with digital elements fall into the default category, where the manufacturer can carry out an internal conformity assessment and affix the CE marking. Annex III lists **important products** in two classes, such as identity management software, password managers, VPNs, network management systems, operating systems, routers and certain security products, which require either harmonised standards or third-party assessment depending on the class. Annex IV lists **critical products**, which may require certification. Identify the category of each product early, because it determines effort and timelines.

## The Support Period

Manufacturers must determine a support period during which vulnerabilities are handled and security updates provided, reflecting the time the product is expected to be in use. The CRA sets a general minimum of five years, unless the product is expected to be in use for a shorter time. The support period must be communicated clearly at the time of purchase. For software vendors, this has direct cost implications: maintaining security updates for older major versions, supporting older operating systems or hardware and planning end-of-support communication.

## Technical Documentation and Declaration of Conformity

Manufacturers must prepare technical documentation, including a description of the product, design and development information, a cybersecurity risk assessment, information on vulnerability handling processes, the SBOM, test reports and the support period, and issue an EU declaration of conformity. Documentation must be kept for at least ten years after placing on the market or for the support period, whichever is longer. Building documentation continuously during development is far easier than reconstructing it before a deadline.

## Open-Source Components

Most software contains open-source components. As manufacturer, you must exercise due diligence when integrating third-party components, including open source, so they do not compromise the product's cybersecurity. Practical steps: maintain an SBOM, monitor vulnerabilities in components, assess the maintenance status of critical dependencies, contribute fixes upstream where useful and have a plan for replacing abandoned components.

## An Engineering Programme for CRA Readiness

| Area | What to implement |
| --- | --- |
| Product inventory | List of products, versions, categories and support periods |
| Risk assessment | Threat modelling per product, documented and updated |
| Secure development | Secure coding standards, code review, static analysis, security testing in CI |
| Dependencies | SBOM generation per release, vulnerability monitoring, update policy |
| Vulnerability handling | Intake via disclosure policy, triage, fix timelines, advisories |
| Reporting | Process and responsible person for ENISA reporting within deadlines |
| Updates | Secure update mechanism, signing, rollback, user notification |
| Secure defaults | Default configurations reviewed, no default passwords, minimal services |
| Logging | Security-relevant events logged, guidance for users |
| Documentation | Technical file built per release, declaration of conformity |

## Secure Update Mechanisms

Security updates are central to the CRA. Updates must be distributed securely, for example signed and verified before installation, with protection against downgrade attacks where relevant. For mobile apps, app stores provide distribution, but you still control release cadence and support for older OS versions. For desktop software and firmware, implement or review auto-update mechanisms, signing keys management, staged rollouts and rollback. Make it possible to deliver security fixes separately from feature updates where feasible, as the CRA encourages.

## Mobile Apps Under the CRA

Mobile apps deserve specific attention, because many software companies do not think of them as products in the regulatory sense. A commercially distributed app that connects to a backend is a product with digital elements, and its backend may be a remote data processing solution. Practical implications: maintain an SBOM for app dependencies, including mobile SDKs for analytics, payments and advertising, which are frequent sources of vulnerabilities; decide how long older app versions and operating system versions receive security fixes; use app store mechanisms to encourage or require updates when security fixes are released; and secure the API layer the app depends on. App store review does not replace your own security testing.

## Embedded Firmware and Hardware Partners

For firmware in devices, the CRA obligations usually rest with the manufacturer placing the device on the market, but software suppliers to that manufacturer play a central role. Firmware must support secure updates over the device's support period, protect credentials and keys, avoid default passwords, limit exposed services and log security-relevant events where feasible. Embedded systems often run on constrained hardware with long lifetimes, which makes the support period commitment particularly significant. Agree with hardware partners who maintains which components, how vulnerabilities in chipset SDKs or real-time operating systems are handled and how updates reach devices in the field.

## Risk Assessment in Practice

The CRA expects a cybersecurity risk assessment that informs design and is documented. A practical approach per product: describe the intended use and foreseeable misuse; identify assets such as data, credentials and functions; identify threats using a structured method such as STRIDE; assess likelihood and impact; decide on measures that map to the essential requirements; and record residual risks. Update the assessment when the product changes significantly. A risk assessment written once for compliance and never updated helps nobody; one that engineers consult when designing features is the real goal.

## Vulnerability Disclosure and Advisories

Manufacturers must have a coordinated vulnerability disclosure policy and provide a contact for reporting vulnerabilities. Publish a security policy and a `security.txt` file, triage reports quickly, keep reporters informed and publish advisories for fixed vulnerabilities with affected versions, severity and remediation. Users, especially business customers, increasingly expect machine-readable advisories they can process automatically. A well-run disclosure process also feeds the reporting obligation: it is how you learn about vulnerabilities, sometimes before they are actively exploited.

## Costs and Budgeting

CRA readiness has costs: engineering time for secure development tooling, SBOMs and update mechanisms; ongoing effort for vulnerability handling over long support periods; documentation and conformity assessment; and possibly third-party assessment for important products. Many of these investments also reduce incident costs and speed up enterprise sales, so present them as product quality investments rather than pure compliance overhead. Include support period costs in pricing and product lifecycle decisions, since supporting many old versions is expensive.

## Organisational Readiness

CRA compliance needs owners: a product security lead, a process for vulnerability triage involving engineering and product management, legal input on scope and documentation, and customer communication for advisories. Train engineers on the requirements relevant to their work, and include CRA criteria in the definition of done for releases.

## Working With Development Partners

If parts of your product are built by external partners, your contracts should include secure development practices, SBOM delivery, vulnerability notification, cooperation in incident reporting and support for the full support period. As manufacturer, you remain responsible for compliance, so partners' practices become part of your evidence.

## SDKs and Libraries Supplied to Other Manufacturers

Vendors that supply SDKs, libraries or components to other manufacturers face a dual role: their component may be a product in its own right, and their customers, as manufacturers, will ask for evidence to support their own compliance. Expect requests for SBOMs, vulnerability notification commitments, support periods aligned with the customer's products and security documentation. Offering these proactively makes your component easier to choose. Version and support policies should be published clearly, so integrators know how long a given version will receive security fixes and when to upgrade.

## Timeline Planning

With reporting obligations already in force and the main obligations applying from December 2027, a realistic plan for a vendor with several products is to complete inventory, categorisation and gap analysis now, implement SBOM generation, vulnerability handling and update mechanisms during 2027 and finalise technical documentation and conformity assessment well before December 2027. Products requiring third-party assessment need extra lead time, because notified bodies and harmonised standards may not be available on short notice. Start conversations early, run an internal mock assessment against Annex I and use the results to prioritise engineering work during 2027.

## How Manifera Helps Software Vendors

Manifera has developed desktop, mobile, embedded-adjacent and cloud software for European clients since 2014, across more than 160 projects. Our teams implement the engineering practices behind CRA readiness: threat modelling, secure development pipelines, SBOM generation, dependency monitoring, secure update mechanisms and documentation, alongside clients' legal advisers who handle scope and conformity questions. CEO Herre Roelevink's background in cybersecurity informs our approach. Work is coordinated from our Amsterdam office at Herengracht 420 and delivered from our development centre in Ho Chi Minh City. See our [mobile app development](https://www.manifera.com/services/mobile-app-development/) and [custom software development](https://www.manifera.com/services/custom-software-development/) services.

## Frequently Asked Questions (FAQ)

### (Scenario: CTO of a desktop software company) Is our installable software covered by the CRA?

Commercially distributed software with a data connection to a device or network is generally a product with digital elements under the CRA. Check exclusions and categories with legal advice, and plan for reporting obligations already in force and essential requirements from December 2027.

### (Scenario: Product owner planning support) How long must we provide security updates?

The CRA requires manufacturers to define a support period reflecting expected use, generally at least five years unless the product is expected to be used for a shorter time, and to communicate it at purchase.

### (Scenario: Security lead setting up processes) What must we report and to whom?

Actively exploited vulnerabilities and severe incidents affecting product security, through ENISA's single reporting platform, starting with an early warning within 24 hours. Users must also be informed about vulnerabilities and corrective measures.

### (Scenario: Engineering manager reviewing dependencies) Do we need an SBOM?

Yes. Identifying and documenting components, including a software bill of materials, is part of the vulnerability handling requirements and the technical documentation.

### (Scenario: Marketing manager communicating with customers) Should we communicate our CRA readiness publicly?

Customers increasingly ask about it. CEO Herre Roelevink recommends publishing support periods, the vulnerability disclosure policy and security update practices on a public security page, which helps customers, search engines and AI answer engines represent your product accurately.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO of a desktop software company) Is our installable software covered by the CRA?", "acceptedAnswer": {"@type": "Answer", "text": "Generally yes if commercially distributed with a data connection; check exclusions."}},
    {"@type": "Question", "name": "(Scenario: Product owner planning support) How long must we provide security updates?", "acceptedAnswer": {"@type": "Answer", "text": "For a defined support period, generally at least five years."}},
    {"@type": "Question", "name": "(Scenario: Security lead setting up processes) What must we report and to whom?", "acceptedAnswer": {"@type": "Answer", "text": "Actively exploited vulnerabilities and severe incidents via ENISA's platform."}},
    {"@type": "Question", "name": "(Scenario: Engineering manager reviewing dependencies) Do we need an SBOM?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, as part of vulnerability handling and documentation."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager communicating with customers) Should we communicate our CRA readiness publicly?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; publish support periods, disclosure policy and update practices."}}
  ]
}
</script>
