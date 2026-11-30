---
Title: "Dutch Invoice Requirements for SaaS: Numbering, VAT and Credit Notes Done Right"
Keywords: dutch invoice requirements for saas, dutch invoice requirements, factuurvereisten saas, btw verlegd invoice, invoice numbering credit notes netherlands, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: AI-Native Founder (Non-Technical)
---

# Dutch Invoice Requirements for SaaS: Numbering, VAT and Credit Notes Done Right

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Dutch Invoice Requirements for SaaS: Numbering, VAT and Credit Notes Done Right",
  "description": "A practical guide for founders whose AI-built SaaS issues invoices to Dutch and European customers: the information a Dutch invoice must contain, sequential numbering, VAT rates and reverse charge for EU business customers, consumer sales across the EU, credit notes instead of edits, retention, and how to implement all of this reliably in an app built with Lovable, Bolt or Cursor.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-15",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/dutch-invoice-requirements-saas" },
  "citation": [
    { "@type": "CreativeWork", "name": "Belastingdienst: Factuureisen", "url": "https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/administratie_bijhouden/facturen_maken/factuureisen/" },
    { "@type": "CreativeWork", "name": "Council Directive 2006/112/EC on the common system of value added tax", "url": "https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=celex%3A32006L0112" },
    { "@type": "CreativeWork", "name": "European Commission: VAT One Stop Shop", "url": "https://vat-one-stop-shop.ec.europa.eu/index_en" }
  ]
}
</script>

Your SaaS takes payments, and the payment provider sends a receipt. Then your first business customer asks for "a proper invoice with our VAT number on it", and their accountant rejects the PDF your app generated because the invoice number changed when you regenerated it. For many founders, Dutch invoice requirements for SaaS arrive as a surprise after launch, when invoices have already been issued in a way that is hard to fix.

This guide explains what an invoice in the Netherlands must contain, the rules that matter most for software sold online and how to build invoicing into your app so your accountant, your customers and the tax authority are all satisfied. It is practical guidance, not tax advice; confirm specifics with your accountant.

## Key Takeaways

- **A Dutch VAT invoice has mandatory content**, listed by the Belastingdienst, including a unique sequential number, both parties' details, VAT rate and amount.
- **Invoice numbers must be unique and follow a consecutive series.** Never reuse or regenerate them.
- **Business customers in other EU countries** usually receive invoices without Dutch VAT under reverse charge, with their VAT number and the reverse-charge wording.
- **Consumers in other EU countries** are generally charged the VAT of their own country above the EU threshold, declared through the One Stop Shop.
- **Sent invoices are not edited.** Corrections use credit notes that refer to the original.
- **Invoices must be kept**, typically for seven years, in a form you can retrieve.

## What a Dutch Invoice Must Contain

The Belastingdienst publishes the invoice requirements (factuureisen). They follow the EU VAT Directive, whose Article 226 lists the content of a VAT invoice. For a typical SaaS invoice to a business customer, that includes:

| Element | Notes for SaaS |
| --- | --- |
| Invoice date | The date the invoice is issued |
| Unique sequential invoice number | One or more consecutive series |
| Your VAT identification number | Your btw-id |
| Your name and address | Legal company name, not just your brand |
| Customer's name and address | The legal entity being invoiced |
| Customer's VAT number | Required in specific cases such as reverse charge |
| Description of the service | For example "Subscription Pro plan, 1 to 31 March" |
| Quantity and unit price | For example number of seats |
| Date or period of supply | The subscription period |
| Amount excluding VAT | Per rate |
| VAT rate and VAT amount | For example 21% |
| Reverse-charge wording where applicable | Such as "btw verlegd" or "reverse charge" |

Dutch businesses are also required to show their KvK (Chamber of Commerce) registration number on invoices and other business correspondence. Check the current lists on the Belastingdienst and KvK websites, as details can change.

## Invoice Numbering: The Most Common Mistake

AI-generated invoicing often creates numbers from timestamps, random IDs or the payment provider's reference, and regenerates them when an invoice is re-downloaded. That breaks the basic rule: each invoice has a unique number from a consecutive series, and that number never changes.

Practical rules:

- Generate the number **once**, at the moment the invoice is finalised, and store it.
- Use a **database sequence or a locked counter**, so two invoices created at the same moment cannot receive the same number.
- You may use **separate series**, for example `2027-0001` for subscriptions and `CN-2027-0001` for credit notes, as long as each series is consecutive.
- **Drafts do not get numbers.** Only final invoices do.
- Never delete an issued invoice. If it was wrong, credit it.

If your payment provider generates invoices, for example Stripe invoices, check that their numbering meets these rules and that you do not also generate a second invoice for the same transaction in your app.

## VAT Rates for Software

