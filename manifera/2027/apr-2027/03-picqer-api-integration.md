---
title: "Picqer API Integration: Connecting Your Warehouse to Webshops, ERP and Custom Software"
keywords: "picqer api integration, picqer koppeling, warehouse management integration, picqer webhooks, wms api integration"
buyer_stage: "Consideration"
target_persona: "Operations Director / CTO of a Webshop, Wholesaler or Fulfilment Company Using Picqer"
---

# Picqer API Integration: Connecting Your Warehouse to Webshops, ERP and Custom Software

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Picqer API Integration: Connecting Your Warehouse to Webshops, ERP and Custom Software",
  "description": "A practical guide to a Picqer API integration: when native integrations are not enough, authentication with API keys, rate limits and back-off, efficient pagination with sinceid and beforeid, the order and stock flows Picqer recommends for store integrations, reliable webhooks with signature validation and retries, fulfilment customers, architecture, testing, monitoring and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-04-02",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/picqer-api-integration"},
  "about": [{"@type": "Thing", "name": "Picqer"}, {"@type": "Thing", "name": "Warehouse management system"}, {"@type": "Thing", "name": "API integration"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Picqer API documentation", "url": "https://picqer.com/en/api"},
    {"@type": "CreativeWork", "name": "Picqer API: Webhooks", "url": "https://picqer.com/en/api/webhooks"},
    {"@type": "CreativeWork", "name": "Picqer API: Orders", "url": "https://picqer.com/en/api/orders"},
    {"@type": "CreativeWork", "name": "Picqer API: Picklists", "url": "https://picqer.com/en/api/picklists"},
    {"@type": "CreativeWork", "name": "Sendcloud API Developer Portal", "url": "https://sendcloud.dev/"}
  ]
}
</script>

A Dutch company selling baby products through its own webshop, bol and a handful of retail partners moved its warehouse to Picqer two years ago. The native webshop integration works well, but the business has grown. Retail partners send orders through EDI, the B2B portal is custom-built, purchasing is planned in a separate tool and finance wants stock values per day. Every evening someone exports CSV files from Picqer, adjusts them in a spreadsheet and imports them elsewhere. Twice last month, stock for a popular product was wrong on the webshop, leading to cancelled orders. The operations director asks for a Picqer API integration that connects the warehouse to all the other systems automatically.

Picqer is a warehouse management system widely used by webshops and fulfilment companies in the Netherlands and Belgium. Its native integrations cover common webshop platforms, but as soon as you have custom software, several sales channels or specific processes, the API becomes the way to connect everything. This guide explains how the Picqer API works and how to build integrations that stay reliable as order volumes grow.

## Key Takeaways

- **Almost everything in Picqer is available through its REST API**, from products and stock to orders, picklists, shipments, purchase orders and returns.
- **Authenticate with a dedicated API key per application** and send a meaningful User-Agent header, as Picqer requires.
- **Support rate limits from day one.** Picqer calls forgotten rate limit handling the number one issue for API users.
- **Use sinceid and beforeid to page through large lists**, because large offsets get slower.
- **Use webhooks instead of polling**, queue incoming events and respond immediately to avoid retries and deactivation.
- **Validate webhook signatures** with a secret, so you can trust that events come from Picqer.
- **Follow Picqer's recommended flows** for store integrations: products in, paid orders in, closed picklists and stock changes out.

## When You Need the API

Picqer's native integrations are the quickest route for standard webshops. Custom integration work is usually needed when:

- Orders come from channels without a native integration: a custom B2B portal, EDI from retailers, phone orders or a marketplace connector you built yourself.
- Your ERP is the source of truth for products, prices or customers.
- Purchasing, forecasting or finance tools need warehouse data.
- You operate a fulfilment business and want to give clients a portal or API access.
- You need custom logic around order priorities, shipping methods or packaging.

## How the Picqer API Works

