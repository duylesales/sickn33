---
title: "VB6 to .NET Migration: Replacing Visual Basic 6 Applications Before They Fail You"
keywords: "vb6 to .net migration, visual basic 6 migration, vb6 modernisation, vb6 to c# conversion, legacy vb6 application"
buyer_stage: "Consideration"
target_persona: "IT Manager / CTO of a Manufacturer, Distributor or Public Organisation Running Visual Basic 6 Software"
---

# VB6 to .NET Migration: Replacing Visual Basic 6 Applications Before They Fail You

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "VB6 to .NET Migration: Replacing Visual Basic 6 Applications Before They Fail You",
  "description": "A practical guide to VB6 to .NET migration: Microsoft's support position on the Visual Basic 6 IDE and runtime, the real risks of staying, inventorying COM components, ActiveX controls and data access, migration strategies from automated conversion to rewrite and incremental replacement, choosing a target such as WinForms, WPF or web on .NET LTS releases, data migration, testing for behavioural equivalence, rollout and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-04-04",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/vb6-to-dotnet-migration"},
  "about": [{"@type": "Thing", "name": "Visual Basic 6"}, {"@type": "Thing", "name": "Legacy modernisation"}, {"@type": "Thing", "name": ".NET"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Microsoft: Support Statement for Visual Basic 6.0 on Windows", "url": "https://learn.microsoft.com/en-us/previous-versions/visualstudio/visual-basic-6/visual-basic-6-support-policy"},
    {"@type": "CreativeWork", "name": ".NET and .NET Core Support Policy", "url": "https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core"},
    {"@type": "CreativeWork", "name": "Microsoft Learn: Desktop Guide for Windows Forms", "url": "https://learn.microsoft.com/en-us/dotnet/desktop/winforms/overview/"},
    {"@type": "CreativeWork", "name": "Microsoft Learn: COM interop in .NET", "url": "https://learn.microsoft.com/en-us/dotnet/standard/native-interop/cominterop"},
    {"@type": "CreativeWork", "name": "Martin Fowler: Strangler Fig Application", "url": "https://martinfowler.com/bliki/StranglerFigApplication.html"}
  ]
}
</script>

A Dutch manufacturer of industrial pumps runs its order configuration and production planning on a Visual Basic 6 application built in the late 1990s. It works, and the people who use it every day know every quirk. But the developer who maintained it retired last year, the application only runs on carefully preserved Windows machines with specific ActiveX controls, reports depend on an old reporting tool, and nobody dares to change the pricing logic hidden in hundreds of forms. When the IT manager tried to install it on a new laptop, it failed with an error about a missing component. The board asks a simple question: how long can we keep running this, and what does it take to replace it?

Visual Basic 6 applications are still running in many organisations, often handling core processes. They are rarely broken, which is exactly why they are never replaced, until something forces the issue. This guide explains Microsoft's support position, the risks of staying, the migration options and how to move to modern .NET without losing decades of embedded business knowledge.

## Key Takeaways

- **The VB6 development environment has been unsupported since April 8, 2008.** Microsoft states there is no supported method to create or maintain VB6 applications.
- **The VB6 runtime is supported on supported Windows versions**, but only for serious regressions and critical security issues, and Microsoft strongly encourages migration.
- **The real risks are people, components and change**: knowledge loss, unsupported third-party controls and the inability to adapt the application safely.
- **Start with an inventory**: forms, modules, COM components, ActiveX controls, data access, reports and integrations.
- **Choose a migration strategy per part of the application**: automated conversion, rewrite, incremental replacement or retirement.
- **Target a supported .NET release**, preferably a Long Term Support version, and plan upgrades from the start.
- **Test for behavioural equivalence**, especially calculations, because the old code is often the only specification.

## Microsoft's Support Position

Microsoft's support statement for Visual Basic 6.0 distinguishes between the development environment and the runtime:

- **The IDE**: the Visual Basic 6.0 IDE and Visual Studio 6.0 IDE have not been supported since April 8, 2008. Microsoft writes that because there is no supported method to create or maintain VB6 applications, it strongly recommends replacing them with modern technology.
- **The runtime**: Microsoft's goal is "It Just Works" compatibility for existing VB6 applications on supported Windows versions. Key runtime files ship with Windows and are supported for the lifetime of supported Windows versions, but the support bar is limited to serious regressions and critical security issues for existing applications.

This means your application may keep running for a long time, but you are maintaining it with tools that are no longer supported, on a foundation that only receives critical fixes. Third-party controls and libraries used by the application are often in a worse position, with vendors that no longer exist.

## The Real Risks of Staying

Technical support is only part of the picture. The risks that usually trigger migration are:

- **Knowledge loss**: the developers who understand the code retire or leave, and VB6 skills are increasingly rare.
- **Unsupported components**: ActiveX controls and DLLs from vendors that disappeared, sometimes without installers or licences that can be found.
- **Deployment fragility**: installing the application on new machines requires registering components and specific configurations.
- **32-bit limitations**: VB6 applications are 32-bit, which limits memory and integration with modern 64-bit components.
- **Security**: old data access libraries, plain-text connection strings and no modern authentication.
- **Inability to change**: business changes, such as new pricing rules or e-invoicing requirements, become risky or impossible.
- **Integration gaps**: connecting to web shops, portals, APIs and cloud services is difficult from VB6.

## Step 1: Inventory the Application

A thorough inventory prevents surprises:

| Item | What to capture |
|---|---|
| Forms and modules | Number, size, complexity, which business processes they support |
| Business logic | Calculations, validations, rules embedded in forms and modules |
| COM components and DLLs | Own and third-party, versions, availability of source code |
| ActiveX controls (OCX) | Grids, charts, calendars, report viewers; vendor status |
| Data access | DAO, RDO or ADO, databases, stored procedures, connection handling |
| Reports | Reporting tools used, number of reports, who uses them |
| Integrations | Files, shared folders, other databases, devices, printers |
| Users and usage | Who uses which screens, how often, which features are obsolete |

Usage analysis is valuable: in long-lived applications, a significant share of screens and reports is often no longer used. Do not migrate what nobody needs.

## Step 2: Choose a Migration Strategy

There is no single right approach. Common strategies:

| Strategy | Description | Strengths | Risks |
|---|---|---|---|
| Automated conversion | Tools convert VB6 code to VB.NET or C# | Fast for large codebases, preserves logic | Converted code keeps old structure; needs significant cleanup |
| Manual rewrite | New application built from requirements and old code | Modern architecture, clean code | Highest effort; risk of missing hidden rules |
| Incremental replacement | Replace modules step by step, old and new side by side | Lower risk, value delivered early | Temporary integration between old and new |
| Replace with standard software | Use an ERP or SaaS product | Less custom code to maintain | Business processes must adapt; data migration |
| Retire | Remove unused functions entirely | Cheapest | Requires certainty that nobody needs them |

Many successful migrations combine these: retire unused parts, replace commodity functions with standard software, convert stable logic and rewrite the parts that need to change.

## Incremental Replacement in Practice

The strangler fig approach, described by Martin Fowler, replaces a legacy system gradually by building new functionality around it until the old system can be switched off. For a VB6 application, this can mean:

1. Moving business logic and data access into a new .NET service or library.
2. Building new screens, for example as a web application, for one process at a time.
3. Letting the VB6 application and the new application share the database during the transition.
4. Calling new .NET components from VB6 through COM interop where useful, a mechanism .NET supports for interoperability with COM.
5. Switching users over process by process and removing old forms as they are replaced.

This approach delivers value early and reduces the risk of a big-bang go-live, at the cost of managing two systems for a while.

## Choosing the Target Platform

Options on modern .NET:

- **Windows Forms on .NET**: the closest equivalent to VB6 forms, fast for data-entry-heavy desktop applications, and supported on current .NET releases.
- **WPF**: richer desktop user interfaces, more effort to build.
- **Web application**: browser-based, no installation, accessible from anywhere, easier to integrate with portals and mobile devices; requires a different interaction design.
- **Hybrid**: a desktop client for heavy data entry or device integration, with web screens for occasional users.

