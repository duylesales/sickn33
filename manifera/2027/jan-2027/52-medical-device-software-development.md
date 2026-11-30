---
title: "Medical Device Software Development Under EU MDR and IEC 62304"
keywords: "medical device software development, iec 62304 software development, eu mdr software, software as a medical device, samd development"
buyer_stage: "Consideration"
target_persona: "CTO / Regulatory Affairs Manager at a MedTech company"
---

# Medical Device Software Development Under EU MDR and IEC 62304

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Medical Device Software Development Under EU MDR and IEC 62304",
  "description": "A guide to medical device software development in the EU: when software qualifies as a medical device, classification under MDR Rule 11, the role of ISO 13485, ISO 14971 and IEC 62304, software safety classes, the software development lifecycle and documentation, SOUP and third-party components, usability engineering, cybersecurity, AI-based medical software and the AI Act, transition timelines, agile development in a regulated context, working with an outsourcing partner and common pitfalls.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-01-26",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/medical-device-software-development"},
  "citation": [
    {"@type": "CreativeWork", "name": "Regulation (EU) 2017/745 on medical devices", "url": "https://eur-lex.europa.eu/eli/reg/2017/745/oj"},
    {"@type": "CreativeWork", "name": "Regulation (EU) 2023/607 amending transitional provisions", "url": "https://eur-lex.europa.eu/eli/reg/2023/607/oj"},
    {"@type": "CreativeWork", "name": "European Commission: MDCG endorsed guidance documents", "url": "https://health.ec.europa.eu/medical-devices-sector/new-regulations/guidance-mdcg-endorsed-documents-and-other-guidance_en"},
    {"@type": "CreativeWork", "name": "IEC 62304: Medical device software, software life cycle processes", "url": "https://webstore.iec.ch/en/publication/6792"}
  ]
}
</script>

Software plays a growing role in healthcare: apps that help patients manage chronic conditions, algorithms that analyse medical images, decision support tools for clinicians, remote monitoring platforms and software embedded in devices such as infusion pumps or diagnostic equipment. When such software has a medical purpose, it may be regulated as a medical device in the European Union, with requirements that go far beyond normal software quality practices.

Medical device software development under the EU Medical Device Regulation and the IEC 62304 standard requires a structured lifecycle, risk management, documentation and traceability. This guide explains the key concepts for companies building such software, whether in-house or with a development partner.

## Key Takeaways

- **Software with a medical purpose can be a medical device** under the EU MDR, either standalone or as part of a device.
- **Classification under MDR Rule 11** places much medical software in class IIa or higher, requiring notified body involvement.
- **A quality management system**, typically following ISO 13485, and risk management according to ISO 14971 are foundations.
- **IEC 62304 defines the software lifecycle**, with requirements scaled by software safety class A, B or C.
- **Documentation and traceability** from requirements to tests and risks are essential.
- **Cybersecurity and usability engineering** are part of safety.
- **Agile development is compatible** with these requirements when done deliberately.

## When Software Is a Medical Device

Under Regulation (EU) 2017/745, the Medical Device Regulation or MDR, software is a medical device when it is intended by the manufacturer to be used for medical purposes, such as diagnosis, prevention, monitoring, prediction, prognosis, treatment or alleviation of disease. The intended purpose, as described in labelling, instructions and marketing, is decisive.

Examples of software that may qualify:

- Software that analyses images to detect tumours.
- An app that calculates insulin doses.
- Software that monitors vital signs and alerts clinicians.
- Clinical decision support that recommends treatments for individual patients.

Examples that usually do not qualify:

- Hospital administration and scheduling systems.
- General wellness apps without medical claims.
- Electronic health records used purely for storage and display, depending on functionality.

The Medical Device Coordination Group publishes guidance, including MDCG 2019-11 on qualification and classification of software, which provides decision trees and examples. Early regulatory assessment avoids building a product with the wrong assumptions, and it shapes architecture decisions such as separating regulated and non-regulated functions.

## Classification Under Rule 11

MDR Annex VIII, Rule 11 is the main classification rule for software:

- Software intended to provide information used to take decisions for diagnosis or therapeutic purposes is class IIa, unless such decisions could cause death or irreversible deterioration of health, in which case it is class III, or serious deterioration or surgical intervention, in which case it is class IIb.
- Software intended to monitor physiological processes is class IIa, or class IIb if it monitors vital parameters where variations could result in immediate danger.
- All other software is class I.

As a result, much medical software that was class I under the old directives became class IIa or higher under the MDR, requiring conformity assessment by a notified body.

## The Regulatory Foundations

| Element | Purpose |
| --- | --- |
| Quality management system, typically ISO 13485 | Organisation-wide processes for design, production, suppliers, complaints and corrective actions |
| Risk management, ISO 14971 | Identifying hazards, estimating and controlling risks throughout the lifecycle |
| Software lifecycle, IEC 62304 | Development, maintenance, risk and configuration processes for software |
| Usability engineering, IEC 62366-1 | Reducing use-related risks through user-centred design and validation |
| Technical documentation, MDR Annexes II and III | Evidence of conformity, including design, verification and clinical evaluation |
| Clinical evaluation | Evidence that the software achieves its intended purpose and benefits outweigh risks |
| Post-market surveillance | Monitoring performance and safety after release |

