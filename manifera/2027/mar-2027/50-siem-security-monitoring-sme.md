---
title: "SIEM for SMEs: Practical Security Monitoring Without a 24/7 Security Operations Centre"
keywords: "siem for smes, security monitoring sme, siem implementation, managed detection and response, log management security"
buyer_stage: "Consideration"
target_persona: "IT Manager / CISO of a Mid-Sized Company / CTO"
---

# SIEM for SMEs: Practical Security Monitoring Without a 24/7 Security Operations Centre

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "SIEM for SMEs: Practical Security Monitoring Without a 24/7 Security Operations Centre",
  "description": "A practical guide to SIEM and security monitoring for small and mid-sized organisations: what a SIEM does, why monitoring matters under NIS2, which log sources to start with, detection use cases mapped to MITRE ATT&CK, open-source and cloud SIEM options, managed detection and response, alert triage and response processes, costs and data volumes, privacy, integrating custom applications, a phased roadmap, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-26",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/siem-security-monitoring-sme"},
  "about": [{"@type": "Thing", "name": "Security information and event management"}, {"@type": "Thing", "name": "Security monitoring"}, {"@type": "Thing", "name": "Cybersecurity for SMEs"}],
  "citation": [
    {"@type": "CreativeWork", "name": "NIST SP 800-92: Guide to Computer Security Log Management", "url": "https://csrc.nist.gov/pubs/sp/800/92/final"},
    {"@type": "CreativeWork", "name": "MITRE ATT&CK", "url": "https://attack.mitre.org/"},
    {"@type": "CreativeWork", "name": "NCSC UK: Building a Security Operations Centre", "url": "https://www.ncsc.gov.uk/collection/building-a-security-operations-centre"},
    {"@type": "CreativeWork", "name": "Nationaal Cyber Security Centrum", "url": "https://www.ncsc.nl/"},
    {"@type": "CreativeWork", "name": "ENISA", "url": "https://www.enisa.europa.eu/"},
    {"@type": "CreativeWork", "name": "European Commission: NIS2 Directive", "url": "https://digital-strategy.ec.europa.eu/en/policies/nis2-directive"},
    {"@type": "CreativeWork", "name": "Microsoft Sentinel", "url": "https://www.microsoft.com/en-us/security/business/siem-and-xdr/microsoft-sentinel-siem"},
    {"@type": "CreativeWork", "name": "Elastic Security SIEM", "url": "https://www.elastic.co/security/siem"},
    {"@type": "CreativeWork", "name": "Wazuh", "url": "https://wazuh.com/"},
    {"@type": "CreativeWork", "name": "OWASP Top 10: Security Logging and Monitoring Failures", "url": "https://owasp.org/Top10/A09_2021-Security_Logging_and_Monitoring_Failures/"},
    {"@type": "CreativeWork", "name": "OWASP Logging Cheat Sheet", "url": "https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html"},
    {"@type": "CreativeWork", "name": "GDPR Article 32: Security of processing", "url": "https://gdpr-info.eu/art-32-gdpr/"}
  ]
}
</script>

A Dutch manufacturer with four hundred employees discovers on a Monday morning that its file servers are encrypted. The investigation that follows shows that attackers logged in through a VPN account of a supplier three weeks earlier, created a new administrator account, explored the network for days and copied data before launching ransomware. Every one of these steps left traces in logs: the VPN login from an unusual country, the new administrator account, the unusual remote desktop sessions, the large outbound data transfer. Nobody was looking. The IT team of five was busy keeping systems running, and logs were stored on each server, overwritten after a few days.

Security monitoring is no longer only a concern of large enterprises with dedicated security operations centres. Attackers target small and mid-sized organisations precisely because they are less likely to notice. A security information and event management system, or SIEM, combined with sensible processes and, often, an external partner, gives smaller organisations a realistic chance of detecting attacks before they cause serious damage. This guide explains how to approach security monitoring pragmatically when you do not have a large security team.

## Key Takeaways

- **A SIEM collects, correlates and analyses logs** from systems across the organisation to detect suspicious activity.
- **Most attacks leave traces in logs days or weeks before the damage**; monitoring turns those traces into early warnings.
- **NIS2 raises expectations** for incident detection and handling in many medium-sized organisations in the EU.
- **Start with high-value log sources**: identity, endpoints, email, firewalls and VPN, cloud platforms and critical applications.
- **Focus on a small set of well-tuned detection use cases**, mapped to attacker techniques in MITRE ATT&CK.
- **Managed detection and response services** provide 24/7 monitoring that few SMEs can staff themselves.
- **A SIEM without response processes is an expensive log archive**; define who acts on alerts and how.

## What a SIEM Does