Choose C# as the language for new code unless there are strong reasons for VB.NET; the ecosystem, documentation and talent pool are larger.

Target a supported .NET release. Microsoft's support policy distinguishes Long Term Support (LTS) releases, supported for three years, and Standard Term Support (STS) releases, supported for two years. For business applications, start on the current LTS release and plan to upgrade to each following LTS version, which is far easier than the jump from VB6.

## Data Access and Databases

VB6 applications often use DAO, RDO or ADO with Access databases, SQL Server or other databases. During migration:

- Move data access to a modern approach, such as an ORM or well-structured data access layer.
- Replace Access databases with a server database where multiple users or integrations are involved.
- Review stored procedures: keep stable ones, move business logic into application code where it needs to change.
- Remove plain-text credentials and use proper authentication.
- Fix data quality issues that the old application tolerated.

## ActiveX Controls and Third-Party Components

Third-party controls are often the hardest part. For each control, decide whether a modern equivalent exists, such as standard .NET grids and charting libraries, whether the vendor offers a .NET version, or whether its behaviour must be rebuilt. Pay special attention to controls with embedded logic, such as grids with custom calculations or report viewers with hard-coded layouts.

## Reports

Reports are frequently underestimated. Inventory all reports, identify which are still used and decide per report whether to rebuild it in a modern reporting tool, replace it with a dashboard or retire it. Business users care deeply about report layouts that have looked the same for twenty years; involve them early.

## Extracting Business Rules

In old VB6 applications, the code is often the only documentation. Business rules are spread across form events, modules and stored procedures. Before or during migration:

- Identify critical calculations, such as pricing, configuration, planning and tax.
- Document them in plain language with examples, together with key users.
- Write characterisation tests: record inputs and outputs of the old application and use them to verify the new one.
- Decide consciously which rules to keep, change or remove.

AI-assisted code analysis can speed up understanding of large VB6 codebases, for example by summarising modules and tracing where a variable is used, but findings must be verified by developers and key users.

## Testing for Behavioural Equivalence

The new application must produce the same results as the old one where that matters. Effective approaches include:

- Parallel runs, where both applications process the same cases and outputs are compared.
- Golden datasets with known correct outcomes for calculations.
- Automated regression tests for business rules in the new code.
- User acceptance testing by key users with real scenarios, including rare edge cases.

Differences are not always errors; sometimes the old application had bugs that users worked around. Decide case by case and document decisions.

## Rollout and Change Management

Users of long-lived applications are often highly efficient with the old screens and keyboard shortcuts. A new application that is "modern" but slower for daily data entry will meet resistance. Involve power users in design, preserve efficient workflows where possible, train early and plan a period of parallel use or quick rollback for critical processes.

## Running VB6 Safely Until Migration Is Complete

Migrations take time, and the old application must keep running in the meantime. Reduce the risk during the transition:

- **Preserve installers and components**: collect every OCX, DLL, installer and licence key in a controlled repository, with documented installation steps.
- **Standardise the runtime environment**: a documented, reproducible Windows image or application virtualisation, so a broken laptop does not stop the business.
- **Back up the source code and build environment**: make sure the latest source code is the version actually running, and that it can still be compiled somewhere.
- **Restrict network exposure**: VB6 applications were not designed for today's threat landscape; limit access to the database and avoid exposing components to the internet.
- **Freeze non-essential changes**: every change to the old code adds to the migration scope and risk.
- **Document workarounds**: the manual steps users take around known bugs are valuable requirements for the new system.

## Security and Deployment Gains

Migration is an opportunity to fix problems the old architecture could not solve. Typical improvements include central authentication with the organisation's identity provider, role-based authorisation instead of hidden menu items, encrypted connections to the database, secrets stored outside the code, audit logging of important changes and automated deployment instead of manual installations on each machine. For desktop clients on modern .NET, deployment can be automated with packaging tools and centrally managed updates; for web applications, there is nothing to install on client machines at all.

## Team and Skills

