---
title: "Feature Flags and Progressive Delivery: Releasing Safely to Real Users in Small Steps"
keywords: "feature flags progressive delivery, feature toggle management, canary releases, openfeature standard, trunk based development feature flags"
buyer_stage: "Consideration"
target_persona: "Engineering Manager / CTO"
---

# Feature Flags and Progressive Delivery: Releasing Safely to Real Users in Small Steps

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Feature Flags and Progressive Delivery: Releasing Safely to Real Users in Small Steps",
  "description": "A practical guide to feature flags and progressive delivery: separating deployment from release, types of feature toggles, rollout strategies (internal, percentage, segments, canary), architecture and flag evaluation, the OpenFeature standard, build or buy, flag lifecycle and technical debt, testing with flags, observability and automated rollback, B2B tenant rollouts, governance, security and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-24",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/feature-flags-progressive-delivery"},
  "about": [{"@type": "Thing", "name": "Feature flags"}, {"@type": "Thing", "name": "Progressive delivery"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Martin Fowler (Pete Hodgson): Feature Toggles", "url": "https://martinfowler.com/articles/feature-toggles.html"},
    {"@type": "CreativeWork", "name": "OpenFeature", "url": "https://openfeature.dev/"},
    {"@type": "CreativeWork", "name": "OpenFeature: Introduction", "url": "https://openfeature.dev/docs/reference/intro"},
    {"@type": "CreativeWork", "name": "Unleash documentation", "url": "https://docs.getunleash.io/"},
    {"@type": "CreativeWork", "name": "DORA", "url": "https://dora.dev/"},
    {"@type": "CreativeWork", "name": "Google SRE Book: Service Level Objectives", "url": "https://sre.google/sre-book/service-level-objectives/"}
  ]
}
</script>

Friday afternoon used to be the most dangerous time to release software. A release meant switching all users to new code at once, and if something went wrong, rolling back meant another risky deployment, often late at night. Many teams responded by releasing less often, bundling more changes into each release, which made every release riskier still.

Feature flags break this cycle. By wrapping new functionality in a switch that can be turned on and off at runtime, teams deploy code continuously while deciding separately when, and for whom, a feature becomes visible. Combined with progressive delivery, releasing first to internal users, then to a small percentage of customers, then to everyone, while watching metrics at every step, feature flags turn releases from big events into routine, reversible decisions. This guide explains how to use them well, and how to avoid the technical debt that unmanaged flags create.

## Key Takeaways

- **Feature flags separate deployment from release**, allowing code to reach production safely before users see it.
- **Different flag types serve different purposes**: release, experiment, operational and permission toggles.
- **Progressive delivery** releases changes gradually with monitoring and fast rollback.
- **OpenFeature** provides a vendor-neutral standard API for flag evaluation.
- **Flags are temporary for release purposes**; remove them after rollout or they become technical debt.
- **Observability is essential**: every rollout step should be judged by error rates, performance and business metrics.
- **Governance** keeps flags understandable: owners, naming, expiry and audit trails.

## Deployment Is Not Release

Deployment puts new code into production. Release makes functionality available to users. Separating them allows:

- **Continuous integration** of incomplete work behind flags, avoiding long-lived branches.
- **Testing in production** with internal users before customers see changes.
- **Gradual exposure**, limiting the impact of problems.
- **Instant rollback** by switching a flag off, without redeploying.
- **Business-driven launch timing**, coordinated with marketing or customer communication.

Research from the DORA programme has consistently associated practices such as small batch sizes, trunk-based development and continuous delivery with better software delivery performance. Feature flags are one of the enabling techniques.

## Types of Feature Toggles

Pete Hodgson's article "Feature Toggles" on Martin Fowler's site distinguishes categories with different lifespans and dynamics:

| Type | Purpose | Lifespan | Who controls |
| --- | --- | --- | --- |
| Release toggles | Hide incomplete or unreleased features | Short, days to weeks | Engineering, product |
| Experiment toggles | A/B tests and multivariate experiments | Weeks | Product, data |
| Ops toggles | Kill switches, degrade expensive features under load | Long-lived, but rarely changed | Operations |
| Permission toggles | Enable features per customer, plan or user group | Long-lived | Product, sales |

Treat them differently. Release toggles should be removed soon after rollout. Permission toggles are part of the product and belong in entitlement systems or configuration, not in a flag tool used for experiments.

