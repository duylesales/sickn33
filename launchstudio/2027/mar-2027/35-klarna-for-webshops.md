---
Title: "Klarna for Webshops: Adding Buy Now, Pay Later to an AI-Built Store"
Keywords: klarna for webshops, klarna stripe integration, buy now pay later netherlands, klarna mollie webshop, pay in 3 klarna, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: AI-Native Founder (Non-Technical)
---

# Klarna for Webshops: Adding Buy Now, Pay Later to an AI-Built Store

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Klarna for Webshops: Adding Buy Now, Pay Later to an AI-Built Store",
  "description": "What founders need to know about Klarna for webshops built with Lovable, Bolt, v0 or Cursor: Klarna's payment options, limits in the Netherlands, fees through Stripe or Mollie, refunds and captures, marketing rules, the EU Consumer Credit Directive and how to integrate it without breaking orders.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-03-18",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/klarna-for-webshops" },
  "citation": [
    { "@type": "CreativeWork", "name": "Stripe Docs: Klarna payments", "url": "https://docs.stripe.com/payments/klarna" },
    { "@type": "CreativeWork", "name": "Mollie: Klarna payments", "url": "https://www.mollie.com/payments/klarna" },
    { "@type": "CreativeWork", "name": "Klarna Docs", "url": "https://docs.klarna.com/" },
    { "@type": "CreativeWork", "name": "Directive (EU) 2023/2225 on credit agreements for consumers", "url": "https://eur-lex.europa.eu/eli/dir/2023/2225/oj" },
    { "@type": "CreativeWork", "name": "Stripe Pricing (Netherlands)", "url": "https://stripe.com/en-nl/pricing" }
  ]
}
</script>

Klarna for webshops is one of the most requested payment additions among founders who sell physical products online. Customers in the Netherlands, Germany, Belgium and the Nordics know Klarna well, and many prefer to receive an order before paying or to split a larger purchase into instalments. For the shop owner, Klarna can increase conversion on higher-value items, while you receive the purchase amount upfront and Klarna handles collecting from the customer. The catch is that Klarna is more expensive than iDEAL or cards, has its own rules about where and how it can be offered and brings extra order-handling questions, such as captures, refunds and returns.

This guide explains how Klarna works for a webshop built with Lovable, Bolt, v0 or Cursor, how to add it through Stripe or Mollie and what to check before you switch it on.

## Key Takeaways

- **Klarna offers several options**, such as pay now, pay later in 30 days, pay in three instalments and longer financing, depending on country, amount and use case.
- **You receive the purchase amount after fees** without waiting for the customer to repay Klarna.
- **Fees are higher than iDEAL or cards**, so Klarna makes most sense for higher-value orders where it lifts conversion.
- **Integrate through your existing payment provider**, such as Stripe or Mollie, rather than a separate Klarna contract, unless you have specific needs.
- **Handle orders through webhooks and captures** correctly, and connect refunds to your returns process.
- **Follow Klarna's marketing rules** and keep an eye on the EU Consumer Credit Directive, which applies to many buy-now-pay-later products from 20 November 2026.

## How Klarna Works for the Merchant

From the shop's point of view, Klarna is a payment method like iDEAL or cards. The customer chooses Klarna at checkout, is redirected to Klarna or sees a Klarna widget, chooses how to pay and is approved or declined by Klarna. If approved, the payment succeeds and you ship the order.

Stripe's documentation summarises the key point: no matter which option your customer chooses, you receive the purchase amount after fees without waiting for the customer to repay Klarna, and the customer pays Klarna directly. Klarna carries the credit risk of the customer not paying. Mollie describes it the same way: you receive full payment upfront while Klarna manages instalments and credit risk.

## Klarna's Payment Options

Stripe's Klarna documentation lists the options that may be available, depending on the customer's location, currency, amount and use case:

| Option | How the customer pays | Notes from Stripe's documentation |
| --- | --- | --- |
| Pay in full | Immediately, with a linked card, bank debit or bank transfer | Behaves like a direct payment for the customer |
| Pay later | In a single payment after 30 days | For one-time payments |
| Pay in 3 | Three or four interest-free instalments | Klarna may occasionally charge more in the first instalment based on credit factors |
| Financing | Over a longer term, up to 36 months, possibly with interest | Approval depends on creditworthiness; minimum amounts apply per term |

Klarna can change which options are available and the transaction limits. Stripe's documentation lists, for the Netherlands, ranges such as EUR 0 to EUR 2,500 for some options and EUR 1 to EUR 5,000 for others at the time of writing. Check the current table for your countries before designing your checkout around a particular option.

## What Klarna Costs

Klarna is priced per transaction and is generally more expensive than iDEAL or EEA cards. Two examples from public pricing pages at the time of writing:

- **Mollie** lists Klarna for the Netherlands and Belgium at 2.99% + €0.45 per transaction.
- **Stripe** publishes Klarna pricing on its pricing pages per country; for comparison, Stripe lists iDEAL at €0.29 and standard EEA cards at 1.5% + €0.25 in the Netherlands.

