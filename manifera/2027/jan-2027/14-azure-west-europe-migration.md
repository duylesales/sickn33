---
title: "Azure West Europe Migration: Moving Workloads to Dutch Data Centres the Right Way"
keywords: "azure west europe migration, azure migration netherlands, eu data boundary azure, azure landing zone, cloud migration services netherlands"
buyer_stage: "Consideration"
target_persona: "IT Manager / CIO"
---

# Azure West Europe Migration: Moving Workloads to Dutch Data Centres the Right Way

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Azure West Europe Migration: Moving Workloads to Dutch Data Centres the Right Way",
  "description": "A guide for Dutch and Benelux organisations planning an Azure West Europe migration: why the Netherlands region, data residency and the EU Data Boundary, landing zones and governance, assessment with Azure Migrate, choosing rehost, replatform or refactor per workload, networking and identity, availability and disaster recovery across regions, cost management, security baselines and a phased migration plan.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-01-07",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/azure-west-europe-migration"},
  "citation": [
    {"@type": "CreativeWork", "name": "Microsoft: Microsoft completes landmark EU Data Boundary", "url": "https://blogs.microsoft.com/on-the-issues/2025/02/26/microsoft-completes-landmark-eu-data-boundary-offering-enhanced-data-residency-and-transparency/"},
    {"@type": "CreativeWork", "name": "Microsoft Learn: Azure landing zones", "url": "https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/landing-zone/"},
    {"@type": "CreativeWork", "name": "Microsoft Learn: Azure Migrate", "url": "https://learn.microsoft.com/en-us/azure/migrate/"},
    {"@type": "CreativeWork", "name": "Microsoft Learn: Azure Well-Architected Framework", "url": "https://learn.microsoft.com/en-us/azure/well-architected/"}
  ]
}
</script>

For many Dutch organisations, the decision to move to Microsoft Azure is already made: Microsoft 365 is in place, identities live in Microsoft Entra ID and the IT team knows the Microsoft stack. The harder questions come next. Which workloads move, in which order, with which architecture, and how do you make sure data stays where customers and regulators expect it? An Azure West Europe migration, using the region located in the Netherlands, is a common choice for organisations that want their primary data close to home. Done well, it improves resilience, security and cost control. Done as a hasty lift-and-shift, it moves old problems to a more expensive place.

This guide is for IT managers and CIOs planning such a migration.

## Key Takeaways

- **West Europe is Azure's region in the Netherlands**, often paired with North Europe in Ireland for resilience.
- **Data residency is a design choice**, supported by Microsoft's EU Data Boundary, which Microsoft announced as complete in February 2025.
- **Start with a landing zone**: identity, networking, policies, logging and cost management before workloads.
- **Decide per workload** whether to rehost, replatform or refactor.
- **Design availability and disaster recovery deliberately**, using availability zones and a secondary region.
- **Cost management is a discipline**, not a one-time estimate.

## Why West Europe

West Europe serves organisations in the Netherlands and Benelux with low latency and data centres in the country. Common reasons to choose it:

- **Customer and contract requirements** for data stored in the Netherlands or the EU.
- **Regulatory expectations** in sectors such as healthcare, finance and government.
- **Latency** for users and on-premises systems in the region.
- **Proximity** to existing hybrid infrastructure.

Many organisations combine West Europe as primary region with North Europe as secondary, so both stay within the EU.

## Data Residency and the EU Data Boundary

Microsoft's EU Data Boundary is a commitment that, for covered services, customer data and certain other data categories are stored and processed within the EU and EFTA. Microsoft announced the completion of its final phase in February 2025, extending the boundary to professional services data such as support case data for core cloud services. Microsoft also notes that some services may have exceptions or require specific configuration.

In practice, data residency requires deliberate choices: deploying resources only in EU regions, enforcing this with Azure Policy, checking which services store data where, configuring backups and replicas within the EU and reviewing support and diagnostics settings. Document these choices; customers and auditors will ask.

