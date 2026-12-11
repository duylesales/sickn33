---
title: "What a Non-Technical Founder Should Know About Mobile App Development Before Building a Freight Booking App"
keywords: "freight booking app development, digital freight platform, shipment tracking app, eCMR electronic consignment note, mobile app development"
buyer_stage: "Awareness"
target_persona: "Non-Technical Founder"
---

# What a Non-Technical Founder Should Know About Mobile App Development Before Building a Freight Booking App

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "What a Non-Technical Founder Should Know About Mobile App Development Before Building a Freight Booking App",
  "description": "A founder's guide to building a freight booking app: choosing the market model, quoting and pricing, carrier onboarding and vetting, shipment data and documents, electronic consignment notes and eFTI, tracking and exceptions, driver apps, invoicing and what to build first.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "inLanguage": "en",
  "about": [{"@type": "Thing", "name": "Freight booking app"}, {"@type": "Thing", "name": "Mobile app development"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Regulation (EU) 2020/1056 on electronic freight transport information", "url": "https://eur-lex.europa.eu/eli/reg/2020/1056/oj"},
    {"@type": "CreativeWork", "name": "General Data Protection Regulation (EU) 2016/679", "url": "https://eur-lex.europa.eu/eli/reg/2016/679/oj"},
    {"@type": "CreativeWork", "name": "OWASP Mobile Application Security Verification Standard", "url": "https://mas.owasp.org/MASVS/"},
    {"@type": "CreativeWork", "name": "Google Play Console publishing overview", "url": "https://support.google.com/googleplay/android-developer/answer/9859751"},
    {"@type": "CreativeWork", "name": "Apple App Review", "url": "https://developer.apple.com/distribute/app-review/"}
  ]
}
</script>

Freight is one of the least digitised large industries in Europe. Loads are still booked by phone, quotes sent by email, documents signed on paper and arrival times guessed. That makes freight booking attractive for founders: the inefficiency is visible and the market is huge. It also makes it hard. Shippers, forwarders and carriers have long-standing relationships, thin margins and little patience for software that adds steps.

A freight booking app is not a consumer booking app with trucks. Every shipment has dimensions, weights, pallet types, loading windows, hazardous goods rules, customs status, documents and handovers between several parties. Prices depend on lanes, timing, return loads and fuel. Things go wrong daily: delays, damaged goods, refused deliveries, waiting time at docks. For a non-technical founder, the most important decisions are about which part of that chain you digitise, how you handle the data and documents, and how you deal with the exceptions that define the customer experience. This guide covers those decisions.

## Key Takeaways

- **Choose a clear position**: marketplace, digital forwarder, carrier software or shipper software. Each needs different features and carries different risks.
- **Quoting is a data problem.** Accurate prices need lane history, capacity and rules, not just a form.
- **Carrier vetting protects you and your customers** against fraud, uninsured loads and unlicensed operators.
- **Shipment data must be structured** from the first booking: goods, packaging, addresses, time windows and references.
- **Documents are going digital**, with the electronic consignment note and the EU's eFTI framework.
- **Exceptions are the product.** Delays, waiting time and damage handling decide whether customers stay.

## Pick Your Position in the Market

"Freight booking" covers several business models:

1. **Freight marketplace.** Shippers post loads and carriers bid or accept. You match supply and demand, but you do not carry legal responsibility for transport, depending on your contracts.
2. **Digital freight forwarder.** You quote, take responsibility for the shipment and subcontract carriers. Margins can be higher, but so is liability, cash flow pressure and operational load.
3. **Software for carriers.** Tools to manage orders, plan trucks, communicate with drivers and invoice. Your customer is the transport company.
4. **Software for shippers.** Tools for manufacturers or retailers to book with their own carriers, compare offers and track shipments. Your customer is the shipper's logistics team.

Founders sometimes mix these, for example building a marketplace and then taking responsibility for shipments to win customers. Each shift changes contracts, insurance, the payment flow and what the system must record. Decide your position before your developers design the data model, and revisit it explicitly if it changes.

## Make Quoting Fast and Defensible

Shippers want a price quickly. Carriers want a price that covers their costs. Your quoting engine sits between them, and its accuracy determines both conversion and margin.

Freight prices depend on:

- **Lane**: origin and destination regions, distance and route.
- **Load**: pallets, loading metres, weight, volume, stackability, temperature control, hazardous goods.
- **Timing**: pickup date, delivery window, lead time, weekends and holidays.
- **Equipment**: curtain-sider, box truck, refrigerated trailer, tail lift, van.
- **Market conditions**: available capacity, empty return legs, fuel prices, tolls.

A first version can use rules and rate cards: base price per lane and equipment, surcharges per pallet or kilometre, minimums and lead-time multipliers. Over time, your own booking history becomes the most valuable pricing data you have. Ask your development partner to store every quote, accepted or not, with its inputs and the final cost, so that you can analyse margin per lane later. Keep rate cards and surcharges in a back office your team can edit, because fuel and market prices change weekly.

