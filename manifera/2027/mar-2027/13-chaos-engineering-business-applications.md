---
title: "Chaos Engineering for Business Applications: Testing Resilience Before Real Outages Do"
keywords: "chaos engineering, resilience testing, fault injection testing, game day exercises, chaos engineering for mid-sized companies"
buyer_stage: "Awareness"
target_persona: "CTO / Head of Platform"
---

# Chaos Engineering for Business Applications: Testing Resilience Before Real Outages Do

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Chaos Engineering for Business Applications: Testing Resilience Before Real Outages Do",
  "description": "A practical introduction to chaos engineering for mid-sized companies and business applications: principles, prerequisites, steady state and hypotheses, choosing experiments, blast radius control, tools such as AWS Fault Injection Service, Azure Chaos Studio and LitmusChaos, game days, testing dependencies and degradation, experiments in staging versus production, learning from results, organisational aspects, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-07",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/chaos-engineering-business-applications"},
  "about": [{"@type": "Thing", "name": "Chaos engineering"}, {"@type": "Thing", "name": "Site reliability engineering"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Principles of Chaos Engineering", "url": "https://principlesofchaos.org/"},
    {"@type": "CreativeWork", "name": "Netflix Chaos Monkey", "url": "https://netflix.github.io/chaosmonkey/"},
    {"@type": "CreativeWork", "name": "AWS Fault Injection Service", "url": "https://docs.aws.amazon.com/fis/latest/userguide/what-is.html"},
    {"@type": "CreativeWork", "name": "Microsoft Learn: Azure Chaos Studio", "url": "https://learn.microsoft.com/en-us/azure/chaos-studio/chaos-studio-overview"},
    {"@type": "CreativeWork", "name": "LitmusChaos", "url": "https://litmuschaos.io/"},
    {"@type": "CreativeWork", "name": "Google SRE Book: Postmortem Culture", "url": "https://sre.google/sre-book/postmortem-culture/"}
  ]
}
</script>

"What happens if the payment provider is down for ten minutes?" Most teams answer with confidence: the checkout shows an error, the order is saved and the customer can retry. Then it actually happens on a Friday evening. The checkout hangs for thirty seconds per request because there is no timeout, web workers fill up, the entire shop becomes unresponsive, and the monitoring dashboard is silent because it only checks whether the homepage loads. The system's behaviour under failure was never tested; it was assumed.

Chaos engineering replaces assumptions with experiments. Netflix popularised the practice with tools such as Chaos Monkey, which randomly terminated production instances to ensure services could survive it. The Principles of Chaos Engineering describe it as experimenting on a system to build confidence in its capability to withstand turbulent conditions. For mid-sized companies, chaos engineering does not mean randomly breaking production. It means deliberately, safely testing how applications behave when dependencies fail, servers disappear or networks slow down, and fixing weaknesses before customers find them.

## Key Takeaways

- **Chaos engineering is controlled experimentation**, not random destruction.
- **Prerequisites matter**: monitoring, alerting and basic resilience patterns must exist first.
- **Define steady state** in business terms and form hypotheses about behaviour under failure.
- **Start small**: staging environments, limited blast radius, clear abort conditions.
- **Focus on realistic failures**: dependency outages, latency, instance loss, resource exhaustion.
- **Game days** bring teams together to run experiments and practise incident response.
- **The value is in the follow-up**: fixes, runbooks and better monitoring.

## The Principles

The Principles of Chaos Engineering outline the approach:

1. **Build a hypothesis around steady-state behaviour**, defined by measurable outputs such as orders per minute or successful logins.
2. **Vary real-world events**, such as server crashes, network latency or dependency failures.
3. **Run experiments in production** where possible, because production behaviour differs from test environments.
4. **Automate experiments** to run continuously.
5. **Minimise blast radius**, limiting the potential impact on customers.

For organisations new to the practice, the first principles matter most; running in production and continuous automation come later, as confidence grows.

## Prerequisites

Do not start chaos experiments without:

- **Observability**: metrics, logs and traces that show whether the system is healthy.
- **Alerting** that would detect real problems.
- **Basic resilience patterns**: timeouts, retries with backoff, circuit breakers, health checks, redundancy.
- **Deployment and rollback capability.**
- **Incident response process** with clear roles.
- **Management support**, so experiments are seen as learning, not sabotage.

If these are missing, experiments will mostly reveal that they are missing, which is useful but can be established more cheaply by review.

## Steady State and Hypotheses