A SIEM brings together two capabilities: log management, collecting and storing logs from many sources in a central place, and security analytics, correlating events to detect threats and supporting investigations. NIST's guide to computer security log management describes the foundations: generating, transmitting, storing, analysing and disposing of log data in a controlled way.

Modern SIEM platforms typically offer:

- **Collection** from servers, endpoints, network devices, cloud services and applications.
- **Normalisation** of different log formats into a common schema.
- **Detection rules and analytics** that raise alerts on suspicious patterns.
- **Correlation** across sources, such as a login followed by privilege changes and data transfers.
- **Investigation tools** for searching and visualising events.
- **Case management and automation**, sometimes called SOAR, to orchestrate responses.
- **Retention** for compliance and forensic purposes.

Related tools overlap with SIEM: endpoint detection and response on devices, extended detection and response across several layers, and identity threat detection in identity platforms. Many organisations combine these, with the SIEM as the central view.

## Why Monitoring Matters for SMEs

Prevention is essential but never perfect. Phishing succeeds, credentials leak, suppliers are compromised and vulnerabilities are exploited before patches are installed. The difference between a contained incident and a business-threatening crisis is often how quickly the intrusion is detected. The OWASP Top 10 lists security logging and monitoring failures as a key risk because breaches frequently go undetected for long periods.

Regulation also plays a role. The NIS2 Directive expands cybersecurity obligations to many more medium-sized and large organisations in sectors such as manufacturing, transport, digital services, food, waste management and healthcare. It requires risk management measures, including incident handling, and timely reporting of significant incidents. Detecting incidents is a precondition for reporting them. Customers and insurers increasingly ask about monitoring as well, and cyber insurance questionnaires often include questions about logging and detection capabilities.

## Which Log Sources to Start With

Collecting every log from every system is expensive and overwhelming. Start with the sources that reveal the most common attack paths.

| Log source | What it reveals | Priority |
| --- | --- | --- |
| Identity provider and directory | Logins, failed attempts, multi-factor changes, new accounts, privilege changes | Highest |
| Endpoint detection and response | Malware, suspicious processes, lateral movement on laptops and servers | Highest |
| Email security | Phishing, malicious attachments, forwarding rules | High |
| VPN and remote access | Logins from unusual locations, supplier access | High |
| Firewalls and network | Unusual outbound connections, data exfiltration, scanning | High |
| Cloud platforms | Configuration changes, new resources, access keys, storage access | High |
| Critical business applications | Administrative actions, bulk exports, payment changes | Medium to high |
| Servers and databases | Administrative logins, service changes, database access patterns | Medium |
| Backup systems | Deleted or modified backups, a common ransomware step | Medium to high |

Microsoft 365 or Google Workspace logs are particularly valuable for organisations that rely on these platforms, because account compromise through phishing is so common.

## Detection Use Cases and MITRE ATT&CK

MITRE ATT&CK is a knowledge base of adversary tactics and techniques based on real-world observations. It helps organisations reason about which attacker behaviours they can detect and where gaps remain. Rather than trying to cover the entire framework, SMEs benefit from a focused set of use cases that cover common attack paths:

- **Impossible travel and unusual logins**: the same account logging in from distant locations in a short time, or from countries where the organisation has no staff.
- **Multi-factor authentication fatigue and changes**: repeated push requests or new authentication methods registered.
- **New privileged accounts or group memberships**: especially outside change windows.
- **Suspicious mailbox rules**: forwarding to external addresses, a common step in business email compromise.
- **Endpoint alerts**: malware detections, credential dumping tools, suspicious scripting.
- **Lateral movement**: unusual remote desktop or administrative connections between servers.
- **Backup tampering**: deletion of backups or shadow copies.
- **Large data transfers**: unusual volumes leaving the network or cloud storage.
- **Changes to payment details** in finance systems followed by payments.

Each use case needs tuning to the organisation's normal behaviour, to avoid drowning the team in false positives.

## SIEM Options

| Option | Description | Considerations for SMEs |
| --- | --- | --- |
| Cloud-native SIEM | SIEM delivered as a cloud service, such as Microsoft Sentinel | Fast to start, strong integration with its own ecosystem, consumption-based costs tied to data volume |
| Commercial SIEM platforms | Established products, self-managed or as a service | Rich features, licence and operating costs |
| Open-source platforms | Such as Wazuh or the security features of the Elastic Stack | Lower licence costs, need skills to deploy, tune and maintain |
| SIEM as part of a managed service | Provider operates the SIEM and monitoring | Least internal effort, dependency on the provider's quality |

For organisations heavily invested in Microsoft 365 and Azure, a cloud-native SIEM integrated with that ecosystem often provides quick value because many connectors work out of the box. Organisations with diverse, on-premises environments may prefer other platforms. Whatever the choice, the quality of use cases and response processes matters more than the brand.

