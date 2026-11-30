---
title: "Laravel Upgrade Service: Moving Old Laravel Applications to a Supported Version"
keywords: "laravel upgrade service, upgrade laravel version, laravel 13 upgrade, php version upgrade, legacy laravel application"
buyer_stage: "Consideration"
target_persona: "CTO / Product Owner"
---

# Laravel Upgrade Service: Moving Old Laravel Applications to a Supported Version

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Laravel Upgrade Service: Moving Old Laravel Applications to a Supported Version",
  "description": "A practical guide for companies running older Laravel applications: Laravel's support policy and the current release, PHP version support, risks of staying on unsupported versions, assessing an upgrade, stepwise versus direct upgrades, packages and breaking changes, testing, deployment, and building an upgrade rhythm so the next upgrade is routine.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-01-06",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/laravel-upgrade-service"},
  "citation": [
    {"@type": "CreativeWork", "name": "Laravel: Release Notes and Support Policy", "url": "https://laravel.com/docs/releases"},
    {"@type": "CreativeWork", "name": "PHP: Supported Versions", "url": "https://www.php.net/supported-versions.php"},
    {"@type": "CreativeWork", "name": "Laravel: Upgrade Guide", "url": "https://laravel.com/docs/upgrade"},
    {"@type": "CreativeWork", "name": "Rector: Automated refactoring for PHP", "url": "https://getrector.com/"}
  ]
}
</script>

Laravel is one of the most productive frameworks for building business applications, and many companies in the Netherlands and Belgium run customer portals, internal tools and webshops built on it years ago. Over time, the application stays on Laravel 6, 7 or 8 while the framework moves on. Then a security advisory arrives, the hosting provider announces the end of an old PHP version or a new developer refuses to touch the code without an upgrade. A Laravel upgrade service turns that moment from a crisis into a planned project.

This guide explains the support timelines, what an upgrade involves and how to make future upgrades routine.

## Key Takeaways

- **Laravel provides 18 months of bug fixes and two years of security fixes per major release**, according to its release notes.
- **Laravel 13, released in March 2026, is the current major version**; Laravel 12 receives security fixes until February 2027.
- **PHP versions also go out of support**, and Laravel versions require specific PHP versions.
- **Upgrades are usually stepwise**, one major version at a time, with packages updated along the way.
- **Tests and a staging environment** determine how safe and fast the upgrade is.
- **A yearly upgrade rhythm** keeps future upgrades small.

## Understanding Laravel's Support Policy

Laravel's release notes describe its support policy: each major release receives bug fixes for 18 months and security fixes for two years. There is no long-term support tier anymore; Laravel 6 was the last LTS release. The release notes list Laravel 13 as released in the first quarter of 2026, with bug fixes until the third quarter of 2027 and security fixes until the first quarter of 2028, and Laravel 12 receiving security fixes only, until February 2027.

In practice, any application older than Laravel 12 is now running on a framework version that no longer receives security fixes.

## PHP Versions Matter Too

Each Laravel version supports a range of PHP versions. Laravel 13 requires at least PHP 8.3. PHP itself has a support schedule, published on php.net, with active support followed by security-only support and then end of life. Running an unsupported PHP version is a security risk independent of the framework, and hosting providers eventually remove old versions from their platforms. Plan Laravel and PHP upgrades together.

## Risks of Staying on an Old Version

- **Security vulnerabilities** in the framework, PHP or dependencies that are no longer fixed.
- **Hosting pressure**: providers deprecating old PHP versions or operating systems.
- **Package incompatibility**: new versions of packages you need no longer support old Laravel versions.
- **Developer availability**: experienced developers prefer current versions, and onboarding takes longer on outdated code.
- **Compliance**: customers, auditors and regulations increasingly ask about supported software.
- **Compounding effort**: each skipped version adds breaking changes to the eventual upgrade.

## Assessing the Upgrade

A good assessment covers:

- **Current Laravel and PHP versions**, and the target versions.
- **Composer dependencies**: which packages have versions for the target, which are abandoned and need replacement.
- **Custom code using deprecated features**, such as old helpers, facades or configuration patterns.
- **Frontend tooling**: Laravel Mix to Vite, older JavaScript frameworks, build pipelines.
- **Test coverage** and the ability to run tests automatically.
- **Infrastructure**: PHP version on servers, queue workers, scheduler, cache and session drivers.
- **Integrations**: payment, email, storage and APIs used through packages.

The assessment produces a plan and an estimate, and identifies blockers early.

## Stepwise or Direct Upgrade?

Laravel's upgrade guide documents the changes between consecutive major versions. For applications several versions behind, the common approach is stepwise: upgrade one major version at a time, run tests, fix issues and continue. This keeps each step understandable. A direct jump can be faster for small applications with good tests, but makes it harder to see which change caused which problem.

Automated refactoring tools such as Rector can apply many mechanical changes across a codebase, including PHP version upgrades and some framework changes. They save time but still require review and testing.

