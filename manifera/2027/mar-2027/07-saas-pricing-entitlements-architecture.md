---
title: "SaaS Pricing and Entitlements Architecture: Plans, Limits, Usage Metering and Feature Gating Without Code Chaos"
keywords: "saas entitlements architecture, feature gating saas, pricing plans implementation, usage limits saas, saas packaging engineering"
buyer_stage: "Consideration"
target_persona: "CTO / Head of Product of a SaaS company"
---

# SaaS Pricing and Entitlements Architecture: Plans, Limits, Usage Metering and Feature Gating Without Code Chaos

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "SaaS Pricing and Entitlements Architecture: Plans, Limits, Usage Metering and Feature Gating Without Code Chaos",
  "description": "A technical and product guide to SaaS entitlements: why plan names in code break pricing agility, the entitlement model (features, limits, quotas, add-ons), the relationship with billing and feature flags, architecture of an entitlement service, enforcing limits, usage metering, trials and grandfathering, enterprise contracts and overrides, multi-tenant considerations, user experience of upgrades, testing, migration from hard-coded plans, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-04",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/saas-pricing-entitlements-architecture"},
  "about": [{"@type": "Thing", "name": "SaaS entitlements"}, {"@type": "Thing", "name": "SaaS pricing"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Stripe: Billing", "url": "https://docs.stripe.com/billing"},
    {"@type": "CreativeWork", "name": "OpenMeter", "url": "https://openmeter.io/"},
    {"@type": "CreativeWork", "name": "Martin Fowler: Feature Toggle", "url": "https://martinfowler.com/bliki/FeatureToggle.html"},
    {"@type": "CreativeWork", "name": "OpenFeature", "url": "https://openfeature.dev/"},
    {"@type": "CreativeWork", "name": "Microsoft Learn: Architect multitenant solutions on Azure", "url": "https://learn.microsoft.com/en-us/azure/architecture/guide/multitenant/overview"},
    {"@type": "CreativeWork", "name": "AWS Well-Architected SaaS Lens", "url": "https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/saas-lens.html"}
  ]
}
</script>

The pricing team proposes a new plan between Professional and Enterprise. It should include single sign-on, a higher project limit and the advanced reporting module, but not the audit log. Engineering estimates six weeks. The reason: across the codebase there are hundreds of checks like "if plan equals enterprise", in the backend, the frontend, the mobile app, background jobs and email templates. Some limits are hard-coded, some live in configuration files, some in the database. Nobody is sure which customers have special arrangements negotiated by sales. A pricing change that should take a meeting takes a quarter.

Entitlements are the rules that determine what each customer may use: which features, how many seats, how much storage, how many API calls. In many SaaS products they grow organically and become one of the biggest obstacles to commercial agility. A deliberate entitlements architecture separates what customers buy from what the product checks, so pricing and packaging can evolve without code changes. This guide explains how to design it.

## Key Takeaways

- **Never check plan names in product code.** Check capabilities and limits.
- **Model entitlements explicitly**: features, numeric limits, quotas over time and add-ons.
- **Billing determines what customers bought; entitlements determine what the product allows.** Keep them connected but separate.
- **Feature flags and entitlements are different tools**: flags control rollout, entitlements control commercial access.
- **Centralise entitlement decisions** in a service or module with fast, cached evaluation.
- **Support overrides** for enterprise contracts, trials, promotions and grandfathered customers.
- **Design the upgrade experience**, because limits are also sales moments.

## Why Plan Names in Code Break Agility

Code that checks plan names couples the product to today's price list. Every pricing change then requires a code change, testing and a release. Typical problems:

- **New plans** require touching many code paths.
- **Custom deals** require code exceptions or manual database edits.
- **Inconsistent enforcement**: a limit enforced in the API but not in the import job.
- **Hard-to-answer questions**: what exactly does this customer have access to?
- **Grandfathering** of old plans accumulates special cases.

The fix is an abstraction layer: the product asks "does this tenant have the advanced reporting capability?" or "how many projects may this tenant create?", and an entitlements component answers based on plans, add-ons and overrides.

## The Entitlement Model

| Type | Description | Examples |
| --- | --- | --- |
| Boolean feature | Capability on or off | Single sign-on, audit log, API access |
| Numeric limit | Maximum quantity at a time | Seats, projects, storage, environments |
| Quota over time | Allowance per period | API calls per month, AI credits per month |
| Tiered capability | Levels of a capability | Basic, advanced or premium reporting |
| Add-on | Purchasable extension of a plan | Extra storage pack, premium support |
| Configuration value | Plan-dependent setting | Data retention period, support response time |

