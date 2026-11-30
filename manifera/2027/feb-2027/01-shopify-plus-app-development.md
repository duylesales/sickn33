---
title: "Shopify Plus App Development: Custom Apps, Checkout Extensions and Functions Done Right"
keywords: "shopify plus app development, shopify custom app development, shopify checkout extensibility, shopify functions development, shopify plus developer"
buyer_stage: "Consideration"
target_persona: "Head of E-commerce / CTO"
---

# Shopify Plus App Development: Custom Apps, Checkout Extensions and Functions Done Right

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Shopify Plus App Development: Custom Apps, Checkout Extensions and Functions Done Right",
  "description": "A practical guide to Shopify Plus app development: when a custom app beats an App Store app, the building blocks (Admin GraphQL API, webhooks, checkout UI extensions, Shopify Functions, metafields and metaobjects), B2B on Shopify, ERP and PIM integration, rate limits, API versioning, security, testing, hosting and how to scope a project.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-01",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/shopify-plus-app-development"},
  "about": [{"@type": "Thing", "name": "Shopify Plus"}, {"@type": "Thing", "name": "Shopify Functions"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Shopify: Checkout apps", "url": "https://shopify.dev/docs/apps/build/checkout"},
    {"@type": "CreativeWork", "name": "Shopify Functions", "url": "https://shopify.dev/docs/apps/build/functions"},
    {"@type": "CreativeWork", "name": "Shopify Admin GraphQL API", "url": "https://shopify.dev/docs/api/admin-graphql"},
    {"@type": "CreativeWork", "name": "Shopify: Webhooks", "url": "https://shopify.dev/docs/apps/build/webhooks"},
    {"@type": "CreativeWork", "name": "Shopify: Headless storefronts", "url": "https://shopify.dev/docs/storefronts/headless"}
  ]
}
</script>

A fashion retailer moves to Shopify Plus to escape the maintenance cost of an old self-hosted platform. Within three months the store runs on 23 installed apps: one for bundles, one for gift wrapping, one for tiered B2B discounts, one that syncs stock with the warehouse, one that hides payment methods for certain countries, and so on. Each app is billed monthly, each loads its own script on the storefront, and two of them fight over the same discount logic at checkout. The team spends more time debugging app conflicts than improving the customer experience.

This is the moment many merchants start looking for Shopify Plus app development. Not to replace every app, but to build the few pieces that are truly specific to their business as clean, owned code that runs on Shopify's supported extension points. This guide explains what custom Shopify development looks like today, which building blocks Shopify offers, where the technical traps are and how to scope a project so it delivers value instead of yet another layer of complexity.

## Key Takeaways

- **Build custom only where your business is different.** Commodity features such as reviews or email marketing are better bought from the App Store.
- **Shopify's modern extension model is the only sustainable route.** Checkout UI extensions and Shopify Functions replace older approaches that modified checkout code directly.
- **The Admin GraphQL API is the backbone** of custom apps, with cost-based rate limits that must be designed for from the start.
- **Integrations with ERP, PIM and warehouse systems** are usually the largest and riskiest part of a Shopify Plus project, not the storefront.
- **API versions are released quarterly**, so a custom app needs a maintenance owner, not just a build budget.
- **Security matters**: webhook verification, minimal access scopes and safe token storage are non-negotiable.

## When a Custom App Beats an App Store App

The Shopify App Store is one of the platform's biggest strengths. For most standard needs there is a well-maintained app with a reasonable subscription. Custom development makes sense when one or more of these conditions apply:

- **Your logic is unique.** Pricing rules based on contract agreements, a product configurator for made-to-measure items or a returns flow linked to your own repair process are rarely served well by generic apps.
- **You are stacking apps to emulate one feature.** Three apps chained together to deliver one business rule are a reliability risk and a cost multiplier.
- **Data ownership matters.** Some apps store customer or order data on their own servers. A custom app lets you control where data lives, which helps with GDPR obligations.
- **Performance suffers.** Many storefront apps inject JavaScript on every page. A theme app extension or native theme code built for your store can be lighter.
- **Integration with internal systems is required.** ERP, PIM, WMS, CRM and finance systems are specific to each company and almost always need custom integration code.

