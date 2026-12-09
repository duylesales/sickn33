---
Title: "Omnibus Directive Price Reduction Rules: What AI-Built Shops and SaaS Apps Must Show"
Keywords: omnibus directive price reduction rules, 30-day prior price rule, misleading discounts eu, personalised pricing disclosure, prijsverlaging regels omnibus, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: AI-Native Founder (Non-Technical)
---

# Omnibus Directive Price Reduction Rules: What AI-Built Shops and SaaS Apps Must Show

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Omnibus Directive Price Reduction Rules: What AI-Built Shops and SaaS Apps Must Show",
  "description": "A practical guide to the Omnibus Directive price reduction rules for founders of AI-built online shops and SaaS apps: the 30-day prior price rule for goods, how misleading discount rules still apply to subscriptions, personalised pricing disclosure, review authenticity, how to store price history in Supabase and how to avoid fake countdown timers and \"was\" prices.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-02-18",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/omnibus-directive-price-reductions" },
  "citation": [
    { "@type": "CreativeWork", "name": "Directive (EU) 2019/2161 (Omnibus Directive)", "url": "https://eur-lex.europa.eu/eli/dir/2019/2161/oj" },
    { "@type": "CreativeWork", "name": "Directive 98/6/EC on Price Indication", "url": "https://eur-lex.europa.eu/eli/dir/1998/6/oj/eng" },
    { "@type": "CreativeWork", "name": "European Commission: Unfair Commercial Practices Law", "url": "https://commission.europa.eu/law/law-topic/consumer-protection-law/unfair-commercial-practices-law_en" },
    { "@type": "CreativeWork", "name": "ACM: Guidelines on the Protection of the Online Consumer", "url": "https://www.acm.nl/en/publications/guidelines-protection-online-consumer" },
    { "@type": "CreativeWork", "name": "European Commission: Unfair Commercial Practices Directive", "url": "https://commission.europa.eu/law/law-topic/consumer-protection-law/unfair-commercial-practices-law/unfair-commercial-practices-directive_en" }
  ]
}
</script>

Omnibus Directive price reduction rules catch many founders by surprise, especially when an AI tool generated their shop or pricing page. Ask Lovable or Bolt for "a sale banner with old and new prices and a countdown timer" and you get exactly that: a crossed-out price that was never charged, a timer that resets on every page load and a "only 3 left" label that is hard-coded. In the EU, these patterns can be misleading commercial practices, and since the Omnibus Directive, the rules on announcing price reductions have become more specific and the fines higher.

This guide explains what the Omnibus Directive changed, how the 30-day prior price rule works, how discount rules apply to SaaS subscriptions and digital services, what personalised pricing and review rules mean for your app and how to implement price history correctly. It is practical guidance for founders, not legal advice.

## Key Takeaways

- **Directive (EU) 2019/2161, the Omnibus Directive**, updated several EU consumer protection directives, including price indication and unfair commercial practices rules.
- **For goods, a price reduction must show the prior price**: the lowest price applied in the 30 days before the reduction.
- **For services and subscriptions**, the general ban on misleading practices still makes fake "was" prices and fake urgency risky.
- **Personalised prices based on automated decision-making must be disclosed** to consumers.
- **Reviews must be handled honestly**: say whether and how you check they come from real customers.
- **Fines for widespread infringements can be significant**, and in the Netherlands ACM actively enforces online consumer protection.

## What the Omnibus Directive Changed

The Omnibus Directive, also known as the Directive on better enforcement and modernisation of EU consumer protection rules, amended four existing directives: the Unfair Commercial Practices Directive, the Consumer Rights Directive, the Price Indication Directive and the Unfair Contract Terms Directive. Member states applied the new rules from 2022. Key changes relevant to online businesses:

| Topic | What changed | Relevance for your app |
| --- | --- | --- |
| Price reductions | Prior price must be shown for reductions on goods | Shop sale pages, discount banners |
| Personalised pricing | Disclosure when prices are personalised by automated decision-making | Dynamic or AI-driven pricing |
| Consumer reviews | Information on whether and how reviews are verified; fake reviews banned | Review widgets, testimonials |
| Rankings | Main parameters of search ranking must be disclosed | Marketplaces, comparison features |
| Paid placement | Paid advertising and paid ranking must be disclosed | Sponsored listings |
| Fines | Penalties for widespread infringements, up to at least 4% of turnover in affected member states | Higher stakes for systematic issues |

## The 30-Day Prior Price Rule for Goods

The Omnibus Directive added Article 6a to the Price Indication Directive, Directive 98/6/EC. When a trader announces a price reduction on a product, the announcement must indicate the prior price: the lowest price the trader applied during a period of at least 30 days before the reduction. Member states can set specific rules for perishable goods, newly launched products and progressive reductions.

In practice, for an online shop:

- You cannot raise a price a week before a sale to show a bigger discount.
- The crossed-out price must be the lowest price of the previous 30 days, not the manufacturer's recommended price presented as your own prior price.
- Percentage discounts must be calculated from that prior price.
- During a progressive sale, where the discount increases, the prior price is usually the price before the first reduction.

