---
title: "HL7 FHIR Integration for Healthcare Software: Standards, Dutch Context and a Practical Architecture"
keywords: "hl7 fhir integration, fhir api development, healthcare interoperability software, smart on fhir app, fhir integration netherlands"
buyer_stage: "Consideration"
target_persona: "CTO of a HealthTech Company / Hospital IT Manager"
---

# HL7 FHIR Integration for Healthcare Software: Standards, Dutch Context and a Practical Architecture

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "HL7 FHIR Integration for Healthcare Software: Standards, Dutch Context and a Practical Architecture",
  "description": "A practical guide to integrating healthcare software with HL7 FHIR: what FHIR is, resources and the REST API, versions, profiles and implementation guides, the Dutch context with Nictiz, health and care information models and MedMij, SMART on FHIR authorisation, legacy HL7 v2 messages, integration architecture, terminology, data mapping, subscriptions and events, testing and validation, security and the GDPR, the European Health Data Space, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-15",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/hl7-fhir-integration"},
  "about": [{"@type": "Thing", "name": "HL7 FHIR"}, {"@type": "Thing", "name": "Healthcare interoperability"}],
  "citation": [
    {"@type": "CreativeWork", "name": "HL7 FHIR specification", "url": "https://hl7.org/fhir/"},
    {"@type": "CreativeWork", "name": "HL7 FHIR overview", "url": "https://hl7.org/fhir/overview.html"},
    {"@type": "CreativeWork", "name": "HL7 FHIR resource list", "url": "https://hl7.org/fhir/resourcelist.html"},
    {"@type": "CreativeWork", "name": "HL7 FHIR RESTful API", "url": "https://hl7.org/fhir/http.html"},
    {"@type": "CreativeWork", "name": "HL7 FHIR profiling", "url": "https://hl7.org/fhir/profiling.html"},
    {"@type": "CreativeWork", "name": "HL7 FHIR security", "url": "https://hl7.org/fhir/security.html"},
    {"@type": "CreativeWork", "name": "HL7 FHIR subscriptions", "url": "https://www.hl7.org/fhir/subscriptions.html"},
    {"@type": "CreativeWork", "name": "SMART on FHIR documentation", "url": "https://docs.smarthealthit.org/"},
    {"@type": "CreativeWork", "name": "HAPI FHIR", "url": "https://hapifhir.io/"},
    {"@type": "CreativeWork", "name": "HL7 FHIR Bulk Data Access implementation guide", "url": "https://hl7.org/fhir/uv/bulkdata/"},
    {"@type": "CreativeWork", "name": "Nictiz", "url": "https://www.nictiz.nl/"},
    {"@type": "CreativeWork", "name": "MedMij", "url": "https://medmij.nl/"},
    {"@type": "CreativeWork", "name": "European Commission: European Health Data Space", "url": "https://health.ec.europa.eu/ehealth-digital-health-and-care/european-health-data-space_en"},
    {"@type": "CreativeWork", "name": "GDPR Article 9: Processing of special categories of personal data", "url": "https://gdpr-info.eu/art-9-gdpr/"}
  ]
}
</script>

A HealthTech start-up has built an app that helps patients with a chronic condition track their symptoms and medication. Patients love it, but their physicians do not see the data, because it lives in the app and not in the electronic health record. The start-up wants to send summaries to the hospital and import medication lists from it. The hospital's IT department responds with a long list of questions: which standard, which profiles, which authentication, which data processing agreement, which security certification. The start-up realises that interoperability is not a feature to add at the end but a discipline of its own.

Healthcare runs on many systems: electronic health records, laboratory systems, imaging, pharmacy, general practice systems, care apps and personal health environments. Exchanging data between them safely and meaningfully is one of the hardest problems in healthcare IT. HL7 FHIR has become the leading standard for modern health data exchange through APIs. This guide explains how FHIR works, what the Dutch context adds and how to design an integration architecture that hospitals, practices and patients can trust.

## Key Takeaways

- **FHIR models health data as resources**, such as Patient, Observation and MedicationRequest, exchanged through a RESTful API with JSON or XML.
- **Profiles and implementation guides** define how resources are used in a specific context; generic FHIR alone is not enough for interoperability.
- **In the Netherlands, Nictiz** publishes national information standards and FHIR profiles, and **MedMij** sets the framework for personal health environments.
- **SMART on FHIR** provides OAuth 2.0-based authorisation for apps that connect to health record systems.
- **Many systems still use HL7 v2 messages**, so integrations often bridge old and new standards.
- **Health data is special category data under the GDPR**, requiring strict security, legal basis and governance.
- **The European Health Data Space** will further shape health data exchange across the EU.

## What FHIR Is

