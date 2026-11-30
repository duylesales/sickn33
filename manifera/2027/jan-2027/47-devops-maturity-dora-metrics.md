---
title: "DevOps Maturity for Mid-Sized Companies: Baselining DORA Metrics"
keywords: "devops maturity, devops maturity assessment, baselining dora metrics, software delivery performance, devops for mid-sized companies"
buyer_stage: "Awareness"
target_persona: "CTO / Head of Engineering"
---

# DevOps Maturity for Mid-Sized Companies: Baselining DORA Metrics

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "DevOps Maturity for Mid-Sized Companies: Baselining DORA Metrics",
  "description": "A practical guide for mid-sized companies assessing DevOps maturity and establishing a baseline of DORA software delivery metrics: what DORA measures, why a baseline comes first, collecting data from version control, CI/CD and incident tools, definitions that avoid gaming, interpreting results, the capabilities that drive improvement, maturity stages, working with outsourcing partners, linking metrics to business outcomes and a twelve-month improvement roadmap.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-01-24",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/devops-maturity-dora-metrics"},
  "citation": [
    {"@type": "CreativeWork", "name": "DORA: DevOps Research and Assessment", "url": "https://dora.dev/"},
    {"@type": "CreativeWork", "name": "DORA capabilities catalogue", "url": "https://dora.dev/capabilities/"},
    {"@type": "CreativeWork", "name": "Google Cloud: State of DevOps reports", "url": "https://cloud.google.com/devops/state-of-devops"},
    {"@type": "CreativeWork", "name": "Martin Fowler: Continuous Integration", "url": "https://martinfowler.com/articles/continuousIntegration.html"}
  ]
}
</script>

Mid-sized companies often sit in an awkward position with software delivery. They have outgrown the early days when a few developers deployed by hand, but they lack the platform teams and tooling budgets of large enterprises. Releases happen every few weeks, sometimes with a weekend of stress. Incidents are fixed heroically by the one person who knows the system. Leadership asks whether the engineering organisation is "good", and nobody has data to answer.

DevOps maturity is a way to describe how reliably and quickly an organisation turns ideas into working software in production. The DORA research programme provides the most widely used metrics for this. This guide focuses on the first and often skipped step: establishing an honest baseline of DORA metrics, and then using it to choose improvements that matter for a mid-sized company.

## Key Takeaways

- **DORA metrics measure throughput and stability** of software delivery: how often and how fast you deliver, and how often changes fail and how quickly you recover.
- **Start with a baseline**, measured consistently, before setting targets or buying tools.
- **Define metrics precisely** for your context, and measure at team or service level.
- **Use metrics for learning, not for ranking people**, or they will be gamed.
- **Improve capabilities**, such as test automation, small batches and trunk-based development, rather than chasing numbers.
- **Include outsourcing partners** in measurement and improvement.
- **Connect delivery performance to business outcomes** to keep leadership engaged.

## What DORA Measures

DORA, short for DevOps Research and Assessment, has studied software delivery for over a decade through annual surveys and research, now hosted at dora.dev and supported by Google Cloud. Its core software delivery metrics are:

| Metric | Question it answers |
| --- | --- |
| Deployment frequency | How often do we deploy changes to production? |
| Change lead time | How long does it take for a committed change to reach production? |
| Change failure rate | What share of deployments cause a failure that needs remediation? |
| Failed deployment recovery time | How long does it take to recover from a failed deployment? |

The first two describe throughput, the last two stability. DORA's research consistently finds that throughput and stability go together: teams that deploy frequently in small batches tend to have fewer and shorter failures. More recent DORA reports have also examined rework, meaning unplanned deployments to fix user-facing problems, as an additional stability signal.

## Why a Baseline Comes First

Many organisations jump straight to targets, such as "deploy daily by the end of the year", or to tools, such as a new CI/CD platform. Without a baseline, it is impossible to know whether changes help. A baseline:

- **Shows reality**, often different from perception: teams that feel slow may be limited by approvals rather than engineering.
- **Reveals variation** between teams, services and periods.
- **Creates a shared language** for discussing delivery between engineering and leadership.
- **Allows experiments**: change one practice and see the effect.

A baseline over at least two to three months smooths out holidays, release cycles and incidents.

## Collecting the Data

Mid-sized companies can usually collect DORA metrics from tools they already have:

- **Version control**, such as GitHub, GitLab or Azure DevOps: commit and merge timestamps.
- **CI/CD pipelines**: build and deployment events with timestamps and target environments.
- **Incident and issue trackers**: incidents linked to deployments, start and resolution times.
- **Monitoring and alerting**: detection times for production problems.

Options for calculation:

- **Built-in analytics** in some DevOps platforms.
- **Open-source tooling** or scripts that read events from APIs and compute metrics.
- **Commercial engineering analytics platforms.**
- **A simple spreadsheet** for a first baseline, if deployment counts are low.

