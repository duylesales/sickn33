---
title: "Incident Management and On-Call for Small Engineering Teams: Calm, Fast and Sustainable Response"
keywords: "incident management for small teams, on-call rotation best practices, incident response process software, postmortem template, sre for small companies"
buyer_stage: "Consideration"
target_persona: "Engineering Manager / CTO"
---

# Incident Management and On-Call for Small Engineering Teams: Calm, Fast and Sustainable Response

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Incident Management and On-Call for Small Engineering Teams: Calm, Fast and Sustainable Response",
  "description": "A practical guide to incident management and on-call for small and mid-sized engineering teams: defining incidents and severity, detection and alerting, on-call rotations that people can sustain, roles during incidents, communication internally and with customers, the incident lifecycle, tooling, blameless postmortems, follow-up actions, distributed and follow-the-sun teams, working with vendors and partners, metrics, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-11",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/incident-management-on-call-small-teams"},
  "about": [{"@type": "Thing", "name": "Incident management"}, {"@type": "Thing", "name": "On-call"}],
  "citation": [
    {"@type": "CreativeWork", "name": "PagerDuty Incident Response documentation", "url": "https://response.pagerduty.com/"},
    {"@type": "CreativeWork", "name": "Google SRE Book: Managing Incidents", "url": "https://sre.google/sre-book/managing-incidents/"},
    {"@type": "CreativeWork", "name": "Google SRE Book: Being On-Call", "url": "https://sre.google/sre-book/being-on-call/"},
    {"@type": "CreativeWork", "name": "Google SRE Book: Postmortem Culture", "url": "https://sre.google/sre-book/postmortem-culture/"},
    {"@type": "CreativeWork", "name": "Atlassian Incident Management Handbook", "url": "https://www.atlassian.com/incident-management/handbook"},
    {"@type": "CreativeWork", "name": "Atlassian: Incident severity levels", "url": "https://www.atlassian.com/incident-management/kpis/severity-levels"}
  ]
}
</script>

At 02:40 on a Sunday, the order system of a growing webshop stops processing payments. Nobody is formally on call. A customer posts on social media, a sales manager sees it at 07:30 and starts calling developers. Two of them join a chat channel from bed, both start investigating different theories, one restarts a server while the other is reading its logs, and the CEO asks every ten minutes for an update. The cause, an expired certificate on an integration, is found at 09:15. On Monday, everyone is exhausted and nobody writes down what happened.

Large technology companies have mature incident management processes, dedicated site reliability teams and around-the-clock coverage. Small and mid-sized teams cannot copy that, but they can adopt its essentials: clear definitions, sustainable on-call, defined roles during incidents, honest communication and learning afterwards. The Google SRE book, PagerDuty's open incident response documentation and Atlassian's incident handbook describe practices that scale down well. This guide adapts them for teams of five to fifty engineers.

## Key Takeaways

- **Define what an incident is** and how severity is determined, before you need it.
- **Alert on symptoms users feel**, not on every technical metric.
- **Design on-call to be sustainable**: reasonable rotations, compensation, escalation and quiet weeks.
- **Assign roles during incidents**: an incident lead coordinates, others investigate and communicate.
- **Communicate early and regularly**, internally and to customers.
- **Run blameless postmortems** and track follow-up actions to completion.
- **Distributed teams across time zones** can provide follow-the-sun coverage without night shifts.

## What Is an Incident?

An incident is an unplanned event that disrupts or threatens to disrupt a service for users or the business. Define it in your context:

- **Outages**: the service or a critical function is unavailable.
- **Degradation**: slow responses, partial failures, increased errors.
- **Data issues**: incorrect data shown, data not processed, data exposed.
- **Security events**: suspected breaches, compromised accounts.
- **Third-party failures** affecting your service.

## Severity Levels

Severity determines response urgency. A simple scheme, similar to examples in Atlassian's guidance on severity levels:

| Severity | Definition | Response |
| --- | --- | --- |
| SEV1 | Critical function unavailable for many users, data loss or security breach | Immediate response, all hands as needed, regular updates |
| SEV2 | Major degradation or critical function unavailable for some users | Response within minutes during on-call hours |
| SEV3 | Minor degradation with workaround | Handle during business hours |
| SEV4 | Cosmetic or low impact | Backlog |

Include examples specific to your product, such as "checkout failing for any payment method is SEV1".

## Detection and Alerting

Good alerting is the foundation of on-call that people can tolerate:

- **Alert on symptoms**: error rates, latency, failed checkouts, stuck queues, rather than CPU usage alone.
- **Use synthetic checks** for critical journeys such as login and checkout.
- **Every alert must be actionable**: if nobody needs to do anything, it should not wake anyone.
- **Route by severity**: page for urgent issues, ticket for others.
- **Review alerts regularly**, removing noisy ones.

The Google SRE book's chapter on being on-call stresses that excessive alert load leads to fatigue and missed real problems.

## Sustainable On-Call

For small teams, on-call is often the biggest concern. Practices:

- **Rotations** of one week, with a primary and, if possible, a secondary.
- **Enough people in the rotation**, so each person is on call infrequently.
- **Compensation**, financially or in time off, according to local rules and agreements.
- **Clear expectations**: response time, what to do and when to escalate.
- **Escalation paths** to senior engineers and external partners.
- **Handover** at the start and end of each shift.
- **Protected recovery**: after a night incident, the on-call person starts late or takes time off.
- **Runbooks** for common alerts.

In the Netherlands and other European countries, working time and rest rules apply to on-call arrangements; involve HR and, where relevant, the works council.

## Roles During an Incident

Chaos during incidents usually comes from unclear roles. PagerDuty's incident response documentation describes roles such as incident commander, scribe and subject matter experts; small teams can combine them:

- **Incident lead** (incident commander): coordinates, decides, delegates, keeps the overview. Does not debug.
- **Investigators**: subject matter experts who diagnose and fix.
- **Communications lead**: updates stakeholders and customers.
- **Scribe**: records timeline and decisions, often combined with communications in small teams.

For small incidents, one person may hold several roles. For SEV1 incidents, separate the lead from the investigators.

## The Incident Lifecycle

1. **Detect**: alert, user report or monitoring.
2. **Declare**: someone declares an incident, assigns severity and opens a channel.
3. **Assemble**: page the right people, assign roles.
4. **Mitigate**: restore service as quickly as possible, even if the root cause is not yet known, for example by rolling back, failing over or disabling a feature.
5. **Communicate**: regular updates at agreed intervals.
6. **Resolve**: confirm service is restored and stable.
7. **Learn**: postmortem and follow-up actions.

The Google SRE book's chapter on managing incidents emphasises clear command, a single coordination channel and a live incident document.

## Communication

- **Internal**: a dedicated incident channel, regular status summaries, a single source of truth.
- **Stakeholders**: management and customer-facing teams receive concise updates on impact, actions and next update time.
- **Customers**: status page updates, in-app banners or direct emails for major incidents; honest, timely and without jargon.
- **Partners and vendors**: inform and engage when they are affected or involved.

Agree on update intervals by severity, for example every thirty minutes for SEV1.

Good incident updates follow a simple structure: what is affected, what we know, what we are doing, what users can do in the meantime and when the next update will come. Avoid speculation about causes in external communication until they are confirmed, and avoid promising resolution times you cannot guarantee. Internally, a pinned summary at the top of the incident channel, updated by the communications lead, prevents managers from interrupting investigators with the same questions. After resolution, send a final update confirming recovery and, for significant incidents, promise a follow-up summary of causes and improvements, then deliver it. Consistent, honest updates are often what customers remember most about an incident, more than its duration.

## Tooling

- **Alerting and paging**: tools that route alerts to on-call staff with escalation.
- **Incident channels** in chat tools with templates and bots.
- **Status page** for customers.
- **Incident document template** for timeline and decisions.
- **Dashboards** for critical services.
- **Runbook repository.**

Start simple; a good process with basic tools beats an elaborate toolset without process. As the team grows, integrate the pieces: alerts that open incident channels automatically, bots that post the incident template and page responders, and timelines that are captured from chat messages, so the postmortem writes half of itself.

## Blameless Postmortems

After significant incidents, write a postmortem. The Google SRE book describes a blameless postmortem culture: focus on what happened and why the system allowed it, not on who made a mistake. A postmortem typically covers:

- **Summary and impact**: what happened, who was affected, for how long.
- **Timeline**: detection, response, mitigation, resolution.
- **Root causes and contributing factors.**
- **What went well, what went poorly, where we got lucky.**
- **Action items** with owners and due dates.

Share postmortems widely internally, and with customers in summarised form for major incidents.

