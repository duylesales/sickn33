---
title: "Magento 2 Upgrade Service: Keeping Adobe Commerce and Magento Open Source Secure, Fast and Supported"
keywords: "magento 2 upgrade service, adobe commerce upgrade, magento security patches, magento php upgrade, magento maintenance partner"
buyer_stage: "Decision"
target_persona: "Head of E-commerce / IT Manager"
---

# Magento 2 Upgrade Service: Keeping Adobe Commerce and Magento Open Source Secure, Fast and Supported

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Magento 2 Upgrade Service: Keeping Adobe Commerce and Magento Open Source Secure, Fast and Supported",
  "description": "A practical guide to upgrading Magento 2 and Adobe Commerce: why staying current matters, the release and support lifecycle, security patches, PHP and infrastructure dependencies, assessing extensions and customisations, the upgrade process step by step, testing, performance, search engine changes, frontend themes, hosting, a worked example, ongoing maintenance and when to consider replatforming instead.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-01",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/magento-2-upgrade-service"},
  "about": [{"@type": "SoftwareApplication", "name": "Adobe Commerce"}, {"@type": "SoftwareApplication", "name": "Magento Open Source"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Adobe Experience League: Commerce lifecycle policy", "url": "https://experienceleague.adobe.com/en/docs/commerce-operations/release/planning/lifecycle-policy"},
    {"@type": "CreativeWork", "name": "Adobe Experience League: Commerce release versions", "url": "https://experienceleague.adobe.com/en/docs/commerce-operations/release/versions"},
    {"@type": "CreativeWork", "name": "Adobe Commerce developer documentation", "url": "https://developer.adobe.com/commerce/docs/"},
    {"@type": "CreativeWork", "name": "PHP: Supported versions", "url": "https://www.php.net/supported-versions.php"},
    {"@type": "CreativeWork", "name": "OpenSearch documentation", "url": "https://docs.opensearch.org/latest/"},
    {"@type": "CreativeWork", "name": "OWASP Top Ten", "url": "https://owasp.org/www-project-top-ten/"}
  ]
}
</script>

The webshop still works. Orders come in, the warehouse ships, the invoices go out. But the Magento installation behind it has not been upgraded in three years. The PHP version it runs on no longer receives security fixes, the search engine version is out of support, half the extensions have newer releases that require a newer Magento version, and every quarter Adobe publishes security patches that the team has not applied because "the last upgrade broke the checkout". Somewhere in the logs there are probing requests that look a lot like attempts to exploit known vulnerabilities.

Magento 2, available as the open-source Magento Open Source and the commercial Adobe Commerce, powers many mid-sized and large webshops in Europe, particularly in B2B and complex catalogues. Its flexibility is a strength, but it comes with a maintenance obligation: the platform, its dependencies and its ecosystem of extensions move continuously. Webshops that fall behind face growing security risk, performance problems and upgrade projects that become larger every year. This guide explains how to upgrade Magento 2 systematically and how to keep it current afterwards.

## Key Takeaways

- **Staying current is a security requirement.** Unpatched webshops are attractive targets because they handle payments and personal data.
- **Adobe publishes a lifecycle policy** with support periods per release; plan upgrades around it.
- **The platform has many dependencies**: PHP, the database, the search engine, cache and message queue services, Composer packages.
- **Extensions and customisations** determine most of the upgrade effort; audit them first.
- **Upgrade in a controlled process**: staging environment, automated tests, data copies and a rollback plan.
- **Small, regular upgrades are cheaper** than large, rare ones.
- **Sometimes replatforming is the better choice**, but decide deliberately, not by neglect.

## Why Staying Current Matters

- **Security**: Adobe releases security patches for supported versions. Older versions stop receiving them, leaving known vulnerabilities open. Webshops are frequent targets for payment skimming and data theft.
- **PHP and infrastructure support**: PHP versions have their own support windows, as listed on php.net, and unsupported PHP versions no longer receive security fixes.
- **Extension compatibility**: extension vendors support current Magento versions; staying behind blocks extension updates and new features.
- **Performance and features**: newer releases bring performance improvements, bug fixes and new capabilities.
- **Compliance**: payment card industry requirements and customer security questionnaires expect supported, patched software.
- **Upgrade cost**: the longer you wait, the more changes accumulate between versions, and the larger and riskier the upgrade.

## The Release and Support Lifecycle

Adobe documents its release strategy and lifecycle policy on Experience League, including which versions are supported and until when, and the cadence of patch and security releases. Typical release types include:

| Release type | Content | Typical action |
| --- | --- | --- |
| Security patch releases | Security fixes for supported versions | Apply promptly, after testing |
| Patch releases | Bug fixes, security fixes, compatibility updates | Apply regularly |
| Minor releases | New features, platform and dependency changes | Plan as an upgrade project |
| Isolated security patches | Targeted fixes for specific vulnerabilities | Apply urgently when relevant |

Check the release versions page regularly and align your upgrade plan with end-of-support dates for your current version.

## Dependencies Beyond Magento Itself

A Magento upgrade often requires infrastructure upgrades:

- **PHP version**, with corresponding extensions and configuration.
- **Database version**, such as MySQL or MariaDB.
- **Search engine**: Magento 2.4 requires a supported search engine such as OpenSearch; older Elasticsearch versions may no longer be supported.
- **Cache and session storage**, such as Redis or Valkey, and full-page cache such as Varnish.
- **Message queue**, such as RabbitMQ, for asynchronous operations.
- **Composer version** and other build tooling.
- **Web server and operating system** packages.

Check Adobe's system requirements for the target version and plan infrastructure changes together with the application upgrade. Hosting partners often need to be involved early.

## Audit Extensions and Customisations

The biggest effort in most upgrades lies in third-party extensions and custom code:

- **Inventory all extensions**: vendor, version, purpose, whether still used, whether a compatible version exists.
- **Remove unused extensions**, which also improves performance and reduces attack surface.
- **Replace abandoned extensions** with maintained alternatives or native functionality.
- **Review custom modules** for use of deprecated APIs, overrides of core classes and plugins on frequently changed methods.
- **Review theme customisations**, especially overrides of core templates and JavaScript.
- **Check integrations** with ERP, PIM, payment providers and shipping services for compatibility.

The Adobe Commerce developer documentation describes the extension mechanisms, such as plugins, observers and preferences, and practices that make customisations easier to maintain across versions. Code that relies on preferences overriding core classes is the most fragile.

## The Upgrade Process Step by Step

1. **Assessment**: current version, target version, infrastructure, extensions, customisations, integrations, test coverage.
2. **Plan**: scope, sequence of infrastructure and application upgrades, testing approach, timeline outside peak seasons.
3. **Prepare environments**: a staging environment matching production, with a recent copy of the database, anonymised where needed.
4. **Upgrade infrastructure** in staging: PHP, database, search engine, services.
5. **Upgrade Magento** with Composer to the target version, then update extensions to compatible versions.
6. **Fix compatibility issues** in custom modules and themes.
7. **Run database upgrades** and reindexing, and measure the duration, because it affects the production cutover window.
8. **Test** functional flows, integrations, performance and security.
9. **User acceptance testing** with business users.
10. **Production deployment** with a maintenance window, backup and rollback plan.
11. **Hypercare**: monitor errors, performance, orders and integrations closely in the days after.

## Testing

A webshop upgrade must be tested beyond the homepage:

- **Critical journeys**: search, category browsing, product pages, cart, checkout with each payment method, account creation, order history.
- **B2B features**: customer-specific pricing, quotes, company accounts, quick order, requisition lists where used.
- **Admin workflows**: order management, product management, imports, promotions.
- **Integrations**: orders to ERP, stock and prices from ERP, PIM imports, shipping labels, payment callbacks.
- **Emails and documents**: order confirmations, invoices, credit memos.
- **Performance**: page load times and server response under realistic load.
- **Security**: admin access, configuration, file permissions.

Automated end-to-end tests for the main journeys, run before and after the upgrade, catch regressions quickly. If no automated tests exist, the upgrade is a good moment to introduce them; they pay off at every future upgrade.

## Performance After the Upgrade

Upgrades can improve or degrade performance. Measure before and after:

- **Server response times** for key pages and cache hit rates.
- **Indexing duration** and queue processing.
- **Core Web Vitals** for real users.
- **Database load.**

Review configuration that may change between versions, such as cache settings, indexer modes and cron configuration. Clean up old logs and quote tables that slow down the database.

## Frontend: Themes and Modern Alternatives

Many Magento shops use themes based on the default Luma frontend, which relies on older JavaScript libraries. Upgrades are a natural moment to consider frontend modernisation: lighter theme approaches that reduce JavaScript significantly, or headless frontends communicating with Magento through GraphQL. Frontend changes are a separate project with their own costs and benefits; combine them with an upgrade only if timelines and risk allow. In many cases the safer sequence is to upgrade the platform first, stabilise it and then modernise the frontend in a follow-up project with its own testing and SEO checks.

## Monitoring and Alerting After Go-Live

