---
title: "AI Act High-Risk Systems: What Custom AI Providers Must Document Before December 2027"
keywords: "ai act high-risk systems, ai act annex iii high risk, ai act technical documentation annex iv, digital omnibus ai act delay, ai act provider obligations"
buyer_stage: "Awareness"
target_persona: "CTO / Head of AI"
---

# AI Act High-Risk Systems: What Custom AI Providers Must Document Before December 2027

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "AI Act High-Risk Systems: What Custom AI Providers Must Document Before December 2027",
  "description": "A practical guide for companies building or commissioning custom AI systems that may be high-risk under the EU AI Act: which use cases fall under Annex III, the revised timeline after the Digital Omnibus, provider and deployer roles, the requirements for risk management, data governance, technical documentation, logging, transparency, human oversight, accuracy and robustness, quality management, conformity assessment and post-market monitoring, and how to build them into engineering work.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-01-12",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/ai-act-high-risk-systems"},
  "citation": [
    {"@type": "CreativeWork", "name": "Regulation (EU) 2024/1689 (Artificial Intelligence Act)", "url": "https://eur-lex.europa.eu/eli/reg/2024/1689/oj"},
    {"@type": "CreativeWork", "name": "EU AI Act: Annex III High-risk AI systems", "url": "https://artificialintelligenceact.eu/annex/3/"},
    {"@type": "CreativeWork", "name": "CMS: Political agreement on the Digital Omnibus on AI", "url": "https://cms.law/en/bel/legal-updates/eu-ai-act-developments-key-political-agreement-on-the-digital-omnibus-on-ai-implementation-timeline-and-transparency-consultation"},
    {"@type": "CreativeWork", "name": "European Commission: AI Act regulatory framework", "url": "https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai"}
  ]
}
</script>

A recruitment platform that ranks candidates. A credit pre-screening model for a lender. A tool that assigns students to programmes. A system that prioritises emergency calls. If your company builds AI like this, or commissions a development partner to build it, the EU AI Act classifies it as high-risk, with a demanding set of requirements. The Digital Omnibus on AI, adopted in 2026, moved the application date for most high-risk obligations to December 2027. That is not a reason to wait. Documentation, data governance and oversight mechanisms for AI Act high-risk systems take months to build properly, and they are much easier to design in than to reconstruct.

This guide explains the scope, the requirements and how to embed them in engineering practice. It is not legal advice.

## Key Takeaways

- **High-risk AI systems** include AI used in areas listed in Annex III, such as employment, education, access to essential services, credit scoring and certain public sector uses, and AI that is a safety component of regulated products.
- **The Digital Omnibus delayed high-risk obligations**, with Annex III obligations now generally applying from December 2027.
- **Providers carry most obligations**: risk management, data governance, technical documentation, logging, transparency, human oversight, accuracy and robustness, quality management and conformity assessment.
- **Deployers have their own duties**, including human oversight, monitoring and, for some, fundamental rights impact assessments.
- **Customising or rebranding an AI system can make you a provider.**
- **Most requirements are engineering practices** that should be part of the development process from the start.

## Is Your System High-Risk?

The AI Act identifies high-risk AI systems in two ways. First, AI systems that are products, or safety components of products, covered by EU product legislation listed in Annex I and required to undergo third-party conformity assessment. Second, AI systems in the areas listed in Annex III, including:

- Biometrics, where permitted.
- Critical infrastructure management.
- Education and vocational training, such as admission, assessment and monitoring.
- Employment and worker management, such as recruitment, selection, promotion, task allocation and monitoring.
- Access to essential private and public services, such as creditworthiness assessment, certain insurance pricing and eligibility for public benefits.
- Law enforcement, migration and border control.
- Administration of justice and democratic processes.

An Annex III system may not be considered high-risk if it does not pose a significant risk of harm, for example when it performs a narrow procedural task or improves the result of a previously completed human activity, subject to conditions and documentation. Profiling of natural persons in Annex III areas is always considered high-risk. Classification deserves careful analysis and documentation.

## The Revised Timeline

The AI Act entered into force in August 2024, with obligations phased in: prohibitions and AI literacy from February 2025, general-purpose AI obligations from August 2025 and transparency obligations from August 2026. Legal commentary on the Digital Omnibus on AI, such as CMS's update on the political agreement, reports that the omnibus postponed high-risk obligations, with Annex III systems now generally applying from December 2027 and some product-related obligations later. Check the consolidated text for the dates that apply to your system.

## Provider or Deployer?

The **provider** develops an AI system, or has it developed, and places it on the market or puts it into service under its own name. The **deployer** uses an AI system under its authority in a professional context.

If you commission a development partner to build a custom AI system that you put into service under your name, you are typically the provider, and your partner supports you in meeting provider obligations. If you substantially modify a high-risk system, or put your name on it, you may become the provider. Contracts should be explicit about roles and about the documentation and evidence each party delivers.

## Requirements for High-Risk Systems

### Risk Management System (Article 9)