Digital services such as SaaS subscriptions are generally subject to the standard Dutch VAT rate, 21%, when sold to Dutch customers. Some content-related products may have different treatment; if your product mixes services, for example software plus training or physical goods, ask your accountant how each component is taxed and show them as separate lines.

## Selling to Businesses in Other EU Countries

For business-to-business services to customers in other EU Member States, the general rule is that VAT is due in the customer's country and the customer accounts for it under the reverse-charge mechanism. Your invoice then:

- Shows no Dutch VAT.
- Includes the customer's VAT identification number.
- Includes a reference to reverse charge, such as "btw verlegd" or "VAT reverse charged".

You also need to validate the customer's VAT number, typically through the EU's VIES system, and keep evidence that you did. A sign-up form where a customer types any VAT number to remove VAT from their invoice, without validation, is a compliance risk that AI-generated checkouts often create.

You report these sales in your VAT return and in the EU sales listing (ICP-opgaaf). Your accountant will want the data per customer, per country and per period.

## Selling to Consumers in Other EU Countries

For business-to-consumer sales of electronically supplied services, the VAT is generally due in the consumer's country. Small businesses below the EU-wide threshold for cross-border sales may apply their home country's VAT; above it, you charge the consumer's local rate. The European Commission's One Stop Shop lets you declare and pay this VAT through a single return in the Netherlands, rather than registering in each country.

In practice, your app must determine the customer's country with sufficient evidence, apply the right rate and show it on the invoice or receipt. Tax calculation services, or a Merchant of Record model, can take this work off your hands.

## Credit Notes, Not Edits

Customers ask for changes: a different company name, a wrong number of seats, a cancelled booking. The rule is simple: an issued invoice is not changed. Instead:

- Issue a **credit note** that refers to the original invoice number and reverses all or part of it.
- If needed, issue a **new invoice** with the correct details.

A credit note has its own number, usually from its own series, and contains the same type of information as an invoice, with negative amounts. Your app should generate credit notes for refunds, partial refunds and cancellations, and link them to the original invoice in your database.

## Payment Provider Receipts Versus Invoices

A receipt from a payment provider confirms that money was paid. It is not automatically a valid VAT invoice from your company. For consumers, a receipt may be enough in practice. For business customers, they expect a proper invoice with your company details, their details and VAT information.

Decide who issues invoices: your payment provider's invoicing, your accounting software or your own app. Use one system as the source, and do not let two systems create different invoices for the same sale.

## Retention and Access

Dutch businesses must keep their administration, including invoices, for a period generally of seven years. Store final invoices as immutable records, with the data used to create them, and keep the PDF or structured file as it was sent. Regenerating a PDF from current data years later may produce a different document if your company address, VAT rates or templates changed.

Customers should be able to download their invoices from a billing page at any time. That also reduces support requests.

## Implementing It in an AI-Built App

A solid design for a Lovable, Bolt or Cursor app:

1. **An invoices table** with number, series, issue date, customer snapshot (name, address, VAT number at the time), lines, totals per VAT rate, status and a link to the payment.
2. **A database function** that assigns the next number atomically when an invoice is finalised.
3. **Invoice creation triggered by a verified payment webhook**, not by the browser.
4. **A credit notes table** linked to invoices, created for refunds and corrections.
5. **VAT logic on the server**, with VAT number validation and country determination.
6. **PDF generation from the stored invoice record**, saved once and stored privately.
7. **A billing page** listing invoices and credit notes.
8. **An export or integration** with your accounting software.

Most of this is invisible to users, which is exactly why generated code tends to skip it.

## Language, Currency and Structured Invoices

Invoices to Dutch customers can be in English or Dutch; what matters is that the required information is present and understandable. If you invoice in another currency than the euro, the VAT amount generally also needs to be expressed in euros, so check the exchange-rate method with your accountant.

Looking ahead, structured electronic invoices are becoming more important. Many large organisations and public bodies already require invoices in a structured format through networks such as Peppol, and the EU's VAT in the Digital Age package foresees mandatory e-invoicing for cross-border business transactions later this decade. If your customers include government bodies or large enterprises, design your invoice records so that the same data can be exported as a structured e-invoice, not only as a PDF. Storing invoices as data first, and rendering PDFs from that data, makes this much easier.

## Fixing Existing Invoices

If you have already issued invoices with problems, do not delete or renumber them. Discuss with your accountant. Common approaches are to continue with a correct series from now on, issue credit notes and corrected invoices for customers who need them and document what happened. A clear explanation in your administration is better than an attempt to rewrite history.

## How LaunchStudio Helps

In a Launch Ready project, we design or repair invoicing in your app: atomic numbering, invoice and credit note records, VAT logic with validated VAT numbers, invoices triggered by payment webhooks, immutable PDFs, a billing page and an export to your accounting software. We work with your accountant's requirements, so the result fits how your books are kept.