Also decide how long a quote is valid and what happens when the shipment turns out different from the booking, for example more pallets or a longer waiting time. Those rules belong in your terms and in the system, so that extra charges are calculated, documented and communicated consistently.

## Vet Carriers Before They Touch a Load

Freight fraud is a real risk: fictitious carriers, identity theft of legitimate companies, double brokering and cargo theft. For a marketplace or digital forwarder, carrier vetting is a core function, not an administration task.

Onboarding should check:

- **Company identity**: registration, VAT number, address and authorised contacts.
- **Operating licence**: for international road haulage within the EU, a Community licence is generally required.
- **Insurance**: valid liability cover for the goods and amounts you handle.
- **Bank details**: verified, with controls when they change, since payment diversion is a common fraud.
- **Performance history** once they work with you: on-time rates, damage claims, cancellations.

Build in periodic re-checks and alerts for expiring documents. Make high-risk actions, such as changing bank details or adding a new contact, subject to extra verification. These controls are much cheaper to design in than to add after the first incident.

## Structure Shipment Data From the First Booking

Many freight businesses run on emails with attachments and free-text notes. That works for a few shipments a day and collapses at scale. Your booking flow should capture structured data:

- **Parties**: shipper, consignee, payer, carrier, with contacts.
- **Addresses** with loading and unloading instructions, opening hours and dock details.
- **Goods**: description, packaging type and quantity, weight, dimensions, stackability, value.
- **Special requirements**: temperature range, hazardous goods classification, tail lift, appointment required.
- **References**: order numbers, customs references, customer references needed on documents and invoices.

Structured data makes automatic quoting possible, reduces errors at pickup and allows integration with customers' systems later. Large shippers will want to send bookings from their enterprise resource planning or transport management systems through an API or electronic data interchange, so design the booking model so that the app, the web portal and future integrations all create the same kind of shipment record.

## Decide Early Whether You Accept Dangerous Goods

Dangerous goods by road are governed in Europe by the ADR agreement, which sets rules for classification, packaging, labelling, documents, vehicle equipment and driver training. Accepting such loads means your booking flow must capture the UN number, class and quantities, your carrier records must show which drivers and vehicles are qualified, and your documents must include the required information. Many platforms exclude dangerous goods at launch and add them later as a separate, controlled service. Whatever you choose, make the rule explicit in the booking flow so that such loads are not booked by accident.

## Prepare for Digital Documents

The consignment note, known in road transport as the CMR, has traditionally been a paper document signed at pickup and delivery. An Additional Protocol to the CMR Convention allows an electronic consignment note, the eCMR, in countries that have ratified it. The Netherlands was among the early adopters. Electronic notes reduce lost paperwork, speed up invoicing and give all parties the same record.

At EU level, Regulation (EU) 2020/1056 on electronic freight transport information, known as eFTI, sets a framework under which competent authorities must accept regulatory freight information made available electronically through certified platforms. For a founder, the direction is clear: freight documentation is moving to structured, electronic formats, and platforms that capture shipment data properly will be better placed to integrate with eCMR providers and eFTI platforms.

Practical design points:

- **Capture signatures, names and timestamps** at pickup and delivery in the driver app, with photos of the load and any damage.
- **Generate documents from structured data** rather than storing only scanned paper.
- **Keep an audit trail** of who changed what in a shipment record.
- **Integrate with eCMR providers** where your customers or carriers already use them.

## Treat Tracking and Exceptions as the Core Experience

Customers judge freight services by what happens when things go wrong. A delay that is communicated early is an inconvenience; a delay discovered when the warehouse calls is a lost customer.

Tracking options include:

- **Driver app location** during the trip, with the driver's consent and clear rules on when location is shared.
- **Telematics integration** with the carrier's fleet systems.
- **Status updates** at milestones: assigned, at pickup, loaded, in transit, at delivery, delivered.

Around that, design an exception process:

- **Estimated arrival times** that update automatically and alert the customer when a delivery window is at risk.
- **Waiting time registration** at docks, with timestamps, because waiting time is a common source of extra charges and disputes.
- **Damage and shortage reports** with photos, linked to the shipment and the consignment note.
- **Refused deliveries and returns**, with a clear next step and cost.

Location data about drivers is personal data under the GDPR. Share it only for the shipment and only while needed, set retention periods and explain to carriers and drivers what is collected.

## Build a Driver App That Works on the Road

If your platform includes a driver app, design it for the cab, not the office:

- **Large buttons and few steps**, usable with gloves and in a hurry.
- **Offline mode**, since coverage is poor at many depots and border areas; data syncs when the connection returns.
- **Multiple languages**, since European road transport employs drivers from many countries.
- **Camera and signature capture** for proof of delivery and damage.
- **Secure login on shared devices**, following a standard such as the OWASP Mobile Application Security Verification Standard.