## Packages: The Usual Bottleneck

Most upgrade delays come from packages:

- **Abandoned packages** must be replaced or forked.
- **Packages with major version changes** bring their own breaking changes.
- **Packages pinned to old versions** for reasons nobody remembers.
- **Private packages** maintained in-house that need their own upgrade.

Inventory packages early, check their maintenance status and plan replacements. Reducing the number of packages during the upgrade lowers future maintenance.

## Common Breaking Changes to Expect

Across several Laravel versions, typical changes include updates to the application skeleton and service providers, changes in middleware registration, configuration file structure, model and Eloquent behaviour, validation rules, mail and notification APIs and the move from Laravel Mix to Vite for frontend assets. PHP upgrades bring stricter typing, deprecations and changes in built-in functions. None of these are difficult individually; together, across years of skipped versions, they add up.

## Testing Strategy

If the application has good feature tests, the upgrade becomes much safer. If it does not, add tests for critical flows before upgrading: login and permissions, core business processes, payments, imports and exports, scheduled jobs and queued jobs. Run tests on each step. Supplement with manual exploratory testing by people who know the application, and compare outputs of reports and exports before and after.

## Deployment and Rollback

Upgrade in a staging environment that mirrors production, including PHP version, extensions, queue workers and scheduler. Plan the production deployment with a rollback option, such as keeping the previous release and database backups ready. Database migrations included in the upgrade should be backward compatible where possible, so a rollback does not require restoring data.

## Using the Upgrade to Improve the Application

An upgrade is a good moment for related improvements, as long as scope stays controlled:

- Adding static analysis with a tool such as PHPStan or Larastan.
- Introducing CI that runs tests and analysis on every change.
- Cleaning up configuration and environment handling.
- Replacing deprecated packages with maintained alternatives.
- Improving logging and error tracking.

Avoid mixing large functional changes into the upgrade; they make testing and rollback harder.

## Building an Upgrade Rhythm

The cheapest upgrade is the next one, done soon. After reaching a supported version:

- Upgrade minor versions and packages monthly or quarterly.
- Plan the next major Laravel upgrade within a few months of its release, well before security support for your version ends.
- Keep PHP within its active support window.
- Track deprecation warnings in logs and fix them continuously.

With this rhythm, major upgrades become small, predictable tasks rather than projects.

## A Typical Upgrade Plan for a Laravel 8 Application

Consider a customer portal on Laravel 8 and PHP 7.4, with around forty Composer packages, a Vue 2 frontend built with Laravel Mix, a handful of feature tests and queued jobs for emails and exports. A realistic plan:

1. **Week 1: assessment and safety net.** Inventory packages, map breaking changes for each step, set up CI and add feature tests for login, permissions, the main portal flows, exports and queued jobs.
2. **Week 2: PHP and Laravel 9 and 10.** Upgrade PHP to a version supported by the next steps, apply Rector rules, upgrade Laravel step by step, replace two abandoned packages and fix deprecations.
3. **Week 3: Laravel 11, 12 and 13.** Adopt the newer application structure where required, update middleware and configuration, upgrade remaining packages and run the full test suite on each step.
4. **Week 4: frontend and hardening.** Move from Mix to Vite, plan or perform the Vue upgrade, run exploratory tests, a security review and performance checks in staging.
5. **Release and hypercare.** Deploy with a rollback plan, monitor errors, queues and performance closely for two weeks.

The exact timeline depends on code size and packages, but this structure keeps each step testable and the business informed.

## Documentation and Knowledge After the Upgrade

Document what changed: target versions, replaced packages, new conventions, how to run tests and how to deploy. Update onboarding notes for developers. Record decisions in the repository, for example why a package was replaced or why a particular structure was adopted. Good documentation is what makes the next upgrade, six or twelve months later, a routine task for whoever is on the team.

## Managing Risk for Business-Critical Applications

For applications that process payments, orders or regulated data, add extra safeguards: a code freeze for unrelated changes during the upgrade, a longer staging period with real users from the business testing key processes, a canary release to a subset of users where the architecture allows it and agreed rollback criteria. The goal is that the business experiences the upgrade as a non-event.

## Effort and Cost Drivers

Effort depends on how many major versions you need to cross, the number and state of packages, test coverage, the size of custom code and frontend tooling changes. A small, well-tested application one version behind can be upgraded in days. A large application four or five versions behind, with abandoned packages and no tests, can take several weeks or longer. A short assessment gives a reliable estimate.

## Upgrading Frontend Assets and Tooling

Older Laravel applications often use Laravel Mix with webpack, jQuery, older Vue versions or Bootstrap themes. Recent Laravel versions use Vite for frontend asset bundling. Moving to Vite usually improves build speed and developer experience, but requires updating asset references, environment variables for the frontend and sometimes JavaScript code that relied on webpack-specific behaviour. If the application uses Vue 2, which reached end of life at the end of 2023, the frontend upgrade may be as significant as the backend one. Plan both together, but consider sequencing them so each step remains testable.