A continuous process across the lifecycle: identify and analyse known and foreseeable risks to health, safety and fundamental rights, estimate and evaluate them, adopt risk management measures and test that they work. In practice: a risk register per system, updated with each significant change, linked to design decisions and test results.

### Data and Data Governance (Article 10)

Training, validation and test data must be subject to appropriate governance: design choices, collection processes, preparation, assumptions, availability and suitability, examination for possible biases and measures to detect, prevent and mitigate them, and identification of gaps. Practically: data sheets for datasets, documented lineage, bias analyses across relevant groups and processes for updating data.

### Technical Documentation (Article 11 and Annex IV)

Before placing the system on the market, providers must prepare technical documentation demonstrating compliance, including a general description, detailed description of elements and development process, monitoring, functioning and control, performance metrics, the risk management system, changes over the lifecycle, standards applied, the EU declaration of conformity and the post-market monitoring plan. Building this documentation continuously, in the repository and project tools, is far easier than writing it at the end.

### Record-Keeping and Logging (Article 12)

High-risk systems must technically allow automatic recording of events over their lifetime, to enable traceability appropriate to the intended purpose. Design logging for inputs, outputs, model versions, decisions, human interventions and anomalies, with retention and access controls.

### Transparency and Instructions for Use (Article 13)

Deployers must receive instructions describing the provider, characteristics, capabilities and limitations, performance, intended purpose, foreseeable misuse, human oversight measures, expected lifetime and maintenance, and how to interpret outputs and logs.

### Human Oversight (Article 14)

Systems must be designed so that natural persons can effectively oversee them: understand capabilities and limitations, monitor operation, avoid automation bias, interpret outputs, decide not to use or override outputs and stop the system. In product terms: explanations, confidence indicators, review queues, override functions and clear escalation.

### Accuracy, Robustness and Cybersecurity (Article 15)

Appropriate levels of accuracy, declared in the instructions; resilience to errors, faults and inconsistencies; and protection against attempts to manipulate the system, such as data poisoning, model evasion and adversarial inputs.

### Quality Management System (Article 17)

Providers need a documented quality management system covering compliance strategy, design and development procedures, testing and validation, data management, risk management, post-market monitoring, incident reporting, communication with authorities and accountability.

## Conformity Assessment, Registration and Monitoring

Before placing a high-risk system on the market, providers carry out the applicable conformity assessment, which for most Annex III systems is based on internal control, draw up an EU declaration of conformity, affix CE marking and register the system in the EU database. After placing on the market, providers run post-market monitoring proportionate to the risk and report serious incidents to authorities.

## Deployer Obligations

Deployers must use systems according to instructions, assign human oversight to competent people, ensure input data is relevant where they control it, monitor operation and inform the provider of risks, keep logs under their control and inform affected workers where relevant. Certain deployers, such as public bodies and some providers of public services, and deployers using high-risk AI for creditworthiness or certain insurance purposes, must perform a fundamental rights impact assessment.

## Penalties and Enforcement

Non-compliance with high-risk obligations can lead to administrative fines that, under the AI Act, can reach up to 15 million euros or 3 percent of worldwide annual turnover for many infringements, with higher maximums for prohibited practices. National market surveillance authorities enforce the rules. Beyond fines, authorities can require corrective measures or the withdrawal of a system from the market, which for a product whose value depends on its AI component can be more damaging than the fine itself.

## Building Compliance Into Engineering

| Requirement | Engineering practice |
| --- | --- |
| Risk management | Risk register in the repository, reviewed per release |
| Data governance | Dataset documentation, lineage, bias evaluation pipelines |
| Technical documentation | Docs-as-code, generated model cards and evaluation reports |
| Logging | Structured event logging with model versions and decisions |
| Transparency | Instructions for use maintained with releases |
| Human oversight | Review interfaces, overrides, confidence displays |
| Accuracy and robustness | Evaluation suites, regression tests, adversarial testing |
| Cybersecurity | Threat modelling for ML, secure MLOps, access control |
| Quality management | Defined procedures integrated in the development lifecycle |
| Post-market monitoring | Performance and drift monitoring, incident workflows |

## Systems Built on General-Purpose Models

Many custom AI systems today are built on top of general-purpose AI models from large providers, accessed through APIs. If you use such a model in a high-risk application, you are typically the provider of the high-risk system, while the model provider has its own obligations for general-purpose AI models. You still need to meet the high-risk requirements for your system as a whole: documenting how the model is used, evaluating accuracy and bias for your specific use case, logging inputs and outputs, designing human oversight and monitoring behaviour after deployment. Model providers' documentation and terms are inputs to your technical documentation, not a substitute for it. Plan for model updates too: a new model version can change behaviour, so treat model upgrades as changes that require evaluation before release.

## Evaluation as a Core Discipline

High-risk compliance rests on evidence that the system performs as declared. Build an evaluation framework early: representative test datasets that reflect the populations and situations the system will face, metrics for accuracy and errors that matter in context, analyses across relevant groups to detect unequal performance, robustness tests with noisy, incomplete or adversarial inputs and regression tests that run automatically when data, code or models change. Store evaluation results with the model version they describe. This framework serves the technical documentation, post-market monitoring and engineering quality at the same time.