Steady state should reflect what matters to the business:

- **Orders completed per minute.**
- **Successful payments ratio.**
- **API error rate and latency percentiles.**
- **Logins per minute.**
- **Queue processing delay.**

A hypothesis states what should happen during an experiment, for example: "If the recommendation service becomes unavailable, product pages continue to load within the latency target and show fallback content, and order rates remain within normal range." The experiment either confirms the hypothesis or reveals a weakness.

## Choosing Experiments

| Failure type | Example experiment | What it tests |
| --- | --- | --- |
| Instance loss | Terminate an application instance | Redundancy, load balancing, autoscaling |
| Dependency outage | Block access to payment provider sandbox or internal service | Timeouts, fallbacks, error handling |
| Latency | Add delay to database or API calls | Timeouts, thread pool exhaustion, user experience |
| Resource exhaustion | Fill disk, consume CPU or memory | Alerts, graceful degradation |
| Network partition | Isolate an availability zone | Multi-zone resilience |
| Configuration errors | Invalid feature flag or expired certificate in staging | Validation, detection |
| Data store failover | Trigger database failover | Connection handling, recovery time |
| Queue backlog | Stop consumers temporarily | Backpressure, recovery |

Prioritise experiments based on risk: which failures are likely and which would hurt most? Past incidents and architecture reviews are good sources.

A simple way to build the first list is a dependency map of your most important user journey, such as checkout, login or order submission. For each component and external dependency in that journey, ask what happens if it is unavailable, slow or returns errors, how the team would notice and how users would be affected. Each answer that includes "we do not know" is a candidate experiment. Rank candidates by business impact and likelihood, and start with experiments that are easy to run and easy to stop. This approach keeps chaos engineering anchored in business outcomes rather than technical curiosity, which helps when explaining the practice to stakeholders and choosing where to invest in fixes.

## Controlling Blast Radius

- **Start in staging** with production-like configuration.
- **Limit scope**: one instance, one service, a small percentage of traffic.
- **Time-box experiments** to a few minutes at first.
- **Define abort conditions**: automatic stop if error rates or latency exceed thresholds.
- **Have a rollback plan.**
- **Inform stakeholders** before experiments, including customer support.
- **Avoid peak periods** such as campaign launches, month-end and holiday seasons.

## Tools

- **AWS Fault Injection Service** runs controlled fault injection experiments on AWS resources, with stop conditions and templates, as described in its user guide.
- **Azure Chaos Studio** provides managed chaos experiments for Azure resources and workloads, according to Microsoft's documentation.
- **LitmusChaos**, a Cloud Native Computing Foundation project, offers chaos experiments for Kubernetes.
- **Service mesh and proxy fault injection** can add latency or errors to specific service calls.
- **Simple scripts** that stop containers or block network access are enough to begin.

Tools matter less than discipline. Many valuable first experiments require nothing more than stopping a container and watching what happens. As the practice matures, managed tools add safety features that matter in production: predefined stop conditions linked to alarms, role-based permissions for who may run experiments, audit logs of what was injected and when, and templates that make experiments repeatable. Restrict who can run experiments in production environments and require approval for new experiment types.

## Game Days

A game day is a scheduled session where a team runs experiments together:

1. **Prepare**: choose scenarios, define hypotheses, check monitoring and abort conditions.
2. **Brief participants**: roles for experiment lead, observers, incident responders and note taker.
3. **Run experiments** one by one, observing system and team behaviour.
4. **Respond** as if it were a real incident: detect, diagnose, mitigate.
5. **Debrief**: what happened, what surprised us, what do we fix?

Game days test not only systems but also people and processes: alerts, on-call responses, runbooks and communication.

Some teams add a variation in which only the experiment lead knows the scenario: responders receive an alert, as in a real incident, and must diagnose the cause themselves. This tests whether dashboards, logs and runbooks actually lead people to the problem, and it reveals knowledge gaps, for example when only one engineer knows how to check the message broker. Include people beyond the core team occasionally: customer support practising how to inform customers, product owners deciding whether to disable a feature, or a manager practising external communication. Keep the atmosphere constructive and blameless; the goal is to improve the system and the team, not to test individuals under pressure. A short written summary after every game day, with actions and owners, ensures the exercise leads to change.

## Testing Dependencies and Graceful Degradation

Business applications depend on many services: payment providers, email services, identity providers, ERP systems, search, AI APIs. Experiments should verify that:

- **Timeouts are set** and appropriate.
- **Failures are contained**: a failing recommendation service does not break checkout.
- **Fallbacks work**: cached data, simplified features or clear messages.
- **Retries do not amplify problems.**
- **Circuit breakers open and close** correctly.
- **Queued work resumes** after the dependency recovers.

The Google SRE book's guidance on handling overload explains why graceful degradation and load shedding are essential to prevent cascading failures.

## Staging or Production?

Staging experiments are safe and valuable, especially early on. But staging often differs from production in scale, configuration, traffic patterns and data. Over time, mature teams run carefully scoped experiments in production, with strict blast radius control and abort conditions, because only production reveals some weaknesses. For many mid-sized companies, regular staging experiments combined with occasional production game days strike the right balance.

## Learning From Results

The point of an experiment is the improvement it triggers:

- **Document findings** in a blameless format, following the spirit of postmortem culture described in the Google SRE book.
- **Create backlog items** for fixes: timeouts, fallbacks, alerts, capacity.
- **Update runbooks** with what responders learned.
- **Re-run experiments** after fixes to confirm improvement.
- **Share learnings** across teams, for example in a short monthly resilience review where each team presents one finding and the fix it led to.

## Resilience Patterns Worth Verifying

Experiments are most useful when they target specific resilience mechanisms. Timeouts should exist on every outbound call, set according to the caller's needs rather than library defaults, which are often far too long. Retries should be bounded, use exponential backoff with jitter and only apply to idempotent operations. Circuit breakers should open after repeated failures, fail fast while open and probe carefully before closing. Bulkheads, meaning separate thread pools, connection pools or worker groups per dependency, should prevent one slow dependency from exhausting resources needed by others. Health checks should distinguish between liveness and readiness, so instances that cannot serve traffic are removed from load balancing without being restarted in a loop. Each of these patterns can be verified with a targeted experiment, and each experiment often reveals configuration that looked right in code but behaves differently in production.

## Chaos Engineering and Disaster Recovery

Disaster recovery plans describe how to restore service after major failures such as the loss of a region, a database corruption or a ransomware attack. Chaos engineering and disaster recovery testing complement each other. Small, frequent experiments verify that everyday failures are handled automatically; periodic disaster recovery tests verify that restoring from backups, failing over to another region or rebuilding infrastructure from code actually works within the target recovery time and recovery point objectives. Include data restoration in these tests, not only infrastructure, because backups that cannot be restored are a common discovery. Record measured recovery times and compare them with commitments in service level agreements and regulatory requirements, such as the operational resilience testing expected under DORA for financial entities.

## Measuring the Value

To sustain the practice, show its value. Track the number of experiments run, weaknesses found and fixed, incidents in production that were prevented or mitigated by improvements from experiments, mean time to detect and recover during game days compared with real incidents, and coverage of critical dependencies by experiments. Over time, a declining number of new findings in recurring experiments, combined with faster detection and recovery, shows that resilience is improving. Share these results with management in plain language: fewer and shorter outages, and confidence that peak periods will hold.

## Building a Regular Practice

A sustainable rhythm for mid-sized teams might be a monthly game day rotating through critical services, automated small experiments in staging as part of the delivery pipeline, such as terminating an instance during integration tests, and a yearly larger exercise covering disaster recovery. Keep a catalogue of experiments with their hypotheses, results and follow-up actions, and revisit experiments after major architectural changes. Over time, the most valuable experiments become automated checks that run continuously, while game days focus on new scenarios and on practising human response.

## Organisational Aspects

- **Explain the purpose** to management and stakeholders: reducing risk, not creating it.
- **Start with volunteers** and teams that own their services.
- **Celebrate findings**: discovering a weakness in an experiment is a success.
- **Integrate with resilience goals**, such as service level objectives and disaster recovery testing.
- **Coordinate with security**, as some experiments resemble attacks.

## A Worked Example: The Payment Provider Outage

Return to the shop from the introduction. In a staging game day, the team blocks network access to the payment provider's sandbox and observes. Checkout requests hang for thirty seconds, web workers saturate within minutes and the whole site slows down, confirming the weakness. Fixes follow: a five-second timeout on payment calls, a circuit breaker that fails fast after repeated errors, a clear message suggesting another payment method or retrying later, and orders saved with a pending payment status so customers can complete payment from a link sent by email. Monitoring gains a synthetic checkout test and an alert on payment error rates. The team reruns the experiment: the site stays responsive, checkout shows the fallback message and alerts fire within a minute. A runbook for payment provider outages is added. When a real provider incident happens months later, customers see a clear message, the team is alerted immediately and revenue loss is limited.