## Rollout Strategies

Progressive delivery uses flags and deployment techniques to expose changes gradually:

1. **Internal users**: employees or a test tenant see the feature first.
2. **Beta customers**: selected customers who opted in.
3. **Percentage rollout**: a small share of users, increasing step by step, with consistent assignment so each user has a stable experience.
4. **Segment-based rollout**: by country, plan, platform or device.
5. **Full release.**
6. **Cleanup**: remove the flag and old code paths.

At infrastructure level, canary deployments route a small share of traffic to a new version of a service, while blue-green deployments switch traffic between two environments. Flags complement these by controlling functionality within a version.

## Architecture and Flag Evaluation

Flags must be evaluated quickly and reliably:

- **Server-side evaluation** in backend services, with flag configurations cached locally and updated through streaming or polling.
- **Client-side evaluation** in web and mobile apps, with care to avoid exposing sensitive targeting rules and to handle offline states.
- **Evaluation context**: user ID, tenant, plan, country, app version and other attributes used for targeting.
- **Defaults**: safe default values when the flag service is unavailable.
- **Consistency**: the same user should get the same variation across services during a rollout.

Design flag checks at clear decision points, ideally once per request or screen, rather than scattering checks throughout the code.

## OpenFeature: A Vendor-Neutral Standard

OpenFeature, a Cloud Native Computing Foundation project, defines a standard API and SDKs for feature flag evaluation, as its documentation describes. Applications use the OpenFeature API, while a provider connects to the actual flag management system, whether a commercial platform, an open-source tool or an in-house service. Benefits:

- **Avoid lock-in**: switch flag vendors by changing providers, not application code.
- **Consistent semantics** across languages and services.
- **Hooks** for logging, metrics and validation.

For organisations with several services and languages, adopting OpenFeature from the start keeps options open.

## Build or Buy?

| Option | Fits when |
| --- | --- |
| Commercial flag platform | Many teams, advanced targeting, experiments, audit and governance needed |
| Open-source flag system (self-hosted) | Control over data and hosting, moderate needs |
| Simple in-house configuration | Few flags, few services, basic on and off switches |

Open-source options such as Unleash and Flagsmith can be self-hosted in EU regions, which matters when evaluation context includes personal data. Commercial platforms add experimentation, analytics and governance features. Building your own advanced system is rarely worth it beyond simple cases.

## Flag Lifecycle and Technical Debt

Every flag adds branches to code and combinations to test. Unremoved flags accumulate:

- **Dead code paths** that nobody tests.
- **Confusing behaviour** when old flags interact.
- **Risk** of accidentally switching old flags.

Manage the lifecycle:

- **Create flags with an owner, purpose and expected removal date.**
- **Track flags in the backlog**, with cleanup tasks created at flag creation.
- **Alert on stale flags** that have been fully on or off for a defined period.
- **Remove code and configuration** together.
- **Limit the number of active release flags** per team.

## Testing With Flags

Flags multiply the states your system can be in. Practical testing:

- **Test both states** of each active release flag in automated tests.
- **Test the default state** used when the flag service is unavailable.
- **Avoid testing all combinations**; instead, keep flags independent and short-lived.
- **Use flag overrides in test environments** to set specific states deterministically.
- **Include flags in end-to-end tests** for critical journeys during rollout.

## Observability and Automated Rollback

Progressive delivery depends on knowing whether a change is healthy:

- **Tag metrics, logs and traces with flag variations**, so you can compare error rates and latency between users with and without the feature.
- **Define guardrail metrics**: errors, latency, conversion, key business events.
- **Use service level objectives**, as described in the Google SRE book, to define acceptable behaviour.
- **Automate rollback**: if guardrail metrics degrade beyond thresholds, switch the flag off or halt the rollout automatically.
- **Record flag changes** as events in monitoring dashboards, so incidents can be correlated with changes.

## Feature Flags in B2B and SaaS

B2B products have specific needs:

- **Tenant-level rollouts**: enable features per customer account, starting with friendly customers.
- **Customer communication**: some enterprise customers require notice before changes; flags let you schedule visibility per tenant.
- **Plan-based features**: permission toggles tied to subscription plans, managed in the entitlement system.
- **Regulated customers**: some may require features to remain disabled until validated.

Design targeting around tenants and plans from the start.

## Governance and Security

