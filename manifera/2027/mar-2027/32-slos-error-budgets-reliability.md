---
title: "SLOs and Error Budgets: A Practical Reliability Framework for Product and Engineering Teams"
keywords: "slos and error budgets, service level objectives, site reliability engineering, sli slo sla, error budget policy"
buyer_stage: "Consideration"
target_persona: "CTO / VP Engineering / Product Director"
---

# SLOs and Error Budgets: A Practical Reliability Framework for Product and Engineering Teams

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "SLOs and Error Budgets: A Practical Reliability Framework for Product and Engineering Teams",
  "description": "A practical guide to SLOs and error budgets: SLIs, SLOs and SLAs explained, choosing user-centred indicators, setting targets, error budget policies, alerting on burn rates, dashboards and reviews, SLOs for small teams and B2B SaaS, connecting reliability with product decisions, contracts, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-17",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/slos-error-budgets-reliability"},
  "about": [{"@type": "Thing", "name": "Service level objectives"}, {"@type": "Thing", "name": "Error budgets"}, {"@type": "Thing", "name": "Site reliability engineering"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Google SRE book: Service Level Objectives", "url": "https://sre.google/sre-book/service-level-objectives/"},
    {"@type": "CreativeWork", "name": "Google SRE workbook: Implementing SLOs", "url": "https://sre.google/workbook/implementing-slos/"},
    {"@type": "CreativeWork", "name": "Google SRE workbook: Error budget policy", "url": "https://sre.google/workbook/error-budget-policy/"},
    {"@type": "CreativeWork", "name": "Google SRE workbook: Alerting on SLOs", "url": "https://sre.google/workbook/alerting-on-slos/"},
    {"@type": "CreativeWork", "name": "Google SRE book: Monitoring distributed systems", "url": "https://sre.google/sre-book/monitoring-distributed-systems/"},
    {"@type": "CreativeWork", "name": "OpenSLO specification", "url": "https://openslo.com/"},
    {"@type": "CreativeWork", "name": "Prometheus overview", "url": "https://prometheus.io/docs/introduction/overview/"},
    {"@type": "CreativeWork", "name": "DORA research program", "url": "https://dora.dev/"},
    {"@type": "CreativeWork", "name": "Atlassian: What is an error budget", "url": "https://www.atlassian.com/incident-management/kpis/error-budget"}
  ]
}
</script>

A B2B SaaS company in Utrecht has a recurring argument. The sales team promises customers "99.9 percent uptime" because a competitor does. The engineering team says the platform is stable, pointing to a dashboard full of green CPU graphs. The customer success team sees a different picture: every few weeks, an important customer complains that reports load slowly in the morning or that exports fail. Product managers want to ship features faster; engineers want time to fix technical debt. Nobody can say with data whether the platform is reliable enough, or what "enough" even means.

Service level objectives and error budgets were developed precisely for this situation. Popularised by Google's site reliability engineering practice, they translate reliability into numbers that reflect user experience, and they give product and engineering a shared rule for deciding when to prioritise reliability work and when to move fast. This guide explains the concepts, shows how to introduce them in a small or mid-sized organisation and highlights the mistakes that turn SLOs into just another dashboard.

## Key Takeaways

- **An SLI measures an aspect of service quality users care about**, such as the proportion of successful requests or requests served within a latency threshold.
- **An SLO is a target for an SLI over a time window**, for example 99.5 percent of checkout requests succeed over 28 days.
- **An SLA is a contractual promise**, usually looser than the internal SLO, with consequences if it is missed.
- **The error budget is the allowed unreliability**: 100 percent minus the SLO. It can be spent on releases, experiments and maintenance.
- **An error budget policy** defines what happens when the budget runs low, such as pausing risky releases to focus on reliability.
- **Alert on burn rate**, not on every spike, so that on-call engineers are paged only for problems that threaten the SLO.
- **Start small**: a few user-centred SLOs for critical journeys are more useful than dozens of metrics.

## SLIs, SLOs and SLAs Explained

The Google SRE book defines three related terms that are often confused.

| Term | Meaning | Example | Audience |
| --- | --- | --- | --- |
| Service level indicator (SLI) | A carefully defined quantitative measure of some aspect of service | Proportion of report requests that complete successfully within 2 seconds | Engineering, product |
| Service level objective (SLO) | A target value or range for an SLI over a period | 99 percent of report requests complete successfully within 2 seconds over 28 days | Engineering, product, management |
| Service level agreement (SLA) | A contract with customers, with consequences such as service credits if objectives are missed | 99.5 percent monthly availability, otherwise a 10 percent credit | Customers, sales, legal |