A recommended retail price can still be shown, but not in a way that suggests it was your own previous price.

## What About SaaS and Digital Services?

The Price Indication Directive's rules focus on products sold to consumers, and the Commission's guidance has treated the prior price rule as applying to goods. For services such as SaaS subscriptions, the specific 30-day rule may not apply in the same way. However, that does not make anything allowed. The Unfair Commercial Practices Directive prohibits misleading actions about price and the existence of a specific price advantage. A SaaS pricing page that shows "€49 €19, 60% off, today only" when the price has always been €19, or when the offer is permanently available, can be misleading.

Practical guidance for subscriptions:

- Only show a crossed-out price if you actually charged it for a meaningful period.
- Annual plan savings, such as "two months free compared to monthly", are fine if the comparison is accurate.
- Introductory prices must state clearly what the price becomes and when.
- "Limited time" offers must actually be limited.

Your adviser can help with grey areas, especially if you sell both goods and services.

## Fake Urgency and Dark Patterns

The annex of the Unfair Commercial Practices Directive lists practices that are always considered unfair. Two are especially relevant for AI-generated shops:

- Falsely stating that a product will only be available for a very limited time, or only on particular terms for a very limited time, to elicit an immediate decision.
- Claims about stock or availability that are not true.

AI tools happily generate countdown timers and "only 2 left" labels. If the timer resets when the visitor reloads, or the stock label is hard-coded, the practice is misleading. ACM's guidelines on protecting the online consumer give examples of misleading designs, including pressure tactics, and explain that ACM expects online businesses to present information honestly.

## Personalised Pricing

The Omnibus Directive amended the Consumer Rights Directive so that consumers must be informed when a price has been personalised on the basis of automated decision-making. If your app shows different prices to different users based on their behaviour, location or profile, for example through an AI pricing model, you need to say so. This is a transparency obligation; data protection rules also apply to the profiling itself.

Common situations:

| Situation | Personalised pricing? |
| --- | --- |
| Same price for everyone, regional VAT differences | No |
| Discount codes the user enters | Generally no |
| Price varies by demand for everyone at the same time | Dynamic pricing, not personalised |
| Price shown depends on the user's browsing history or profile | Yes, disclosure required |
| AI model sets an individual offer per user | Yes, disclosure required |

## Reviews and Testimonials

If your app shows consumer reviews, you must inform users whether and how you ensure reviews come from consumers who actually used or bought the product. Submitting or commissioning fake reviews, and misrepresenting reviews, for example by only showing positive ones while suggesting completeness, are prohibited.

For AI-built apps:

- Do not seed review widgets with AI-generated placeholder reviews and forget to remove them.
- Explain your verification, for example "reviews can only be written by customers with a completed order".
- Do not hide negative reviews while presenting a review score as complete.
- Testimonials on landing pages should be real and attributable.

## Rankings and Paid Placement

If your app is a marketplace or comparison tool where users search for products from multiple sellers, you must disclose the main parameters that determine ranking and their relative importance. Paid placement or paid inclusion must be clearly disclosed. A help page explaining how ranking works, linked from the search results, is a common solution.

## Implementing Price History

To apply the 30-day rule correctly and defend your discount claims, you need price history. Many AI-built shops only store the current price on the product row. A better model:

| Table | Columns |
| --- | --- |
| products | id, name, current_price |
| price_history | product_id, price, valid_from, valid_to, reason |
| promotions | id, product_ids, discount, starts_at, ends_at |

When you announce a reduction, compute the prior price as the minimum price in price_history over the 30 days before the promotion's start, and display it. Log every price change with a timestamp. This also helps with customer service questions and audits.

For SaaS pricing, keep a similar history of plan prices, so you can show that a crossed-out price was actually charged.

## Displaying Discounts Correctly

A few display rules that work in practice:

- Show the prior price, the new price and, optionally, the percentage, consistently calculated.
- Use plain labels such as "Lowest price in the last 30 days: €59".
- Make sure the prior price also appears on product pages and in cart views where the discount is announced, not only on banners.
- Test with real data, not seed data, before a sale goes live.

## A Pre-Sale Checklist

Before running a sale or launching a discount campaign, walk through these questions with whoever manages pricing:

1. Has the price of each discounted item been stable, or have we raised it in the last 30 days?
2. Does the displayed prior price come from price history, not from a manually entered "compare at" field?
3. Are the percentages calculated from that prior price?
4. Does the countdown timer reflect a real end date that is the same for every visitor?
5. Are stock indicators connected to real inventory?
6. If prices are personalised, is that disclosed near the price?
7. Have placeholder reviews and testimonials been removed?

Running through this list takes fifteen minutes and prevents the most common problems. It is also a useful document to keep, showing that you took the rules seriously.

## Why AI-Generated Shops Are Especially at Risk

