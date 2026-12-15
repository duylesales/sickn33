---
title: "PHP 8 Upgrade: Moving Legacy PHP Applications to a Supported Version Without Breaking Production"
keywords: "php 8 upgrade, php 7.4 to php 8 migration, legacy php upgrade, php end of life, php modernisation"
buyer_stage: "Consideration"
target_persona: "CTO / IT Manager Responsible for a Custom PHP Application, Portal or Webshop"
---

# PHP 8 Upgrade: Moving Legacy PHP Applications to a Supported Version Without Breaking Production

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "PHP 8 Upgrade: Moving Legacy PHP Applications to a Supported Version Without Breaking Production",
  "description": "A practical guide to a PHP 8 upgrade for custom PHP applications: the PHP release lifecycle and end-of-life dates, risks of running unsupported versions, assessing the codebase and dependencies, static analysis with PHPStan and PHPCompatibility, automated refactoring with Rector, breaking changes from PHP 7.4 to 8.x, frameworks and extensions, testing without a test suite, infrastructure, rollout and a sustainable upgrade rhythm.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-04-04",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/php-8-upgrade"},
  "about": [{"@type": "Thing", "name": "PHP"}, {"@type": "Thing", "name": "Software upgrade"}, {"@type": "Thing", "name": "Legacy modernisation"}],
  "citation": [
    {"@type": "CreativeWork", "name": "PHP: Supported Versions", "url": "https://www.php.net/supported-versions.php"},
    {"@type": "CreativeWork", "name": "PHP: Unsupported Branches", "url": "https://www.php.net/eol.php"},
    {"@type": "CreativeWork", "name": "PHP Manual: Migrating from PHP 7.4.x to PHP 8.0.x", "url": "https://www.php.net/manual/en/migration80.php"},
    {"@type": "CreativeWork", "name": "PHP Manual: Migrating from PHP 8.3.x to PHP 8.4.x", "url": "https://www.php.net/manual/en/migration84.php"},
    {"@type": "CreativeWork", "name": "Rector", "url": "https://getrector.com/"},
    {"@type": "CreativeWork", "name": "PHPStan", "url": "https://phpstan.org/"},
    {"@type": "CreativeWork", "name": "PHPCompatibility", "url": "https://github.com/PHPCompatibility/PHPCompatibility"}
  ]
}
</script>

A Dutch insurance intermediary runs its customer portal and back-office on a custom PHP application built over twelve years by several developers and agencies. It runs on PHP 7.4, on a server that the hosting provider has announced it will stop supporting. Two libraries for PDF generation and payments no longer receive updates for this PHP version, and a recent penetration test flagged the outdated runtime as a high-risk finding. The CTO knows an upgrade is unavoidable, but the application has hardly any automated tests, and a previous attempt to switch PHP versions on a test server produced hundreds of warnings and a broken quotation module.

Many business-critical applications are written in PHP, and many run on versions that no longer receive security fixes. Upgrading is rarely a single switch: it touches code, dependencies, frameworks, extensions and infrastructure. This guide explains how to plan and execute a PHP 8 upgrade safely, and how to make the next upgrade routine instead of a project.

## Key Takeaways

- **PHP branches have a fixed lifecycle**: about two years of active support followed by two years of security fixes only, after which they reach end of life.
- **Running an end-of-life PHP version means no security fixes**, increasing risk for any application exposed to the internet.
- **Assess before you change**: PHP version, framework, dependencies, extensions, test coverage and infrastructure.
- **Static analysis and automated refactoring** with tools such as PHPStan, PHPCompatibility and Rector find and fix many issues quickly.
- **Breaking changes from PHP 7.4 to 8.x** are well documented in the official migration guides; most issues are predictable.
- **Build a safety net of tests** before upgrading, even if the application has none today.
- **Upgrade in steps and keep upgrading**, aligned with PHP's annual release cycle.

## The PHP Release Lifecycle

PHP publishes a new minor release each year, usually in November. The official supported versions page shows that each branch receives active support, with bug and security fixes and regular releases, followed by a period of security fixes only, for critical security issues. After that, the branch reaches end of life and users are advised to upgrade as soon as possible, because they may be exposed to unpatched vulnerabilities.

