---
title: ".NET Framework to Modern .NET Migration: A Phased Plan for Enterprise Applications"
keywords: ".net framework to modern .net migration, migrate .net framework to .net 10, asp.net web forms migration, wcf to grpc migration, .net upgrade assistant"
buyer_stage: "Consideration"
target_persona: "CTO / IT Manager"
---

# .NET Framework to Modern .NET Migration: A Phased Plan for Enterprise Applications

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": ".NET Framework to Modern .NET Migration: A Phased Plan for Enterprise Applications",
  "description": "A phased plan for migrating enterprise applications from .NET Framework to modern .NET: why to migrate now, the support timeline including .NET 8 and 9 end of support and .NET 10 LTS, assessing dependencies, Web Forms, WCF and Entity Framework challenges, incremental ASP.NET migration, tooling, testing, deployment changes and how to keep the business running during the move.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-01-06",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/dotnet-framework-to-modern-dotnet"},
  "citation": [
    {"@type": "CreativeWork", "name": "Microsoft: .NET and .NET Core Support Policy", "url": "https://dotnet.microsoft.com/platform/support/policy/dotnet-core"},
    {"@type": "CreativeWork", "name": ".NET Blog: .NET 8 and .NET 9 end of support", "url": "https://devblogs.microsoft.com/dotnet/dotnet-8-9-end-of-support/"},
    {"@type": "CreativeWork", "name": "Microsoft Learn: .NET Upgrade Assistant overview", "url": "https://learn.microsoft.com/en-us/dotnet/core/porting/upgrade-assistant-overview"},
    {"@type": "CreativeWork", "name": "Microsoft Learn: Incremental ASP.NET to ASP.NET Core migration", "url": "https://learn.microsoft.com/en-us/aspnet/core/migration/inc/overview"}
  ]
}
</script>

Many of Europe's business-critical applications still run on .NET Framework: order systems, planning tools, customer portals and internal platforms built between 2008 and 2018. They work. They are also increasingly expensive to keep: Windows servers that cannot be containerised easily, libraries that stopped receiving updates, developers who prefer modern .NET and cloud services optimised for it. A .NET Framework to modern .NET migration is one of the most common modernisation projects we see, and one of the most predictable when it is planned in phases.

This guide gives CTOs and IT managers a practical plan, the main technical obstacles and the decisions that determine cost and risk.

## Key Takeaways

- **Modern .NET** is the cross-platform successor to .NET Framework, with a predictable release and support cycle.
- **Target the current long-term support release**: .NET 10 is supported until November 2028, while .NET 8 and 9 reached end of support on 10 November 2026.
- **Assess dependencies first**: Web Forms, WCF server, older Entity Framework versions and Windows-specific APIs drive most of the effort.
- **Migrate incrementally** where possible, for example one ASP.NET application area at a time.
- **Tests and a reliable pipeline** are prerequisites, not afterthoughts.
- **Use the migration to improve deployment**, for example containers and infrastructure as code.

## Why Migrate Now

**.NET Framework is in maintenance mode.** It continues to receive security fixes as part of supported Windows versions, but new features, performance improvements and most new libraries target modern .NET.

**Modern .NET has a clear lifecycle.** Microsoft's support policy describes yearly releases, with even-numbered versions as long-term support releases supported for three years. Microsoft's .NET blog confirmed that .NET 8 and .NET 9 reached end of support on 10 November 2026, with .NET 10 as the recommended target. Applications migrated to .NET 10 now have support until November 2028 and a straightforward path to the next LTS release.

**Hosting and cost.** Modern .NET runs on Linux and in containers, which broadens hosting options and often lowers infrastructure costs.

**Performance.** Each modern .NET release has brought significant runtime and ASP.NET Core performance improvements.

**Talent.** Developers increasingly expect to work with modern .NET, and libraries and tooling assume it.

**Security and compliance.** Running on supported, actively developed platforms simplifies patching and answers customer and regulatory questions about lifecycle management.

## Phase 1: Assessment

Start with an inventory:

- **Application types**: ASP.NET MVC, Web API, Web Forms, Windows services, WCF services, console applications, desktop applications.
- **Project count and size**, and how projects depend on each other.
- **Third-party libraries and NuGet packages**, with their compatibility with modern .NET.
- **Framework features used**: `System.Web`, WCF server, .NET Remoting, AppDomains, Windows Workflow Foundation, specific Windows APIs.
- **Data access**: Entity Framework 6, LINQ to SQL, ADO.NET, stored procedures.
- **Hosting and deployment**: IIS configuration, Windows services, scheduled tasks, certificates, configuration files.
- **Tests**: what exists, what runs automatically.

Microsoft's .NET Upgrade Assistant, documented on Microsoft Learn, can analyse projects and help with parts of the upgrade. Use its output as input for planning, not as a complete plan.

## The Hard Parts

### ASP.NET Web Forms

Web Forms is not available in modern .NET. Applications built on it need their UI rebuilt, typically with Razor Pages, MVC or Blazor. This is usually the largest effort in a migration and the best candidate for incremental replacement, page by page or area by area.

### WCF Services

