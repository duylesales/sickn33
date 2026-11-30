---
title: "Software Maintenance SLA: Response Times, Severity Levels and Service Credits That Actually Work"
keywords: "software maintenance sla, application support sla, severity levels incident response, sla vs slo, software support contract"
buyer_stage: "Decision"
target_persona: "IT Manager / Procurement Manager"
---

# Software Maintenance SLA: Response Times, Severity Levels and Service Credits That Actually Work

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Software Maintenance SLA: Response Times, Severity Levels and Service Credits That Actually Work",
  "description": "A practical guide to service level agreements for custom software maintenance and application support: what an SLA should cover, SLA versus SLO and SLI, severity definitions, response and resolution targets, support hours and time zones, availability targets and error budgets, preventive maintenance, change requests, reporting, service credits, escalation, exit provisions, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-28",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/software-maintenance-sla"},
  "about": [{"@type": "Thing", "name": "Service level agreement"}, {"@type": "Thing", "name": "Software maintenance"}],
  "citation": [
    {"@type": "CreativeWork", "name": "AXELOS: ITIL 4", "url": "https://www.axelos.com/certifications/itil-service-management"},
    {"@type": "CreativeWork", "name": "Atlassian: SLA vs SLO vs SLI", "url": "https://www.atlassian.com/incident-management/kpis/sla-vs-slo-vs-sli"},
    {"@type": "CreativeWork", "name": "Atlassian: Incident severity levels", "url": "https://www.atlassian.com/incident-management/kpis/severity-levels"},
    {"@type": "CreativeWork", "name": "Atlassian: SLAs in service management", "url": "https://www.atlassian.com/itsm/service-request-management/slas"},
    {"@type": "CreativeWork", "name": "Google SRE Book: Service Level Objectives", "url": "https://sre.google/sre-book/service-level-objectives/"},
    {"@type": "CreativeWork", "name": "Google SRE Book: Embracing Risk", "url": "https://sre.google/sre-book/embracing-risk/"}
  ]
}
</script>

The contract says "response within four hours". On a Saturday morning, the order system stops accepting payments. The client sends an email to the support address at 09:12. At 13:05 the supplier replies: "We have received your ticket and will look into it." Technically, the response time was met. Practically, the client lost half a day of sales, and the relationship is damaged. The SLA was not breached, but it did not protect the business either.

Service level agreements for software maintenance often fail this way. They define the wrong metrics, use vague severity definitions, ignore support hours and time zones and attach penalties that neither side wants to apply. A good SLA does the opposite: it describes what matters to the business, defines clearly how incidents are classified and handled, sets realistic targets for availability, response and resolution, and includes reporting and governance that keep both parties focused on improvement. This guide explains how to write one.

## Key Takeaways

- **An SLA should protect business outcomes**, not just measure ticket timestamps.
- **Define severity by business impact**, with examples, and agree who classifies incidents.
- **Distinguish response, workaround and resolution times**, and specify support hours precisely.
- **Use availability targets and error budgets** for operated systems, based on SLOs that reflect user experience.
- **Include preventive maintenance**: security updates, dependency upgrades, monitoring and capacity.
- **Separate incidents from change requests** and minor improvements.
- **Reporting and governance** matter more than penalties; service credits should be meaningful but proportionate.

## What an SLA Should Cover

A maintenance and support SLA for custom software typically covers:

| Area | Content |
| --- | --- |
| Scope | Which applications, components, environments and integrations are covered |
| Services | Incident handling, problem management, preventive maintenance, minor changes, operations |
| Severity levels | Definitions and examples |
| Targets | Response, workaround and resolution times per severity; availability where applicable |
| Support hours | Business hours, extended hours, 24/7 for critical issues, time zones, holidays |
| Channels | Ticket system, phone for critical incidents, escalation contacts |
| Responsibilities | Client and supplier obligations, third-party dependencies |
| Reporting | Monthly reports, service reviews |
| Service credits | Consequences for missed targets |
| Exclusions | Causes outside supplier control, client changes, force majeure |
| Change and exit | How the SLA is reviewed, terminated and handed over |

ITIL, the widely used framework for IT service management maintained by AXELOS, provides vocabulary and practices for service level management, incident management, problem management and change enablement that many SLAs build on.

## SLA, SLO and SLI

Three related terms help structure agreements:

- **SLI (service level indicator)**: a measured value, such as the percentage of successful requests or the response time of an API.
- **SLO (service level objective)**: a target for an SLI, such as 99.9 percent of requests succeeding over a month.
- **SLA (service level agreement)**: the contractual commitment, often based on SLOs, with consequences if not met.