The first days after an upgrade reveal problems that testing missed. Set up monitoring before go-live, not after: error rates and exceptions in the application log, PHP and web server errors, checkout conversion and payment success rates per method, order export success to the ERP, queue consumer backlogs, cron job execution, search response times and cache hit ratios. Compare each metric with the week before the upgrade. Alerts on sudden drops in orders or payment success are particularly valuable, because they catch silent failures such as a misconfigured payment callback that does not throw visible errors. Keep the upgrade team available during this period, with a clear channel for business users to report anything unusual. A daily short check-in for the first week keeps everyone aligned and makes sure small issues are fixed before they reach customers.

## Security Hardening

Beyond patching:

- **Restrict admin access** with a custom admin URL, IP restrictions, two-factor authentication and strong roles.
- **Monitor file integrity** to detect unauthorised changes, a common indicator of skimming attacks.
- **Content security policies** to limit which scripts can run on checkout pages.
- **Web application firewall** in front of the shop.
- **Least privilege** for integration accounts and API tokens.
- **Regular security scanning** and review against common web risks, such as those in the OWASP Top Ten.

## Hosting and Deployment

Upgrades are easier with solid deployment practices:

- **Version control** for all code and configuration.
- **Automated builds and deployments** that compile code, deploy static content and run upgrades consistently.
- **Separate environments** for development, staging and production.
- **Infrastructure as code** where possible.
- **Backups and tested restores.**

Adobe Commerce on cloud infrastructure provides its own deployment tooling; self-hosted Magento Open Source needs a pipeline of your own design.

## A Worked Example: A B2B Shop Three Versions Behind

A wholesaler runs Magento Open Source with customer-specific pricing, an ERP integration and about forty extensions. The installation is three minor versions behind, and the PHP version is out of support. The assessment finds that eleven extensions are unused, four are abandoned by their vendors and two custom modules override core checkout classes. The plan removes the unused extensions, replaces the abandoned ones with maintained alternatives, refactors the custom modules to use plugins instead of overrides and introduces automated end-to-end tests for search, B2B pricing, checkout and the ERP order export.

Infrastructure is upgraded first in staging: PHP, database, OpenSearch and Redis, together with the hosting partner. The Magento upgrade follows, minor version by minor version, with tests after each step. Reindexing on a production-size copy takes much longer than expected, so the team schedules the production cutover for a Sunday night and pre-warms caches afterwards. Production goes live without major issues; a payment callback configuration and an email template need small fixes during hypercare. Afterwards, the wholesaler signs a maintenance agreement for quarterly patch updates, so the next upgrade is a routine task rather than a project.

## Composer and Dependency Hygiene

Magento 2 is assembled from many Composer packages: the core, extensions, libraries and their transitive dependencies. Healthy dependency management makes upgrades predictable. Keep composer.json and the lock file in version control, require extensions through Composer rather than copying code into the project, avoid patching vendor code directly and instead use a documented patch mechanism, and remove packages that are no longer used. Review constraints that pin packages to old versions without explanation; they are a common reason why an upgrade fails to resolve. A clean dependency tree also makes it easier to scan for vulnerable libraries and to understand which extension is responsible when something breaks.

## Data Clean-Up Before the Upgrade

Years of operation leave data that slows down upgrades and daily operation: abandoned quotes, old logs, outdated URL rewrites, stale customer sessions, unused attributes, disabled products that still sit in indexes and orphaned media files. Cleaning this up before the upgrade shortens database migrations and reindexing, reduces backup size and improves performance afterwards. Agree with the business which data must be retained for legal or analytical reasons, archive what is needed outside the live database and remove the rest in a controlled way, tested first in staging.

## Multi-Store, Multi-Language and B2B Specifics

Many Magento installations serve several store views, languages, currencies or brands, and B2B shops add company accounts, shared catalogues, customer-specific prices, quotes and requisition lists. Each of these multiplies the test effort, because configuration, translations, prices and templates can differ per store. Build a test matrix that covers each store view's critical journeys, the main customer groups and the most important B2B features. Translation files and email templates for each language are frequent sources of small upgrade regressions, such as missing translations or broken layouts in order confirmation emails.

## Planning Around the Business Calendar

Webshops have peaks: promotions, seasonal sales, Black Friday and year-end. Plan upgrades well before peak periods, with enough time for hypercare and fixes, and agree a change freeze in the weeks before major campaigns. Inform customer service and marketing about the go-live date and expected changes, such as a new admin interface or modified emails, so they can answer questions. A short internal checklist for the morning after go-live, covering orders, payments, integrations and key pages, helps the whole team spot issues quickly.

## Ongoing Maintenance

After the upgrade, keep the shop current:

- **Apply security and patch releases** on a regular schedule, with urgent patches applied quickly.
- **Update extensions** regularly.
- **Monitor** errors, performance and security events.
- **Plan minor upgrades** ahead of end-of-support dates.
- **Review extensions yearly**, removing what is no longer needed.