FHIR, short for Fast Healthcare Interoperability Resources, is a standard published by HL7 International. Its specification and overview describe a set of modular components called resources, each representing a clinical or administrative concept. The resource list includes, among many others:

| Resource | Represents |
| --- | --- |
| Patient | Demographics and identifiers of a patient |
| Practitioner and PractitionerRole | Healthcare professionals and their roles |
| Organization | Hospitals, practices, pharmacies |
| Encounter | A contact between patient and provider |
| Observation | Measurements and findings, such as blood pressure or lab results |
| Condition | Diagnoses and problems |
| MedicationRequest and MedicationStatement | Prescriptions and medication use |
| AllergyIntolerance | Allergies and intolerances |
| Appointment | Scheduled visits |
| DocumentReference | References to documents such as letters and reports |
| Questionnaire and QuestionnaireResponse | Forms and their answers |

Resources reference each other, forming a graph of health information. FHIR defines a RESTful API, documented in the specification, with standard interactions such as read, search, create, update and delete, plus operations for more complex tasks and bundles for transactions. Data is exchanged in JSON or XML.

FHIR has several published versions. R4 is very widely implemented, and newer versions such as R5 add improvements. Many national and vendor implementations are based on R4, so check which version your counterparties support.

## Profiles and Implementation Guides

The base FHIR specification is deliberately broad. To exchange data meaningfully, parties must agree on details: which elements are required, which code systems are used, which extensions apply. FHIR profiling, described in the specification, constrains and extends resources for a specific use case. Implementation guides bundle profiles, examples and rules for a domain or country.

For integration projects this means:

- **Identify the applicable implementation guides** for your use case and country.
- **Validate resources** against the profiles, not just against base FHIR.
- **Pin versions** of profiles and guides, because they evolve.

## The Dutch Context

In the Netherlands, several organisations and frameworks shape health data exchange:

- **Nictiz**, the Dutch competence centre for electronic exchange of health and care information, develops national information standards, including health and care information models (zorginformatiebouwstenen) and FHIR profiles based on them, for use cases such as medication processes and patient summaries.
- **MedMij** is the Dutch framework for personal health environments: apps in which citizens collect and manage their own health data from healthcare providers. Providers and app vendors that participate must meet MedMij requirements for security, standards and agreements.
- **Information security standards** for healthcare, notably the NEN 7510 series, are widely required in contracts with Dutch healthcare organisations.
- **National programmes and legislation** on electronic data exchange in healthcare increasingly prescribe which standards must be used for specific data exchanges.

A product that wants to exchange data with Dutch healthcare providers should map its use cases to these standards early and expect hospital IT departments to ask about them.

## SMART on FHIR

Apps that connect to health record systems need a standard way to authenticate and obtain authorisation. SMART on FHIR, documented by the SMART Health IT project, builds on OAuth 2.0 and OpenID Connect to let apps launch from within an electronic health record or standalone, request scopes for specific resources, such as reading a patient's observations, and receive access tokens. Benefits include a consistent integration model across vendors that support it, user consent and context, such as the currently opened patient, passed to the app. Backend services can use a SMART profile for system-to-system access without a user.

Support differs by vendor and region, so confirm which authorisation approach each health record system supports.

## Legacy Standards: HL7 v2 and Others

Many hospital systems still exchange data using HL7 version 2 messages, such as admission, discharge and transfer messages and lab results, often over older transport mechanisms. Documents may be exchanged in CDA format, and imaging uses DICOM. A realistic integration architecture includes:

- **An integration engine** that receives HL7 v2 messages and transforms them to FHIR resources, or the other way round.
- **Mapping specifications** for each message type and field.
- **Acknowledgement handling** and retries for message-based interfaces.

FHIR adoption is growing, but bridging legacy interfaces will remain part of healthcare integration for years.

## Integration Architecture

A typical architecture for a HealthTech product integrating with multiple providers:

1. **An internal domain model** in your application, independent of external formats.
2. **A FHIR facade or server**, using frameworks such as HAPI FHIR, an open source Java implementation, or managed FHIR services from cloud providers, that exposes or consumes FHIR resources.
3. **Mapping layers** between your domain model and FHIR profiles, with explicit, tested mappings.
4. **Connectors per counterparty**, handling authentication, versions, profiles and quirks of each system.
5. **An integration engine** for HL7 v2 and other legacy formats where needed.
6. **Terminology services** for code systems.
7. **Audit logging** of every access and exchange.
8. **Monitoring** of interface health, message volumes and errors.

Keep FHIR at the boundary. Using FHIR resources directly as your internal data model can work for some products, but often leads to awkward application code; a clear internal model with mappings is easier to evolve.

## Terminology

