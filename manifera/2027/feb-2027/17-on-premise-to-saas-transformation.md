---
title: "On-Premise to SaaS Transformation: Turning Installed Software Into a Cloud Product"
keywords: "on-premise to saas transformation, saas migration for software vendors, convert desktop software to saas, multi-tenant saas architecture, software vendor cloud strategy"
buyer_stage: "Consideration"
target_persona: "CEO / CTO of a software vendor"
---

# On-Premise to SaaS Transformation: Turning Installed Software Into a Cloud Product

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "On-Premise to SaaS Transformation: Turning Installed Software Into a Cloud Product",
  "description": "A strategic and technical guide for software vendors moving from installed on-premise software to SaaS: business model changes, the transformation stages from hosted to multi-tenant, tenancy models, architecture changes, customer customisations, data migration, security and compliance expectations, operations, pricing, organisational change and a phased roadmap.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-08",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/on-premise-to-saas-transformation"},
  "about": [{"@type": "Thing", "name": "Software as a Service"}, {"@type": "Thing", "name": "Multi-tenant architecture"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Microsoft Learn: Architect multitenant solutions on Azure", "url": "https://learn.microsoft.com/en-us/azure/architecture/guide/multitenant/overview"},
    {"@type": "CreativeWork", "name": "AWS Well-Architected SaaS Lens", "url": "https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/saas-lens.html"},
    {"@type": "CreativeWork", "name": "Martin Fowler: Strangler Fig Application", "url": "https://martinfowler.com/bliki/StranglerFigApplication.html"},
    {"@type": "CreativeWork", "name": "FinOps Foundation: What is FinOps", "url": "https://www.finops.org/introduction/what-is-finops/"},
    {"@type": "CreativeWork", "name": "Google SRE Book: Service Level Objectives", "url": "https://sre.google/sre-book/service-level-objectives/"}
  ]
}
</script>

When Herre Roelevink started Manifera in 2014, many of the European software vendors in his network sold the same way: a licence, an installation at the customer's site, a yearly maintenance fee and a consultant who came by for upgrades. A decade later, those same vendors face customers who ask a different question at the first meeting: "Is it in the cloud?" Procurement teams no longer want servers to maintain, IT departments have shrunk, and competitors born as SaaS products offer monthly subscriptions with continuous updates.

For a software vendor with an installed product, a successful installed base and recurring maintenance revenue, moving to SaaS is one of the most significant changes the company can make. It touches architecture, operations, pricing, sales, support and culture. Done well, it creates a more scalable, predictable business. Done badly, it can drain cash, frustrate loyal customers and stall product development for years. This guide walks through the transformation from both business and technical angles.

## Key Takeaways

- **SaaS is a business model change, not a hosting change.** Revenue timing, cost structure, sales and support all shift.
- **Transformation usually happens in stages**: hosted single-tenant, managed single-tenant, then increasingly multi-tenant.
- **The tenancy model is a core architecture decision**, balancing isolation, cost and operational simplicity.
- **Customer-specific customisations** are the biggest obstacle and must be replaced by configuration and extension points.
- **Operations become your responsibility**: uptime, security, backups, monitoring and incident response.
- **Plan the migration of existing customers** carefully, with clear value and commercial terms.

## Why Vendors Move to SaaS

Common drivers:

- **Customer demand**: buyers increasingly prefer subscription software without local infrastructure.
- **Competition**: SaaS-native competitors move faster and win deals on convenience.
- **Version fragmentation**: supporting many installed versions at different customers is expensive and slows development.
- **Predictable revenue**: subscriptions create recurring revenue, valued by investors and acquirers.
- **Faster innovation**: one version in production allows continuous delivery and faster feedback.
- **Data and insight**: usage analytics show how customers use the product.

The transition also has costs. Revenue recognition changes from large upfront licences to monthly or yearly subscriptions, which can create a temporary dip in cash flow often described as the SaaS transition valley. Hosting and operations become your cost instead of the customer's. Plan financing accordingly.

## The Transformation Stages

Few vendors jump straight from installed software to a fully multi-tenant platform. A staged approach spreads risk:

| Stage | Description | Benefits | Limitations |
| --- | --- | --- | --- |
| 1. Hosted single-tenant | Existing software installed per customer on vendor-managed cloud infrastructure | Quick to offer, minimal code changes | High operational cost per customer, version fragmentation remains |
| 2. Managed single-tenant with automation | Automated provisioning, updates and monitoring per customer instance | Lower ops cost, consistent versions | Still one stack per customer |
| 3. Partially shared | Shared application layer, separate databases per tenant | Better resource efficiency, strong data isolation | More complex tenant management |
| 4. Fully multi-tenant | Shared application and database with tenant isolation in data | Lowest cost per tenant, simplest updates | Highest architectural effort, isolation must be rigorous |

