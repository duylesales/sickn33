---
Title: "Seat-Based Billing for B2B SaaS: Licences, Invites and Mid-Month Changes"
Keywords: seat-based billing for b2b saas, seat based billing, per seat pricing stripe, subscription proration seats, b2b saas licence management, LaunchStudio, Manifera
Buyer Stage: Decision
Target Persona: SaaS Founder Scale-Up
---

# Seat-Based Billing for B2B SaaS: Licences, Invites and Mid-Month Changes

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Seat-Based Billing for B2B SaaS: Licences, Invites and Mid-Month Changes",
  "description": "How to design and implement seat-based billing for a B2B SaaS built with Lovable, Bolt or Cursor: defining what a seat is, immediate proration versus periodic true-ups, minimums and annual contracts, enforcing seat limits server-side, invitations and race conditions, removing users, invoices for finance teams, Stripe quantities and the edge cases that cause disputes.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-15",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/seat-based-billing-b2b-saas" },
  "citation": [
    { "@type": "CreativeWork", "name": "Stripe Docs: Pricing models (per-seat)", "url": "https://docs.stripe.com/products-prices/pricing-models" },
    { "@type": "CreativeWork", "name": "Stripe Docs: Prorations", "url": "https://docs.stripe.com/billing/subscriptions/prorations" },
    { "@type": "CreativeWork", "name": "Stripe Docs: Change subscriptions (quantities)", "url": "https://docs.stripe.com/billing/subscriptions/change" }
  ]
}
</script>

Per-user pricing is the default language of B2B software. Buyers understand it, budgets are built around it and it grows naturally as a customer adopts your product. Implementing it is another matter. "€15 per user per month" hides a dozen decisions: what counts as a user, what happens when someone joins on the 20th, whether removing a person refunds anything, who may add seats, and how your app stops a team from using twelve seats while paying for five. Seat-based billing for B2B SaaS goes wrong most often not in the payment provider, but in the gap between billing and the product.

This guide is for founders moving from a single plan to per-seat pricing, or cleaning up a version an AI tool generated quickly.

## Key Takeaways

- **Define a seat precisely**: invited, active, or active within a period. Write it in your terms.
- **Choose a change policy**: immediate proration or periodic true-ups. Both are valid; mixing them by accident is not.
- **Enforce limits on the server**, at the moment of invitation and acceptance, not just in the interface.
- **Keep seats in your database as the source of truth** and sync quantities to your payment provider.
- **Design for finance teams**: clear invoices, purchase orders, annual contracts and predictable charges.
- **Test the edge cases**: simultaneous invites, removed users, downgrades below usage and failed payments.

## Step 1: Define What a Seat Is

There are several reasonable definitions:

| Definition | Pros | Cons |
| --- | --- | --- |
| Every invited user | Simple, predictable | Customers pay for people who never log in |
| Every accepted, active user | Fairer | Needs clear rules for deactivation |
| Users active within the billing period | Fairest for occasional users | Unpredictable invoices, more complex |
| Named seats purchased in advance | Familiar to procurement | Customers must manage assignments |
| Only certain roles count, such as editors not viewers | Encourages wide adoption | More rules to explain and enforce |

For most early B2B products, "purchased seats that admins assign to named users" or "accepted, active users" works best. Pick one, write it on your pricing page and in your terms, and implement exactly that.

Consider whether some users should be free: read-only viewers, external guests or the customer's auditor. Free roles drive adoption, but each needs a clear limit so they do not become a loophole.

## Step 2: Decide How Changes Are Charged

**Immediate proration.** When a seat is added mid-cycle, the customer pays a proportional amount for the rest of the period, and the next invoice reflects the new total. Stripe's documentation on prorations describes how it calculates these adjustments when a subscription quantity changes. Immediate proration is fair and automatic, but it creates many small invoice lines, which some finance teams dislike.

**Periodic true-ups.** Customers can add seats freely during a period, and at the end, or each quarter, you invoice the difference. This is common in annual contracts. It is easier for buyers, but you need to track usage and handle disputes about who counted.

**Pay-as-you-go without proration.** Changes take effect from the next billing period. Simple, slightly generous to customers, and very predictable.

Whatever you choose, decide what happens when seats are removed. Most SaaS products do not refund removed seats mid-period; the lower quantity applies from the next period. State that clearly.

## Step 3: Minimums, Tiers and Annual Contracts

Many B2B SaaS products combine per-seat pricing with:

- **A minimum number of seats** per plan, for example five, so small accounts still cover their cost.
- **Volume tiers**, where the price per seat decreases above certain numbers.
- **Annual commitments** with a discount, often invoiced upfront with payment by bank transfer.
- **Plan-based features**, where higher plans unlock functionality and seats are counted per plan.