Atlassian's explanation of SLA, SLO and SLI and the Google SRE book's chapter on service level objectives describe how to choose indicators that reflect what users experience. For operated systems, an SLA based on meaningful SLOs is far more useful than one based only on ticket response times.

## Severity Levels

Severity should reflect business impact, not technical complexity. A practical scheme, similar to those described in incident management guides such as Atlassian's on severity levels:

| Severity | Definition | Examples |
| --- | --- | --- |
| Critical (P1) | Core business process unavailable for many users, no workaround, or security incident with data at risk | Ordering impossible, payments failing, data breach |
| High (P2) | Major function impaired or many users affected, workaround difficult | Invoices for one customer group fail, significant performance degradation |
| Medium (P3) | Function impaired with workaround, limited users affected | A report shows wrong formatting, an export fails occasionally |
| Low (P4) | Minor issue, cosmetic, or question | Label text unclear, minor layout issue |

Agree on who sets the severity, usually the client initially with supplier confirmation, and how disagreements are resolved quickly. Examples tailored to your application prevent debates during incidents.

## Response, Workaround and Resolution

Define several time targets:

- **Response time**: time until a qualified engineer starts working on the incident, not an automated acknowledgement.
- **Workaround time**: time until the business can continue, possibly with a temporary solution.
- **Resolution time**: time until the root cause is fixed permanently, which for complex issues may follow later through problem management.

Example targets:

| Severity | Response | Workaround target | Resolution target |
| --- | --- | --- | --- |
| P1 | Within 30 minutes, 24/7 if agreed | Within 4 hours | Best effort, root cause fix planned |
| P2 | Within 2 business hours | Within 1 business day | Within 5 business days |
| P3 | Within 1 business day | Not applicable | Next planned release |
| P4 | Within 3 business days | Not applicable | Backlog |

These are illustrations; set targets based on business impact and budget. Faster targets and wider support hours cost more.

## Support Hours and Time Zones

Be precise:

- **Which hours** count, in which time zone, for example 08:00 to 18:00 Central European Time on Dutch business days.
- **Extended or 24/7 coverage** for critical incidents, and how it is reached, such as an on-call phone number.
- **Holidays** in both client and supplier countries.
- **How clocks run**: whether resolution time counts only during support hours.

Distributed teams can turn time zones into an advantage. A supplier with engineers in Ho Chi Minh City can work on issues during the European night and early morning, extending effective coverage without full night shifts, if handovers are well organised.

## Availability Targets and Error Budgets

For systems the supplier hosts or operates, define availability:

- **Measured how**: through synthetic checks, real user requests or both.
- **Excluding what**: planned maintenance windows communicated in advance, outages of client-controlled components.
- **Over which period**: typically a calendar month.

The Google SRE book's chapter on embracing risk explains error budgets: if the objective is 99.9 percent availability, the remaining 0.1 percent is a budget for risk, such as deployments and experiments. When the budget is consumed, the focus shifts to reliability work. Error budgets help clients and suppliers balance the speed of new features against stability.

Be realistic: every additional "nine" increases cost significantly. Choose targets based on what the business actually needs.

## Preventive Maintenance

Maintenance is not only fixing incidents. An SLA should include proactive work:

- **Security updates** for frameworks, libraries, runtimes and operating systems within defined timeframes.
- **Dependency and platform upgrades**, such as moving to supported framework versions.
- **Monitoring and alerting**, so problems are detected before users report them.
- **Backup verification and recovery tests.**
- **Capacity and performance reviews.**
- **Certificate renewals and expiry tracking.**

Without preventive maintenance, systems decay, and incidents become more frequent and severe.

## Problem Management

Recurring incidents indicate underlying problems. Include:

- **Root cause analysis** for P1 and P2 incidents, delivered within an agreed time.
- **Blameless post-incident reviews**, with actions tracked to completion.
- **Problem records** for recurring issues, prioritised in the backlog.

This turns the SLA from a reactive arrangement into a continuous improvement mechanism.

## Monitoring as Part of the Agreement

Many SLAs measure how fast the supplier reacts after the client reports a problem. Better agreements require the supplier to detect problems first. Define which monitoring is in place: uptime checks for key pages and APIs, synthetic transactions for critical journeys such as login and checkout, error rate and latency alerts, background job and integration monitoring, certificate and domain expiry checks and capacity warnings for disks, databases and queues. Specify who receives alerts, how they are triaged and how monitoring coverage is reviewed. When monitoring is part of the SLA, the measure of success shifts from "response within four hours of the client's email" to "most incidents detected and handled before users notice", which is what the business actually wants.

