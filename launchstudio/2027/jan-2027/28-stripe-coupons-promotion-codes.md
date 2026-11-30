---
Title: "Stripe Coupons and Promotion Codes: Running Discounts Without Revenue Leaks"
Keywords: stripe coupons and promotion codes, stripe promotion codes, stripe coupon duration forever, discount code abuse saas, stripe checkout allow promotion codes, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: AI-Native Founder (Non-Technical)
---

# Stripe Coupons and Promotion Codes: Running Discounts Without Revenue Leaks

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Stripe Coupons and Promotion Codes: Running Discounts Without Revenue Leaks",
  "description": "A practical guide to discounts in AI-built SaaS products using Stripe: the difference between coupons and promotion codes, durations and why 'forever' is dangerous, restrictions such as first-time customers, expiry and redemption limits, why discounts must never be calculated in the browser, abuse through multiple accounts and leaked codes, VAT and invoices, reporting and a checklist before launching a campaign.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-14",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/stripe-coupons-promotion-codes" },
  "citation": [
    { "@type": "CreativeWork", "name": "Stripe Docs: Coupons and promotion codes for subscriptions", "url": "https://docs.stripe.com/billing/subscriptions/coupons" },
    { "@type": "CreativeWork", "name": "Stripe Docs: Add discounts to Checkout", "url": "https://docs.stripe.com/payments/checkout/discounts" },
    { "@type": "CreativeWork", "name": "Stripe API Reference: Promotion Codes", "url": "https://docs.stripe.com/api/promotion_codes" }
  ]
}
</script>

"Can we do a launch discount?" is one of the first marketing requests in any SaaS. In a Lovable or Bolt app, the AI adds a discount field to the checkout in a few minutes. Weeks later, the founder notices that a code meant for the first 50 newsletter subscribers has been used 600 times, that some customers have paid nothing since March, or that the discount was applied in the browser and anyone could change it. Stripe coupons and promotion codes are powerful tools, but only if you use the controls Stripe provides and keep discount logic out of reach of users.

This guide explains how discounts work in Stripe, the mistakes that leak revenue and how to set up campaigns safely.

## Key Takeaways

- **Coupons define the discount; promotion codes are the customer-facing codes** that apply a coupon, with their own restrictions.
- **Duration matters**: "once", "repeating" for a number of months, or "forever". Forever coupons on subscriptions are a common, expensive mistake.
- **Use restrictions**: first-time customers only, expiry dates, maximum redemptions, minimum amounts and specific customers.
- **Never calculate discounts in the browser.** Let Stripe or your server apply them.
- **Expect codes to leak** to coupon websites and plan limits accordingly.
- **Track discounted revenue** separately so you know what campaigns really cost.

## Coupons Versus Promotion Codes

Stripe separates the discount from the code. As Stripe's documentation on coupons and promotion codes explains:

- A **coupon** describes the discount itself: a percentage or fixed amount, the currency for fixed amounts, and how long it lasts on a subscription.
- A **promotion code** is a customer-facing code, such as `LAUNCH25`, that points to a coupon. Promotion codes can have their own restrictions, such as an expiry date, a maximum number of redemptions, a requirement that the customer is new or that the order exceeds a minimum amount, and they can be limited to specific customers.

One coupon can have many promotion codes. For example, a 20% coupon can be shared through `PARTNER-ANNA`, `PARTNER-BOB` and `NEWSLETTER20`, each with its own limits and tracking.

## Duration: Once, Repeating or Forever

For subscriptions, the coupon's duration decides how long the discount applies:

| Duration | Effect | Typical use |
| --- | --- | --- |
| Once | Applies to the first invoice only | Launch offers, first-month discounts |
| Repeating | Applies for a set number of months | "50% off for three months" |
| Forever | Applies to every invoice as long as the subscription exists | Lifetime deals, grandfathered pricing |

"Forever" is the setting that silently destroys revenue. A 100% forever coupon created for testing, or a 50% forever coupon created for "early adopters" without a limit, keeps discounting every invoice for years. Use forever deliberately, document who has it and why, and review it every quarter.

## Restrictions Stripe Already Offers

Many discount problems in AI-built apps come from not using the restrictions that exist:

- **First-time transaction only**: prevents existing customers from using acquisition offers.
- **Expiry date**: campaigns end when they should.
- **Maximum redemptions**: caps the total number of uses of a code.
- **Minimum amount**: discounts only for orders above a threshold.
- **Customer-specific codes**: a code that only one customer can use, ideal for retention offers and support gestures.
- **Product restrictions on the coupon**: discounts that apply only to specific products or plans.

Stripe's API reference for promotion codes lists these options. Set them every time you create a code, even for "quick" campaigns.

## The Biggest Mistake: Discounts Calculated in the Browser

The most dangerous pattern we see in generated code is a discount calculated in the frontend: the app checks the code against a list in the JavaScript, reduces the price and sends the reduced amount to the server or payment provider. Anyone can open developer tools, read the list of codes, or change the amount before it is sent.

