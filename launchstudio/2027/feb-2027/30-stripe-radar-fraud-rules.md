---
Title: "Stripe Radar Rules for Small SaaS: Blocking Card Testing and Fraud"
Keywords: stripe radar rules, stripe card testing attack, stripe radar for small saas, block fraud stripe checkout, stripe 3d secure rules, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: SaaS Founder Scale-Up
---

# Stripe Radar Rules for Small SaaS: Blocking Card Testing and Fraud

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Stripe Radar Rules for Small SaaS: Blocking Card Testing and Fraud",
  "description": "How small SaaS founders with AI-built apps can use Stripe Radar to stop card testing and payment fraud: how Radar's risk evaluation works, what card testing looks like, which rules to add for blocking, reviewing and requesting 3D Secure, how to use lists, protect checkout endpoints, test rules safely and monitor disputes without blocking genuine customers.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-02-14",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/stripe-radar-fraud-rules" },
  "citation": [
    { "@type": "CreativeWork", "name": "Stripe Docs: Radar", "url": "https://docs.stripe.com/radar" },
    { "@type": "CreativeWork", "name": "Stripe Docs: Radar Rules", "url": "https://docs.stripe.com/radar/rules" },
    { "@type": "CreativeWork", "name": "Stripe Docs: Rules Reference", "url": "https://docs.stripe.com/radar/rules/reference" },
    { "@type": "CreativeWork", "name": "Stripe Docs: Card Testing", "url": "https://docs.stripe.com/risk/fraud/card-testing" },
    { "@type": "CreativeWork", "name": "Stripe Docs: Radar Lists", "url": "https://docs.stripe.com/radar/lists" },
    { "@type": "CreativeWork", "name": "Stripe Docs: Testing Radar", "url": "https://docs.stripe.com/radar/testing" }
  ]
}
</script>

Stripe Radar rules are something most founders only look at after their first fraud wave. The pattern is familiar: one morning, the Stripe dashboard shows hundreds of failed payments of €1 or €5 from cards in dozens of countries, a few succeed, and a week later the disputes start arriving with fees attached. This is card testing, and AI-built apps are attractive targets because their checkout flows often lack basic protections. Fraudsters use them to check which stolen card numbers still work.

This guide explains how Stripe Radar evaluates risk, what card testing and other fraud look like in a small SaaS, which rules are worth adding, how to protect your own endpoints and how to monitor results without turning away genuine customers.

## Key Takeaways

- **Radar scores every payment** using Stripe's network-wide machine learning and blocks the riskiest by default.
- **Card testing targets weak checkout endpoints**: many small attempts, often from automated scripts.
- **Your own endpoints need protection too**: rate limits, bot challenges and no free-form amounts.
- **Rules let you block, review or request 3D Secure** based on risk level, country, card details and behaviour.
- **Lists help** block known bad emails, cards or IP addresses and allow trusted customers.
- **Test rules in test mode and monitor outcomes**; overly strict rules cost real revenue.

## How Radar Evaluates Payments

The Stripe Radar documentation explains that Radar uses machine learning trained on data across Stripe's network to evaluate each payment, assigning a risk score and a risk level such as normal, elevated or highest. By default, Radar blocks payments with the highest risk. Depending on your plan, you can view risk details and write your own rules.

The Radar rules documentation describes the rule actions available: block a payment, place it in review for manual checking, request 3D Secure authentication or allow it explicitly. Rules are evaluated in a defined order, and the rules reference documents the attributes you can use, such as risk level, risk score, card country, IP country, CVC and postal code checks, amount and velocity counters.

## What Card Testing Looks Like

Stripe's card testing documentation describes the attack: fraudsters use automated scripts to make many small payment attempts with stolen card details to discover which cards are valid. Signs include:

- A sudden spike in payment attempts, mostly declined.
- Many different cards from many countries in a short time.
- Small or identical amounts.
- Attempts on endpoints that create payment intents or setup intents without login.
- New customer records with random names and emails.

Even if few payments succeed, card testing hurts you: Stripe may charge for attempts, disputes follow successful fraudulent charges, and a high dispute rate can put your account at risk.

## Step 1: Close the Doors in Your Own App

Radar evaluates payments, but card testing often starts with your app's endpoints. The patterns we find in AI-built apps:

- A public Edge Function that creates payment intents for any amount the client sends.
- Setup intents created for anyone, allowing card validation without a purchase.
- No rate limits on checkout or "add payment method" endpoints.
- Free trials requiring a card, with no bot protection on sign-up.

Fixes, in line with Stripe's card testing guidance:

1. **Require login or a bot challenge** before creating payment or setup intents.
2. **Never accept amounts from the client.** Compute prices on the server from plan or product IDs.
3. **Rate limit** payment attempts per IP, per account and per session.
4. **Use Stripe Checkout or the Payment Element** rather than custom card forms, so Stripe's protections apply.
5. **Monitor** failed attempts and alert on spikes.

## What You Can Configure Depends on Your Plan