A successful VB6 migration needs a mix of skills: developers who can still read VB6 and understand COM and old data access libraries, modern .NET developers, a business analyst who works closely with key users and testers who build the characterisation test sets. If the original developers are still available, even part-time, involve them as advisers; an hour of their explanation can save days of reverse engineering. Plan knowledge transfer so that the organisation is not dependent on a single person again after the migration.

## Budget and Timeline Drivers

Effort depends less on lines of code than on complexity: the number of third-party controls, the amount of hidden business logic, data quality, reporting needs and integrations. A structured assessment of the codebase, typically taking a few weeks, provides a much more reliable estimate than counting forms. Budget for testing and data migration; they are often as large as the development itself.

## A Worked Example: Pump Configuration Moves to .NET

Return to the pump manufacturer. An assessment shows that about a third of the forms are no longer used, two third-party controls come from vendors that no longer exist and the pricing and configuration logic is the heart of the system. The team chooses incremental replacement. First, pricing and configuration rules are extracted into a .NET library with characterisation tests based on thousands of historical configurations. The VB6 application calls the new library through COM interop, proving equivalence in production. Next, a web-based configurator replaces the order screens, followed by planning screens in Windows Forms for the production office. Reports are rebuilt in a modern reporting tool after users selected the ones they still need. Eighteen months later, the VB6 application is switched off, the new system runs on the current .NET LTS release and the company can change pricing rules safely.

## Common Mistakes

- Waiting until the application or a critical component fails.
- Migrating every form and report without checking usage.
- Assuming automated conversion produces maintainable code without cleanup.
- Rewriting from scratch without extracting hidden business rules.
- Ignoring third-party ActiveX controls until late in the project.
- Targeting an out-of-support or short-lived .NET version.
- Underestimating reports and data migration.
- Designing new screens that slow down expert users.
- No parallel run or characterisation tests for critical calculations.

## How Manifera Modernises VB6 Applications

Manifera migrates Visual Basic 6 applications to modern .NET: codebase assessments, business rule extraction, characterisation testing, incremental replacement with COM interop, Windows Forms and web targets, data and report migration and rollout support. We preserve the knowledge in your legacy software while giving it a future. Our engineers in Ho Chi Minh City carry out these migrations, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: IT manager) Will our VB6 application stop working?

Not necessarily soon. The runtime is supported on supported Windows versions for serious issues, but the development tools are unsupported and third-party components may fail on new systems.

### (Scenario: CFO) Is automated conversion cheaper than a rewrite?

Often initially, but converted code needs cleanup to be maintainable. Many projects combine conversion of stable logic with rewriting of parts that must change.

### (Scenario: CTO) Should we move to a desktop or web application?

Web suits broad access and integration; Windows Forms suits intensive data entry and device integration. A hybrid is common.

### (Scenario: Key user) Will the new system calculate prices the same way?

It should, where intended. Characterisation tests and parallel runs compare old and new results before go-live.

### (Scenario: Board member) How long does a VB6 migration take?

It depends on complexity, components and data. An assessment of a few weeks gives a reliable plan; incremental migrations often deliver value within months.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: IT manager) Will our VB6 application stop working?", "acceptedAnswer": {"@type": "Answer", "text": "Not necessarily soon, but tools are unsupported and components may fail."}},
    {"@type": "Question", "name": "(Scenario: CFO) Is automated conversion cheaper than a rewrite?", "acceptedAnswer": {"@type": "Answer", "text": "Initially often, but converted code needs cleanup."}},
    {"@type": "Question", "name": "(Scenario: CTO) Should we move to a desktop or web application?", "acceptedAnswer": {"@type": "Answer", "text": "Web for access and integration, desktop for intensive data entry; hybrid is common."}},
    {"@type": "Question", "name": "(Scenario: Key user) Will the new system calculate prices the same way?", "acceptedAnswer": {"@type": "Answer", "text": "Yes where intended, verified by characterisation tests and parallel runs."}},
    {"@type": "Question", "name": "(Scenario: Board member) How long does a VB6 migration take?", "acceptedAnswer": {"@type": "Answer", "text": "It depends on complexity; an assessment provides a reliable plan."}}
  ]
}
</script>
