---
title: "Peppol E-Invoicing Integration: Preparing Business Software for EU Mandates"
keywords: "peppol e-invoicing integration, peppol integration, e-invoicing mandate belgium 2026, en 16931 peppol bis billing 3.0, vida e-invoicing 2030"
buyer_stage: "Consideration"
target_persona: "IT Manager / CFO"
---

# Peppol E-Invoicing Integration: Preparing Business Software for EU Mandates

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Peppol E-Invoicing Integration: Preparing Business Software for EU Mandates",
  "description": "A guide for companies and software vendors integrating Peppol e-invoicing: Belgium's B2B mandate since January 2026, the EU VAT in the Digital Age package and cross-border e-invoicing from 2030, how the Peppol network and access points work, EN 16931 and Peppol BIS Billing 3.0, sending and receiving invoices, validation, credit notes, archiving, integration architectures for ERP and custom software and a practical project plan.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-01-12",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/peppol-e-invoicing-integration"},
  "citation": [
    {"@type": "CreativeWork", "name": "OpenPeppol", "url": "https://peppol.org/"},
    {"@type": "CreativeWork", "name": "European Commission: eInvoicing in Belgium", "url": "https://ec.europa.eu/digital-building-blocks/sites/display/DIGITAL/eInvoicing%2Bin%2BBelgium"},
    {"@type": "CreativeWork", "name": "Peppol BIS Billing 3.0", "url": "https://docs.peppol.eu/poacc/billing/3.0/"},
    {"@type": "CreativeWork", "name": "Council of the EU: VAT in the Digital Age package adopted", "url": "https://www.consilium.europa.eu/en/press/press-releases/2025/03/11/taxation-council-adopts-vat-in-the-digital-age-package/"}
  ]
}
</script>

For many Dutch companies, electronic invoicing meant sending a PDF by email. That is changing quickly. Belgium made structured electronic invoicing through the Peppol network mandatory for most domestic B2B transactions from 1 January 2026, so every Dutch company with Belgian business customers or suppliers feels the effect. Germany is phasing in its own e-invoicing obligations, and the EU's VAT in the Digital Age package foresees mandatory e-invoicing for intra-EU B2B transactions from 2030. A Peppol e-invoicing integration is becoming a standard requirement for ERP systems, invoicing tools and custom business software.

This guide explains the network, the standards and the integration choices for companies and software vendors.

## Key Takeaways

- **Belgium's B2B e-invoicing mandate via Peppol applies since 1 January 2026**, with a short tolerance period at the start.
- **The EU's VAT in the Digital Age package** introduces mandatory e-invoicing for intra-EU B2B transactions later in the decade, commonly cited as July 2030.
- **Peppol is a network and a set of specifications**, not a single platform; you connect through an access point.
- **Invoices follow the European standard EN 16931**, typically using the Peppol BIS Billing 3.0 format.
- **Receiving matters as much as sending**: companies must be able to process incoming e-invoices.
- **Integration architecture** depends on whether you use an ERP, an accounting package or custom software.

## Why Now

**Belgium.** The European Commission's eInvoicing country page for Belgium summarises the federal law that introduced structured B2B e-invoicing via Peppol from 1 January 2026, with real-time e-reporting planned for 2028. Belgian companies must send and receive structured e-invoices for domestic B2B transactions, so Dutch companies with Belgian establishments, and their Belgian trading partners, need Peppol capability.

**Germany.** Germany requires businesses to be able to receive structured e-invoices since 2025, with phased obligations to issue them in the following years.

**The EU.** The Council adopted the VAT in the Digital Age package in March 2025. It introduces digital reporting requirements and mandatory e-invoicing for intra-EU B2B transactions from 2030, and allows member states more freedom to introduce domestic e-invoicing mandates.

**The Netherlands.** Dutch government bodies have accepted or required e-invoices from suppliers for years, and many Dutch companies already use Peppol for public sector invoicing. Broader B2B adoption is growing as trading partners require it.

## How Peppol Works

Peppol uses a four-corner model:

1. **Sender** (corner 1) creates an invoice in its system.
2. **Sender's access point** (corner 2) validates and transmits the document.
3. **Receiver's access point** (corner 3) receives and delivers it.
4. **Receiver** (corner 4) processes the invoice in its system.

Participants are identified by Peppol identifiers, often based on company registration or VAT numbers, registered in a directory that access points use to find each other. OpenPeppol governs the network and specifications, with national Peppol authorities overseeing local implementation. You do not connect directly to other companies; you contract an access point provider, or build on a platform that includes one.

## The Standards: EN 16931 and Peppol BIS

The European standard EN 16931 defines the semantic data model of an electronic invoice: which information an invoice contains and how it is structured. Peppol BIS Billing 3.0, documented by OpenPeppol, is a specification based on EN 16931 used for invoices and credit notes in the Peppol network, in UBL XML syntax. It includes business rules that validate content, such as mandatory fields, VAT calculations and code lists. Some countries add national rules on top.

For software, this means invoices must be generated as structured data that passes validation, not just as a document that looks right.

