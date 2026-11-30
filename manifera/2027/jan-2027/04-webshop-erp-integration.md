---
title: "Webshop ERP Integration: Stock, Orders and Prices Without Nightly Chaos"
keywords: "webshop erp integration, webshop koppeling erp, ecommerce erp integration, exact online webshop koppeling, business central webshop integration"
buyer_stage: "Consideration"
target_persona: "IT Manager / Operations Director"
---

# Webshop ERP Integration: Stock, Orders and Prices Without Nightly Chaos

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Webshop ERP Integration: Stock, Orders and Prices Without Nightly Chaos",
  "description": "An engineering guide to webshop ERP integration for European retailers and wholesalers: data ownership, batch versus event-driven synchronisation, connectors versus middleware versus custom integration, idempotency and error queues, stock accuracy, price synchronisation, order and status flows, monitoring, testing and cut-over, with examples from common ERPs used in the Netherlands.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-01-02",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/webshop-erp-integration"},
  "citation": [
    {"@type": "CreativeWork", "name": "Enterprise Integration Patterns", "url": "https://www.enterpriseintegrationpatterns.com/"},
    {"@type": "CreativeWork", "name": "Microsoft Learn: Business Central API v2.0", "url": "https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/api-reference/v2.0/"},
    {"@type": "CreativeWork", "name": "Martin Fowler: What do you mean by Event-Driven?", "url": "https://martinfowler.com/articles/201701-event-driven.html"}
  ]
}
</script>

At 02:00 a scheduled job exports the day's webshop orders to the ERP. At 03:00 another job imports stock levels back. At 08:15 customer service discovers that eleven orders are missing, four were imported twice and a product that sold out at 21:00 kept selling until morning. Every company with a webshop and an ERP knows some version of this story. Webshop ERP integration, or "webshop koppeling met ERP" as Dutch teams call it, is rarely difficult because of the API calls. It is difficult because of timing, ownership and failure.

This guide explains how to design an integration that keeps stock, prices and orders consistent, recovers from failures without manual repair and gives your team visibility into what is happening.

## Key Takeaways

- **Decide data ownership first**: which system is the source of truth for each type of data.
- **Move from nightly batches to events** for data where timing matters, such as orders and stock.
- **Every message must be processed exactly once in effect**, through idempotency and deduplication.
- **Failures go to a visible error queue**, not into a log nobody reads.
- **Choose the integration style deliberately**: standard connector, middleware or custom integration.
- **Monitor business outcomes**, not just technical uptime.

## Start With Ownership, Not With Fields

The most common cause of integration problems is two systems believing they own the same data. Before discussing APIs, agree for each data type who owns it, who may change it and in which direction it flows. A typical division for a retailer or wholesaler:

| Data | Owner | Flow |
| --- | --- | --- |
| Item master: codes, units, VAT category | ERP | ERP to webshop |
| Marketing content: descriptions, images | PIM or webshop | To webshop |
| Prices and customer conditions | ERP | ERP to webshop |
| Stock and availability | ERP or WMS | ERP to webshop |
| Customer accounts and addresses | ERP for B2B, webshop for consumers | Agreed per field |
| Orders | Webshop creates, ERP processes | Webshop to ERP |
| Order status, shipments, invoices | ERP or WMS | To webshop |

Write this down and get operations, finance and e-commerce to agree. Many "integration bugs" turn out to be undocumented business decisions.

## Batch Versus Event-Driven Synchronisation

Batch jobs export or import data on a schedule. They are simple and still useful for large, slowly changing datasets, such as nightly product data refreshes. They are a poor fit for orders and stock, because the delay between batches is exactly when things go wrong.

Event-driven synchronisation sends a message when something happens: an order is placed, stock changes, a shipment is created. Martin Fowler's article on what people mean by event-driven describes several patterns, from simple event notification to event-carried state transfer. For webshop integrations, a practical approach is:

- **Orders**: an event per order, sent immediately to a queue and processed by the integration.
- **Stock**: events from the ERP or WMS when stock changes, or frequent incremental polling if the ERP cannot send events.
- **Prices**: events on price changes, plus a periodic full refresh as a safety net.
- **Status and shipments**: events from the ERP or WMS to update the webshop and notify customers.

Most real integrations combine both: events for timing-sensitive data, batches for reconciliation.

## Three Integration Styles

**Standard connectors.** Many ERPs popular in the Netherlands, such as Exact Online, AFAS, SAP Business One and Microsoft Dynamics 365 Business Central, have ready-made connectors for common webshop platforms. They are quick to set up and work well when your processes are standard. They become limiting when you need custom pricing logic, multiple warehouses, special order types or detailed error handling.

**Middleware or integration platforms.** An integration platform sits between systems, transforms data and orchestrates flows. It helps when you connect several systems, such as webshop, ERP, WMS, PIM and marketplaces, and want one place to monitor and change integrations. It adds licence costs and another system to manage.

