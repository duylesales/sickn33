---
title: "Warehouse Management System Integration: Connecting WMS, Carriers and Webshop Orders"
keywords: "warehouse management system integration, wms integration, 3pl integration, carrier api integration, order fulfilment software"
buyer_stage: "Consideration"
target_persona: "Head of Logistics / IT Manager"
---

# Warehouse Management System Integration: Connecting WMS, Carriers and Webshop Orders

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Warehouse Management System Integration: Connecting WMS, Carriers and Webshop Orders",
  "description": "A practical guide to warehouse management system integration: the order-to-delivery flow, integration with webshops, ERP, 3PL partners and carriers, message types, stock synchronisation, cut-off times, returns, EDI versus APIs, event-driven design, error handling, peak season readiness, testing and project planning.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-03",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/warehouse-management-system-integration"},
  "about": [{"@type": "Thing", "name": "Warehouse management system"}, {"@type": "Thing", "name": "Order fulfilment"}],
  "citation": [
    {"@type": "CreativeWork", "name": "GS1 EDI standards", "url": "https://www.gs1.org/standards/edi"},
    {"@type": "CreativeWork", "name": "GS1 EANCOM", "url": "https://www.gs1.org/standards/eancom"},
    {"@type": "CreativeWork", "name": "Enterprise Integration Patterns: Messaging", "url": "https://www.enterpriseintegrationpatterns.com/patterns/messaging/"},
    {"@type": "CreativeWork", "name": "microservices.io: Transactional outbox", "url": "https://microservices.io/patterns/data/transactional-outbox.html"},
    {"@type": "CreativeWork", "name": "Google SRE Book: Handling Overload", "url": "https://sre.google/sre-book/handling-overload/"}
  ]
}
</script>

It is 21:47 on the Sunday after a big promotion. The webshop shows a product as available, the customer orders it, and the order confirmation promises delivery tomorrow. At 06:00 the warehouse wave planning starts and discovers that the last units were reserved on Friday for a B2B order that the webshop never heard about. The customer receives an apology email instead of a parcel. Multiply this by a few hundred orders and a promotion turns into a customer service crisis.

Behind most fulfilment problems sits an integration problem. The warehouse management system, the webshop, the ERP and the carriers each do their job, but the messages between them arrive late, incomplete or not at all. Warehouse management system integration is the discipline of connecting these systems so that stock, orders, shipments and returns flow reliably and fast. This guide explains how to design it, whether you run your own warehouse or work with a third-party logistics provider.

## Key Takeaways

- **Map the full order-to-delivery flow** before choosing technology: order release, picking, packing, shipping, tracking and returns.
- **Define one source of truth for stock**, and decide how often and how precisely available stock is published to sales channels.
- **Cut-off times and service levels** must be reflected in integration timing, not only in the warehouse schedule.
- **Use events and queues** rather than nightly batch files for order and shipment flows.
- **EDI is still common with 3PLs and retailers**; APIs dominate with carriers and modern WMS platforms. Many projects need both.
- **Design for peaks**: integrations that work on a quiet Tuesday can collapse during Black Friday.

## The Order-to-Delivery Flow

Every warehouse integration supports the same basic chain, with variations per business:

1. **Order capture** in the webshop, marketplace, B2B portal or ERP.
2. **Order validation and release**: payment confirmed, fraud checks passed, address validated, stock allocated.
3. **Transfer to the WMS** as a fulfilment request or shipment order.
4. **Picking and packing** in the warehouse, including substitutions or short picks.
5. **Carrier label creation** and handover to the carrier.
6. **Shipment confirmation** back to order systems, with tracking numbers and actual quantities.
7. **Track and trace** events from the carrier to the customer.
8. **Invoicing** based on shipped quantities.
9. **Returns** announced, received, inspected and credited.

Each step generates data that other systems need. The integration design must specify which system sends what, when and in what format.

## The Systems Involved

| System | Role in fulfilment | Typical integration |
| --- | --- | --- |
| Webshop or marketplace | Captures consumer orders, shows availability and delivery promises | API or connector to OMS, ERP or WMS |
| ERP | Master data, financial records, purchasing, B2B orders | API, file or EDI to WMS |
| OMS (order management) | Routes orders to locations, manages split shipments | API to WMS and channels |
| WMS | Stock per location, picking, packing, shipping | API, EDI or files |
| 3PL portal | External warehouse operations | EDI, API or files depending on provider |
| Carrier platforms | Labels, pickup, tracking | Carrier APIs or multi-carrier platforms |
| Customer service tools | Order status, returns, complaints | API from OMS or ERP |

