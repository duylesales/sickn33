---
title: "B2B Webshop Development: Customer-Specific Pricing, Ordering and Approval Flows"
keywords: "b2b webshop development, b2b ecommerce platform development, custom b2b portal, customer specific pricing webshop, b2b ordering portal"
buyer_stage: "Consideration"
target_persona: "CEO / Commercial Director"
---

# B2B Webshop Development: Customer-Specific Pricing, Ordering and Approval Flows

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "B2B Webshop Development: Customer-Specific Pricing, Ordering and Approval Flows",
  "description": "A practical guide for wholesalers, manufacturers and distributors planning B2B webshop development: why consumer webshop patterns fail for trade customers, customer-specific pricing and contracts, accounts with multiple buyers and approval flows, quick ordering, payment on account, ERP as source of truth, product data, search, VAT and invoicing, platform choices and adoption by sales teams.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-01-02",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/b2b-webshop-development"},
  "citation": [
    {"@type": "CreativeWork", "name": "Council Directive 2006/112/EC on the common system of VAT", "url": "https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=celex%3A32006L0112"},
    {"@type": "CreativeWork", "name": "European Commission: VIES VAT number validation", "url": "https://ec.europa.eu/taxation_customs/vies/"},
    {"@type": "CreativeWork", "name": "web.dev: Web Vitals", "url": "https://web.dev/articles/vitals"}
  ]
}
</script>

A purchasing manager at a construction company does not browse. She knows the 37 article numbers she needs, the price her company negotiated last year and the delivery address of the site where the materials must arrive on Thursday. If your webshop makes her click through category pages, shows her consumer prices including VAT and asks for a credit card, she picks up the phone instead, or orders from a competitor whose portal remembers her. B2B webshop development is about building that memory: the contracts, the accounts, the habits and the rules that define how your trade customers really buy.

This guide is written for wholesalers, manufacturers and distributors who want a webshop that their trade customers actually use, and that their sales team supports rather than fears.

## Key Takeaways

- **B2B buyers order, they do not shop.** Speed, accuracy and repeatability matter more than inspiration.
- **Pricing is per customer**, often from contracts in your ERP, and must be exactly right.
- **Accounts contain several people** with different roles, budgets and approval rights.
- **Payment on account, credit limits and terms** replace checkout payments for most trade customers.
- **The ERP stays the source of truth** for prices, stock and customer data.
- **Adoption depends on sales**: involve account managers from the start.

## Why Consumer Webshop Patterns Fail for Trade Customers

Consumer e-commerce optimises for discovery and conversion: attractive category pages, promotions, reviews and a smooth card checkout. Trade customers need almost the opposite. They want to find known products by article number, see their own prices excluding VAT, check stock and delivery dates, order in pack quantities, reuse previous orders, split deliveries over several sites and receive an invoice on terms. A store built from a consumer template with a "B2B plugin" usually supports some of this, awkwardly, and the gaps send customers back to email and phone.

The second difference is the relationship. In B2B, the webshop sits inside an ongoing commercial relationship managed by account managers, with agreements, exceptions and personal arrangements. A good B2B portal reflects that relationship instead of replacing it.

## Customer-Specific Pricing Without Errors

Pricing is the heart of B2B commerce, and it is rarely a single price list. Common structures include:

- **Base price lists per customer group**, such as installers, wholesalers and project customers.
- **Contract prices per customer** for specific articles.
- **Discount percentages per product group** on top of base prices.
- **Quantity breaks**, for example a lower price from 50 units.
- **Project prices** valid for a specific project and period.
- **Net prices with surcharges**, such as metal surcharges or energy surcharges that change monthly.

The rule we apply in every project: the ERP calculates or owns the price logic, and the webshop displays and applies it. Duplicating pricing logic in the webshop leads to two systems disagreeing, which is the fastest way to lose a customer's trust. Depending on the ERP, prices are either synchronised as calculated price lists per customer or retrieved in real time through an API for the items on screen and in the cart. Real-time pricing is the most accurate but requires a fast, reliable ERP interface; synchronised price lists are robust but must be kept fresh.

Whatever the approach, show customers exactly which price applies and why when relevant, such as "contract price valid until 31 March". Transparency prevents disputes.

## Accounts With Many Buyers

A trade customer is a company, not a person. Within one account you may find a purchasing manager who sets budgets, site managers who order for their projects, an office manager who handles invoices and an owner who wants overviews. The portal needs:

- **Company accounts with multiple users** and roles.
- **Permissions**: who can order, who can see prices, who can approve, who can see invoices.
- **Budgets or order limits** per user or cost centre.
- **Delivery addresses** per site or project, managed by the company.
- **Order references and cost centres** that match the customer's own administration.

Self-service user management by the customer's admin saves your support team a great deal of work.