The key insight is that SLIs and SLOs are internal tools for decision-making, while SLAs are external promises. A sensible SLA is less strict than the corresponding SLO, so that the team gets warning and time to react before a contractual breach occurs.

## Choosing Good SLIs

The most common mistake is measuring what is easy rather than what matters. CPU usage, memory and server uptime describe infrastructure, not user experience. A server can be up while every login fails because of an expired certificate or a broken database migration.

Good SLIs reflect what users experience in important journeys. The SRE workbook recommends expressing SLIs as a ratio of good events to total events, which makes them easy to understand and aggregate.

| Journey | Candidate SLI | Measured where |
| --- | --- | --- |
| Login | Proportion of login attempts that succeed without server error | Load balancer or API gateway logs |
| Search | Proportion of search requests answered within 500 milliseconds | Application metrics |
| Checkout | Proportion of checkout submissions that complete without error | Application events |
| Report generation | Proportion of reports generated within 10 seconds | Job metrics |
| Data freshness | Proportion of time dashboard data is less than 15 minutes old | Pipeline monitoring |
| API for integrations | Proportion of API calls returning non-5xx responses | API gateway |

Choosing where to measure involves trade-offs. Server-side metrics are easy to collect but miss problems in networks and browsers. Real user monitoring captures actual experience but is noisier. Synthetic probes give consistent measurements but cover only scripted paths. Many teams start with server-side or load balancer metrics and add other sources later.

## Setting Targets

How reliable should a service be? The honest answer is: reliable enough that users are happy, and no more, because each additional nine costs disproportionately more in engineering effort, infrastructure and slower delivery. A target of 100 percent is never right, because it leaves no room for releases, maintenance or the inevitable failures of dependencies.

Practical guidance for setting initial targets:

- **Look at historical performance**. If a journey achieved 99.7 percent last quarter and users were broadly satisfied, a target around 99.5 percent is a reasonable start.
- **Consider dependencies**. A service cannot be more reliable than the critical dependencies it relies on, unless it handles their failures gracefully.
- **Differentiate by journey**. Checkout and login may deserve stricter targets than an internal admin report.
- **Choose a rolling window**, such as 28 or 30 days, so the SLO reflects recent experience and does not reset abruptly at the start of a month.
- **Revisit after a quarter**. Initial SLOs are hypotheses; adjust them based on user feedback and business needs.

The arithmetic is simple but sobering. An SLO of 99.9 percent over 30 days allows about 43 minutes of full unavailability, or a longer period of partial degradation. An SLO of 99 percent allows about seven hours. Discussing these numbers with product and sales makes reliability tangible.

## The Error Budget

If the SLO is 99.5 percent, the error budget is 0.5 percent: the proportion of requests that may fail, or be too slow, within the window without breaching the objective. The error budget reframes reliability. Failures are no longer purely bad; they are a resource to be spent wisely.

Teams spend error budget through:

- **Releases** that introduce bugs or regressions.
- **Planned maintenance** that causes brief degradation.
- **Experiments** such as new infrastructure or architecture changes.
- **Incidents** caused by dependencies, traffic spikes or human error.

When budget remains, the team can take more risk: ship features faster, run experiments and perform migrations. When budget is exhausted or burning quickly, the team shifts focus to reliability. This creates a shared, data-driven rule instead of an endless debate between product and engineering.

## Error Budget Policies

An error budget only works if everyone agrees in advance what happens when it runs out. The SRE workbook provides an example error budget policy, which organisations adapt. Typical elements include:

- **When the budget is exhausted**, releases other than urgent fixes and security patches are paused until the service is back within SLO.
- **When a single incident consumes a large share of the budget**, a postmortem is mandatory, with prioritised follow-up actions.
- **When the budget is repeatedly exhausted**, the team reserves a fixed share of capacity for reliability work in the next planning cycle.
- **Escalation**: if teams disagree about applying the policy, a named executive decides.

The policy should be signed off by product and engineering leadership. Without that agreement, the first time a release is paused, someone will escalate to override it, and the SLO loses its authority.

## Alerting on Burn Rate

Traditional alerting fires on thresholds: CPU above 90 percent, error rate above 1 percent for five minutes. This produces many alerts that do not matter and sometimes misses slow degradations that do. SLO-based alerting asks a different question: at the current rate of errors, how quickly will we consume the error budget?

