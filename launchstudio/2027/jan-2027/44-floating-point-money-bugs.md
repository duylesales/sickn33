---
Title: "Floating Point Money Bugs: Storing Prices and VAT Correctly in AI-Built Apps"
Keywords: floating point money bugs, store money in cents, postgres numeric for money, vat rounding per line, javascript decimal currency, LaunchStudio, Manifera
Buyer Stage: Awareness
Target Persona: Technical Solo Founder / Indie Hacker
---

# Floating Point Money Bugs: Storing Prices and VAT Correctly in AI-Built Apps

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Floating Point Money Bugs: Storing Prices and VAT Correctly in AI-Built Apps",
  "description": "Why AI-generated apps often get money wrong by a cent or more: floating point arithmetic in JavaScript and databases, storing amounts as integers in minor units or exact decimals, rounding rules for VAT per line or per invoice, prices including and excluding VAT, discounts, quantities and currency conversion, consistency with payment providers and accounting, and how to test and migrate existing data.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-22",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/floating-point-money-bugs" },
  "citation": [
    { "@type": "CreativeWork", "name": "PostgreSQL Documentation: Numeric Types", "url": "https://www.postgresql.org/docs/current/datatype-numeric.html" },
    { "@type": "CreativeWork", "name": "Stripe Docs: Supported currencies and minor units", "url": "https://docs.stripe.com/currencies" },
    { "@type": "CreativeWork", "name": "MDN: Number (JavaScript)", "url": "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number" }
  ]
}
</script>

Open your browser's console and type `0.1 + 0.2`. The answer is `0.30000000000000004`. That tiny error is harmless in a game and a real problem in an invoice. AI-generated webshops and SaaS billing code regularly store prices as floating point numbers, multiply them by quantities, apply percentages and round somewhere along the way, or nowhere. The result is totals that differ by a cent from the payment provider, VAT amounts that do not match the accountant's calculation and refunds that leave odd remainders. Floating point money bugs are small, constant and corrosive to trust.

This guide explains why they happen and how to design money handling that is exact, consistent and easy to audit.

## Key Takeaways

- **Binary floating point cannot represent most decimal amounts exactly**, so arithmetic accumulates tiny errors.
- **Store money as integers in minor units** (cents) or as exact decimals in the database, never as floats.
- **Round deliberately**, at defined points, with one rounding rule used everywhere.
- **Decide how VAT is calculated**: per line or per total, from net or from gross, and apply it consistently.
- **Match your payment provider and accounting** so totals agree to the cent.
- **Test edge cases**: odd quantities, percentage discounts, refunds and mixed VAT rates.

## Why Floats Get Money Wrong

JavaScript numbers are IEEE 754 double-precision floating point values, as MDN's documentation on the Number type explains. They represent numbers in binary, and many decimal fractions, such as 0.1, have no exact binary representation. Each operation rounds to the nearest representable value. Usually the error is invisible, but it surfaces:

- When adding many amounts, such as summing 300 order lines.
- When comparing values, such as checking whether a payment equals the order total.
- When rounding a value that sits just below or above a half cent, such as 2.675 becoming 2.67 instead of 2.68.
- When converting to strings for display, showing `€19.989999999999998`.

The same applies in databases if you use floating point column types such as `real` or `double precision` for money.

## Two Correct Ways to Store Money

**Integers in minor units.** Store €19.99 as `1999` cents in an integer column. Arithmetic on integers is exact. Payment providers commonly work this way: Stripe's documentation on currencies explains that amounts are provided in the currency's smallest unit, such as cents for euros, and notes currencies with zero or three decimal places.

**Exact decimals.** PostgreSQL's `numeric` type stores decimal numbers exactly, and its documentation recommends it for monetary amounts and other quantities where exactness is required. Store €19.99 as `19.99` in a `numeric(12,2)` column, or with more decimals for unit prices that need them.

Both work. Integers in cents are simplest to handle in JavaScript; `numeric` is convenient for reporting in SQL. Pick one convention per field and document it. Avoid PostgreSQL's `money` type, whose formatting depends on locale settings and which is awkward for multi-currency use.

## Handling Money in JavaScript and TypeScript

If you store cents as integers, keep them as integers in your code and only convert to euros for display. For calculations involving percentages or division, such as VAT or discounts, either:

- Do the calculation in integers with explicit rounding, for example `Math.round(netCents * 21 / 100)` with a defined rule for halves, or
- Use a decimal arithmetic library designed for money, which avoids binary rounding errors.

For display, use `Intl.NumberFormat` with the right locale and currency, so `1999` cents becomes "€ 19,99" in Dutch formatting and "€19.99" in English.

Never compare money values with floating point equality.

## Rounding: Decide Once, Apply Everywhere

Rounding is a business rule, not a technical detail. Decide:

- **When to round**: per unit price, per line, per invoice, per VAT rate.
- **How to round**: commonly half-up to the nearest cent for invoices, sometimes half-even in financial systems. Be consistent.
- **Where to round**: in one shared function used by checkout, invoices, refunds, exports and reports.

The most common inconsistency in AI-built apps is that the checkout rounds one way, the invoice another and the payment provider a third, so totals differ by a cent.

## VAT: Per Line or Per Invoice?

Two common approaches:

| Approach | How it works | Effect |
| --- | --- | --- |
| VAT per line | Calculate and round VAT for each line, then sum | Line totals add up exactly to the invoice total |
| VAT per rate total | Sum net amounts per VAT rate, then calculate and round VAT once per rate | VAT per rate is exact; line VAT may not sum perfectly |

Both are used in practice. The important thing is to agree on one method with your accountant and apply it identically in checkout, invoice generation, accounting exports and refunds. Mixing methods between systems is where the one-cent differences come from.

## Prices Including or Excluding VAT

Consumer prices in the EU are shown including VAT; business prices often excluding VAT. If you store a consumer price of €24.99 including 21% VAT and calculate the net amount by dividing by 1.21, you get €20.6528..., which must be rounded, and recalculating VAT from the rounded net may not give back exactly €24.99.

Decide which amount is the source of truth for each price:

- For consumer products, store the **gross price** as the source and derive VAT and net with a defined rule, so the customer always pays exactly the advertised price.
- For business products, store the **net price** as the source and add VAT.

Mixing both in one catalogue is possible, but each product must clearly indicate which is authoritative.

## Discounts, Quantities and Unit Prices

Percentage discounts create fractions of cents. A 15% discount on €19.99 is €2.9985. Decide whether discounts are rounded per unit, per line or per order, and whether they apply before or after VAT for consumer prices. For B2B products with small unit prices, such as screws at €0.037 each, store unit prices with more decimals and round only the line total.

## Currency Conversion

If you sell in multiple currencies, store the amount in the currency charged, the currency code and, if relevant, the exchange rate and its source and time. Do not store converted amounts as floats. Reports in your base currency should use the recorded rate, not today's rate.

## Refunds and Credit Notes

Refunds must mirror the original calculation. A partial refund of one line out of three should credit exactly that line's net and VAT as originally calculated, not a recalculation that could differ by a cent. Store line-level amounts at the time of sale so refunds and credit notes can reference them.

## Matching Your Payment Provider

The amount you send to your payment provider is what the customer pays. Calculate it once, on the server, using your rounding rules, store it with the order and send that exact integer amount. Do not let the browser calculate totals, and do not recalculate after the fact. When the provider's webhook confirms payment, compare the received amount with the stored order total exactly.

## Reports and Dashboards

Revenue dashboards are often built separately from checkout code, sometimes by a different prompt, and they recalculate totals from raw data with their own logic. That is how a dashboard shows €12,431.07 in revenue while the accountant reports €12,430.98. Build reports on the stored, rounded amounts from orders and invoices, not on recalculated values, and use the same money module for any aggregation that needs rounding. When numbers in a dashboard and in the books disagree, people stop trusting both.

## Prices in Structured Data and Feeds

If you publish product prices in structured data for search engines, or in feeds for comparison sites and marketplaces, generate them from the same source as your checkout. A price feed that rounds differently, or shows a net price where the page shows gross, can lead to listing warnings or customer complaints about price differences. One source, one format, everywhere.

## Testing Money Logic

Add tests that cover:

- Sums of many lines with prices like €0.10, €0.20 and €0.30.
- Unit prices with three or four decimals times odd quantities.
- 9% and 21% VAT on the same order.
- Percentage discounts on odd prices.
- Partial and full refunds.
- Totals compared with what the payment provider received.
- Display formatting in Dutch and English locales.

These tests are quick to write and prevent a category of bugs that otherwise surfaces only in accounting.

## Migrating Existing Float Data

If your database already stores money as floats:

1. Add new integer or numeric columns.
2. Convert existing values with explicit rounding to cents, and log any values that were not clean cents.
3. Update code to write and read the new columns.
4. Compare historical totals with payment provider records and investigate differences.
5. Remove the old columns once everything uses the new ones.

Do this in a staging environment first, and agree with your accountant how to handle historical cent differences.

## Quantities and Units Are Money Too

Weights, volumes and hours often multiply into prices: 2.35 kg of cheese, 7.5 hours of consulting, 0.75 m of fabric. Store quantities with a defined precision as well, and decide how fractional quantities are rounded before pricing. A rate of €65 per hour times 7.33 hours should produce the same line total on the timesheet, the invoice and the payment.

## Project Rules for Your AI Tool