Picqer's documentation describes a RESTful API with JSON data, accessible only over HTTPS. All Picqer users have access to the API, and Picqer states that almost all actions available in the app can also be done through the API. Each Picqer account has its own subdomain and therefore its own API base URL, so your integration must be configurable per account. Picqer versions the API in the URL: non-backward-compatible changes lead to a new version, with the documentation listing the active version.

The API covers a broad set of resources, including customers, products, product stock and compositions, orders, picklists, batches, shipments, purchase orders, receipts, returns, backorders, warehouses, locations, suppliers, price lists, shipping providers, packing stations, fulfilment and webhooks. Picqer also offers a free account for developers for testing purposes, on request.

## Authentication and Identification

Picqer uses HTTP Basic authentication with an API key as the username; the password is ignored. API keys are created and revoked in the Picqer app and cannot be used to log in to the web application. Picqer recommends a dedicated API key per application as the best security practice.

Picqer also requires a User-Agent header that includes the name of your application and a website or email address, so Picqer can contact you if needed. Practical rules:

- One API key per integration, stored in a secrets manager, never in code.
- A clear User-Agent identifying your company and integration.
- Revoke keys when an integration is retired or a supplier relationship ends.
- Never call the Picqer API from browsers or mobile apps; always from your back end.

## Rate Limits: Build Them In From the Start

Picqer applies a rate limit per API key. Its documentation mentions a normal limit of 500 requests per minute, which can be adjusted dynamically depending on platform load. Response headers show the current limit and how many requests remain. When you hit the limit, Picqer responds with 429 Too Many Requests and ignores the request. Picqer's advice is direct: support rate limits in your application from the start, back off when you hit the limit and retry failed requests later. It describes forgetting to support rate limiting as the number one issue for users of its API.

In practice:

- Read the rate limit headers and slow down as the remaining budget gets low.
- Treat a 429 as "not processed" and retry later, never as success.
- Use queues for bulk updates, such as price or product changes for the whole catalogue.
- Keep in mind that several integrations sharing one key share one budget; separate keys per application help.

## Pagination That Scales

Most list requests return at most 100 results, and an offset parameter retrieves the next page. Picqer notes that the higher the offset, the slower the request. For large lists, such as syncing all products, it recommends the sinceid and beforeid parameters instead, so every page takes about the same time. These parameters also support incremental syncs: use the highest ID you already have as sinceid to retrieve only new records. They work on orders, picklists, products, customers, locations, shipments, purchase orders and stock history.

This matters for nightly synchronisations and initial imports. An integration that pages with large offsets through tens of thousands of products becomes slower every month and eventually runs into time limits.

## The Recommended Store Integration Flow

Picqer's documentation lists the processes a custom store integration should implement to behave like its native integrations:

1. **Create products in Picqer** when new products are added to the store.
2. **Create the customer and the order in Picqer** when an order in the store is paid.
3. **Update the order status in the store**, and optionally email the customer, when a picklist is closed and shipped, using the picklist closed webhook.
4. **Update stock in the store in real time** using the free stock changed webhook.

This flow is a good blueprint for any sales channel, including custom B2B portals and marketplace connectors.

| Direction | Trigger | Action |
|---|---|---|
| Channel to Picqer | New product in the channel or ERP | Create or update product in Picqer |
| Channel to Picqer | Order paid or approved | Create customer and order in Picqer |
| Picqer to channel | Picklist closed (shipped) | Update order status, add tracking, notify customer |
| Picqer to channel | Free stock changed | Update available stock in every channel |
| Picqer to ERP | Receipts, returns, stock history | Update inventory valuation and purchasing |

## Orders: Getting the Details Right

When creating orders through the API, pay attention to:

- **External references**: store the channel's order number in Picqer and Picqer's order ID in the channel, so orders can be matched and duplicates prevented.
- **Payment status**: send orders to the warehouse only when they are paid or approved for invoice, depending on your B2B terms.
- **Shipping method and service points**: pass the chosen shipping method and pick-up point so the warehouse ships correctly.
- **Priorities and cut-off times**: express shipments or key accounts may need priority handling.
- **Order fields**: Picqer supports custom order fields for information such as delivery instructions or retailer references.

