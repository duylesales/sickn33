---
title: "Disaster Recovery Planning for Custom Software: RTO and RPO You Can Actually Meet"
keywords: "disaster recovery planning, disaster recovery rto rpo, recovery time objective, recovery point objective, backup and restore strategy"
buyer_stage: "Consideration"
target_persona: "CTO / IT Manager"
---

# Disaster Recovery Planning for Custom Software: RTO and RPO You Can Actually Meet

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Disaster Recovery Planning for Custom Software: RTO and RPO You Can Actually Meet",
  "description": "How to plan disaster recovery for custom business software with recovery time and recovery point objectives that are realistic and tested: defining RTO and RPO per business service, business impact analysis, failure scenarios including ransomware, recovery strategies from backup and restore to active-active, database and data considerations, dependencies on SaaS and third parties, infrastructure as code, runbooks, testing and drills, regulatory expectations under NIS2 and DORA, cost trade-offs and responsibilities with partners.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-01-27",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/disaster-recovery-rto-rpo"},
  "citation": [
    {"@type": "CreativeWork", "name": "AWS: Disaster recovery options in the cloud", "url": "https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html"},
    {"@type": "CreativeWork", "name": "Microsoft Learn: Azure reliability documentation", "url": "https://learn.microsoft.com/en-us/azure/reliability/"},
    {"@type": "CreativeWork", "name": "NIST SP 800-34 Rev. 1: Contingency Planning Guide for Federal Information Systems", "url": "https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final"},
    {"@type": "CreativeWork", "name": "ISO 22301: Business continuity management systems", "url": "https://www.iso.org/standard/75106.html"}
  ]
}
</script>

Most companies have a disaster recovery plan somewhere: a document, perhaps a slide in an IT presentation, stating that critical systems will be restored within four hours with no more than one hour of data loss. Fewer companies have tested whether that is true. When a real outage happens, such as a cloud region failure, a corrupted database, a ransomware attack or an accidental deletion of production resources, the gap between the plan and reality becomes painfully clear.

Disaster recovery planning for custom software is about setting recovery time and recovery point objectives that match business needs, designing the system to meet them and proving through tests that it does. This guide explains how to do that in a practical way for mid-sized companies.

## Key Takeaways

- **RTO is how long you can be down; RPO is how much data you can lose.** Both should be defined per business service, not per server.
- **Start with business impact**, not technology: what does an hour of downtime or lost data cost?
- **Plan for several scenarios**, including ransomware and human error, not only data centre failure.
- **Choose a recovery strategy per service**: backup and restore, pilot light, warm standby or active-active.
- **Protect backups from deletion and encryption**, with immutable and isolated copies.
- **Include third-party dependencies** such as SaaS, payment and identity providers.
- **Test regularly**: an untested plan is an assumption.

## Defining RTO and RPO

- **Recovery Time Objective (RTO)**: the maximum acceptable time between a disruption and restoration of the service.
- **Recovery Point Objective (RPO)**: the maximum acceptable amount of data loss, measured as time before the disruption. An RPO of fifteen minutes means you may lose up to fifteen minutes of transactions.

Define both for business services, such as "order intake", "customer portal" or "invoicing", because a service may depend on several applications, databases and external systems. An RTO for a database is meaningless if the application that uses it cannot be restored as quickly.

## Business Impact Analysis

A business impact analysis determines realistic objectives:

- **Which processes depend on the service?**
- **What happens after one hour, four hours, one day and one week of downtime?** Consider lost revenue, contractual penalties, regulatory consequences, customer trust and manual workarounds.
- **What is the impact of losing the last fifteen minutes, one hour or one day of data?** For an order system, lost orders may be recoverable from emails; for payment records, they may not.
- **Are there peak periods** where impact is higher, such as month-end or seasonal sales?

Business owners should agree on the objectives, because they also decide on the budget. ISO 22301 provides a framework for business continuity management, and NIST SP 800-34 offers practical guidance on contingency planning for information systems.

## Failure Scenarios

Plan for realistic scenarios:

| Scenario | Example | Implication |
| --- | --- | --- |
| Component failure | A server or container node fails | Usually handled by high availability, not DR |
| Zone or data centre failure | One availability zone is unavailable | Multi-zone architecture limits impact |
| Region failure | A cloud region has a major outage | Requires cross-region recovery |
| Data corruption | A faulty release or migration corrupts data | Replication copies the corruption; point-in-time restore is needed |
| Ransomware or malicious deletion | An attacker encrypts systems or deletes backups | Requires isolated, immutable backups and clean recovery environments |
| Human error | An engineer deletes production resources | Requires backups, infrastructure as code and access controls |
| Third-party outage | Payment or identity provider unavailable | Requires fallbacks or graceful degradation |

High availability and disaster recovery are related but different. High availability keeps a service running through common failures; disaster recovery restores it after severe events. Replication alone does not protect against corruption or deletion, because bad changes are replicated too.

## Recovery Strategies