The safe patterns are:

- **Let Stripe apply the discount.** With Stripe Checkout, enabling promotion codes lets customers enter them on Stripe's own page, and Stripe validates and applies them. Stripe's documentation on adding discounts to Checkout explains the options.
- **Or validate on your server.** If you use your own checkout, send the code to your backend, which looks it up through Stripe's API, checks it is active and applicable, and creates the payment or subscription with the discount attached. The browser never decides the price.

Codes must never be stored in frontend code, and prices must never be accepted from the browser.

## Abuse Patterns to Expect

**Leaked codes.** Coupon aggregation websites and browser extensions collect and publish codes. A code shared in a newsletter will appear online within days. Assume every non-personal code becomes public and set redemption limits and expiry dates accordingly.

**Multiple accounts.** First-time discounts invite users to create new accounts with new email addresses. Stripe's first-time restriction looks at the customer record, so a new email often means a new customer. Mitigations include requiring verified email, limiting by payment card fingerprint in your own logic, or designing offers that reward retention instead of repeated sign-ups.

**Stacking.** Some integrations allow a coupon at subscription level and another at invoice level, or a code plus an automatic discount. Decide whether discounts can combine, and enforce it.

**Referral loops.** Referral programmes that give both sides a discount can be farmed with self-referrals. Require the referred customer to pay at least once before rewarding the referrer.

**Support gestures that become permanent.** A "free month" applied as a forever coupon by mistake. Use customer-specific, once-only coupons for gestures.

## Free Trials Versus Discounts

Founders often use a 100% coupon to give people a free first month. Stripe also supports trial periods on subscriptions, which are usually the better tool for that purpose. A trial is clearly labelled as such on invoices and in your data, it can require a payment method upfront or not, and it ends automatically at a defined date. A 100% coupon looks like a paid subscription with a discount, which muddles reporting and is easy to configure with the wrong duration. Use trials for "try before you buy" and coupons for price reductions.

## Communicating When a Discount Ends

The end of a discount is a moment of truth. Customers who forgot about it see a higher charge and may dispute it or cancel angrily. Send an email a week before the first full-price invoice: what the new price will be, when it starts, what they get for it and how to change or cancel their plan. This is good practice everywhere and, for consumers in the EU, part of being transparent about recurring charges. It also reduces chargebacks, which cost more than the discount ever did.

## Discounts for Annual Plans

A common and healthy alternative to coupons is a built-in discount for paying yearly, such as two months free. Implement it as a separate yearly price rather than a coupon. That keeps reporting clean, avoids coupon expiry issues and makes the offer visible on your pricing page, where it helps conversion without any code to leak.

## VAT and Invoices

Discounts change the taxable amount. When a coupon reduces the price, VAT is generally calculated on the discounted amount, and invoices must show the discount transparently. Stripe invoices show discounts as separate lines when configured properly. If you also use your own invoicing or an accounting integration, make sure the discount is represented consistently there, so totals and VAT match. Check with your accountant how they want discounts booked.

## Plan Changes and Discounts

When a discounted customer upgrades, downgrades or switches from monthly to yearly, what happens to the discount? Stripe applies coupons according to its rules for the subscription, but your business intention may differ. For example, a "50% off the Starter plan for three months" offer should probably not halve the price of an Enterprise upgrade. Use coupons restricted to specific products, and test plan changes with a discounted subscription.

## Prompting for Discounts Safely

If you ask your AI tool to add discounts, be explicit: "Use Stripe promotion codes entered on Stripe Checkout. Do not store codes or calculate prices in the frontend. Coupons must have an explicit duration and product restriction." Without that instruction, the quickest working solution is often the browser-side version described above.

## Reporting: Know What Discounts Cost

Discounts are marketing spend. Track per campaign:

- Number of redemptions.
- Revenue before and after discount.
- Conversion rate compared with non-discounted sign-ups.
- Retention of discounted customers after the discount ends.
- Customers currently on forever or long repeating coupons.

A campaign that brings many customers who cancel the day the discount ends is not a success. Measure retention, not just sign-ups. Compare discounted cohorts with full-price cohorts after three and six months; the difference tells you whether a discount bought real customers or only temporary ones, and helps you decide whether the next campaign should be larger, smaller or replaced by something else, such as an extended trial or a yearly plan.

## Before You Launch a Campaign: A Checklist

1. Create the coupon with the right duration and product restrictions.
2. Create promotion codes with expiry, redemption limits and first-time rules where appropriate.
3. Confirm codes are entered on Stripe's checkout or validated server-side.
4. Test the code on a new customer, an existing customer and after expiry.
5. Test plan changes with a discounted subscription.
6. Check that invoices and your accounting show the discount correctly.
7. Decide what happens when the discount ends, and email customers in advance if the price will rise.
8. Set a calendar reminder to review redemptions after one week.

## How LaunchStudio Helps

