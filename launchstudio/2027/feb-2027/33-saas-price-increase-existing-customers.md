---
Title: "Raising SaaS Prices for Existing Customers: Grandfathering, Notice and Stripe Migration"
Keywords: raising saas prices for existing customers, saas price increase, grandfathering pricing saas, migrate stripe subscriptions new price, price increase email saas, LaunchStudio, Manifera
Buyer Stage: Decision
Target Persona: SaaS Founder Scale-Up
---

# Raising SaaS Prices for Existing Customers: Grandfathering, Notice and Stripe Migration

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Raising SaaS Prices for Existing Customers: Grandfathering, Notice and Stripe Migration",
  "description": "How founders of AI-built SaaS can raise prices for existing customers without chaos: deciding between grandfathering and migration, giving fair notice, communicating the change, handling consumer and B2B terms, moving Stripe subscriptions to new prices at renewal, testing the migration and measuring churn afterwards.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-02-15",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/saas-price-increase-existing-customers" },
  "citation": [
    { "@type": "CreativeWork", "name": "Stripe Docs: Manage Prices", "url": "https://docs.stripe.com/products-prices/manage-prices" },
    { "@type": "CreativeWork", "name": "Stripe Docs: Change the Price of a Subscription", "url": "https://docs.stripe.com/billing/subscriptions/change-price" },
    { "@type": "CreativeWork", "name": "Stripe Docs: Subscription Schedules", "url": "https://docs.stripe.com/billing/subscriptions/subscription-schedules" },
    { "@type": "CreativeWork", "name": "Stripe Docs: Using Webhooks With Subscriptions", "url": "https://docs.stripe.com/billing/subscriptions/webhooks" },
    { "@type": "CreativeWork", "name": "ACM: Guidelines on the Protection of the Online Consumer", "url": "https://www.acm.nl/en/publications/guidelines-protection-online-consumer" },
    { "@type": "CreativeWork", "name": "European Commission: Unfair Commercial Practices and Price Indication", "url": "https://commission.europa.eu/law/law-topic/consumer-protection-law/unfair-commercial-practices-and-price-indication_en" }
  ]
}
</script>

Raising SaaS prices for existing customers is a moment many founders postpone for too long. You launched your AI-built product with a low price to get the first customers, added features for a year and now new customers happily pay double. Meanwhile, early customers still pay launch prices that barely cover hosting and AI costs. You know a price increase is needed, but you worry about churn, angry emails and, practically, how to change hundreds of Stripe subscriptions without breaking anything.

This guide covers the decisions, communication and technical steps for a price increase: grandfathering versus migration, notice periods, consumer and B2B considerations, Stripe implementation, testing and measuring the result.

## Key Takeaways

- **Decide who is affected**: all customers, only new ones, or existing customers after a transition period.
- **Give clear, advance notice** with the reason, the new price, the date and the options.
- **Apply new prices at renewal**, not mid-period, to avoid proration surprises.
- **Check your terms and applicable consumer rules** before changing prices for existing subscriptions.
- **In Stripe, create new prices** and move subscriptions deliberately, with schedules or at renewal.
- **Measure churn, downgrades and support load** after the change, and be ready to make exceptions.

## Know Your Numbers First

Before deciding how much to raise prices, look at what each customer actually costs and earns you. For AI-built products, the cost side has become more visible: AI model usage, SMS, storage, email and support time all scale with usage, and early customers on unlimited plans are often the heaviest users. Export a list of customers with their plan, price, monthly usage and estimated cost to serve. Sort by margin.

Three patterns usually appear. A group of customers is profitable at any price you are considering. A group is roughly break-even and will become profitable with the increase. And a small group costs more than they pay, often because of heavy AI usage. That last group may need usage limits or a higher tier rather than the same increase as everyone else. Knowing these numbers lets you design the change instead of guessing, and gives you a factual explanation when customers ask why.

## Grandfathering or Migration?

There are three main approaches:

| Approach | What it means | Good for | Risk |
| --- | --- | --- | --- |
| Full grandfathering | Existing customers keep their price indefinitely | Rewarding early adopters, low-cost customers | Growing share of underpriced revenue |
| Time-limited grandfathering | Existing customers keep their price for a period, such as six or twelve months | Most SaaS increases | Requires tracking and a second communication |
| Immediate migration at next renewal | Everyone moves to the new price at their next renewal after notice | Small customer bases, large cost increases | Higher short-term churn risk |

Many founders choose time-limited grandfathering: it rewards loyalty, gives customers time to plan and still brings revenue to sustainable levels. Whatever you choose, apply it consistently and record each customer's status.

## Make the Case Before Raising the Price

Customers accept price increases more readily when they see value. Before announcing, list what has changed since they signed up: new features, improved reliability, better support, integrations. If AI costs per user have risen because your product now does more, say so plainly. A price increase that comes with a clear explanation and a recent improvement feels different from one that arrives out of nowhere.