Cloud providers describe a spectrum of strategies, for example in AWS's guidance on disaster recovery options in the cloud:

| Strategy | Description | Typical RTO and RPO | Cost |
| --- | --- | --- | --- |
| Backup and restore | Regular backups; infrastructure rebuilt when needed | Hours to a day; RPO depends on backup frequency | Low |
| Pilot light | Core components, such as replicated databases, run in a secondary region; other components are started on demand | Tens of minutes to hours | Moderate |
| Warm standby | A scaled-down but functional copy runs in a secondary region | Minutes | Higher |
| Active-active | Full capacity in multiple regions serving traffic | Near zero | Highest, with significant complexity |

Most mid-sized business applications do not need active-active. A combination of multi-zone high availability in the primary region, point-in-time database backups and a tested backup-and-restore or pilot light strategy across regions often meets business needs at reasonable cost.

## Data and Database Considerations

Data usually determines RPO:

- **Point-in-time recovery** for databases allows restoring to a moment before corruption, which is essential for logical errors.
- **Cross-region replication or backup copies** protect against regional failure.
- **Consistency across stores**: if an order is in the database but its documents are in object storage, both must be restored to compatible points.
- **Backup retention** long enough to detect slow-acting problems, such as corruption noticed after days.
- **Encryption keys** must be available in recovery scenarios; losing keys means losing data.

For applications with several databases or services, define how consistency is restored, for example through reconciliation jobs after recovery.

## Protecting Against Ransomware

Ransomware specifically targets backups. Protect them by:

- **Immutable backups**, using object lock or vault features that prevent deletion or modification for a retention period.
- **Separate accounts or subscriptions** for backups, with different credentials and administrators.
- **Least-privilege access** and multi-factor authentication for backup administration.
- **Offline or logically air-gapped copies** for critical data.
- **Clean recovery environments**, rebuilt from infrastructure as code, so you do not restore into compromised systems.

Recovery after ransomware also requires forensic investigation, which can lengthen RTO. Plan for that, and agree in advance with a forensic specialist.

## Dependencies on SaaS and Third Parties

Custom software depends on external services: identity providers, payment gateways, email delivery, maps, ERP systems and SaaS tools. For each dependency:

- **Know their availability commitments** and DR capabilities.
- **Design fallbacks**, such as queueing orders when payment confirmation is delayed, or a backup email provider.
- **Back up your data held in SaaS**, if the provider's retention and restore options do not meet your RPO.
- **Include contact and escalation paths** in runbooks.

## Infrastructure as Code and Automation

Rebuilding environments by hand during a crisis is slow and error-prone. Infrastructure as code, with tools such as Terraform or OpenTofu, allows recreating networks, compute, databases and configuration in another region or account. Combine it with:

- **Automated deployment pipelines** that can deploy applications to the recovery environment.
- **Configuration and secrets** available in the recovery location.
- **DNS and traffic management** to switch users to the recovered environment.
- **Scripts for data restore** and validation.

Automation turns recovery from a heroic effort into a repeatable procedure. It also shortens tests, so teams can rehearse recovery more often and discover problems, such as missing permissions or outdated images, long before a real disaster.

## Runbooks

A runbook describes step by step how to recover each service:

- Who declares a disaster and who leads recovery.
- Communication: internal, customers and regulators.
- Technical steps with commands, scripts and expected durations.
- Validation checks before reopening the service.
- Steps to return to normal operations afterwards.

Keep runbooks accessible when primary systems are down, for example in a separate location, and update them after every test and change.

## Testing and Drills

Testing is where many plans fail. Test at increasing levels:

- **Backup restore tests**: regularly restore backups to verify they are usable and measure restore time.
- **Tabletop exercises**: walk through scenarios with the team to find gaps in roles and communication.
- **Component failover tests**: fail over a database or service in a controlled way.
- **Full DR tests**: recover a complete service in the secondary region and measure actual RTO and RPO.

Record results, compare them with objectives and fix gaps. Test at least annually for critical services, and after major architecture changes.

## Regulatory Expectations

Regulation increasingly requires demonstrable continuity:

- **NIS2**, implemented in the Netherlands by the Cyberbeveiligingswet in force since 15 August 2026, requires essential and important entities to manage business continuity, including backup management, disaster recovery and crisis management.
- **DORA**, applicable since 17 January 2025, requires financial entities to have ICT business continuity and response and recovery plans, tested regularly, with specific expectations for critical functions.
- **GDPR** requires the ability to restore availability of and access to personal data in a timely manner after an incident.
- **Customer contracts** often specify availability and recovery commitments.

A documented and tested DR plan provides evidence for audits and supervisors.

## Communication During a Disaster

Technical recovery is only half of the response. Customers, employees, partners and sometimes regulators need timely, accurate information. Prepare communication templates in advance for different scenarios: a short status message for the website and status page, an email to affected customers, an internal update for staff and, where applicable, notifications to supervisory authorities. Under NIS2, significant incidents must be reported with an early warning within 24 hours, and under GDPR personal data breaches must be reported to the supervisory authority within 72 hours where required. Decide who approves external messages and how often updates are published, for example every hour during a major outage. A status page hosted independently of your main infrastructure ensures you can communicate even when your own systems are down. Clear, honest communication often preserves customer trust better than a fast but silent recovery.

