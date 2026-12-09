---
Title: "Business Logic Vulnerabilities in AI-Built Apps: The Bugs Scanners Never Find"
Keywords: business logic vulnerabilities, business logic flaws ai-built apps, logic flaw security testing, coupon abuse negative quantity, workflow bypass vulnerability, LaunchStudio, Manifera
Buyer Stage: Awareness
Target Persona: AI-Native Founder (Non-Technical)
---

# Business Logic Vulnerabilities in AI-Built Apps: The Bugs Scanners Never Find

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Business Logic Vulnerabilities in AI-Built Apps: The Bugs Scanners Never Find",
  "description": "What business logic vulnerabilities are and why they are common in apps built with Lovable, Bolt, v0 or Cursor: trusting client-side prices and states, skipping workflow steps, negative quantities, coupon and trial abuse, limits that are only enforced in the interface and race conditions, plus how to find and fix them with server-side rules, state machines and abuse-case testing.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-02-11",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/business-logic-vulnerabilities" },
  "citation": [
    { "@type": "CreativeWork", "name": "OWASP Community: Business Logic Vulnerability", "url": "https://community.owasp.org/vulnerabilities/Business_logic_vulnerability" },
    { "@type": "CreativeWork", "name": "PortSwigger Web Security Academy: Business Logic Vulnerabilities", "url": "https://portswigger.net/web-security/logic-flaws" },
    { "@type": "CreativeWork", "name": "MITRE CWE-840: Business Logic Errors", "url": "https://cwe.mitre.org/data/definitions/840.html" },
    { "@type": "CreativeWork", "name": "OWASP Web Security Testing Guide", "url": "https://owasp.org/projects/web-security-testing-guide" },
    { "@type": "CreativeWork", "name": "OWASP API Security Top 10 2023", "url": "https://api-security.owasp.org/editions/2023/en/0x11-t10/" }
  ]
}
</script>

Business logic vulnerabilities are the security problems that no scanner will find in your AI-built app, because nothing is technically broken. The code does exactly what it was written to do. The problem is what it allows: ordering minus three items to receive a refund, applying the same discount code fifty times, approving your own expense claim, skipping the payment step by calling the "confirm order" endpoint directly, or creating unlimited trial accounts to avoid ever paying.

These flaws are especially common in apps built with Lovable, Bolt, v0 and Cursor, because AI tools build the happy path users click through, and often enforce rules only in the interface. This guide explains the typical categories, how to find them in your own product and how to fix them properly.

## Key Takeaways

- **Business logic flaws abuse legitimate features** in unintended ways. Automated scanners rarely detect them.
- **Rules enforced only in the browser are not rules.** Prices, limits, states and permissions must be checked on the server.
- **Workflows need explicit state machines**, so steps cannot be skipped or repeated.
- **Think in abuse cases**: for every feature, ask how someone could use it to gain money, access or resources.
- **Concurrency matters**: limits that are checked and then updated separately can be bypassed with parallel requests.
- **Test business rules directly**, with automated tests that try to break them.

## What Makes Logic Flaws Different

The OWASP description of business logic vulnerabilities emphasises that they arise from flaws in the design and implementation of an application's rules, not from coding errors like injection. PortSwigger's Web Security Academy describes them as flaws that let attackers elicit unintended behaviour, often by assuming users will only interact with the application in expected ways. MITRE groups them under CWE-840, business logic errors.

Because each product's rules are unique, there is no generic signature to scan for. A scanner does not know that quantities should be positive, that a manager should not approve their own request or that a free trial should be available once per company. Only someone who understands the business can define what "wrong" looks like.

## Category 1: Trusting Values From the Client

The most common flaw in AI-built apps: the browser sends a value the server should have calculated or verified.

- **Prices and totals** sent with the order, so a modified request pays €1 for a €100 product.
- **Discount percentages** sent from the client instead of looked up from the code.
- **User roles or plan levels** sent in requests and trusted by the backend.
- **Quantities and durations** accepted without range checks, allowing negative or huge values.

The fix is simple to state: the server calculates everything that matters from trusted data. The client sends identifiers and choices, such as product ID, quantity and coupon code; the server looks up prices, validates the coupon and computes the total.

## Category 2: Skipping or Repeating Workflow Steps

Multi-step flows, such as checkout, onboarding, approvals or KYC, are often implemented as separate endpoints or database updates that the interface calls in order. Nothing stops someone from calling step four without completing step three.

Examples:

- Calling "mark order as paid" or "confirm booking" without a successful payment.
- Accessing premium features before the subscription webhook confirmed payment.
- Submitting an expense for approval, then editing the amount after approval.
- Replaying a "redeem voucher" request multiple times.

The fix is an explicit state machine: each record has a status, and the server allows only defined transitions, such as `draft` to `submitted` to `approved` to `paid`, each with conditions. Approved records become immutable, or changes reset the status. Payment confirmation comes only from verified webhooks or server-side checks with the payment provider.