## Stock: One Source of Truth

Stock errors are the most visible integration problem: customers order products that are not available, or products appear sold out while the warehouse is full. Picqer distinguishes between physical stock and free stock, the amount still available after reservations for orders and picklists. Sales channels should normally receive free stock. Use the free stock changed webhook to update channels in near real time, and run a periodic full reconciliation to catch missed events. If several channels sell the same products, consider buffers for fast movers.

## Webhooks Done Right

Picqer's webhooks push notifications when events happen, so you do not need to poll the API, for example to check whether a picklist is closed. Events cover orders, picklists, products, stock and more. The documentation describes important behaviour:

- Your endpoint must respond with 200 OK, 201 Created or 202 Accepted within 10 seconds; otherwise the call counts as failed.
- Failed calls are retried 15 times over roughly 17 hours, after which the call is marked as a complete failure.
- A webhook is deactivated if it keeps failing: after 5 complete failures within 24 hours for the same webhook. It can then be reactivated through the API.
- If you register a webhook with a secret, Picqer signs deliveries with an X-Picqer-Signature header, an HMAC SHA256 hash of the request body.

Picqer's own advice for minimising failures is to store incoming webhooks in your own queue, respond immediately with 200 OK and process them afterwards. A reliable webhook receiver therefore:

1. Validates the signature using the shared secret.
2. Stores the raw event in a queue or table.
3. Returns 200 OK immediately.
4. Processes events asynchronously and idempotently, since retries can deliver the same event more than once.
5. Monitors webhook status and alerts when a hook is deactivated.

## Fulfilment Companies and Client Access

For companies running Picqer Fulfilment, the API can also be used by their clients within a limited scope: API keys can be linked to a fulfilment customer, and webhooks can be registered per fulfilment customer so they only receive that customer's events. This allows fulfilment providers to offer clients direct integrations, or to build their own client portal on top of Picqer data, with each client seeing only their own orders and stock.

## Purchasing, Receipts and Returns

Order and stock flows get most attention, but the inbound side of the warehouse matters just as much for accurate stock and finance:

- **Purchase orders** can be created in Picqer from a purchasing or forecasting tool, so the warehouse knows what to expect and when.
- **Receipts** record what actually arrived, including partial deliveries and differences from the purchase order. Feeding receipts back to the ERP keeps supplier invoices and stock valuation aligned.
- **Returns** registered in Picqer should update the sales channel and trigger refunds or credit notes according to your policy, with return reasons captured for analysis.
- **Backorders** need clear communication: decide whether customers are informed automatically and whether partial shipments are allowed.

Integrating these flows removes the spreadsheets that typically sit between the warehouse, purchasing and finance, and gives management a reliable view of inventory value and supplier performance.

## Migrating Data Into Picqer

When you move to Picqer or add a new channel, an initial data load is often required: products with barcodes and dimensions, customers, locations and opening stock. Treat this as a project of its own. Clean product data before importing, agree on identifiers that will be used across all systems, import in batches that respect rate limits and verify the result with spot checks and totals. Keep the import scripts, because you will need them again for new product ranges or a second warehouse.

## Connecting Shipping

Picqer works with shipping providers and also supports custom shipping methods, including a JSON push option for integrating your own shipping logic. Many Picqer users combine it with a shipping platform such as Sendcloud. Decide which system owns carrier selection and label creation, and make sure tracking numbers flow back to the sales channel when the picklist is closed.

## Architecture for Several Channels

When Picqer connects to several channels and back-office systems, a central integration layer keeps things manageable:

- **Adapters per channel** for the webshop, B2B portal, EDI and marketplaces.
- **A core order and stock service** that applies business rules once.
- **Queues** for inbound orders and outbound stock and status updates.
- **A webhook receiver** with signature validation and storage.
- **Scheduled reconciliations** that compare stock and order statuses across systems.
- **An exception dashboard** where operations staff resolve failed orders without developers.

This avoids a spider web of point-to-point connections, each implementing stock rules differently.