**Custom integration.** A purpose-built integration service, using the ERP's API, such as the Business Central API documented by Microsoft, gives full control over logic, performance and error handling. It requires engineering capacity to build and maintain, but often costs less over time for complex or high-volume scenarios than bending a connector to fit.

The right choice depends on volume, complexity, the number of systems and how much change you expect.

## Exactly-Once in Effect: Idempotency and Deduplication

Networks fail, APIs time out and messages get delivered twice. An integration that creates a sales order every time it receives an order message will eventually create duplicates. The Enterprise Integration Patterns catalogue describes the idempotent receiver, a component that can safely process the same message more than once.

In practice:

- Give every message a unique identifier, such as the webshop order number.
- Before creating a record in the ERP, check whether one with that reference already exists.
- Store a log of processed message IDs and outcomes.
- Make updates absolute rather than relative where possible, for example "stock is 42" instead of "stock decreased by 3".

With these rules, retries become safe, and safe retries are what make an integration robust.

## Error Queues and Manual Resolution

Some messages will fail for business reasons: an unknown article code, a customer blocked for credit, a VAT number that the ERP rejects. Those failures must not disappear. Route them to an error queue with the original message, the error and the time, and give operations staff a screen where they can see failures, correct data and retry. Alerts should notify the right person when failures exceed a threshold or when a message has been waiting too long.

The goal is that nobody ever has to search logs to find out why an order is missing.

## Stock Accuracy

Overselling and phantom stock damage customer trust. Factors that affect accuracy:

- **Latency**: the time between a stock change and the webshop showing it.
- **Reservations**: orders placed online but not yet processed in the ERP still reduce available stock. Either reserve stock in the ERP immediately or keep a reservation layer in the integration.
- **Multiple sales channels**: shops, marketplaces and B2B portals all draw from the same stock.
- **Safety buffers**: for fast-moving items, show stock as unavailable slightly before it reaches zero.
- **Warehouses and lead times**: availability per warehouse and expected delivery dates.

Measure overselling incidents and compare webshop stock with ERP stock daily to catch drift.

## Price Synchronisation

Prices are usually owned by the ERP. For consumer webshops, synchronising price changes is enough. For B2B webshops with customer-specific prices, decide between synchronised price lists per customer group or customer and real-time price calculation through the ERP API for items in view. Real-time pricing is accurate but depends on ERP performance; synchronised lists are fast but must be complete and current. Many B2B stores combine both: synchronised prices for browsing, a real-time check at cart and checkout.

## Order Flow and Status Updates

An order passes through several states: placed, paid or approved, imported into the ERP, picked, shipped, invoiced and possibly returned. Customers and customer service want to see these states. Map ERP and WMS statuses to webshop statuses, send shipment and tracking information automatically and make sure cancellations and returns flow back correctly. Partial shipments and backorders need explicit handling, because they confuse customers when the webshop shows "completed" while half the order is still waiting.

## Performance and API Limits

ERP APIs have limits on requests and throughput, and some are slower than webshops expect. Design accordingly: batch updates where the API allows, cache data that changes rarely, spread large synchronisations over time and avoid calling the ERP synchronously during page loads unless necessary. Load-test the integration with peak-season volumes before peak season.

## Marketplaces and Multiple Channels

Many webshops also sell through marketplaces such as Bol, Amazon or sector-specific platforms, and sometimes through physical shops or a separate B2B portal. Each channel creates orders and consumes stock. Without a central view, the same last unit is sold twice in different places. Two architectural options help. The ERP can act as the hub, with every channel integrated to it and stock allocated centrally. Alternatively, an order management layer can sit between channels and the ERP, routing orders, reserving stock and applying channel-specific rules before the ERP receives clean orders. The second option adds a component but gives more control when the number of channels grows. Whichever you choose, avoid point-to-point integrations between every channel and every system, because the number of connections multiplies quickly.

## Returns, Refunds and Credit Notes

Returns are where integrations most often fall apart, because they cross systems in the opposite direction. A customer requests a return in the webshop, the warehouse receives and inspects it, the ERP books the stock back and creates a credit note, and the payment provider refunds the customer. Each step can fail or happen out of order. Define the flow explicitly: which system initiates the refund, when stock becomes available again, how partial returns and damaged goods are handled and how the webshop shows the customer where their return stands. Test returns as thoroughly as orders.

## Customer Data and GDPR

Integrations copy personal data between systems: names, addresses, phone numbers and order histories. Minimise what is copied, protect credentials and connections, log access and make sure deletion requests reach every system that holds the data. If an integration platform or external service processes customer data, it is a processor under GDPR and needs appropriate agreements. Map these flows once; it makes both privacy requests and security reviews much easier.

## Planning for Peak Season

