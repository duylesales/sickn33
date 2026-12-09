---
Title: "VAT Reverse Charge for B2B SaaS: Validating VAT Numbers With VIES Before You Invoice"
Keywords: vat reverse charge for b2b saas, vies vat number validation, btw verlegd saas, eu b2b vat saas netherlands, validate vat number checkout, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: SaaS Founder Scale-Up
---

# VAT Reverse Charge for B2B SaaS: Validating VAT Numbers With VIES Before You Invoice

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "VAT Reverse Charge for B2B SaaS: Validating VAT Numbers With VIES Before You Invoice",
  "description": "A practical guide for Dutch founders of AI-built SaaS on applying the VAT reverse charge to business customers in other EU countries: when it applies, why the customer's VAT number matters, how to validate numbers with VIES in your checkout, what to store as evidence, how invoices and Stripe settings should look and which mistakes lead to VAT corrections.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-02-16",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/eu-vat-reverse-charge-b2b-saas" },
  "citation": [
    { "@type": "CreativeWork", "name": "European Commission: VIES VAT Number Validation", "url": "https://ec.europa.eu/taxation_customs/vies/" },
    { "@type": "CreativeWork", "name": "Your Europe: Check a VAT Number (VIES)", "url": "https://europa.eu/youreurope/business/finance-and-tax/vat/check-vat-number-vies/index_en.htm" },
    { "@type": "CreativeWork", "name": "Your Europe: Cross-Border VAT", "url": "https://europa.eu/youreurope/business/finance-and-tax/vat/cross-border-vat/index_en.htm" },
    { "@type": "CreativeWork", "name": "European Commission: VAT", "url": "https://taxation-customs.ec.europa.eu/taxation/vat_en" },
    { "@type": "CreativeWork", "name": "Belastingdienst: VAT", "url": "https://www.belastingdienst.nl/wps/wcm/connect/bldcontenten/belastingdienst/business/vat/" },
    { "@type": "CreativeWork", "name": "Stripe Docs: Customer Tax IDs", "url": "https://docs.stripe.com/billing/customer/tax-ids" }
  ]
}
</script>

The VAT reverse charge for B2B SaaS is one of the first tax topics a Dutch founder runs into when customers outside the Netherlands start paying. A company in Belgium or Germany signs up for your AI-built product and asks why you charged 21 percent Dutch VAT. Another enters a VAT number that turns out not to exist. Your accountant asks for evidence that customers are businesses. Most Lovable or Bolt checkouts collect a name, email and card, and nothing more. That is fine for consumers in your own country, and incomplete for cross-border business sales.

This guide explains, in practical terms, when the reverse charge typically applies to SaaS sold by a Dutch company, why VAT number validation matters, how to add VIES checks to your checkout and what your invoices and records should contain. It is not tax advice; confirm the rules for your situation with your accountant.

## Key Takeaways

- **For many B2B services sold to businesses in another EU country, VAT is accounted for by the customer** under the reverse charge mechanism.
- **The customer's valid VAT number is central.** Validate it with VIES and keep evidence.
- **Domestic B2B sales in the Netherlands normally carry Dutch VAT**; the reverse charge is about cross-border situations.
- **Consumers are treated differently**, often with VAT of their own country through the One Stop Shop.
- **Invoices need specific content**, such as both VAT numbers and a reverse charge statement.
- **Your checkout and data model must distinguish** business from consumer customers.

## How the Reverse Charge Works in Practice

The European Commission's VAT pages and the Your Europe guide on cross-border VAT explain the general principle for services between businesses in different member states: the place of supply is generally where the customer is established, and the customer accounts for the VAT in their own country. As the supplier, you invoice without charging VAT and state that the reverse charge applies. In Dutch, this is commonly referred to as "btw verlegd".

In the Netherlands, you typically also report these sales in your VAT return and in the declaration for intra-community services. The Belastingdienst's VAT pages for businesses describe the obligations. Your accountant will tell you exactly which boxes and declarations apply.

| Customer | Typical VAT treatment for SaaS from a Dutch company |
| --- | --- |
| Business in the Netherlands | Dutch VAT charged |
| Business in another EU country with a valid VAT number | Reverse charge, no Dutch VAT on the invoice |
| Consumer in the Netherlands | Dutch VAT charged |
| Consumer in another EU country | VAT of the customer's country, often via the One Stop Shop, subject to thresholds |
| Business or consumer outside the EU | Depends on the rules for exports of services; confirm with your accountant |

## Why the VAT Number Matters

Applying the reverse charge without a valid VAT number for the customer is risky. If the number is invalid or belongs to someone else, tax authorities may consider that you should have charged Dutch VAT, which you would then owe yourself. Validation and record keeping protect you.

The VIES system, operated by the European Commission, lets you check whether a VAT number is valid for intra-EU transactions. The Your Europe page on checking VAT numbers explains its purpose. A successful check confirms the number is registered and active; depending on the country, it may also return the registered name and address.

## Showing Prices Clearly to Business and Consumer Buyers