Data residency is not the same as sovereignty in every legal sense. Questions about foreign legal access remain part of many risk assessments. Treat residency as one control among several, including encryption and key management.

## Start With a Landing Zone

Microsoft's Cloud Adoption Framework describes Azure landing zones: a prepared environment with the foundations workloads need. A landing zone typically includes:

- **Management groups and subscriptions** organised by environment and business unit.
- **Identity** with Microsoft Entra ID, role-based access control and privileged identity management.
- **Networking**: hub-and-spoke or virtual WAN, connectivity to on-premises, private endpoints and DNS.
- **Policies** enforcing allowed regions, required tags, encryption and security settings.
- **Logging and monitoring** centralised from day one.
- **Security tooling** such as Microsoft Defender for Cloud.
- **Cost management** with budgets, alerts and tagging.

Building the landing zone with infrastructure as code makes it repeatable and reviewable. Skipping it leads to inconsistent environments that are expensive to fix later.

## Assessment

Azure Migrate, documented by Microsoft, helps discover on-premises servers, databases and web applications, analyse dependencies and estimate sizing and cost. Combine its data with business input:

- Business criticality and owners of each workload.
- Dependencies between applications, databases and integrations.
- Technical constraints, such as licensing, operating system versions and specialised hardware.
- Compliance requirements per dataset.
- Planned changes, such as applications scheduled for replacement.

## Choosing a Strategy per Workload

| Strategy | Azure example | Fits when |
| --- | --- | --- |
| Rehost | Virtual machines migrated with minimal changes | Quick data centre exit, stable apps |
| Replatform | Move databases to Azure SQL, apps to App Service or containers | Reduce operations effort without rewriting |
| Refactor | Modernise to containers, functions or managed services | Strategic apps needing scale or agility |
| Repurchase | Replace with SaaS | Commodity functions |
| Retire | Switch off | Unused or duplicated systems |

Many migrations rehost first to meet a deadline and replatform later. That is valid, as long as "later" is planned and budgeted.

## Networking and Connectivity

Plan how the cloud connects to offices, data centres and partners: site-to-site VPN or private connectivity, IP address ranges that do not overlap, DNS resolution between on-premises and Azure, private endpoints for platform services so traffic does not traverse the public internet and firewall rules for outbound traffic. Networking mistakes are among the hardest to correct once workloads are live.

## Identity and Access

Use Microsoft Entra ID for both administrators and applications where possible. Apply least privilege with role-based access control, require multi-factor authentication for administrators, use just-in-time elevation for privileged roles and prefer managed identities over secrets for applications. Review access regularly, especially for external partners.

## Availability and Disaster Recovery

West Europe offers availability zones, physically separate locations within the region. Use them for production workloads that must survive a data centre failure. For regional disasters, design a recovery strategy with a secondary region such as North Europe: replicated databases, backups stored in another region, infrastructure as code to recreate environments and tested failover procedures. Define recovery time and recovery point objectives per workload; not every system needs the same level.

## Security Baseline

- Enable security monitoring and recommendations across subscriptions.
- Encrypt data at rest and in transit, with customer-managed keys where required.
- Patch virtual machines automatically or move to platform services that handle patching.
- Centralise logs and set alerts for suspicious activity.
- Scan infrastructure as code and container images in pipelines.

The Azure Well-Architected Framework provides guidance across reliability, security, cost optimisation, operational excellence and performance efficiency; use it as a checklist for each workload.

## Cost Management

Cloud costs grow quietly. Practices that keep them under control:

- **Right-size** resources based on actual use after migration.
- **Reserved capacity or savings plans** for steady workloads.
- **Shut down non-production environments** outside working hours.
- **Tagging** for cost allocation by team and application.
- **Budgets and alerts** per subscription.
- **Regular reviews** of unused resources, idle disks and oversized databases.
- **Licence benefits** for existing Windows Server and SQL Server licences, where eligible.

## A Phased Migration Plan

