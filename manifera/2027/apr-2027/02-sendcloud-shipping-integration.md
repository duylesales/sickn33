---
title: "Sendcloud Integration: Connecting Shipping Labels, Tracking and Returns to Your Own Software"
keywords: "sendcloud integration, sendcloud api, shipping label automation, parcel tracking integration, sendcloud koppeling"
buyer_stage: "Consideration"
target_persona: "Operations Manager / CTO of a Webshop, Wholesaler or Platform Shipping Parcels in Europe"
---

# Sendcloud Integration: Connecting Shipping Labels, Tracking and Returns to Your Own Software

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Sendcloud Integration: Connecting Shipping Labels, Tracking and Returns to Your Own Software",
  "description": "A practical guide to a Sendcloud integration for webshops, wholesalers and platforms: when to use the API instead of a plugin, authentication with API keys or OAuth2, default rate limits, creating shipments and labels, shipping options, service points, keeping systems in sync with event subscriptions instead of polling, returns, testing without paying for labels, architecture, monitoring and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-04-01",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/sendcloud-shipping-integration"},
  "about": [{"@type": "Thing", "name": "Sendcloud"}, {"@type": "Thing", "name": "Shipping integration"}, {"@type": "Thing", "name": "Parcel tracking"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Sendcloud API Developer Portal", "url": "https://sendcloud.dev/"},
    {"@type": "CreativeWork", "name": "Sendcloud: Quickstart", "url": "https://sendcloud.dev/docs/getting-started/"},
    {"@type": "CreativeWork", "name": "Sendcloud: Authentication", "url": "https://sendcloud.dev/docs/getting-started/authentication"},
    {"@type": "CreativeWork", "name": "Sendcloud: Rate limits", "url": "https://sendcloud.dev/docs/getting-started/rate-limits"},
    {"@type": "CreativeWork", "name": "Sendcloud: Creating test labels", "url": "https://sendcloud.dev/docs/getting-started/creating-test-labels"},
    {"@type": "CreativeWork", "name": "Sendcloud: Keep your system in sync", "url": "https://sendcloud.dev/docs/shipments/keep-your-system-in-sync"}
  ]
}
</script>

A Dutch wholesaler of professional cleaning products ships a few hundred parcels a day to businesses and consumers in the Netherlands, Belgium and Germany. Orders come from a B2B portal, a webshop and phone orders entered in the ERP. Warehouse staff currently copy addresses into the Sendcloud panel, print labels one by one and paste track and trace codes back into the ERP at the end of the day. Customers call to ask where their order is, and customer service has to open three screens to find out. The operations manager wants a Sendcloud integration that creates labels straight from the ERP, sends tracking information back automatically and handles returns without manual work.

Sendcloud is widely used by European webshops to manage carriers, labels, tracking and returns from one platform. Plugins exist for popular webshop platforms, but once orders come from several channels or your own software, a proper API integration becomes the backbone of your fulfilment process. This guide explains how the Sendcloud API works, which design choices matter and how to build an integration that warehouse staff, customer service and customers can rely on.

## Key Takeaways

- **Plugins suit standard webshops; the API suits custom flows**, multiple order sources, ERPs, warehouse systems and platforms.
- **Authenticate with API keys or OAuth2**, and keep secret keys out of code repositories and client-side code.
- **Respect the default rate limits**: Sendcloud documents higher limits for read requests than for write requests, with 429 responses when you exceed them.
- **Use event subscriptions for status changes** instead of polling; if you must poll, request only items changed since your last sync.
- **Test without paying for labels** using the free unstamped letter shipping options.
- **Design for shipping rules, service points and returns** from the start, not as afterthoughts.
- **Monitor label creation and tracking updates**, because shipping failures surface directly to customers.

## Plugin or API?

Sendcloud offers ready-made integrations with many webshop platforms and marketplaces. For a single webshop with standard processes, a plugin is often the fastest route. A custom API integration makes sense when:

- Orders come from several sources: a webshop, a B2B portal, marketplaces, phone orders or an ERP.
- The ERP or warehouse management system is the source of truth for orders and stock.
- Labels must be printed automatically at packing stations, triggered by scanning.
- You need custom rules for carrier choice, insurance, customs documents or multi-parcel shipments.
- You run a platform where many merchants ship through your software.
- Tracking information must appear in your own portal, emails or customer service tools.