- **Access control**: who can change which flags in which environments.
- **Approvals** for changes to production flags affecting many users.
- **Audit logs** of all flag changes, with who, when and why.
- **Naming conventions** that make purpose and owner clear.
- **Protect sensitive targeting data**, especially in client-side flags.
- **Avoid using flags for security controls**; authorisation belongs in code and policy, not in toggles that can be switched accidentally.

## Database Changes Behind Flags

Feature flags hide code paths, but database schemas cannot be toggled. When a new feature needs schema changes, use the expand and contract pattern: first add new columns or tables in a backward-compatible way, deploy code that writes to both old and new structures, migrate existing data, switch reads to the new structure behind a flag, and only after full rollout remove the old structures. This keeps rollback possible at every step, because the old code path still finds the data it expects. Coordinate flag removal with the contract step, so the cleanup of code and schema happens together.

## Experimentation Done Right

Experiment toggles enable A/B tests: showing variations to different users and measuring which performs better. Good experiments start with a clear hypothesis and a primary metric defined in advance, run long enough to reach a meaningful sample, avoid peeking at results and stopping early when a difference looks promising, and check guardrail metrics such as errors and support tickets alongside the target metric. Experiments in B2B products often have small samples, because there are fewer customers; in such cases, qualitative feedback from pilot customers may be more informative than statistical tests. Keep experiments and release rollouts conceptually separate: a rollout asks whether a change is safe, an experiment asks whether it is better.

## Performance and Reliability of Flag Evaluation

Flag checks run on hot paths, sometimes many times per request. Evaluate flags from a local cache rather than calling a remote service for each check, stream configuration updates to services so changes propagate in seconds, and make sure a failure of the flag service never takes the application down: services must continue with the last known configuration or safe defaults. For client-side flags, bootstrap the initial configuration with the page or app start to avoid flickering between variations. Measure the latency added by flag evaluation and the freshness of configuration in each service.

## Change Management in Regulated Environments

Organisations with formal change management, for example in finance or healthcare, sometimes worry that flags bypass change control because behaviour can change without a deployment. The opposite can be true: flag changes can be subject to approvals, recorded in audit logs with reasons and linked to change tickets, which gives more precise control than large releases. Agree with risk and compliance teams which flag changes count as standard changes, which require approval and how evidence is retained. Separating deployment from release often makes change management easier, because each change is smaller and reversible.

## From Release Trains to Continuous Delivery

Introducing flags is as much an organisational change as a technical one. Teams used to release trains need to learn trunk-based development, small pull requests and incremental delivery of features behind flags. Product managers gain control over launch timing and rollout pace, and support teams need to know which customers see which features. Start with one team and one feature, document the workflow and share the results; once teams experience calm, reversible releases, adoption usually spreads on its own.

## Mobile and Desktop Applications

Apps installed on devices cannot be updated instantly, making flags particularly valuable:

- **Ship features dark** in app releases and enable them remotely.
- **Kill switches** for features causing crashes, until a fix is published.
- **Version-aware targeting**, enabling features only for app versions that support them.
- **Offline defaults**, so the app behaves sensibly without network access.

## A Worked Example: A New Checkout in a B2B Portal

A wholesaler rebuilds the checkout of its B2B portal to support split deliveries and purchase order references. The new checkout is developed on the main branch behind a release flag, deployed to production weeks before launch and switched on first for employees using a test customer account. After internal testing, the flag is enabled for five friendly customers who agreed to try it, then for ten percent of customer accounts, chosen consistently so each account always sees the same checkout. Dashboards compare order completion rate, checkout errors, average time to order and support tickets between accounts with and without the new checkout. At twenty-five percent, the error rate for one payment method rises; the flag is switched off for affected accounts within minutes, the bug is fixed and the rollout resumes the next day. After full rollout and two stable weeks, the flag and the old checkout code are removed in a cleanup task that was created on the same day as the flag.

## Support and Customer Success Visibility

When different customers see different versions of the product, support teams must know who sees what. Expose flag states per customer or user in internal admin tools, so a support agent can see immediately whether a reported issue relates to a feature in rollout. Include flag information in error reports and session data. Customer success managers benefit from a calendar of upcoming rollouts per customer, especially for enterprise accounts that expect advance notice. Without this visibility, progressive delivery confuses the people who talk to customers every day. A short internal release note for each rollout stage, sent automatically when a flag changes, keeps everyone aligned.