## Common Mistakes

- Starting chaos experiments without monitoring or abort conditions.
- Running experiments in production as a first step.
- Choosing spectacular but unlikely scenarios instead of common failures.
- Not informing support and stakeholders.
- Treating findings as failures of individuals.
- Running experiments without follow-up fixes.
- One-time exercises instead of a regular practice.
- Testing infrastructure failures but never third-party dependencies such as payments or identity providers.
- Skipping data restoration in disaster recovery tests.
- Measuring nothing, so the practice loses support after a few months.

Chaos engineering is ultimately about humility: accepting that complex systems will fail in ways nobody predicted, and choosing to discover those ways on your own schedule. Teams that practise it regularly respond to real incidents calmly, because they have seen similar failures before.

## Experiments for Data and Integrations

Many business application failures involve data and integrations rather than servers. Useful experiments include delivering duplicate or out-of-order messages to consumers, injecting malformed records into an import, delaying an ERP integration for an hour and checking whether queues and users cope, revoking an integration token to verify that alerts fire and the error message is clear, and simulating an expired certificate on an outbound connection. These experiments test idempotency, validation, monitoring and runbooks in ways that pure infrastructure faults do not. They are also safe to run in staging and often reveal the problems that cause the most painful real incidents: silent data inconsistencies rather than obvious outages.

## Involving Partners and Vendors

Some resilience depends on parties outside your control: hosting providers, payment providers, SaaS tools and development partners. Ask vendors how they test their own resilience, what status and incident communication they offer and how they handle failover. Include vendor outages in your experiments using sandboxes or network-level simulation, and agree with development and hosting partners that game days are part of the collaboration, with shared runbooks and contacts. Resilience is a property of the whole service chain, not only of your own code.

## How Manifera Builds Resilient Systems

Manifera helps companies improve resilience through architecture reviews, resilience patterns such as timeouts, circuit breakers and graceful degradation, observability and alerting, and chaos experiments and game days in staging and production. We use tools such as AWS Fault Injection Service, Azure Chaos Studio and Kubernetes chaos tooling, and we turn findings into concrete improvements and runbooks. Our DevOps engineers in Ho Chi Minh City run experiments and operate platforms, coordinated with your teams from our Amsterdam office at Herengracht 420. Since 2014 we have delivered more than 160 projects for over 120 clients. Learn more about our [migration to NL and Euro cloud services](https://www.manifera.com/services/migration-to-nl-euro-cloud-en/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO of a mid-sized company) Is chaos engineering only for companies like Netflix?

No. Mid-sized companies benefit from simple, controlled experiments in staging, such as stopping instances or blocking a dependency, followed by targeted fixes.

### (Scenario: Head of platform) What do we need before starting?

Monitoring and alerting, basic resilience patterns, rollback capability, an incident process and stakeholder support.

### (Scenario: Engineering manager) Should we run experiments in production?

Start in staging. Move to carefully scoped production experiments with strict blast radius control and abort conditions as confidence grows.

### (Scenario: Operations lead) What is a game day?

A scheduled session where a team runs failure experiments together, practises incident response and agrees on improvements.

### (Scenario: Marketing manager planning a big campaign) Can chaos experiments protect campaign launches?

Yes. Testing dependency failures and load before campaigns reduces the risk of outages when traffic peaks. CEO Herre Roelevink notes that a site that stays available during peaks protects both revenue and the reputation that search engines and AI assistants reflect.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO of a mid-sized company) Is chaos engineering only for companies like Netflix?", "acceptedAnswer": {"@type": "Answer", "text": "No, simple controlled experiments in staging benefit mid-sized companies too."}},
    {"@type": "Question", "name": "(Scenario: Head of platform) What do we need before starting?", "acceptedAnswer": {"@type": "Answer", "text": "Monitoring, alerting, resilience patterns, rollback, incident process and support."}},
    {"@type": "Question", "name": "(Scenario: Engineering manager) Should we run experiments in production?", "acceptedAnswer": {"@type": "Answer", "text": "Start in staging and move carefully to scoped production experiments."}},
    {"@type": "Question", "name": "(Scenario: Operations lead) What is a game day?", "acceptedAnswer": {"@type": "Answer", "text": "A scheduled team session running experiments and practising incident response."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager planning a big campaign) Can chaos experiments protect campaign launches?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, by testing failures and load before peaks."}}
  ]
}
</script>