1. **Foundation**: landing zone, connectivity, identity, policies, monitoring.
2. **Pilot**: migrate a low-risk workload end to end, including backup and monitoring.
3. **Waves**: group workloads by dependencies and risk, migrate in waves with testing and rollback plans.
4. **Optimise**: right-size, replatform where valuable, refine cost and security.
5. **Decommission**: switch off on-premises resources and contracts.

Communicate maintenance windows, test with business users and keep rollback options until each wave is stable.

## Databases: The Heart of Most Migrations

Database migration usually determines the downtime, risk and complexity of the whole project. Options for SQL Server workloads include Azure SQL Database for applications that fit a managed single-database model, Azure SQL Managed Instance for applications that need near-full SQL Server compatibility, including features such as SQL Agent jobs and cross-database queries, and SQL Server on virtual machines when full control or specific features are required. For other engines, managed services for PostgreSQL and MySQL exist. Assess compatibility, plan online migration with minimal downtime where the tools support it, rehearse the cut-over and verify data with row counts and checksums. Pay attention to collation, time zone settings, scheduled jobs and linked servers, which are common sources of surprises.

## Application Configuration and Secrets

Applications moved from on-premises servers often store configuration and credentials in files on the server. In Azure, move secrets to a managed secret store such as Azure Key Vault, use managed identities so applications authenticate without stored passwords and keep configuration in environment-specific settings. This improves security and makes environments reproducible, which is essential for disaster recovery and for creating test environments that match production.

## Monitoring From Day One

A migrated workload without monitoring is a risk you cannot see. Before cut-over, configure metrics, logs and alerts for each workload: availability checks, error rates, response times, resource utilisation and database health. Centralise logs in a workspace, define who receives alerts and test alerts once. After migration, compare performance with the on-premises baseline, so users' complaints can be checked against data rather than impressions.

## Change Management and Communication

Migrations affect users even when they are invisible technically: maintenance windows, changed URLs for internal tools, new VPN or access methods and occasional performance differences. Communicate planned changes in advance, involve key users in testing each wave, provide a contact point for problems during the first days after each cut-over and report progress to management. Organisations that treat migration as a business change, not just an IT project, experience fewer complaints and faster acceptance.

## Operating Model After Migration

Moving to Azure changes daily operations. Define who owns subscriptions, who approves changes, how incidents are handled, how patching and backups are verified and how costs are reviewed. Many organisations set up a small cloud platform team that maintains the landing zone and supports application teams. Without such ownership, environments drift and the benefits of the migration erode.

## Hybrid Scenarios

Not every workload can move at once. Some systems depend on on-premises hardware, have licensing constraints or are scheduled for retirement. Hybrid setups, with some workloads in West Europe and others on-premises, are normal for a period. Design connectivity, identity and monitoring for the hybrid state rather than treating it as an exception, and keep the list of remaining on-premises workloads visible so the hybrid period has an end.

## Compliance Documentation

Customers, auditors and regulators will ask where data is stored, how it is protected and who can access it. Prepare documentation as part of the migration: a data location overview per application, encryption and key management descriptions, access control policies, backup and recovery procedures and Microsoft's compliance documentation for relevant certifications. Under the Dutch Cyberbeveiligingswet, which implements NIS2 and entered into force in August 2026, organisations in scope must also demonstrate risk management measures, and cloud configuration is part of that picture.

## Skills and Training

Teams experienced with on-premises Windows servers need new skills for cloud operations: infrastructure as code, policy management, cost management, cloud networking and platform services. Plan training and certification paths, pair internal staff with experienced cloud engineers during the migration and document runbooks. Building internal capability is as important as moving workloads, because the cloud environment will be operated for years after the migration project ends.

## Choosing a Migration Partner

Look for a partner who starts with an assessment and landing zone rather than moving servers immediately, who uses infrastructure as code, who can explain data residency choices for each service, who plans waves with rollback options and who stays involved for optimisation after cut-over. Ask for examples of landing zone designs, migration runbooks and cost reports from previous projects. A partner that only quotes per server migrated is optimising for the wrong outcome: the goal is a secure, well-governed and cost-efficient platform that your team can operate confidently, not a count of servers moved.

