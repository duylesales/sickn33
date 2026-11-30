---
title: "AWS EU Migration Partner: Regions, Sovereignty Options and Landing Zones"
keywords: "aws eu migration partner, aws european sovereign cloud, aws frankfurt ireland region choice, aws landing zone control tower, gdpr compliant cloud hosting"
buyer_stage: "Consideration"
target_persona: "CTO / IT Manager"
---

# AWS EU Migration Partner: Regions, Sovereignty Options and Landing Zones

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "AWS EU Migration Partner: Regions, Sovereignty Options and Landing Zones",
  "description": "A guide for European companies choosing an AWS EU migration partner: selecting EU regions such as Frankfurt, Ireland, Paris or Stockholm, what the AWS European Sovereign Cloud launched in January 2026 offers, data residency controls, landing zones with AWS Control Tower, migration strategies, security and identity, resilience, cost optimisation and what to expect from a migration partner.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-01-08",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/aws-eu-migration-partner"},
  "citation": [
    {"@type": "CreativeWork", "name": "AWS News Blog: Opening the AWS European Sovereign Cloud", "url": "https://aws.amazon.com/blogs/aws/opening-the-aws-european-sovereign-cloud/"},
    {"@type": "CreativeWork", "name": "AWS Prescriptive Guidance: Migration strategies", "url": "https://docs.aws.amazon.com/prescriptive-guidance/latest/large-migration-guide/migration-strategies.html"},
    {"@type": "CreativeWork", "name": "AWS Control Tower documentation", "url": "https://docs.aws.amazon.com/controltower/"},
    {"@type": "CreativeWork", "name": "AWS Well-Architected", "url": "https://aws.amazon.com/architecture/well-architected/"}
  ]
}
</script>

"We want to be on AWS, but our customers want their data in Europe, and our board keeps asking about sovereignty." That combination of requirements is now standard for European software companies, SaaS providers and enterprises. AWS offers several EU regions, data residency controls and, since January 2026, a separate European Sovereign Cloud. Choosing well requires understanding what each option guarantees and what it does not. An AWS EU migration partner should help you make those choices before moving a single workload.

This guide explains the options and the foundations of a migration that satisfies customers, auditors and engineers.

## Key Takeaways

- **AWS operates several regions inside the EU**, including Frankfurt, Ireland, Paris, Stockholm, Milan and Spain; the Netherlands does not have its own full AWS region.
- **The AWS European Sovereign Cloud** became generally available on 15 January 2026, starting with a region in Brandenburg, Germany, operated independently from other AWS regions.
- **Data residency is achieved through configuration and controls**, not by default.
- **A landing zone with AWS Control Tower** provides governance before workloads arrive.
- **Choose migration strategies per workload**, from rehost to refactor.
- **Partner choice matters**: look for experience with EU compliance, not just AWS certifications.

## Choosing Among EU Regions

| Factor | What to consider |
| --- | --- |
| Latency | Frankfurt and Ireland are common choices for Benelux users; measure from your users' locations |
| Service availability | Not all services and instance types are available in every region |
| Pricing | Prices differ between regions |
| Resilience | Use multiple availability zones; consider a second EU region for disaster recovery |
| Customer requirements | Some contracts require specific countries, not just the EU |

For organisations in the Netherlands, Frankfurt and Ireland are the most frequently used primary regions. If customers require data in a specific country, check whether AWS offers a region there or whether a sovereign or local option fits.

## The AWS European Sovereign Cloud

AWS announced the general availability of the AWS European Sovereign Cloud on 15 January 2026, with its first region in Brandenburg, Germany. According to AWS, it operates independently from existing AWS regions, is located entirely within the EU and is run by an EU-based organisation with controls preventing access from outside the EU. AWS also announced plans for sovereign Local Zones, including in the Netherlands, Belgium and Portugal.