Radar's machine learning protection is part of standard Stripe payments, while features such as custom rules, risk scores in detail and manual review tools are part of Radar for Fraud Teams, as described in the Radar documentation. Check what your account includes before designing a rule set. If you only have the default protection, your own endpoint controls carry even more weight: authentication, rate limits, server-side amounts and bot challenges are free and often stop card testing before Radar ever sees the payment.

For a small SaaS with modest volume, the default protection plus strong endpoint controls is often enough. When attacks recur, payments are high value or dispute rates creep up, the extra rule and review capabilities usually pay for themselves.

## Step 2: Add Sensible Radar Rules

Start with a small set of rules that address your actual risks. Examples of common patterns, written conceptually:

| Goal | Rule idea | Action |
| --- | --- | --- |
| Stop obvious fraud | Risk level is highest | Block (default) |
| Add friction for elevated risk | Risk level is elevated | Request 3D Secure |
| Card country mismatch | Card country differs from IP country for high-value plans | Review or request 3D Secure |
| Failed CVC | CVC check fails | Block |
| Velocity | Many attempts from the same IP or card in a short time | Block |
| Unsupported markets | Card country not in the countries you serve | Block or review |

Rule syntax and available attributes are documented in the rules reference; check the exact names there when writing rules. For European customers, requesting 3D Secure is often effective: strong customer authentication shifts liability for fraud-related disputes in many cases and stops fraudsters who lack access to the cardholder's bank app.

## A Worked Example: A First Rule Set

A Dutch B2B SaaS selling monthly plans between €49 and €299 to companies in the Netherlands, Belgium and Germany wrote its first rules like this, in plain words: block payments with the highest risk level, which is the default; request 3D Secure for elevated risk; block cards whose issuing country is outside the EU when the customer's billing address is in the Netherlands, Belgium or Germany and the IP country also differs; block when the CVC check fails; and place payments above €250 from new customers with a card and IP country mismatch in review. After a month, the rules had blocked a handful of payments, all confirmed as suspicious, and the review queue held about two payments a week, which the founder could check in minutes.

## Step 3: Use Lists

Radar lists, described in Stripe's documentation, let you maintain sets of values such as email addresses, card fingerprints, IP addresses or customer IDs. Use them to:

- Block emails or cards linked to previous fraud or abuse.
- Block IP addresses from attack waves, temporarily.
- Allow trusted, high-value customers whose payments are occasionally flagged.

Keep lists tidy: remove temporary blocks after attacks end and review allow lists periodically.

## Step 4: Handle Reviews

Payments placed in review are completed but flagged for you to check. For a small team, keep review rules narrow so the queue stays manageable. When reviewing, look at the customer's email, name consistency, location signals and whether they used the product. Refund suspicious payments before they become disputes; a refund usually costs less than a chargeback.

## Step 5: Test Rules Before Relying on Them

Stripe's Radar testing documentation explains how to use test cards that simulate different risk outcomes in test mode. Before enabling a new rule in live mode, test that it behaves as expected. In live mode, Radar shows how many past payments a rule would have affected when you create it, which helps you avoid rules that would block good customers.

## Step 6: Monitor Outcomes

After changes, watch for a few weeks:

- Block rate and which rules are blocking.
- 3D Secure completion rate; a low completion rate may mean genuine customers are struggling.
- Dispute rate and reasons.
- Conversion rate on checkout, to spot unintended impact.
- Support messages about failed payments.

Adjust rules based on evidence. Fraud patterns change, so review rules every quarter.

## An Incident Playbook for an Active Attack

When you notice a card testing wave in progress, act in this order:

1. **Find the entry point.** Look at the payment attempts in the dashboard: which integration, which endpoint, logged-in or anonymous, which IPs.
2. **Close it temporarily.** Disable the affected endpoint or feature, add a bot challenge or require login. Losing a few hours of sign-ups is better than hundreds of fraudulent attempts.
3. **Add temporary blocks.** Block offending IP ranges or email patterns with Radar lists, and add a velocity rule if your plan allows.
4. **Refund successful fraudulent charges** proactively to prevent disputes.
5. **Clean up** fake customers and accounts created during the attack.
6. **Fix properly** with server-side pricing, rate limits and authentication, then reopen the feature.
7. **Write a short note** about what happened and what changed, for your own records and in case Stripe asks.

Keep this list somewhere you can find it at 7 a.m. on a Saturday, because that is usually when you will need it.

## Disputes: The Cost of Getting It Wrong

Each dispute brings a fee and a time cost, and card networks monitor merchants' dispute ratios. A sustained high ratio can lead to fines or account restrictions. For a small SaaS, a single card testing wave can push the ratio up quickly if a portion of fraudulent payments succeeds. Prevention through your own endpoint controls and Radar rules is much cheaper than fighting disputes afterwards. When disputes arrive, respond with evidence such as login records, usage logs and communication, and refund clear fraud quickly.

## Fraud Beyond Card Testing

