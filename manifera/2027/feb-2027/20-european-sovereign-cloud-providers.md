---
title: "European Sovereign Cloud Providers: OVHcloud, Scaleway, STACKIT and Hyperscaler Sovereignty Options Compared"
keywords: "european sovereign cloud providers, sovereign cloud netherlands, eu cloud alternatives to aws, gdpr compliant cloud provider, cloud sovereignty strategy"
buyer_stage: "Consideration"
target_persona: "CIO / Head of IT Infrastructure"
---

# European Sovereign Cloud Providers: OVHcloud, Scaleway, STACKIT and Hyperscaler Sovereignty Options Compared

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "European Sovereign Cloud Providers: OVHcloud, Scaleway, STACKIT and Hyperscaler Sovereignty Options Compared",
  "description": "A balanced guide to European sovereign cloud options: what sovereignty means (data, operational and technical), why demand is growing, European providers such as OVHcloud, Scaleway and STACKIT, hyperscaler sovereignty offerings, certification schemes and initiatives, evaluation criteria, workload placement, portability with Kubernetes and Terraform, multi-cloud trade-offs and a migration approach.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-10",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/european-sovereign-cloud-providers"},
  "about": [{"@type": "Thing", "name": "Sovereign cloud"}, {"@type": "Thing", "name": "Cloud computing in Europe"}],
  "citation": [
    {"@type": "CreativeWork", "name": "OVHcloud", "url": "https://www.ovhcloud.com/en/"},
    {"@type": "CreativeWork", "name": "Scaleway", "url": "https://www.scaleway.com/en/"},
    {"@type": "CreativeWork", "name": "STACKIT", "url": "https://www.stackit.de/en/"},
    {"@type": "CreativeWork", "name": "Gaia-X", "url": "https://www.gaia-x.eu/"},
    {"@type": "CreativeWork", "name": "ANSSI: SecNumCloud", "url": "https://www.cyber.gouv.fr/secnumcloud"},
    {"@type": "CreativeWork", "name": "CISPE", "url": "https://www.cispe.cloud/"},
    {"@type": "CreativeWork", "name": "AWS: EU data protection", "url": "https://aws.amazon.com/compliance/eu-data-protection/"}
  ]
}
</script>

"Where is our data, and who can be forced to hand it over?" A few years ago this question came mostly from public sector clients and privacy officers. Today it appears in board meetings, procurement questionnaires and customer contracts across Europe. Geopolitical tension, discussions about foreign access to data, dependence on a handful of non-European providers and new regulations have pushed digital sovereignty from a niche concern to a strategic topic.

For European companies, the options have multiplied. European cloud providers such as OVHcloud, Scaleway and STACKIT have grown their service portfolios. The large hyperscalers offer EU data boundaries, sovereign cloud variants and partnerships with European operators. And industry initiatives aim to define what "sovereign" should actually mean. This guide helps CIOs and infrastructure leads navigate the choice with a clear head: what sovereignty really involves, how providers compare and how to place workloads without sacrificing engineering quality.

## Key Takeaways

- **Sovereignty has several layers**: data location, legal jurisdiction, operational control and technological independence. Be clear which ones you need.
- **Not every workload needs maximum sovereignty.** Classify workloads by data sensitivity and regulatory requirements.
- **European providers have matured**, with managed Kubernetes, databases, object storage and AI infrastructure, though service breadth still differs from hyperscalers.
- **Hyperscaler sovereignty offerings** address data location and operational controls, but not all jurisdictional concerns.
- **Portability is your insurance**: Kubernetes, Terraform and open data formats keep options open.
- **Avoid sovereignty theatre.** Moving to an EU provider does not help if identity, monitoring or backups still run elsewhere.

## What Sovereignty Actually Means

The word sovereignty is used loosely. It helps to separate four dimensions:

| Dimension | Question | Examples of measures |
| --- | --- | --- |
| Data residency | Where is data stored and processed? | EU regions, data boundary commitments |
| Legal jurisdiction | Which laws can compel access to data? | Provider headquartered and controlled in the EU, contractual protections |
| Operational sovereignty | Who operates the infrastructure and can access it? | EU-based staff, access controls, customer-managed keys |
| Technological sovereignty | Can you move away and keep control of the technology? | Open standards, open source, portability |

Data residency is the easiest to achieve: nearly every major provider offers EU regions. Legal jurisdiction is the most debated, because providers headquartered outside the EU may be subject to foreign laws regardless of where data is stored. Operational and technological sovereignty depend on how services are run and built.

## Why Demand Is Growing

Several drivers push European organisations to consider sovereignty:

- **Regulation**: GDPR and its rules on international data transfers, NIS2 cybersecurity obligations, DORA for the financial sector and sector-specific rules for health and government.
- **Public sector requirements**: governments increasingly set sovereignty criteria in procurement.
- **Customer expectations**: B2B customers ask where their data is hosted and who can access it.
- **Concentration risk**: dependence on a few providers for critical infrastructure.
- **Policy initiatives**: the European Commission and member states support sovereign cloud development, and industry associations such as CISPE represent European cloud infrastructure providers.

## European Cloud Providers

### OVHcloud

OVHcloud, headquartered in France, is one of the largest European cloud providers. Its portfolio, described on its website, includes bare metal servers, public cloud with virtual machines, managed Kubernetes, object storage, managed databases and private cloud based on VMware alternatives and its own hosted private cloud. It operates data centres in several European countries and offers services aimed at sovereignty-sensitive workloads, including offerings qualified under the French SecNumCloud scheme.

### Scaleway

Scaleway, also French, focuses on developer-friendly cloud services: virtual instances, bare metal, managed Kubernetes, serverless functions and containers, object storage, managed databases and GPU infrastructure for AI workloads. Its data centres are located in Europe, and it positions itself strongly around European sovereignty and sustainability.

### STACKIT

STACKIT is the cloud platform of the German Schwarz Group, which also owns major retail brands. It offers infrastructure, managed Kubernetes, databases, object storage and other services, operated in German and Austrian data centres, with a strong focus on data sovereignty and compliance for German and European enterprises.

### Other European Options

Many other European providers serve regional or specialised markets, including providers in the Netherlands, Germany, Scandinavia and other countries, often focusing on managed hosting, private cloud or specific compliance needs. For some workloads, a strong regional provider with personal support is the best fit.

## Hyperscaler Sovereignty Offerings

The large hyperscalers have responded to sovereignty concerns with several measures:

- **EU regions** in multiple countries, including the Netherlands, Germany, France, Ireland and others.
- **Data boundary commitments**, under which customer data for certain services is stored and processed within the EU.
- **Sovereign cloud variants or partnerships**, with infrastructure operated by EU-based entities or partners and additional controls.
- **Customer-managed encryption keys**, including external key management, limiting provider access to data.
- **Contractual commitments** about government access requests.

AWS, for example, describes its EU data protection measures and announced a European Sovereign Cloud operated in the EU. Microsoft and Google offer comparable programmes. These options combine the breadth of hyperscaler services with stronger controls, but organisations with strict jurisdictional requirements should assess carefully whether they meet their specific criteria.

## Certifications and Initiatives

Several schemes and initiatives help evaluate providers:

- **SecNumCloud**, the French security qualification for cloud services by ANSSI, which includes requirements related to protection from non-EU law.
- **BSI C5**, the German cloud security criteria catalogue.
- **ISO/IEC 27001** and related standards for information security management.
- **EU cloud certification efforts** under the Cybersecurity Act.
- **Gaia-X**, a European initiative to define rules and labels for trustworthy, interoperable data and cloud services.

Certifications do not replace your own assessment, but they provide structured evidence and reduce the effort of supplier due diligence.

## Evaluation Criteria

When comparing providers, consider:

| Criterion | Questions |
| --- | --- |
| Service portfolio | Does the provider offer the managed services you need (Kubernetes, databases, queues, AI, identity)? |
| Maturity and reliability | What are SLAs, track record and incident transparency? |
| Sovereignty level | Which sovereignty dimensions does the provider address? |
| Compliance evidence | Which certifications and audit reports are available? |
| Data protection | Encryption, key management, access controls, logging |
| Pricing | Compute, storage, data transfer and support costs; predictability |
| Ecosystem | Terraform providers, Kubernetes compatibility, marketplace, partners |
| Support | Language, responsiveness, technical depth |
| Exit | Data export, open formats, portability |
| Sustainability | Energy sources, efficiency reporting |

Run a proof of concept with a real workload before committing. Documentation and sales presentations rarely reveal operational details such as API quality, quotas and support responsiveness.

## Workload Placement: Not Everything Needs the Same Level

A practical sovereignty strategy classifies workloads:

- **Highly sensitive**: health data, government data, critical infrastructure, confidential intellectual property. Candidates for European providers or qualified sovereign offerings.
- **Personal data with standard sensitivity**: customer and employee data in typical business applications. EU regions with strong contractual and technical controls are usually sufficient.
- **Public or low-sensitivity**: marketing websites, public content, development environments. Location matters less; cost and convenience dominate.
- **Specialised workloads**: AI training, analytics or services that require capabilities only certain providers offer.

This classification avoids paying a sovereignty premium for everything while protecting what matters most.

## Portability: Your Insurance Policy

Whatever provider you choose, design for portability:

- **Containers and Kubernetes**: managed Kubernetes is available from most providers, giving a common runtime.
- **Infrastructure as code**: Terraform providers exist for many cloud platforms, making environments reproducible.
- **Open data formats and databases**: PostgreSQL, open object storage APIs and standard message protocols ease migration.
- **Avoid deep lock-in** for core systems where portability matters, using proprietary services deliberately rather than by default.
- **Keep identity, monitoring and CI/CD** portable or under your control.