Plans become bundles of entitlements with values. Add-ons add or modify entitlements. Overrides adjust them for specific customers. The product only ever sees the resolved entitlement set per tenant.

## Billing, Entitlements and Feature Flags

Three related but distinct concepts:

- **Billing**, through platforms such as Stripe Billing, knows what the customer pays for: products, prices, subscriptions and invoices.
- **Entitlements** translate purchases into capabilities and limits the product enforces.
- **Feature flags**, as described in Martin Fowler's overview of feature toggles and standardised by OpenFeature, control technical rollout: enabling a new feature for a percentage of users, kill switches, experiments.

A new feature may be behind a release flag during rollout and, once released, gated by an entitlement for certain plans. Mixing the two leads to commercial access depending on temporary rollout flags, or to rollout flags that live forever because they double as pricing gates.

## Architecture of an Entitlement Service

A typical design:

- **Catalogue**: definitions of entitlements, plans, add-ons and their values, managed by product and pricing teams, versioned.
- **Assignments**: which plan and add-ons each tenant has, synchronised from billing events.
- **Overrides**: customer-specific adjustments with reason, owner and expiry.
- **Resolution**: computes the effective entitlements per tenant from plan, add-ons and overrides.
- **Evaluation API and SDKs**: fast checks for features and limits, used by backend services, frontends and jobs.
- **Caching**: entitlement sets cached close to the application, invalidated on changes.
- **Audit log**: who changed what, when and why.

The entitlement service should be highly available and fast, because it sits on many request paths. Local caching with event-driven invalidation keeps latency low.

## Enforcing Limits

Limits need careful enforcement:

- **Check at creation**: creating a project checks the project limit atomically, to avoid races where two requests exceed it simultaneously.
- **Decide behaviour at the limit**: block, allow temporary overage, warn or offer upgrade.
- **Handle downgrades**: what happens when a customer with fifteen projects moves to a plan allowing ten? Common approaches are read-only access to excess items or a grace period.
- **Enforce consistently** across all entry points: user interface, API, imports, integrations and background jobs.
- **Soft and hard limits**: warnings at a threshold, enforcement at the maximum.

## Usage Metering and Quotas

Quotas over time, such as API calls or AI credits, require metering:

- **Emit usage events** with unique identifiers at the point of consumption.
- **Aggregate** per tenant and period, with near real-time counters for enforcement.
- **Separate enforcement counters from billing records**: enforcement needs speed, billing needs accuracy and auditability; reconcile them.
- **Show usage** to customers in the product, with alerts at thresholds.

Metering platforms such as the open-source OpenMeter can handle ingestion and aggregation for both enforcement and billing.

## Trials, Promotions and Grandfathering

- **Trials** grant entitlements temporarily, with clear expiry and conversion paths.
- **Reverse trials** start users on a higher plan and downgrade after the trial, letting them experience premium features.
- **Promotions** grant extra entitlements for a period.
- **Grandfathering** keeps existing customers on old plan definitions; with versioned catalogues, old plans remain resolvable without special code.

## Enterprise Contracts and Overrides

Enterprise deals often include custom terms: higher limits, specific features, custom retention, dedicated support. Represent these as overrides with structured fields, linked to the contract and with an expiry date matching the contract term. Give sales operations a controlled interface for overrides with approval for significant deviations, instead of developer database edits. Review active overrides each quarter: many were created for a deal or an escalation and outlive their purpose, quietly giving customers capabilities nobody is paying for. An overview of overrides by type, value and expiry date, shared with sales and finance, keeps them under control and often reveals packaging gaps, because frequent identical overrides suggest that a standard plan or add-on is missing.

## Multi-Tenant Considerations

In multi-tenant SaaS, entitlements apply per tenant, and sometimes per workspace or sub-account. Microsoft's multitenant architecture guidance and the AWS SaaS Lens both discuss tiering, where different tenant tiers receive different capabilities, performance or isolation. Entitlements can extend beyond features to infrastructure: premium tenants may get higher rate limits, more compute or dedicated resources. Connect entitlements to rate limiting and resource allocation so tiers are enforced consistently across the stack.

## The Upgrade Experience

Limits and gated features are sales moments:

- **Explain clearly** why an action is not available and what plan or add-on enables it.
- **Offer self-service upgrades** where appropriate, with immediate effect.
- **Show previews** of locked features to create interest without frustration.
- **Notify administrators** rather than end users where only admins can buy.
- **Track** which limits and features trigger upgrades, informing pricing decisions.
- **Avoid dark patterns**: be honest about what users get and never block access to their own data to force an upgrade.