It is designed for customers with strict sovereignty requirements, such as public sector organisations, regulated industries and companies serving them. Consider it when contracts or regulations require operational sovereignty beyond data residency, and check service availability, pricing and how it integrates with your existing AWS accounts, since it is a separate environment.

Commentators continue to debate how far any provider headquartered outside the EU can insulate data from foreign legal access. Include legal advice in your assessment, and combine sovereignty options with encryption and key management under your control.

## Data Residency Controls in Standard Regions

In standard AWS regions, residency depends on how you configure your environment:

- **Restrict regions** with service control policies so resources can only be created in approved EU regions.
- **Configure backups, snapshots and replication** to EU regions only.
- **Check global services** whose control planes or data may be handled outside a region, and decide whether they are acceptable.
- **Encrypt data** with keys you manage, and control key policies.
- **Log and monitor** access with centralised logging.

Document the configuration so you can answer customer questionnaires precisely.

## Landing Zones With AWS Control Tower

AWS Control Tower, documented by AWS, sets up and governs a multi-account environment based on best practices. A well-designed landing zone includes:

- **Account structure**: separate accounts for production, non-production, security, logging and shared services.
- **Guardrails**: preventive and detective controls, such as region restrictions and mandatory encryption.
- **Identity**: centralised access with single sign-on and least-privilege permission sets.
- **Networking**: shared networking, connectivity to on-premises and private access to services.
- **Logging**: centralised, tamper-resistant audit logs.
- **Security services**: threat detection and configuration compliance checks.
- **Cost controls**: budgets, alerts and tagging policies.

Define the landing zone in infrastructure as code so it can be reviewed, versioned and reproduced.

## Migration Strategies

AWS Prescriptive Guidance describes migration strategies commonly called the 7 Rs: retire, retain, rehost, relocate, repurchase, replatform and refactor. For each workload, consider business value, technical health and constraints. A typical portfolio migration rehosts a group of stable servers quickly, replatforms databases to managed services such as Amazon RDS, containerises applications that change frequently and refactors a few strategic systems over time.

## Security and Identity

- **Least privilege** with role-based access and short-lived credentials.
- **Multi-factor authentication** for all human access.
- **No long-lived access keys** in applications; use roles.
- **Secrets** in a managed secrets service, rotated regularly.
- **Network segmentation** and private endpoints.
- **Continuous compliance checks** against your guardrails.

Under the Dutch Cyberbeveiligingswet, which implements NIS2 and applies since August 2026, organisations in scope must demonstrate appropriate risk management measures. A well-governed AWS environment makes that much easier to evidence.

## Encryption and Key Management

Encryption at rest is available for most AWS storage and database services, but the important decisions are about keys. AWS-managed keys are convenient; customer-managed keys in a key management service give you control over key policies, rotation and access logging; external key stores or hardware security modules give even stronger separation for organisations with strict requirements. Decide per data category which level is needed, apply it consistently through infrastructure as code and monitor key usage. Control over keys is one of the strongest technical measures you can add to data residency and sovereignty commitments, because it limits who can decrypt data regardless of where it is stored.

## Resilience and Disaster Recovery

Design workloads across multiple availability zones within a region. For regional disasters, choose a strategy per workload: backup and restore, pilot light, warm standby or active-active across two EU regions. Define recovery time and recovery point objectives, automate infrastructure recreation and test failover periodically. The AWS Well-Architected Framework's reliability pillar offers guidance and review questions.

## Cost Optimisation

- Right-size instances based on measured usage after migration.
- Use savings plans or reserved instances for steady workloads.
- Schedule non-production environments to shut down outside hours.
- Use storage tiers and lifecycle policies.
- Tag resources for cost allocation and review spend per team monthly.
- Watch data transfer costs, especially between regions and to the internet.

Cost optimisation is ongoing; assign an owner and review regularly.

## What to Expect From a Migration Partner

A good AWS EU migration partner:

- Starts with discovery and a business case, not with moving servers.
- Designs a landing zone with EU residency controls and infrastructure as code.
- Advises on region choice and when the European Sovereign Cloud is warranted.
- Plans migration waves with testing, rollback and communication.
- Builds monitoring, security and cost controls from the start.
- Transfers knowledge to your team and documents the environment.
- Helps with compliance documentation for customers and auditors.

Ask for references from European clients with similar compliance requirements.

## Migrating Databases and Data

Databases are usually the most delicate part. Options include migrating to managed relational database services, keeping self-managed databases on virtual machines for specific needs, or moving to cloud-native databases during a refactor. Use replication-based migration to minimise downtime, rehearse cut-overs, verify data integrity with counts and checksums and plan for rollback. Large datasets may need offline transfer or staged migration. Keep personal data within approved EU regions throughout, including temporary staging areas.

## SaaS Providers: Tenant Isolation and Customer Assurance

For SaaS companies, an AWS migration is also a chance to strengthen tenant isolation and customer assurance. Decide on a tenancy model, shared infrastructure with logical isolation, dedicated resources for larger customers or a mix, and implement it consistently across compute, storage and databases. Offer enterprise customers a clear description of where their data lives, how it is isolated and encrypted and how access is controlled. Some SaaS providers offer region choice per customer, for example EU-only deployments for European clients, which requires deployment automation that can create isolated environments reliably.

## Observability and Operations

Centralise logs and metrics, define alerts for availability, errors and latency, and use distributed tracing for services that call each other. Automate patching for virtual machines or move to managed services. Write runbooks for common incidents and practice them. After migration, the operational model must be clear: who owns which account, who approves changes, how incidents are handled and how costs are reviewed.

## Skills and Knowledge Transfer

A migration partner should leave your team able to operate the environment. Plan pairing between partner engineers and internal staff, documentation of architecture and runbooks, training on infrastructure as code and security tooling and a gradual handover of operational responsibilities. Organisations that outsource the migration without building internal capability often become dependent on the partner for every change.

## Building the Business Case

A migration to AWS should be justified by more than "everyone is moving to the cloud". Typical drivers are the end of a data centre contract, hardware reaching end of life, the need to scale faster, customer requirements for certifications and resilience, and the wish to use managed services that reduce operations work. Quantify current costs, including hardware depreciation, data centre fees, licences, staff time for maintenance and the cost of incidents, and compare them with estimated cloud costs after right-sizing, plus migration effort. Include benefits that are harder to quantify but real: faster provisioning, better disaster recovery and the ability to offer customers EU residency guarantees. A business case with explicit assumptions helps leadership make a confident decision and gives you a baseline to measure against later.

## Hybrid and Multi-Cloud Realities

Few organisations move everything at once, and some will run workloads on more than one cloud for years, for example Microsoft 365 and Entra ID alongside AWS infrastructure, or a legacy system that stays on-premises. Design identity federation, network connectivity, monitoring and security policies for this mixed reality rather than for an ideal end state. Avoid building critical dependencies across clouds unless there is a clear reason, because each cross-cloud link adds latency, cost and failure modes. Keep an explicit list of what runs where and why, reviewed periodically.

## Compliance Evidence for Customers

European business customers increasingly ask detailed questions: in which regions is our data stored, who can access it, how is it encrypted, how are backups protected and what certifications does the infrastructure provider hold? Prepare a customer-facing security and data location document as part of the migration, based on your actual configuration. AWS publishes compliance reports and certifications through its compliance programmes, which you can reference for the infrastructure layer, while your own document covers how you configured and operate it. Being able to answer questions quickly and accurately shortens enterprise sales cycles.

## A First 90 Days Plan

1. **Days 1 to 30:** discovery, business case, region and sovereignty decisions, landing zone design and build, connectivity.
2. **Days 31 to 60:** pilot migration of a low-risk workload, monitoring, backup and security tooling validated, migration runbooks written.
3. **Days 61 to 90:** first production wave, cost review after two weeks of real usage, lessons learned and plan for subsequent waves.