Portability has a cost: you may forgo some convenient proprietary services. Make that trade-off consciously per workload.

## Beware of Sovereignty Theatre

A common pitfall is moving the main application to a European provider while critical dependencies remain elsewhere:

- **Identity provider** hosted outside the EU.
- **Monitoring and logging** services that ship logs, including personal data, to other regions.
- **Backups** replicated to non-EU locations.
- **Email, analytics and support tools** processing personal data elsewhere.
- **Support staff** with access to systems from outside the EU.

Map all data flows and processors, including software-as-a-service tools, before claiming sovereignty.

## Encryption and Key Management as Sovereignty Tools

Technical controls can strengthen sovereignty regardless of provider. Encryption at rest and in transit is standard, but the decisive question is who controls the keys. With provider-managed keys, the provider can technically decrypt data. With customer-managed keys in the provider's key management service, you control key policies and rotation, and can revoke access, though keys still reside within the provider's infrastructure. With external key management or hardware security modules under your own control, data cannot be decrypted without your participation. Each step adds operational responsibility: losing control of your own keys can mean losing your data. For highly sensitive workloads, combining an EU provider or region with customer-controlled keys and strict access logging gives a strong, demonstrable position. Document the key management model clearly, because auditors and customers will ask.

## Contracts, Exit and Data Processing Terms

Sovereignty is also contractual. Review the provider's data processing agreement, list of sub-processors and their locations, commitments on handling government access requests, notification obligations, audit rights and the terms for terminating the contract. Exit provisions deserve special attention: how long does the provider keep your data after termination, in which formats can you export it, what does export cost and what support is available during migration? Regulations such as DORA require financial entities to have exit strategies for critical ICT providers, and the EU Data Act introduces rules intended to make switching between data processing services easier. Even outside regulated sectors, a documented exit plan is good practice.

## Sovereign Options for AI Workloads

AI adds a new dimension to sovereignty. Sending documents, customer conversations or source code to AI services hosted outside the EU raises the same questions as any other data transfer, and sometimes more, because inputs may contain highly sensitive information. European providers increasingly offer GPU infrastructure and hosted open-weight models, and hyperscalers offer AI services in EU regions with data processing commitments. For sensitive use cases, self-hosting open-weight models on European infrastructure keeps data under your control. Classify AI use cases with the same workload classification as other systems, and check where prompts, outputs, logs and any fine-tuning data are stored.

## Public Sector Considerations

Public sector organisations in the Netherlands and other member states often follow national cloud policies that require risk assessments before using public cloud services, especially for sensitive government data. Suppliers serving these organisations should expect detailed questions about hosting location, jurisdiction, certifications and exit options, and may need to offer deployment on specific providers. Building portability into your product, so it can run on more than one platform, can become a competitive advantage in these tenders.

## A Decision Example

Consider a Dutch healthtech company with a patient-facing app, an internal analytics platform and a marketing website. The patient data platform, containing health data, runs on a European provider with managed Kubernetes and PostgreSQL in Dutch and German data centres, customer-managed keys and EU-only support access. The analytics platform, using pseudonymised data, runs in an EU region of a hyperscaler to benefit from its managed data services, with strict controls on which data leaves the patient platform. The marketing website runs on a global content delivery network because it contains no personal data beyond consented analytics. Identity, logging and backups for the sensitive platform remain within the EU. This mixed approach matches protection to risk without forcing every workload onto the same platform.

## Multi-Cloud Trade-Offs

Some organisations combine providers: sensitive workloads on a European provider, other workloads on a hyperscaler. This can work well, but multi-cloud adds complexity:

- **Skills** for several platforms.
- **Networking** between clouds, with latency and data transfer costs.
- **Security and identity** across environments.
- **Operations and monitoring** in multiple consoles.

Keep the number of platforms small, standardise tooling and define clear criteria for which workloads go where.

## Migration Approach

Moving workloads to a sovereign provider follows the same principles as any cloud migration:

1. **Classify workloads** and define sovereignty requirements per class.
2. **Assess providers** against requirements, with a proof of concept.
3. **Build a landing zone** with networking, identity, security baseline, logging and infrastructure as code.
4. **Migrate in waves**, starting with less critical workloads.
5. **Validate** performance, security controls and costs.
6. **Update documentation**, data processing agreements and customer communications.

## Operating Model and Skills

Choosing a European provider can change how much your team operates itself. Hyperscalers offer hundreds of managed services; European providers offer a solid core but fewer specialised options. Where a managed service is missing, for example a particular message broker, search engine or analytics service, your team may need to run it on Kubernetes or virtual machines, with responsibility for patching, scaling, backups and monitoring. Plan for these skills explicitly. Platform engineering practices, such as a standard set of operated components, automated provisioning and shared observability, keep the operational burden manageable. Some organisations engage a partner to operate the platform layer, while internal teams focus on applications.

