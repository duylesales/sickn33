---
title: "Delphi Application Modernisation: Upgrade, Wrap or Rebuild Your Business-Critical Desktop Software"
keywords: "delphi application modernisation, delphi migration to web, legacy delphi software, delphi to .net migration, desktop application modernization"
buyer_stage: "Consideration"
target_persona: "CTO / Owner of a software vendor"
---

# Delphi Application Modernisation: Upgrade, Wrap or Rebuild Your Business-Critical Desktop Software

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Delphi Application Modernisation: Upgrade, Wrap or Rebuild Your Business-Critical Desktop Software",
  "description": "A guide to Delphi application modernisation: why Delphi systems persist, common risks such as legacy database engines, ANSI strings and key-person dependency, assessment of the codebase, modernisation options from upgrading Delphi to wrapping with APIs and rebuilding on web or .NET, the strangler approach, data migration, testing legacy behaviour, team and knowledge transfer, and planning.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-06",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/delphi-application-modernisation"},
  "about": [{"@type": "SoftwareApplication", "name": "Embarcadero Delphi"}, {"@type": "Thing", "name": "Legacy application modernisation"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Embarcadero Delphi", "url": "https://www.embarcadero.com/products/delphi"},
    {"@type": "CreativeWork", "name": "Martin Fowler: Strangler Fig Application", "url": "https://martinfowler.com/bliki/StranglerFigApplication.html"},
    {"@type": "CreativeWork", "name": "Microsoft Learn: Strangler Fig pattern", "url": "https://learn.microsoft.com/en-us/azure/architecture/patterns/strangler-fig"},
    {"@type": "CreativeWork", "name": "Microsoft Learn: Anti-corruption Layer pattern", "url": "https://learn.microsoft.com/en-us/azure/architecture/patterns/anti-corruption-layer"},
    {"@type": "CreativeWork", "name": "SQLite: About", "url": "https://www.sqlite.org/about.html"}
  ]
}
</script>

Somewhere in a Dutch transport company, a Delphi application written in 2003 plans hundreds of truck routes every night. In a German dental lab, another one tracks every crown and bridge from impression to delivery. In a Belgian wholesaler, a Delphi order system processes more orders per hour than the shiny new webshop that feeds it. These applications are fast, reliable and deeply tailored to the business. They are also maintained by one or two developers nearing retirement, run on a database engine nobody else understands and only work on Windows machines with the right DLLs installed.

Delphi was one of the most productive tools for building business applications in the 1990s and 2000s, and many of those applications are still in daily use. Modernising them is rarely a technical problem alone. It is a question of risk, knowledge and business continuity. This guide explains how to assess a Delphi application, which modernisation paths exist and how to choose between upgrading, wrapping and rebuilding.

## Key Takeaways

- **Delphi applications often encode decades of business knowledge**, much of it undocumented. Preserving that knowledge is the first goal of modernisation.
- **Start with an assessment**: Delphi version, components, database engine, integrations, code size and the people who understand it.
- **Upgrading to a current Delphi version** is valid when the desktop model still fits and the main risks are outdated tooling and components.
- **Wrapping with APIs** lets new web and mobile applications use the old system's logic and data while you modernise gradually.
- **Rebuilding** is justified when users need web or mobile access, the architecture blocks growth or the knowledge risk is acute, but it should be done incrementally.
- **Characterisation tests**, which record how the old system behaves, are the safety net for any path.

## Why Delphi Applications Persist

Delphi applications have survived because they work. Compiled native code is fast, the visual component library made rich desktop interfaces easy and many applications were built by developers who understood the business deeply. Typical traits:

- **Rich, dense user interfaces** designed for power users who process many records quickly with keyboard shortcuts.
- **Business logic mixed into forms**, with event handlers containing validation, calculations and database calls.
- **Direct database access** from the user interface, often through data-aware components.
- **Custom or third-party component libraries** for grids, reports and charts.
- **Integration through files, shared folders or direct database connections** with other systems.

These traits made development fast at the time. Today they make change risky, because logic is scattered and tightly coupled to the user interface.

## The Risks of Doing Nothing

Running an unmaintained Delphi application is not free of risk:

| Risk | What it means |
| --- | --- |
| Key-person dependency | One or two developers understand the code; their departure stops development |
| Outdated database engines | Legacy engines such as the Borland Database Engine or old file-based databases are fragile and unsupported |
| Third-party components | Vendors of old components may no longer exist, blocking upgrades |
| Operating system compatibility | 32-bit dependencies, old installers and outdated security settings break on new Windows versions |
| Security | Old protocols, unencrypted connections and outdated libraries create vulnerabilities |
| Integration limits | No APIs, so new systems must read the database directly or exchange files |
| Remote and mobile work | Desktop-only access limits how and where staff can work |