Many carriers will not want yet another app for each customer. Integration with the systems they already use, or a lightweight web link per shipment, may get better adoption than a mandatory native app.

## Get Invoicing and Cash Flow Right

Freight runs on invoices and payment terms. If you act as forwarder, you pay carriers before your customers pay you, which creates working capital needs. Your system should:

- **Calculate invoice amounts from the shipment**, including agreed extras such as waiting time, with evidence attached.
- **Match carrier invoices to shipments** and flag differences.
- **Support credit limits per customer**, with alerts before new bookings exceed them.
- **Generate documents in the formats large customers require**, including references and electronic invoicing where needed.

Many digital freight businesses that fail do so not because of the app, but because of disputed invoices, slow payments and unmanaged credit risk.

## Plan for Change

App store review is rarely a bottleneck: Apple typically reviews at least half of submissions within 24 hours and 90 percent within 48 hours, and Google Play notes that some apps may face extended reviews of up to seven days in exceptional cases. More important is keeping rate cards, surcharges, document templates and carrier rules in configuration, so that commercial changes do not need releases.

## What to Build First

For a first release in a defined region and segment:

1. A booking flow with structured shipment data and rule-based quoting.
2. Carrier onboarding with verification and document expiry alerts.
3. A driver workflow with status updates, photos and signatures, offline-capable.
4. Tracking with automatic delay alerts to customers.
5. Exception handling for waiting time, damage and refused deliveries.
6. Invoicing from shipment data, with carrier invoice matching.
7. A back office for operations, pricing and carrier management.

Leave dynamic pricing, full marketplace bidding, multi-modal transport and customs integration for later stages.

## Common Mistakes

- Switching between marketplace and forwarder models without redesigning contracts and data.
- Free-text bookings that cannot be quoted or integrated.
- Weak carrier vetting and unprotected bank detail changes.
- Tracking without exception alerts.
- No evidence for waiting time and damage, leading to invoice disputes.
- Driver apps that need constant connectivity.

## How Manifera Helps Logistics Founders

Manifera builds freight and logistics platforms: booking and quoting engines, carrier onboarding and verification, driver apps with offline support, tracking and exception management, document workflows and invoicing integrations. Our project leads in Amsterdam, at Herengracht 420, close to one of Europe's main logistics hubs, work with you on scope and European requirements, while our engineering teams in Ho Chi Minh City build and test the platform. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [mobile app development services](https://www.manifera.com/services/mobile-app-development/) or [talk to our team](https://www.manifera.com/contact-us/).

## Frequently Asked Questions (FAQ)

### (Scenario: founder deciding on a business model) Should I build a marketplace or act as a digital forwarder?

A marketplace matches loads and carriers with less liability; a forwarder takes responsibility for the shipment, with higher margins, liability and cash flow needs. Choose before designing the data model and contracts.

### (Scenario: founder worried about freight fraud) How do I protect against fake carriers?

Verify company identity, operating licence, insurance and bank details at onboarding, re-check documents periodically and require extra verification for changes to bank details and contacts.

### (Scenario: founder digitising paperwork) Can consignment notes be fully electronic?

Yes, in countries that ratified the eCMR protocol, including the Netherlands. The EU eFTI Regulation also requires authorities to accept freight information made available through certified electronic platforms.

### (Scenario: shipper complaining about late deliveries) What should tracking include?

Milestone statuses, updated arrival estimates, automatic alerts when a delivery window is at risk and evidence such as timestamps and photos for waiting time and damage.

### (Scenario: carrier reluctant to install another app) Do drivers need a native app?

Not always. Integration with carriers' existing systems or a simple web link per shipment can achieve better adoption, with a native app for carriers who work with you often.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: founder deciding on a business model) Should I build a marketplace or act as a digital forwarder?", "acceptedAnswer": {"@type": "Answer", "text": "A marketplace carries less liability; a forwarder takes responsibility with higher margins and cash flow needs. Decide before designing data and contracts."}},
    {"@type": "Question", "name": "(Scenario: founder worried about freight fraud) How do I protect against fake carriers?", "acceptedAnswer": {"@type": "Answer", "text": "Verify identity, licence, insurance and bank details, re-check documents and protect bank detail changes."}},
    {"@type": "Question", "name": "(Scenario: founder digitising paperwork) Can consignment notes be fully electronic?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, under the eCMR protocol in ratifying countries, and the EU eFTI framework supports electronic freight information."}},
    {"@type": "Question", "name": "(Scenario: shipper complaining about late deliveries) What should tracking include?", "acceptedAnswer": {"@type": "Answer", "text": "Milestones, updated arrival estimates, automatic risk alerts and evidence for waiting time and damage."}},
    {"@type": "Question", "name": "(Scenario: carrier reluctant to install another app) Do drivers need a native app?", "acceptedAnswer": {"@type": "Answer", "text": "Not always; integrations or a web link per shipment can work better for occasional carriers."}}
  ]
}
</script>