AI coding tools learn from countless examples of e-commerce templates, many of them designed for markets with different rules or built to maximise conversion without regard for consumer law. When you ask for "a high-converting product page", you often get scarcity labels, urgency timers, "compare at" prices and social proof widgets by default. None of these are illegal in themselves, but each needs real data behind it. The risk is not the feature; it is the gap between what the interface claims and what is true. A human review of every claim on your pricing and product pages closes that gap.

## Who Enforces These Rules in the Netherlands

In the Netherlands, ACM is the main regulator for consumer protection rules, including misleading prices and online pressure tactics. ACM publishes guidance, sends warnings to businesses, runs sector investigations and can impose fines. Consumers can also complain directly, and competitors sometimes report misleading sales. For small shops, the most likely first contact is a warning or a request for information, but a systematic pattern across many products can lead to more serious action.

## Common Mistakes

- A "compare at" field filled in manually with an arbitrary higher price.
- Raising prices shortly before a sale.
- Countdown timers that reset for each visitor.
- Hard-coded stock levels or "people viewing now" counters.
- AI-generated placeholder reviews left in production.
- Personalised prices without disclosure.
- Introductory SaaS prices without clearly stating the regular price.

## How LaunchStudio Helps

In a Launch Ready project, we review your pricing pages, product pages and checkout for misleading patterns, implement price history and prior price calculations, replace fake urgency with real data, clean up review widgets and add disclosures where needed. We work with your legal adviser, who remains responsible for legal interpretation.

LaunchStudio is backed by Manifera's 120+ engineers, who build e-commerce and subscription platforms for European clients. Visit us at Herengracht 420 in Amsterdam, or at Manifera's offices on Tras Street in Singapore and Pho Quang Street in Ho Chi Minh City. See [Manifera's web app development services](https://www.manifera.com/services/web-app-develop/) or [use the LaunchStudio calculator](https://launchstudio.eu/#calculator).

## Real example

### An AI-Native Founder in Action: A Sale That Could Survive Scrutiny

Merel Brugman runs an online shop for sustainable children's clothing, built in Bolt with Supabase and Stripe. Ahead of a spring sale, she asked the AI tool for "sale banners, old prices crossed out and a countdown timer to create urgency". The result looked professional, but the old prices came from a "compare at" field she had filled in by hand, the timer restarted at 24 hours for every new visitor and a "only 3 left" label appeared on every product.

Before the sale, a friend who works in retail compliance warned her about the 30-day rule, and Merel asked LaunchStudio for a review. The team found that several products had been priced higher for only ten days before the sale, so the crossed-out prices did not reflect the lowest price of the previous 30 days.

LaunchStudio added a price history table, backfilled it from Stripe and order data, calculated prior prices automatically as the lowest price in the 30 days before each promotion, replaced the countdown with the real end date of the sale and connected stock labels to actual inventory. Review widgets were updated to explain that only verified buyers can leave reviews.

**Result:** The sale went live with accurate discounts and, according to Merel, converted almost as well as the previous year, without the risk of complaints.

> *"The AI built what I asked for. I just did not know that what I asked for could get me into trouble."*
> - **Merel Brugman, Founder, Kleine Klaproos (Haarlem)**

**Cost & Timeline:** €1,900 Launch Ready project, completed in 6 working days.

## Frequently Asked Questions

### What is the 30-day prior price rule?

When announcing a price reduction on a product, a trader must show the lowest price applied in at least the 30 days before the reduction, according to the Price Indication Directive as amended by the Omnibus Directive.

### Does the prior price rule apply to SaaS subscriptions?

The specific rule focuses on goods, but misleading price advantages are prohibited for services too. Only show crossed-out prices that were actually charged, and keep "limited time" offers truly limited.

### Do I have to disclose personalised prices?

Yes. If a price is personalised on the basis of automated decision-making, the consumer must be informed. Dynamic pricing that applies to everyone at the same time is different.

### Can Manifera help implement compliant pricing features?

Yes. Manifera's engineers build price history, promotion logic, review verification and disclosures into e-commerce and SaaS platforms. LaunchStudio offers this to founders of AI-built apps.

### Do honest pricing pages help with AI search visibility?

They can. CEO Herre Roelevink notes that clear, consistent pricing information is easier for AI assistants to quote correctly, and trustworthy shops collect better reviews and mentions.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is the 30-day prior price rule?",
      "acceptedAnswer": { "@type": "Answer", "text": "Show the lowest price of the previous 30 days when announcing a reduction." }
    },
    {
      "@type": "Question",
      "name": "Does the prior price rule apply to SaaS subscriptions?",
      "acceptedAnswer": { "@type": "Answer", "text": "The specific rule focuses on goods, but misleading discounts are banned everywhere." }
    },
    {
      "@type": "Question",
      "name": "Do I have to disclose personalised prices?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, personalised pricing through automated decisions must be disclosed." }
    },
    {
      "@type": "Question",
      "name": "Can Manifera help implement compliant pricing features?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, price history, promotions, review verification and disclosures." }
    },
    {
      "@type": "Question",
      "name": "Do honest pricing pages help with AI search visibility?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, clear pricing is easier for AI assistants to quote correctly." }
    }
  ]
}
</script>