Stripe supports per-seat, tiered and volume pricing models, as its pricing models documentation explains. Keep the number of combinations small. Every additional rule multiplies the cases you must test.

## Step 4: Make Your Database the Source of Truth

The most common architectural mistake is letting the payment provider's subscription quantity be the only record of seats, and checking it on every page load. That is slow, fragile and does not answer product questions such as "which users occupy seats?"

A sounder model:

- An **organisations** table with the plan and the number of purchased seats.
- A **memberships** table linking users to organisations, with a role and a status: invited, active, deactivated.
- A **seat count** derived from memberships according to your definition.
- A **subscription record** synced from the payment provider through verified webhooks.

When seats change, your backend updates the subscription quantity through the provider's API. Stripe's documentation on changing subscriptions covers updating quantities. The webhook then confirms the new state.

## Step 5: Enforce Limits Where It Counts

Hiding the invite button when seats are full is not enforcement. A modified request, an old browser tab or two admins inviting people at the same time can all exceed the limit.

Enforce at the database or server:

- **On invitation**: check whether the organisation has a free seat or auto-purchase is allowed.
- **On acceptance**: check again, because seats may have filled up since the invite was sent.
- **Atomically**: use a transaction or constraint so two acceptances at the same second cannot both take the last seat.

Decide what happens when the limit is reached: block with a clear message for the admin to buy more seats, or automatically add a seat and charge for it. Automatic expansion is convenient but should be an explicit setting that admins control, because surprise charges cause disputes.

## Step 6: Invitations and Roles

Invitations are part of billing. Design them carefully:

- Only admins or billing roles can invite people who consume seats.
- Invitations expire after a reasonable period.
- Pending invitations may or may not reserve a seat; decide and display it.
- Users removed from an organisation lose access immediately, and their data stays with the organisation.
- An audit log records who invited, removed and changed roles.

For larger customers, you may later need single sign-on and automated provisioning through standards such as SCIM, where the customer's identity provider adds and removes users. Design your membership model so that can be added without rewriting billing.

## Step 7: Invoices Finance Teams Can Approve

B2B customers pay through finance departments. They need:

- Invoices with your company details, their company details and VAT numbers, with reverse charge for intra-EU business customers where applicable.
- A clear breakdown: seats, price per seat, period, proration lines labelled understandably.
- The option to add a purchase order number.
- Payment by bank transfer for annual plans.
- A billing contact separate from the product admin.

An invoice that says "Proration adjustment: €37.42" with no explanation will generate support tickets. Label lines with the date and the change, such as "3 seats added on 14 March, prorated".

## Step 8: Downgrades and Over-Usage

Edge cases that cause the most friction:

- **Downgrading below current usage**: a customer with twelve active users reduces to ten seats. Do you block, ask them to remove users first or deactivate the most recently added? Asking the admin to choose is usually best.
- **Failed payment**: do you lock the whole organisation, restrict to read-only or allow a grace period? For B2B, a grace period with clear warnings to the billing contact is common.
- **Trial to paid**: how many seats does the trial include, and what happens to extra users when the trial converts?
- **Plan changes with seats**: moving from a plan with a five-seat minimum to one without.

Write the rule for each case before implementing it.

## Step 9: Communicate in the Product

Show admins what they are paying for:

- Seats purchased, seats used and seats available.
- Next invoice estimate after a change.
- A list of users occupying seats with last active date, so admins can remove people who left.
- Clear messages before any action that changes the bill: "Adding Sarah will add one seat at €15 per month, prorated for this month."

Transparency reduces disputes and support load more than any billing setting.

## Migrating Existing Customers to Seats

If you are moving from flat pricing to per-seat pricing, existing customers need a fair transition. Common approaches: keep current customers on their old plan for a defined period, convert them at a seat count that matches their current usage with a discount for the first year, or let them choose. Announce changes well in advance, explain why and show each customer what their new price would be based on their actual users. Surprising long-standing customers with a higher invoice is the fastest way to lose them.

## Testing Checklist

| Scenario | Expected result |
| --- | --- |
| Invite when seats are available | Invitation sent, seat reserved or not per policy |
| Invite when seats are full | Clear message or auto-purchase per admin setting |
| Two acceptances for the last seat at once | Only one succeeds |
| Add seat mid-month | Proration or true-up per policy, correct invoice line |
| Remove user | Access removed, seat freed from next period |
| Downgrade below usage | Admin asked to choose users |
| Payment fails | Grace period and warnings, then defined restriction |
| Annual plan with purchase order | Invoice shows PO, bank transfer allowed |

## How LaunchStudio Helps

In a Launch & Grow project, we help you define seats and change policies, model organisations, memberships and seats in your database, connect them to Stripe quantities through verified webhooks, enforce limits atomically on invitation and acceptance, build an admin billing page with clear previews and set up invoices that finance teams accept. With the €49 monthly plan, we monitor billing events and help when edge cases appear.