Start simple. A manually assembled baseline for one quarter is better than waiting months for a perfect dashboard. Record known data gaps, such as deployments done outside the pipeline or incidents not linked to changes, and close them over time; the gaps themselves often point to process weaknesses worth fixing.

## Definitions That Avoid Confusion and Gaming

Agree on definitions before measuring:

- **What is a deployment?** A release of a change to production that users can be affected by. Decide how to count configuration changes, feature flag toggles and database migrations.
- **What starts lead time?** DORA uses the time from code committed to code running in production. Some teams also track the time from ticket creation, which reflects planning delays; keep the two separate.
- **What is a failure?** A deployment that results in degraded service and requires remediation, such as a hotfix, rollback or fix forward. Agree whether minor bugs found days later count.
- **When does recovery end?** When service is restored for users, not when the root cause is fully fixed.

Measure per team or per service rather than as a single company number, because averages hide important differences. Make clear, repeatedly and in writing, that metrics evaluate the system of work, not individuals. When metrics are used to rank developers, behaviour shifts to improve numbers, for example splitting deployments artificially, rather than improving delivery.

## Interpreting the Baseline

DORA reports group respondents into performance clusters, such as elite, high, medium and low, based on survey answers. These clusters are useful as context, but the most valuable comparison is with your own past and between your own teams. Typical patterns in mid-sized companies:

- **Infrequent, large releases** with long lead times, often caused by manual testing, release trains or change approval boards.
- **Low deployment frequency but high failure rate**, indicating that large batches carry many changes and risks at once.
- **Long recovery times** caused by limited monitoring, difficult rollbacks or knowledge concentrated in few people.
- **Large differences between teams**, often linked to architecture, test automation or ownership.

Look at distributions as well as averages: a lead time median of two days with some changes taking two months tells a story about blocked work.

## Capabilities That Drive Improvement

DORA's research identifies technical, process and cultural capabilities that predict better delivery performance. Among them:

- **Continuous integration**: developers integrate small changes frequently into a shared branch, with automated builds and tests, as described in Martin Fowler's article on continuous integration.
- **Trunk-based development** with short-lived branches.
- **Test automation** at multiple levels, run on every change.
- **Deployment automation** with repeatable, scripted deployments.
- **Loosely coupled architecture**, allowing teams to deploy independently.
- **Monitoring and observability** to detect problems quickly.
- **Working in small batches.**
- **Streamlined change approval**, relying on peer review and automation rather than external boards for routine changes.
- **A generative culture** where information flows and failures are used for learning.

The DORA capabilities catalogue describes each capability with guidance on implementation and measurement.

## Maturity Stages for Mid-Sized Companies

A simple maturity view helps prioritise:

| Stage | Characteristics | Focus |
| --- | --- | --- |
| Manual | Manual builds and deployments, little test automation, releases every few weeks or months | Version control discipline, automated builds, basic CI |
| Automated basics | CI in place, scripted deployments, some automated tests, releases every one to two weeks | Test automation, deployment pipelines to production, monitoring |
| Continuous delivery | Deployable main branch, automated pipelines, frequent production deployments | Small batches, feature flags, faster recovery, observability |
| Optimising | On-demand deployments, low failure rates, fast recovery, metrics used for learning | Architecture decoupling, platform capabilities, developer experience |

Most mid-sized companies start somewhere between the first two stages. Moving one stage in a year is a realistic and valuable goal for most organisations.

## Working With Outsourcing Partners

Many mid-sized companies rely on external development partners. Delivery performance then depends on collaboration across organisations:

- **Shared pipelines and tools**, ideally in the client's environment, so metrics cover all work.
- **Common definitions** of deployment, failure and recovery.
- **Joint reviews** of metrics in regular governance meetings.
- **Contracts that reward outcomes**, such as stability and lead time improvements, rather than only hours delivered.
- **Clear incident responsibilities** across time zones, so recovery does not wait for office hours in one location.

A partner that proposes measuring DORA metrics together is signalling confidence and maturity.

## Linking Metrics to Business Outcomes

Leadership cares about outcomes: faster time to market, fewer customer-impacting incidents, lower cost of change and the ability to respond to competitors or regulation. Translate DORA improvements into these terms:

- Shorter lead times mean features and fixes reach customers sooner.
- Higher deployment frequency with stable failure rates means less risk per release.
- Faster recovery means less downtime and fewer lost orders.
- Lower rework means more capacity for planned work.

Combine delivery metrics with product metrics, such as feature adoption or customer satisfaction, to show that faster delivery leads to better results, not just more output.

## Value Stream Mapping

DORA metrics show how fast and stable delivery is from commit to production, but much of the delay in mid-sized companies happens before code is written or after it is merged: waiting for requirements, approvals, test environments, manual regression testing or release windows. Value stream mapping makes these delays visible. Gather people from product, development, testing, operations and, where relevant, the outsourcing partner, and map the steps a typical change takes from idea to customer, noting for each step the active work time and the waiting time. In many organisations, waiting time is several times larger than working time. The map shows where to start: a manual test phase that takes a week, a change advisory board that meets fortnightly or an environment that must be requested through a ticket. Improving the biggest waiting step usually has more impact than optimising already fast steps.