Smaller companies often skip a dedicated OMS and let the ERP or webshop route orders. As the number of channels and warehouses grows, a separate order routing layer becomes valuable.

## Master Data: The Foundation

Before any order flows, the WMS needs master data: articles, units of measure, barcodes, dimensions, weights, storage requirements, batch or serial number handling, and customers or delivery addresses for B2B. Errors here cause problems downstream. A product with the wrong weight leads to wrong shipping costs. A missing barcode stops scanning at goods receipt.

Agree which system owns each master data element, usually the ERP or PIM, and build a reliable flow to the WMS. Validate master data before it is sent: an article without dimensions should not be released for sale if the carrier integration needs them for label creation.

## Stock Synchronisation: The Hardest Problem

Publishing accurate available stock to sales channels is one of the hardest problems in commerce integration. The physical stock lives in the WMS. Reservations for open orders live in the order systems. Inbound purchase orders, blocked stock and quality holds complicate the picture further.

Key design decisions:

- **What is "available to promise"?** Typically physical stock minus allocated and blocked stock, sometimes plus confirmed inbound deliveries within a period.
- **Where is it calculated?** In the WMS, the ERP, the OMS or a dedicated availability service. Choose one and let all channels read from it.
- **How often is it published?** Event-driven updates on every change give the best accuracy. Periodic full updates catch drift.
- **Safety buffers**: publishing slightly less than the true available quantity for fast movers reduces overselling during peaks.
- **Channel allocation**: reserving stock for key B2B customers or marketplaces.

The example in the introduction, a B2B reservation not visible to the webshop, is a classic symptom of availability calculated in more than one place.

## Order Release and Cut-Off Times

Delivery promises depend on cut-off times: orders placed before a certain hour ship the same day. The integration must support this:

- **Orders must reach the WMS before cut-off**, including the processing time of payment checks and order validation.
- **Batch transfers every hour** may be too slow when the cut-off is 22:00 and picking starts immediately.
- **Priority flags** for express orders must be transferred and respected in wave planning.
- **The webshop must know the cut-off** to show accurate delivery promises, ideally from the same configuration the WMS uses.

When a 3PL handles fulfilment, cut-off times are part of the service agreement. The integration should make it easy to monitor whether orders arrive on time and whether the 3PL meets its commitments.

## Shipment Confirmation and Short Picks

After packing, the WMS confirms what was actually shipped. This is not always what was ordered: a short pick, a damaged item or a substitution changes quantities. The shipment confirmation must carry:

- **Shipped quantities per order line**, including partial shipments.
- **Tracking numbers and carrier** per parcel.
- **Batch or serial numbers** where relevant.
- **Reasons for differences** to support customer communication.

Downstream systems must handle partial shipments correctly: invoice only what was shipped, refund or backorder the rest and inform the customer. Many customer complaints stem from invoices or confirmation emails that assume full delivery.

## Carrier Integration

Carrier integration covers label creation, pickup requests, track and trace, and sometimes rate calculation. Options include:

- **Direct carrier APIs**, giving full control and the latest features per carrier.
- **Multi-carrier shipping platforms**, which provide one API for many carriers, plus label printing, rules and tracking pages.
- **WMS built-in carrier modules**, often the simplest choice when the WMS supports your carriers.

Design considerations include label formats and printers, carrier selection rules based on weight, size, destination and service level, handling of carrier outages with fallback carriers, and customs data for shipments outside the EU. Track and trace events should be normalised into a common set of statuses, so customer service and customers see a consistent picture regardless of carrier.

## Returns

Returns are a growing share of e-commerce logistics. A complete returns integration covers:

1. **Return announcement** by the customer through a portal, creating a return authorisation and a label.
2. **Expected return** sent to the WMS, so the warehouse can match incoming parcels.
3. **Receipt and inspection** in the warehouse, with condition codes.
4. **Stock update**: resaleable, refurbish, scrap or return to supplier.
5. **Refund or exchange** triggered in the order system and payment provider.
6. **Reporting** on return reasons per product, feeding product and purchasing decisions.

Customers increasingly expect fast refunds. Integrating the warehouse receipt with automatic refund rules, for example for low-value items in good condition, improves customer satisfaction and reduces manual work.

## Multi-Warehouse Routing and Ship-From-Store

As companies grow, they often add a second warehouse, a 3PL for a specific region or category, or ship-from-store for retail locations. Order routing then becomes a decision in its own right. Which location fulfils which order depends on stock, distance to the customer, shipping cost, capacity, cut-off times and sometimes margin. Routing rules can be simple, such as "Belgian orders from the Antwerp warehouse unless out of stock", or sophisticated, optimising cost and delivery speed across locations.