VAT handling starts on your pricing page. Consumers in the EU expect prices including VAT; business buyers usually think in prices excluding VAT. Many B2B SaaS products show prices excluding VAT with a clear note, such as "Prices excl. VAT", and calculate the final amount at checkout once the customer's country and business status are known. Products selling mainly to consumers should show prices including VAT.

Whatever you choose, be consistent and explicit. A Belgian company comparing your price with a competitor's needs to know whether 21 percent will be added. A Dutch consumer must see the total they will pay. At checkout, show a summary that breaks down the net amount, the VAT amount and rate or the reverse charge note, and the total. This one screen prevents a large share of billing questions and invoice correction requests later.

If you use a toggle between business and consumer prices, make sure the choice carries through to checkout and invoices, and that consumers cannot simply select "business" to avoid VAT. VAT number validation is what makes the business choice real.

## Step 1: Ask the Right Questions at Checkout

Add a simple question to your checkout or account setup: "Are you buying as a business?" If yes, collect:

- Legal company name.
- Billing address with country.
- VAT number.
- Optionally, a company registration number and a purchase order reference.

Validate the format immediately in the form for a good user experience, then validate against VIES on the server.

## Step 2: Validate With VIES on the Server

Call the VIES service from a Supabase Edge Function or your backend when the customer submits their VAT number. Store:

- The VAT number as entered and normalised.
- The validation result and date.
- The name and address returned, if any.
- A consultation or request identifier if you use the option that provides one, which serves as proof of the check.

Handle VIES being unavailable. National systems behind VIES sometimes have downtime. Do not block the sale entirely; mark the validation as pending, apply the appropriate VAT treatment according to your accountant's advice for that situation and retry validation automatically. Revalidate numbers periodically for long-term customers, for example yearly, since registrations can end.

## Step 3: Store Tax IDs in Stripe

Stripe's documentation on customer tax IDs explains how to attach VAT numbers to customers, so they appear on invoices and can be used by Stripe Tax if you use it. Keep your own record of validation results as well, since your accountant may ask for evidence independent of the payment provider.

If you use Stripe Tax, configure your origin address and registrations correctly, and check how it treats customers with and without tax IDs. Test invoices for each customer type in test mode before going live.

## Step 4: Get the Invoice Content Right

For reverse charge invoices, your accountant will typically expect:

- Your company name, address and VAT number.
- The customer's name, address and VAT number.
- Invoice number and date.
- Description of the service and period.
- Amount without VAT.
- A statement that the reverse charge applies, such as "VAT reverse charged" or the Dutch "btw verlegd".

If you sell to Dutch businesses, invoices also need the usual Dutch requirements. LaunchStudio's guide on [Dutch invoice requirements for SaaS](https://launchstudio.eu/en/blog/dutch-invoice-requirements-saas) covers those in detail.

## Step 5: Model Business and Consumer Customers Separately

Many AI-built apps store a single "customer" with an email address. For VAT, you need to know per organisation: business or consumer, country, VAT number, validation status and the resulting tax treatment. Store these on the organisation or billing profile, not the individual user. Changes to country or VAT number should trigger revalidation and affect the next invoice, not past invoices.

## A Worked Example: Three Customers, Three Treatments

Consider three customers signing up on the same day for a €100 per month plan from a Dutch SaaS company. A design studio in Utrecht enters its Dutch VAT number; the invoice shows €100 plus €21 Dutch VAT. A marketing agency in Ghent enters a Belgian VAT number that VIES confirms as valid; the invoice shows €100 with no VAT, both VAT numbers and the reverse charge statement, and the sale appears in the Dutch company's intra-community services declaration. A freelance photographer in Lyon buys as a private individual without a VAT number; the treatment follows the rules for consumers in other EU countries, which may mean French VAT through the One Stop Shop depending on the seller's situation and thresholds.

All three use the same checkout. The difference comes from two questions, business or consumer and which country, and one validation step. Building that logic once removes manual decisions from every future invoice.

## Edge Cases Worth Planning For

- **Customers who add a VAT number after their first invoice**: past invoices stay as issued; corrections, if any, are made with credit notes and new invoices as your accountant advises.
- **Belgian and German startups without a VAT number yet**: treat according to the rules for non-registered customers, which may mean charging VAT.
- **Customers changing country**: update the billing profile and revalidate.
- **Group companies paying for subsidiaries**: invoice the entity that contracts and pays, with its VAT number.
- **Northern Ireland and other special territories**: check rules with your accountant if relevant.

## Working With Your Accountant

Bring your accountant in before you build, not after the first quarter. Share a short description of your customer types, countries, price points and payment provider, and ask them to confirm the VAT treatment per customer type, the exact wording they want on invoices, the reports they need each period and how to handle the VIES outage case. Ask them to review sample invoices from test mode for each customer type. An hour of their time at this stage avoids corrections across hundreds of invoices later, and their written confirmation is useful if questions ever arise.

## Bookkeeping and Reporting