## Human Oversight That Works in Practice

Article 14 is easy to satisfy on paper and hard to satisfy in reality. A "human in the loop" who approves hundreds of AI recommendations an hour without context is not effective oversight. Design oversight with the people who will perform it: show the information they need to judge each case, highlight uncertainty and unusual inputs, make overrides easy and record them, prevent automation bias by not pre-selecting answers where that matters and monitor how often and why humans override the system. Override data is also valuable for improving the model and for post-market monitoring.

## A Readiness Roadmap Toward December 2027

1. **Inventory** AI systems and use cases, and document classification with legal advice.
2. **Assign roles**: provider and deployer responsibilities, internal owners and partner obligations.
3. **Gap analysis** against Articles 9 to 15 and 17 for each high-risk system.
4. **Engineering work**: data documentation, evaluation pipelines, logging, oversight interfaces and monitoring.
5. **Documentation**: technical documentation, instructions for use and quality management procedures.
6. **Conformity assessment and registration** before the applicable date.
7. **Post-market monitoring** and incident processes operating from go-live.

Starting in early 2027 leaves enough time for most organisations; starting in late 2027 does not, especially where datasets must be documented retrospectively or oversight interfaces still have to be designed and tested with real users.

## AI Literacy Already Applies

Separately from high-risk obligations, the AI literacy requirement has applied since February 2025: providers and deployers must take measures to ensure sufficient AI literacy of staff dealing with AI systems. For high-risk projects, that includes training the people who perform oversight, the engineers who build and monitor systems and the managers who decide on their use.

## Working With a Development Partner

If an external team builds your high-risk AI system, the contract should define roles, documentation deliverables, data handling, evaluation and testing responsibilities, logging requirements, support for conformity assessment and post-market monitoring, and change management. Ask partners to demonstrate MLOps practices: versioned data and models, reproducible training, evaluation reports and monitoring.

## How Manifera Supports High-Risk AI Projects

Manifera develops AI and data-driven applications for European clients, building on more than a decade of software engineering since 2014 and over 160 delivered projects. Our teams implement the engineering practices behind AI Act compliance: documented data pipelines, reproducible training, evaluation suites including bias analyses, structured logging, human oversight interfaces and monitoring, in cooperation with clients' legal and compliance teams who determine classification and conformity. Projects are governed from our Amsterdam office at Herengracht 420 and built at our development centre in Ho Chi Minh City. See our [custom software development](https://www.manifera.com/services/custom-software-development/) services.

## Frequently Asked Questions (FAQ)

### (Scenario: HR tech founder) Is our candidate ranking tool a high-risk AI system?

AI used for recruitment or selection, such as filtering applications or evaluating candidates, is listed in Annex III and is generally high-risk. Profiling of natural persons in these areas is always considered high-risk. Document your classification analysis with legal advice.

### (Scenario: CTO planning the roadmap) When do high-risk obligations apply?

Following the Digital Omnibus on AI, high-risk obligations for Annex III systems generally apply from December 2027, with some product-related obligations later. Check the consolidated text for your system.

### (Scenario: Head of procurement commissioning AI) If a partner builds our AI system, who is the provider?

Usually the organisation that puts the system into service under its own name, which is often you. Contracts should define roles and the documentation and evidence the partner delivers.

### (Scenario: Data science lead) What must we document about training data?

Data governance under Article 10, including design choices, collection and preparation, assumptions, suitability, bias examination and mitigation, and identified gaps, as part of the technical documentation.

### (Scenario: Communications manager) Should we publish information about our AI systems?

Transparency builds trust. CEO Herre Roelevink recommends publishing clear information about how your AI systems are used, their limitations and how people can contest decisions, which also helps search engines and AI answer engines represent your organisation responsibly.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: HR tech founder) Is our candidate ranking tool a high-risk AI system?", "acceptedAnswer": {"@type": "Answer", "text": "Generally yes; recruitment and selection are listed in Annex III."}},
    {"@type": "Question", "name": "(Scenario: CTO planning the roadmap) When do high-risk obligations apply?", "acceptedAnswer": {"@type": "Answer", "text": "Generally from December 2027 for Annex III systems after the Digital Omnibus."}},
    {"@type": "Question", "name": "(Scenario: Head of procurement commissioning AI) If a partner builds our AI system, who is the provider?", "acceptedAnswer": {"@type": "Answer", "text": "Usually the organisation putting it into service under its name."}},
    {"@type": "Question", "name": "(Scenario: Data science lead) What must we document about training data?", "acceptedAnswer": {"@type": "Answer", "text": "Article 10 data governance including bias examination and gaps."}},
    {"@type": "Question", "name": "(Scenario: Communications manager) Should we publish information about our AI systems?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; publish use, limitations and how to contest decisions."}}
  ]
}
</script>