On a €40 order, Klarna through Mollie would cost about €1.65, compared with €0.29 for iDEAL through Stripe. On a €400 order, Klarna would cost about €12.41. That difference is why many shops enable Klarna mainly for orders above a certain value, or accept the cost because it raises conversion on expensive items. Always check current pricing for your provider and country.

## Integrating Klarna Through Stripe

If your AI-built shop already uses Stripe, adding Klarna is mostly configuration:

1. **Enable Klarna** in your Stripe Dashboard payment method settings.
2. **Use dynamic payment methods** with Stripe Checkout or the Payment Element, so Klarna appears automatically where eligible. Remove any hard-coded `payment_method_types: ['card']` the AI tool may have added.
3. **Provide accurate order data.** Klarna uses customer and order details in its approval decision, so pass the billing address, email and, where possible, line items.
4. **Fulfil orders from webhooks**, such as `payment_intent.succeeded` or `checkout.session.completed`, never from the browser redirect. Klarna involves a redirect, and customers frequently close tabs before returning.
5. **Check eligibility rules.** Stripe notes that you must check Klarna's prohibited business categories and additional requirements before accepting Klarna payments.

## Integrating Klarna Through Mollie

Mollie is popular among Dutch webshops and supports Klarna's options, including pay now, pay later, pay in 3 and financing. The integration pattern is similar: enable Klarna in your Mollie dashboard, create payments through Mollie's API with order details, redirect the customer and process the result through Mollie's webhook, fetching the payment status from the API rather than trusting the redirect.

Whichever provider you use, keep the integration on your server. AI-generated code that creates payments directly from the browser with secret keys is a security problem regardless of the payment method.

## Captures, Shipping and Refunds

With some integrations you authorise a Klarna payment at checkout and capture it when you ship, which matches Klarna's model of billing the customer for what is actually delivered. Stripe's documentation lists support for manual capture, partial capture and other authorisation features for Klarna.

Practical guidance:

- **Simple shops** can capture immediately at checkout and handle returns with refunds.
- **Shops with stock uncertainty or split shipments** benefit from manual or partial capture, so customers are only charged for items actually shipped. Remember that authorisations expire, so capture within the allowed window.
- **Refunds** can be issued for Klarna charges up to 180 days after the payment completes, according to Stripe, and usually take five to seven business days to process. Partial refunds are supported.

Connect refunds to your returns process. When a customer returns an item, issue the refund promptly so Klarna stops collecting the corresponding amount. Delays here lead to frustrated customers and disputes.

## Marketing Rules

Stripe's documentation reminds merchants that, if you promote Klarna on your website, you must follow Klarna's marketing rules. That includes using approved logos and wording and avoiding misleading claims about credit. Phrases such as "free credit" or "buy now, pay never" attract regulatory attention.

Use Klarna's official on-site messaging components where possible, which show accurate instalment amounts for the product price. AI-generated banners with invented instalment amounts or outdated terms can mislead customers and breach the rules.

## The EU Consumer Credit Directive

Directive (EU) 2023/2225 on credit agreements for consumers replaces the earlier Consumer Credit Directive and brings many buy-now-pay-later and small, interest-free credit products into the scope of consumer credit rules. Member States had to transpose it into national law by 20 November 2025, with the rules applying from 20 November 2026.

Most obligations, such as creditworthiness assessments and pre-contractual information, fall on the credit provider, which is Klarna rather than your shop. As a merchant, the main practical points are to present Klarna accurately, use Klarna's approved messaging and avoid advertising that encourages customers to take on credit carelessly. If you build your own instalment scheme, rather than using Klarna, the rules may apply to you directly; get legal advice before doing so.

## When Klarna Makes Sense, and When It Does Not

Klarna tends to make sense for:

- Fashion, furniture, electronics and other higher-value consumer goods.
- Shops selling to Germany, the Nordics and other markets where Klarna is common.
- Products where customers like to try before paying, such as clothing with free returns.

It makes less sense for:

- Low-value orders, where the fee is large relative to the margin.
- B2B sales; Klarna's consumer options are aimed at private customers.
- Digital products and subscriptions where Klarna's terms or your provider's support is limited, although Stripe lists support for some subscription use cases by country.
- Businesses in prohibited categories.

Measure the effect: track conversion and average order value before and after enabling Klarna, and the share of orders paid with it.

## Customer Experience Details That Matter

Small details decide whether Klarna helps or confuses customers:

- **Show Klarna as an option early**, for example on product pages with accurate instalment messaging, rather than surprising customers only at the last step.
- **Keep the order confirmation clear.** Customers paying later should see that the order is confirmed and that Klarna will contact them about payment.
- **Align delivery and payment timing.** If Pay later gives customers 30 days, slow shipping eats into that period and causes support questions.
- **Train support** on common questions: who to contact about a Klarna payment, how returns affect the amount owed and what happens if an order is cancelled.
- **Check declined payments.** Klarna may decline some customers. Make sure your checkout lets them choose another method without losing their cart.

## A Launch Checklist for Klarna

Before switching Klarna on for all customers, run through this list:

1. Confirm your business category is allowed and your provider has approved Klarna on your account.
2. Place test orders in sandbox or test mode for each Klarna option available in your main countries.
3. Close the browser tab right after approving a test payment and confirm the order still appears through the webhook.
4. Ship a partial order and check that capture or refund amounts are correct.
5. Return an item and confirm the refund reaches Klarna and the customer's balance updates.
6. Check order confirmation emails, invoices and VAT lines for Klarna orders.
7. Review product pages and banners for accurate, approved Klarna messaging.
8. Set up a weekly report of Klarna share, fees and average order value, so you can judge whether it pays off.

Most problems appear in steps 3 to 5, which are exactly the steps an AI tool's quick integration skips.

## Common Mistakes With Klarna for Webshops

- Fulfilling orders on the browser redirect instead of webhooks.
- Hard-coding payment methods so Klarna never appears.
- Showing custom instalment messages with incorrect amounts.
- Forgetting to refund promptly when items are returned.
- Letting authorisations expire before capture.
- Enabling Klarna on very low-value products where the fee wipes out the margin.

## How LaunchStudio Helps

LaunchStudio adds Klarna to your existing Stripe or Mollie checkout, fixes order fulfilment to run on verified webhooks, sets up capture and refund flows that match your shipping and returns process, adds Klarna's official messaging and checks the costs against your order values. Your Lovable, Bolt or v0 webshop gets buy-now-pay-later without broken orders.

LaunchStudio is powered by Manifera, whose 120+ engineers build e-commerce and payment systems for clients in Europe and Asia. Manifera's Southeast Asia office on Tras Street in Singapore and its development centre in Ho Chi Minh City support the team behind LaunchStudio. Learn more about [Manifera's custom software development](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call with LaunchStudio](https://launchstudio.eu/en/).

## Example Scenario

### An AI-Native Founder in Action: Klarna Orders That Never Shipped

*Illustrative scenario: a composite of issues LaunchStudio commonly finds in projects like this, not a specific client.*

A founder in Tilburg sells design furniture through a webshop built with Bolt and Stripe. After enabling Klarna, sales rise, but several customers complain that their orders never shipped even though Klarna confirmed the purchase.

The review shows that orders are created only when the customer returns to the success page. With Klarna's redirect flow, some customers close the tab after approving, so the shop never records the order. Returns are refunded manually weeks later, and the product pages show a home-made "pay in 3 × €X" badge that does not match Klarna's actual terms.

The fix creates orders from Stripe webhooks, adds idempotent handling for duplicate events, switches to manual capture on shipment for multi-item orders, connects the returns form to automatic partial refunds and replaces the custom badge with Klarna's official messaging.

**Result:** every approved Klarna payment becomes an order, returns are refunded quickly and the shop's messaging matches Klarna's terms.

**Cost & Timeline:** within the Launch Ready range (from €800 to €3,500, fixed price), typically one to two weeks.

## Frequently Asked Questions

### (Scenario: a Dutch fashion webshop) How does Klarna work for the shop owner?

Customers choose Klarna at checkout and pay Klarna directly. You receive the purchase amount after fees without waiting for the customer's repayments, and Klarna carries the credit risk.

### (Scenario: comparing payment costs) Is Klarna more expensive than iDEAL?

Yes, usually much more. Mollie, for example, lists 2.99% + €0.45 for Klarna in the Netherlands, while iDEAL costs a small fixed fee. Klarna fits higher-value orders best.

### (Scenario: a shop already using Stripe) Do I need a separate Klarna contract?

Usually not. Stripe and Mollie let you enable Klarna as a payment method within your existing account, subject to Klarna's eligibility rules.

### (Scenario: scaling an e-commerce business) How does Manifera build e-commerce payment flows?

Manifera's engineers build server-side payment flows with webhook-based fulfilment, captures, refunds and monitoring. LaunchStudio applies this to AI-built webshops.

### (Scenario: worried about new credit rules) Does the EU Consumer Credit Directive affect my shop?

Directive 2023/2225 applies to many buy-now-pay-later products from 20 November 2026. Most obligations fall on Klarna as the credit provider, but you should present Klarna accurately using approved messaging.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "How does Klarna work for the shop owner?",
      "acceptedAnswer": { "@type": "Answer", "text": "You receive the amount after fees upfront; the customer pays Klarna, which carries the credit risk." }
    },
    {
      "@type": "Question",
      "name": "Is Klarna more expensive than iDEAL?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, usually much more, so it fits higher-value orders best." }
    },
    {
      "@type": "Question",
      "name": "Do I need a separate Klarna contract?",
      "acceptedAnswer": { "@type": "Answer", "text": "Usually not; enable it through Stripe or Mollie." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera build e-commerce payment flows?",
      "acceptedAnswer": { "@type": "Answer", "text": "Server-side flows with webhook fulfilment, captures, refunds and monitoring." }
    },
    {
      "@type": "Question",
      "name": "Does the EU Consumer Credit Directive affect my shop?",
      "acceptedAnswer": { "@type": "Answer", "text": "It applies to many BNPL products from 20 November 2026; obligations mainly fall on Klarna." }
    }
  ]
}
</script>