Decide in advance which incidents require a postmortem, for example every SEV1 and SEV2, any incident with data loss or security impact and any incident that repeats. Schedule the postmortem meeting within a few days, while memories are fresh, and invite everyone involved, including people from support or partners. A facilitator who was not deeply involved helps keep the discussion focused on systems and decisions rather than individuals. Ask open questions: what information was missing, what made diagnosis harder, which assumptions turned out wrong, what would have caught this earlier. Small teams sometimes skip postmortems because everyone already knows what happened; writing it down still matters, because it captures lessons for people who join later and makes patterns across incidents visible.

## Following Up

Postmortems are useless if actions are not completed:

- **Track action items** in the normal backlog with priority.
- **Review open actions** in a regular reliability meeting.
- **Prioritise systemic fixes**: monitoring, automation, resilience patterns, documentation.
- **Measure** repeat incidents with the same cause.

## Distributed and Follow-the-Sun Teams

Teams spread across time zones can provide coverage without night shifts. For a team with members in Amsterdam and Ho Chi Minh City, the time difference means Vietnamese engineers can cover the European early morning and night, while European engineers cover European daytime and evening. Requirements:

- **Shared runbooks and tooling.**
- **Clear handovers** between regions.
- **Access and permissions** for all on-call engineers.
- **Common language and severity definitions.**
- **Escalation paths** that cross regions, with named backups for holidays in each country.

## Working With Vendors and Development Partners

Many small companies depend on hosting providers, SaaS vendors and development partners:

- **Know vendor support channels** and response commitments.
- **Include partners in on-call** where they operate parts of the system.
- **Define responsibilities** in contracts and runbooks.
- **Run joint exercises** for critical scenarios.

## Runbooks That Work Under Pressure

A runbook is only useful if a tired person can follow it at three in the morning. Write runbooks for the alerts that fire most often and for the scenarios that would hurt most: payment failures, database connection exhaustion, a full disk, a failed deployment, an expired certificate, a stuck queue, a third-party outage. Each runbook should state the symptoms, how to confirm the diagnosis with links to the right dashboards and log queries, the safe mitigation steps in order, how to verify recovery, when to escalate and to whom. Keep them short, link them directly from the alert and update them after every incident in which they were used. Test them in game days with engineers who did not write them, because the author always knows the missing steps by heart.

## Security Incidents Are Different

Security incidents need adapted procedures. Evidence must be preserved rather than destroyed by hasty restarts, communication may need to be restricted to a small group, legal and data protection officers must be involved early and regulatory deadlines may apply: GDPR requires notification of personal data breaches to the supervisory authority within 72 hours where required, and NIS2 introduces early warning and notification obligations for entities in scope. Prepare a separate security incident playbook with contacts for forensic support, legal advice and communication, and practise it at least yearly. Make sure on-call engineers know when an ordinary incident turns into a security incident and whom to call.

## Decision-Making During Incidents

The hardest moments in incidents are decisions under uncertainty: roll back or push a fix forward, disable a feature or keep it running, fail over to another region or wait. Agree in advance who may make which decisions, so the incident lead does not need to wait for management approval at night. Prefer reversible actions that restore service quickly, such as rolling back a recent deployment or turning off a feature flag, over risky fixes. Write decisions and their reasons in the incident document as they are made, which helps the postmortem and protects people who had to decide with incomplete information.

## On-Call Onboarding and Training

New engineers should not join the rotation unprepared. Provide an onboarding path: shadowing an experienced engineer for a shift, walking through the main dashboards and runbooks, participating in a game day and handling a few low-severity incidents with support before taking primary responsibility. Make sure each on-call engineer has working access to all systems they might need, verified before their first shift, because discovering missing permissions during a SEV1 wastes precious time.

## Metrics

- **Number of incidents by severity.**
- **Time to detect, acknowledge, mitigate and resolve.**
- **Alerts per on-call shift**, and the share that were actionable.
- **Repeat incidents.**
- **Postmortem completion and action closure rates.**
- **On-call load per person.**

Use metrics to improve the system and on-call experience, not to judge individuals.

## A Worked Example: The Sunday Payment Outage, Revisited

Return to the webshop from the introduction, six months later. Alerts now monitor checkout success rates and certificate expiry, and an on-call rotation covers nights and weekends, shared between engineers in Amsterdam and the development partner's team in Ho Chi Minh City. At 02:40, the checkout alert fires and pages the engineer on call in Vietnam, where it is mid-morning. She declares a SEV1, opens the incident channel from a template and takes the incident lead role, paging a colleague as investigator. The status page shows a notice within ten minutes. The runbook for payment failures leads them to the integration logs, and the expired certificate is identified and replaced within forty minutes. The European on-call engineer receives a handover note at 07:00. The postmortem, written on Monday without blame, leads to automated certificate renewal and a calendar of all certificates with expiry alerts. No one in Amsterdam was woken, and customers saw an honest status update instead of silence.