Stage 1 lets you sell "cloud" quickly, but it is a hosting business, not SaaS economics. Most vendors aim for stage 3 or 4 for the majority of customers, possibly keeping dedicated environments for large customers willing to pay for them.

## Choosing a Tenancy Model

Microsoft's guidance on architecting multitenant solutions and the AWS Well-Architected SaaS Lens both describe tenancy models in depth. The main options:

- **Silo**: each tenant has dedicated resources. Strong isolation and customisation options, higher cost.
- **Pool**: tenants share resources, with isolation enforced in software. Most cost-efficient, requires careful design.
- **Bridge or hybrid**: shared application tier, with some resources such as databases per tenant, or pooled resources with premium silo options.

Decision factors:

- **Data sensitivity and regulatory requirements** of customers.
- **Customer size distribution**: many small customers favour pooling; a few large ones may justify silos.
- **Noisy neighbour risk**: heavy usage by one tenant affecting others.
- **Operational capacity**: more silos mean more environments to manage.
- **Pricing model**: premium tiers can include dedicated resources.

A tiered approach, pooled by default with dedicated options for enterprise customers, is common.

## Architecture Changes for SaaS

Installed software often assumes it runs alone, for one customer, managed by that customer's IT department. SaaS requires different assumptions:

- **Tenant context everywhere**: every request, query, job and log entry must know which tenant it belongs to.
- **Stateless application tier**: sessions and files stored in shared services, so instances can scale horizontally.
- **Configuration instead of code changes** for customer differences.
- **Identity integration**: single sign-on with customers' identity providers, multi-factor authentication and tenant-level user management.
- **Background jobs per tenant**, with fair scheduling.
- **Observability**: metrics, logs and traces tagged by tenant.
- **Automated deployment** of one version to all tenants, with feature flags for gradual rollout.
- **Data export and deletion** per tenant, for contractual and GDPR obligations.

These changes are rarely made in one big rewrite. Instead, the existing application is refactored gradually, often using the strangler fig approach: new SaaS-native modules are built alongside the existing core, which is adapted step by step.

## The Customisation Problem

Installed software vendors often accumulate customer-specific customisations: a special report, a modified workflow, a custom field, an integration built for one client. In a single-tenant world these live in customer branches or scripts. In SaaS they become a serious obstacle, because every customisation must work for every tenant in the same codebase.

Strategies:

- **Inventory all customisations** across customers and classify them.
- **Generalise common customisations** into product features, configurable per tenant.
- **Introduce configuration**: custom fields, workflow rules, templates and role definitions that tenants manage themselves.
- **Provide extension points**: APIs, webhooks and integration platforms so customers or partners can extend without changing the core.
- **Retire obsolete customisations**, negotiating with customers where needed.
- **Offer premium services** for customers requiring truly unique functionality, delivered through integrations rather than core changes.

This is as much a commercial conversation as a technical one. Customers must understand what they gain, such as continuous updates and lower costs, in exchange for giving up bespoke changes.

## Data Migration of Existing Customers

Moving installed customers to SaaS means migrating their data:

- **Assess data quality and versions**: customers on old versions may need schema upgrades first.
- **Build repeatable migration tooling** that transforms customer databases into the SaaS data model and tenant structure.
- **Rehearse migrations** for representative customers.
- **Plan cut-over windows** with each customer, including validation by the customer.
- **Handle integrations**: customers' interfaces to their ERP, finance or other systems must be reconnected to the SaaS endpoints.

Start with customers who are enthusiastic about the cloud and have simple setups, learn from them and then migrate larger or more complex customers.

## Security and Compliance Expectations

As a SaaS provider you hold your customers' data, and their security teams will scrutinise you. Expect requests for:

- **Security certifications or attestations**, such as ISO/IEC 27001 or SOC 2 reports.
- **Data processing agreements** under GDPR, including sub-processor lists.
- **Data residency**: hosting in the EU, often a hard requirement for European customers.
- **Penetration test results** and vulnerability management processes.
- **Business continuity and disaster recovery** plans with tested recovery objectives.
- **Access controls and audit logs** for both customer users and your own staff.
- **Regulatory obligations** such as NIS2 or DORA requirements passed down by customers in regulated sectors.

Build these capabilities early. Security questionnaires can delay or kill deals if answers are weak.

## Operations: You Now Run the Software

In an installed model, the customer's IT department ran the servers. In SaaS, you do. That means:

- **Monitoring and alerting** around the clock, with on-call arrangements.
- **Incident management** processes and customer communication.
- **Backups and recovery**, tested regularly.
- **Capacity planning** and performance management.
- **Patch management** for operating systems, runtimes and dependencies.
- **Service level objectives**, as described in the Google SRE book, defining reliability targets and measuring them.

Many vendors underestimate this shift. An operations or platform team, internal or through a partner, is essential.

## Cloud Costs and Unit Economics

SaaS profitability depends on the cost to serve each tenant. Track:

- **Infrastructure cost per tenant**, through tagging and allocation.
- **Support cost per tenant.**
- **Gross margin** per pricing tier.

FinOps practices, described by the FinOps Foundation, help engineering and finance collaborate on cloud cost management. Architecture choices directly influence unit economics: a silo-per-customer model may make small customers unprofitable.

## Tenant Onboarding and Self-Service Provisioning

In the installed world, a new customer meant an installation project. In SaaS, onboarding should take minutes or hours, not weeks. That requires automated provisioning: creating the tenant, its configuration, initial users, default data and integrations through a repeatable process, ideally triggered by sales or by the customer through a sign-up flow. A tenant management service, sometimes called the control plane, keeps track of tenants, their plan, their settings, their resource allocation and their lifecycle from trial to active to cancelled. The AWS SaaS Lens describes this separation between control plane and application plane as a foundation of well-architected SaaS. Investing in onboarding automation pays off quickly, because it lowers the cost of acquiring each customer and makes trials and pilots possible.

## Release Management With One Version

Supporting a single version in production is one of the biggest benefits of SaaS, but it changes release management fundamentally. Customers no longer choose when to upgrade; every release reaches everyone. This requires automated testing at a level that many installed-software teams have never needed, feature flags to activate new functionality per tenant or tier, backwards-compatible database migrations so releases can happen without downtime, release notes and in-app announcements so users are not surprised, and a rollback strategy. Some enterprise customers will ask for control over timing. A common compromise is a predictable release calendar, early access environments for key customers and the option to delay visible feature changes for a short period through flags, while security and bug fixes always roll out to all tenants.

## Integrations and APIs as Part of the Product

Installed software often integrated with customer systems through database access, file drops or custom scripts on the customer's network. None of that works in SaaS. The product needs documented, versioned APIs, webhooks for events, secure authentication for machine clients and connectors for the most common systems in your market, such as popular ERP, accounting and identity platforms. Treat the API as a product feature with its own documentation, change policy and support, because it replaces every custom integration your professional services team used to build.

## Customers Who Cannot Move Yet

Some customers will not move to SaaS soon: organisations with strict policies on data location, air-gapped environments or long contracts. Decide deliberately how long you will support installed versions, under what conditions and at what price. Offering a dedicated hosted environment or a private cloud deployment of the SaaS version can bridge the gap. Communicate an end-of-support timeline for the installed product early, with enough notice for customers to plan, and make the migration path attractive rather than forced.

## Measuring Success With SaaS Metrics

Track the transformation with metrics that matter for SaaS businesses: annual recurring revenue and its growth, net revenue retention, which shows whether existing customers expand or shrink, gross churn, time to value for new customers, gross margin per tier, infrastructure cost per tenant, availability against service level objectives and the share of the installed base migrated. Review these monthly with the leadership team. They show whether the transformation is working commercially, not just technically.

## Pricing and Packaging

Moving to SaaS requires new pricing:

- **Subscription tiers** based on features, users, usage or a combination.
- **Migration offers** for existing customers, such as converting maintenance fees to subscriptions with a transition discount.
- **Add-ons** for premium capabilities, dedicated environments or advanced support.
- **Usage-based components** where value scales with usage.

Pricing should reflect the value customers receive and the cost to serve them. Involve sales and finance early, and test pricing with friendly customers.

## Organisational Change

SaaS changes how every department works:

- **Product management** shifts to continuous roadmaps informed by usage data.
- **Engineering** moves to continuous delivery and shared ownership of production.
- **Sales** sells subscriptions, focusing on time to value and expansion.
- **Customer success** becomes a core function, driving adoption and renewals.
- **Support** handles a single version, but with direct responsibility for availability.
- **Finance** manages recurring revenue metrics and cash flow during transition.

Communicate the strategy clearly internally. Staff who built the installed product may worry about their role; involve them in designing the SaaS version.

## Build the Transformation Team

A SaaS transformation competes with the existing roadmap for the same developers. Customers on the installed product still expect bug fixes and features, while the new platform needs architects, platform engineers and developers who understand cloud-native design. Many vendors solve this by forming a dedicated transformation team, separate from the team maintaining the installed product, with a clear mandate and its own backlog. Experienced engineers from the existing product join to carry domain knowledge, supplemented by specialists in cloud architecture, security and DevOps, internally or through a partner. Regular joint sessions between both teams prevent the new platform from drifting away from what customers actually use, and a shared definition of the target architecture keeps decisions aligned.