Hosting WCF services is not part of modern .NET. Options include CoreWCF, a community project that supports many WCF server scenarios on modern .NET, or moving to gRPC or REST APIs. The right choice depends on who consumes the services and whether clients can change. WCF clients, calling existing services, are better supported.

### Entity Framework

Entity Framework 6 runs on modern .NET, which can make a first migration step easier. Moving to Entity Framework Core brings performance and features but changes behaviour in places, such as lazy loading, query translation and configuration, so it deserves its own workstream and tests.

### Windows-Specific Code

Code using the registry, Windows event logs, specific COM components or Windows-only libraries may need replacement or abstraction, especially if you want to run on Linux. The Windows Compatibility Pack covers some APIs, but staying on Windows hosting is also a valid choice for a first step.

### Configuration and Startup

`web.config` and `app.config` give way to modern configuration with JSON files, environment variables and the options pattern. Dependency injection and middleware replace many global configuration patterns. This is mostly mechanical, but touches every application.

## Phase 2: Prepare the Codebase

Before moving runtime versions:

1. **Add characterisation and integration tests** for critical flows.
2. **Set up CI** that builds and tests on every change.
3. **Update to the latest .NET Framework 4.8.x** and current versions of libraries that support both worlds.
4. **Convert projects to SDK-style project files**, which simplifies multi-targeting.
5. **Extract shared libraries** and make them target .NET Standard 2.0 or multi-target, so they can be used from both old and new applications during the transition.
6. **Remove dead code and unused dependencies.**

These steps reduce risk regardless of the later migration approach.

## Phase 3: Migrate Incrementally

For web applications, Microsoft documents an incremental migration approach for ASP.NET to ASP.NET Core: a new ASP.NET Core application sits in front of the existing one and forwards requests it does not yet handle, using a reverse proxy, while System.Web adapters help share code and session state during the transition. Routes are moved one by one until the old application can be retired.

For services and background jobs, migrate one at a time, starting with those that have few dependencies. For libraries, multi-target until all consumers are migrated.

## Phase 4: Modernise Deployment

The migration is an opportunity to improve how the application runs:

- **Containers** for consistent deployments across environments.
- **Infrastructure as code** for repeatable environments.
- **Health checks, logging and telemetry** using modern .NET libraries and OpenTelemetry.
- **Configuration from environment and secret stores** instead of files on servers.
- **Automated deployments** with staged rollouts.

Do not try to change everything at once; sequence deployment improvements after the application runs correctly on modern .NET.

## Testing Strategy

Behavioural differences between .NET Framework and modern .NET are usually small but real: date and culture handling, serialisation defaults, globalisation behaviour on Linux, HTTP client behaviour and Entity Framework query translation. Run the same test suites on both versions, compare outputs of critical processes, run performance tests and use parallel runs in production-like environments for high-risk components.

## Keeping the Business Running

- Migrate in slices with business value, so progress is visible.
- Freeze or reduce feature work in areas being migrated.
- Keep the old application deployable until the new one has proven itself.
- Communicate planned changes to users and support teams.
- Plan cut-overs outside peak business periods.

## A Portfolio View for Larger Organisations

Organisations with dozens of .NET Framework applications need a portfolio approach rather than one migration plan. Group applications by type, business criticality and effort. Some applications will be retired rather than migrated, some replaced by SaaS products, some simply recompiled with minor changes and a few will need substantial rework. Start with one or two applications that are representative but not the most critical, to build experience, tooling and templates that the rest of the portfolio can reuse. Shared assets, such as a standard project template, logging and configuration conventions, a CI/CD pipeline and container base images, reduce the effort for every subsequent application.

## Dependencies on Internal Shared Libraries

Many enterprises have a set of internal libraries used by many applications: authentication helpers, data access layers, logging wrappers and business rule packages. These are often the critical path, because applications cannot move until their shared libraries support modern .NET. Prioritise them, make them multi-target or target .NET Standard where possible and publish them through an internal package feed with clear versioning. Treat them as products with owners, release notes and tests, rather than as folders copied between solutions.

## Performance Testing After the Move

Modern .NET is generally faster, but migrations can still introduce performance regressions, for example through changed Entity Framework query generation, different serialisation behaviour or new configuration defaults. Measure response times and resource use for critical endpoints and batch jobs before and after migration, under realistic load. Pay particular attention to database queries generated by the ORM and to memory usage in long-running services. Performance tests that are part of the pipeline protect the gains you expect from the new runtime.

## Training and Team Readiness

Developers who have worked for years on .NET Framework need time to learn modern .NET patterns: dependency injection, the options pattern, minimal hosting, asynchronous programming everywhere, new logging and configuration APIs and container-based development. Plan short training sessions, pair experienced modern .NET engineers with the existing team and update coding guidelines. A migration done by an external team without involving internal developers leaves the organisation unable to maintain the result.

## Effort and Timeline

Effort depends mainly on Web Forms usage, WCF hosting, test coverage and code size. A Web API or MVC application with good tests can move in weeks. A large Web Forms application with WCF services and no tests can take many months, best delivered as a sequence of releases. An assessment with a sample migration of one representative component gives a much better estimate than any rule of thumb.