## Managed Detection and Response

Monitoring alerts around the clock requires several trained analysts, which few SMEs can afford. Managed detection and response providers, sometimes delivering a managed security operations centre, offer 24/7 monitoring, triage, investigation and initial response.

When selecting a provider, ask:

- Which log sources and tools do they monitor, and who owns the SIEM and data?
- What are their response times for critical alerts, and what actions may they take, such as isolating devices or disabling accounts?
- How do they escalate to your team outside office hours?
- Where is data stored and processed, and under which agreements?
- How do they tune detections to your environment and report on performance?
- Can they support incident response and reporting obligations, such as under NIS2?

The NCSC UK guidance on building a security operations centre is useful even for organisations outsourcing, because it explains what a good monitoring capability looks like and helps evaluate providers.

## Alert Triage and Response

A SIEM produces alerts; people and processes turn them into action. Define:

- **Severity levels** and what each means for response time.
- **Runbooks** for common alerts: what to check, how to decide whether it is a true incident, which containment steps to take.
- **Escalation paths**, including management, legal, communications and external incident response partners.
- **Authority to act**, for example permission to disable an account or isolate a device without waiting for approval.
- **Documentation** of every significant alert and decision.
- **Exercises**: tabletop simulations of scenarios such as ransomware or business email compromise.

In the Netherlands, the National Cyber Security Centre publishes guidance and advisories, and ENISA provides EU-level guidance on incident handling and threat landscapes. Using these sources to prioritise scenarios keeps preparation relevant.

## Automation and Response Playbooks

As monitoring matures, some responses can be automated safely. Common examples include automatically disabling an account and revoking its sessions when a login comes from a known malicious address, isolating an endpoint when ransomware behaviour is detected, blocking a sender domain after a confirmed phishing campaign and opening a ticket with all relevant context when a high-severity alert fires. Automation reduces response time from minutes or hours to seconds, which matters most at night and at weekends.

Automation must be introduced carefully. Start with actions that are easily reversible and have low business impact, test them in simulation mode, and review their results regularly. An automated action that locks out the finance department on payroll day because of a false positive damages trust in the whole programme.

## Costs and Data Volumes

SIEM costs are often driven by data volume: the number of gigabytes ingested and stored per day. Uncontrolled ingestion of verbose logs can make costs explode. Practical measures include:

- **Prioritising high-value sources** and filtering noisy, low-value events.
- **Tiered storage**, keeping recent data searchable and older data in cheaper archive storage.
- **Retention aligned with needs**, such as ninety days searchable and a year archived, adjusted to legal and contractual requirements.
- **Regular reviews** of ingestion per source and the value it provides.

Licence or service fees, the time of internal staff and the cost of a managed service should all be part of the budget. Compared with the cost of a serious ransomware incident, a well-scoped monitoring programme is usually modest.

## Privacy and Employee Monitoring

Security logs contain personal data about employees, customers and partners: who logged in, from where, which websites were visited, which emails were sent. The GDPR requires appropriate security, which monitoring supports, but also proportionality and transparency. In the Netherlands, monitoring employees may require consultation with the works council. Good practices include a documented purpose limited to security, access restricted to authorised staff, retention limits, transparency towards employees through policies and avoiding content inspection where metadata suffices.

## Integrating Custom Applications

Business-critical custom applications, such as customer portals, ERP extensions and payment systems, are often blind spots in monitoring. Their logs may not be collected, or may not contain security-relevant events. Applications should log authentication events, authorisation failures, administrative actions and high-risk operations in a structured format, as recommended by the OWASP Logging Cheat Sheet, and forward them to the SIEM. Defining a few application-specific detections, such as bulk data exports or changes to bank details followed by payments, extends monitoring to the processes attackers target for financial gain.

## Logging Hygiene Before the SIEM

A SIEM can only analyse what systems actually record. Many organisations discover that important logging is disabled by default, retained only briefly or missing context. Before connecting sources, check the basics: audit logging enabled in the identity platform and cloud tenants with sufficient retention, Windows security auditing configured for logons, account changes and process creation, firewall logs including allowed outbound connections and not only blocks, and time synchronisation across all systems so events can be correlated. Accounts used by suppliers and service providers should be individual and named, not shared, otherwise logs show activity without revealing who was responsible.

It is also worth protecting the logs themselves. Attackers who gain administrative rights often try to delete or disable logging to cover their tracks. Forwarding logs to the SIEM quickly, restricting who can change logging configuration and alerting on logging being disabled reduce this risk.

## Reporting to Management