Add rules such as: "Money is stored as integer cents. Never use floating point for money. All price calculations happen on the server in the shared money module. VAT uses the agreed rounding method." AI tools follow such rules reliably once they are in the project instructions.

## How LaunchStudio Helps

In a Launch Ready project, we audit how your app stores and calculates money, migrate float columns to integer cents or numeric, create one shared money module for prices, discounts and VAT with your accountant's rounding rules, move calculations to the server, align amounts with your payment provider and add tests for the edge cases above.

LaunchStudio is powered by Manifera, a software development company with 11+ years of experience building commerce and invoicing systems for European businesses. Meet us at Herengracht 420 in Amsterdam; engineering happens at Manifera's development centre on Pho Quang Street in Ho Chi Minh City. See Manifera's [portfolio](https://www.manifera.com/portfolio/) or [send us your project](https://launchstudio.eu/#contact).

## Real example

### An AI-Native Founder in Action: A Spare-Parts Shop That Was Always One Cent Off

Lars Nieuwland runs a B2B webshop in Almere for spare parts for industrial cleaning machines, built with v0 and Cursor on Next.js, Supabase and Mollie. Customers are maintenance companies ordering dozens of small parts per order, some with unit prices below ten cents. Prices were stored as `double precision`, calculated in the browser and sent to a server function that created the Mollie payment.

The accountant noticed that about one in eight orders differed by one or two cents between the Mollie payment, the invoice and the accounting export. Several customers' finance departments rejected invoices because line totals did not add up to the invoice total. A partial refund once left a remainder of €0.01 that nobody could explain.

LaunchStudio migrated all money columns to integer cents, with unit prices stored in tenths of a cent for the cheapest parts, and logged the few historical values that did not convert cleanly. All calculations moved to a shared server-side money module: line totals rounded per line, VAT calculated per rate total with half-up rounding as agreed with the accountant, and invoice totals derived from those values. The exact integer amount is sent to Mollie, stored with the order and compared with the webhook amount. Refunds and credit notes reuse stored line amounts. Tests cover hundreds of combinations of quantities, unit prices and VAT rates, and Cursor project rules forbid floating point money.

**Result:** Payment amounts, invoices and accounting exports now match to the cent on every order. The two customers whose finance departments had rejected invoices resumed normal ordering, and the accountant's quarterly reconciliation became a formality.

> *"One cent sounds trivial until a customer's accounts payable team rejects your invoice because the lines don't add up. Now every number is calculated once, in one place, and it's the same everywhere."*
> - **Lars Nieuwland, Founder, Reinigingsonderdelen.nl (Almere)**

**Cost & Timeline:** €1,600 Launch Ready project, completed in 5 working days.

## Frequently Asked Questions

### Why does my app show amounts like €19.989999?

Because the amount is stored or calculated as a binary floating point number, which cannot represent most decimal values exactly. Store money as integer cents or exact decimals and format it only for display.

### Should I store money in cents or as decimals?

Both are correct if used consistently. Integer cents are simple in JavaScript and match how payment providers like Stripe handle amounts. PostgreSQL's numeric type is exact and convenient for SQL reporting. Avoid floating point types.

### Should VAT be rounded per line or per invoice?

Both methods are used in practice. Agree on one with your accountant and apply it identically in checkout, invoices, exports and refunds. Inconsistency between systems causes the typical one-cent differences.

### How does Manifera handle money in client systems?

Manifera's engineers centralise money logic in one module with exact types, explicit rounding and tests, and keep amounts consistent across payment, invoicing and accounting. LaunchStudio applies this to founders' apps.

### Can pricing errors affect trust and visibility?

Yes. Prices that differ between page, checkout and invoice confuse customers and can trigger complaints and consumer protection issues. CEO Herre Roelevink recommends that displayed prices, structured data on product pages and invoices always match, which also helps search engines and AI answer engines show your prices correctly.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Why does my app show amounts like €19.989999?",
      "acceptedAnswer": { "@type": "Answer", "text": "Floating point cannot represent most decimals exactly; store cents or exact decimals." }
    },
    {
      "@type": "Question",
      "name": "Should I store money in cents or as decimals?",
      "acceptedAnswer": { "@type": "Answer", "text": "Either, consistently; avoid floating point types." }
    },
    {
      "@type": "Question",
      "name": "Should VAT be rounded per line or per invoice?",
      "acceptedAnswer": { "@type": "Answer", "text": "Agree one method with your accountant and apply it everywhere." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera handle money in client systems?",
      "acceptedAnswer": { "@type": "Answer", "text": "One money module with exact types, explicit rounding and tests." }
    },
    {
      "@type": "Question",
      "name": "Can pricing errors affect trust and visibility?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes; keep displayed prices, structured data and invoices identical." }
    }
  ]
}
</script>
