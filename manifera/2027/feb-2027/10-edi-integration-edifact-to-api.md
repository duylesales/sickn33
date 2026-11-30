---
title: "EDI Integration in 2027: Moving From EDIFACT Batch Files to API-Based B2B Messaging"
keywords: "edi integration, edifact to api, edi software development, eancom edi integration, b2b integration platform"
buyer_stage: "Consideration"
target_persona: "Supply Chain IT Manager / CTO"
---

# EDI Integration in 2027: Moving From EDIFACT Batch Files to API-Based B2B Messaging

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "EDI Integration in 2027: Moving From EDIFACT Batch Files to API-Based B2B Messaging",
  "description": "A guide to EDI integration and the move towards API-based B2B messaging: why EDI persists, EDIFACT, EANCOM and X12 standards, common message types, transport protocols such as AS2 and SFTP, VANs, the coexistence of EDI and APIs, canonical data models, partner onboarding, mapping, monitoring, e-invoicing and Peppol, migration strategy and build versus buy.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-05",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/edi-integration-edifact-to-api"},
  "about": [{"@type": "Thing", "name": "Electronic data interchange"}, {"@type": "Thing", "name": "UN/EDIFACT"}],
  "citation": [
    {"@type": "CreativeWork", "name": "GS1 EDI standards", "url": "https://www.gs1.org/standards/edi"},
    {"@type": "CreativeWork", "name": "GS1 EANCOM", "url": "https://www.gs1.org/standards/eancom"},
    {"@type": "CreativeWork", "name": "X12", "url": "https://www.x12.org/"},
    {"@type": "CreativeWork", "name": "Peppol", "url": "https://www.peppol.org/"},
    {"@type": "CreativeWork", "name": "Enterprise Integration Patterns", "url": "https://www.enterpriseintegrationpatterns.com/"},
    {"@type": "CreativeWork", "name": "AsyncAPI", "url": "https://www.asyncapi.com/"}
  ]
}
</script>

Every few years someone declares that EDI is dead. And every year, retailers, wholesalers, manufacturers, logistics providers and healthcare suppliers exchange billions of orders, delivery notes and invoices through it. Electronic data interchange is not glamorous, and its message formats look like they were designed for punched cards, but it works, it is standardised and it is deeply embedded in supply chains. A supplier that wants to sell to a large retailer will often find that EDI capability is simply a condition of doing business.

At the same time, newer partners expect APIs: a carrier offers a REST interface, a marketplace sends webhooks, a SaaS platform publishes JSON events. Most companies therefore live in a hybrid world. The real question is not EDI or API, but how to build an integration architecture where both coexist cleanly, partners can be onboarded quickly and the business sees what happens to every message. This guide explains how.

## Key Takeaways

- **EDI remains essential** in retail, wholesale, automotive, logistics and healthcare supply chains, and will coexist with APIs for years.
- **Standards matter**: EDIFACT and its GS1 subset EANCOM dominate in Europe; X12 is common in North America.
- **Separate transport, format and business logic.** A canonical internal model lets you support EDI, APIs and files without duplicating logic.
- **Partner onboarding is the real bottleneck**, not technology. Invest in reusable mappings, test procedures and documentation.
- **Visibility for business users** is essential: they need to see which order arrived, which invoice was rejected and why.
- **E-invoicing obligations** are pushing many companies to modernise their B2B messaging anyway.

## Why EDI Persists

EDI has survived decades of technology change for good reasons:

- **Standardised messages** mean a retailer can receive orders from thousands of suppliers in the same structure.
- **Proven reliability**: acknowledgements, sequence control and established transport protocols.
- **Contractual and legal acceptance**: EDI invoices and despatch advices are part of trading agreements.
- **Network effects**: once a sector has adopted EDI, every new participant must support it.
- **Investment**: large companies have mature EDI platforms and processes they will not replace quickly.

APIs bring advantages too: near-instant interaction, easier development, richer queries and better tooling. But they are usually partner-specific, with each company defining its own API. For many-to-many supply chain communication, shared EDI standards still have a strong position.

## The Main Standards

| Standard | Region and sectors | Notes |
| --- | --- | --- |
| UN/EDIFACT | International, strong in Europe | United Nations standard with many message types |
| EANCOM | Retail and consumer goods, Europe and beyond | GS1 subset of EDIFACT with implementation guidelines |
| ANSI X12 | North America | Widely used in US retail, logistics and healthcare |
| Sector variants | Automotive, healthcare, construction | Industry-specific guidelines on top of base standards |
| XML and JSON formats | Various | Increasingly used for newer exchanges and e-invoicing |

GS1 publishes EANCOM guidelines and other EDI standards used across consumer goods and retail. Large trading partners often add their own implementation guides specifying which segments and codes they expect, so "supporting EDIFACT" in practice means supporting each partner's interpretation.