## Licensing and Hosting Costs

Moving to modern .NET does not change licensing for .NET itself, which is free and open source, but it can change surrounding costs. Running on Linux containers instead of Windows servers may reduce operating system licence costs. Moving from self-managed SQL Server instances to managed database services changes the cost model. Third-party commercial libraries may require new licences for their modern .NET versions. Include these items in the business case, because they often offset a meaningful part of the migration effort over a few years.

## Desktop Applications

Windows Forms and WPF applications can run on modern .NET on Windows, which makes desktop migrations often simpler than web migrations. Third-party UI component libraries are the main dependency to check. Moving desktop applications to modern .NET also enables newer deployment options and makes it easier to share libraries with web and service code.

## Staying Current After the Migration

Once on modern .NET, upgrades between versions are usually much smaller than the original migration, provided you upgrade regularly. Plan to move from one LTS release to the next within the support window, with a yearly review of dependencies and breaking changes. Treat runtime upgrades as routine maintenance, budgeted every year, rather than as projects postponed until support ends. Organisations that adopt this rhythm rarely face a large migration again.

## Common Mistakes

- **Treating the migration as a single big-bang project** for a large portfolio.
- **Skipping tests** because "the code does not change".
- **Mixing a functional redesign** into the migration, which doubles scope and risk.
- **Ignoring third-party dependencies** until late in the project.
- **Forgetting operational details**: certificates, scheduled tasks, service accounts and monitoring.
- **Targeting a version close to end of support** instead of the current LTS release.

## Security Benefits

Modern .NET receives regular security updates and includes improvements such as modern cryptography APIs, better defaults for HTTPS and data protection and easier integration with identity platforms. Combined with automated dependency scanning in CI, the migration usually improves the security posture significantly, which helps with customer questionnaires and regulations that expect supported, patched software.

## Choosing a Migration Partner

Look for experience with both .NET Framework and modern .NET, a phased approach with an assessment and a sample migration, attention to tests and operations and willingness to work with your existing team so knowledge stays in-house.

## How Manifera Migrates .NET Applications

.NET has been one of Manifera's core technologies since 2014, for enterprise applications and Windows-native systems as well as modern web and cloud services. Our [custom software development](https://www.manifera.com/services/custom-software-development/) teams assess your portfolio, migrate a representative component to validate estimates, then move applications in phases with tests, incremental routing and modernised deployment. Migrations are governed from our Amsterdam office at Herengracht 420 and delivered by engineers at our development centre in Ho Chi Minh City. See our [technologies page](https://www.manifera.com/about-us/manifera-technologies/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO planning the target version) Which .NET version should we migrate to?

The current long-term support release, .NET 10, supported until November 2028. .NET 8 and .NET 9 reached end of support on 10 November 2026, so migrating to them now would require another upgrade soon.

### (Scenario: IT manager with a Web Forms application) Can Web Forms applications run on modern .NET?

No. Web Forms is not available in modern .NET, so the UI must be rebuilt, typically with Razor Pages, MVC or Blazor. Incremental migration, area by area, keeps risk and disruption manageable.

### (Scenario: Integration architect with WCF services) What happens to our WCF services?

WCF hosting is not part of modern .NET. Options include CoreWCF for many server scenarios, or moving to gRPC or REST. The choice depends on your clients and how much they can change.

### (Scenario: CFO estimating the budget) How long does a .NET Framework migration take?

From weeks for well-tested APIs to many months for large Web Forms applications with WCF and no tests. An assessment with a sample migration gives a reliable estimate.

### (Scenario: Digital manager with a public website on .NET) Does migrating to modern .NET affect our SEO and AI visibility?

It can improve performance and make modern rendering and structured data easier, provided URLs, redirects and metadata are preserved. CEO Herre Roelevink advises including SEO checks in the cut-over plan, so search engines and AI answer engines see only improvements.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO planning the target version) Which .NET version should we migrate to?", "acceptedAnswer": {"@type": "Answer", "text": ".NET 10 LTS, supported until November 2028."}},
    {"@type": "Question", "name": "(Scenario: IT manager with a Web Forms application) Can Web Forms applications run on modern .NET?", "acceptedAnswer": {"@type": "Answer", "text": "No; the UI must be rebuilt, ideally incrementally."}},
    {"@type": "Question", "name": "(Scenario: Integration architect with WCF services) What happens to our WCF services?", "acceptedAnswer": {"@type": "Answer", "text": "Use CoreWCF or move to gRPC or REST depending on clients."}},
    {"@type": "Question", "name": "(Scenario: CFO estimating the budget) How long does a .NET Framework migration take?", "acceptedAnswer": {"@type": "Answer", "text": "Weeks to many months; an assessment with a sample migration gives an estimate."}},
    {"@type": "Question", "name": "(Scenario: Digital manager with a public website on .NET) Does migrating to modern .NET affect our SEO and AI visibility?", "acceptedAnswer": {"@type": "Answer", "text": "It can improve it if URLs, redirects and metadata are preserved."}}
  ]
}
</script>