This rhythm produces visible results early while laying foundations that make later waves faster. Each wave after the first typically goes quicker, because templates, runbooks and automation built for the pilot are reused, and the team has learned where the surprises in your particular environment tend to hide.

## Common Pitfalls

- **Choosing a region without checking service availability** for the services you need.
- **Allowing global services by default** without assessing residency implications.
- **Single-account setups** that mix production and experiments.
- **Manual configuration** that cannot be reproduced.
- **Lift-and-shift without optimisation**, leading to higher costs than expected.
- **Assuming sovereignty from region choice alone.**

## How Manifera Supports AWS Migrations

Manifera helps European organisations move workloads to GDPR-compliant cloud environments, including AWS EU regions, through our [migration to NL and Euro cloud](https://www.manifera.com/services/migration-to-nl-euro-cloud-en/) service. Since 2014, across more than 160 projects, we have combined governance from our Amsterdam office at Herengracht 420 with engineering from our development centre in Ho Chi Minh City and our presence in Singapore. We design landing zones with infrastructure as code and EU residency guardrails, migrate in waves, modernise applications where it adds value and support optimisation afterwards. See also our [custom software development](https://www.manifera.com/services/custom-software-development/) services.

## Frequently Asked Questions (FAQ)

### (Scenario: CTO choosing a region) Which AWS region should a Dutch company use?

Frankfurt and Ireland are common choices for Benelux users, but measure latency, check service availability and pricing and consider customer requirements. Use multiple availability zones and a second EU region for disaster recovery where needed.

### (Scenario: Compliance officer asking about sovereignty) What is the AWS European Sovereign Cloud?

A separate AWS environment that became generally available on 15 January 2026, starting with a region in Brandenburg, Germany. AWS describes it as operating independently from other regions, located entirely in the EU and run by an EU-based organisation. It suits organisations with strict sovereignty requirements.

### (Scenario: IT manager planning governance) Why do we need a landing zone before migrating?

Because identity, networking, guardrails, logging and cost controls are much harder to add after workloads are live. A landing zone built with infrastructure as code gives every workload a secure, consistent foundation.

### (Scenario: CFO evaluating cost) Will moving to AWS reduce our infrastructure costs?

It can, with right-sizing, savings plans, scheduling and managed services. A pure lift-and-shift without optimisation often costs more than expected. Budget for optimisation after migration.

### (Scenario: Marketing director with a SaaS website) Can cloud migration affect our search visibility?

Yes, if DNS, certificates or redirects are mishandled during cut-over, or if performance changes. CEO Herre Roelevink recommends including the public website and API endpoints in the migration test plan, so search engines and AI answer engines experience no downtime or broken URLs.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO choosing a region) Which AWS region should a Dutch company use?", "acceptedAnswer": {"@type": "Answer", "text": "Frankfurt and Ireland are common; check latency, services, pricing and requirements."}},
    {"@type": "Question", "name": "(Scenario: Compliance officer asking about sovereignty) What is the AWS European Sovereign Cloud?", "acceptedAnswer": {"@type": "Answer", "text": "A separate EU-located AWS environment generally available since 15 January 2026."}},
    {"@type": "Question", "name": "(Scenario: IT manager planning governance) Why do we need a landing zone before migrating?", "acceptedAnswer": {"@type": "Answer", "text": "Foundations are much harder to add after workloads are live."}},
    {"@type": "Question", "name": "(Scenario: CFO evaluating cost) Will moving to AWS reduce our infrastructure costs?", "acceptedAnswer": {"@type": "Answer", "text": "It can with optimisation; lift-and-shift alone often costs more."}},
    {"@type": "Question", "name": "(Scenario: Marketing director with a SaaS website) Can cloud migration affect our search visibility?", "acceptedAnswer": {"@type": "Answer", "text": "Yes if DNS, certificates or redirects are mishandled; test them."}}
  ]
}
</script>