## Common Message Types

A typical order-to-cash flow between supplier and customer uses a handful of messages:

| Message | EDIFACT name | Purpose |
| --- | --- | --- |
| Purchase order | ORDERS | Customer orders goods |
| Order response | ORDRSP | Supplier confirms, changes or rejects the order |
| Despatch advice | DESADV | Supplier announces shipment, often with pallet and package details |
| Receiving advice | RECADV | Customer confirms what was received |
| Invoice | INVOIC | Supplier invoices the customer |
| Price catalogue | PRICAT | Product and price information |
| Inventory report | INVRPT | Stock levels, for example for vendor-managed inventory |
| Sales report | SLSRPT | Sell-out data from retailer to supplier |

Each message has a defined structure of segments and data elements. The despatch advice is often the most demanding, because it must describe the physical structure of the shipment, with serial shipping container codes on pallets and parcels, linking to labels scanned at goods receipt.

## Transport: AS2, SFTP and VANs

EDI messages travel through several transport mechanisms:

- **AS2**: a protocol for secure, signed and encrypted message exchange over HTTP, with message disposition notifications confirming receipt. Common for direct connections with large retailers.
- **SFTP**: file transfer over SSH, simple and widely supported, but receipts and monitoring must be handled separately.
- **Value-added networks (VANs)**: EDI service providers that act as mailboxes and intermediaries, connecting companies to many partners through one connection, often with translation services.
- **API-based EDI services**: modern providers that accept and deliver EDI documents through REST APIs and webhooks, translating to and from JSON.

Many companies use a mix: AS2 with their largest customers, a VAN or EDI service provider for the long tail of smaller partners, and APIs for carriers and platforms.

## The Coexistence Architecture

The most important design principle for B2B integration is separation of concerns:

1. **Transport layer**: receives and sends messages through AS2, SFTP, VAN, API or email.
2. **Format layer**: parses EDIFACT, X12, XML, JSON or CSV into a structured representation and generates outbound formats.
3. **Mapping layer**: translates between partner-specific formats and your canonical internal model.
4. **Business layer**: validates and processes canonical messages in your ERP, WMS or order management system.
5. **Monitoring layer**: tracks every message across all layers, with status, errors and business references.

With this architecture, a purchase order arriving as an EANCOM ORDERS message from a retailer, a JSON payload from a marketplace API or a CSV from a small customer all become the same canonical order before reaching your ERP. The business logic is written once.

## Designing a Canonical Data Model

The canonical model represents your business documents independently of partner formats:

- **Order**: header with buyer, delivery address, requested dates, references; lines with item identifiers, quantities, units, prices.
- **Order response**: accepted, changed and rejected lines with reasons.
- **Shipment**: shipment structure, packages, contents, tracking and references to orders.
- **Invoice**: header, lines, taxes, payment terms and references to orders and shipments.

Good canonical models are rich enough to carry the information required by the most demanding partners, use clear identifiers such as GS1 global trade item numbers and global location numbers where your sector uses them, and are versioned so that changes are controlled. Messaging patterns from Enterprise Integration Patterns, such as canonical data model, message translator and content enricher, describe these ideas in depth.

## Partner Onboarding: The Real Bottleneck

Technically connecting a new EDI partner is often quick. Getting messages right is not. Each partner has its own implementation guide, codes, mandatory fields and test procedures. A structured onboarding process:

1. **Collect the partner's specifications**: message types, versions, implementation guide, transport details and test requirements.
2. **Compare with your canonical model** and identify gaps, such as fields you do not yet capture.
3. **Configure or build mappings**, reusing existing mappings for the same standard where possible.
4. **Exchange test messages** in the partner's test environment, covering normal and exceptional cases.
5. **Certify** with the partner if required.
6. **Go live** with monitoring and close follow-up of the first transactions.
7. **Document** the partner configuration for support.

Reusable mapping templates per standard and message type, with partner-specific overrides, can cut onboarding time significantly.

## Mapping and Validation

Mapping is where most EDI errors originate. Practical guidelines:

- **Validate inbound messages** against standard and partner rules before processing, rejecting clearly invalid messages early with meaningful error reports.
- **Translate codes** such as units of measure, qualifiers and party identifiers through maintained lookup tables rather than hard-coded values.
- **Handle optional data carefully**: a partner may send fields only sometimes, and defaults must be correct.
- **Keep mappings in version control**, with automated tests using real sample messages.
- **Log original and translated messages**, so support can trace issues to their source.

## Monitoring and Business Visibility

EDI problems are business problems: a missed order, a rejected invoice, an unannounced delivery. Monitoring must serve business users as well as IT:

- **Message tracking** by business reference: order number, delivery number, invoice number.
- **Status across the chain**: received, translated, processed in ERP, acknowledged, response sent.
- **Alerts** for missing expected messages, such as a despatch advice that should follow every shipment.
- **Error queues** with readable explanations and options to correct and reprocess.
- **Partner dashboards** showing volumes, error rates and response times per partner.

Retailers often measure suppliers on EDI compliance, for example the timeliness and accuracy of despatch advices. Visibility helps you meet these requirements and avoid penalties.

## Anatomy of an EDIFACT Order

For readers who have never opened an EDI file, a short tour helps explain why mapping takes care. An EDIFACT message is a sequence of segments, each starting with a three-letter tag and separated by apostrophes. An interchange header identifies sender and receiver, usually by global location numbers. The message header names the message type and version, for example an ORDERS message following a specific EANCOM release. A beginning-of-message segment carries the order number, followed by date segments for the order date and requested delivery date. Name-and-address segments identify the buyer, the supplier, the delivery point and the invoicee, again typically by location number rather than by written address. Then come the line items: each line identifies the product by its trade item number, followed by quantity and sometimes price segments. Control segments at the end state how many segments the message contains, so the receiver can detect truncation.

Every element in this structure can be mandatory, conditional or unused depending on the partner's guide. One retailer sends the delivery date at header level, another per line. One expects prices, another forbids them. One uses its own article numbers in addition to trade item numbers. A robust mapping handles these variations explicitly and is tested with each partner's real messages.

## Advanced Scenarios: VMI, Drop Shipping and Sell-Out Data

Beyond basic order-to-invoice flows, EDI supports collaboration models that create real value. In vendor-managed inventory, the retailer shares stock and sales data, and the supplier decides when to replenish, sending orders or despatch advices on the retailer's behalf. In drop shipping, a retailer forwards consumer orders to the supplier, who ships directly to the consumer and reports tracking information back. Sell-out reports give suppliers insight into what actually sells in stores, supporting forecasting and promotions. These scenarios demand higher data quality and faster processing than simple order flows, so they are a good test of whether your integration architecture is mature.

## What EDI Really Costs

The cost of EDI is often spread across budgets and therefore underestimated. Typical cost elements include provider or VAN fees, usually per message, per partner or per volume band, licences for integration software, internal or external mapping effort per partner, certificate and connection management, support time spent on errors and partner questions, and penalties from retailers for late or incorrect messages. Making these costs visible helps build the case for a cleaner architecture, because reusable mappings, better monitoring and fewer errors reduce several of them at once.

## Where APIs Add Value

APIs complement EDI in several scenarios:

- **Near-instant queries**, such as checking stock or prices before ordering.
- **Status updates**, such as tracking events from carriers.
- **Marketplace and platform integrations**, which are typically API-only.
- **Partner portals**, where smaller partners interact through a web interface backed by APIs instead of implementing EDI.
- **Event notifications**, using webhooks or event streams, documented with specifications such as AsyncAPI.

Some sectors are moving towards API-based standards for specific exchanges, but full replacement of EDI remains a long-term process. Designing for both keeps options open.

## E-Invoicing and Peppol

E-invoicing obligations are a strong driver for modernising B2B messaging. Peppol, an international network and set of specifications for electronic procurement documents, is widely used for invoices to governments and increasingly between businesses. Belgium introduced mandatory structured B2B e-invoicing from 2026, and the EU's VAT in the Digital Age package sets a path towards e-invoicing for intra-EU transactions. Companies that already have a canonical invoice model and a flexible transport layer can add Peppol as another channel relatively easily.

## Security and Compliance

B2B messages contain commercially sensitive data and sometimes personal data. Essential measures:

- **Encryption in transit** through AS2, SFTP or TLS-secured APIs.
- **Signing and non-repudiation** where required by partners.
- **Certificate management**, with renewal procedures before expiry, since expired AS2 certificates are a classic cause of sudden outages.
- **Access control** for the EDI platform and monitoring tools.
- **Retention policies** for messages in line with legal and contractual requirements, such as tax rules for invoices.

## Build, Buy or Outsource?

Options for EDI capability:

| Option | Fits when | Considerations |
| --- | --- | --- |
| EDI service provider or VAN | Many partners, limited internal capacity | Per-message or per-partner fees, less control over mappings |
| Commercial integration platform | Many partners and formats, central team | Licence costs, specialist skills |
| ERP-integrated EDI module | Simple needs, ERP vendor supports partners | Limited flexibility |
| Custom integration layer with libraries | Specific requirements, mix of EDI and APIs | Development and maintenance effort, full control |

A combination is common: an EDI provider handles transport and translation for many partners, delivering canonical JSON to a custom integration layer that connects to internal systems and API partners.