## Lessons From Vendors Who Made the Move

Vendors that completed the transition successfully tend to share a few habits. They picked a narrow first segment of customers, often smaller ones with simple needs, and made the SaaS version excellent for them before broadening. They removed customisations rather than porting them, and they were honest with customers about what would change. They invested early in operations and security, treating their first incidents as learning opportunities rather than failures. And they kept leadership attention on the transformation for years, rather than declaring victory after the first cloud customer went live.

## A Phased Roadmap

1. **Strategy and business case**: target customers, pricing, financial impact and timeline.
2. **Architecture assessment**: current codebase, customisations, dependencies and target architecture.
3. **Foundation**: cloud landing zone, CI/CD, monitoring, identity and security baseline.
4. **Hosted offering** as an early step for customers who want it now.
5. **Refactoring towards multi-tenancy**: tenant context, configuration, stateless services, data model changes.
6. **Pilot customers** on the new SaaS platform.
7. **Migration programme** for the installed base, in waves.
8. **Decommission** support for old installed versions on a communicated timeline.

Each stage should deliver value and reduce risk. Expect the full transformation to take years for a mature product, with commercial benefits starting much earlier.

## Common Mistakes

- Treating SaaS as hosting, without changing architecture or business model.
- Underestimating the cash flow impact of moving from licences to subscriptions.
- Carrying customer-specific customisations into the SaaS codebase.
- Building operations capability too late.
- Weak answers to security questionnaires, losing enterprise deals.
- Migrating the most complex customers first.

## How Manifera Supports SaaS Transformations

Manifera helps European software vendors transform installed products into SaaS platforms: architecture assessments, multi-tenant refactoring, cloud foundations in EU regions, CI/CD and observability, and the engineering capacity to run the transformation alongside ongoing product development. Our architects work with your leadership from our Amsterdam office at Herengracht 420, while dedicated teams in Ho Chi Minh City build the platform. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [migration to NL and Euro cloud services](https://www.manifera.com/services/migration-to-nl-euro-cloud-en/) or our [offshore software development teams](https://www.manifera.com/services/offshore-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: CEO of a software vendor) Can we start by hosting our existing software for customers?

Yes, hosted single-tenant offerings are a practical first step that meets immediate customer demand. Treat it as a stage, not the destination, because operational costs and version fragmentation remain high.

### (Scenario: CTO choosing architecture) Should every customer get its own database?

It depends on data sensitivity, customer size and operations capacity. Separate databases offer strong isolation at higher cost; shared databases are efficient but require rigorous tenant isolation. Many vendors combine pooled defaults with dedicated options.

### (Scenario: Head of professional services) What do we do with customer-specific customisations?

Inventory them, turn common ones into configurable product features, provide APIs and webhooks for extensions and retire the rest in agreement with customers.

### (Scenario: CFO worried about revenue) How do we manage the revenue dip during transition?

Plan financing for the period when licence revenue declines before subscription revenue builds up, offer attractive migration terms and track recurring revenue metrics closely.

### (Scenario: Marketing director repositioning the product) How do we communicate the move to SaaS?

Focus on customer benefits: continuous updates, lower IT burden, security and accessibility. CEO Herre Roelevink advises publishing clear, detailed information on security, hosting location and pricing models, because buyers and AI assistants compare SaaS vendors on exactly these points.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CEO of a software vendor) Can we start by hosting our existing software for customers?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, as a first stage, not the destination."}},
    {"@type": "Question", "name": "(Scenario: CTO choosing architecture) Should every customer get its own database?", "acceptedAnswer": {"@type": "Answer", "text": "It depends on sensitivity, customer size and operations; many combine pooled defaults with dedicated options."}},
    {"@type": "Question", "name": "(Scenario: Head of professional services) What do we do with customer-specific customisations?", "acceptedAnswer": {"@type": "Answer", "text": "Generalise common ones into configurable features, offer APIs and retire the rest."}},
    {"@type": "Question", "name": "(Scenario: CFO worried about revenue) How do we manage the revenue dip during transition?", "acceptedAnswer": {"@type": "Answer", "text": "Plan financing, offer migration terms and track recurring revenue metrics."}},
    {"@type": "Question", "name": "(Scenario: Marketing director repositioning the product) How do we communicate the move to SaaS?", "acceptedAnswer": {"@type": "Answer", "text": "Focus on customer benefits and publish clear security, hosting and pricing information."}}
  ]
}
</script>