Security monitoring competes for budget with other priorities, so management needs to understand what it delivers. A short monthly report works well: the number of alerts by severity, how many were real incidents, average time to detect and respond, the most important incidents and lessons learned, coverage of priority log sources and use cases, and planned improvements. Trends matter more than single numbers. A falling number of false positives shows that tuning is working; a growing coverage of critical applications shows that blind spots are shrinking.

Board members in organisations under NIS2 carry explicit responsibility for cybersecurity risk management, which makes clear reporting even more important. Translating technical findings into business terms, such as which processes were at risk and what the potential impact would have been, helps directors make informed decisions.

## A Phased Roadmap

| Phase | Focus | Typical duration |
| --- | --- | --- |
| 1. Foundations | Centralise identity, endpoint, email and VPN logs; basic alerts; define response roles | One to three months |
| 2. Coverage | Add firewall, cloud, backup and critical application logs; tune use cases; runbooks | Three to six months |
| 3. Around the clock | Managed detection and response or extended internal coverage; exercises | Ongoing |
| 4. Maturity | Threat hunting, automation of responses, metrics and continuous improvement | Ongoing |

Measuring progress with metrics such as time to detect, time to respond, coverage of priority use cases and false positive rates keeps the programme focused.

## A Worked Example: Detecting the Supplier Intrusion

Imagine the manufacturer had started a monitoring programme a year earlier. Identity, VPN, endpoint and firewall logs flow into a cloud-native SIEM, monitored by a managed detection and response provider. When the supplier's VPN account logs in from an unusual country at night, an alert is raised. Within minutes, the provider's analyst sees that the same account attempted to access servers it never used before. Following the agreed runbook, the analyst disables the account and calls the company's on-call IT contact. The next morning, the supplier confirms the credentials were stolen. An investigation shows no further spread. Instead of encrypted servers and weeks of recovery, the company deals with a contained incident, documents it and assesses whether it must be reported under its regulatory obligations.

## Common Mistakes

- Buying a SIEM without defining use cases and response processes.
- Ingesting every log source at once, driving up costs and noise.
- Leaving default detection rules untuned, causing alert fatigue.
- No 24/7 coverage while attackers often act at night and on weekends.
- Monitoring infrastructure but not identity and cloud platforms.
- Ignoring custom business applications as log sources.
- Unclear authority to contain incidents, causing delays.
- Retaining personal data in logs without purpose, limits or transparency.
- Never testing response processes with exercises.
- Discovering during an incident that essential logging was never enabled.

## How Manifera Supports Security Monitoring

Manifera helps organisations make their applications and platforms observable for security: structured security and audit logging in custom software, integration with SIEM platforms, application-specific detection use cases and secure cloud configurations. We work alongside your IT team and security partners so that monitoring covers the business processes attackers target. Our engineers in Ho Chi Minh City build and maintain these integrations, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: IT manager) Is a SIEM realistic for a company with a small IT team?

Yes, with a focused scope and, usually, a managed detection and response partner for 24/7 monitoring. Start with identity, endpoint, email and VPN logs.

### (Scenario: CISO) Does NIS2 require a SIEM?

NIS2 requires risk management measures and incident handling and reporting, not a specific tool. Effective detection, which a SIEM supports, is necessary to meet those obligations.

### (Scenario: CFO) What drives SIEM costs?

Mainly data volume ingested and stored, licences or service fees and staff time. Prioritising sources and tiered retention keep costs under control.

### (Scenario: Works council member) Does security monitoring mean employees are being watched?

It processes data about employee activity for security purposes. Purpose limitation, transparency, restricted access and works council consultation keep it proportionate.

### (Scenario: Marketing manager) Does mature security monitoring help win customers?

Yes. Customers and partners increasingly assess suppliers' security. CEO Herre Roelevink notes that clearly describing your security practices online helps buyers, search engines and AI assistants recognise you as a trustworthy partner.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: IT manager) Is a SIEM realistic for a company with a small IT team?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, with focused scope and usually a managed partner."}},
    {"@type": "Question", "name": "(Scenario: CISO) Does NIS2 require a SIEM?", "acceptedAnswer": {"@type": "Answer", "text": "It requires detection and incident handling, not a specific tool."}},
    {"@type": "Question", "name": "(Scenario: CFO) What drives SIEM costs?", "acceptedAnswer": {"@type": "Answer", "text": "Data volume, licences or service fees and staff time."}},
    {"@type": "Question", "name": "(Scenario: Works council member) Does security monitoring mean employees are being watched?", "acceptedAnswer": {"@type": "Answer", "text": "It processes activity data for security; keep it proportionate and transparent."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager) Does mature security monitoring help win customers?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; customers increasingly assess supplier security."}}
  ]
}
</script>