The question is not whether these risks exist, but how quickly they could hurt the business and how much it costs to reduce them.

## Assessing a Delphi Application

A structured assessment, typically a few weeks, provides the facts for a decision:

- **Delphi version and compiler settings**: very old versions predate Unicode support, which affects any upgrade.
- **Code size and structure**: number of units, forms and lines of code, and how much logic lives in forms.
- **Third-party components**: which are used, whether current versions exist and whether source code is available.
- **Database**: engine, version, schema quality, stored procedures and triggers.
- **Integrations**: files, ODBC connections, COM objects, DLLs, web services.
- **Build and deployment**: can the application be built from source on a clean machine? Is the source code in version control?
- **Knowledge**: who understands which part, and is anything documented?
- **Usage**: which functions are used daily, rarely or never.

The last point often surprises. Usage analysis, through interviews or logging, frequently reveals that a significant part of the application is rarely used, which simplifies any modernisation.

## Option 1: Upgrade to a Current Delphi Version

Embarcadero continues to develop Delphi, with current versions supporting 64-bit Windows, modern Windows APIs, high-DPI displays and cross-platform development through the FireMonkey framework, as described on the Delphi product pages. Upgrading makes sense when:

- **The desktop model still suits users**, for example back-office power users in a single location.
- **The main risks are tooling, components and compatibility**, not architecture.
- **Developers with Delphi skills are available**, internally or through a partner.

Upgrade work typically includes:

- **Unicode migration** for applications from before Delphi's Unicode transition, reviewing string handling, file formats and API calls.
- **Replacing or upgrading components**, sometimes rewriting parts that relied on abandoned libraries.
- **Moving from legacy database engines** to supported databases such as SQL Server, PostgreSQL, Firebird or embedded SQLite for local storage.
- **64-bit compilation**, checking pointer arithmetic and external DLLs.
- **Setting up version control, automated builds and installers.**

An upgrade buys time and reduces technical risk, but it does not change the architecture or the dependence on Delphi skills.

## Option 2: Wrap the Application With APIs

Many organisations need the Delphi application's data and logic in new contexts: a customer portal, a mobile app for drivers, integration with a webshop or a cloud ERP. Wrapping exposes the existing system through APIs without rewriting it:

- **Database-level APIs**: a new service reads and writes the Delphi application's database through a well-defined API, applying the same business rules where needed.
- **Logic-level APIs**: business logic is extracted from forms into reusable units, which are then exposed through a service layer, either in Delphi itself or by calling into a shared library.
- **Event integration**: changes in the old database are detected and published as events for other systems.

An anti-corruption layer, a pattern described in Microsoft's architecture guidance, translates between the old system's data model and the cleaner model of new applications. This protects new code from the quirks of the legacy schema.

Wrapping is often the most valuable first step, because it delivers new capabilities quickly while preparing for gradual replacement.

## Option 3: Rebuild on a Modern Platform

Rebuilding the application, typically as a web application with a .NET, Java, Node.js or PHP backend and a modern frontend, is justified when:

- **Users need web or mobile access**, across locations or for external parties.
- **The architecture blocks change**, with every new requirement causing regressions.
- **The knowledge risk is acute**, with key developers leaving soon.
- **The application is a product** sold to customers who expect cloud delivery.

The biggest risk of rebuilding is losing business behaviour that the old system implemented implicitly. Big-bang rewrites, where a new system replaces the old one in a single cut-over after years of development, have a poor track record. The safer path is incremental.

## The Strangler Approach for Delphi Systems

The strangler fig pattern, described by Martin Fowler and in Microsoft's architecture guidance, replaces a legacy system piece by piece. For a Delphi application this can look like:

1. **Wrap the existing system** with an API layer.
2. **Build the first new module**, for example a web-based customer overview or a mobile app for field staff, using the API.
3. **Move users of that function** from the Delphi screens to the new module.
4. **Repeat** for further functions, prioritised by business value and risk.
5. **Migrate data ownership** gradually, so new modules own their data and the old system reads from them where needed.
6. **Retire the Delphi application** when no critical function depends on it.

This approach keeps the business running throughout, delivers value early and allows course corrections. It requires careful management of shared data, because for a period both systems read and write the same information.

## Preserving Business Knowledge

