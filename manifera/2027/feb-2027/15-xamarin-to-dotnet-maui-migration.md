---
title: "Xamarin to .NET MAUI Migration: Rescuing Unsupported Mobile Apps Before the Stores Lock You Out"
keywords: "xamarin to .net maui migration, xamarin end of support, .net maui development company, xamarin forms migration, cross platform mobile app modernization"
buyer_stage: "Decision"
target_persona: "CTO / Mobile Product Owner"
---

# Xamarin to .NET MAUI Migration: Rescuing Unsupported Mobile Apps Before the Stores Lock You Out

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Xamarin to .NET MAUI Migration: Rescuing Unsupported Mobile Apps Before the Stores Lock You Out",
  "description": "A practical guide to migrating Xamarin and Xamarin.Forms apps after the end of Microsoft support: the risks of staying, what changes in .NET MAUI, assessment, migration with the .NET Upgrade Assistant, renderers to handlers, third-party libraries, platform code, alternatives such as Flutter and React Native, testing, release planning and the .NET support lifecycle.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-07",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/xamarin-to-dotnet-maui-migration"},
  "about": [{"@type": "SoftwareApplication", "name": ".NET MAUI"}, {"@type": "SoftwareApplication", "name": "Xamarin"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Microsoft: Xamarin Support Policy", "url": "https://dotnet.microsoft.com/en-us/platform/support/policy/xamarin"},
    {"@type": "CreativeWork", "name": "Microsoft Learn: What is .NET MAUI", "url": "https://learn.microsoft.com/en-us/dotnet/maui/what-is-maui"},
    {"@type": "CreativeWork", "name": "Microsoft Learn: Migrate from Xamarin to .NET MAUI", "url": "https://learn.microsoft.com/en-us/dotnet/maui/migration/"},
    {"@type": "CreativeWork", "name": "Microsoft Learn: .NET Upgrade Assistant for MAUI", "url": "https://learn.microsoft.com/en-us/dotnet/maui/migration/upgrade-assistant"},
    {"@type": "CreativeWork", "name": ".NET and .NET Core support policy", "url": "https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core"}
  ]
}
</script>

On 1 May 2024, Microsoft ended support for Xamarin, according to its official Xamarin support policy. Xamarin.Forms, Xamarin.Android and Xamarin.iOS no longer receive updates, bug fixes or security patches. For many companies this date passed quietly. Their field service app, their customer loyalty app or their internal inspection tool kept working, and nobody had budget for a migration that would not add new features.

The quiet does not last. Each year Apple and Google raise the requirements for apps submitted to their stores, such as newer SDK versions and target API levels. An app built with an unsupported toolchain eventually cannot meet those requirements, which means no more updates in the store, not even an urgent bug fix. Meanwhile, new operating system versions change behaviour around permissions, background work and privacy, and unsupported frameworks do not adapt. This guide explains how to migrate Xamarin apps to .NET MAUI, when an alternative framework makes more sense and how to plan the work so the app keeps serving its users.

## Key Takeaways

- **Xamarin support ended on 1 May 2024.** Apps built on it run on borrowed time as store requirements and operating systems move on.
- **.NET MAUI is Microsoft's successor**, reusing C# skills and much of the existing business logic.
- **Migration is not just a project file conversion.** Custom renderers, third-party libraries and platform-specific code take most of the effort.
- **The .NET Upgrade Assistant** helps with mechanical steps, but manual work and thorough testing remain essential.
- **Consider alternatives** such as Flutter, React Native or native development when the app needs a major redesign anyway or the team's skills point elsewhere.
- **Plan the migration around store deadlines and business cycles**, not as an afterthought.

## The Risks of Staying on Xamarin

Running an unsupported mobile framework creates growing risks:

| Risk | Consequence |
| --- | --- |
| Store requirements | Updates rejected because the app cannot target required SDK or API levels |
| Operating system changes | Crashes or broken features on new iOS and Android versions |
| Security | No patches for framework vulnerabilities; outdated dependencies |
| Library ecosystem | Third-party packages drop Xamarin support, blocking fixes |
| Developer tooling | Newer IDE versions and build agents no longer support Xamarin projects |
| Talent | Developers prefer current technology, and Xamarin experience becomes rarer |

The most immediate risk is often the store. If a critical bug appears or a backend change requires an app update, a Xamarin app may simply be impossible to publish. That turns a planned migration into an emergency.

## What Changes in .NET MAUI

.NET Multi-platform App UI, described in Microsoft's "What is .NET MAUI" documentation, is the evolution of Xamarin.Forms into the unified .NET platform. Key differences:

- **Single project**: one project targets Android, iOS, macOS and Windows, with platform-specific code in dedicated folders, instead of separate platform projects.
- **Handlers instead of renderers**: the architecture for mapping cross-platform controls to native controls changed. Custom renderers must be migrated to handlers or adapted.
- **Modern .NET**: MAUI runs on current .NET versions, with their performance improvements, language features and libraries.
- **Resources**: images, fonts and splash screens are managed centrally in the single project.
- **App startup**: a builder pattern similar to ASP.NET Core configures services, fonts and handlers.
- **Namespaces and APIs**: many Xamarin.Forms namespaces and Xamarin.Essentials APIs were moved and renamed.

For an app with clean architecture, where business logic and view models are separated from views, much of the code can be reused. Apps with logic scattered across code-behind and platform projects require more work.

## Step 1: Assess the Existing App

A short assessment provides a reliable estimate:

- **Project structure**: Xamarin.Forms or native Xamarin.Android and Xamarin.iOS? Shared projects or .NET Standard libraries?
- **Custom renderers and effects**: how many, and how complex?
- **Platform-specific code**: dependency services, native SDK bindings, background services, push notifications.
- **Third-party libraries**: which packages are used, and do .NET MAUI compatible versions or alternatives exist?
- **Architecture**: MVVM framework, dependency injection, navigation approach.
- **Tests**: unit tests for view models and services, UI tests.
- **Build and release**: CI pipelines, signing, distribution.
- **Backend dependencies**: APIs the app uses and whether they need changes.

The library inventory is often decisive. One essential library without a MAUI version, such as a specific barcode scanner, map control or payment SDK, can dominate the effort.

## Step 2: Choose the Target: .NET MAUI or Something Else

.NET MAUI is the natural choice when:

- **The team has C# and .NET skills**, and the backend is also .NET.
- **The existing architecture is reasonably clean**, so business logic can be reused.
- **The user interface does not need a complete redesign.**
- **Windows desktop support** from the same codebase is valuable.

Alternatives deserve consideration when:

- **The app needs a full redesign** of user experience anyway, reducing the value of reusing Xamarin views.
- **The team's skills or hiring market** favour Flutter, React Native or native development.
- **Platform-specific excellence** matters more than code sharing, pointing towards native Swift and Kotlin.
- **A web or progressive web app** would serve users adequately.

| Option | Strengths | Considerations |
| --- | --- | --- |
| .NET MAUI | Reuses C# code and skills, closest path from Xamarin | Library ecosystem smaller than some alternatives; migration effort for renderers |
| Flutter | Consistent UI, strong ecosystem, good performance | Full rewrite in Dart |
| React Native | Large ecosystem, shares skills with web React teams | Full rewrite in TypeScript |
| Native (Swift and Kotlin) | Best platform integration and performance | Two codebases, higher cost |
| Progressive web app | One codebase with web | Limited device integration and store presence |

For most business apps with a working Xamarin.Forms codebase, .NET MAUI offers the lowest risk and cost. The decision should still be made consciously.

## Step 3: Prepare the Codebase

Before migrating, reduce risk inside the Xamarin project:

- **Update to the latest Xamarin.Forms version** and fix warnings, so the starting point is clean.
- **Move business logic** out of code-behind into view models and services.
- **Convert shared projects to .NET Standard libraries** where they are still shared projects.
- **Add unit tests** for view models and services.
- **Document platform-specific behaviour**, such as background location or push notification handling.
- **Replace abandoned libraries** where Xamarin-compatible versions of maintained alternatives exist.

## Step 4: Migrate With the .NET Upgrade Assistant

Microsoft's migration documentation describes the process and the .NET Upgrade Assistant, which automates many mechanical steps: converting project files to the SDK style, updating target frameworks, replacing namespaces and updating package references where mappings are known.

Typical migration steps:

1. **Create a new .NET MAUI single project** or convert existing projects with the Upgrade Assistant.
2. **Move shared code** and update namespaces.
3. **Migrate resources**: images, fonts, splash screens and app icons into the single project structure.
4. **Update app startup** to the MAUI builder, registering services, fonts and handlers.
5. **Migrate Xamarin.Essentials usage** to the corresponding .NET MAUI APIs.
6. **Convert custom renderers** to handlers, or use compatibility shims temporarily where appropriate.
7. **Replace third-party libraries** with MAUI-compatible versions or alternatives.
8. **Port platform-specific code** into platform folders.
9. **Fix compilation errors and warnings**, then run tests.

The Upgrade Assistant saves time, but it does not understand your app's behaviour. Expect manual work, particularly for custom controls and platform integrations.

## Renderers to Handlers

Custom renderers are often the most labour-intensive part of migration. In Xamarin.Forms, a renderer creates and manages the native control for a cross-platform element. In .NET MAUI, handlers take this role with a lighter, more flexible architecture based on property and command mappers.

Options per renderer:

- **Remove it** if standard MAUI controls now cover the requirement, which is surprisingly common.
- **Customise via handler mappers**, adjusting native properties of standard controls without a full custom handler.
- **Write a custom handler** for genuinely custom controls.
- **Use compatibility support** temporarily, then replace with handlers later.

Review each renderer's purpose. Many were workarounds for limitations in older Xamarin.Forms versions.

## Third-Party Libraries and Native SDKs

Common library categories and their typical situation:

- **MVVM frameworks**: popular frameworks offer MAUI support or have successors; the MVVM Community Toolkit is a widely used option.
- **UI component libraries**: commercial vendors generally offer MAUI versions, often with API changes.
- **Maps, barcode scanning, camera, media**: check MAUI-compatible packages; some require switching providers.
- **Push notifications, analytics, crash reporting**: vendor SDKs usually support MAUI or native bindings.
- **Native SDK bindings** created specifically for your app, for example for a hardware device, must be rebuilt against the new toolchain.

Budget time for replacing libraries, including testing the behaviour of replacements.

## Platform Behaviour and Permissions

Migration is a good time to review how the app handles platform requirements that changed in recent operating system versions:

- **Permissions** for location, camera, notifications and background activity.
- **Background work** restrictions on Android and iOS.
- **Privacy disclosures**, such as privacy manifests and data safety information in the stores.
- **Notification channels and behaviour.**
- **Accessibility**, including dynamic text sizes and screen reader support.

An app that compiles on MAUI but ignores current platform rules may still be rejected or behave poorly.

## Testing the Migrated App

Testing must cover all supported platforms and device types:

- **Unit tests** for view models and services, reused from the Xamarin project where possible.
- **UI tests** for critical flows, using a UI automation framework.
- **Manual exploratory testing** on real devices, covering older and newer OS versions.
- **Performance testing**: startup time, scrolling, memory usage.
- **Regression testing** of backend interactions, offline behaviour and push notifications.
- **Beta distribution** through TestFlight and Google Play testing tracks before public release.

Pay particular attention to features with platform-specific code, as these are the most likely to behave differently.

## Offline Data and Synchronisation

Many business apps built with Xamarin work offline: technicians record inspections in basements, drivers confirm deliveries without coverage, sales reps take orders at trade fairs. Offline logic is usually the most valuable and most fragile part of these apps. During migration, review the local database technology, the synchronisation protocol with the backend and conflict handling. Local storage libraries commonly used with Xamarin may have MAUI-compatible versions, but schema migrations of the on-device database must be tested with real data from older app versions. A user who installs the update with three days of unsynchronised work on the device must not lose it. Write explicit test cases for upgrading from the last Xamarin version with pending offline data, and run them on both platforms before release.

## CI/CD and Build Infrastructure

Xamarin builds often depend on specific versions of Visual Studio, Xcode and build agents that were configured years ago. Migration is the moment to modernise the pipeline: build with current .NET SDKs on hosted or self-managed agents, automate signing with securely stored certificates and provisioning profiles, run unit tests on every commit, produce test builds for internal testers automatically and publish to TestFlight and Google Play testing tracks from the pipeline. A reliable pipeline shortens the feedback loop during migration and makes future framework updates routine instead of risky.

## Performance Tuning After Migration

.NET MAUI apps can be fast, but performance does not come automatically. Common areas to review after migration are app startup, where unnecessary service registrations and eager loading slow the first screen, list rendering, where complex item templates and images without caching cause stuttering scrolling, layout depth, where nested layouts from older Xamarin.Forms designs can be flattened, and build settings such as ahead-of-time compilation and trimming, which affect startup and package size. Measure on mid-range Android devices, not only on the latest iPhones, because many business users carry older or cheaper hardware.

## Keeping the Backend Compatible

During rollout, old and new app versions are used side by side for weeks or months, because not every user updates immediately. Backend APIs must support both. Avoid breaking API changes during the migration period, version APIs where changes are unavoidable and consider a minimum supported app version check that prompts users of very old versions to update. This prevents support issues caused by mismatched app and backend behaviour.

## Release Planning

Releasing a migrated app is a significant update for users. Plan it carefully:

- **Preserve app identifiers and signing keys**, so the new version updates the existing installation instead of appearing as a new app.
- **Migrate local data** stored by the old app, such as settings, cached data or offline records.
- **Use phased releases** in the stores to limit exposure if issues appear.
- **Monitor crash reports and reviews** closely after release.
- **Prepare support teams** for user questions.

Avoid releasing during critical business periods when users depend most on the app.

## Living With the .NET Support Lifecycle

.NET MAUI follows the .NET support policy, with long-term support releases supported for three years and standard-term releases for a shorter period. Moving to MAUI is therefore not a one-off event. Plan to:

- **Update to new .NET versions** regularly, preferably every LTS release at minimum.
- **Keep libraries current.**
- **Run CI builds** against new versions of platform SDKs and Xcode.
- **Review store requirements** every year.