## Approval Flows

Larger customers often require that orders above a certain amount, or orders by certain users, are approved before they reach you. A simple approval flow: the buyer submits, the approver receives a notification, reviews and approves or rejects with a comment and the approved order flows to your ERP. Keep it configurable per customer, and avoid building a workflow engine for a need that a few clear rules can cover.

## Quick Ordering and Reordering

The features trade customers use most are rarely the most visible ones:

- **Quick order by article number**, with autocomplete and validation.
- **Paste or upload a list** of article numbers and quantities.
- **Reorder from order history** with one click, adjusted for current availability.
- **Saved lists** for recurring needs, such as a standard van stock.
- **Customer-specific article numbers** mapped to yours, if customers use their own codes.

These features turn a webshop from an alternative channel into the fastest way to order.

## Stock, Availability and Delivery Dates

B2B buyers plan work around deliveries. Show stock per warehouse where relevant, expected delivery dates based on cut-off times and lead times and alternatives when an item is unavailable. If stock comes from the ERP, decide how fresh it must be: near real time for fast-moving items, periodic updates for others. A delivery promise that turns out wrong costs more goodwill than showing a longer lead time honestly.

## Payment on Account and Credit Limits

Most trade customers pay on invoice with agreed terms. The portal should:

- Allow ordering on account for approved customers, with the payment terms from the ERP.
- Respect credit limits and blocked accounts, with a clear message and a way to contact accounts receivable.
- Offer online payment for new customers, one-off buyers or overdue accounts, often iDEAL or card.
- Show open invoices and allow online payment of invoices, which many customers appreciate.

## VAT and Invoicing

For trade customers in the Netherlands, prices are usually shown excluding VAT, with VAT calculated on the invoice. For customers in other EU countries, the reverse-charge mechanism generally applies to intra-community supplies, with the customer's VAT number on the invoice; the EU VAT Directive sets the framework and the Commission's VIES service lets you validate VAT numbers. Validate VAT numbers at registration and periodically, store the validation evidence and let your ERP or invoicing system produce the invoices according to your accountant's rules.

## The ERP as Source of Truth

The integration between webshop and ERP decides whether the B2B portal works. Typical data flows:

| Data | Direction | Frequency |
| --- | --- | --- |
| Products and attributes | ERP or PIM to webshop | On change |
| Prices and conditions | ERP to webshop | On change or real time |
| Stock and lead times | ERP to webshop | Near real time |
| Customers, users, addresses | ERP to webshop, some webshop to ERP | On change |
| Orders | Webshop to ERP | Immediately, queued |
| Order status, shipments, invoices | ERP to webshop | On change |

Build the integration with queues, idempotent processing, logging and alerts. When the ERP is temporarily unavailable, orders should wait safely and be processed later, not fail.

## Product Data and Search

B2B catalogues are large and technical. Customers search by article number, supplier number, EAN, dimensions and technical properties. Invest in clean product data, often from a PIM, and a search engine configured for technical queries, including synonyms and partial article numbers. Filters on technical attributes help customers who know what they need but not the exact code.

## Quotes, Projects and Negotiated Deals

Not every B2B order starts in a cart. Project customers ask for a quote, negotiate, change quantities and only then order, sometimes in several call-offs over months. A portal that supports this flow keeps customers online for their largest orders: customers request a quote from a cart, account managers adjust prices and conditions in the ERP or a quoting tool, the customer receives the quote in the portal and converts it into an order with one click, and call-offs are tracked against the agreed project quantities. Without this, the most valuable orders stay in email threads and spreadsheets, invisible to the webshop and its reporting.

## Punch-Out and E-Procurement

Larger customers often buy through their own procurement systems. Punch-out catalogues let a buyer start in their procurement system, jump into your webshop with their prices and return the filled cart to their system for approval, after which the order arrives electronically. Standards and protocols vary by procurement platform. If several key accounts ask for it, punch-out can secure their volume; if only one asks, an electronic catalogue file or a simple order upload may be enough to start with.

## Content That Helps Professionals Decide

B2B buyers still need information: technical data sheets, safety data sheets, installation manuals, certificates, CAD files and compatibility tables. Make them easy to find on product pages, downloadable and always current, ideally managed in the PIM. Content that answers technical questions reduces calls to your sales and support teams and makes product pages more useful to search engines, which reward specific, authoritative information.

## Mobile Use on Site

Many trade buyers order from a van, a construction site or a workshop floor. Test the portal on phones in realistic conditions: one-handed use, poor connections and gloves. Quick order, reorder, barcode scanning to add items and order status checks are the features most used on mobile. A portal that works well there becomes part of the customer's daily routine.

## Security and Access for Business Accounts