## Sending Invoices

To send Peppol invoices, your system must:

- Map invoice data to the Peppol BIS model: parties, identifiers, lines, VAT breakdowns, payment information and references.
- Handle VAT categories correctly, including reverse charge and exemptions, with required codes and reasons.
- Include buyer references or purchase order numbers when customers require them.
- Generate UBL XML and validate it against the schema and business rules.
- Send through the access point and handle delivery confirmations and errors.
- Look up whether the recipient is registered on Peppol, and fall back to other channels where allowed.

## Receiving Invoices

Receiving is often underestimated:

- Register your company on Peppol through your access point, with the right identifiers and document types.
- Receive, validate and store incoming invoices.
- Map incoming data to your purchasing or accounting system: suppliers, purchase orders, cost centres, VAT.
- Support matching and approval workflows.
- Handle attachments, such as PDFs or timesheets, included with invoices.
- Respond with invoice responses or status messages where used.

Structured incoming invoices enable automation that PDF processing never achieved reliably.

## Credit Notes and Corrections

Corrections use credit notes that reference the original invoice, following the same standards. Make sure your system generates them correctly, links them to originals and handles partial credits. Avoid workarounds such as sending negative invoices, which may fail validation.

## Archiving and Legal Requirements

Electronic invoices must be stored according to tax rules, typically for several years, with integrity and readability guaranteed. Store the original structured invoice, delivery evidence and any human-readable rendering you produce. Check retention periods for each country where you have tax obligations.

## Integration Architectures

**ERP or accounting package with built-in Peppol.** Many packages support Peppol natively or via a plug-in. This is often the simplest option if your processes fit.

**Access point provider with API.** For custom software, an access point provider's API lets you send UBL documents and receive incoming ones via webhooks or polling. You build the mapping, validation and workflow; the provider handles network connectivity.

**Integration platform.** If several systems create or receive invoices, a central integration layer can generate, validate and route documents consistently.

| Scenario | Typical approach |
| --- | --- |
| Standard accounting package | Use built-in Peppol support |
| Custom SaaS invoicing customers | Integrate an access point API, offer Peppol as a feature |
| Several ERPs in a group | Central integration layer with one access point |
| Low volume, few Peppol customers | Access point portal or connector service |

## For Software Vendors: Peppol as a Feature

If your SaaS issues invoices on behalf of customers, such as subscription billing, marketplaces or field service tools, Peppol support is quickly becoming a requirement for Belgian customers and a differentiator elsewhere. Design for multi-tenancy: each customer has its own Peppol identifier and registration, invoices are sent on their behalf and incoming documents may need routing. Choose an access point provider with a robust API, sandbox environment and clear pricing per document.

## Validation and Testing

Use validation tools and test environments provided by access point providers to check documents before go-live. Test common and edge cases: multiple VAT rates, reverse charge, discounts and charges at line and document level, foreign currencies, credit notes and long descriptions. Test receiving with sample documents from different senders. Monitor rejections after go-live and fix mapping issues quickly.

## A Practical Project Plan

1. **Assess** which trading partners require Peppol and which systems create and receive invoices.
2. **Choose** an approach: built-in support, access point API or integration layer.
3. **Map** your invoice data to Peppol BIS Billing 3.0, including VAT and references.
4. **Build** generation, validation, sending, receiving and archiving.
5. **Test** with the access point's test environment and selected partners.
6. **Register** your organisation on Peppol and go live gradually.
7. **Monitor** delivery, rejections and processing, and improve automation.

## Data Quality Is the Real Challenge

Most problems in e-invoicing projects are not technical but data-related: missing VAT numbers, inconsistent customer addresses, unclear product descriptions, missing purchase order references and wrong VAT categories. Peppol validation exposes these immediately, because invoices that would have been accepted as PDFs are rejected as structured documents. Clean master data before go-live: customer and supplier records, identifiers, VAT details and default references. Add validation at the point where data is entered, so errors are caught when a customer is created rather than when an invoice is sent.

## Mapping VAT Correctly

VAT handling is where invoice mapping fails most often. Each invoice line needs a VAT category code, such as standard rate, zero rate, exempt or reverse charge, with the corresponding percentage and, where required, an exemption reason. VAT breakdowns per category at document level must match the sum of lines. Cross-border scenarios, such as intra-community supplies and services subject to reverse charge, need the right codes and texts. Involve your tax adviser or finance team in defining the mapping, and test each VAT scenario you actually use.

## Purchase Orders and Buyer References

Larger customers often require a purchase order number or buyer reference on every invoice, and their systems may reject invoices without it. Make these fields mandatory in your order or contract data for such customers, carry them through to invoices and surface them in your invoice creation screens. For recurring subscriptions, store the reference at contract level and allow customers to update it when their purchase orders renew.

## Pricing and Volume Considerations

Access point providers price differently: per document, per participant, by volume tier or as part of an accounting platform subscription. For a company sending a few hundred invoices a month, costs are modest; for a SaaS vendor sending invoices on behalf of thousands of customers, pricing per document matters. Compare providers on reliability, API quality, support for multi-tenancy, coverage of document types and validation tools, not only on price.