## How the Sendcloud API Is Organised

The Sendcloud API Developer Portal documents two API generations, v2 and v3, with migration guidelines between them. The documentation covers, among other things:

- **Shipments**: creating shipments, shipping options and quotes, printing labels, cancelling and retrieving shipments, international shipping and multi-parcel (multicollo) shipments.
- **Shipping rules and defaults**: automating carrier and option choices based on order properties.
- **Addresses**: address validation, sender addresses and field limits.
- **Orders**: creating and managing orders and shipping them.
- **Dynamic checkout**: retrieving delivery options to show in your checkout.
- **Returns**: return methods and multi-parcel returns.
- **Service points**: finding pick-up points and integrating a hosted service point picker into checkout.
- **Parcel tracking**: retrieving tracking information and creating external parcels for tracking.
- **Marketplaces**: integration guidelines for platforms with several merchants.

For new integrations, check which API version Sendcloud recommends for the features you need, and plan migration if you build on v2.

## Authentication and Key Management

According to Sendcloud's authentication documentation, you register an account and obtain public and secret API keys for your integration. Sendcloud supports two methods:

- **Basic authentication**, where the public key is the username and the private key the password.
- **OAuth2**, a token-based mechanism where you obtain an access token and send it as a bearer token. An integration can be configured to enforce OAuth2.

Sendcloud warns not to share private API keys in publicly accessible places such as GitHub or client-side code. Practical rules:

- Store keys in a secrets manager or environment configuration, never in the repository.
- Call Sendcloud only from your back end, never directly from a browser or mobile app.
- Use separate integrations and keys per environment and, for platforms, per merchant where possible.
- Rotate keys when people with access leave and after any suspected exposure.

## Rate Limits

Sendcloud applies rate limits that depend on whether a request is considered safe or unsafe. Its documentation lists default limits of 1,000 requests per minute for safe methods (GET) and 100 requests per minute for unsafe methods (POST, PATCH, PUT, DELETE), with a burst allowance of 15 requests per second for unsafe methods. When you exceed a limit, the API returns HTTP 429 Too Many Requests, and Sendcloud advises monitoring your rate limit usage to identify bottlenecks.

For a busy warehouse, the limit on write requests matters most. Creating a label is a write request. If a batch of 500 orders is released at once, an integration that fires all requests simultaneously will hit the limit. Use a queue with controlled concurrency, retry with back-off on 429 responses and avoid unnecessary write calls, for example by not updating shipments that have not changed.

## Creating Shipments and Labels

A typical label flow:

1. **Order ready to ship**: the ERP or warehouse system marks an order as packed, or a packer scans it at a packing station.
2. **Shipment request**: the integration sends the address, parcel details such as weight and dimensions, order reference and the chosen shipping option, or lets shipping rules decide.
3. **Label retrieval**: the integration retrieves the label in the required format and sends it to the correct printer at the packing station.
4. **Write-back**: the tracking number and carrier are stored in the ERP and order system.
5. **Customer notification**: tracking information is sent to the customer through Sendcloud or your own emails.

Key design points:

- **Address quality**: validate addresses before creating shipments, respect carrier field length limits and handle house number additions correctly, which is a frequent source of errors in Dutch and Belgian addresses.
- **Idempotency**: use the order number as a reference and check whether a shipment already exists before creating another, so retries do not produce duplicate labels.
- **Weights and dimensions**: send accurate values, because carriers may charge corrections for incorrect parcel data.
- **International shipments**: include customs information such as item descriptions, HS codes, values and country of origin for shipments outside the EU customs territory.
- **Multi-parcel orders**: decide whether to use multicollo shipments or separate parcels, depending on carrier support.

## Shipping Options and Rules

Carrier choice affects cost, delivery speed and customer satisfaction. Sendcloud supports shipping options, quotes and shipping rules. Decide where your logic lives:

| Logic in Sendcloud shipping rules | Logic in your own software |
|---|---|
| Easy for operations staff to change | Can use data Sendcloud does not have, such as customer contracts |
| Visible in the Sendcloud panel | Version-controlled and testable |
| Good for simple rules by weight, country or value | Good for complex rules combining stock location, SLAs and margins |

Many companies combine both: business-critical rules in their own software, simple defaults in Sendcloud.

## Service Points and Checkout