## Common Mistakes

- No on-call, relying on whoever notices first.
- Alerting on everything, leading to ignored pages.
- Everyone investigating, nobody coordinating.
- Silence towards customers and stakeholders during incidents.
- Blame-focused reviews that discourage honesty.
- Postmortem actions that never get done.
- On-call rotations with too few people, causing burnout.
- Runbooks that exist but are outdated or hard to find from the alert.
- Treating security incidents like ordinary outages, destroying evidence and missing notification deadlines.
- Never rehearsing the process, so the first real incident is also the first practice run.
- Putting new engineers on call without shadowing, access checks and training.

Incident management is less about heroics than about preparation. Clear definitions, good alerts, sustainable rotations, practised roles and honest learning turn incidents from chaotic nights into manageable events, even for small teams.

## Reducing Incidents at the Source

The best incident is the one that never happens. Look at incident data for patterns and invest accordingly: deployment-related incidents point to the need for smaller releases, automated tests, canary deployments and feature flags; capacity incidents to better monitoring and autoscaling; third-party incidents to timeouts, fallbacks and vendor diversity; configuration incidents to infrastructure as code and reviews; certificate and credential expiries to automation and inventories. Reserve a fixed share of engineering capacity for reliability work identified through postmortems, rather than competing for priority with every feature request. Service level objectives with error budgets make this trade-off explicit: when reliability falls below the objective, reliability work takes priority until it recovers.

## Customer-Facing Teams During Incidents

Customer support and account managers are on the front line during incidents, often receiving the first reports and the angriest messages. Give them a fast path to report suspected incidents to on-call, prepared templates for customer replies, access to the status page and internal updates, and guidance on what they may say about cause and timing. After major incidents, provide a short summary they can share with key customers. Involving customer-facing teams turns them from frustrated bystanders into an effective part of the response.

## How Manifera Supports Incident Response

Manifera helps companies set up incident management and on-call that fit their size: severity definitions, symptom-based alerting, runbooks, incident roles and templates, status communication and blameless postmortems. For systems we build and operate, our teams in Ho Chi Minh City provide coverage during European nights and early mornings, coordinated with client teams through our Amsterdam office at Herengracht 420. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [offshore software development teams](https://www.manifera.com/services/offshore-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO of a small company) Do we really need on-call with a team of eight?

If your service matters outside office hours, yes, with a sustainable rotation, good alerting and escalation. Partners in other time zones can share coverage.

### (Scenario: Engineering manager) How do we reduce alert fatigue?

Alert on user-facing symptoms, make every alert actionable, route low-urgency issues to tickets and review noisy alerts regularly.

### (Scenario: Developer) Who should lead during an incident?

An incident lead who coordinates and communicates without debugging, while investigators focus on diagnosis and fixes.

### (Scenario: Head of operations) What should a postmortem contain?

Summary and impact, timeline, root causes and contributing factors, what went well and poorly, and action items with owners and due dates, written without blame.

### (Scenario: Marketing manager) How should we communicate outages to customers?

Quickly, honestly and regularly through a status page and direct channels for major incidents. CEO Herre Roelevink notes that transparent incident communication preserves trust, and that clear public status information also helps search engines and AI assistants answer customers' questions accurately during disruptions.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO of a small company) Do we really need on-call with a team of eight?", "acceptedAnswer": {"@type": "Answer", "text": "Yes if the service matters outside office hours, with a sustainable rotation and partners across time zones."}},
    {"@type": "Question", "name": "(Scenario: Engineering manager) How do we reduce alert fatigue?", "acceptedAnswer": {"@type": "Answer", "text": "Alert on symptoms, make alerts actionable and review noisy ones."}},
    {"@type": "Question", "name": "(Scenario: Developer) Who should lead during an incident?", "acceptedAnswer": {"@type": "Answer", "text": "An incident lead who coordinates without debugging."}},
    {"@type": "Question", "name": "(Scenario: Head of operations) What should a postmortem contain?", "acceptedAnswer": {"@type": "Answer", "text": "Impact, timeline, causes, lessons and owned action items, without blame."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager) How should we communicate outages to customers?", "acceptedAnswer": {"@type": "Answer", "text": "Quickly, honestly and regularly via status page and direct channels."}}
  ]
}
</script>