## Automating Accounts Payable With Incoming E-Invoices

The business case for Peppol is often strongest on the receiving side. Structured incoming invoices can be matched automatically to purchase orders and goods receipts, coded to the right accounts and cost centres and routed for approval without manual data entry. Organisations that receive thousands of supplier invoices a month can reduce processing time and errors significantly. To get there, maintain clean supplier master data, require suppliers to include purchase order references, define matching rules and tolerances and set up exception handling for invoices that do not match. Measure the share of invoices processed without manual intervention, and improve rules over time.

## Exceptions and Fallback Channels

Not every trading partner is on Peppol yet, and not every invoice will validate the first time. Design for exceptions: check recipient registration before sending, define fallback channels where permitted, such as PDF by email for partners outside mandates, alert finance when invoices are rejected and provide a clear process to correct and resend. On the receiving side, decide how to handle invoices that arrive by email, paper or other networks during the transition, and how to scan or convert them into your structured workflow.

## Security and Integrity

E-invoices contain commercial and sometimes personal data, and they trigger payments, which makes them attractive to fraudsters. Protect your access point credentials, restrict who can change supplier bank details, verify changes through a separate channel, monitor unusual invoice patterns and keep audit trails of every received and sent document. Peppol's network model improves sender authenticity compared with email, but internal controls on payment data remain essential.

## Change Management in Finance Teams

Moving from PDF invoices to structured e-invoicing changes daily work in finance departments. Staff need to understand validation errors, new approval flows and how to handle exceptions. Provide short training, update procedures and involve key users in testing. Communicate with major customers and suppliers about the transition, including Peppol identifiers and timelines. Projects that treat e-invoicing purely as an IT integration often succeed technically but underdeliver on automation because finance processes did not change with it. Appoint a finance owner for the project from the start, and measure success in processing time and error rates, not only in the number of invoices sent through the network.

## How Manifera Builds E-Invoicing Integrations

Manifera has built invoicing, ERP integrations and B2B platforms for European clients since 2014, across more than 160 projects. Our [custom software development](https://www.manifera.com/services/custom-software-development/) teams help companies and SaaS vendors add Peppol sending and receiving through access point APIs, map invoice data to Peppol BIS Billing 3.0, implement validation and archiving and design multi-tenant Peppol features for software products. Projects are coordinated from our Amsterdam office at Herengracht 420, close to our clients in the Netherlands and Belgium, and delivered from our development centre in Ho Chi Minh City.

## Frequently Asked Questions (FAQ)

### (Scenario: CFO of a Dutch company with Belgian customers) Do we need Peppol because of Belgium's mandate?

Belgium's mandate applies to Belgian VAT-registered businesses for domestic B2B transactions since 1 January 2026. Dutch companies are affected when they have a Belgian establishment or when Belgian partners ask for Peppol invoices. Check your specific situation with your tax adviser.

### (Scenario: IT manager planning ahead) When will e-invoicing become mandatory across the EU?

The VAT in the Digital Age package adopted in March 2025 introduces mandatory e-invoicing for intra-EU B2B transactions from 2030, alongside national mandates that some countries introduce earlier.

### (Scenario: Developer building invoicing) Which format should our software produce?

Peppol BIS Billing 3.0 in UBL XML, based on the European standard EN 16931, validated against its schema and business rules.

### (Scenario: SaaS product manager) How do we offer Peppol to our customers?

Integrate with an access point provider's API, register each customer with its Peppol identifier, send invoices on their behalf, handle incoming documents and provide validation and status feedback in your product.

### (Scenario: Marketing lead positioning a product) Does Peppol support help us in search and sales?

Yes. Buyers search for software that supports Peppol and e-invoicing mandates. CEO Herre Roelevink advises documenting supported standards and countries clearly on product pages, so buyers, search engines and AI answer engines can match your software to these requirements.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CFO of a Dutch company with Belgian customers) Do we need Peppol because of Belgium's mandate?", "acceptedAnswer": {"@type": "Answer", "text": "If you have a Belgian establishment or Belgian partners require it; check with your adviser."}},
    {"@type": "Question", "name": "(Scenario: IT manager planning ahead) When will e-invoicing become mandatory across the EU?", "acceptedAnswer": {"@type": "Answer", "text": "For intra-EU B2B transactions from 2030 under ViDA."}},
    {"@type": "Question", "name": "(Scenario: Developer building invoicing) Which format should our software produce?", "acceptedAnswer": {"@type": "Answer", "text": "Peppol BIS Billing 3.0 in UBL, based on EN 16931."}},
    {"@type": "Question", "name": "(Scenario: SaaS product manager) How do we offer Peppol to our customers?", "acceptedAnswer": {"@type": "Answer", "text": "Integrate an access point API with multi-tenant registration and status feedback."}},
    {"@type": "Question", "name": "(Scenario: Marketing lead positioning a product) Does Peppol support help us in search and sales?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; document supported standards and countries clearly."}}
  ]
}
</script>