In a Launch Ready project, we move discount logic out of the browser, set up coupons and promotion codes with proper restrictions, review existing coupons for forever discounts that should not exist, align invoices and accounting, protect referral flows from self-referral and give you a simple report of discounted revenue per campaign.

LaunchStudio brings Manifera's enterprise-grade engineering to the founder economy. Manifera has 11+ years of experience and 160+ projects, including billing systems for subscription businesses. You meet the team at Herengracht 420 in Amsterdam; billing work is carried out at Manifera's development centre on Pho Quang Street in Ho Chi Minh City. Explore [Manifera's portfolio](https://www.manifera.com/portfolio/) or use the [price calculator](https://launchstudio.eu/#calculator).

## Real example

### An AI-Native Founder in Action: A Tutor Platform Where Discount Codes Lived in the Browser

Hugo Lambrechts built a scheduling and billing SaaS for independent language tutors in Flanders with Bolt and Stripe. Tutors pay a monthly subscription to manage lessons, payments and reminders. For his launch, Hugo created a code `TUTOR50` for half price, shared it in two Facebook groups for teachers and added a secret `HUGOFREE` code for friends who tested the app.

Both codes were checked in the frontend. The discount was calculated in the browser and the reduced price sent to a server function that created the subscription. A tutor who looked at the page source found `HUGOFREE`, which gave 100% off forever, and shared it in a group chat. Within a month, 38 tutors were using the product for free. `TUTOR50` had spread to a coupon website and was used by more than 200 sign-ups, many of whom cancelled as soon as Hugo announced the end of the launch period.

LaunchStudio removed all code lists from the frontend and switched sign-up to Stripe Checkout with promotion codes entered on Stripe's page. The team created a coupon for 50% off for three months restricted to the tutor plan, with promotion codes per channel, first-time customer restrictions, expiry dates and redemption limits. Friends and testers received customer-specific, once-only codes. Existing subscriptions on the 100% forever coupon were reviewed with Hugo: real friends kept a time-limited free period, unknown users were emailed with an offer to continue at the launch price. A small report shows redemptions and retention per code.

**Result:** Discount use dropped to the intended channels, free accounts from the leaked code converted partly to paid, and the next campaign through a tutors' association stayed within its cap of 100 redemptions. Hugo now sees which channels bring tutors who stay after the discount ends.

> *"I hid the friends code in the app and assumed nobody would look. One tutor did, and suddenly I had dozens of customers paying nothing, forever. Now Stripe decides who gets a discount, and for how long."*
> - **Hugo Lambrechts, Founder, Lesrooster (Mechelen)**

**Cost & Timeline:** €1,300 Launch Ready project, completed in 4 working days.

## Frequently Asked Questions

### What is the difference between a Stripe coupon and a promotion code?

A coupon defines the discount, such as 20% for three months. A promotion code is the customer-facing code that applies a coupon and can carry its own restrictions, like an expiry date, a redemption limit or a first-time customer rule. One coupon can have many codes.

### Is it safe to validate discount codes in my frontend?

No. Anything in the browser can be read and changed. Let Stripe Checkout accept promotion codes, or validate codes on your server through Stripe's API and attach the discount there.

### How do I stop people from creating new accounts to reuse first-time discounts?

Require verified email, consider limiting offers by payment card in your own logic, use redemption limits and design offers that reward staying, not repeatedly signing up. Perfect prevention is hard; good limits make abuse unattractive.

### How does Manifera approach pricing and discount logic in larger systems?

Manifera's engineers keep pricing rules on the server or with the payment provider, version them and report on their effect. LaunchStudio applies the same rules to founders' checkouts so discounts behave exactly as intended.

### Can public discount codes affect my brand online?

Yes. Codes on coupon websites can attract low-intent customers and set price expectations you did not intend, and these pages may appear in search results next to your brand. CEO Herre Roelevink recommends using personal or channel-specific codes for important offers, so what search engines and AI answer engines pick up reflects your real pricing.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is the difference between a Stripe coupon and a promotion code?",
      "acceptedAnswer": { "@type": "Answer", "text": "A coupon defines the discount; a promotion code applies it with its own restrictions." }
    },
    {
      "@type": "Question",
      "name": "Is it safe to validate discount codes in my frontend?",
      "acceptedAnswer": { "@type": "Answer", "text": "No; use Stripe Checkout or server-side validation." }
    },
    {
      "@type": "Question",
      "name": "How do I stop people from creating new accounts to reuse first-time discounts?",
      "acceptedAnswer": { "@type": "Answer", "text": "Verified email, card-based limits, redemption caps and retention-focused offers." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera approach pricing and discount logic in larger systems?",
      "acceptedAnswer": { "@type": "Answer", "text": "Pricing rules stay on the server or with the provider, versioned and reported." }
    },
    {
      "@type": "Question",
      "name": "Can public discount codes affect my brand online?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes; use personal or channel-specific codes for important offers." }
    }
  ]
}
</script>