Card testing is the loudest form of payment fraud, but not the only one. Small SaaS products also see:

- **Stolen cards used for real subscriptions**, often to access AI features or resources that can be resold.
- **Friendly fraud**, where genuine customers dispute charges they forgot about or regret.
- **Trial abuse** with prepaid or virtual cards that are cancelled immediately.

Clear billing descriptors, reminder emails before renewals, easy cancellation and visible invoices reduce friendly fraud. Limiting resource-heavy features until a first successful renewal reduces the value of stolen-card sign-ups.

## Common Mistakes With Payment Fraud

- Public endpoints that create payment intents with client-supplied amounts.
- No bot protection or rate limiting on checkout and trial sign-up.
- Blocking entire continents instead of targeted rules.
- Review rules that produce more cases than anyone can check.
- Ignoring early dispute warnings.
- Never revisiting rules after an attack ends.

## How LaunchStudio Helps

In a Launch Ready project, we review your checkout and payment endpoints, close card testing paths with server-side pricing, authentication, rate limits and bot challenges, configure Radar rules and lists suited to your markets, test them and set up monitoring for attempts, blocks and disputes. When an attack is ongoing, we prioritise containment on day one.

LaunchStudio is backed by Manifera's 120+ engineers, who build payment flows for commerce and subscription businesses. Meet us at Herengracht 420 in Amsterdam, or at Manifera's offices on Tras Street in Singapore and Pho Quang Street in Ho Chi Minh City. Read more [about Manifera](https://www.manifera.com/about-us/) or [plan a 15-minute call](https://launchstudio.eu/en/).

## Real example

### An AI-Native Founder in Action: 3,000 Attempts Overnight

Mehmet Aydin built a subscription app for small bakeries around Den Haag and Delft in Lovable with Stripe, helping them plan production and pre-orders. One Saturday morning, he found more than 3,000 payment attempts in his Stripe dashboard from the previous night, nearly all declined, with amounts of €1. Around forty had succeeded. Within two weeks, the first disputes arrived.

LaunchStudio found a public Edge Function that created payment intents for any amount passed from the browser, originally added for a "pay what you want" donation button that was no longer used. It required no login, had no rate limit and sat behind no bot protection. Radar was running with default settings only.

The team removed the unused function immediately, moved all payment intent creation behind authentication with server-side prices, added rate limits per account and IP and placed Cloudflare Turnstile on sign-up and checkout. Radar rules now request 3D Secure for elevated risk, block failed CVC checks and block cards from countries Mehmet does not serve. The successful fraudulent charges were refunded proactively, which prevented most of the expected disputes. Alerts now notify Mehmet when failed payment attempts exceed a threshold.

**Result:** No further card testing waves have succeeded, the dispute rate returned to normal and genuine bakery customers did not notice any change in checkout.

> *"I woke up to thousands of payments and thought I had gone viral. It was a script using a button I had forgotten about."*
> - **Mehmet Aydin, Founder, BakkersPlanner (Den Haag)**

**Cost & Timeline:** €1,700 Launch Ready project, completed in 4 working days, with the vulnerable endpoint removed within hours.

## Frequently Asked Questions

### What is card testing on Stripe?

Card testing is when fraudsters use automated scripts to make many small payment attempts with stolen cards to see which ones work, often through weak checkout endpoints.

### Does Stripe Radar block fraud automatically?

Radar evaluates every payment and blocks the highest-risk ones by default. Custom rules let you add blocking, review or 3D Secure requests for your specific risks.

### How can I stop card testing in my app?

Require authentication or a bot challenge before creating payment intents, compute amounts on the server, rate limit attempts and add Radar rules for velocity and risk.

### How does Manifera protect payment flows for clients?

Manifera's engineers secure payment endpoints, configure fraud tools and monitor attempts and disputes for subscription and commerce clients. LaunchStudio applies the same approach to AI-built SaaS.

### Can fraud affect my SEO or AI visibility?

Indirectly. CEO Herre Roelevink notes that fraud waves can lead to account restrictions, failed payments and complaints, which damage reviews and reputation that search and AI assistants reflect.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is card testing on Stripe?",
      "acceptedAnswer": { "@type": "Answer", "text": "Automated small payment attempts to check which stolen cards work." }
    },
    {
      "@type": "Question",
      "name": "Does Stripe Radar block fraud automatically?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes for the highest risk; custom rules add targeted protection." }
    },
    {
      "@type": "Question",
      "name": "How can I stop card testing in my app?",
      "acceptedAnswer": { "@type": "Answer", "text": "Authentication, server-side amounts, rate limits and Radar rules." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera protect payment flows for clients?",
      "acceptedAnswer": { "@type": "Answer", "text": "Secured endpoints, fraud tool configuration and monitoring." }
    },
    {
      "@type": "Question",
      "name": "Can fraud affect my SEO or AI visibility?",
      "acceptedAnswer": { "@type": "Answer", "text": "Indirectly, through complaints and reputational damage." }
    }
  ]
}
</script>