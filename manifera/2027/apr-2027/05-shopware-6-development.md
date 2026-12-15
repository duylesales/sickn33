---
title: "Shopware 6 Development: Building a B2B and B2C Store That Stays Upgradeable"
keywords: "shopware 6 development, shopware apps vs plugins, shopware b2b, shopware headless, shopware agency netherlands"
buyer_stage: "Consideration"
target_persona: "E-commerce Director / CTO of a Mid-Sized Retailer, Brand or Wholesaler"
---

# Shopware 6 Development: Building a B2B and B2C Store That Stays Upgradeable

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Shopware 6 Development: Building a B2B and B2C Store That Stays Upgradeable",
  "description": "A practical guide to Shopware 6 development for retailers, brands and wholesalers: when Shopware fits, hosting options, the difference between apps and plugins and why plugins are not supported in Shopware cloud, the Store API and Admin API, headless frontends, rules and flows, B2B features, ERP and PIM integration, performance, upgrades, testing, security and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-04-03",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/shopware-6-development"},
  "about": [{"@type": "Thing", "name": "Shopware 6"}, {"@type": "Thing", "name": "E-commerce platform"}, {"@type": "Thing", "name": "B2B e-commerce"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Shopware", "url": "https://www.shopware.com/en/"},
    {"@type": "CreativeWork", "name": "Shopware Developer Documentation", "url": "https://developer.shopware.com/docs/"},
    {"@type": "CreativeWork", "name": "Shopware Docs: Extensions concept", "url": "https://developer.shopware.com/docs/concepts/extensions/"},
    {"@type": "CreativeWork", "name": "Shopware Docs: Apps", "url": "https://developer.shopware.com/docs/guides/plugins/apps/"},
    {"@type": "CreativeWork", "name": "Shopware Docs: Store API", "url": "https://developer.shopware.com/docs/concepts/api/store-api.html"},
    {"@type": "CreativeWork", "name": "Shopware Docs: Admin API", "url": "https://developer.shopware.com/docs/concepts/api/admin-api.html"},
    {"@type": "CreativeWork", "name": "Shopware Docs: System requirements", "url": "https://developer.shopware.com/docs/guides/installation/system-requirements.html"}
  ]
}
</script>

A Dutch wholesaler of hospitality supplies sells to restaurants, hotels and caterers, and increasingly to consumers. Its current webshop runs on an old platform with heavy customisations: customer-specific prices are calculated by a plugin that nobody dares to touch, the checkout breaks after every update and B2B customers still email their orders because the shop cannot handle order lists, approval flows or multiple delivery addresses. Management has chosen Shopware 6 for the replatforming. The CTO's main question is not which features to build, but how to build them so the shop can be upgraded every year without another expensive rebuild.

Shopware is an open commerce platform used by many retailers and wholesalers in Germany, the Netherlands and the rest of Europe. Shopware 6 is flexible enough to support complex B2B and B2C requirements, but that flexibility is exactly what makes architecture decisions important. This guide explains how Shopware 6 is built, how to extend it the right way and how to keep a store maintainable for years.

## Key Takeaways

- **Shopware 6 is built on open source** and can run self-hosted, through hosting partners (PaaS) or as Shopware's SaaS offering.
- **Apps and plugins are two different extension models.** Apps run outside the shop and communicate through APIs and webhooks; plugins run inside the Shopware process with direct database access.
- **Plugins are not supported in Shopware cloud**, so your hosting choice determines which extension model you can use.
- **The Store API powers storefronts and headless frontends; the Admin API serves integrations** with ERP, PIM and other systems.
- **Use configuration, rules and flows before writing code.** Many requirements can be met without custom extensions.
- **Upgradeability is an architecture decision.** Stick to public extension points, keep customisations small and test every update.
- **Integrations with ERP and PIM determine data quality**, prices and stock accuracy more than the shop itself.

## When Shopware 6 Fits

Shopware 6 is a strong candidate when you need:

- **A combined B2B and B2C store** with customer-specific pricing, assortments and order processes.
- **Control over hosting and code**, for example to host in the EU or integrate deeply with internal systems.
- **Content-rich shopping experiences**, using Shopware's built-in content management (Shopping Experiences).
- **Multiple sales channels**, languages and currencies from one platform.
- **Extensibility** through a large ecosystem of extensions plus your own developments.