## Incidents Versus Change Requests

Disputes often arise when the line between defects and new requirements is unclear:

- **Incidents and defects**: the software does not behave as specified or as it did before.
- **Change requests**: new or different behaviour.
- **Minor changes**: small adjustments that may be included in a monthly allowance of hours.

Define how each is handled, priced and planned. A monthly bucket of hours for minor changes often works well for business applications.

## Reporting and Service Reviews

Monthly reporting should include:

- **Incidents by severity**, with response and resolution times against targets.
- **Availability** against SLOs.
- **Preventive maintenance performed**: updates, upgrades, tests.
- **Problems and actions** from root cause analyses.
- **Upcoming work**: planned maintenance, upgrades, risks.

Quarterly service reviews with both parties discuss trends, priorities, improvement actions and whether the SLA still fits the business.

## Service Credits and Escalation

Service credits compensate the client when targets are missed, typically as a percentage of the monthly fee. Design them carefully:

- **Proportionate**: meaningful enough to matter, not so high that suppliers price in excessive risk.
- **Focused** on the most important targets, such as P1 response and availability.
- **Capped** per month.
- **Combined with escalation**: repeated misses trigger management escalation and improvement plans, and ultimately termination rights.

In practice, the escalation path and improvement plans matter more than the credits themselves. Name the escalation contacts on both sides by role, with backups, and review the list whenever people change, because an escalation path that leads to someone who left the company months ago is worse than none.

## Reviewing and Evolving the SLA

Business needs change: a system that was a back-office tool becomes customer-facing, a new market adds evening traffic, a regulation raises security expectations. Review the SLA at least yearly against actual incident data, availability, costs and business priorities. Adjust severity examples, targets, support hours and preventive maintenance scope based on what the data shows, rather than renewing the same document by default.

## Third-Party Dependencies

Modern business software depends on many external services: cloud platforms, payment providers, email services, identity providers, APIs of partners and SaaS tools. When one of them fails, the application may fail too, even though the supplier did nothing wrong. A good SLA addresses this explicitly. List the main dependencies and who contracts them, state whether outages of client-contracted services are excluded from availability calculations, describe the supplier's obligations when a dependency fails, such as detecting the outage, informing the client and implementing workarounds or failover where designed, and agree how architecture improvements, such as retries, queues and graceful degradation, reduce the impact of future dependency failures. Clarity here prevents the most common SLA disputes.

## Security Incidents and Regulatory Obligations

Security incidents need specific handling beyond normal severity rules. Define how suspected breaches are reported, how quickly the supplier must notify the client, who coordinates investigation and communication and how evidence is preserved. Clients subject to GDPR must notify the supervisory authority of personal data breaches within strict deadlines, and organisations under NIS2 or DORA have additional reporting obligations; supplier notification times in the SLA and the data processing agreement must make compliance possible. Include vulnerability handling as well: how quickly critical security patches are applied after release, and how vulnerabilities reported by researchers or found in scans are prioritised.

## Pricing Models for Maintenance

Common pricing models include a fixed monthly fee for a defined scope, a capacity-based model where a team or a number of hours per month is reserved, a bucket of prepaid hours with an hourly rate for incidents and minor changes, or a combination with a base fee for monitoring and preventive maintenance plus variable effort for changes. Fixed fees give predictability but require precise scope; capacity models offer flexibility for evolving systems. Whatever the model, align it with the targets: a low monthly fee cannot pay for 24/7 on-call coverage, and an SLA that promises more than the price supports will fail in practice.

## Client Responsibilities

An SLA works both ways. Client obligations often include:

- **Reporting incidents** through agreed channels with required information.
- **Providing access** to systems, environments and people.
- **Making decisions** within agreed times, such as approving fixes or maintenance windows.
- **Managing third parties** under client control.
- **Keeping the supplier informed** of business changes that affect the software.

## Exit and Handover

Plan the end of the relationship at the beginning:

- **Documentation** kept current: architecture, runbooks, known issues.
- **Access to code, pipelines and infrastructure** in client-owned accounts.
- **Transition assistance** obligations for a period after termination.
- **Data return or deletion.**

These provisions protect continuity and reduce dependence on a single supplier.

## A Worked Example: The Saturday Payment Outage, Revisited