According to PHP's unsupported branches page, PHP 7.4 reached end of life on 28 November 2022, PHP 8.0 on 26 November 2023 and PHP 8.1 on 31 December 2025. The supported versions page lists PHP 8.2 with security support until 31 December 2026, PHP 8.3 until 31 December 2027, PHP 8.4 until 31 December 2028, PHP 8.5 until 31 December 2029 and PHP 8.6, released in November 2026, until 31 December 2030.

| Branch | Security support until | Status in April 2027 |
|---|---|---|
| 7.4 | 28 November 2022 | End of life |
| 8.0 | 26 November 2023 | End of life |
| 8.1 | 31 December 2025 | End of life |
| 8.2 | 31 December 2026 | End of life |
| 8.3 | 31 December 2027 | Security fixes only |
| 8.4 | 31 December 2028 | Security fixes only |
| 8.5 | 31 December 2029 | Active support |
| 8.6 | 31 December 2030 | Active support |

For an upgrade project starting in 2027, target a branch with active support, such as PHP 8.5 or 8.6, so you have several years before the next mandatory move.

## Why Staying on an Old Version Is Risky

- **Security**: vulnerabilities in the PHP runtime are no longer fixed in end-of-life branches.
- **Dependencies**: libraries drop support for old PHP versions, so you cannot install security updates for them either.
- **Hosting**: hosting providers and operating system distributions phase out old PHP packages.
- **Compliance**: audits, penetration tests and customer security questionnaires increasingly flag outdated runtimes.
- **Developer availability**: developers prefer modern PHP; maintaining old code is less attractive and slower.
- **Performance and features**: newer versions bring performance improvements and language features that make code safer and clearer.

## Step 1: Assessment

Start by understanding what you have:

| Area | Questions |
|---|---|
| PHP version and configuration | Current version, php.ini settings, enabled extensions |
| Framework | Custom, Symfony, Laravel, CodeIgniter, Zend/Laminas or a CMS; which version |
| Dependencies | Composer packages and versions; libraries copied into the codebase without Composer |
| Extensions | Native extensions such as mcrypt, imagick or database drivers; availability for the target version |
| Code size and style | Amount of code, use of global functions, dynamic features, old patterns |
| Tests | Unit, integration and end-to-end tests; coverage of critical flows |
| Infrastructure | Servers, containers, CI/CD, cron jobs, queue workers |
| Integrations | External APIs, payment providers, file exchanges |

Code that was copied into the project without a package manager, abandoned libraries and old framework versions are usually the biggest effort drivers, more than the PHP language changes themselves.

## Step 2: Static Analysis

Static analysis tools find problems without running the code:

- **PHPCompatibility**, a set of rules for PHP_CodeSniffer, checks code for compatibility with specific PHP versions and reports removed functions, changed behaviour and new reserved words.
- **PHPStan** describes itself as finding bugs in code without writing tests. It scans the whole codebase for type errors, undefined methods and other issues. Start at a low strictness level and raise it gradually, using a baseline to accept existing issues while preventing new ones.

Run these tools in CI from the start of the project. They give you a measurable backlog and show progress as issues are fixed.

## Step 3: Automated Refactoring With Rector

Rector is a tool for automated PHP code upgrades and refactoring. It applies rule sets that transform code, for example to replace deprecated functions, add type declarations or adopt newer syntax, across the entire codebase. Used carefully, it saves weeks of manual work:

- Apply rule sets in small batches and review the changes.
- Commit each batch separately, so problems can be traced.
- Run tests and static analysis after each batch.
- Use Rector to upgrade framework-specific code where rule sets exist.

## Breaking Changes to Expect

The PHP manual provides migration guides for each version, covering backward-incompatible changes, deprecations and new features. The move from PHP 7.4 to 8.0 contains the most significant changes. Common problem areas in older codebases include:

- **Stricter handling of types and errors**: many situations that produced warnings now throw errors, so hidden bugs surface.
- **String and number comparisons**: comparison semantics changed in PHP 8.0, which can affect conditions that relied on loose comparisons.
- **Removed and changed functions**: functions removed or changed in earlier versions must be replaced.
- **Named arguments and parameter names**: code calling functions dynamically can be affected.
- **Deprecations in later 8.x versions**: for example around dynamic properties and implicit nullable parameter types, which become warnings first and may become errors later.

Read the migration guide for every version you cross, not only the target version.

## Frameworks and Libraries

If the application uses a framework, the framework version often determines the path:

- Upgrade the framework to a version that supports the target PHP version, following its upgrade guides, often in several steps.
- Replace abandoned libraries with maintained alternatives.
- Move libraries that were copied into the codebase to Composer, so they can be updated.
- Check native extensions; some old extensions are no longer available and must be replaced with libraries.

For custom frameworks built in-house, consider whether parts can be replaced with maintained components, such as Symfony components for routing, HTTP handling or console commands.

## Testing Without an Existing Test Suite

Most legacy PHP applications have few tests. Build a safety net before changing the PHP version:

- **End-to-end smoke tests** for critical journeys: login, search, quotation, checkout, payment and key back-office actions, using a browser automation tool.
- **Characterisation tests** for important calculations: record inputs and outputs on the current version and compare them on the new one.
- **HTTP-level comparison**: run the same requests against the old and new environments and compare responses.
- **Log analysis**: enable all deprecation notices and warnings in a test environment and treat them as a backlog.
- **Production traffic replay** where privacy rules allow, using anonymised requests.

These tests remain valuable after the upgrade and make future upgrades much cheaper.

## Infrastructure and Deployment

A PHP upgrade is a good moment to modernise how the application runs:

- Use containers or infrastructure as code, so environments are reproducible and the PHP version is explicit.
- Run old and new versions side by side in test, with identical configuration apart from PHP.
- Check php.ini differences, OPcache settings and extension configuration.
- Update cron jobs, queue workers and command-line scripts, which are often forgotten.
- Automate deployments, so rollback is a single step.

## Estimating the Effort

Upgrade estimates based on lines of code are unreliable. Better drivers are:

| Driver | Low effort | High effort |
|---|---|---|
| Distance between versions | One or two minor versions | From PHP 5.x or 7.x to current 8.x |
| Framework | Maintained framework with upgrade guides | Custom or abandoned framework |
| Dependencies | Managed with Composer, maintained | Copied into the codebase, abandoned |
| Native extensions | Standard extensions | Removed or rare extensions |
| Tests | Automated tests for critical flows | No tests at all |
| Code style | Typed, modern code | Heavy use of globals, dynamic features, suppressed errors |

A short assessment, running static analysis and a trial upgrade on a test environment, usually reveals most of the work within one or two weeks. Use it to plan the project in phases: safety net, dependencies and framework, language-level fixes, infrastructure and rollout.

## CMS and Plugin-Based Applications

Many PHP applications are built on a CMS or e-commerce platform with custom plugins and themes. In that case, the platform's own compatibility matrix determines the path: upgrade the platform core to a version supporting the target PHP version, then check every plugin and theme. Commercial plugins without updates for modern PHP versions must be replaced, and custom plugins need the same static analysis and refactoring as any custom code. Test with a copy of the production database, because plugin settings and stored data can trigger code paths that are rarely used.

## Communicating With Stakeholders

An upgrade delivers little visible new functionality, which makes it hard to prioritise against feature requests. Explain it in business terms: reduced security risk, continued hosting support, compliance with customer security requirements and lower cost of future changes. Agree with product owners on a short feature freeze during the riskiest phase, and share progress through simple metrics, such as the number of static analysis issues remaining and the share of critical flows covered by tests.

## Rollout Strategies

- **Blue-green deployment**: deploy the upgraded application to a new environment and switch traffic, keeping the old environment ready for rollback.
- **Gradual traffic shift**: send a small share of traffic to the new version and increase it while monitoring errors.
- **Component-by-component**: for applications with separate parts, upgrade the back-office first and customer-facing parts later.

Monitor error logs, response times and key business metrics closely in the first days after the switch.

## Monitoring After the Switch

The first weeks after an upgrade reveal issues that tests missed, usually in rarely used code paths: an annual report, a cron job that runs at month end, an export for one specific customer. Prepare for this:

- Collect PHP errors and warnings centrally with an error tracking tool, grouped by type and location.
- Compare error rates, response times and business metrics such as completed quotations or orders with the period before the upgrade.
- Keep the old environment available for quick rollback until month-end and other periodic processes have run successfully.
- Agree who triages new errors daily during the first weeks.

Once the new version has run stably through a full business cycle, decommission the old environment and remove compatibility workarounds that are no longer needed.

## Performance and Feature Benefits