## Category 3: Limits Enforced Only in the Interface

Plans and features often have limits: five projects on the free plan, three team members, 100 AI generations a month, one trial per company. AI-generated code frequently hides the "create" button when the limit is reached, while the API happily accepts more.

| Limit | Interface-only enforcement | Server-side enforcement |
| --- | --- | --- |
| Projects per plan | Button disabled at five | Insert rejected by function or policy when count reaches plan limit |
| Team seats | Invite form hidden | Invite endpoint checks seats against subscription |
| AI usage | Counter shown in UI | Usage checked and incremented atomically before each call |
| Trials | One trial per signup | Trials tied to verified email domain, payment method or company |
| Downloads | Button disabled after limit | Download endpoint checks and records each use |

## Category 4: Coupon, Referral and Trial Abuse

Promotions are logic, and logic can be abused:

- Stacking discount codes that should be exclusive.
- Reusing single-use codes through parallel requests.
- Referring yourself with new email addresses for credits.
- Creating new accounts endlessly for new trials or free credits.
- Applying percentage discounts after price changes in a way that yields negative totals.

Define rules explicitly: which codes combine, how many uses per customer, minimum order values and what identifies "the same customer". Enforce them on the server, record redemptions in a table with unique constraints and review promotion usage weekly after launch.

## Category 5: Race Conditions in Business Rules

Many rules follow a check-then-act pattern: check if a voucher is unused, then mark it used; check the balance, then deduct. If two requests arrive at the same moment, both checks can pass before either update happens. The result: double redemptions, negative balances and overbooked slots.

Use database guarantees: unique constraints, conditional updates such as "update where status is unused" that report how many rows changed, row locks inside transactions or atomic increments. The rule must be enforced where concurrency is controlled, which is usually the database.

## Category 6: Authorisation Inside Business Processes

Permissions are often checked for viewing records, but not for actions within processes. Can a team member approve their own request? Can a seller change the payout account on another seller's listing? Can a user who left the organisation still complete a pending action from an old email link? These are logic questions as much as access control questions, and they belong to the OWASP API Security Top 10's concerns about authorisation at object and function level.

## Category 7: Time, Currency and Rounding

Some logic flaws hide in numbers and calendars. Prices stored as floating point values can round differently in the browser and on the server, leaving tiny differences that add up or let crafted values slip through. Discounts applied before or after VAT produce different totals, and inconsistent ordering lets someone combine them in their favour. Currency conversions with stale exchange rates can be exploited by switching currencies at the right moment.

Time-based rules are similar. Cancellation windows, trial periods, early-bird prices and booking cut-offs depend on whose clock and which time zone. If the rule uses the browser's time, a user can change their device clock. If it uses the server's time in UTC while customers think in Amsterdam time, rules fire an hour early or late around daylight saving changes.

Store money as integers in the smallest unit, such as cents, calculate on the server with one agreed order of operations and use server time with explicit time zones for every rule that depends on dates.

## How to Find Logic Flaws in Your Product

The OWASP Web Security Testing Guide includes a section on business logic testing. For a founder, a practical approach:

1. **List the money and access paths**: payments, refunds, credits, discounts, roles, invitations, approvals, limits.
2. **For each, write abuse cases**: "As a user, I try to pay less", "I try to get admin rights", "I try to use more than my plan allows", "I try to skip verification".
3. **Try them with tools beyond the interface**: browser developer tools to modify requests, repeating requests quickly and calling endpoints out of order.
4. **Check the server code** for each rule: where is it enforced, and can it be bypassed?
5. **Turn every confirmed abuse case into an automated test.**

Even an afternoon of this exercise usually finds something in an AI-built app.

## Designing Logic That Holds Up

- Keep business rules in one place on the server, such as database functions, Edge Functions or a service layer, not scattered across components.
- Use database constraints for invariants: positive quantities, unique redemptions, valid status values.
- Record important events, such as status changes, redemptions and approvals, in an audit table.
- Make destructive and financial actions idempotent and reversible where possible.
- Alert on anomalies: many redemptions from one account, refunds above a threshold, sudden plan limit bypasses.

## A Worked Example: The Negative Quantity Refund

A webshop for event equipment rental let customers adjust quantities in the cart. The cart total was calculated in the browser and sent to an Edge Function that created a Stripe payment for that amount. A customer discovered that entering a negative quantity for one item reduced the total, and with a large enough negative number, the order went through with a very low payment.

The fix moved all calculations to the server: the function receives product IDs and quantities, validates that quantities are positive integers within stock limits, looks up prices and discounts, computes the total and creates the payment. A database constraint rejects non-positive quantities. Order totals are recalculated and compared when the payment webhook arrives.