For a very simple shop with standard processes, a fully hosted SaaS platform may be cheaper to run. For highly complex enterprise scenarios, compare Shopware's commercial plans with alternatives in a structured selection, looking at total cost of ownership over five years rather than licence fees alone.

## Hosting Options

Shopware describes three ways to run the platform: self-hosted, PaaS through hosting partners, or SaaS. The choice affects more than infrastructure:

| Aspect | Self-hosted | PaaS | SaaS (Shopware cloud) |
|---|---|---|---|
| Server management | You or your hosting provider | Shared with the platform provider | Shopware |
| Extension model | Apps and plugins | Apps and plugins | Apps only |
| Upgrade control | Full control over timing | High, within platform rules | Managed by Shopware |
| Infrastructure customisation | Full | Partial | Minimal |
| Operational effort | Highest | Medium | Lowest |

Shopware's documentation is explicit that plugins, because of their direct access to the Shopware process and database, are not supported in Shopware cloud. If you expect to need plugin-level customisations, SaaS is not the right option; if you want minimal operations, design your extensions as apps from the start.

## The Architecture of Shopware 6

Shopware 6 is a PHP application built with Symfony components, with an Administration interface built on Vue. Key concepts for developers include:

- **The Data Abstraction Layer (DAL)**, which defines entities and handles reading and writing data, including custom fields and entity extensions.
- **The rule system**, which evaluates conditions such as customer group, cart value or delivery country to drive prices, shipping methods, promotions and more.
- **The Flow system**, which automates processes triggered by events, such as sending emails or changing order statuses.
- **Sales channels**, which represent storefronts, headless channels or marketplaces with their own settings.
- **Shopping Experiences**, the built-in CMS for content-rich pages.
- **Search integration**, with Elasticsearch-compatible search for larger catalogues.
- **HTTP caching** for storefront performance.

Shopware's documentation also covers ongoing technical evolution, such as Administration upgrades to Vue 3 and Pinia and the move from Webpack to Vite, which is relevant for anyone maintaining Administration extensions.

## Apps Versus Plugins

The most important development decision in Shopware 6 is how to extend it. Shopware's documentation describes the two models:

- **Apps**, introduced with Shopware 6.4, are not executed within the Shopware core process. They are notified of events through webhooks they register and interact with Shopware resources through the Admin API. Shopware describes apps as the extension mechanism designed for its cloud environment, following an event-driven, remote-extension model. Use cases include integrations with ERP, CRM and marketing tools, payment methods, storefront customisations and themes, data processing outside the shop, and extending checkout, pricing or search behaviour. Some app extension points use a gateway pattern, where Shopware delegates a decision to the app service, such as the checkout gateway. App Scripts allow limited, sandboxed logic inside the app system.
- **Plugins** run within the Shopware core process. They can react to events, execute custom code and extend services, and they have direct database access. Shopware provides guidelines such as service facades and database migrations to keep them update-compatible.

| Consideration | App | Plugin |
|---|---|---|
| Runs where | External service plus manifest and scripts | Inside Shopware |
| Shopware cloud | Supported | Not supported |
| Access | Admin API, webhooks, App Scripts | Full PHP and database access |
| Upgrade risk | Lower, through stable APIs | Higher if internals are used |
| Hosting effort | Separate service to host for app backends | Part of the shop |
| Best for | Integrations, external logic, cloud shops | Deep core changes on self-hosted or PaaS |

A practical rule: use an app when the logic can live outside the shop, and a plugin only when you truly need to change core behaviour and you run self-hosted or PaaS.

## Store API and Admin API

Shopware exposes two main APIs:

- **The Store API** is the customer-facing interface. Shopware's documentation describes it as exposing only data that is relevant and safe for frontend use, supporting anonymous and authenticated customers, and acting as a normalised layer between customer-facing applications and the Shopware core. It enables headless frontends, such as single-page applications and native apps, and the standard storefront relies on the same underlying services.
- **The Admin API** is the administrative and integration surface. It provides structured access to products, orders, customers, media and configuration and is intended for backend integrations, automation, data synchronisation and system-to-system communication.

Integrations with ERP, PIM, WMS and marketing systems should use the Admin API with dedicated integration credentials and minimal permissions. Frontends and mobile apps use the Store API.

## Headless or Standard Storefront?