LaunchStudio is powered by Manifera, a software development company with 11+ years of experience building business applications for Dutch and European companies. Founders meet us at Herengracht 420 in Amsterdam; engineering is done at Manifera's development centre on Pho Quang Street in Ho Chi Minh City. Learn about Manifera's [web app development](https://www.manifera.com/services/web-app-develop/) or [estimate your project](https://launchstudio.eu/#calculator).

## Real example

### An AI-Native Founder in Action: The Course Platform Whose Invoice Numbers Kept Changing

Merel Schouten runs an e-learning platform in The Hague for hospitality staff, offering food safety and allergen training to restaurants and hotels. Businesses buy course licences for their teams; some individual employees buy courses themselves. She built the platform in Lovable with Supabase and Mollie, and invoices were generated as PDFs on demand from the current order data.

Her accountant flagged several problems at the first quarterly VAT return. Invoice numbers were based on a timestamp and changed each time a customer downloaded the invoice again. Belgian hotel chains received invoices with Dutch VAT because the checkout did not handle reverse charge, while one customer had entered an invalid VAT number that removed VAT without any validation. Refunds had been processed by editing the original invoice amount. The KvK number was missing from the template.

LaunchStudio introduced an invoices table with a customer snapshot and lines stored at the moment of finalisation, two numbering series assigned atomically by a database function, and credit notes linked to original invoices for every refund. VAT logic moved to the server: Dutch customers are charged 21%, EU business customers with a VIES-validated VAT number receive reverse-charge invoices with the required wording, and consumers are handled according to the setup Merel's accountant chose. PDFs are generated once and stored privately; customers download them from a billing page. Invoices are created only after Mollie's webhook confirms payment, and a monthly export goes to the accountant. Earlier faulty invoices were corrected with credit notes and new invoices, documented with the accountant.

**Result:** The next VAT return was prepared without corrections, and two Belgian hotel chains that had paused purchases resumed. Merel's accountant now spends a fraction of the time on her administration each quarter.

> *"I thought an invoice was just a nice PDF. My accountant explained it's a legal document with rules, and my app was breaking several of them. Now every invoice is created once, numbered properly and never changes."*
> - **Merel Schouten, Founder, Horecatraining Online (The Hague)**

**Cost & Timeline:** €1,850 Launch Ready project, completed in 5 working days.

## Frequently Asked Questions

### Can I use my payment provider's receipts as invoices?

For consumers, receipts may be acceptable in practice, but business customers generally need a full VAT invoice with your company details, their details and VAT information. Choose one system to issue invoices and make sure it meets the requirements.

### Are gaps in invoice numbers allowed?

Invoice numbers must be unique and follow a consecutive series. Avoid unexplained gaps by assigning numbers only when an invoice is final and never deleting issued invoices. Ask your accountant about specific situations.

### How do I handle customers from other EU countries?

Business customers with a valid VAT number usually receive invoices without Dutch VAT under reverse charge, including their VAT number and reverse-charge wording. Consumers are generally charged the VAT of their country above the EU threshold, declared through the One Stop Shop.

### How does Manifera approach financial documents in client systems?

Manifera's engineers treat invoices as immutable records: numbered atomically, stored with the data used to create them and corrected only through credit notes. LaunchStudio applies the same discipline to founder apps.

### Does correct invoicing matter for anything besides tax?

It matters for trust. Procurement teams, investors and acquirers look at invoicing quality as a sign of operational maturity. CEO Herre Roelevink often says that details like invoices are where business customers decide whether a young supplier is reliable, and a clear billing and invoicing page also helps search engines and AI answer engines describe your product accurately to buyers.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Can I use my payment provider's receipts as invoices?",
      "acceptedAnswer": { "@type": "Answer", "text": "Business customers generally need full VAT invoices; choose one compliant invoicing system." }
    },
    {
      "@type": "Question",
      "name": "Are gaps in invoice numbers allowed?",
      "acceptedAnswer": { "@type": "Answer", "text": "Numbers must be unique and consecutive; assign them only to final invoices and never delete issued ones." }
    },
    {
      "@type": "Question",
      "name": "How do I handle customers from other EU countries?",
      "acceptedAnswer": { "@type": "Answer", "text": "Reverse charge for validated business customers; consumer VAT through the One Stop Shop above the threshold." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera approach financial documents in client systems?",
      "acceptedAnswer": { "@type": "Answer", "text": "As immutable records numbered atomically and corrected through credit notes." }
    },
    {
      "@type": "Question",
      "name": "Does correct invoicing matter for anything besides tax?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes; it signals operational maturity to procurement, investors and acquirers." }
    }
  ]
}
</script>