## Metrics for the Practice Itself

To know whether progressive delivery is working, track deployment frequency and change failure rate, the time from merge to release, the number of rollbacks performed by switching flags instead of redeploying, the share of releases that went through staged rollouts, the number of active flags per team and the average age of release flags. Rising deployment frequency with stable or falling failure rates is the sign of a healthy practice; a growing number of old flags is the earliest sign of debt.

## Flags in Microservice Architectures

When a feature spans several services, flag evaluation must be consistent across them. A user who sees the new checkout in the frontend must also hit the new pricing logic in the backend, or the experience breaks. Pass the evaluation context, such as user and tenant identifiers, through service calls, evaluate the same flag in each service from the same configuration source and avoid situations where a downstream service is switched on before the upstream service can handle its responses. For complex cross-service rollouts, document the order in which flags are enabled and disabled, and test the transition states as carefully as the final state.

## Common Mistakes

- Never removing release flags, accumulating dead code.
- Using one flag system for releases, experiments and customer entitlements without distinction.
- Scattering flag checks throughout the code.
- No safe defaults when the flag service is unavailable.
- Rolling out without metrics to compare variations.
- Using flags as security controls.
- Uncontrolled access to production flag changes.
- Changing database schemas in ways that make switching a flag off impossible.
- Hiding flag states from support teams, so customer issues are hard to diagnose.
- Running experiments without a hypothesis and a primary metric defined in advance.

Feature flags and progressive delivery make releasing boring, in the best sense of the word. With clear flag types, disciplined cleanup and metrics at every step, teams ship more often, recover faster and spend Friday afternoons on something other than nervous deployments.

## How Manifera Implements Progressive Delivery

Manifera builds continuous delivery pipelines with feature flags and progressive rollouts: trunk-based development, OpenFeature-based flag evaluation, open-source or commercial flag platforms hosted to match your data requirements, tenant-aware targeting for B2B products, observability tagged by variation and automated rollback. We also set up flag governance and cleanup routines, so flags remain an asset rather than debt. Our DevOps and development teams in Ho Chi Minh City implement and operate the setup, and our Amsterdam office at Herengracht 420 works with your product and release managers. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Engineering manager) Why use feature flags if we already have staging environments?

Staging cannot reproduce real users, data and traffic fully. Flags let you validate changes in production with limited exposure and roll back instantly, complementing staging tests.

### (Scenario: CTO concerned about complexity) Will feature flags make our code harder to maintain?

Only if flags are not managed. Give each flag an owner and removal date, remove release flags after rollout and keep the number of active flags small.

### (Scenario: Product manager of a SaaS) Can we enable features for specific customers?

Yes, with tenant-level targeting. For permanent plan-based differences, use entitlements in your product configuration rather than temporary release flags.

### (Scenario: Platform engineer) Should we adopt OpenFeature?

If you have several services or languages, or might change flag vendors, OpenFeature's vendor-neutral API reduces lock-in and standardises evaluation.

### (Scenario: Marketing manager planning a launch) Can marketing control when a feature goes live?

Yes. With code already deployed behind a flag, launch timing becomes a business decision. CEO Herre Roelevink recommends aligning feature launches with updated website content and documentation, so customers, search engines and AI assistants find accurate information the moment the feature appears.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Engineering manager) Why use feature flags if we already have staging environments?", "acceptedAnswer": {"@type": "Answer", "text": "Flags allow limited production exposure and instant rollback, complementing staging."}},
    {"@type": "Question", "name": "(Scenario: CTO concerned about complexity) Will feature flags make our code harder to maintain?", "acceptedAnswer": {"@type": "Answer", "text": "Only if unmanaged; give flags owners, removal dates and clean them up."}},
    {"@type": "Question", "name": "(Scenario: Product manager of a SaaS) Can we enable features for specific customers?", "acceptedAnswer": {"@type": "Answer", "text": "Yes with tenant targeting; use entitlements for permanent plan differences."}},
    {"@type": "Question", "name": "(Scenario: Platform engineer) Should we adopt OpenFeature?", "acceptedAnswer": {"@type": "Answer", "text": "Yes if you have several services or might switch vendors."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager planning a launch) Can marketing control when a feature goes live?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, launch timing becomes a business decision with flags."}}
  ]
}
</script>