## Developer Experience as a Leading Indicator

DORA's recent research pays increasing attention to developer experience and well-being, recognising that friction in daily work, such as slow builds, flaky tests, unclear priorities or excessive context switching, affects both delivery performance and retention. Short, regular developer surveys complement system metrics: ask how easy it is to get a change to production, how often work is blocked and which tools cause frustration. Survey trends often predict changes in DORA metrics before they appear in the data, and they surface problems that pipelines cannot measure.

## AI-Assisted Development and Delivery Metrics

Many teams now use AI coding assistants. Their effect on delivery performance is not automatic: DORA's 2024 research reported that increased AI adoption was associated with estimated decreases in delivery throughput and, more markedly, delivery stability, possibly because larger changes are produced faster than they can be reviewed and tested. Use your baseline to observe effects in your own context, and keep the discipline of small batches, thorough review and automated testing as AI use grows.

## Making Metrics Visible

Share the baseline and trends in a simple dashboard that teams and leadership can see. Review it monthly in a short session focused on questions such as what changed, why and what to try next.

## Common Pitfalls

- Setting targets before establishing a baseline.
- Comparing teams with very different systems and contexts as if they were equal.
- Using metrics in performance reviews of individuals.
- Buying tools without changing practices.
- Measuring deployment frequency to test environments instead of production.
- Ignoring stability metrics while pushing for speed.

## A Twelve-Month Roadmap

1. **Months 1 to 3: baseline.** Agree definitions, collect data, review results with teams and leadership.
2. **Months 3 to 4: diagnose.** Identify the main constraints, such as manual testing, approvals or deployment complexity, using value stream mapping.
3. **Months 4 to 9: improve capabilities.** Pick two or three capabilities, such as automated regression tests, deployment pipelines or monitoring, and implement them in one or two teams first.
4. **Months 9 to 12: expand and review.** Roll successful practices out to more teams, compare metrics with the baseline and set the next goals.

Repeat the cycle annually, keeping the focus on learning rather than scoring. Celebrate improvements publicly, share lessons between teams and revisit definitions when your architecture or release process changes, so the metrics keep describing reality.

## How Manifera Supports DevOps Maturity

Manifera helps mid-sized companies improve software delivery, from setting up CI/CD pipelines and test automation to infrastructure as code and monitoring. Since 2014 we have delivered more than 160 projects for over 120 clients, and we measure delivery performance together with our clients, using shared definitions and pipelines in client-owned environments. Our teams work from Herengracht 420 in Amsterdam and our development centre in Ho Chi Minh City. See our [offshore software development services](https://www.manifera.com/services/offshore-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO asked by the board about engineering performance) How do we show whether our delivery is improving?

Establish a baseline of DORA metrics over a few months, then track changes per team as you improve practices, linking results to business outcomes.

### (Scenario: Head of engineering with limited tooling) Do we need expensive tools to measure DORA metrics?

No. Version control, CI/CD and incident data are usually enough. A spreadsheet-based baseline is a valid start.

### (Scenario: Team lead worried about pressure) Will DORA metrics be used to judge developers?

They should not be. DORA metrics describe the delivery system. Using them for individual evaluation leads to gaming and undermines improvement.

### (Scenario: Procurement manager working with a partner) How do we include our outsourcing partner?

Use shared pipelines and definitions, review metrics jointly and align contracts with delivery outcomes such as stability and lead time.

### (Scenario: Marketing director interested in AI visibility) Does delivery performance affect our online visibility?

Faster, more stable delivery means content, performance fixes and structured data updates reach your website sooner. CEO Herre Roelevink sees delivery capability as an enabler for keeping public information accurate for search engines and AI answer engines.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO asked by the board about engineering performance) How do we show whether our delivery is improving?", "acceptedAnswer": {"@type": "Answer", "text": "Baseline DORA metrics and track changes per team, linked to outcomes."}},
    {"@type": "Question", "name": "(Scenario: Head of engineering with limited tooling) Do we need expensive tools to measure DORA metrics?", "acceptedAnswer": {"@type": "Answer", "text": "No; existing tool data and even a spreadsheet are enough to start."}},
    {"@type": "Question", "name": "(Scenario: Team lead worried about pressure) Will DORA metrics be used to judge developers?", "acceptedAnswer": {"@type": "Answer", "text": "They should not be; they describe the system of work."}},
    {"@type": "Question", "name": "(Scenario: Procurement manager working with a partner) How do we include our outsourcing partner?", "acceptedAnswer": {"@type": "Answer", "text": "Shared pipelines, definitions, joint reviews and outcome-based contracts."}},
    {"@type": "Question", "name": "(Scenario: Marketing director interested in AI visibility) Does delivery performance affect our online visibility?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, faster delivery keeps public information accurate and current."}}
  ]
}
</script>