## Common Mistakes

- **Lift-and-shift without right-sizing**, so cloud costs exceed on-premises costs.
- **No landing zone**, leading to inconsistent subscriptions and security gaps.
- **Underestimating dependencies** between applications, causing broken integrations after migration.
- **Ignoring data residency settings** for backups, logs and replicas.
- **No tested disaster recovery**, assuming the cloud is automatically resilient.
- **Treating migration as the end**, without optimisation and governance afterwards.

## How Manifera Supports Azure Migrations

Manifera's [migration to NL and Euro cloud](https://www.manifera.com/services/migration-to-nl-euro-cloud-en/) service helps organisations move from on-premises or non-EU hosting to GDPR-compliant cloud environments such as Azure West Europe, following a four-step approach of analysis, planning, implementation and monitoring. Since 2014, our teams have worked with Azure and AWS across more than 160 projects, combining governance from our Amsterdam office at Herengracht 420 with engineering from our development centre in Ho Chi Minh City. We build landing zones with infrastructure as code, migrate workloads in waves and help optimise cost and security afterwards.

## Frequently Asked Questions (FAQ)

### (Scenario: CIO asked about data location) Does using Azure West Europe guarantee our data stays in the Netherlands?

Deploying resources in West Europe places them in the Netherlands region, but you must also check backups, replicas, logs and service-specific behaviour. Microsoft's EU Data Boundary covers EU and EFTA processing for covered services. Enforce region choices with Azure Policy and document them.

### (Scenario: IT manager under time pressure) Should we just lift and shift to meet our data centre exit date?

Rehosting can meet a deadline, but plan right-sizing and replatforming afterwards, or costs and operational burden may increase. A landing zone should be in place even for a fast rehost.

### (Scenario: Architect planning resilience) How do we design disaster recovery on Azure?

Use availability zones in West Europe for local resilience and a secondary region such as North Europe for regional recovery, with replicated data, cross-region backups, infrastructure as code and tested failover.

### (Scenario: CFO watching cloud spend) How do we keep Azure costs under control?

Right-size after migration, use reservations or savings plans for steady workloads, shut down non-production resources outside hours, tag for cost allocation and review budgets and alerts regularly.

### (Scenario: Digital manager with public websites) Does moving to Azure West Europe affect SEO or AI visibility?

Performance for Dutch users can improve with a nearby region and a CDN. Ensure DNS changes, redirects and certificates are handled carefully during cut-over. CEO Herre Roelevink advises monitoring availability and crawl errors closely in the weeks after migration, so search engines and AI answer engines never see an outage.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CIO asked about data location) Does using Azure West Europe guarantee our data stays in the Netherlands?", "acceptedAnswer": {"@type": "Answer", "text": "Resources are in the Netherlands region, but backups, logs and services must be checked and enforced with policy."}},
    {"@type": "Question", "name": "(Scenario: IT manager under time pressure) Should we just lift and shift to meet our data centre exit date?", "acceptedAnswer": {"@type": "Answer", "text": "It can meet deadlines; plan right-sizing and replatforming afterwards."}},
    {"@type": "Question", "name": "(Scenario: Architect planning resilience) How do we design disaster recovery on Azure?", "acceptedAnswer": {"@type": "Answer", "text": "Availability zones plus a secondary EU region with tested failover."}},
    {"@type": "Question", "name": "(Scenario: CFO watching cloud spend) How do we keep Azure costs under control?", "acceptedAnswer": {"@type": "Answer", "text": "Right-size, reserve steady capacity, schedule non-production, tag and review."}},
    {"@type": "Question", "name": "(Scenario: Digital manager with public websites) Does moving to Azure West Europe affect SEO or AI visibility?", "acceptedAnswer": {"@type": "Answer", "text": "It can improve performance; handle DNS, redirects and certificates carefully."}}
  ]
}
</script>