Consider pairing the increase with a choice: a lower plan with fewer features at roughly the old price, or an annual option that locks in a discount.

## Notice and Terms

Check your terms of service for what they say about price changes. B2B contracts often allow changes with notice, sometimes effective at renewal. For consumers, EU and Dutch consumer protection rules require clear and fair information, and terms allowing unilateral price changes are scrutinised. The ACM's guidelines on the protection of the online consumer and the European Commission's overview of unfair commercial practices and price indication describe expectations for transparent pricing. If you sell to consumers, take advice on how much notice to give and whether customers must be able to cancel before the new price applies.

Practical norms many SaaS companies follow:

- Notice of at least 30 days, often 60 or 90 for annual or B2B customers.
- The new price takes effect at the next renewal after the notice period.
- Customers may cancel or downgrade before the new price applies, without penalty.

## Communicating the Change

A good price increase email includes:

1. **What is changing**: the old price, the new price and the plan.
2. **When**: the exact date or "from your renewal on 1 May 2027".
3. **Why**: a short, honest explanation and what customers have gained.
4. **Their options**: stay, switch to annual, downgrade or cancel, with links.
5. **Any loyalty benefit**: an extended period at the old price, a discount for annual commitment.
6. **Who to contact** with questions.

Show the same information in the app, for example a banner on the billing page, so customers who miss the email still see it. Send a reminder shortly before the change takes effect.

## Prepare Support Before the Announcement

The days after a price announcement bring a burst of questions. Prepare short answers for the common ones: why the price changed, what happens to discounts, how to switch to annual, how to downgrade, how to cancel and whether exceptions are possible. Decide in advance who may grant exceptions and under which conditions, so answers stay consistent. Add a help article and link it from the email and the in-app banner.

Track replies in one place and tag them by theme. Within a week, you will know whether the explanation landed, which objections are common and whether a particular segment needs a different offer. Respond personally to long-standing customers who express disappointment; a short, human reply often turns a cancellation into a downgrade or a stay.

## Implementing the Change in Stripe

The Stripe documentation on managing prices explains that prices are immutable in key respects: you do not edit an existing price's amount; you create a new price and move subscriptions to it. Your app should map plans to price IDs through configuration, so new customers automatically get the new price.

For existing subscriptions, the options are:

- **Change the price at renewal**: using a subscription schedule, documented by Stripe, you define a phase on the current price until the period end and a new phase on the new price afterwards. This applies the change exactly at renewal without proration.
- **Change the price with proration disabled at a specific moment**: the documentation on changing a subscription's price describes how proration behaviour can be controlled when updating subscriptions.

For time-limited grandfathering, store each customer's grandfathering end date in your database and run a scheduled job that creates schedules for subscriptions whose grandfathering period ends, after the notice email has been sent.

## Test the Migration

Before touching live subscriptions:

1. In test mode, create subscriptions on old prices with different intervals, quantities, discounts and trial states.
2. Run your migration script.
3. Use test clocks to advance through renewals and check that invoices show the new price only after the intended date.
4. Check that your webhook handling updates your subscriptions table correctly and the app shows the new price.
5. Check emails and in-app notices.

Then migrate live subscriptions in small batches, checking results after each batch.

## Edge Cases to Plan For

- **Customers with active discounts**: decide whether the discount applies to the new price.
- **Annual customers**: apply the new price at their next annual renewal, with longer notice.
- **Customers on custom or negotiated prices**: handle individually.
- **Past due subscriptions**: resolve the payment issue before changing prices.
- **Customers who downgrade in response**: make sure downgrades work smoothly and apply at period end.
- **Different currencies**: create new prices in each currency you support.

## Use the Moment to Clean Up Plans

A price increase is a good opportunity to simplify. Many AI-built products accumulate plans over time: launch plans, experimental tiers, one-off deals. Each extra plan adds code paths, test cases and support questions. Where possible, map old plans onto the current plan structure during the migration, so that after the transition every customer is on a plan you still sell. Record legacy exceptions explicitly in your database rather than in scattered conditions in code.

## Measuring the Result

Track for three months: cancellations and downgrades compared with your normal rate, revenue per customer, support tickets mentioning price and responses to the announcement. A modest rise in churn is normal and often more than offset by higher revenue. If a specific segment churns heavily, such as very small customers, consider a lighter plan for them.

## A Simple Timeline

A typical time-limited grandfathering plan for a monthly SaaS looks like this. In week one, finalise prices, plans and exceptions, and test the migration in Stripe test mode. In week two, send a personal note to the earliest customers, then the general announcement with an in-app banner. Between weeks three and ten, answer questions, process downgrades and annual switches and monitor responses. Around week eleven, send a reminder a few days before the first renewals at the new price. From week twelve, migrate subscriptions in batches as their grandfathering ends, checking each batch. After three months, review churn, revenue and feedback, and decide whether any segment needs adjustment.