Shopware offers a standard Twig-based storefront and Composable Frontends, a headless frontend implementation based on the Store API. Headless can deliver more freedom in design and performance, and makes sense when you need multiple frontends, such as a webshop, an app and in-store screens, or a highly custom experience. It also means building and maintaining a separate frontend application, with features that the standard storefront provides out of the box. For many mid-sized retailers, the standard storefront with a well-built theme is the more economical choice; headless pays off when there is a clear business reason.

## B2B Requirements

Wholesalers usually need more than a consumer checkout:

- **Customer-specific prices and assortments**, often calculated in the ERP.
- **Company accounts with multiple users**, roles and budgets.
- **Order approval workflows** for larger organisations.
- **Quick order and order lists** for repeat purchases.
- **Quotes and negotiations** for large orders.
- **Multiple delivery addresses** and delivery dates.
- **Payment on invoice** with credit limits.

Shopware offers B2B functionality in its commercial plans, documented under B2B Components and the B2B Suite. Map your requirements to available features before building custom extensions; custom B2B logic is among the most expensive parts of an e-commerce project to maintain.

## Prices, Stock and ERP Integration

In B2B projects, the ERP usually owns customers, prices, stock and orders. Design integrations carefully:

- **Prices**: sync price lists and customer-specific prices in batches, or calculate them in real time through an app or plugin when there are too many combinations. Real-time calculation adds a dependency on ERP availability; plan caching and fallbacks.
- **Stock**: update stock frequently from the ERP or WMS, using Shopware's stock handling or an external stock source where needed.
- **Orders**: send orders to the ERP reliably with retries and idempotency, and write back status, invoices and tracking.
- **Customers**: create B2B customers in the ERP first or after approval, depending on credit checks.

## Product Information

Large catalogues often come from a PIM system. Import products, variants, properties, media and translations through the Admin API in batches, and decide whether Shopware or the PIM owns each field. Category structures, filters and search relevance depend heavily on clean product properties; invest in data quality before launch.

## Performance

Performance affects conversion and search visibility. Key levers in Shopware 6:

- **HTTP caching** and a reverse proxy for anonymous traffic.
- **Search with Elasticsearch or OpenSearch** for large catalogues and complex filters.
- **Redis** for cache and session storage at higher traffic.
- **Message queue workers** for indexing and background tasks, instead of running them in web requests.
- **Optimised media** with proper thumbnails and formats.
- **Load testing** before peak seasons; Shopware's documentation describes performance testing with k6.

Customer-specific prices limit caching for logged-in B2B users, so test performance with realistic logged-in scenarios, not just anonymous page views.

## Upgrades and Maintainability

Shopware releases updates regularly, including major versions with breaking changes. Upgradeability depends on choices made from day one:

- Use public extension points, events and services rather than overriding internal classes.
- Prefer configuration, rules and flows over custom code.
- Minimise template overrides in the storefront and keep them documented.
- Choose extensions from maintained vendors and check their update history.
- Keep a test suite covering checkout, prices, B2B flows and integrations.
- Plan an upgrade cycle, for example quarterly minor updates and an annual major upgrade.

Shopware's documentation includes guidance for upgrading and for preparing for upcoming major versions. Follow it from the start instead of postponing upgrades until they become a project.

## Choosing Third-Party Extensions

The Shopware Store offers many extensions, and using them can save months of development. But every extension is code you do not control. Before installing one, check:

- **Maintenance history**: how often it is updated and how quickly it supported recent Shopware versions.
- **Extension type**: whether it is an app or a plugin, and therefore whether it works on your hosting model.
- **Overlap**: whether it duplicates features of Shopware itself or of another extension.
- **Performance impact**: test it with your catalogue size and traffic profile.
- **Data handling**: what personal data it processes and whether it sends data to external services.
- **Exit options**: how hard it would be to replace it later.

Keep an inventory of installed extensions with an owner and a reason for each. Shops that accumulate dozens of extensions without review become slow, fragile and difficult to upgrade.

## Phasing the Project

Large Shopware projects benefit from phasing. A typical approach is to launch with the core catalogue, checkout, essential B2B features and ERP integration, then add content experiences, advanced personalisation, additional sales channels and marketplace connections in later releases. Phasing reduces risk, delivers value earlier and lets real customer behaviour guide what to build next, instead of guessing every requirement upfront.

## Testing