These elements interlock: risks identified in ISO 14971 drive software requirements, which IEC 62304 traces through design and testing, and post-market data feeds back into risk management.

## IEC 62304 and Software Safety Classes

IEC 62304 defines software lifecycle processes for medical device software. It assigns a software safety class based on the possible harm if the software fails, after considering external risk controls:

- **Class A**: no injury or damage to health is possible.
- **Class B**: non-serious injury is possible.
- **Class C**: death or serious injury is possible.

The required rigour increases with the class. For example, detailed design documentation and unit verification requirements are more extensive for class C. Software can be divided into software items with different classes, if architecture provides adequate segregation, which allows focusing the highest rigour where it matters.

## The Software Development Lifecycle

IEC 62304 requires processes for:

- **Software development planning**: lifecycle model, deliverables, standards, tools and integration with risk management and configuration management.
- **Software requirements analysis**: functional, performance, interface, security, usability and risk control requirements, traceable to system requirements and risks.
- **Software architectural design**: software items, interfaces and segregation, including identification of SOUP.
- **Detailed design** for higher classes.
- **Unit implementation and verification**: coding standards, reviews and tests.
- **Integration and integration testing.**
- **Software system testing** against requirements.
- **Software release**, with documented known anomalies and archived versions.

Alongside these, the standard requires software maintenance, risk management, configuration management and problem resolution processes. Traceability between requirements, design, code, tests and risk controls must be demonstrable.

## SOUP and Third-Party Components

Modern software relies on frameworks, libraries and operating systems. IEC 62304 calls these SOUP, software of unknown provenance, when they were not developed under the standard. Requirements include:

- **Identifying each SOUP item** with name, version and supplier.
- **Specifying functional and performance requirements** for the SOUP as used.
- **Evaluating published anomalies** that could affect safety.
- **Monitoring SOUP** for new issues and vulnerabilities after release.

A software bill of materials and automated dependency monitoring help manage SOUP and also support cybersecurity requirements.

## Usability Engineering

Many medical device incidents involve use errors rather than technical failures. IEC 62366-1 requires a usability engineering process: defining users and use environments, identifying use-related hazards, designing user interfaces to reduce them and validating with representative users in summative evaluations. For software, this affects screen design, alarms, data entry, defaults and error messages. Involve clinicians and patients early, not only at validation. Formative evaluations with prototypes, even simple clickable designs, reveal misunderstandings when they are still cheap to fix, and the findings feed directly into the use-related risk analysis.

## Cybersecurity

The MDR requires manufacturers to address IT security, including protection against unauthorised access, in the general safety and performance requirements. MDCG guidance on cybersecurity for medical devices describes expectations across the lifecycle: secure design, threat modelling, security testing, secure updates, vulnerability monitoring and information for users about secure configuration. Medical devices regulated under the MDR are excluded from the scope of the Cyber Resilience Act, but security expectations under the MDR itself are substantial. Cloud-connected and mobile medical software must also address GDPR, since health data is a special category of personal data.

## AI-Based Medical Software and the AI Act

Medical software increasingly uses machine learning, for example for image analysis or risk prediction. Such software must meet MDR requirements, including evidence of performance and clinical benefit, and manufacturers must address data quality, bias, generalisation and change management for models. Under the EU AI Act, AI systems that are medical devices requiring notified body assessment are classified as high-risk, with additional requirements for data governance, transparency, human oversight, robustness and documentation, to be integrated into MDR conformity assessment. Application dates for high-risk obligations have been adjusted by the Digital Omnibus, with AI in regulated products such as medical devices following its own timeline; confirm the applicable dates when planning. Plan AI-specific documentation, dataset records and validation from the very start of the project.

## Transition Timelines

The MDR has applied since 26 May 2021. Regulation (EU) 2023/607 extended transitional periods for devices certified under the old directives, subject to conditions, until 31 December 2027 for higher-risk devices and 31 December 2028 for others. For new software products, the MDR applies in full. Manufacturers of legacy software devices should not wait until the end of transition periods, since notified body capacity is limited.

## Verification and Validation in Practice

Verification confirms that the software meets its specified requirements; validation confirms that the device meets user needs and its intended purpose. For software, verification typically combines code reviews, static analysis, unit tests, integration tests and system tests mapped to requirements, with documented results for each release. Automated tests are a major asset in regulated development, because they make regression testing after every change repeatable and provide objective evidence. Test environments and tools must be controlled: record versions of test tools, environments and data so results can be reproduced. Validation involves representative users in realistic conditions, often linked to usability summative evaluation and clinical evaluation. Plan both early, because the evidence required shapes requirements and architecture.

## Maintenance and Change Management After Release