## Designing Applications for Recoverability

Recovery becomes easier when applications are designed for it. Stateless application servers can be recreated anywhere; state lives in databases, queues and storage that have their own backup and replication. Configuration is externalised and versioned. Idempotent processing allows replaying messages after recovery without duplicates. Health checks and readiness probes show when a recovered service is ready for traffic. Feature flags can disable non-essential functions to run a reduced but stable service while full recovery continues. When teams consider these qualities during design reviews, DR plans become simpler, cheaper and more reliable.

## Measuring Readiness

Track a few indicators of DR readiness: the date and result of the last successful restore test per critical service, measured RTO and RPO compared with objectives, the share of infrastructure defined as code and the age of runbooks. Report them to management periodically, so readiness does not silently erode between tests.

## Cost Trade-Offs

Lower RTO and RPO cost more: more replicated infrastructure, more complex architectures and more testing. Present options to business owners with cost and recovery characteristics, for example:

- Option A: backup and restore, RTO around a day, RPO one hour, low cost.
- Option B: pilot light, RTO a few hours, RPO minutes, moderate cost.
- Option C: warm standby, RTO under an hour, RPO minutes, higher cost.

Let the business choose per service based on documented impact. This turns DR from an IT wish list into a business decision.

## Responsibilities With Partners

If a software partner builds or operates your systems, clarify:

- Who designs and maintains DR architecture and runbooks.
- Who performs backups and restore tests, and how results are reported.
- Availability of the partner's staff during incidents, across time zones.
- Access to accounts and credentials for recovery, owned by the client.
- Contractual RTO and RPO commitments, if any.

The client should own backups, accounts and documentation, so recovery is possible even if the partner is unavailable.

## Common Mistakes

- Defining RTO and RPO without business input.
- Relying on replication as a backup.
- Backups in the same account and with the same credentials as production.
- Never testing a full restore.
- Forgetting third-party dependencies and encryption keys.
- Runbooks stored only in systems that are down during a disaster.

## How Manifera Supports Disaster Recovery Planning

Manifera designs and implements disaster recovery for the custom software we build and maintain, from business impact analysis to backup strategies, infrastructure as code, runbooks and recovery tests. Since 2014 we have delivered more than 160 projects for over 120 clients, including systems hosted in EU cloud regions with NIS2 and DORA considerations. Our team at Herengracht 420 in Amsterdam works with our development centre in Ho Chi Minh City, which also extends support coverage across time zones. See our [migration to NL and EU cloud services](https://www.manifera.com/services/migration-to-nl-euro-cloud-en/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO reviewing an old DR plan) How do we know if our RTO and RPO are realistic?

Test them. Restore backups and recover services in a secondary environment, measure actual times and data loss and compare with objectives.

### (Scenario: IT manager with a limited budget) Do we need a second region running all the time?

Not necessarily. For many services, tested backup and restore or a pilot light strategy meets business needs at much lower cost than warm standby or active-active.

### (Scenario: Security officer concerned about ransomware) How do we protect backups from attackers?

Use immutable backups in separate accounts with different credentials, least-privilege access, MFA and isolated copies, and recover into clean environments.

### (Scenario: Board member asking about compliance) Does NIS2 require disaster recovery?

Yes. NIS2 requires business continuity measures, including backup management and disaster recovery, for entities in scope, implemented in the Netherlands through the Cyberbeveiligingswet.

### (Scenario: Marketing director worried about visibility) How does downtime affect our online visibility?

Extended outages hurt customers and can affect how search engines and AI crawlers see your site. CEO Herre Roelevink advises treating recovery of public websites and APIs as a business priority, alongside internal systems.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO reviewing an old DR plan) How do we know if our RTO and RPO are realistic?", "acceptedAnswer": {"@type": "Answer", "text": "Test them with real restores and recovery exercises."}},
    {"@type": "Question", "name": "(Scenario: IT manager with a limited budget) Do we need a second region running all the time?", "acceptedAnswer": {"@type": "Answer", "text": "Not necessarily; backup and restore or pilot light often suffices."}},
    {"@type": "Question", "name": "(Scenario: Security officer concerned about ransomware) How do we protect backups from attackers?", "acceptedAnswer": {"@type": "Answer", "text": "Immutable, isolated backups with separate credentials and MFA."}},
    {"@type": "Question", "name": "(Scenario: Board member asking about compliance) Does NIS2 require disaster recovery?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, including backup management and disaster recovery."}},
    {"@type": "Question", "name": "(Scenario: Marketing director worried about visibility) How does downtime affect our online visibility?", "acceptedAnswer": {"@type": "Answer", "text": "Outages hurt customers and crawling; prioritise recovery of public sites."}}
  ]
}
</script>