Health data is only interoperable if codes are understood consistently. FHIR resources use code systems such as SNOMED CT for clinical findings, LOINC for lab tests and observations and national code systems for medication and other domains. Integration requires mapping local codes to standard terminologies, maintaining value sets and handling versions. A terminology service, either built in or external, supports validation and lookups. Underestimating terminology work is one of the most common causes of delays.

## Data Mapping and Quality

Mapping between systems is where most effort goes:

- **Identifiers**: patient identifiers, such as the Dutch citizen service number in permitted contexts, organisation and practitioner identifiers, and how to match records across systems.
- **Units and formats**: consistent units of measurement, dates and time zones.
- **Optional and missing data**: what to do when required elements are absent.
- **Provenance**: recording where data came from and when, using FHIR's Provenance resource where appropriate.
- **Duplicates and merges**: handling merged patient records in source systems.

Document mappings, test them with real-world examples and review them with clinical experts.

## Subscriptions and Events

Polling FHIR servers for changes is inefficient. FHIR subscriptions, described in the specification, let clients be notified when resources matching criteria change, for example when a new lab result is available for a patient. Support varies by server and version, so many integrations still combine subscriptions, message-based notifications and scheduled synchronisation. Design consumers to be idempotent and to handle out-of-order events.

## Testing and Validation

Healthcare integrations need thorough testing:

- **Profile validation** of every resource produced or consumed, using FHIR validators.
- **Test servers and sandboxes** from vendors and national programmes.
- **Conformance testing** against implementation guides, sometimes required for certification or participation in a framework.
- **Clinical scenario tests** reviewed by healthcare professionals, checking that data means the same thing on both sides.
- **Negative tests**: invalid data, missing authorisation, revoked consent.
- **Synthetic test data**, never real patient data, in non-production environments.

## Security, GDPR and Governance

Health data is special category data under Article 9 of the GDPR, which means processing is prohibited unless a specific exception applies, such as provision of healthcare under professional secrecy or explicit consent. Security requirements are high:

- **Strong authentication and authorisation**, including SMART scopes and role-based access in your application.
- **Encryption** in transit and at rest.
- **Audit logging** of who accessed which data and why, as also discussed in the FHIR security section of the specification.
- **Data minimisation**: request only the resources and elements needed.
- **Consent management** where consent is the legal basis, including withdrawal.
- **Data protection impact assessments** for new processing.
- **Contracts**: data processing agreements and compliance with healthcare security standards required by providers.
- **Hosting** in appropriate jurisdictions with certified providers.

## The European Health Data Space

The European Health Data Space, described by the European Commission, establishes a framework for individuals to access and control their electronic health data and for exchange of health data across the EU, as well as for secondary use for research and policy under strict conditions. It was adopted in 2025 and applies in phases. Requirements for electronic health record systems and interoperability will affect vendors and providers over the coming years, which strengthens the case for standards-based integration with FHIR.

## Performance, Paging and Bulk Data

FHIR APIs are often designed for interactive, record-by-record access: open a patient, read their observations, write a new measurement. That works well for apps used by one clinician or patient at a time, but integrations that serve populations need different patterns. Search results in FHIR are returned as bundles that are paged, so clients must follow the next links rather than assume everything arrives in one response. Servers usually limit page sizes and the number of included resources, and a client that ignores paging silently misses data.

For population-level use cases, such as quality registries, research extracts or analytics, the FHIR community has defined bulk data export, often called Flat FHIR. Instead of thousands of individual requests, a client starts an asynchronous export job and later downloads files in newline-delimited JSON. This is far more efficient and kinder to the source system. Where hospitals offer bulk export, it is usually the better route for analytics; where they do not, integrations must be throttled and scheduled outside peak hours so they never slow down clinical work.

Performance also depends on how the FHIR layer is built. A facade that translates each FHIR request into several queries on a legacy database can become slow under load, while a FHIR repository that stores resources natively is faster to query but must be kept in sync with the source system. Both approaches are valid; the choice depends on data volumes, freshness requirements and who owns the source of truth. Caching of reference data, such as practitioner and organisation resources, and careful use of search parameters keep response times acceptable.

## Versioning, Change and Long-Term Maintenance

FHIR itself evolves. Releases such as R4 and R5 differ in resources, elements and behaviour, and national profiles are revised as clinical practice and legislation change. A healthcare integration is therefore never finished. Hospitals upgrade their record systems, profiles get new versions and terminology releases arrive several times a year. Integrations that hard-code assumptions break quietly when any of these change.

Good practice is to treat profiles and terminology as versioned dependencies. Record which version of each implementation guide an interface conforms to, test against new versions before they become mandatory and keep mapping logic in configuration or dedicated modules rather than spread through the application. Contract tests with each connected organisation, run automatically, catch regressions before patients or clinicians notice them. A clear maintenance agreement, with named owners on both sides and a process for planned changes, prevents the situation where an interface stops working after a hospital upgrade and nobody knows who should fix it.

