---
title: "Business Central AL Extension Development: Customising Dynamics 365 Without Breaking Upgrades"
keywords: "business central al extension development, dynamics 365 business central customization, al development business central, per tenant extension business central, business central api integration"
buyer_stage: "Consideration"
target_persona: "IT Manager / ERP Application Owner"
---

# Business Central AL Extension Development: Customising Dynamics 365 Without Breaking Upgrades

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Business Central AL Extension Development: Customising Dynamics 365 Without Breaking Upgrades",
  "description": "A practical guide to Business Central AL extension development: the extension model, per-tenant extensions versus AppSource apps, AL objects, events and subscribers, API pages and integrations, the twice-yearly release cycle, testing, DevOps pipelines, performance, security, governance and when to build outside Business Central.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-04",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/business-central-al-extension-development"},
  "about": [{"@type": "SoftwareApplication", "name": "Microsoft Dynamics 365 Business Central"}, {"@type": "Thing", "name": "AL programming language"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Microsoft Learn: Business Central development overview", "url": "https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/devenv-dev-overview"},
    {"@type": "CreativeWork", "name": "Microsoft Learn: Get started with AL", "url": "https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/devenv-get-started"},
    {"@type": "CreativeWork", "name": "Microsoft Learn: Events in AL", "url": "https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/devenv-events-in-al"},
    {"@type": "CreativeWork", "name": "Microsoft Learn: Business Central API v2.0", "url": "https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/api-reference/v2.0/"},
    {"@type": "CreativeWork", "name": "Microsoft Learn: Developing connect apps", "url": "https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/devenv-develop-connect-apps"}
  ]
}
</script>

Companies that moved from Dynamics NAV to Business Central often remember the old days with mixed feelings. In NAV, a partner could change almost anything in the base application. That flexibility made NAV popular, and it also made upgrades painful: every modification had to be merged into the new version by hand, and many installations stayed on an old release for years because upgrading was simply too expensive.

Business Central, especially in its cloud form, changed the rules. Customisations are delivered as extensions written in AL that sit beside the base application instead of inside it. Microsoft updates the base application on a fixed cadence, and well-built extensions keep working. Poorly built extensions, on the other hand, still cause upgrade failures, performance problems and frustrated users. This guide explains how AL extension development works, how to keep extensions upgrade-safe and when it is wiser to build functionality outside Business Central altogether.

## Key Takeaways

- **Business Central is customised through extensions**, not by modifying base code. This is the foundation of upgradeability.
- **Events are the main extension mechanism.** Subscribing to published events lets you add logic without changing Microsoft's code.
- **Per-tenant extensions** suit company-specific requirements; **AppSource apps** suit solutions sold to many customers.
- **Microsoft ships two major release waves per year** plus regular updates, so extensions need continuous testing and maintenance.
- **API pages and standard APIs** are the preferred way to integrate external applications.
- **Not everything belongs in the ERP.** Customer portals, mobile apps and heavy processing often work better as separate applications.

## The Extension Model in a Nutshell

According to Microsoft's Business Central development overview, developers build functionality with the AL language in Visual Studio Code, packaging it as an extension, an app file that is installed on top of the base application. Extensions can:

- **Add new objects**: tables, pages, reports, codeunits, queries, enums and XMLports.
- **Extend existing objects**: table extensions add fields to standard tables, page extensions add fields, actions and parts to standard pages, enum extensions add values, report extensions adapt standard reports.
- **Subscribe to events** published by the base application or other extensions, to run custom logic at defined moments.
- **Publish their own events**, so other extensions can extend them in turn.
- **Expose API pages** for integration.

What extensions cannot do is change the code of the base application directly. This restriction is deliberate: it allows Microsoft to update the base application while extensions continue to work, as long as they rely on stable extension points.

## Per-Tenant Extensions vs AppSource Apps

Two main types of extensions exist, with different purposes and requirements:

| Aspect | Per-tenant extension | AppSource app |
| --- | --- | --- |
| Purpose | Company-specific customisation | Product sold to many customers |
| Distribution | Installed for one customer environment | Published on Microsoft AppSource |
| Validation | Customer and partner responsibility | Microsoft technical validation required |
| Typical developer | Implementation partner or in-house team | Independent software vendor |
| Flexibility | Tailored to one company's processes | Generic, configurable for many |

