---
title: "DPIA for Software Projects: When a Data Protection Impact Assessment Is Required and How Developers Contribute"
keywords: "dpia for software projects, data protection impact assessment, gdpr article 35, privacy by design software development, dpia template software"
buyer_stage: "Consideration"
target_persona: "Data Protection Officer / Product Owner"
---

# DPIA for Software Projects: When a Data Protection Impact Assessment Is Required and How Developers Contribute

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "DPIA for Software Projects: When a Data Protection Impact Assessment Is Required and How Developers Contribute",
  "description": "A practical guide to data protection impact assessments for software projects under GDPR Article 35: when a DPIA is required, the criteria used by regulators, the minimum content, how to run a DPIA alongside development, the role of controllers, processors and development partners, translating risks into technical measures, AI and profiling, documentation, prior consultation and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-17",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/dpia-software-projects"},
  "about": [{"@type": "Thing", "name": "Data protection impact assessment"}, {"@type": "Legislation", "name": "General Data Protection Regulation"}],
  "citation": [
    {"@type": "CreativeWork", "name": "GDPR Article 35: Data protection impact assessment", "url": "https://gdpr-info.eu/art-35-gdpr/"},
    {"@type": "CreativeWork", "name": "GDPR Article 25: Data protection by design and by default", "url": "https://gdpr-info.eu/art-25-gdpr/"},
    {"@type": "CreativeWork", "name": "EDPB: Guidelines on DPIA and high-risk processing", "url": "https://www.edpb.europa.eu/our-work-tools/our-documents/guidelines/data-protection-impact-assessments-high-risk-processing_en"},
    {"@type": "CreativeWork", "name": "European Commission: Data protection", "url": "https://commission.europa.eu/law/law-topic/data-protection_en"},
    {"@type": "CreativeWork", "name": "OWASP Threat Modeling", "url": "https://owasp.org/www-community/Threat_Modeling"}
  ]
}
</script>

The product team has finished the designs for a new customer app. It will use location data to suggest nearby service points, analyse purchase history to personalise offers and let users upload photos of damaged products for warranty claims. Two weeks before the planned launch, the data protection officer asks for the DPIA. Nobody has started one. The launch is postponed, developers are pulled into meetings about data flows they built months ago, and some design decisions, such as storing precise location history indefinitely, turn out to be hard to justify and expensive to change.

A data protection impact assessment is not a document to produce at the end. Under the General Data Protection Regulation it is a process for identifying and reducing privacy risks before processing starts, and it works best when it runs alongside design and development. This guide explains when a DPIA is required, what it must contain and how product owners, architects and developers, including external development partners, contribute so the assessment improves the product instead of delaying it.

## Key Takeaways

- **A DPIA is required when processing is likely to result in a high risk** to individuals' rights and freedoms, as set out in GDPR Article 35.
- **Regulators use criteria** such as profiling, large-scale processing of sensitive data, systematic monitoring and innovative technology to identify high-risk processing.
- **The controller is responsible**, but developers and processors provide essential input and implement measures.
- **Start early**, during design, when risks can still be reduced cheaply.
- **Translate risks into concrete technical and organisational measures** that become backlog items.
- **Keep the DPIA alive**: review it when the processing changes.

## When Is a DPIA Required?

Article 35 of the GDPR requires a DPIA where a type of processing, in particular using new technologies, is likely to result in a high risk to the rights and freedoms of natural persons. It names three cases explicitly:

- **Systematic and extensive evaluation** of personal aspects based on automated processing, including profiling, with decisions producing legal or similarly significant effects.
- **Large-scale processing of special categories of data**, such as health data, or data on criminal convictions.
- **Systematic monitoring of publicly accessible areas on a large scale.**

The European Data Protection Board has endorsed guidelines that list criteria indicating high risk, including evaluation or scoring, automated decision-making with significant effects, systematic monitoring, sensitive or highly personal data, large-scale processing, matching or combining datasets, data concerning vulnerable people such as children, employees or patients, innovative use of technology and processing that prevents people from exercising rights or using services. As a rule of thumb from these guidelines, processing that meets two or more criteria will usually require a DPIA.

National supervisory authorities, including the Dutch Autoriteit Persoonsgegevens, publish lists of processing operations for which a DPIA is mandatory in their jurisdiction. Check the list for each country where you operate.

## Typical Software Projects That Need a DPIA