Return to the Saturday morning from the introduction, under a better SLA. Payments failing is defined as a P1 example in the SLA. The client's on-call manager calls the supplier's critical incident number at 09:12; the supplier's engineer on call, working from Ho Chi Minh City where it is mid-afternoon, acknowledges within minutes and starts investigating. Monitoring had already raised an alert at 09:05, because synthetic checkout tests failed. The cause is an expired certificate on an integration with the payment provider; a workaround is in place by 09:50 and a permanent fix, with automated certificate expiry alerts, is deployed on Monday. The monthly report shows the incident, its timeline and the root cause analysis. At the quarterly review, both parties agree to add certificate monitoring for all integrations to the preventive maintenance scope. The SLA did not prevent the incident, but it limited the damage to less than an hour and made the system more robust afterwards.

## Common Mistakes

- Measuring response as an automated acknowledgement.
- Vague severity definitions without examples.
- No specification of support hours, time zones and holidays.
- Availability targets without a measurement method.
- No preventive maintenance in scope.
- Mixing defects and change requests without clear rules.
- Heavy penalties that lead suppliers to inflate prices or dispute classifications.
- No exit provisions.
- Ignoring third-party dependencies, so every external outage becomes a contract dispute.
- Security notification times that make the client's own regulatory deadlines impossible to meet.
- Promising service levels that the agreed price cannot sustain.

A good SLA reads less like a penalty schedule and more like an operating agreement: what matters to the business, how both parties work together when something breaks and how the system gets better every month. Write it with that purpose, and it will protect the business far better than any number of service credits.

## Taking Over Maintenance From Another Supplier

Many maintenance agreements start with a transition from a previous supplier or an internal team. Before service levels apply, plan a takeover period: knowledge transfer sessions, access to code, environments and monitoring, review of open incidents and known issues, documentation of runbooks and a joint period in which the old and new teams handle incidents together. During this period, use reduced or best-effort targets, and agree on the date from which full service levels apply. A rushed takeover, with full SLA targets from day one on a system the new team has never seen, sets everyone up for failure.

## How Manifera Structures Maintenance and Support

Manifera offers maintenance and support agreements for custom software with business-based severity definitions, response and workaround targets, support hours that use the time difference between Amsterdam and Ho Chi Minh City to extend coverage, availability SLOs for systems we operate, preventive maintenance and transparent monthly reporting. Service reviews focus on improvement, and documentation and client-owned infrastructure keep continuity in your hands. Our Amsterdam office at Herengracht 420 manages service governance, while our engineering teams handle incidents and maintenance. Since 2014 we have delivered more than 160 projects for over 120 clients. See our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: IT manager drafting an SLA) Which targets matter most?

For critical incidents, a fast response by a qualified engineer and a workaround target; for operated systems, availability measured in a way that reflects user experience. Add preventive maintenance commitments to reduce incidents in the first place.

### (Scenario: Procurement manager) Should we demand high penalties for missed targets?

Moderate, capped service credits combined with escalation and improvement plans work better. Very high penalties raise prices and encourage disputes about classification.

### (Scenario: CFO) Why does 24/7 support cost so much more?

It requires people on call around the clock. Limit 24/7 coverage to critical incidents on critical systems, and use distributed teams across time zones to extend coverage efficiently.

### (Scenario: Product owner) How do we avoid arguments about defects versus changes?

Define both clearly in the SLA, with examples, and agree a monthly allowance for minor changes, so small improvements do not require separate negotiations.

### (Scenario: Marketing manager running an online store) Does the SLA affect our marketing?

Yes. Outages during campaigns waste budget and damage reputation. CEO Herre Roelevink recommends sharing campaign calendars with your support partner and agreeing on heightened readiness during key periods, so your site stays reliable when attention, from customers and search engines alike, is highest.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: IT manager drafting an SLA) Which targets matter most?", "acceptedAnswer": {"@type": "Answer", "text": "Fast qualified response and workaround for critical incidents, meaningful availability and preventive maintenance."}},
    {"@type": "Question", "name": "(Scenario: Procurement manager) Should we demand high penalties for missed targets?", "acceptedAnswer": {"@type": "Answer", "text": "Moderate capped credits with escalation and improvement plans work better."}},
    {"@type": "Question", "name": "(Scenario: CFO) Why does 24/7 support cost so much more?", "acceptedAnswer": {"@type": "Answer", "text": "It requires round-the-clock on-call staff; limit it to critical incidents and use time zones."}},
    {"@type": "Question", "name": "(Scenario: Product owner) How do we avoid arguments about defects versus changes?", "acceptedAnswer": {"@type": "Answer", "text": "Define both with examples and agree a monthly allowance for minor changes."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager running an online store) Does the SLA affect our marketing?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, agree heightened readiness during campaigns."}}
  ]
}
</script>