For most companies, custom requirements are delivered as per-tenant extensions. Before building one, check AppSource: an existing app may already cover your requirement, maintained by a vendor who handles updates for every release wave.

## AL Objects: The Building Blocks

A typical per-tenant extension contains a mix of objects:

- **Table extensions** to add fields such as a customer classification, a project reference or a certification date to standard tables.
- **New tables** for data that has no natural home in standard tables, such as inspection results or contract terms.
- **Page extensions** to show new fields and actions on standard pages.
- **New pages** for setup screens, lists and cards of new tables.
- **Codeunits** containing business logic.
- **Reports and report extensions** for documents and analyses.
- **Permission sets** controlling who can use the new functionality.
- **API pages** for integration.

Microsoft's "Get started with AL" guide describes the development environment, sandboxes and the publishing process. Developers typically work against a sandbox environment, often in Docker containers for local development, and deploy through pipelines to test and production environments.

## Events: The Heart of Upgrade-Safe Customisation

Events let an extension hook into standard processes. Microsoft's documentation on events in AL describes several types, including integration events published deliberately as extension points and trigger events raised when records are inserted, modified or deleted.

Typical uses:

- **Validation**: subscribe to an event before posting a sales order and block posting when a required custom field is empty.
- **Defaulting**: fill custom fields when a document is created, based on customer settings.
- **Additional processing**: after a purchase receipt is posted, create a quality inspection record.
- **Integration triggers**: when an item changes, queue a message for an external system.

Good practices for event subscribers:

- **Prefer integration events** published by Microsoft for the scenario, as they are intended as stable extension points.
- **Keep subscribers small and fast**, especially in posting routines that run thousands of times per day.
- **Avoid side effects that are hard to undo**, such as calling external services synchronously during posting.
- **Handle errors deliberately**: decide whether an error in your logic should block the standard process or only log a warning.

When the event you need does not exist, partners can request new events from Microsoft. This takes time, so design around existing events where possible.

## The Release Cycle: Living With Continuous Updates

Business Central online is updated on a fixed rhythm: two major release waves per year, typically in spring and autumn, with minor updates in between. Customers can postpone updates within limits, but not indefinitely. This cadence is good for security and features, but it means extensions must be ready.

To keep extensions healthy across updates:

- **Test against preview versions** that Microsoft makes available before each release wave.
- **Watch obsoletion warnings.** Microsoft marks objects and methods as obsolete before removing them, giving developers time to adapt. Compiler warnings about obsolete elements are early signals.
- **Automate builds** so every new version is compiled and tested automatically.
- **Keep dependencies current**, including third-party AppSource apps your extension depends on.

An extension that compiles without warnings and passes automated tests on the next release preview is rarely a problem on update day.

## Integrations: API Pages and Standard APIs

Business Central offers standard APIs, documented in the API v2.0 reference, for common entities such as customers, vendors, items, sales orders, sales invoices, purchase invoices, journals and dimensions. External applications use these REST APIs with OAuth authentication through Microsoft Entra ID.

When standard APIs do not cover your needs, custom API pages expose custom tables or specific fields. Microsoft's guidance on developing connect apps describes how external applications integrate with Business Central through these APIs.

Integration design principles:

- **Use standard APIs first**, because Microsoft maintains them across releases.
- **Create custom API pages** with clear versioning for custom data.
- **Batch requests** where possible to reduce round trips.
- **Use webhooks** to receive notifications when entities change, combined with periodic reconciliation.
- **Respect service limits**, such as rate limits and maximum request sizes, which apply to online environments.
- **Handle authentication robustly**, with service-to-service authentication rather than personal user accounts.

Typical integrations include webshops, warehouse systems, CRM, banking and payment providers, and custom operational applications.

## Testing Extensions

Microsoft provides a test framework and test libraries for Business Central. Automated tests in AL can create test data, run business processes and verify outcomes. A practical test approach includes:

- **Unit-level tests** for business rules in codeunits.
- **Process tests** covering full flows, such as creating, releasing and posting a sales order with custom fields.
- **Permission tests** ensuring users with specific permission sets can or cannot perform actions.
- **Upgrade tests** for data upgrade code when tables change between extension versions.
- **Regression tests** run automatically on every build and against each new release preview.

Testing in AL requires investment, but it is the main reason well-maintained extensions survive release waves without drama.

## DevOps for Business Central

Modern AL development uses the same DevOps practices as other software:

- **Source control** for all extension code, with branches and pull requests.
- **Automated build pipelines** that compile the extension, run code analysis and execute tests in a container.
- **Code analysers** that check AL code against Microsoft's rules for AppSource and per-tenant extensions.
- **Automated deployment** to sandbox and production environments, with approval steps.
- **Version numbering** and release notes for each extension version.

Open-source tooling from the Business Central community, along with Microsoft's own templates, makes it relatively straightforward to set up such pipelines. Companies that still deploy extensions manually from a developer's laptop take unnecessary risk.

## Structuring Extensions: One App or Several?

As customisation grows, a single large per-tenant extension becomes hard to maintain. Every change, however small, requires deploying the whole app, and unrelated features become entangled. A layered structure works better for most companies:

- **A foundation extension** with shared setup tables, common functions and events used by other extensions.
- **Functional extensions** per business area, such as sales additions, warehouse additions or project additions, each depending on the foundation.
- **Integration extensions** containing API pages and integration logic for each external system.
- **Report extensions** for document layouts, which change frequently and are often managed separately.

Dependencies between extensions are declared in the app manifest, and Business Central installs them in the correct order. Keep dependencies one-directional: functional extensions may depend on the foundation, but not on each other unless clearly necessary. This structure makes it possible to update, test and even remove features independently, and it limits the blast radius of mistakes.

## Schema Changes and Upgrade Code

Extensions evolve. Fields are added, renamed or removed, tables are restructured and data must follow. Business Central protects data by restricting destructive schema changes: you cannot simply delete a field that contains data or change its type without a deliberate process. Developers mark fields and tables as obsolete first, move data to new structures through upgrade codeunits, and remove the old elements in a later version. Upgrade code runs when a new version of the extension is installed, so it must be tested with realistic data volumes. A careless upgrade routine that loops over millions of ledger entries can block a production environment for hours. Plan schema changes as carefully as you would plan database migrations in any other application, with rehearsals in a sandbox copy of production.

## Localisation and Multi-Company Scenarios

Business Central is delivered with country-specific localisations, including the Netherlands and Belgium, covering local VAT reporting, banking formats and legal requirements. Extensions should respect these localisations rather than reimplement them. Companies operating several legal entities often run multiple companies in one environment, sometimes in different countries. Custom functionality must then handle company-specific setup, intercompany transactions and data separation correctly. Test extensions in every company and localisation they will run in, because a report or validation that works in the Dutch company may behave differently where another localisation adds fields or changes standard processes.

## Performance Considerations

Extensions can slow down Business Central if not designed carefully:

- **Heavy event subscribers** in posting routines multiply processing time.
- **FlowFields and calculated fields** on large tables can make lists slow.
- **Loops over large record sets** without filters or proper keys strain the database.
- **Synchronous calls to external services** during user actions add latency and failure points.
- **Reports processing many records** should use efficient queries and run as background jobs where possible.

Business Central offers telemetry through Azure Application Insights, which helps identify slow operations, long-running queries and errors in extensions. Monitoring telemetry after each deployment catches performance regressions early.

## Security and Permissions

Every extension should include permission sets that grant exactly the rights users need for the new functionality. Avoid assigning broad permissions to make things work quickly. Consider data classification for new fields containing personal data, which Business Central supports to help with GDPR obligations. Review integration accounts and their permissions regularly, and use Entra ID applications with least-privilege API permissions for service-to-service integrations.

## When to Build Outside Business Central

Business Central is an ERP, and some requirements are better served by separate applications that integrate with it:

- **Customer and partner portals** with many external users, where a dedicated web application offers better user experience, scalability and security separation.
- **Mobile apps for field service, sales or warehouse staff**, especially when offline use is needed.
- **Heavy calculations**, such as complex planning or optimisation, which can run in dedicated services and write results back.
- **Product configurators** with rich user interfaces.
- **High-frequency event processing**, such as IoT data from machines.

In these cases, Business Central remains the system of record for financial and inventory data, and the custom application integrates through APIs. This keeps the ERP lean and lets each application evolve at its own pace.

## Migrating From NAV Modifications

Companies upgrading from older Dynamics NAV versions face the task of converting code modifications into extensions. A structured approach:

1. **Inventory all modifications** in the old system and their business purpose.
2. **Drop what is no longer needed**, often a significant share.
3. **Replace with standard functionality** where Business Central now covers the requirement.
4. **Check AppSource** for apps that replace custom code.
5. **Re-implement the rest as extensions**, using events and table extensions instead of base code changes.
6. **Move data** from modified tables to extension fields and tables.
7. **Test thoroughly**, including historical data and reports.