| Project type | Why a DPIA is likely needed |
| --- | --- |
| Patient portal or health app | Special category data, vulnerable individuals |
| HR or employee monitoring system | Employees as vulnerable subjects, monitoring |
| Credit or risk scoring | Evaluation and automated decisions with significant effects |
| Customer profiling and personalisation at scale | Profiling, large scale, combining data |
| Location tracking apps | Systematic monitoring, highly personal data |
| AI systems processing personal data | Innovative technology, often profiling |
| Camera or sensor analytics | Systematic monitoring |
| Platforms for children or education | Vulnerable subjects |

When in doubt, a short pre-assessment documenting why a DPIA is or is not needed is good practice.

## What a DPIA Must Contain

Article 35(7) sets out the minimum content:

1. **A systematic description** of the processing operations and purposes, including legitimate interests where relevant.
2. **An assessment of necessity and proportionality** of the processing in relation to the purposes.
3. **An assessment of the risks** to the rights and freedoms of data subjects.
4. **The measures envisaged** to address the risks, including safeguards, security measures and mechanisms to ensure protection of personal data and demonstrate compliance.

If the DPIA indicates high residual risk that cannot be mitigated, the controller must consult the supervisory authority before processing, under Article 36.

## Roles: Controller, Processor and Development Partner

- **The controller**, the organisation that determines purposes and means of processing, is responsible for carrying out the DPIA and must seek the advice of its data protection officer where one is designated.
- **Processors**, such as hosting providers or SaaS vendors processing data on the controller's behalf, must assist the controller in ensuring compliance, including with DPIAs, according to GDPR and the data processing agreement.
- **Development partners** who build the software contribute technical knowledge: data flows, storage, access controls, security measures, logging and retention mechanisms. Depending on their role, they may also be processors, for example when they operate the system or access production data for support.

In practice, a DPIA is a collaboration between business owners, the data protection officer, security specialists and the development team.

## Running a DPIA Alongside Development

A practical approach integrates the DPIA into the project lifecycle:

| Project phase | DPIA activity |
| --- | --- |
| Idea and business case | Pre-assessment: is a DPIA likely required? |
| Discovery and design | Describe processing, data categories, purposes, legal basis, data flows |
| Architecture | Identify risks and candidate measures; combine with threat modeling |
| Development | Implement measures as backlog items; document decisions |
| Testing | Verify measures, such as access controls and retention |
| Pre-launch | Finalise assessment, DPO advice, sign-off by controller |
| Operation | Review on significant changes, incidents or new purposes |

Running the DPIA in parallel with design means that privacy-friendly choices, such as collecting less data or pseudonymising early, are made when they cost least.

## Describing the Processing: What Developers Provide

The systematic description needs technical precision. Developers and architects contribute:

- **Data inventory**: which personal data fields are collected, from which sources and in which systems they are stored.
- **Data flow diagrams**: how data moves between frontend, backend, databases, third-party services, analytics and integrations.
- **Processors and sub-processors**: cloud providers, email services, analytics tools, AI APIs, support tools, including their locations.
- **Retention**: how long data is kept in each store, including backups and logs.
- **Access**: who can access which data, including support staff and developers.
- **Security measures**: encryption, authentication, authorisation, logging and monitoring.

A data flow diagram prepared for threat modeling can be reused, which links privacy and security assessments naturally.

## Assessing Necessity and Proportionality

This step asks whether the processing is justified:

- **Is each data element necessary** for the stated purpose?
- **Is there a less intrusive alternative**, such as aggregated instead of individual data, or approximate instead of precise location?
- **Is the legal basis appropriate**, such as consent, contract or legitimate interest?
- **Are retention periods justified?**
- **How are data subjects informed**, and how can they exercise their rights?

Product teams sometimes find that features can be redesigned with less data and the same value, which reduces both risk and compliance effort.

## Identifying and Assessing Risks

Risks in a DPIA concern people, not only the organisation. Consider:

- **Unauthorised access** leading to disclosure of sensitive data.
- **Function creep**, where data is later used for other purposes.
- **Inaccurate data or profiling** leading to unfair decisions.
- **Lack of transparency**, where people do not understand what happens to their data.
- **Inability to exercise rights**, such as access, correction or deletion.
- **Discrimination or exclusion** through automated decisions.
- **Chilling effects** from monitoring.

Assess likelihood and severity for each, considering existing measures.

## Translating Risks Into Measures