## Communicating Entitlement Changes to Customers

When packaging changes, existing customers need clarity. Decide whether they keep their current entitlements, gain new capabilities automatically or must choose a new plan, and communicate the decision in advance with specifics: which features change, from when and what it means for their bill. In-app messages for administrators, release notes and updated plan comparison pages should all say the same thing. Avoid silently removing capabilities from existing customers; even small reductions damage trust and generate support tickets. A versioned catalogue makes it possible to keep existing customers on their current definitions while new customers receive the new packaging, giving commercial teams time to migrate accounts deliberately.

## Frontend and API Consistency

Frontends need entitlement information to show or hide features, but the backend must enforce them. Provide an endpoint or SDK that returns the effective entitlements for the current user and tenant, used for display, and enforce every check again on the server. For public APIs, return clear error codes when an entitlement blocks a request, so integrators understand what is needed.

## Governance: Who Owns Pricing and Packaging

Entitlements sit between product management, pricing, sales, finance and engineering, and each group has a stake. Product management defines which capabilities exist and how they evolve. Pricing or revenue teams decide which capabilities go into which plans and at what price. Sales operations manage contract overrides within agreed boundaries. Finance needs every entitlement change to match what is billed and recognised. Engineering owns the service and its reliability. Make these responsibilities explicit, with a lightweight change process for the catalogue: proposals reviewed by product and finance, tested in a staging environment against representative tenants and published with a version number. A clear owner for the catalogue prevents both chaos and bottlenecks.

## Observability and Analytics

Entitlement data is commercial intelligence. Track how often each limit is reached, which gated features users try to access, how many upgrade prompts lead to purchases, which overrides exist and when they expire, and where customers consistently use far less than they pay for, which may predict churn. Feed these signals into product analytics and customer success tools. Operationally, monitor the entitlement service itself: evaluation latency, cache hit rates, synchronisation delays from billing and errors. A delay between a payment and the corresponding entitlement update frustrates customers who just upgraded and should trigger an alert.

## Packaging Strategy Meets Architecture

Architecture should enable pricing strategies rather than constrain them. Common strategies include good-better-best tiers, usage-based components, per-seat pricing with role-based seat types, modular add-ons and industry-specific editions. Each places different demands on entitlements: seat types require counting users by role, editions may enable different sets of modules and usage pricing needs metering. Before committing to a strategy, check with engineering whether the entitlement model can express it; ideally, the answer is yes without code changes. Conversely, engineering should avoid hard-coding assumptions such as "plans are strictly ordered", because packaging often becomes more modular as products mature.

## Partners, Resellers and Multi-Level Accounts

Some SaaS products are sold through partners or used by organisations with many sub-accounts, such as a franchise with many locations or an agency managing many client workspaces. Entitlements may then be purchased at one level and distributed to others: a parent organisation buys a pool of seats or credits and allocates them to sub-accounts. Model allocation explicitly, with rules for how pools are shared, what happens when they run out and who can reassign them. Partners may also need to configure entitlements for their own customers within limits set by the vendor. Designing for these hierarchies early avoids painful rework when the first large partner deal arrives.

## Performance and Reliability

Because entitlement checks run on many requests, design for speed and resilience. Resolve the full entitlement set per tenant once and cache it in the application or at the edge, invalidated through events when assignments or the catalogue change. Make evaluation local and in-memory where possible, avoiding network calls per check. Define safe fallback behaviour if the service is temporarily unavailable, typically using the last known entitlements rather than blocking all access. Load test the service with realistic tenant counts and request rates, because an entitlement outage effectively becomes a product outage.

## Testing Entitlements

- **Catalogue tests**: each plan resolves to the expected entitlement set.
- **Enforcement tests**: limits block at the right moment across all entry points.
- **Upgrade and downgrade scenarios**, including behaviour of excess items.
- **Override and expiry tests.**
- **Contract tests** between billing events and entitlement assignments.
- **Performance tests** of entitlement evaluation under load, with realistic numbers of tenants and checks per request.

## Migrating From Hard-Coded Plans

1. **Inventory all plan checks and limits** in the codebase, including frontends, jobs and email templates.
2. **Define the entitlement catalogue** that reproduces current behaviour.
3. **Build the entitlement service** with resolution and evaluation.
4. **Replace checks gradually**, starting with the most common ones, verifying behaviour with tests.
5. **Synchronise assignments** from billing.
6. **Move custom deals** into overrides.
7. **Remove plan-name checks** and add linting rules that prevent new ones.