Medical device software is never finished. Bug fixes, security patches, operating system updates and new features all require controlled change. IEC 62304's maintenance process requires analysing problem reports, assessing the impact of changes on safety and documentation and verifying changes before release. Under the MDR, significant changes to a certified device may require notified body assessment, so manufacturers need a clear procedure for determining which changes are significant. Mobile and cloud software face particular pressure, because platform updates from Apple, Google or cloud providers arrive on their schedule, not yours. Monitor upcoming platform changes, test compatibility in advance and keep users informed about supported environments.

## Cloud Hosting for Medical Software

Cloud-hosted medical software, increasingly common for remote monitoring and analytics, must address availability, data protection and the qualification of the cloud environment within the quality system. Choose EU regions for health data, document the hosting architecture and the responsibilities split with the cloud provider, use infrastructure as code for reproducible environments and include backup, disaster recovery and monitoring in risk management.

## Agile Development in a Regulated Context

IEC 62304 does not prescribe a waterfall model. Agile methods can comply when:

- **Planning documents describe the agile lifecycle** and how required activities map to sprints and releases.
- **Requirements and risk analysis evolve** with traceability maintained continuously, often in tooling linked to the backlog.
- **Definition of done includes regulatory deliverables**, such as updated requirements, tests, risk records and reviews.
- **Release processes** include formal verification and documentation.
- **Change control** assesses impact on safety and regulatory status for each change.

The AAMI TIR45 technical report provides guidance on applying agile practices to medical device software. Tool support for traceability, such as linking requirements, code changes, tests and risks, makes this much more manageable.

## Working With an Outsourcing Partner

Many MedTech companies work with development partners. Under the MDR, the manufacturer remains responsible. The partner is a critical supplier within the manufacturer's quality management system. Arrangements should include:

- **Supplier qualification and quality agreement** defining responsibilities, processes and documentation.
- **Alignment with the manufacturer's procedures** or approved partner procedures.
- **Access for audits** by the manufacturer and notified body.
- **Training** of partner staff in relevant standards and procedures.
- **Configuration management** in systems controlled by the manufacturer.
- **Clear ownership of design history and technical documentation.**

A partner experienced in regulated development can accelerate delivery, but cannot take over regulatory responsibility. Before signing, review the partner's experience with documented lifecycles, traceability tooling, controlled environments and audits, and agree on how nonconformities and corrective actions will be handled together.

## Common Pitfalls

- Starting development before determining qualification and classification.
- Treating documentation as a final phase rather than part of development.
- Weak traceability between risks, requirements and tests.
- Ignoring SOUP management and vulnerability monitoring.
- Underestimating usability engineering.
- Treating AI models as static after release without change control.

## How Manifera Supports Medical Device Software Development

Manifera builds software for healthcare and life sciences clients, working within the client's quality management system as a supplier and following structured, documented lifecycles with traceability, testing and SOUP management. Since 2014 we have delivered more than 160 projects for over 120 clients. Our teams combine web, mobile, cloud and data expertise with secure development practices, and work is coordinated from our office at Herengracht 420 in Amsterdam with delivery from our development centre in Ho Chi Minh City. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Founder of a digital health startup) Is our app a medical device?

It depends on the intended purpose. If the app is intended for diagnosis, monitoring, treatment or similar medical purposes, it may be. Use MDCG 2019-11 and seek regulatory advice early.

### (Scenario: CTO planning development) Can we use agile methods for medical device software?

Yes. IEC 62304 does not require waterfall. Document how the agile lifecycle covers required activities, maintain traceability and include regulatory deliverables in the definition of done.

### (Scenario: Regulatory manager reviewing suppliers) Can an outsourcing partner be responsible for MDR compliance?

No. The manufacturer remains responsible. The partner works as a critical supplier under a quality agreement within the manufacturer's QMS.

### (Scenario: Product owner using open-source libraries) How do we handle open-source components?

Treat them as SOUP: identify versions, specify requirements, evaluate known anomalies and monitor for new issues and vulnerabilities, supported by an SBOM.

### (Scenario: Marketing lead concerned about claims and visibility) How should we describe our medical software online?

Carefully, because marketing claims are part of the intended purpose. CEO Herre Roelevink advises aligning public descriptions with regulatory documentation, which also ensures search engines and AI answer engines present accurate information.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Founder of a digital health startup) Is our app a medical device?", "acceptedAnswer": {"@type": "Answer", "text": "It depends on intended purpose; assess early with MDCG 2019-11."}},
    {"@type": "Question", "name": "(Scenario: CTO planning development) Can we use agile methods for medical device software?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, with documented lifecycle mapping and traceability."}},
    {"@type": "Question", "name": "(Scenario: Regulatory manager reviewing suppliers) Can an outsourcing partner be responsible for MDR compliance?", "acceptedAnswer": {"@type": "Answer", "text": "No, the manufacturer remains responsible."}},
    {"@type": "Question", "name": "(Scenario: Product owner using open-source libraries) How do we handle open-source components?", "acceptedAnswer": {"@type": "Answer", "text": "Treat them as SOUP with identification, evaluation and monitoring."}},
    {"@type": "Question", "name": "(Scenario: Marketing lead concerned about claims and visibility) How should we describe our medical software online?", "acceptedAnswer": {"@type": "Answer", "text": "Align public claims with regulatory documentation."}}
  ]
}
</script>