Measures should be specific and implementable:

| Risk | Example measures |
| --- | --- |
| Unauthorised access | Role-based access, MFA for staff, encryption, access logging and reviews |
| Excessive collection | Remove fields, make optional data truly optional, use approximate values |
| Long retention | Automated deletion jobs, retention policies for backups and logs |
| Profiling unfairness | Human review of significant decisions, explainability, bias testing |
| Lack of transparency | Clear privacy notices, in-app explanations, consent management |
| Rights handling | Self-service data export and deletion, documented processes |
| Third-party transfers | EU hosting, data processing agreements, transfer mechanisms, minimised data sharing |

Article 25 of the GDPR, data protection by design and by default, requires such measures to be built into systems. Turning them into user stories and acceptance criteria makes them part of development rather than a separate checklist.

## DPIAs for AI and Analytics

AI and analytics projects often meet several high-risk criteria. Specific considerations:

- **Training data**: where it comes from, whether it contains personal data and on what legal basis.
- **Model outputs**: whether they constitute profiling or automated decisions.
- **Accuracy and bias**: how errors and unequal outcomes are detected and handled.
- **Third-party AI services**: where prompts and outputs are processed and stored, and whether they are used for model training.
- **Explainability**: how decisions can be explained to affected individuals.

For AI systems that also fall under the EU AI Act, other assessments may apply, such as fundamental rights impact assessments for certain deployers of high-risk systems. Coordinate these with the DPIA to avoid duplicated effort.

## A Worked Example: The Customer App From the Introduction

Return to the customer app with location suggestions, personalised offers and photo uploads. A DPIA started during design would have described three processing activities. For location, the team would have asked whether precise, continuous location history is necessary, and concluded that the feature only needs the user's approximate location at the moment they open the service point finder, processed on the device or sent once without storage. For personalisation, the assessment would have identified profiling based on purchase history, checked the legal basis, provided an easy opt-out and excluded sensitive inferences, such as health-related purchases, from the profile. For photo uploads, it would have noted that photos may contain faces, addresses or other personal details, leading to measures such as limited access for warranty staff, automatic deletion after the claim is closed and stripping location metadata from images on upload. Each measure would have become a user story with acceptance criteria. The result: a product with fewer risks, a launch on schedule and a privacy notice that users can actually understand.

## Privacy-Enhancing Techniques Developers Can Use

Several technical techniques reduce privacy risk and are worth considering in every DPIA. Pseudonymisation replaces direct identifiers with tokens, so analytics and testing can work without exposing identities, while the mapping is kept separately under strict access. Aggregation and generalisation, such as reporting by region instead of address or by age band instead of birth date, keep analytical value while lowering risk. Client-side processing keeps data on the user's device when the server does not need it. Encryption at the field level protects especially sensitive data even from database administrators. Short-lived storage with automated deletion avoids accumulating data that serves no purpose. Synthetic or anonymised test data keeps production personal data out of development environments. Documenting which techniques were considered and why some were chosen strengthens the necessity and proportionality assessment.

## Data Subject Rights by Design

A DPIA should check whether people can actually exercise their rights. That means the system can find all data about a person across databases, file storage, logs, backups and third-party services, export it in a usable format, correct it and delete it where required, with documented exceptions such as legal retention obligations. Building these capabilities into the architecture early, for example with a consistent person identifier and a registry of where personal data lives, is far easier than retrofitting them when the first deletion request arrives.

## Documentation and Sign-Off

A DPIA should be documented in a structured format, including:

- The description, necessity assessment, risk assessment and measures.
- The advice of the data protection officer and how it was handled.
- Views of data subjects or their representatives where appropriate.
- Sign-off by the accountable business owner.
- A review date or triggers for review.

Templates are available from supervisory authorities and industry bodies. Keep the DPIA with project documentation, versioned, so it can be updated.

## Involving Data Subjects

The GDPR asks controllers to seek the views of data subjects or their representatives on intended processing where appropriate. In software projects this can be practical and valuable: usability tests can include questions about whether users understand what data is collected, works councils can review employee-facing systems, patient panels can comment on health apps and customer advisory boards can react to personalisation features. These conversations often reveal concerns that the project team did not anticipate and lead to clearer explanations or simpler designs. Record what you asked, what you heard and how it influenced the design. Where consulting data subjects is not appropriate, for example because it would compromise security or commercial confidentiality, note the reason in the DPIA, so the decision is transparent to the data protection officer and, if needed, the supervisory authority.