Modern PHP versions bring performance improvements, including the JIT compiler introduced in PHP 8.0, and language features such as union types, enums, readonly properties, match expressions and named arguments. These features make code more explicit and safer. Use the upgrade to adopt them gradually in new and refactored code, without rewriting everything at once.

## Security Improvements Along the Way

While upgrading, address common security issues in legacy PHP code: replace outdated password hashing with PHP's password hashing functions, use prepared statements for database access, move secrets out of code into environment configuration, update session and cookie settings and enable security headers. A penetration test after the upgrade confirms the improvement.

## Making the Next Upgrade Routine

The most expensive PHP upgrades are the ones postponed for years. After this project:

- Keep static analysis and tests in CI.
- Update Composer dependencies regularly, for example monthly, with automated tooling.
- Plan a PHP minor upgrade each year after the November release has matured.
- Track the supported versions page and end-of-life dates in your IT roadmap.
- Budget a fixed amount of maintenance time per quarter.

## A Worked Example: An Insurance Portal on a Supported PHP Version

Return to the insurance intermediary. The assessment shows a custom framework, forty Composer packages, three libraries copied into the codebase and no tests. The team first builds end-to-end smoke tests for the portal and characterisation tests for premium calculations, based on thousands of recorded quotations. PHPCompatibility and PHPStan establish a baseline of issues; Rector fixes most deprecated patterns automatically in reviewed batches. The PDF and payment libraries are replaced with maintained alternatives, copied libraries move to Composer and the application is containerised. After testing on the new version, traffic is shifted gradually to the upgraded environment. The quotation module works, the penetration test finding is closed and the team now upgrades PHP every year with a few days of work.

## Common Mistakes

- Waiting until the hosting provider removes the old PHP version.
- Upgrading PHP without upgrading frameworks and dependencies.
- Targeting a version that is already in security-only support.
- Changing the version without tests or characterisation of critical calculations.
- Ignoring deprecation notices until they become errors.
- Applying automated refactoring in one huge commit.
- Forgetting cron jobs, workers and command-line scripts.
- No rollback plan for the production switch.
- Treating the upgrade as a one-off instead of starting an upgrade rhythm.

## How Manifera Upgrades PHP Applications

Manifera upgrades and modernises PHP applications: assessments, test safety nets, static analysis with PHPStan and PHPCompatibility, automated refactoring with Rector, framework and dependency upgrades, containerisation, gradual rollouts and ongoing maintenance with an annual upgrade rhythm. Our engineers in Ho Chi Minh City carry out these upgrades, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [web application development services](https://www.manifera.com/services/web-app-develop/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO) Which PHP version should we upgrade to?

A version with active support, so you have several years before the next mandatory upgrade. In 2027 that means PHP 8.5 or 8.6.

### (Scenario: IT manager) Can we skip versions, for example from 7.4 straight to 8.5?

Yes, but read every migration guide in between, and upgrade frameworks and dependencies to versions that support the target.

### (Scenario: CFO) Why is the upgrade so expensive when PHP is free?

The effort lies in code, dependencies, frameworks and testing. Regular small upgrades are much cheaper than one large upgrade after years.

### (Scenario: Developer) We have no tests. Where do we start?

With end-to-end smoke tests for critical journeys and characterisation tests for important calculations, before changing anything.

### (Scenario: Security officer) Is running an end-of-life PHP version a real risk?

Yes. End-of-life branches receive no security fixes, and dependencies stop supporting them, so vulnerabilities accumulate.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO) Which PHP version should we upgrade to?", "acceptedAnswer": {"@type": "Answer", "text": "A version with active support, such as PHP 8.5 or 8.6 in 2027."}},
    {"@type": "Question", "name": "(Scenario: IT manager) Can we skip versions, for example from 7.4 straight to 8.5?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, after reading all intermediate migration guides and upgrading dependencies."}},
    {"@type": "Question", "name": "(Scenario: CFO) Why is the upgrade so expensive when PHP is free?", "acceptedAnswer": {"@type": "Answer", "text": "Code, dependencies, frameworks and testing drive the effort."}},
    {"@type": "Question", "name": "(Scenario: Developer) We have no tests. Where do we start?", "acceptedAnswer": {"@type": "Answer", "text": "End-to-end smoke tests and characterisation tests first."}},
    {"@type": "Question", "name": "(Scenario: Security officer) Is running an end-of-life PHP version a real risk?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, no security fixes are released for it."}}
  ]
}
</script>