## When to Consider Replatforming

Sometimes an upgrade is not the best investment:

- **The installation is heavily customised** in ways that make every upgrade very expensive.
- **Business needs have changed**, for example a simpler catalogue that a SaaS platform could serve with lower total cost.
- **Internal capability** to maintain Magento is limited and partners are hard to find.

Compare the total cost of ownership of staying on Magento, including upgrades, hosting and maintenance, with alternatives such as SaaS commerce platforms. Decide based on business needs, not because an overdue upgrade feels overwhelming.

## Common Mistakes

- Postponing upgrades until security patches are no longer available.
- Upgrading Magento without planning infrastructure changes.
- Updating all extensions at once without inventory or testing.
- Testing only the storefront and forgetting integrations and admin workflows.
- No rollback plan or tested backup.
- Upgrading just before peak season.
- Treating the upgrade as a one-off project without a maintenance plan.
- Patching vendor code directly, so every future update overwrites the fix.
- Skipping data clean-up, leaving migrations and reindexing slow.
- Testing only one store view in a multi-store installation.

A Magento webshop is a living system. Kept current with regular, tested updates, it remains a secure and capable platform for years; left alone, it turns into a liability that grows with every release you skip.

## Budgeting for Upgrades and Maintenance

Upgrade budgets depend on the version gap, the number and quality of extensions, the amount of custom code, the infrastructure changes required and the availability of automated tests. A shop that applies patch releases every quarter and upgrades minor versions within their support window usually needs a modest, predictable maintenance budget. A shop several versions behind, with many abandoned extensions and no tests, needs a project budget first, followed by maintenance. Ask partners to separate the one-off catch-up effort from ongoing maintenance in their proposals, and to state assumptions about extensions and test coverage, so offers can be compared fairly and the business knows what keeping the platform healthy costs per year.

## How Manifera Upgrades and Maintains Magento

Manifera upgrades and maintains Magento Open Source and Adobe Commerce webshops: assessments of extensions and customisations, infrastructure upgrades with hosting partners, Composer-based upgrades with automated tests, security hardening, performance tuning and ongoing patch management. We also help decide when replatforming is the better option. Our Magento engineers in Ho Chi Minh City carry out upgrades and maintenance, often outside European business hours to minimise disruption, coordinated from our Amsterdam office at Herengracht 420. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [webshop development services](https://www.manifera.com/services/webshop-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Head of e-commerce with an old installation) How risky is it to stay on an unsupported Magento version?

Increasingly risky. Unsupported versions do not receive security patches, and webshops are frequent targets for skimming and data theft. Plan an upgrade and apply patches regularly afterwards.

### (Scenario: IT manager estimating effort) What determines the effort of a Magento upgrade?

Mainly extensions, custom modules, theme customisations and integrations, plus infrastructure changes such as PHP and search engine versions. An assessment of these gives a reliable estimate.

### (Scenario: Operations director) Can we upgrade without downtime?

Most upgrades need a short maintenance window for database upgrades and reindexing. Measure these steps in staging with production-size data and plan the window outside peak hours.

### (Scenario: CFO comparing options) Should we upgrade or move to another platform?

Compare total cost of ownership and business fit. Upgrading is usually cheaper if the platform still fits; replatforming makes sense when customisation, cost or capability issues are structural.

### (Scenario: Marketing manager) Will an upgrade affect our search rankings?

A well-tested upgrade should not harm rankings and can improve them through better performance. CEO Herre Roelevink recommends monitoring URLs, structured data and page speed during hypercare, because search engines and AI shopping assistants react quickly to broken pages or slower load times.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Head of e-commerce with an old installation) How risky is it to stay on an unsupported Magento version?", "acceptedAnswer": {"@type": "Answer", "text": "Increasingly risky because security patches stop; plan an upgrade and patch regularly."}},
    {"@type": "Question", "name": "(Scenario: IT manager estimating effort) What determines the effort of a Magento upgrade?", "acceptedAnswer": {"@type": "Answer", "text": "Extensions, custom modules, themes, integrations and infrastructure changes."}},
    {"@type": "Question", "name": "(Scenario: Operations director) Can we upgrade without downtime?", "acceptedAnswer": {"@type": "Answer", "text": "Usually a short maintenance window is needed; measure it in staging."}},
    {"@type": "Question", "name": "(Scenario: CFO comparing options) Should we upgrade or move to another platform?", "acceptedAnswer": {"@type": "Answer", "text": "Compare total cost of ownership and fit; upgrade if the platform still fits."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager) Will an upgrade affect our search rankings?", "acceptedAnswer": {"@type": "Answer", "text": "Not if well tested; monitor URLs, structured data and speed during hypercare."}}
  ]
}
</script>