## Rewarding Loyalty Without Losing the Increase

Early customers often helped shape your product. Ways to recognise that without freezing prices forever:

- A longer grandfathering period for customers older than a year.
- A one-time discount on the first annual renewal at the new price.
- Early access to new features or a "founding customer" badge.
- A personal message from the founder to the earliest customers before the general announcement.

## Common Mistakes With Price Increases

- Editing prices in code or dashboards without creating new Stripe prices.
- Changing prices mid-period with proration, surprising customers with odd invoices.
- No notice, or notice buried in a newsletter.
- Inconsistent exceptions that customers discover and compare.
- Forgetting annual customers, discounts or other currencies in the migration.
- Not testing renewals with the new price before going live.

## How LaunchStudio Helps

In a Launch Ready project, we design the migration path, create new prices in Stripe, implement grandfathering logic and scheduled price changes at renewal, add in-app notices, test the full migration with test clocks and run the live migration in batches with checks. You focus on the communication; we make sure the billing does exactly what your email promised.

LaunchStudio is backed by Manifera's 120+ engineers, who manage billing systems for subscription businesses. Meet us at Herengracht 420 in Amsterdam; development is done at Manifera's centre on Pho Quang Street in Ho Chi Minh City. Browse [Manifera's portfolio](https://www.manifera.com/portfolio/) or [book a free 15-minute call](https://launchstudio.eu/en/).

## Real example

### An AI-Native Founder in Action: Launch Prices That No Longer Paid the Bills

Olivier Peeters built an AI-assisted proposal writing tool for marketing agencies in Antwerp and Breda, developed in Cursor with Stripe. Early customers paid €19 per month, while new customers paid €49 for a product that now included AI-generated proposals, brand templates and team workspaces. AI costs for heavy early users exceeded what they paid. Olivier had tried changing the price in Stripe's dashboard once and discovered he could not edit an existing price, then postponed the problem for six months.

LaunchStudio helped him choose time-limited grandfathering: early customers kept €19 for four more months, then moved to €39, a loyalty price below the public €49, or could choose a new €25 plan with lower AI usage limits. The team created new prices, stored grandfathering dates per customer, built a scheduled job that creates Stripe subscription schedules after the notice email and added banners on the billing page. Test clocks verified renewals, discounts and annual subscriptions. The migration ran in batches of 25 customers.

**Result:** Fewer than one in ten early customers cancelled, about a fifth chose the lighter plan and average revenue per early customer roughly doubled. Several replied to the announcement thanking Olivier for the explanation and the loyalty price.

> *"I was afraid of losing my first customers. Most of them stayed, and the ones who explained why they left gave me useful feedback."*
> - **Olivier Peeters, Founder, PitchPapier (Antwerp)**

**Cost & Timeline:** €2,200 Launch Ready project, completed in 6 working days, plus a supervised migration over the following month.

## Frequently Asked Questions

### Should I grandfather existing customers when raising prices?

Time-limited grandfathering is a common middle ground: existing customers keep their price for a period, then move to the new price, often with a loyalty discount.

### How much notice should I give before a SaaS price increase?

At least 30 days is common, and 60 to 90 days for annual or B2B customers. Apply the new price at renewal and let customers cancel or downgrade before it applies.

### How do I change prices for existing Stripe subscriptions?

Create new prices and move subscriptions to them, ideally at renewal using subscription schedules, so no unexpected proration occurs. Test the migration in test mode first.

### How does Manifera support pricing changes for clients?

Manifera's engineers implement price migrations with scheduled changes, data tracking, testing and staged rollout. LaunchStudio provides the same for AI-built SaaS products.

### Should my public pricing page change before existing customers are notified?

Usually yes for new customers, but CEO Herre Roelevink advises keeping your pricing page, help articles and structured data consistent, so search engines and AI assistants do not show outdated prices that confuse prospects.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Should I grandfather existing customers when raising prices?",
      "acceptedAnswer": { "@type": "Answer", "text": "Often time-limited grandfathering, sometimes with a loyalty price." }
    },
    {
      "@type": "Question",
      "name": "How much notice should I give before a SaaS price increase?",
      "acceptedAnswer": { "@type": "Answer", "text": "At least 30 days, longer for annual and B2B, effective at renewal." }
    },
    {
      "@type": "Question",
      "name": "How do I change prices for existing Stripe subscriptions?",
      "acceptedAnswer": { "@type": "Answer", "text": "Create new prices and switch subscriptions at renewal with schedules." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera support pricing changes for clients?",
      "acceptedAnswer": { "@type": "Answer", "text": "Scheduled changes, tracking, testing and staged rollout." }
    },
    {
      "@type": "Question",
      "name": "Should my public pricing page change before existing customers are notified?",
      "acceptedAnswer": { "@type": "Answer", "text": "Update it consistently so search and AI show correct prices." }
    }
  ]
}
</script>