## A Worked Example: Adding a Plan in a Day

Return to the SaaS company from the introduction. After migrating to an entitlement service, the pricing team defines the new plan in the catalogue: single sign-on enabled, project limit set to the new value, advanced reporting at the professional level, audit log disabled. They link it to a new price in the billing platform. When a customer subscribes, a billing webhook assigns the plan in the entitlement service, the cache is invalidated and the product immediately reflects the new capabilities, because every check asks for capabilities rather than plan names. Two enterprise customers who negotiated extra projects receive overrides with contract end dates. The launch takes a day of configuration and testing instead of six weeks of development. Upgrade prompts at the project limit become a measurable source of expansion revenue.

## Common Mistakes

- Plan-name checks scattered through the code.
- Using feature flags as permanent pricing gates.
- Limits enforced in the user interface but not in APIs and imports.
- Manual database edits for custom deals.
- No defined behaviour for downgrades.
- Entitlement checks calling a remote service on every request without caching.
- No audit trail for entitlement changes.
- Assuming plans are strictly ordered tiers, which breaks modular packaging later.
- Ignoring parent and sub-account structures until the first large partner deal.
- Blocking all access when the entitlement service is briefly unavailable.

Entitlements are where pricing strategy becomes product behaviour. A clean model, a fast central service and clear ownership let commercial teams experiment and sell creatively, while engineers focus on building capabilities instead of rewriting plan checks.

## Security and Abuse Considerations

Entitlements are also a security boundary. Users may try to access gated features by calling APIs directly, manipulating client-side checks or creating many trial accounts to bypass limits. Enforce every entitlement on the server, rate limit trial sign-ups and detect patterns such as many trials from the same organisation or payment method. Protect the admin interfaces for overrides with strong authentication, approvals for high-value changes and audit logs, because an unauthorised override is effectively free product. Include entitlement enforcement in penetration test scopes, with test accounts on different plans, so testers can verify that lower-tier users cannot reach premium capabilities.

## How Manifera Builds Entitlement Systems

Manifera designs entitlement architectures for SaaS products: entitlement catalogues, services with fast cached evaluation, billing synchronisation with Stripe or Mollie, metering for quotas, enterprise overrides with approval flows and migration away from hard-coded plans, all covered by automated tests. Our engineers in Ho Chi Minh City build and maintain these systems, while our Amsterdam office at Herengracht 420 works with your product and pricing teams. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Head of product) Why does every pricing change take months?

Usually because plan names and limits are hard-coded across the product. An entitlements layer lets the product check capabilities, so pricing changes become configuration.

### (Scenario: CTO) Are entitlements the same as feature flags?

No. Feature flags control technical rollout and experiments; entitlements control what customers have commercially. Use both, but keep them separate.

### (Scenario: Engineering manager) How do we enforce usage quotas reliably?

Meter usage events with unique identifiers, maintain fast counters for enforcement, reconcile with billing records and enforce limits consistently in all entry points.

### (Scenario: Sales operations) How do we handle custom enterprise terms?

As structured overrides linked to contracts, with expiry dates and approvals, managed through an admin interface rather than code or database edits.

### (Scenario: Marketing manager) Can entitlements support product-led growth?

Yes. Trials, reverse trials, clear upgrade prompts and usage visibility turn limits into growth moments. CEO Herre Roelevink advises keeping public plan comparison pages consistent with actual entitlements, because buyers and AI assistants rely on them when comparing products.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Head of product) Why does every pricing change take months?", "acceptedAnswer": {"@type": "Answer", "text": "Plan names are hard-coded; an entitlements layer makes pricing configurable."}},
    {"@type": "Question", "name": "(Scenario: CTO) Are entitlements the same as feature flags?", "acceptedAnswer": {"@type": "Answer", "text": "No; flags control rollout, entitlements control commercial access."}},
    {"@type": "Question", "name": "(Scenario: Engineering manager) How do we enforce usage quotas reliably?", "acceptedAnswer": {"@type": "Answer", "text": "Meter events, use fast counters, reconcile with billing and enforce everywhere."}},
    {"@type": "Question", "name": "(Scenario: Sales operations) How do we handle custom enterprise terms?", "acceptedAnswer": {"@type": "Answer", "text": "As structured overrides with expiry and approvals."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager) Can entitlements support product-led growth?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, through trials, upgrade prompts and usage visibility."}}
  ]
}
</script>