The burn rate is the ratio between the actual error rate and the rate that would exactly consume the budget over the window. A burn rate of 1 consumes the whole budget in exactly one window. A burn rate of 14.4 consumes 2 percent of a 30-day budget in one hour. The SRE workbook recommends multi-window, multi-burn-rate alerts: page urgently on a fast burn measured over a short and a longer window, and create a ticket for slower burns that need attention during working hours.

This approach dramatically reduces alert noise. Short spikes that do not threaten the SLO do not wake anyone up, while sustained problems that would breach it are caught early. For small teams with limited on-call capacity, this is one of the most practical benefits of adopting SLOs.

## Tooling

SLOs do not require expensive tools. A typical open-source setup collects metrics with Prometheus, defines SLIs and burn-rate alerts as recording and alerting rules, and visualises SLOs and budgets in dashboards. Several commercial observability platforms offer built-in SLO features with budgets, burn rate alerts and reports. The OpenSLO specification provides a vendor-neutral, YAML-based format to define SLOs as code, which helps keep definitions in version control and portable across tools.

Whatever the tooling, define SLOs as code, store them with the service and review changes like any other change. This keeps them visible and prevents silent drift.

## Reviews and Reporting

SLOs need a rhythm of review to influence decisions.

- **Weekly**: the team looks at budget consumption, recent incidents and burn alerts.
- **Monthly or per sprint**: product and engineering review SLO performance together and decide whether reliability work needs more priority.
- **Quarterly**: leadership reviews SLO targets, adjusts them where user needs or business priorities changed and checks whether the error budget policy was followed.

Reports for management should be simple: which journeys met their objectives, how much budget remains, which incidents consumed the most and what is being done. Linking SLO data with delivery metrics such as deployment frequency and change failure rate, as studied in the DORA research programme, shows whether speed and stability are improving together.

## SLOs for Small Teams and B2B SaaS

Google-scale SRE practices can seem intimidating for a team of eight engineers. The core ideas, however, scale down well. A small team can:

- Choose three to five SLOs for the most important user journeys.
- Measure them from existing logs or metrics.
- Use one simple burn rate alert per SLO for paging.
- Agree a one-page error budget policy with the product owner.
- Review SLOs in an existing sprint review instead of a new meeting.

For B2B SaaS, SLOs also help in customer conversations. Instead of vague promises, account managers can share SLO performance for key journeys, explain the SLA and its relation to internal objectives and show how incidents are handled. Large customers increasingly ask for this information in security and vendor assessments.

## SLAs and Contracts

When SLAs exist, they should be derived from SLOs, not the other way around. Check that the SLA definition matches what you can measure: which services, which endpoints, which time zone, which exclusions for planned maintenance and customer-caused issues, and how availability is calculated. Ambiguous SLAs lead to disputes about credits. Coordinate with legal and sales so that commercial promises remain realistic, and remember that SLAs only cover what the contract says; customers judge you on their whole experience.

## Dependencies and Third-Party Services

Modern applications depend on many services the team does not control: cloud databases, payment providers, email services, identity providers and external APIs. Each dependency has its own reliability, and their failures consume your error budget too. A service that calls three critical dependencies, each available 99.9 percent of the time, cannot reliably promise 99.9 percent itself unless it handles their failures gracefully.

SLO work therefore often leads to architecture improvements. Timeouts and retries with backoff prevent a slow dependency from blocking every request. Circuit breakers stop calling a failing service and return a degraded but useful response. Queues decouple non-urgent work, such as sending confirmation emails, from the user journey, so that an email provider outage does not break checkout. Caches serve recent data when a backend is temporarily unavailable. Reviewing the published SLAs of critical providers, and measuring their actual behaviour, helps set realistic targets and shows where resilience investments pay off most.

Some teams also define internal SLOs between their own services. When a reporting service depends on a data pipeline owned by another team, an explicit freshness objective for that pipeline clarifies expectations and makes problems visible before customers notice.

## Answering Common Objections