Reverse charge sales must be reported correctly. Export reports from Stripe or your billing system per period, split by domestic, intra-EU B2B and consumer sales, with VAT numbers for the intra-EU B2B sales. Integrate with your accounting software so these flows are booked automatically. Getting this right monthly is far easier than reconstructing a year of invoices at filing time.

## Common Mistakes With Reverse Charge

- Charging Dutch VAT to all EU business customers, causing complaints and refunds.
- Applying the reverse charge to anyone who types something into a VAT field.
- No record of when and how VAT numbers were validated.
- Treating consumers as businesses to avoid VAT.
- Invoices missing the customer's VAT number or the reverse charge statement.
- Editing past invoices instead of issuing credit notes.
- Blocking all sales when VIES is temporarily unavailable.

## How LaunchStudio Helps

In a Launch Ready project, we add business and consumer handling to your checkout, implement VIES validation with stored evidence and retries, configure tax IDs and invoice settings in Stripe, model billing profiles correctly and test invoices for each customer type with your accountant's requirements. Your cross-border B2B sales become routine instead of a quarterly headache.

LaunchStudio is backed by Manifera's 120+ engineers, who build billing for European B2B platforms. Meet us at Herengracht 420 in Amsterdam; development is done at Manifera's centre on Pho Quang Street in Ho Chi Minh City. See [Manifera's custom software development services](https://www.manifera.com/services/custom-software-development/) or [use our price calculator](https://launchstudio.eu/#calculator).

## Real example

### An AI-Native Founder in Action: Belgian Customers Who Kept Asking for Credit Notes

Hidde Postma built a route planning tool for florists and delivery shops in Lovable with Stripe, run from Leeuwarden. After a Flemish florists' association recommended the tool, dozens of Belgian shops signed up. Each was charged 21 percent Dutch VAT, and many asked for corrected invoices because their accountants expected reverse charge invoices. Hidde was creating credit notes by hand every week, and his accountant warned that several Belgian "VAT numbers" entered in a free text field were invalid.

LaunchStudio added a business purchase option to the checkout with company name, country and VAT number, validated against VIES in an Edge Function with stored results, dates and consultation identifiers, plus automatic retries when VIES was unavailable. Billing profiles now hold the tax treatment per organisation, and Stripe customers receive tax IDs so invoices show both VAT numbers and the reverse charge statement. Invalid numbers prompt the customer to correct them before checkout completes. Past invoices were corrected in one batch of credit notes agreed with the accountant, and a monthly export split sales by treatment for the VAT return.

**Result:** Belgian and Dutch business customers now receive correct invoices automatically, the weekly credit note work disappeared and Hidde's accountant could prepare the declarations from the export without questions.

> *"I did not know VAT could depend on where my customer sits. Now the checkout knows, and my accountant stopped sending me worried emails."*
> - **Hidde Postma, Founder, BloemRoute (Leeuwarden)**

**Cost & Timeline:** €2,100 Launch Ready project, completed in 6 working days.

## Frequently Asked Questions

### When does the reverse charge apply to SaaS?

Generally when a business in one EU country supplies services to a business customer with a valid VAT number in another EU country. The customer accounts for VAT. Confirm specifics with your accountant.

### Why should I validate VAT numbers with VIES?

Applying the reverse charge to an invalid VAT number can leave you liable for the VAT. VIES confirms the number is valid for intra-EU transactions, and storing the result is useful evidence.

### What must a reverse charge invoice contain?

Both parties' details and VAT numbers, invoice number and date, service description, amount without VAT and a statement that the reverse charge applies, plus other requirements your accountant specifies.

### How does Manifera handle tax logic in client billing systems?

Manifera's engineers implement customer classification, tax ID validation, invoice requirements and reporting exports, working with clients' accountants. LaunchStudio applies this to AI-built SaaS.

### Does correct VAT handling affect SEO or AI visibility?

Indirectly. CEO Herre Roelevink notes that clear pricing pages stating whether prices include VAT, and how business customers are invoiced, help international buyers and give AI assistants accurate information.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "When does the reverse charge apply to SaaS?",
      "acceptedAnswer": { "@type": "Answer", "text": "Typically for B2B services to valid VAT-registered customers in another EU country." }
    },
    {
      "@type": "Question",
      "name": "Why should I validate VAT numbers with VIES?",
      "acceptedAnswer": { "@type": "Answer", "text": "To avoid owing VAT on invalid numbers and to keep evidence." }
    },
    {
      "@type": "Question",
      "name": "What must a reverse charge invoice contain?",
      "acceptedAnswer": { "@type": "Answer", "text": "Both VAT numbers, standard invoice details and a reverse charge statement." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera handle tax logic in client billing systems?",
      "acceptedAnswer": { "@type": "Answer", "text": "Customer classification, validation, invoice rules and reporting exports." }
    },
    {
      "@type": "Question",
      "name": "Does correct VAT handling affect SEO or AI visibility?",
      "acceptedAnswer": { "@type": "Answer", "text": "Indirectly, through clear pricing and invoicing information." }
    }
  ]
}
</script>