Peak periods such as Black Friday, Sinterklaas and Christmas multiply order volumes and expose integration bottlenecks. Before the season, review queue capacity, ERP API limits, worker scaling and alert thresholds, and agree on a change freeze for the integration in the busiest weeks. Run a load test with expected peak volumes in a test environment. During peak, staff a short daily check of the integration dashboard, so backlogs are handled within hours rather than discovered after the weekend.

## Choosing Between Real Time and Good Enough

Not everything needs to be real time, and real time everywhere is expensive. Ask for each flow what happens if data is ten seconds, ten minutes or ten hours old. Orders should reach the ERP quickly so picking can start; product descriptions can wait for a nightly refresh. Matching freshness to business impact keeps the integration simpler and cheaper to run, and it gives you a clear, documented answer when someone asks why a particular field updates hourly rather than instantly.

## Monitoring What Matters

Technical monitoring tells you whether the integration service is running. Business monitoring tells you whether it is doing its job. Track:

- Orders placed in the webshop versus orders created in the ERP per hour.
- Age of the oldest unprocessed message.
- Number of messages in the error queue.
- Stock differences between systems.
- Time from shipment in the WMS to tracking information in the webshop.

Dashboards and alerts on these numbers catch problems before customers do.

## Testing and Cut-Over

Test with realistic data in an ERP test environment: all order types, payment methods, B2B and consumer customers, discounts, returns, cancellations and failures. Simulate ERP downtime and check that orders wait and process later. For cut-over from an old integration, run both in parallel for a period where possible, compare results and switch when differences are explained.

## Documentation and Ownership

Integrations outlive the people who built them. Document data ownership, flows, mappings, error handling and operational procedures. Assign a business owner for integration issues and a technical owner for the integration itself. This prevents the familiar situation where everybody depends on the integration and nobody knows how it works.

## How Manifera Builds ERP Integrations

Since 2014, Manifera has connected webshops, B2B portals and business applications to ERP, WMS, PIM and accounting systems for European clients, as part of more than 160 delivered projects. Our [custom software development](https://www.manifera.com/services/custom-software-development/) teams design integrations with clear ownership, event-driven flows where timing matters, idempotent processing, error queues with operational screens and business monitoring. Client contact and governance are handled from our Amsterdam office at Herengracht 420, engineering from our development centre in Ho Chi Minh City, which also allows monitoring coverage across European and Asian working hours. Read more on our [about page](https://www.manifera.com/about-us/).

## Frequently Asked Questions (FAQ)

### (Scenario: Operations director with duplicate orders) Why does our integration import some orders twice?

Usually because retries after timeouts are not idempotent: the integration does not check whether an order with the same reference already exists. Unique message IDs, existence checks and a processed-message log solve it.

### (Scenario: IT manager choosing an approach) Should we use a standard connector or build a custom integration?

Use a standard connector when your processes are standard and volumes moderate. Consider middleware when several systems must be connected, and a custom integration when logic, volume or error handling exceed what connectors support.

### (Scenario: E-commerce manager fighting overselling) How fresh must stock data be?

It depends on how fast items sell. For fast movers, near real-time updates plus reservations for unprocessed orders are needed; for slow movers, periodic updates may suffice. Daily reconciliation catches drift.

### (Scenario: CFO asking about risk during ERP downtime) What happens to webshop orders when the ERP is unavailable?

In a well-designed integration, orders wait in a queue and are processed automatically when the ERP returns, without duplicates. Customers can keep ordering, and operations sees the backlog on a dashboard.

### (Scenario: Marketing lead watching search performance) Can integration problems affect SEO or AI search visibility?

Yes, indirectly. Wrong stock, prices or availability in product pages and structured data lead to poor experiences and inaccurate listings in search results and AI answers. CEO Herre Roelevink stresses that accurate product data, published consistently, is part of how a brand earns trust online.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Operations director with duplicate orders) Why does our integration import some orders twice?", "acceptedAnswer": {"@type": "Answer", "text": "Non-idempotent retries; use unique message IDs and existence checks."}},
    {"@type": "Question", "name": "(Scenario: IT manager choosing an approach) Should we use a standard connector or build a custom integration?", "acceptedAnswer": {"@type": "Answer", "text": "Connectors for standard processes, middleware for many systems, custom for complex logic or volume."}},
    {"@type": "Question", "name": "(Scenario: E-commerce manager fighting overselling) How fresh must stock data be?", "acceptedAnswer": {"@type": "Answer", "text": "Near real time with reservations for fast movers; periodic for slow movers."}},
    {"@type": "Question", "name": "(Scenario: CFO asking about risk during ERP downtime) What happens to webshop orders when the ERP is unavailable?", "acceptedAnswer": {"@type": "Answer", "text": "They wait in a queue and process automatically later without duplicates."}},
    {"@type": "Question", "name": "(Scenario: Marketing lead watching search performance) Can integration problems affect SEO or AI search visibility?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, through inaccurate product data in pages and listings."}}
  ]
}
</script>