Pick-up points are popular with consumers in the Benelux and Germany. Sendcloud's documentation covers finding service points through the API and integrating a hosted service point picker into checkout, as well as dynamic checkout for retrieving delivery options. The selected service point must flow through the order into the shipment request. Test this flow end to end, including what happens when a chosen service point closes before the parcel is shipped.

## Keeping Your Systems in Sync

Customers expect accurate tracking, and customer service needs current statuses. Sendcloud's guide on keeping your system in sync recommends three methods in order of preference:

1. **Event subscriptions**: Sendcloud sends each parcel status change to your endpoint once, so you do not need to poll. In API v2 this is the parcel status change webhook; in API v3 the Event Subscriptions API.
2. **Incremental polling**: if you must poll, request only items changed since your last sync using an updated-after filter.
3. **Lookups by ID**: request only the items you know about.

Polling all parcels repeatedly wastes your rate limit budget and delays updates. A webhook endpoint should:

- Verify that requests come from Sendcloud, using the verification mechanism Sendcloud provides.
- Respond quickly and process events asynchronously through a queue.
- Be idempotent, because events can be delivered more than once in edge cases.
- Map carrier statuses to a small set of statuses meaningful to your business: label created, in transit, out for delivery, delivered, exception, returned.

## Returns

Returns are part of the customer experience and of your costs. Sendcloud supports return methods and multi-parcel returns through its Returns API. An integrated returns flow lets customers create a return from your portal or a return page, creates a return label, notifies the warehouse of incoming returns and triggers refunds or credit notes once items are received and checked. Capture return reasons in structured form; they are valuable input for product quality, descriptions and sizing information.

## Testing Without Paying for Labels

Creating real labels during development costs money. Sendcloud documents two ways to test:

- **Unstamped letter shipping options**: free test options for outgoing shipments and for returns. Sendcloud recommends using these whenever possible.
- **Create and cancel**: create a real label and cancel it within the deadline. This depends on the carrier accepting cancellation; some carriers do not allow cancellation once a label is created or manifested, and you are charged for labels you cannot cancel.

Combine these with automated tests using recorded API responses for mapping logic, and test carrier-specific behaviour carefully with a small number of real labels before go-live.

## Architecture for a Robust Integration

A reliable Sendcloud integration usually consists of:

- **An integration service** separate from the webshop and ERP, so shipping keeps working when one of them is slow.
- **Queues** for shipment creation and status events, with retries and dead-letter handling.
- **A mapping layer** for addresses, shipping options, statuses and carrier references.
- **A printer service** at packing stations that receives labels and prints them automatically.
- **An admin screen** where operations staff can see failed shipments, correct addresses and retry.
- **Logs and metrics** for every request and event, with correlation IDs linking orders, shipments and tracking events.

For platforms with many merchants, Sendcloud's marketplace guidelines describe centralised, decentralised and hybrid integration models; choose based on who owns the carrier contracts and the customer relationship.

## Peak Season Preparation

Black Friday, Sinterklaas and Christmas multiply parcel volumes. Prepare by:

- Load testing your own integration with realistic order volumes, staying within Sendcloud's rate limits.
- Spreading label creation over the day instead of releasing all orders at once.
- Checking carrier pick-up capacity and cut-off times.
- Preparing fallback carriers and rules for disruptions.
- Making sure someone monitors the integration during peak days.

## Customer Communication Around Shipping

Shipping is one of the moments where customers pay most attention to your brand. Once tracking data flows into your systems, you can improve communication in several ways:

- **Proactive notifications** when a parcel is delayed or an exception occurs, before the customer has to ask.
- **Consistent branding** in tracking emails and tracking pages, whether they are sent by Sendcloud or by your own platform.
- **Clear delivery expectations** in checkout, based on real carrier cut-off times rather than optimistic promises.
- **Self-service options** for B2B customers, such as downloading proofs of delivery or seeing all open shipments for their account.
- **Consistent language**: map technical carrier statuses to a few clear messages in Dutch, French, German and English, depending on your markets.

Decide which system sends which message. Customers who receive the same notification twice, or none at all, quickly lose trust.

## Measuring Whether the Integration Works

Define a few metrics before go-live and track them afterwards:

| Metric | Why it matters |
|---|---|
| Time from packing to label printed | Shows whether label creation slows down packers |
| Share of shipments created without manual correction | Measures address and data quality |
| Label creation failures per day | Early warning for configuration or carrier issues |
| Time from carrier scan to status visible in your systems | Shows whether status synchronisation works |
| Delivery status questions to customer service | Business impact of better tracking information |
| Shipping cost per order by carrier | Input for carrier rules and contract negotiations |

Compare the numbers before and after go-live, so the investment in the integration can be justified with facts rather than impressions. Review these numbers monthly with operations and customer service. They show where to invest next, for example in better address validation at checkout or in different carrier rules.

## Data Protection

Shipping data contains names, addresses, phone numbers and email addresses. Treat it as personal data under the GDPR: share only what carriers need, limit retention of shipping data in logs, restrict access to admin screens and include Sendcloud and carriers in your records of processing and data processing agreements as appropriate.

## A Worked Example: From Copy-Paste to Scan-and-Print

Return to the cleaning products wholesaler. The team builds an integration service between the ERP and Sendcloud. When a packer scans an order at a packing station, the service validates the address, creates a shipment with the right shipping option based on country, weight and customer agreements, and sends the label to the station printer within seconds. Tracking numbers are written back to the ERP and B2B portal. Sendcloud event subscriptions update statuses in the portal, so business customers see where their delivery is without calling. Returns are created from the portal with a return label, and the warehouse sees expected returns in advance. A queue respects rate limits during busy afternoons, and an exception screen shows the few shipments that fail on address errors. Packing time per order drops noticeably and calls to customer service about delivery status decrease.

## Common Mistakes

- Calling Sendcloud from the browser or committing API keys to a repository.
- Firing hundreds of label requests at once and hitting rate limits.
- Polling all parcels for status changes instead of using event subscriptions.
- Creating duplicate labels because retries are not idempotent.
- Ignoring address field limits and house number additions.
- Testing with real labels that cannot be cancelled.
- Leaving customs information incomplete for non-EU shipments.
- No admin screen for failed shipments, forcing developers to fix operational problems.
- Treating shipping data as non-personal data.

## How Manifera Builds Shipping Integrations

Manifera builds shipping and fulfilment integrations that connect Sendcloud and carriers to webshops, B2B portals, ERPs and warehouse systems. We design label flows with automatic printing, shipping rule logic, service point checkout, tracking through event subscriptions, returns portals, rate limit aware queues and admin screens for operations teams. Our engineers in Ho Chi Minh City build and maintain these integrations, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Operations manager) Is the Sendcloud plugin for our webshop enough?

For a single webshop with standard processes, often yes. When orders come from several channels or the ERP is leading, an API integration is usually better.

### (Scenario: Developer) How do we avoid hitting Sendcloud rate limits?

Queue write requests, respect the documented limits, back off on 429 responses and use event subscriptions instead of polling.

### (Scenario: QA engineer) How can we test without paying for labels?

Use Sendcloud's free unstamped letter shipping options for shipments and returns, and only test carrier-specific labels when they can be cancelled.

### (Scenario: Customer service lead) Can tracking appear in our own customer portal?

Yes. Subscribe to parcel status events and show mapped statuses in your portal and emails.

### (Scenario: CTO) Should shipping rules live in Sendcloud or in our software?

Simple rules can live in Sendcloud; complex, business-critical rules are easier to test and version in your own software.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Operations manager) Is the Sendcloud plugin for our webshop enough?", "acceptedAnswer": {"@type": "Answer", "text": "Often for one standard webshop; multiple channels usually need the API."}},
    {"@type": "Question", "name": "(Scenario: Developer) How do we avoid hitting Sendcloud rate limits?", "acceptedAnswer": {"@type": "Answer", "text": "Queue writes, back off on 429 responses and use event subscriptions."}},
    {"@type": "Question", "name": "(Scenario: QA engineer) How can we test without paying for labels?", "acceptedAnswer": {"@type": "Answer", "text": "Use the free unstamped letter shipping options."}},
    {"@type": "Question", "name": "(Scenario: Customer service lead) Can tracking appear in our own customer portal?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, using parcel status event subscriptions."}},
    {"@type": "Question", "name": "(Scenario: CTO) Should shipping rules live in Sendcloud or in our software?", "acceptedAnswer": {"@type": "Answer", "text": "Simple rules in Sendcloud, complex rules in your own software."}}
  ]
}
</script>