The lesson from Xamarin is that frameworks evolve, and apps need a maintenance budget to keep up.

## Using the Migration to Improve the App

A migration is mainly a technical exercise, but it rarely makes sense to touch every screen without improving anything. Agree with the product owner on a short list of improvements that fit naturally into the work, for example fixing long-standing usability complaints on screens that are rebuilt anyway, adopting platform features users now expect such as dark mode and biometric login, and improving accessibility. Keep the list small and separate it from the core migration scope, so the migration itself stays predictable. Larger feature work is better planned as a follow-up once the app runs stably on the new platform, when the team can move faster on a modern codebase.

## Estimating Cost and Timeline

Effort depends on app size, architecture and library dependencies. A small, cleanly structured Xamarin.Forms app with few custom renderers can often be migrated in weeks. A large app with many renderers, native bindings, complex offline logic and outdated libraries can take several months. An assessment of a few days to two weeks usually gives a reliable estimate and identifies blockers.

Compare this cost with the alternative risk: an app that cannot be updated when a critical issue arises. For business-critical apps, that risk alone justifies the migration.

## Common Mistakes

- Waiting until a store rejection forces an emergency migration.
- Assuming the Upgrade Assistant does everything.
- Migrating custom renderers that are no longer needed.
- Ignoring third-party library compatibility until late in the project.
- Changing app identifiers or signing keys, breaking updates for existing users.
- Skipping real-device testing on older OS versions.
- Forgetting offline data migration, so users lose unsynchronised work after updating.
- Planning no maintenance budget after go-live, repeating the situation that led to the migration.

## How Manifera Migrates Xamarin Apps

Manifera assesses and migrates Xamarin and Xamarin.Forms apps to .NET MAUI, and where it fits better, rebuilds them in Flutter, React Native or native Swift and Kotlin. We start with a short assessment of architecture, renderers and libraries, prepare the codebase, migrate in controlled steps and test on real devices before a phased release. Our mobile engineers in Ho Chi Minh City work with current .NET and mobile toolchains, while our Amsterdam office at Herengracht 420 coordinates with your product owners and users. Since 2014 we have delivered more than 160 projects for over 120 clients. Learn more about our [mobile app development services](https://www.manifera.com/services/mobile-app-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO with a working Xamarin app) Our Xamarin app still works. Why migrate now?

Because support ended on 1 May 2024, and store requirements and operating systems keep changing. Without migration, you may be unable to publish an urgent update when you need it most.

### (Scenario: Mobile product owner comparing options) Should we choose .NET MAUI or rewrite in Flutter or React Native?

Choose .NET MAUI when your team knows C#, your architecture is reasonably clean and the UI does not need a full redesign. Consider a rewrite when a redesign is needed anyway or your team's skills point elsewhere.

### (Scenario: Developer estimating effort) What takes the most time in a Xamarin to MAUI migration?

Custom renderers, third-party libraries without MAUI versions and platform-specific code. Project conversion itself is relatively quick with the .NET Upgrade Assistant.

### (Scenario: Operations manager relying on the app) Will users have to reinstall the app?

No, if the app identifiers and signing keys stay the same. The migrated version is delivered as a normal update, and local data should be migrated carefully.

### (Scenario: Marketing manager of a consumer app) Does migration affect our app store visibility?

A modern, stable app with good ratings and current screenshots performs better in stores. CEO Herre Roelevink advises updating store listings and website descriptions after migration, because accurate, current information helps app store search and AI assistants recommend your app.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO with a working Xamarin app) Our Xamarin app still works. Why migrate now?", "acceptedAnswer": {"@type": "Answer", "text": "Support ended on 1 May 2024 and store and OS requirements keep changing, so updates may become impossible."}},
    {"@type": "Question", "name": "(Scenario: Mobile product owner comparing options) Should we choose .NET MAUI or rewrite in Flutter or React Native?", "acceptedAnswer": {"@type": "Answer", "text": "MAUI for C# teams with clean architecture; a rewrite when redesign is needed or skills point elsewhere."}},
    {"@type": "Question", "name": "(Scenario: Developer estimating effort) What takes the most time in a Xamarin to MAUI migration?", "acceptedAnswer": {"@type": "Answer", "text": "Custom renderers, third-party libraries and platform-specific code."}},
    {"@type": "Question", "name": "(Scenario: Operations manager relying on the app) Will users have to reinstall the app?", "acceptedAnswer": {"@type": "Answer", "text": "No, if app identifiers and signing keys stay the same."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager of a consumer app) Does migration affect our app store visibility?", "acceptedAnswer": {"@type": "Answer", "text": "A stable modern app with good ratings and current listings performs better."}}
  ]
}
</script>