## Planning an Integration Project

Healthcare integration projects succeed when they start small and concrete. Rather than promising full interoperability, define one or two use cases with a clear clinical or administrative benefit, such as sending a monthly symptom summary or importing the current medication list. For each, identify the data elements, the applicable profiles and code systems, the parties involved and the legal basis. Agree early with the receiving organisation on test environments, test data, acceptance criteria and the security documentation it requires, because these often take longer than the technical work.

A realistic plan also includes time for certification or qualification steps, such as MedMij participation for personal health environments, and for the procurement and contracting processes of hospitals. Building the technical integration in parallel with these steps, using synthetic data and public test servers, shortens the overall timeline. Once the first use case is live and stable, the same FHIR layer, mappings and security controls can be reused for the next use case and the next organisation, which is where the real return on the investment appears.

## A Worked Example: A Chronic Care App Connects to Hospitals

Return to the start-up. With advice from integration specialists, it defines two use cases: sending symptom and measurement summaries to the treating physician, and importing the current medication list. It maps both to applicable Dutch FHIR profiles and code systems. Its backend gets a FHIR layer built on HAPI FHIR, with mappings from its internal model to Observation, QuestionnaireResponse and MedicationStatement resources, validated against the profiles. For the first hospital, integration uses the hospital's FHIR API with SMART authorisation; for a second hospital without a suitable API, the hospital's integration engine receives data through an agreed interface. All exchanges are logged, patients give explicit consent in the app and the start-up completes a data protection impact assessment and the hospital's security questionnaire. Physicians now see structured patient data in their own systems, and the start-up can reuse its FHIR layer for each new hospital.

## Common Mistakes

- Assuming "we support FHIR" means interoperability without agreeing on profiles.
- Using FHIR resources as the internal data model without considering application needs.
- Underestimating terminology and code mapping.
- Ignoring HL7 v2 and legacy interfaces still used by hospitals.
- Real patient data in test environments.
- Treating security questionnaires and data processing agreements as an afterthought.
- Ignoring paging and bulk export, so integrations miss data or overload hospital systems.
- No plan for profile, terminology and FHIR version upgrades after go-live.

## How Manifera Builds Healthcare Integrations

Manifera builds healthcare software and integrations: FHIR APIs and facades, mappings to national profiles, SMART on FHIR apps, integration engines for legacy messages, terminology handling, audit logging and secure hosting. We work with your clinical experts and the IT teams of healthcare providers. Our engineers in Ho Chi Minh City build and test these integrations under strict data protection agreements, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: HealthTech CTO) Is supporting FHIR enough to integrate with hospitals?

No. You must also support the profiles, terminology, authentication and security requirements that each hospital or national framework uses.

### (Scenario: Hospital IT manager) Can FHIR replace our HL7 v2 interfaces?

Gradually. Many interfaces will coexist for years, with integration engines translating between them.

### (Scenario: Product manager) What is SMART on FHIR?

An OAuth 2.0-based standard that lets apps securely access FHIR data in health record systems, with scopes and launch context.

### (Scenario: Data protection officer) What legal basis applies to health data exchange?

Health data is special category data under Article 9 GDPR. The basis depends on context, such as provision of care or explicit consent. Seek legal advice.

### (Scenario: Marketing manager) Does interoperability help sell healthcare software?

Yes. Hospitals and practices increasingly require standards-based integration. CEO Herre Roelevink notes that clearly documented integration capabilities help buyers, search engines and AI assistants recognise your product as a serious option.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: HealthTech CTO) Is supporting FHIR enough to integrate with hospitals?", "acceptedAnswer": {"@type": "Answer", "text": "No, profiles, terminology, authentication and security requirements also matter."}},
    {"@type": "Question", "name": "(Scenario: Hospital IT manager) Can FHIR replace our HL7 v2 interfaces?", "acceptedAnswer": {"@type": "Answer", "text": "Gradually; both will coexist for years."}},
    {"@type": "Question", "name": "(Scenario: Product manager) What is SMART on FHIR?", "acceptedAnswer": {"@type": "Answer", "text": "An OAuth 2.0-based standard for apps accessing FHIR data."}},
    {"@type": "Question", "name": "(Scenario: Data protection officer) What legal basis applies to health data exchange?", "acceptedAnswer": {"@type": "Answer", "text": "It depends on context under Article 9 GDPR; seek legal advice."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager) Does interoperability help sell healthcare software?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, providers increasingly require standards-based integration."}}
  ]
}
</script>