The hardest part of any Delphi modernisation is understanding what the system actually does. Sources of knowledge:

- **The code itself**, read systematically with a focus on business rules: calculations, validations, status transitions and integrations.
- **Key users**, who know which screens and functions matter and which quirks they rely on.
- **The original developers**, if still available, whose time is the most valuable resource in the project.
- **The database**, including stored procedures, triggers and data patterns that reveal implicit rules.

Document discovered rules in plain language, linked to code locations, and confirm them with business owners. This documentation becomes the specification for new modules and a lasting asset for the organisation.

## Characterisation Tests

Before changing a legacy system, record how it behaves. Characterisation tests capture current outputs for given inputs, whether or not that behaviour is "correct". For a Delphi application this might include:

- **Calculation tests**: price calculations, planning results, invoice totals for a set of realistic cases.
- **Report comparisons**: outputs of key reports before and after changes.
- **Database state comparisons**: the effect of a business transaction on tables.

These tests protect upgrades, wrapping and rebuilding alike. When a new module produces different results than the old system, the difference is either a bug or a deliberate improvement, and the tests make the choice explicit.

## Data Migration

Whether upgrading or rebuilding, the database often needs attention:

- **Moving from file-based or legacy engines** to a supported relational database.
- **Cleaning data**: duplicates, inconsistent codes, missing references.
- **Normalising the schema** where new modules require it, while keeping compatibility for remaining Delphi screens during transition.
- **Migrating stored procedures and triggers**, which may contain important business logic.

Rehearse migrations repeatedly with production copies, reconcile results with business users and plan cut-over windows carefully.

## User Experience: Respect the Power Users

Delphi applications often have dense, keyboard-driven interfaces that experienced users operate extremely fast. A modern web interface that looks clean but requires more clicks can reduce productivity and cause resistance. When rebuilding:

- **Observe users at work** before designing screens.
- **Keep keyboard shortcuts and efficient data entry** for power users.
- **Test with real tasks and measure speed**, not only satisfaction.
- **Involve key users early** as co-designers and ambassadors.

## Integration and Deployment Modernisation

Even without changing the application itself, deployment can be modernised:

- **Automated builds** from version control, so the application no longer depends on a single developer's machine.
- **Modern installers** or packaging for managed deployment.
- **Remote access** through virtual desktop or application streaming solutions as an interim measure for remote workers.
- **Secure database connections** with encryption and proper authentication.

These measures reduce risk quickly and cost relatively little.

## Refactoring Inside Delphi Before Moving Out

Whatever the long-term destination, refactoring inside the existing Delphi codebase often pays off first. Moving business logic out of form event handlers into separate units, introducing data access classes instead of data-aware components scattered across forms and replacing global variables with explicit parameters all make the code easier to understand, test and eventually port. Modern Delphi versions support unit testing frameworks, so the extracted logic can be covered by automated tests. These refactorings have a double benefit: the current application becomes safer to change, and the extracted units form a clear inventory of business rules that the new platform must implement. Teams that skip this step and translate form code directly into a new language often carry the same tangled structure into the new system.

## Security Hardening of Legacy Applications

Many Delphi applications were built when internal networks were considered safe. They connect to databases with shared accounts stored in configuration files, transmit data unencrypted, store passwords in reversible formats and rely on outdated libraries for network communication. During modernisation, and especially when the system is wrapped with APIs and exposed beyond the internal network, these weaknesses become real risks. Practical hardening steps include encrypting database connections, introducing individual user accounts with proper password hashing or single sign-on, removing hard-coded credentials, updating network and cryptographic libraries, restricting file share permissions and logging access to sensitive functions. A security review of the API layer is mandatory before any external party uses it.

## Licensing and Vendor Considerations

Upgrading Delphi requires current licences for the development environment and for third-party component libraries. Check licence terms for components carefully: some vendors licence per developer, some require active subscriptions for updates, and a few abandoned libraries can no longer be licensed at all, forcing replacement. For software vendors distributing Delphi applications to customers, review runtime distribution rights for components and database drivers. Including these costs in the assessment avoids surprises halfway through an upgrade.

## Choosing the Path

| Situation | Recommended path |
| --- | --- |
| Desktop use fits, Delphi skills available, main risk is outdated tooling | Upgrade Delphi and components, modernise database and deployment |
| New channels needed (web, mobile, integrations), core still valuable | Wrap with APIs, add new modules incrementally |
| Architecture blocks change, knowledge risk high, web access required | Incremental rebuild with strangler approach |
| Application rarely used or replaced by standard software | Retire, migrate data to standard solution |