## Migration Strategy

Modernising an existing EDI landscape should be gradual:

1. **Inventory** all partners, message types, versions, transports and volumes.
2. **Define the canonical model** and target architecture.
3. **Introduce the new monitoring layer** early, even on existing flows, to improve visibility.
4. **Migrate partners in waves**, starting with a low-risk partner, then the highest-volume ones.
5. **Run parallel processing** where possible, comparing outputs of old and new mappings.
6. **Retire legacy translators** once all partners have moved.

Avoid migrating during peak seasons or close to major trading events.

## Testing and Quality Assurance

EDI testing needs real data. Build a library of sample messages from each partner, covering normal orders, changes, cancellations, partial deliveries, credit invoices and unusual cases. Run automated regression tests on every mapping change. Before go-live with a new partner, agree on test scenarios and sign-off criteria. After go-live, compare the first weeks of messages closely with expected results.

## Planning Capacity and Skills

EDI expertise is scarce. Mapping specialists who understand both the standards and business processes are hard to find. Reduce dependency on individuals through documentation, version-controlled mappings, automated tests and a canonical model that lets general developers work on business logic without deep EDI knowledge.

## Common Mistakes

- Embedding partner-specific logic in ERP code.
- No canonical model, so each partner integration duplicates business rules.
- Monitoring only technical transmission, not business processing.
- Letting AS2 certificates expire.
- Underestimating partner testing time.
- Treating EDI and APIs as separate worlds with separate teams and tools.
- Relying on a single EDI specialist whose knowledge is not documented anywhere.
- Accepting partner requirements without checking whether your ERP actually holds the data they ask for, such as batch numbers or package structures.

Most of these issues disappear once B2B messaging is treated as a product with an owner, a roadmap and quality metrics, rather than as background plumbing that only gets attention when a retailer complains.

## How Manifera Builds B2B Integration Layers

Manifera designs and builds B2B integration layers that connect EDI providers, AS2 and SFTP channels, partner APIs and internal systems such as ERP and warehouse management, around a canonical data model with monitoring screens for business users. We help companies onboard partners faster and prepare for e-invoicing requirements without rebuilding their ERP. Our Amsterdam office at Herengracht 420 works with your supply chain and IT teams, and our engineering hub in Ho Chi Minh City builds and supports the integrations. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/) or get a custom team proposal within 48 hours.

## Frequently Asked Questions (FAQ)

### (Scenario: Supplier onboarding a new retailer) How long does it take to connect a new EDI partner?

Technical connection can take days, but full onboarding with mapping, testing and certification typically takes several weeks, depending on the partner's requirements and test availability. Reusable mappings shorten this considerably.

### (Scenario: CTO modernising integration) Should we replace EDI with APIs?

Not entirely. Keep EDI where partners and sectors rely on it, add APIs where they add value, and connect both to a canonical internal model so business logic is written once.

### (Scenario: IT manager choosing a provider) Do we need a VAN?

A VAN or EDI service provider is useful when you have many partners or limited internal EDI skills. Direct AS2 connections can be cost-effective for a few high-volume partners.

### (Scenario: Customer service lead) How can we see whether an order was received through EDI?

Provide message tracking by business reference, showing status from receipt to processing in the ERP and the response sent, with alerts for missing or rejected messages.

### (Scenario: Marketing manager) Does EDI have anything to do with our online visibility?

Indirectly. Accurate product and price data exchanged with retailers and marketplaces ends up on their sites. CEO Herre Roelevink notes that consistent product data across partners helps search engines and AI shopping assistants present your products correctly.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Supplier onboarding a new retailer) How long does it take to connect a new EDI partner?", "acceptedAnswer": {"@type": "Answer", "text": "Typically several weeks including mapping, testing and certification; reusable mappings shorten this."}},
    {"@type": "Question", "name": "(Scenario: CTO modernising integration) Should we replace EDI with APIs?", "acceptedAnswer": {"@type": "Answer", "text": "Not entirely; keep EDI where needed, add APIs and connect both to a canonical model."}},
    {"@type": "Question", "name": "(Scenario: IT manager choosing a provider) Do we need a VAN?", "acceptedAnswer": {"@type": "Answer", "text": "Useful for many partners or limited skills; direct AS2 suits a few high-volume partners."}},
    {"@type": "Question", "name": "(Scenario: Customer service lead) How can we see whether an order was received through EDI?", "acceptedAnswer": {"@type": "Answer", "text": "Use message tracking by business reference with alerts for missing or rejected messages."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager) Does EDI have anything to do with our online visibility?", "acceptedAnswer": {"@type": "Answer", "text": "Indirectly, through accurate product and price data on partner sites."}}
  ]
}
</script>