Wherever the rules live, the integration must support split shipments: one customer order fulfilled from two locations, with separate shipment confirmations, tracking numbers and possibly separate invoices. Customer communication should explain that the order arrives in several parcels. Stock availability shown in channels must take routing into account, for example showing a product as available for next-day delivery only if the location that can deliver next day has stock.

Ship-from-store adds its own challenges: store stock is less accurate than warehouse stock, store staff need simple picking tools and store opening hours limit cut-off times. Start with a limited set of stores and products, measure pick accuracy and expand gradually.

## Batches, Lots and Serial Numbers

Food, cosmetics, pharmaceuticals, electronics and spare parts often require batch, lot or serial number tracking. The WMS records which batch or serial number was shipped to which customer, and integrations must carry this information to the ERP and, where relevant, to customers. This matters for recalls, warranty claims and regulatory obligations. Design messages so that one order line can contain several batches, include expiry dates where shelf life matters, and make sure first-expired-first-out rules in the warehouse are not undermined by integrations that allocate specific batches without considering expiry. Returns must also capture batch or serial numbers to support quality analysis.

## B2B Requirements and Value-Added Services

B2B fulfilment brings requirements that consumer flows rarely have: delivery on specific dates or time windows, pallet shipments, customer-specific labels and packing lists, advance shipping notices sent to the customer's receiving system and compliance with large retailers' logistics manuals. Value-added services such as kitting, assembly, gift wrapping or personalisation add steps to the warehouse process that must be triggered and confirmed through the integration. Capture these requirements early, because they affect message formats, master data and testing effort more than the volume of orders does.

## EDI or APIs?

Warehouse and logistics integration still relies heavily on electronic data interchange, especially with large 3PLs, retailers and suppliers. Standards such as GS1 EANCOM, based on EDIFACT, define messages for orders, despatch advices and receiving advices. Modern WMS platforms and carriers typically offer REST APIs and webhooks.

| Aspect | EDI | APIs |
| --- | --- | --- |
| Typical partners | 3PLs, large retailers, suppliers | Carriers, SaaS WMS, webshops |
| Timing | Often batch, increasingly near-instant | Near-instant, request-response or events |
| Standardisation | Strong, industry-wide message standards | Vendor-specific, varying quality |
| Onboarding | Partner testing, mapping per partner | Developer-friendly, faster for one partner |
| Monitoring | Message acknowledgements, VAN or AS2 | HTTP status, webhooks, logs |

Many projects need both: EDI for established partners, APIs for carriers and modern platforms. An integration layer that translates between internal canonical messages and external formats keeps this manageable.

## Event-Driven Design

Nightly CSV exports belong to the past for most fulfilment flows. Event-driven integration, where systems publish messages when something happens, gives faster and more reliable flows:

- **Order released** events trigger shipment orders in the WMS.
- **Shipment confirmed** events update order status, trigger invoices and customer emails.
- **Stock changed** events update availability in channels.
- **Return received** events trigger refunds.

Messaging patterns described in Enterprise Integration Patterns, such as guaranteed delivery, dead-letter channels and idempotent receivers, apply directly. The transactional outbox pattern ensures that an order saved in the database and the event announcing it are never out of sync, which avoids the classic problem of orders that exist in the webshop but never reach the warehouse.

## Error Handling and Visibility

Logistics teams need to see integration problems in their own terms, not as technical logs:

- **An order monitor** showing each order's status across systems: received, released, sent to WMS, picked, shipped, delivered.
- **Alerts on stuck orders**, for example orders released more than one hour ago but not acknowledged by the WMS.
- **Rejected messages** with clear reasons, such as unknown article, invalid address or missing customs data, and a way to correct and resend.
- **Daily reconciliation** of orders, shipments and stock between systems.

The goal is that customer service can answer "where is my order?" without asking IT.

## Peak Season Readiness

Peak periods such as Black Friday, Sinterklaas and Christmas multiply order volumes. Integrations must scale with them:

- **Load test** order and shipment flows at expected peak volume plus margin.
- **Check partner limits**, such as carrier API rate limits and 3PL message processing capacity.
- **Use queues** to absorb bursts, with monitoring of queue depth and processing time.
- **Plan graceful degradation**: if availability updates lag, increase safety buffers temporarily rather than oversell. The Google SRE book's chapter on handling overload describes principles that apply here, such as shedding non-critical work first.
- **Freeze changes** in the weeks before peak, and have a support roster ready.

## Testing a Warehouse Integration

Testing must cover not only the happy path but the many exceptions of real logistics:

- **Standard orders** for each channel and service level.
- **Split shipments** from multiple warehouses or partial stock.
- **Short picks and substitutions.**
- **Cancelled orders** before and after release to the warehouse.
- **Address errors** and carrier rejections.
- **Returns** with different conditions.
- **Peak volume** and recovery after an outage of one system.