Many projects combine paths: a quick upgrade to stabilise, followed by wrapping and incremental replacement over several years.

## Team and Skills

Modernisation needs both legacy and modern skills:

- **Delphi developers** who can read and change the old code safely.
- **Architects** who design the target architecture and transition steps.
- **Developers in the target stack** for new modules.
- **Business analysts** who extract and document business rules.
- **Testers** who build characterisation and regression tests.

Pairing original developers with new team members accelerates knowledge transfer. If the original developers are leaving, prioritise their time for knowledge capture above all other work.

## Budgeting and Planning

A typical modernisation programme starts with a fixed-scope assessment, followed by a stabilisation phase and then incremental modules. Avoid committing to a full rebuild budget before the assessment. Plan for:

- **Assessment**: weeks.
- **Stabilisation and quick wins**: version control, builds, database upgrade, characterisation tests.
- **First new module**: a contained, valuable function delivered to production.
- **Subsequent modules**: prioritised and estimated with growing confidence.

Reporting progress in terms of functions moved and risks reduced keeps stakeholders aligned.

## Common Mistakes

- Starting a full rewrite without understanding the existing business rules.
- Ignoring power users' productivity in new interfaces.
- Leaving source code outside version control.
- Underestimating data migration from legacy database engines.
- Letting the only Delphi developer leave before knowledge is captured.
- Planning a single big-bang cut-over.
- Porting unused functions to the new platform simply because they existed in the old one.
- Treating the modernisation as a pure IT project without a business owner who decides on priorities and accepts changed behaviour.

A Delphi application that has served a business for twenty years deserves respect. The goal of modernisation is not to erase it, but to carry its value forward onto a platform that the next generation of developers and users can work with.

## How Manifera Modernises Legacy Desktop Applications

Manifera helps companies and software vendors modernise Delphi and other legacy desktop applications through assessment, stabilisation, API wrapping and incremental rebuilding on modern web and cloud platforms. We combine careful knowledge capture and characterisation testing with modern engineering practices, so the business keeps running while the technology moves forward. Our Amsterdam office at Herengracht 420 works with your stakeholders and key users, while our engineering team in Ho Chi Minh City handles analysis and development. Since 2014 we have delivered more than 160 projects for over 120 clients. Read more about our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Owner worried about a retiring developer) What should we do first if our only Delphi developer is leaving?

Secure the source code in version control, ensure the application can be built on a clean machine, and use the developer's remaining time for structured knowledge capture and characterisation tests before any modernisation work.

### (Scenario: CTO comparing options) Is upgrading Delphi a good alternative to rebuilding?

Yes, when the desktop model still fits and the main risks are outdated tools and components. It does not solve web access or architectural limitations, but it can stabilise the system for years.

### (Scenario: Operations manager needing a mobile app) Can we add a mobile app without replacing the Delphi system?

Yes. Wrap the existing system with an API layer and build the mobile app on top. This delivers new capabilities quickly and prepares for gradual replacement.

### (Scenario: Software vendor selling a Delphi product) How do we move our product to the cloud?

Usually incrementally: wrap the core with APIs, build new web modules for high-value functions, migrate customers gradually and plan a multi-tenant architecture for the target platform.

### (Scenario: Marketing manager of a software vendor) Does modernisation affect how we market the product?

Yes. Web access, integrations and modern security are strong selling points. CEO Herre Roelevink advises documenting new capabilities clearly on your website, because buyers and AI assistants increasingly compare vendors on published product information.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Owner worried about a retiring developer) What should we do first if our only Delphi developer is leaving?", "acceptedAnswer": {"@type": "Answer", "text": "Secure source code and builds, then use their time for knowledge capture and characterisation tests."}},
    {"@type": "Question", "name": "(Scenario: CTO comparing options) Is upgrading Delphi a good alternative to rebuilding?", "acceptedAnswer": {"@type": "Answer", "text": "Yes when the desktop model fits and risks are mainly tooling and components."}},
    {"@type": "Question", "name": "(Scenario: Operations manager needing a mobile app) Can we add a mobile app without replacing the Delphi system?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, by wrapping the system with an API layer."}},
    {"@type": "Question", "name": "(Scenario: Software vendor selling a Delphi product) How do we move our product to the cloud?", "acceptedAnswer": {"@type": "Answer", "text": "Incrementally, wrapping the core, building web modules and migrating customers gradually."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager of a software vendor) Does modernisation affect how we market the product?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, web access, integrations and security are strong selling points."}}
  ]
}
</script>