A useful exercise is an app audit: list every installed app, its monthly cost, what it does, which data it touches and whether it loads storefront scripts. In many audits, a handful of apps can be removed, a few remain the best option, and two or three functions emerge as candidates for a custom build.

## Public Apps, Custom Apps and Where Your Code Runs

Shopify distinguishes between public apps, distributed through the App Store to many merchants, and custom apps built for a single store or organisation. For a merchant commissioning development, a custom app is usually the right choice: it is installed only on your stores, does not require App Store review and can be tailored completely.

A custom app typically consists of several parts:

| Component | What it does | Where it runs |
| --- | --- | --- |
| App backend | Business logic, integrations, background jobs, webhooks | Your own hosting (cloud) |
| Admin UI | Screens for staff inside Shopify admin | Embedded in Shopify admin |
| Checkout UI extensions | Custom fields, banners, upsells and information in checkout | Shopify's checkout, sandboxed |
| Shopify Functions | Discount, delivery, payment and validation logic | Shopify's infrastructure |
| Theme app extensions | Blocks and embeds for the storefront theme | Online Store theme |
| Metafields and metaobjects | Custom data on products, customers, orders and standalone content | Shopify data model |

Understanding this split is essential. Some logic must run inside Shopify, close to checkout, for speed and reliability. Other logic, such as nightly price imports from an ERP, belongs on your own backend.

## The Admin GraphQL API as the Backbone

Almost every custom app talks to the Shopify Admin API. Shopify has made the GraphQL Admin API the primary interface for apps and positions the REST Admin API as legacy, so new development should be built on GraphQL. The Admin GraphQL documentation describes the available objects, from products and inventory to orders, customers, B2B companies and fulfilment.

GraphQL lets you request exactly the fields you need, which reduces payload sizes and the number of calls. It also comes with a cost-based rate limit: each query has a calculated cost, and your app has a bucket of points that refills over time. Plus stores get higher limits than standard plans, but the principle stays the same. Practical consequences:

- **Design queries carefully.** Requesting deeply nested connections, such as all variants of all products with all metafields, can exhaust the bucket quickly.
- **Use bulk operations for large data sets.** For full catalog exports or large updates, Shopify's bulk operation mechanism processes the job asynchronously and returns a file, avoiding thousands of paginated calls.
- **Read the cost information** returned with each response and throttle proactively instead of waiting for errors.
- **Paginate with cursors** and store progress, so long-running syncs can resume after interruptions.

An integration that worked fine with 500 products can stall when the catalog grows to 40,000 variants. Load and volume assumptions should be part of the design from day one.

## Webhooks: Reacting to Events Reliably

Webhooks notify your app when something happens in the store: an order is created, a product is updated, a customer requests data deletion. They are the foundation of near-instant integration. Shopify's webhook documentation stresses several practices that are easy to get wrong:

- **Verify every webhook** using the HMAC signature header, and reject requests that fail verification.
- **Respond quickly.** Acknowledge receipt within a few seconds and process the work asynchronously through a queue. Slow responses lead to retries and, eventually, removed subscriptions.
- **Expect duplicates and out-of-order delivery.** Make handlers idempotent, for example by storing processed webhook IDs, and use timestamps or version fields to avoid overwriting newer data with older events.
- **Reconcile periodically.** Webhooks are not a guarantee. A scheduled job that compares recent orders in Shopify with those in your ERP catches anything that slipped through.

For high-volume stores, Shopify also supports delivering webhooks to cloud event services instead of HTTPS endpoints, which can simplify scaling.

## Checkout Extensibility: Changing Checkout Without Touching Its Code

For years, Plus merchants customised checkout by editing a special template file. Shopify has moved away from this model towards checkout extensibility, a set of upgrade-safe extension points. The checkout apps documentation describes the main tools:

- **Checkout UI extensions** add components at defined locations in checkout and on the thank-you and order status pages: a delivery date picker, a gift message field, a loyalty points banner or a B2B purchase order number field.
- **Branding settings** control colours, typography and layout through the checkout editor and APIs.
- **Shopify Functions** change backend behaviour of checkout, such as discounts or which delivery options appear.
- **Web pixels** handle analytics tracking in a sandboxed way.

The key advantage is stability: Shopify can improve and upgrade checkout without breaking your customisations, because extensions run in a sandbox with a defined API. The trade-off is that you can only change what the extension points allow. Before promising a stakeholder a specific checkout change, check whether an extension target exists for it.

## Shopify Functions: Custom Business Logic at Checkout Speed

Shopify Functions let developers write custom backend logic that runs on Shopify's infrastructure during cart and checkout. According to Shopify's Functions documentation, they cover use cases such as:

- **Discounts**: tiered pricing, buy-x-get-y logic tied to customer tags, discounts based on metafields.
- **Delivery customisation**: hiding, renaming or reordering shipping options, for example removing express delivery for oversized items.
- **Payment customisation**: hiding invoice payment for new customers or showing specific methods per market.
- **Cart and checkout validation**: blocking orders that exceed quantity limits or combine incompatible products.
- **Cart transforms**: building bundles or expanding a product into its components.
- **Order routing and fulfilment constraints** for multi-location inventory.

Functions are typically written in Rust or JavaScript and compiled to WebAssembly. They must execute within strict time and resource limits, receive input defined by a GraphQL input query and return a defined output. This has design implications:

- **No external network calls** during execution. Any data the function needs, such as customer-specific discount rates, must be available as metafields or in the input query.
- **Keep logic deterministic and fast.** Heavy computation belongs elsewhere.
- **Configuration through metafields** lets business users adjust parameters without code changes.

A common pattern is to compute complex data on your own backend, for example contract prices from the ERP, store results in metafields, and let a Function apply them at checkout in milliseconds.

## Metafields and Metaobjects: Extending the Data Model

Shopify's standard data model covers common commerce needs. Metafields add custom fields to products, variants, customers, orders, companies and other resources. Metaobjects define entirely new content types, such as size guides, ingredient lists, store locations or warranty terms.

Good data modelling at this level pays off for years:

- **Define metafields with types and validation** instead of free text, so data stays consistent.
- **Use namespaces** that make ownership clear, for example one for your ERP integration and one for merchandising.
- **Decide which system is the source of truth** for each field. If the PIM owns product specifications, Shopify should receive them, not have staff edit them locally.
- **Expose metafields to themes and Functions** only where needed.

## B2B on Shopify Plus

Shopify Plus includes native B2B features: company accounts with multiple locations and buyers, catalogs with specific prices, payment terms, quantity rules and the ability to run B2B and direct-to-consumer from the same store. For many wholesale scenarios this reduces the need for separate B2B portals.

Custom development is still common in B2B projects:

- **Price synchronisation** from the ERP into catalogs and price lists, often for thousands of customer-specific prices.
- **Credit limit checks** before allowing orders on account.
- **Quick order forms** and reorder lists for buyers who know their article numbers.
- **Approval flows** where a buyer's order must be approved by a manager.
- **Purchase order references and cost centres** captured in checkout and passed to the ERP.

The challenge is keeping B2B data synchronised accurately. A wrong price shown to a key account damages trust more than almost any other bug.

## Integrating ERP, PIM and Warehouse Systems

In most Shopify Plus projects we see, the storefront and theme are not the hardest part. Integrations are. A typical mid-market merchant connects Shopify to:

| System | Typical data flow | Common pitfalls |
| --- | --- | --- |
| ERP (Exact, Business Central, SAP, AFAS) | Orders to ERP, stock and prices to Shopify, invoices and credit notes | Mismatched VAT handling, partial shipments, rounding differences |
| PIM (Akeneo, Salsify, inRiver) | Product data, attributes, translations and media to Shopify | Variant mapping, metafield structure, large media files |
| WMS or 3PL | Fulfilment requests, tracking numbers, returns | Split shipments, backorders, location mapping |
| Payment and finance | Payouts, refunds, reconciliation | Multi-currency, fees, chargebacks |
| CRM and marketing | Customer data, consent, segments | Duplicate customers, consent synchronisation |

Integration design questions to settle early include which system owns each data element, how often each flow runs, how errors are surfaced and retried, and how the business can see whether everything is in sync. A small integration dashboard showing message counts, failures and reconciliation differences saves many support hours.

For some merchants, an integration platform or middleware makes sense. For others, a well-structured custom app with queues and clear logging is simpler and cheaper. The decision depends on how many systems are involved and whether other integrations beyond Shopify will run through the same layer.

## Headless and Hybrid Storefronts

Shopify supports headless commerce through the Storefront API and its own React-based framework and hosting, as described in the headless storefronts documentation. Headless gives full control over the frontend and can deliver excellent performance, but it also moves responsibility for many features from Shopify's theme ecosystem to your own team.

Consider headless when you need a highly custom experience, content-heavy pages driven by a separate CMS, or multiple frontends sharing one commerce backend. Stay with an Online Store theme when the theme ecosystem covers your needs and your team prefers to configure rather than build. A hybrid approach, with a standard theme for most pages and custom sections or a separate app for a specific experience such as a configurator, is often the pragmatic middle path.

## API Versioning and Long-Term Maintenance

Shopify releases new API versions on a quarterly schedule, and each version is supported for a limited period before apps must move to a newer one. This is good for the platform, but it means a custom app is never finished. Plan for:

- **A quarterly review** of release notes and deprecations.
- **Automated tests** that run against the newer API version before switching.
- **Dependency updates** for the app framework, libraries and extension tooling.
- **A clear owner**, whether an internal developer or a development partner on a maintenance agreement.

A custom app without maintenance becomes a liability. Include maintenance in the business case from the start, alongside the subscription fees it replaces.

## Security and Privacy Essentials

Custom apps hold access tokens that can read and modify store data. Treat them with the same care as any production credential:

- **Request minimal access scopes.** An app that only syncs inventory should not have access to customer data.
- **Store tokens and secrets in a secrets manager**, never in code repositories or plain configuration files.
- **Verify webhooks and session tokens** for embedded admin UIs.
- **Implement the mandatory privacy webhooks** for customer data requests and deletion.
- **Log access and changes** so you can investigate incidents.
- **Host the backend in the EU** if your customer data policy requires it.

The OWASP Top Ten remains a good baseline for the app backend, especially around access control, injection and security misconfiguration.

## Testing and Release Process

Shopify development benefits from the same engineering discipline as any other software:

- **Development stores** for each developer and a staging store that mirrors production configuration.
- **Unit tests for Functions**, with input fixtures covering edge cases such as empty carts, mixed B2B and retail items or extreme quantities.
- **End-to-end tests** for critical journeys: add to cart, apply discount, complete checkout, receive order in ERP.
- **Feature flags or configuration switches** so new logic can be enabled for a subset of customers or markets.
- **Monitoring** of app errors, webhook failures and integration lag after each release.

Peak periods such as Black Friday deserve a code freeze and a load test of the integration layer, because order volumes can multiply within hours.

## Scoping a Shopify Plus Development Project

A well-scoped project typically moves through these steps:

1. **Discovery and app audit**: current apps, integrations, pain points and goals.
2. **Solution design**: which needs are met by configuration, which by App Store apps and which require custom development, with the extension point identified for each.
3. **Data and integration design**: source of truth per data element, flows, frequencies and error handling.
4. **Iterative build**: start with the highest-value custom feature or integration and release it to production early.
5. **Testing and launch**: including peak load checks and reconciliation.
6. **Maintenance**: API version upgrades, monitoring and continuous improvement.