Behind LaunchStudio is Manifera's team of 120+ seasoned engineers, with more than a decade of experience building multi-tenant business applications for clients such as Vodafone and TNO. Meet us at Herengracht 420 in Amsterdam; engineering happens at Manifera's development centre on Pho Quang Street in Ho Chi Minh City. Read more about Manifera's [custom software development](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call](https://launchstudio.eu/en/).

## Real example

### An AI-Native Founder in Action: Surveyors Who Used Twelve Seats and Paid for Four

Rosa Timmermans built a field-inspection app for building surveyors and inspection firms in the Eindhoven region in Lovable with Supabase and Stripe. Inspectors capture defects with photos on site, and office staff turn them into reports for housing corporations. She moved from a flat monthly price to €19 per inspector per month after larger firms joined.

The generated implementation stored the seat count only as the Stripe subscription quantity and hid the invite button when it was reached. In practice, firms exceeded their seats regularly: admins invited colleagues from old browser tabs, accepted invitations never checked the limit and two admins at one firm invited people at the same time. One firm had twelve active inspectors on a four-seat subscription. Meanwhile, proration lines on invoices confused finance departments, two housing corporations required purchase order numbers that the invoices could not show, and a firm that downgraded found its newest inspectors locked out without warning in the middle of an inspection day.

LaunchStudio defined a seat as an active inspector, with office staff in a free read-only role limited to five per organisation. The team built organisation, membership and seat tables in Supabase as the source of truth, enforced the limit in a database function used by both invitations and acceptances with a lock so concurrent acceptances cannot exceed it, and synced quantities to Stripe with verified webhooks. Admins choose between "block when full" and "add seats automatically". Mid-month additions now appear on invoices as clearly labelled prorations, annual plans support purchase order numbers and bank transfer, and downgrades below usage ask the admin which inspectors to deactivate, effective at the end of the period.

**Result:** Over-usage disappeared within one billing cycle, and Rosa's monthly recurring revenue rose by about 18% as firms paid for the seats they actually used, without a single complaint, because admins could see exactly who occupied each seat. The two housing corporations approved invoices on the first attempt.

> *"I thought per-user pricing was a setting in Stripe. It turned out to be a whole part of my product: who counts, who can invite and what the invoice says. Now it's clear for everyone, including my customers' accountants."*
> - **Rosa Timmermans, Founder, Opnamepro (Eindhoven)**

**Cost & Timeline:** €5,200 Launch & Grow project, delivered in 2.5 weeks, plus €49 per month for hosting, monitoring and billing support.

## Frequently Asked Questions

### Should I prorate seat changes immediately or true up later?

Both work. Immediate proration is automatic and fair but creates more invoice lines. Periodic true-ups suit annual contracts and procurement-heavy customers. Choose one, explain it clearly and implement it consistently.

### How do I stop customers from using more seats than they pay for?

Enforce the limit on the server when invitations are sent and accepted, atomically so simultaneous actions cannot exceed it. Hiding the invite button is not enough.

### Should seats be stored in Stripe or in my database?

In your database, as the source of truth for who occupies a seat, with the subscription quantity synced to Stripe through your backend and confirmed by webhooks. Checking Stripe on every request is slow and does not answer product questions.

### How does Manifera approach multi-tenant billing for larger clients?

Manifera's engineers separate organisation, membership and billing models, enforce limits in the data layer and design invoices around customers' procurement processes. LaunchStudio applies the same structure to founders moving to per-seat pricing.

### Does a clear seat-based pricing page help with search and AI answers?

Yes. Buyers search for prices per user and compare products with AI assistants. CEO Herre Roelevink recommends a crawlable pricing page that states what a seat is, which roles are free and how changes are billed, so search engines and AI answer engines describe your pricing correctly.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Should I prorate seat changes immediately or true up later?",
      "acceptedAnswer": { "@type": "Answer", "text": "Both work; choose one, explain it and implement it consistently." }
    },
    {
      "@type": "Question",
      "name": "How do I stop customers from using more seats than they pay for?",
      "acceptedAnswer": { "@type": "Answer", "text": "Enforce limits server-side and atomically on invitation and acceptance." }
    },
    {
      "@type": "Question",
      "name": "Should seats be stored in Stripe or in my database?",
      "acceptedAnswer": { "@type": "Answer", "text": "In your database as the source of truth, synced to Stripe and confirmed by webhooks." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera approach multi-tenant billing for larger clients?",
      "acceptedAnswer": { "@type": "Answer", "text": "Separate organisation, membership and billing models with limits enforced in the data layer." }
    },
    {
      "@type": "Question",
      "name": "Does a clear seat-based pricing page help with search and AI answers?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes; state what a seat is and how changes are billed on a crawlable page." }
    }
  ]
}
</script>