B2B portals hold commercially sensitive information: negotiated prices, order histories and invoices. Protect them accordingly: strong authentication with optional two-factor login for customer admins, role-based permissions inside each company account, session timeouts, audit logs of price and account changes and regular security testing. Customers' IT and procurement departments increasingly ask about these measures before allowing staff to use a supplier portal.

## Platform Choices

There are three broad options. **B2B features on a commerce platform**, such as WooCommerce, Magento or Shopify, work when your requirements fit what the platform and its B2B features support. **A dedicated B2B commerce platform** brings many B2B features out of the box at a higher licence cost. **A custom B2B portal** built on a web framework, integrated with your ERP, fits when your ordering processes are a competitive advantage or too specific for packaged solutions. The right choice depends on how standard your processes are, how many customers and orders you handle and how much you want to own.

## Getting Sales Teams on Board

The biggest risk to a B2B webshop is not technical. Account managers may fear that the portal replaces them or disrupts relationships. Involve them early, give them a view of their customers' online orders, credit them for online revenue from their accounts and position the portal as a tool that frees time from order entry for advice and selling. Customers who see their account manager recommend the portal adopt it much faster.

## Rollout Strategy

Launch with a pilot group of customers who order frequently and are open to change. Gather feedback, fix friction, then roll out by segment. Offer onboarding sessions for key accounts and simple guides for users. Measure adoption: share of orders placed online, active users per account and support requests. Adjust the portal based on what customers actually use.

## Measuring Business Impact

Useful metrics: online share of order lines, order entry time saved in customer service, error rate in orders compared with email or phone orders, average order frequency per customer and customer satisfaction among key accounts. Many wholesalers find that fewer manual order entries and fewer pricing errors justify the investment, even before any growth effect.

## How Manifera Builds B2B Webshops

Manifera has developed webshops and B2B portals for European businesses since 2014, connecting them to ERP systems, PIMs and logistics platforms as part of more than 160 delivered projects. Our [webshop development](https://www.manifera.com/services/webshop-development/) and [custom software development](https://www.manifera.com/services/custom-software-development/) teams work from Amsterdam, where project governance and client contact are based at Herengracht 420, and from our engineering centre in Ho Chi Minh City. We start with your ordering processes and ERP data, choose the platform that fits, build integrations that fail safely and plan the rollout with your sales team.

## Frequently Asked Questions (FAQ)

### (Scenario: Commercial director with complex contracts) Can a webshop show each customer their own negotiated prices?

Yes. The webshop displays and applies prices that your ERP owns, either by synchronising customer-specific price lists or by retrieving prices in real time. Keeping price logic in one system prevents conflicting prices.

### (Scenario: CFO concerned about credit risk) How do payment terms and credit limits work in a B2B webshop?

Approved customers order on account with terms from the ERP, credit limits and blocked accounts are respected at checkout and other customers can pay online, for example with iDEAL. Open invoices can be shown and paid online too.

### (Scenario: IT manager evaluating platforms) Should we choose a platform with B2B features or a custom portal?

Choose a platform when your processes fit its B2B features, a dedicated B2B platform when you want many features out of the box and a custom portal when your ordering processes are specific or a competitive advantage. A short requirements analysis usually makes the choice clear.

### (Scenario: Sales director worried about relationships) Will a B2B webshop replace our account managers?

It replaces order entry, not relationships. Account managers gain time for advice and selling and can see their customers' online activity. Involving them early is the strongest predictor of adoption.

### (Scenario: Marketing manager focused on visibility) Does a B2B webshop help with search engines and AI assistants?

It can. Public product pages with clean technical data and structured data are found by buyers searching for specific parts, and AI answer engines increasingly cite such pages. CEO Herre Roelevink recommends keeping product information public where possible and prices behind login, so visibility and contract confidentiality go together.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Commercial director with complex contracts) Can a webshop show each customer their own negotiated prices?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; the webshop applies prices owned by your ERP via synced price lists or real-time retrieval."}},
    {"@type": "Question", "name": "(Scenario: CFO concerned about credit risk) How do payment terms and credit limits work in a B2B webshop?", "acceptedAnswer": {"@type": "Answer", "text": "Approved customers order on account with ERP terms; limits and blocks are respected."}},
    {"@type": "Question", "name": "(Scenario: IT manager evaluating platforms) Should we choose a platform with B2B features or a custom portal?", "acceptedAnswer": {"@type": "Answer", "text": "Depends on how standard your processes are; a requirements analysis clarifies it."}},
    {"@type": "Question", "name": "(Scenario: Sales director worried about relationships) Will a B2B webshop replace our account managers?", "acceptedAnswer": {"@type": "Answer", "text": "It replaces order entry, not relationships."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager focused on visibility) Does a B2B webshop help with search engines and AI assistants?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, through public product pages with clean data and structured data."}}
  ]
}
</script>