This is an opportunity to simplify. Recreating every old modification as an extension carries forward years of accumulated complexity.

## Governance for Extensions

As with any ERP, uncontrolled customisation erodes upgradeability and maintainability. Useful practices:

- **A single backlog** for ERP change requests with business value and maintenance impact.
- **Design reviews** to decide between configuration, AppSource app, per-tenant extension or external application.
- **Coding standards** and mandatory code analysers.
- **Ownership** of each extension, with documentation and test coverage.
- **Regular clean-up** of unused extensions and features.

## Estimating and Budgeting Extension Work

Business Central customisation is often estimated too optimistically, because the visible part, a new field or button, looks small. A realistic estimate covers the functional design with key users, the AL development itself, permission sets, automated tests, documentation, deployment through the pipeline, user acceptance testing and the expected maintenance across future release waves. For a simple field with validation and report changes this might be a few days. For a new business process with tables, pages, posting logic and integrations, it is weeks or more. Ask any partner to separate build effort from ongoing maintenance in their proposal, so you can compare offers fairly and plan your yearly ERP budget. A good rule is to reserve capacity every release wave for verifying and adapting extensions, rather than treating updates as unplanned work.

## Common Mistakes

- Deploying extensions manually without source control or pipelines.
- Ignoring obsoletion warnings until the release wave arrives.
- Heavy logic in event subscribers on posting routines.
- Building portals and mobile apps inside the ERP.
- Using personal accounts for integrations.
- Recreating every NAV modification instead of simplifying.

## How Manifera Works With Business Central

Manifera builds AL extensions, custom API pages and integrations for companies running Business Central, as well as separate web and mobile applications that connect to it. We work with automated pipelines and tests, so extensions stay healthy through every release wave. Our approach combines European project governance from our Amsterdam office at Herengracht 420 with engineering capacity in Ho Chi Minh City, and we cooperate with your Business Central partner where one is already in place. Since 2014 we have delivered more than 160 projects for over 120 clients. Learn more about our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: IT manager after a failed update) Why did our extension break after a Business Central update?

Usually because it relied on objects or methods that were marked obsolete and later removed, or on undocumented behaviour. Testing against release previews and acting on obsoletion warnings prevents this.

### (Scenario: ERP owner comparing options) Should we buy an AppSource app or build a per-tenant extension?

Check AppSource first. A maintained app is often cheaper over time. Build a per-tenant extension when your requirement is company-specific or no app fits well.

### (Scenario: Developer designing an integration) Should we use standard APIs or custom API pages?

Use standard APIs where they cover your entities, because Microsoft maintains them. Add versioned custom API pages for custom data or specific needs.

### (Scenario: Operations director planning a field app) Can we build a mobile app inside Business Central?

Business Central has mobile clients, but for field teams with offline needs or tailored workflows, a separate mobile app integrating through APIs usually offers a better experience.

### (Scenario: Marketing manager connecting the webshop) Does ERP integration affect our online customer experience?

Yes. Accurate prices, stock and order status from Business Central improve trust on your webshop. CEO Herre Roelevink notes that consistent, correct product information across systems also helps search engines and AI assistants present your offer correctly.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: IT manager after a failed update) Why did our extension break after a Business Central update?", "acceptedAnswer": {"@type": "Answer", "text": "Usually because it used obsolete or undocumented elements; test against previews and act on warnings."}},
    {"@type": "Question", "name": "(Scenario: ERP owner comparing options) Should we buy an AppSource app or build a per-tenant extension?", "acceptedAnswer": {"@type": "Answer", "text": "Check AppSource first; build when the need is company-specific."}},
    {"@type": "Question", "name": "(Scenario: Developer designing an integration) Should we use standard APIs or custom API pages?", "acceptedAnswer": {"@type": "Answer", "text": "Standard APIs first, versioned custom API pages for custom data."}},
    {"@type": "Question", "name": "(Scenario: Operations director planning a field app) Can we build a mobile app inside Business Central?", "acceptedAnswer": {"@type": "Answer", "text": "For offline and tailored field workflows, a separate app integrating via APIs is usually better."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager connecting the webshop) Does ERP integration affect our online customer experience?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, accurate prices, stock and status improve trust."}}
  ]
}
</script>