## DPIA and Security: One Effort, Two Perspectives

Security assessments and DPIAs overlap but are not the same. A threat model asks how the system could be attacked and what the organisation could lose. A DPIA asks how individuals could be harmed, including by legitimate but excessive or unfair processing. Use the same data flow diagram for both, run the sessions close together and cross-reference findings: an access control weakness is both a security and a privacy risk, while excessive retention is mainly a privacy issue that security tools would never flag. Combining them saves time and gives decision makers a complete picture. It also helps development teams, who receive one consolidated list of measures instead of two overlapping sets of requirements from different departments.

## Keeping the DPIA Current

Processing changes over time: new features, new data sources, new processors, new purposes. Review the DPIA when:

- **A significant feature changes** what data is collected or how it is used.
- **A new processor or AI service** is introduced.
- **An incident** reveals unanticipated risks.
- **Regulatory guidance** changes.

Adding a privacy check to the definition of ready for stories that touch personal data helps identify when a review is needed.

## Common Mistakes

- Starting the DPIA just before launch.
- Treating it as a legal document without technical input.
- Describing data flows vaguely, missing analytics, logs and third-party services.
- Identifying risks without concrete, implemented measures.
- Never reviewing the DPIA after go-live.
- Assuming the development partner or hosting provider is responsible for the DPIA.
- Forgetting test and development environments, where copies of production data often live with weaker controls.
- Overlooking logs and analytics tools, which frequently collect more personal data than the application itself.

Done early and in collaboration with the people who build the system, a DPIA is one of the most practical design tools available. It surfaces risks while they are still cheap to fix and produces a product that users and regulators can trust.

## How Manifera Supports DPIAs

Manifera helps clients carry out DPIAs as part of software projects: we provide data inventories, data flow diagrams, processor lists and descriptions of security measures, propose privacy-friendly design alternatives and implement measures such as access controls, retention automation and self-service rights handling. As a development partner and, where applicable, processor, we work under data processing agreements with clear responsibilities. Our Amsterdam office at Herengracht 420 works with your data protection officer and product owners, while our engineering team in Ho Chi Minh City implements measures under strict access controls. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Product owner starting a new app) How do we know whether our project needs a DPIA?

Check whether the processing meets high-risk criteria such as profiling, sensitive data, systematic monitoring, large scale, vulnerable subjects or innovative technology, and consult your national authority's list. Document a pre-assessment either way.

### (Scenario: Data protection officer) When should the DPIA start?

During discovery and design, so risks can be addressed through design choices. It should be finalised before processing begins.

### (Scenario: CTO of a development partner) Is the software supplier responsible for the DPIA?

The controller is responsible. Suppliers and processors assist by providing technical information and implementing measures, as agreed in contracts and data processing agreements.

### (Scenario: Head of data planning an AI feature) Do AI features always need a DPIA?

Not always, but AI processing personal data often meets several high-risk criteria, such as profiling and innovative technology. Assess carefully and coordinate with any AI Act obligations.

### (Scenario: Marketing manager planning personalisation) Does personalised marketing require a DPIA?

Large-scale profiling and combining datasets for personalisation often do. CEO Herre Roelevink recommends treating privacy as a trust feature: clear explanations of how personal data is used strengthen customer relationships and the credibility of your brand online.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Product owner starting a new app) How do we know whether our project needs a DPIA?", "acceptedAnswer": {"@type": "Answer", "text": "Check high-risk criteria and your authority's list, and document a pre-assessment."}},
    {"@type": "Question", "name": "(Scenario: Data protection officer) When should the DPIA start?", "acceptedAnswer": {"@type": "Answer", "text": "During discovery and design, finalised before processing begins."}},
    {"@type": "Question", "name": "(Scenario: CTO of a development partner) Is the software supplier responsible for the DPIA?", "acceptedAnswer": {"@type": "Answer", "text": "No, the controller is; suppliers assist with information and measures."}},
    {"@type": "Question", "name": "(Scenario: Head of data planning an AI feature) Do AI features always need a DPIA?", "acceptedAnswer": {"@type": "Answer", "text": "Not always, but they often meet several high-risk criteria."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager planning personalisation) Does personalised marketing require a DPIA?", "acceptedAnswer": {"@type": "Answer", "text": "Large-scale profiling often does; assess carefully."}}
  ]
}
</script>