## Testing and Go-Live

- Request a developer test account from Picqer and build against it.
- Test with realistic data volumes, including initial product imports with sinceid paging.
- Simulate webhook failures and verify that retries and idempotency work.
- Run the new integration in parallel with existing processes for a period and compare results.
- Plan the cut-over outside peak periods, with a rollback plan.

## Monitoring What Matters

Monitor orders created in channels versus orders in Picqer, picklists closed versus orders marked shipped in channels, stock differences between Picqer and channels, 429 responses, webhook deactivations and processing delays. Alerts should go to someone who can act, and dashboards should show the health of each channel at a glance.

## A Worked Example: One Stock Truth for Every Channel

Return to the baby products company. The team builds an integration layer between Picqer, the webshop, the B2B portal, an EDI gateway for retail partners and the ERP. Paid orders from every channel are created in Picqer with their channel reference. A webhook receiver validates signatures, queues events and responds immediately. When a picklist is closed, the channel order is updated with tracking information. Free stock changes are pushed to all channels within seconds, with small buffers on fast movers, and a nightly reconciliation corrects any differences. Stock history feeds the ERP for valuation. The evening CSV exports disappear, and stock-related cancellations become rare.

## Common Mistakes

- No rate limit handling, causing ignored requests during busy periods.
- Paging through large lists with growing offsets.
- Slow webhook endpoints that time out and get deactivated.
- No signature validation on webhooks.
- Sending physical stock instead of free stock to sales channels.
- Creating duplicate orders because external references are not checked.
- One API key shared by several integrations and suppliers.
- No reconciliation to catch missed events.
- Point-to-point connections without a central place for business rules.

## How Manifera Builds Warehouse Integrations

Manifera builds integrations between warehouse management systems such as Picqer and webshops, B2B portals, EDI, ERP and shipping platforms. We design order and stock flows, rate limit aware queues, reliable webhook receivers with signature validation, reconciliation jobs and exception dashboards for operations teams, and we build client portals for fulfilment companies. Our engineers in Ho Chi Minh City build and maintain these integrations, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Operations director) Do we need a custom integration if Picqer integrates with our webshop?

Not for the webshop itself. Custom integration becomes valuable when you add channels or systems without native integrations, such as a B2B portal, EDI or an ERP.

### (Scenario: Developer) Why are some of our Picqer API requests ignored?

You are probably hitting the rate limit. Picqer returns 429 and ignores the request; back off and retry later.

### (Scenario: Integration engineer) Why was our webhook deactivated?

Picqer deactivates webhooks after repeated complete failures. Respond within 10 seconds, ideally immediately after queuing the event, and reactivate the hook through the API.

### (Scenario: E-commerce manager) Which stock figure should our webshop show?

Usually free stock, which accounts for reservations, updated through the free stock changed webhook.

### (Scenario: Fulfilment company owner) Can our clients integrate with our Picqer account?

Yes, within a limited scope, using API keys and webhooks linked to their fulfilment customer.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Operations director) Do we need a custom integration if Picqer integrates with our webshop?", "acceptedAnswer": {"@type": "Answer", "text": "Not for the webshop; yes for additional channels and systems."}},
    {"@type": "Question", "name": "(Scenario: Developer) Why are some of our Picqer API requests ignored?", "acceptedAnswer": {"@type": "Answer", "text": "Probably rate limiting; back off and retry."}},
    {"@type": "Question", "name": "(Scenario: Integration engineer) Why was our webhook deactivated?", "acceptedAnswer": {"@type": "Answer", "text": "Repeated failures; respond quickly and reactivate the hook."}},
    {"@type": "Question", "name": "(Scenario: E-commerce manager) Which stock figure should our webshop show?", "acceptedAnswer": {"@type": "Answer", "text": "Usually free stock via the free stock changed webhook."}},
    {"@type": "Question", "name": "(Scenario: Fulfilment company owner) Can our clients integrate with our Picqer account?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, with keys and webhooks linked to their fulfilment customer."}}
  ]
}
</script>