A Shopware project needs several layers of testing: PHP unit tests for plugin logic, JavaScript unit tests for Administration and storefront extensions, end-to-end tests for critical journeys such as search, checkout and B2B ordering, and integration tests with ERP and PIM test environments. Run them in continuous integration on every change and before every update. Include a small set of smoke tests that run against production after each deployment, checking that the homepage, search, a product page, the cart and the login for B2B customers still work.

## Security

E-commerce platforms are frequent targets. Keep Shopware and extensions up to date, apply security patches promptly, restrict Administration access with strong authentication, use separate integration credentials with minimal permissions, protect the checkout against card testing and bots, and monitor for suspicious activity. Treat customer data according to the GDPR, including data minimisation in integrations and clear retention periods.

## Migrating From Another Platform

When replatforming from Shopware 5, Magento, WooCommerce or a custom platform, plan data migration, URL redirects and SEO preservation as separate workstreams. Shopware offers a migration assistant for some sources. Customer passwords, order history, product URLs and reviews all need deliberate decisions. A content and SEO freeze before migration and a redirect map tested in advance prevent traffic losses after go-live.

## A Worked Example: A Wholesaler on Shopware 6

Return to the hospitality supplies wholesaler. The team chooses a PaaS setup so both apps and plugins remain possible. B2B features from Shopware's commercial plan cover company accounts, roles and order lists, avoiding custom development. Customer-specific prices are retrieved from the ERP in batches every night, with a small app service calculating special project prices in real time and caching the results. Orders flow to the ERP through the Admin API with retries; status updates and invoices flow back. Products come from the PIM. Only one small plugin remains, for a delivery date logic that needs core-level access, and it uses public extension points. A test suite covers checkout, B2B ordering and integrations. The first major upgrade after launch takes days instead of the months the old platform needed.

## Common Mistakes

- Choosing Shopware cloud and later discovering that a required customisation needs a plugin.
- Building plugins for logic that could live in an app or in configuration.
- Overriding core classes and templates extensively, making upgrades painful.
- Going headless without a clear business reason.
- Custom-building B2B features that the commercial plans already provide.
- Real-time ERP calls in the checkout without caching or fallbacks.
- Testing performance only with anonymous traffic.
- Postponing updates until the gap becomes a migration project.
- Ignoring SEO and redirects during replatforming.

## How Manifera Builds Shopware Stores

Manifera builds and maintains Shopware 6 stores for retailers, brands and wholesalers: architecture and hosting choices, apps and plugins built on public extension points, B2B processes, ERP, PIM and WMS integrations through the Admin API, headless frontends where they add value, performance tuning, test automation and planned upgrade cycles. Our engineers in Ho Chi Minh City build and maintain these stores, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [webshop development services](https://www.manifera.com/services/webshop-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: E-commerce director) Should we choose Shopware cloud or self-hosting?

Cloud reduces operations but only supports apps. If you need plugin-level customisations or full infrastructure control, choose self-hosting or PaaS.

### (Scenario: CTO) Should we build an app or a plugin?

Prefer an app when logic can run outside the shop. Use a plugin only for deep core changes on self-hosted or PaaS installations.

### (Scenario: B2B sales manager) Can Shopware handle customer-specific prices?

Yes, through price rules, synchronised price lists or real-time calculation via an extension, usually based on ERP data.

### (Scenario: Marketing manager) Do we need a headless frontend?

Only with a clear reason, such as several frontends or a highly custom experience. The standard storefront is often more economical.

### (Scenario: Finance director) How do we keep maintenance costs under control?

Use configuration and standard features first, keep custom code small and on public extension points, and plan regular upgrades.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: E-commerce director) Should we choose Shopware cloud or self-hosting?", "acceptedAnswer": {"@type": "Answer", "text": "Cloud supports only apps; plugin needs require self-hosting or PaaS."}},
    {"@type": "Question", "name": "(Scenario: CTO) Should we build an app or a plugin?", "acceptedAnswer": {"@type": "Answer", "text": "Prefer apps; plugins only for deep core changes outside cloud."}},
    {"@type": "Question", "name": "(Scenario: B2B sales manager) Can Shopware handle customer-specific prices?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, via rules, synced price lists or real-time calculation."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager) Do we need a headless frontend?", "acceptedAnswer": {"@type": "Answer", "text": "Only with a clear business reason."}},
    {"@type": "Question", "name": "(Scenario: Finance director) How do we keep maintenance costs under control?", "acceptedAnswer": {"@type": "Answer", "text": "Standard features first, small custom code, regular upgrades."}}
  ]
}
</script>