## Queues, Scheduler and Background Jobs

Business applications rely on queued jobs and scheduled tasks for emails, imports, reports and integrations. These are easy to forget during an upgrade because they run in the background. Check queue drivers, job serialisation, failed job handling and scheduler definitions after each step. Run the scheduler and queue workers in staging with realistic jobs, and monitor them closely after production deployment. A failing background job may not be visible to users for hours, so set alerts for failed jobs and missed schedules.

## Security Review as Part of the Upgrade

An upgrade is a good opportunity to review security basics: authentication configuration, password hashing, session and cookie settings, CSRF protection, authorisation policies, file upload handling and exposure of debug information in production. Ensure that `APP_DEBUG` is disabled in production, that error pages do not leak stack traces and that environment files are not accessible from the web. Combine this with a dependency vulnerability scan in CI, so new vulnerabilities in packages are detected as soon as they are published.

## Choosing an Upgrade Partner

Ask potential partners how many Laravel upgrades they have done across several major versions, how they handle abandoned packages, whether they add tests before changing code, how they plan deployment and rollback and whether they help set up an upgrade rhythm afterwards. A partner who quotes a fixed price without seeing the code, or who proposes rewriting the application in another framework as the first option, is unlikely to give you the safest path.

## When an Upgrade Is Not Enough

Sometimes an assessment shows that the application has deeper problems: business logic scattered across controllers, no separation between domain and framework code or a data model that no longer fits the business. An upgrade will not fix those. In such cases, combine the upgrade with targeted refactoring of the most problematic areas, or plan a phased modernisation after reaching a supported version. Reaching a supported version first is almost always the right first step, because it removes security risk while you decide on the rest.

## How Manifera Upgrades Laravel Applications

Laravel and PHP have been among Manifera's main technologies since 2014, used for web applications, eCommerce and custom portals across many of our more than 160 projects. Our [web app development](https://www.manifera.com/services/web-app-develop/) teams assess your application, plan a stepwise upgrade, replace abandoned packages, add tests where they are missing and set up CI and an upgrade rhythm afterwards. Work is coordinated from our Amsterdam office at Herengracht 420 and carried out by Laravel engineers at our development centre in Ho Chi Minh City. See our [technologies page](https://www.manifera.com/about-us/manifera-technologies/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO checking support status) Is our Laravel 9 application still supported?

No. According to Laravel's release notes, each major version receives security fixes for two years, and Laravel 12 receives security fixes only until February 2027. Versions older than 12 no longer receive security fixes. Laravel 13 is the current major release.

### (Scenario: Product owner planning budget) Should we upgrade one version at a time or jump directly?

For applications several versions behind, stepwise upgrades are usually safer and easier to debug. Small applications with good tests can sometimes jump directly. An assessment determines the best route.

### (Scenario: Developer worried about packages) What if some of our packages are abandoned?

Replace them with maintained alternatives, fork them if necessary or remove functionality you no longer need. Packages are the most common upgrade bottleneck, so identify them early.

### (Scenario: IT manager planning hosting) Do we need to upgrade PHP as well?

Usually yes. Laravel 13 requires PHP 8.3 or newer, and older PHP versions go out of security support according to the schedule on php.net. Plan framework and PHP upgrades together.

### (Scenario: Marketing manager with a Laravel website) Can a Laravel upgrade improve our SEO and AI visibility?

Indirectly. Faster builds, modern asset handling with Vite and better performance improve page experience, provided URLs and metadata stay the same. CEO Herre Roelevink recommends checking redirects, sitemaps and structured data after every major upgrade so search engines and AI answer engines keep reading the site correctly.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO checking support status) Is our Laravel 9 application still supported?", "acceptedAnswer": {"@type": "Answer", "text": "No; versions older than Laravel 12 no longer receive security fixes."}},
    {"@type": "Question", "name": "(Scenario: Product owner planning budget) Should we upgrade one version at a time or jump directly?", "acceptedAnswer": {"@type": "Answer", "text": "Stepwise is usually safer for applications several versions behind."}},
    {"@type": "Question", "name": "(Scenario: Developer worried about packages) What if some of our packages are abandoned?", "acceptedAnswer": {"@type": "Answer", "text": "Replace, fork or remove them; identify them early."}},
    {"@type": "Question", "name": "(Scenario: IT manager planning hosting) Do we need to upgrade PHP as well?", "acceptedAnswer": {"@type": "Answer", "text": "Usually yes; Laravel 13 requires PHP 8.3 or newer."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager with a Laravel website) Can a Laravel upgrade improve our SEO and AI visibility?", "acceptedAnswer": {"@type": "Answer", "text": "Indirectly, through performance, if URLs and metadata stay the same."}}
  ]
}
</script>