Introducing SLOs often meets resistance, and it helps to anticipate it. Some engineers fear that SLOs will be used to judge individuals; the answer is to state explicitly that SLOs measure systems, and that postmortems remain blameless. Some product managers worry that an error budget policy gives engineering a veto over the roadmap; the answer is that the policy is agreed jointly in advance and applies only when users are demonstrably affected. Some executives prefer a single uptime number; the answer is that one number hides the journeys customers actually complain about, while a handful of journey-based objectives shows where to invest. Finally, some teams think they are too small for SLOs. In practice, small teams benefit most, because burn rate alerting reduces on-call noise and a shared reliability rule saves time otherwise spent in recurring debates.

## A Worked Example: Ending the Uptime Argument

Return to the Utrecht SaaS company. The CTO runs a workshop with product, customer success and engineering. They select four journeys: login, dashboard loading, report export and the public API. For each, they define SLIs from load balancer and application metrics and set initial SLOs based on the last quarter's data: 99.9 percent for login, 99 percent of dashboards loaded within three seconds, 99 percent of exports completed within one minute and 99.5 percent successful API calls, all over 28 days. The SLA for enterprise customers is set at 99.5 percent monthly availability of login and API. An error budget policy states that if a journey's budget is exhausted, feature releases touching that journey pause until it recovers. Burn rate alerts replace twenty threshold alerts. Within two months, the data shows that morning report slowness consumes most of the dashboard budget. The team spends a sprint on query optimisation and caching, the budget recovers and the next customer review shows objective improvement instead of reassurances.

## Common Mistakes

- Measuring infrastructure metrics instead of user experience.
- Setting 100 percent or unrealistically high targets that leave no budget.
- Copying a competitor's uptime number into the SLA without internal SLOs.
- Defining SLOs without an error budget policy agreed by product leadership.
- Too many SLOs, so none of them drives decisions.
- Paging on every threshold instead of on burn rate.
- Never revisiting targets after the first quarter.
- Treating SLO misses as reasons to blame people rather than to improve systems.
- Keeping SLOs hidden in an engineering tool that product and management never see.
- Ignoring the reliability of third-party dependencies when setting targets.
- Measuring SLIs only from the happy path, missing errors that users see in browsers and mobile apps.

## How Manifera Builds Reliable Software Platforms

Manifera helps product companies make reliability measurable: defining SLIs and SLOs for critical journeys, implementing monitoring and burn rate alerting, setting up incident processes and improving the architecture and performance of platforms that miss their objectives. We work with your product and engineering leaders to agree targets and error budget policies that fit your stage and customers. Our engineers in Ho Chi Minh City build and operate these platforms, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO) What is the difference between an SLO and an SLA?

An SLO is an internal reliability target used for engineering and product decisions. An SLA is a contractual promise to customers with consequences such as service credits. SLAs should be looser than the corresponding SLOs.

### (Scenario: Product director) Will error budgets slow down feature delivery?

Only when reliability is actually suffering. When budget remains, teams can ship faster with confidence. When it is exhausted, a temporary focus on reliability prevents bigger problems later.

### (Scenario: Engineering manager) How many SLOs should we start with?

Start with three to five SLOs for the most important user journeys. Add more only when they drive decisions that the existing ones do not.

### (Scenario: On-call engineer) Why alert on burn rate instead of error rate?

Burn rate alerts fire when problems threaten the objective, not on every brief spike. That reduces noise and makes pages more meaningful.

### (Scenario: Sales director) Can we share SLO data with customers?

Yes, carefully. Sharing performance on key journeys builds trust in B2B relationships. CEO Herre Roelevink notes that clear, accurate public information about reliability and support also helps prospects, search engines and AI assistants assess your service correctly.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO) What is the difference between an SLO and an SLA?", "acceptedAnswer": {"@type": "Answer", "text": "An SLO is an internal target; an SLA is a contractual promise and should be looser."}},
    {"@type": "Question", "name": "(Scenario: Product director) Will error budgets slow down feature delivery?", "acceptedAnswer": {"@type": "Answer", "text": "Only when budget is exhausted; otherwise they give teams confidence to ship."}},
    {"@type": "Question", "name": "(Scenario: Engineering manager) How many SLOs should we start with?", "acceptedAnswer": {"@type": "Answer", "text": "Three to five for the most important user journeys."}},
    {"@type": "Question", "name": "(Scenario: On-call engineer) Why alert on burn rate instead of error rate?", "acceptedAnswer": {"@type": "Answer", "text": "Burn rate alerts fire only when the objective is threatened, reducing noise."}},
    {"@type": "Question", "name": "(Scenario: Sales director) Can we share SLO data with customers?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; transparent reliability data builds trust with customers and prospects."}}
  ]
}
</script>