Budget wise, a single focused Function or checkout extension can be a matter of weeks, while a full ERP and PIM integration with B2B pricing is a multi-month effort. Be wary of estimates that do not mention data mapping, error handling or maintenance.

## Common Mistakes

- Building a custom app for a feature that a reliable App Store app already covers well.
- Ignoring API rate limits until the catalog grows.
- Processing webhooks synchronously and losing events under load.
- Promising checkout changes that no extension point supports.
- Letting staff edit data in Shopify that should come from the PIM or ERP.
- Treating the app as a one-off project without a maintenance owner.

## How Manifera Builds Shopify Plus Apps

Manifera designs and builds custom Shopify apps, checkout extensions, Functions and ERP, PIM and warehouse integrations for merchants that have outgrown a stack of generic apps. Our approach starts with an app and integration audit, so we only build what truly needs to be custom. Since 2014 we have delivered more than 160 projects for over 120 clients, combining European project governance from our Amsterdam office at Herengracht 420 with an engineering team in Ho Chi Minh City that works with Shopify's GraphQL APIs, TypeScript and Rust every day. Explore our [webshop development services](https://www.manifera.com/services/webshop-development/) or talk to one of our senior architects about your store.

## Frequently Asked Questions (FAQ)

### (Scenario: Head of e-commerce with too many apps) How do we decide which apps to replace with custom code?

Start with an app audit listing cost, function, data access and storefront impact. Replace apps only where your logic is unique, several apps are chained to achieve one feature, or performance and data ownership are at stake. Keep reliable App Store apps for commodity features.

### (Scenario: Merchant moving off checkout.liquid) Can we still customise checkout on Shopify Plus?

Yes, through checkout extensibility: checkout UI extensions for interface changes, Shopify Functions for discount, delivery, payment and validation logic, and branding settings for look and feel. Check that an extension target exists for each change you need.

### (Scenario: Wholesale company launching B2B) Do we still need a separate B2B portal?

Often not. Shopify Plus B2B covers company accounts, catalogs, payment terms and quantity rules. Custom work is usually needed for ERP price synchronisation, credit checks, approval flows and quick order forms.

### (Scenario: CTO planning budget) What does maintenance of a custom Shopify app involve?

Quarterly API version reviews, dependency updates, monitoring of errors and webhooks, and small improvements. Budget for maintenance from the start, because Shopify retires older API versions on a regular schedule.

### (Scenario: Marketing manager worried about site speed) Will custom apps slow down our storefront?

They should not if built well. Theme app extensions and Functions run on Shopify's infrastructure, and a custom app can replace several script-heavy apps. CEO Herre Roelevink advises measuring Core Web Vitals before and after each change, because page speed affects both conversion and visibility in search and AI answers.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Head of e-commerce with too many apps) How do we decide which apps to replace with custom code?", "acceptedAnswer": {"@type": "Answer", "text": "Audit apps by cost, function, data access and storefront impact, and replace only where logic is unique, apps are chained or performance and data ownership are at stake."}},
    {"@type": "Question", "name": "(Scenario: Merchant moving off checkout.liquid) Can we still customise checkout on Shopify Plus?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, through checkout UI extensions, Shopify Functions and branding settings."}},
    {"@type": "Question", "name": "(Scenario: Wholesale company launching B2B) Do we still need a separate B2B portal?", "acceptedAnswer": {"@type": "Answer", "text": "Often not; Shopify Plus B2B covers the basics, with custom work for ERP prices, credit checks and approvals."}},
    {"@type": "Question", "name": "(Scenario: CTO planning budget) What does maintenance of a custom Shopify app involve?", "acceptedAnswer": {"@type": "Answer", "text": "Quarterly API version reviews, dependency updates, monitoring and small improvements."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager worried about site speed) Will custom apps slow down our storefront?", "acceptedAnswer": {"@type": "Answer", "text": "Not if built well; extensions and Functions run on Shopify infrastructure and can replace script-heavy apps."}}
  ]
}
</script>