## Prompting AI Tools for Logic Safety

When building features with AI tools, state the rules explicitly and ask for server-side enforcement: "Calculate prices on the server. Reject quantities below 1. Enforce plan limits in the database function, not only in the UI. Implement order status as a state machine with allowed transitions." Afterwards, ask the assistant to list the ways a user might abuse the feature, and check that each one is blocked.

## Common Mistakes Leading to Logic Flaws

- Totals, discounts or roles accepted from the client.
- Buttons hidden instead of actions blocked.
- Status fields updated freely without transition rules.
- Single-use codes checked and marked used in separate steps.
- Approvals without separation of duties.
- No monitoring of promotions, refunds or limit usage.

## How LaunchStudio Helps

In a Launch Ready project, we map your money and access paths, run abuse-case testing against your app and API, move business rules to the server with state machines and database constraints, fix race conditions and add automated tests for every confirmed abuse case. It complements automated scanning, which cannot find these issues.

LaunchStudio is backed by Manifera's 120+ engineers, who build transactional systems for commerce, logistics and finance clients. Meet us at Herengracht 420 in Amsterdam, or at Manifera's offices on Tras Street in Singapore and Pho Quang Street in Ho Chi Minh City. Browse [Manifera's portfolio](https://www.manifera.com/portfolio/) or [plan a 15-minute call](https://launchstudio.eu/en/).

## Real example

### An AI-Native Founder in Action: Free Lessons for Anyone Who Asked Twice

Daan Tromp built a booking platform for tennis and padel clubs around Amersfoort and Barneveld in Lovable with Supabase and Mollie. Members buy lesson packages and book courts, and new members receive a voucher for a free trial lesson. After a busy spring, one club's treasurer noticed that the number of free trial lessons was several times higher than the number of new members, and that some members had more lesson credits than they had ever paid for.

LaunchStudio's abuse-case session found three logic flaws. The trial voucher was checked and marked as used in two separate steps, so tapping "redeem" repeatedly created several free lessons. Lesson credits were added by an endpoint that the interface called after the Mollie checkout redirect, without verifying payment, so calling it directly added credits for free. And members could cancel a booked lesson after the start time and still receive their credit back, because the cancellation window was only checked in the interface.

The team made voucher redemption a single conditional update with a unique constraint, moved credit allocation to the verified Mollie webhook, implemented bookings and packages as state machines with server-side rules for cancellation windows and added an audit log of all credit changes. Automated tests now attempt each abuse case. A weekly report shows clubs any unusual credit activity.

**Result:** Free lessons now match new members exactly, credits match payments and the club treasurer could reconcile the season's accounts for the first time without manual corrections.

> *"Nothing was crashing, so I thought everything was fine. The app was just very generous to anyone who pressed buttons in the wrong order."*
> - **Daan Tromp, Founder, BaanBoeker (Amersfoort)**

**Cost & Timeline:** €2,600 Launch Ready project, completed in 7 working days.

## Frequently Asked Questions

### What is a business logic vulnerability?

It is a flaw in how an application's rules are designed or enforced, letting users abuse legitimate features, such as paying less, skipping steps or exceeding limits, without any technical error.

### Why don't security scanners find logic flaws?

Scanners look for generic technical patterns. They do not know your business rules, such as that quantities must be positive or that vouchers are single use.

### How do I prevent workflow steps from being skipped?

Implement each process as a server-side state machine with allowed transitions and conditions, and confirm payments only through verified webhooks or server checks.

### How does Manifera test business logic in client systems?

Manifera's engineers define abuse cases with clients, enforce rules server-side with constraints and state machines and automate tests for each case. LaunchStudio applies this to AI-built apps.

### Do logic flaws affect SEO or AI recommendations?

Indirectly. CEO Herre Roelevink notes that abused promotions and billing errors lead to complaints and negative reviews, which search engines and AI assistants pick up when people research your product.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is a business logic vulnerability?",
      "acceptedAnswer": { "@type": "Answer", "text": "Abuse of legitimate features because rules are flawed or not enforced." }
    },
    {
      "@type": "Question",
      "name": "Why don't security scanners find logic flaws?",
      "acceptedAnswer": { "@type": "Answer", "text": "Scanners do not know your business rules." }
    },
    {
      "@type": "Question",
      "name": "How do I prevent workflow steps from being skipped?",
      "acceptedAnswer": { "@type": "Answer", "text": "Server-side state machines and verified payment confirmation." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera test business logic in client systems?",
      "acceptedAnswer": { "@type": "Answer", "text": "Abuse cases, server-side enforcement and automated tests." }
    },
    {
      "@type": "Question",
      "name": "Do logic flaws affect SEO or AI recommendations?",
      "acceptedAnswer": { "@type": "Answer", "text": "Indirectly, through complaints and reviews." }
    }
  ]
}
</script>