End-to-end tests with the warehouse team, using real scanners and printers in a test environment, often reveal issues that pure software tests miss, such as label formats that do not fit the printer.

## Planning the Project

A typical warehouse integration project follows these steps:

1. **Process mapping** with logistics, customer service and finance.
2. **Message and data design**: canonical messages, mappings to each system, ownership of master data and stock.
3. **Partner onboarding**: test environments and specifications from WMS vendor, 3PL and carriers.
4. **Build and unit test** of each flow.
5. **End-to-end testing** including exceptions and volume.
6. **Cut-over planning**: stock counts, open orders, switch timing outside peak periods.
7. **Hypercare** with daily reconciliation.

Switching warehouses or WMS platforms should never be planned close to peak season. Allow at least a few months of stable operation before the busiest period.

## Common Mistakes

- Calculating available stock in several systems.
- Batch transfers that miss cut-off times.
- Invoicing ordered instead of shipped quantities.
- No visibility of stuck or rejected orders for business users.
- Ignoring returns until volumes grow.
- Going live with a new warehouse or 3PL just before peak season.
- Treating master data quality as someone else's problem, so missing weights and barcodes surface only at the packing station.
- Hard-coding carrier choices, which makes it painful to add a carrier or move volume when service levels drop.

Nearly all of these mistakes come from designing integrations around systems instead of around the physical flow of goods. Start from what happens on the warehouse floor and at the customer's door, and the integration design follows.

## How Manifera Builds Logistics Integrations

Manifera designs and builds integrations between webshops, ERP systems, warehouse management systems, 3PL partners and carriers, using event-driven architectures, EDI translation where needed and monitoring tools that logistics teams can use themselves. We start with the order-to-delivery flow and the question of stock ownership, because that is where most fulfilment problems begin. Our Amsterdam office at Herengracht 420 works with your logistics and IT teams, while our engineering hub in Ho Chi Minh City builds and supports the integrations. Since 2014 we have delivered more than 160 projects for over 120 clients. Talk to one of our senior architects about your fulfilment landscape, or read about our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Head of logistics facing overselling) How do we stop selling products we do not have?

Calculate available-to-promise stock in one place, publish changes event-driven to all channels, add safety buffers for fast movers and reconcile stock between systems daily.

### (Scenario: E-commerce manager switching to a 3PL) What should we ask a 3PL about integration?

Ask which message formats and protocols they support, how fast orders and shipment confirmations are processed, how errors are reported, which test environment is available and how they handle peak volumes and cut-off times.

### (Scenario: IT manager choosing technology) Should we use EDI or APIs for warehouse integration?

Use what each partner supports best. EDI remains common with 3PLs and retailers, APIs with carriers and modern WMS platforms. An integration layer with canonical internal messages lets you support both.

### (Scenario: Customer service lead) How can our team see where an order is?

Provide an order monitor that shows each order's status across webshop, ERP, WMS and carrier, with alerts for orders that are stuck and clear reasons for rejections.

### (Scenario: Marketing team promising fast delivery) Can we show accurate delivery dates on product pages?

Yes, if the webshop uses the same cut-off times, stock availability and carrier lead times as the warehouse. CEO Herre Roelevink notes that accurate delivery information builds trust and is increasingly surfaced by search engines and AI shopping assistants.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Head of logistics facing overselling) How do we stop selling products we do not have?", "acceptedAnswer": {"@type": "Answer", "text": "Calculate available stock in one place, publish changes event-driven, use safety buffers and reconcile daily."}},
    {"@type": "Question", "name": "(Scenario: E-commerce manager switching to a 3PL) What should we ask a 3PL about integration?", "acceptedAnswer": {"@type": "Answer", "text": "Ask about formats, processing speed, error reporting, test environments, peak handling and cut-off times."}},
    {"@type": "Question", "name": "(Scenario: IT manager choosing technology) Should we use EDI or APIs for warehouse integration?", "acceptedAnswer": {"@type": "Answer", "text": "Use what each partner supports best, with an integration layer translating to canonical messages."}},
    {"@type": "Question", "name": "(Scenario: Customer service lead) How can our team see where an order is?", "acceptedAnswer": {"@type": "Answer", "text": "Provide a cross-system order monitor with alerts and clear rejection reasons."}},
    {"@type": "Question", "name": "(Scenario: Marketing team promising fast delivery) Can we show accurate delivery dates on product pages?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, if the webshop uses the same cut-off times, stock and carrier lead times as the warehouse."}}
  ]
}
</script>