## Questions to Ask Every Provider

Before shortlisting, ask each provider the same questions in writing. Where exactly are data centres for the services you need, and where are backups stored? Which entities and staff can access customer environments, from which countries and under which approval processes? Which certifications and audit reports are available, and how recent are they? Which managed services are generally available, and which are in preview? What are the quotas and limits for compute, storage and networking? How are incidents communicated, and what were the most significant incidents in the past years? What does data egress cost, and how is support priced? Comparing written answers side by side makes differences visible that sales conversations tend to blur.

## Costs

European providers are often competitive on compute and storage prices, and some have simpler, more predictable pricing, especially for data transfer. Total cost depends on the managed services you need: where a provider lacks a managed service, you may operate it yourself, adding engineering cost. Compare total cost of ownership, including operations effort, rather than list prices alone.

## Common Mistakes

- Treating sovereignty as a single checkbox.
- Moving everything to the most sovereign option, regardless of need.
- Ignoring dependencies such as identity, logging and backups.
- Choosing a provider without a hands-on proof of concept.
- Building deep lock-in to proprietary services on a platform chosen for sovereignty.
- Forgetting to update data processing agreements and customer documentation.
- Underestimating the operational work of running services yourself where a provider lacks a managed option.
- Making the decision once and never revisiting it, although providers, regulations and your own requirements keep changing.

Sovereignty is ultimately about keeping meaningful choices. Organisations that understand their data, classify their workloads and build portable systems keep those choices open, whichever provider they use today.

## How Manifera Supports Sovereign Cloud Strategies

Manifera helps European companies define a cloud sovereignty strategy, classify workloads and migrate applications to EU regions of hyperscalers or to European providers, with portable architectures built on Kubernetes and Terraform. Our Amsterdam office at Herengracht 420 works with your IT, security and compliance stakeholders, while our engineers in Ho Chi Minh City build landing zones and migrate workloads, under clear access controls and data processing agreements. Since 2014 we have delivered more than 160 projects for over 120 clients. Learn more about our [migration to NL and Euro cloud services](https://www.manifera.com/services/migration-to-nl-euro-cloud-en/).

## Frequently Asked Questions (FAQ)

### (Scenario: CIO under board pressure) Is hosting in an EU region of a hyperscaler enough for sovereignty?

It addresses data residency and, with additional controls, part of operational sovereignty. Whether it meets jurisdictional requirements depends on your sector and risk assessment. For the most sensitive workloads, consider European providers or qualified sovereign offerings.

### (Scenario: Infrastructure lead comparing providers) Are European providers mature enough for production workloads?

For many workloads, yes: managed Kubernetes, databases, object storage and compute are widely available. Service breadth differs, so check that the specific managed services you need exist, and run a proof of concept.

### (Scenario: CTO concerned about lock-in) How do we keep the option to switch providers?

Use containers and Kubernetes, infrastructure as code, open databases and standard storage APIs, and keep identity, monitoring and CI/CD portable.

### (Scenario: Data protection officer) What do we need to check beyond hosting location?

All processors and data flows: identity, logging, backups, support access, email and analytics tools, plus data processing agreements and transfer mechanisms.

### (Scenario: Marketing director in a regulated sector) Should we communicate our hosting choices publicly?

Yes, clear information on hosting location, certifications and data protection builds trust. CEO Herre Roelevink notes that procurement teams and AI assistants increasingly look for exactly this information when comparing suppliers.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CIO under board pressure) Is hosting in an EU region of a hyperscaler enough for sovereignty?", "acceptedAnswer": {"@type": "Answer", "text": "It covers data residency and part of operational sovereignty; jurisdictional needs depend on your risk assessment."}},
    {"@type": "Question", "name": "(Scenario: Infrastructure lead comparing providers) Are European providers mature enough for production workloads?", "acceptedAnswer": {"@type": "Answer", "text": "For many workloads yes; verify needed managed services with a proof of concept."}},
    {"@type": "Question", "name": "(Scenario: CTO concerned about lock-in) How do we keep the option to switch providers?", "acceptedAnswer": {"@type": "Answer", "text": "Use Kubernetes, infrastructure as code, open databases and portable tooling."}},
    {"@type": "Question", "name": "(Scenario: Data protection officer) What do we need to check beyond hosting location?", "acceptedAnswer": {"@type": "Answer", "text": "All processors and data flows, plus agreements and transfer mechanisms."}},
    {"@type": "Question", "name": "(Scenario: Marketing director in a regulated sector) Should we communicate our hosting choices publicly?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, clear hosting and certification information builds trust."}}
  ]
}
</script>
