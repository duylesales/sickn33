---
Title: "Race Conditions in AI-Generated Code: Double Bookings and Overspent Credits"
Keywords: race conditions in ai-generated code, race conditions ai generated code, double booking bug, postgres select for update, atomic credit deduction, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: Technical Solo Founder / Indie Hacker
---

# Race Conditions in AI-Generated Code: Double Bookings and Overspent Credits

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Race Conditions in AI-Generated Code: Double Bookings and Overspent Credits",
  "description": "Why apps built with Lovable, Bolt, Cursor and Claude Code break when two things happen at the same moment: the check-then-act pattern, double bookings, overspent credits, duplicate orders and inventory below zero, and the database techniques that fix them, from unique constraints and atomic updates to row locks, exclusion constraints and isolation levels, plus how to test concurrency before launch.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-22",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/race-conditions-ai-generated-code" },
  "citation": [
    { "@type": "CreativeWork", "name": "PostgreSQL Documentation: Explicit Locking", "url": "https://www.postgresql.org/docs/current/explicit-locking.html" },
    { "@type": "CreativeWork", "name": "PostgreSQL Documentation: Transaction Isolation", "url": "https://www.postgresql.org/docs/current/transaction-iso.html" },
    { "@type": "CreativeWork", "name": "PostgreSQL Documentation: Exclusion Constraints", "url": "https://www.postgresql.org/docs/current/ddl-constraints.html#DDL-CONSTRAINTS-EXCLUSION" },
    { "@type": "CreativeWork", "name": "OWASP Web Security Testing Guide: Business Logic Testing", "url": "https://wstg.owasp.org/latest/14-Business_Logic/" }
  ]
}
</script>

Two climbers book the last slot for Saturday at 10:00. Both get a confirmation. One user with 10 AI credits fires off five requests in parallel and gets 50 credits' worth of work. A webshop sells 12 units of a product it had 10 of. None of these bugs show up when you test alone, clicking carefully through your app. They appear when real users, real networks and real scripts do things at the same moment. Race conditions in AI-generated code are one of the most common production bugs we fix, and one of the least visible during development.

This guide explains why they happen, where they hide and how to fix them in the database, where they belong.

## Key Takeaways

- **Most race conditions follow one pattern**: check a condition, then act on it, with a gap in between.
- **The browser cannot prevent them.** Disabling a button reduces accidents; it does not stop parallel requests.
- **The database is the right place to enforce invariants**: unique constraints, atomic updates, row locks and exclusion constraints.
- **Business-critical operations should be atomic**, executed in one statement or one transaction.
- **Test concurrency deliberately**, with parallel requests against a staging environment.

## The Check-Then-Act Pattern

AI tools write code that reads naturally:

1. Read how many places are left for a slot.
2. If at least one, insert a booking.
3. Return success.

When two requests run this code at the same time, both read "one place left", both insert a booking and both return success. The gap between check and act, often only milliseconds, is enough. On a busy Monday morning, with an app used by hundreds of people, it happens daily.

The same pattern appears everywhere:

- **Credits**: read balance, if enough, run the job, then subtract.
- **Inventory**: read stock, if available, create the order, then decrement.
- **Unique usernames**: check if taken, then create.
- **Coupons with a redemption limit**: count redemptions, if below limit, redeem.
- **Invitations**: check seats available, then add a member.
- **Payments**: check if an order is paid, then mark it paid and send goods.

## Why AI-Generated Code Is Especially Prone

Generated code often runs business logic in the browser or in server functions as separate API calls: one call to read, another to write. Each call is a separate transaction. Nothing ties them together. Supabase's client makes this especially natural, because reading and writing tables from the frontend is easy and fast to prompt.

Testing in a preview environment with one user never reveals the issue. Even automated tests usually run sequentially.

## Fix 1: Let a Constraint Say No

The simplest and strongest fix is a database constraint that makes the invalid state impossible:

- **Unique constraint**: one booking per slot and seat, one redemption per user per coupon, one username per account. If two inserts race, one fails with a uniqueness violation, which your code turns into a clear message.
- **Check constraint**: `credits >= 0` or `stock >= 0`. An update that would go negative fails.
- **Exclusion constraint**: for time ranges, such as rooms or equipment, PostgreSQL's exclusion constraints, described in its documentation, can prevent overlapping bookings for the same resource.

Constraints work no matter which code path performs the write, including future prompts and admin tools.

## Fix 2: Atomic Updates

Instead of reading a value and writing a new one, let the database do both in one statement:

```sql
update credit_balances
set credits = credits - 5
where user_id = $1 and credits >= 5
returning credits;
```

If the statement updates a row, the deduction succeeded. If it updates nothing, the user did not have enough credits. No gap, no race. The same applies to stock and seat counters.

## Fix 3: Row Locks for Multi-Step Operations

Some operations need several steps: check a slot, create a booking, update a counter, create a payment record. Wrap them in a transaction and lock the relevant row first. PostgreSQL's explicit locking documentation describes `SELECT ... FOR UPDATE`, which locks selected rows until the transaction ends. A second transaction trying to lock the same slot waits until the first finishes, then sees the updated state.

In Supabase, the practical way to run such transactions from your app is a database function called through RPC, or server code using a direct database connection. A sequence of separate Supabase client calls from the browser cannot hold a lock across them.

Keep transactions short. Never call external APIs, such as a payment provider or an AI model, while holding a lock.

## Fix 4: Choose the Right Isolation Level When Needed

PostgreSQL's default isolation level, Read Committed, is fine for most operations combined with constraints, atomic updates and row locks. For complex invariants spanning many rows, stronger isolation such as Serializable can detect conflicts automatically, at the cost of transactions occasionally failing and needing a retry. PostgreSQL's documentation on transaction isolation explains the trade-offs. Use it deliberately, with retry logic, rather than by default.

## Fix 5: Idempotency for Retries and Double Clicks

Not every duplicate is a race between two users. Often it is one user double-clicking, a mobile app retrying after a timeout or a webhook delivered twice. Make operations idempotent: the client sends a unique request ID, and the server stores it with the result. If the same ID arrives again, return the stored result instead of repeating the work. Combine with a unique constraint on the request ID.

## Fix 6: Reserve, Then Confirm

For flows with payment, such as booking a slot that requires a deposit:

1. Create a reservation that holds the slot for a short time, protected by a constraint.
2. Send the user to payment.
3. On the verified payment webhook, confirm the reservation.
4. Release expired reservations with a scheduled job.

This avoids both double bookings and holding locks while the user is at their bank.

## Races With External Systems

Some races involve systems outside your database. A payment provider sends a webhook while the user's browser also returns to your success page, and both try to fulfil the order. An inventory sync from a supplier updates stock while customers are buying. A scheduled job sends reminders while a user is cancelling.

The same principles apply. Choose one authoritative path for each state change, for example the verified webhook for payment confirmation, and make every other path read-only or idempotent. For syncs, apply changes as atomic updates relative to the current value, or use version numbers so a stale update is rejected rather than overwriting newer data. For jobs, lock or mark records being processed so two runs cannot handle the same record.

## Optimistic Concurrency for Editing

When two people edit the same record, for example a planner and a colleague changing the same job, the last save silently overwrites the first. Add a version or `updated_at` check: the update succeeds only if the record has not changed since it was loaded. If it has, show the user what changed and let them decide. This is called optimistic concurrency control, and it prevents lost updates without locking records while people are thinking.

## Explaining Races to Non-Technical Co-Founders

If you need to justify the work, describe it in business terms: "Today, two customers can buy the last item at the same time and both get a confirmation. Fixing it means the database, not the app screen, decides who gets it." Most co-founders immediately understand why that matters on a launch day, a sale or a booking peak.

## Where to Look in Your Codebase

Search for these patterns:

- Reads followed by writes in separate calls, especially involving counts, balances, stock or limits.
- Business rules in frontend code: "if remaining > 0 then insert".
- Missing unique constraints on natural keys: booking slot plus seat, user plus coupon, email.
- Counters stored as columns and updated by reading and writing the whole value.
- Webhook handlers without idempotency.

## How to Test Concurrency

You can reproduce most race conditions with a small script against staging:

| Test | How | Expected |
| --- | --- | --- |
| Last slot | 10 parallel booking requests for a slot with 1 place | Exactly 1 succeeds |
| Credits | 10 parallel jobs costing 5 with a balance of 10 | Exactly 2 succeed, balance 0 |
| Coupon limit | 20 parallel redemptions of a code limited to 5 | Exactly 5 succeed |
| Double click | Same request ID sent twice | One effect, same response |
| Webhook replay | Same event delivered three times | One state change |

Run these whenever you change the related code. Many teams add them to their automated test suite.

## Communicating Failures to Users

When a constraint stops a race, one user gets an error. Make it friendly and specific: "Sorry, someone just booked the last place for 10:00. Here are the next available slots." Turn database errors into clear messages rather than generic failures. Users accept losing a race; they do not accept a confirmation that turns out to be false.

## Prompting for Safe Concurrency

AI tools follow explicit instructions well. Add rules such as: "Critical operations, bookings, credit deductions, stock changes and redemptions, run in a single database function with constraints and atomic updates. Never check and write in separate client calls." When asking for a new feature that touches limited resources, mention concurrency in the prompt itself.

## Monitoring for Races in Production

Log constraint violations on critical tables. A sudden increase can indicate a busy period, a bug or someone abusing your API with parallel requests. For credits and balances, a nightly reconciliation comparing the balance with the sum of transactions catches drift early.

## How LaunchStudio Helps

In a Launch Ready project, we find check-then-act patterns in your code, move critical operations into atomic database functions, add unique, check and exclusion constraints, implement idempotency for retries and webhooks, design reserve-then-confirm flows for paid bookings and add concurrency tests. Your interface stays the same; it just stops lying under pressure.

LaunchStudio is powered by Manifera, a software development company with 11+ years of experience building transactional systems for European businesses. Meet us at Herengracht 420 in Amsterdam; engineering is done at Manifera's development centre on Pho Quang Street in Ho Chi Minh City. Learn more about [Manifera's custom software development](https://www.manifera.com/services/custom-software-development/) or [estimate your project](https://launchstudio.eu/#calculator).

## Real example

### An AI-Native Founder in Action: A Climbing Gym Where Saturday Slots Filled Twice

Fleur Coenen built a slot-booking app for bouldering and climbing gyms in South Limburg with Bolt and Supabase. Because gyms limit how many people can climb at once, members book 2-hour slots; popular Saturday morning slots fill within minutes when booking opens on Wednesday evening. Members also buy 10-visit cards stored as credits.

Every Saturday, gym staff found more climbers than places. On busy slots, up to six members too many had confirmations. Some members had negative visit credits after booking several slots quickly from two devices. The generated code read the slot's remaining places and the member's credits in the browser, then inserted a booking and updated the credit balance in separate calls.

LaunchStudio moved booking into a single database function called through RPC. It locks the slot row, checks capacity, inserts the booking and deducts one credit with an atomic update guarded by `credits >= 1`, all in one short transaction. A unique constraint prevents the same member from booking the same slot twice, and a check constraint keeps credits from going below zero. The booking button sends a request ID for idempotency. When the last place is taken, members see the next available slots instead of an error. A concurrency test sending 30 parallel bookings for a slot with 5 places now runs on every release, and a nightly job reconciles credit balances with credit transactions.

**Result:** The next Wednesday evening, more than 600 bookings were made in the first ten minutes without a single overbooking or negative balance. Gym staff stopped turning away members with confirmations.

> *"Everything worked when I tested it, because I was booking alone. On Wednesday evening, hundreds of climbers press the same button in the same second. Now the database decides who gets the last spot, and it never gives it away twice."*
> - **Fleur Coenen, Founder, Klimslot (Heerlen)**

**Cost & Timeline:** €2,050 Launch Ready project, completed in 6 working days.

## Frequently Asked Questions

### What is a race condition in simple terms?

Two or more operations run at the same time and interfere, because each checks a condition and then acts, assuming nothing changed in between. The result can be double bookings, negative balances or duplicate orders.

### Can I fix race conditions in the frontend?

You can reduce accidental duplicates by disabling buttons and sending request IDs, but you cannot prevent races there. Enforce rules in the database with constraints, atomic updates and transactions.

### Do Supabase RLS policies prevent race conditions?

No. RLS controls who can access which rows, not whether concurrent operations keep your business rules consistent. You still need constraints, atomic statements or locks.

### How does Manifera approach concurrency in transactional systems?

Manifera's engineers enforce business invariants in the database, keep transactions short, design idempotent APIs and test concurrency explicitly. LaunchStudio applies these patterns to founders' booking, credit and ordering features.

### Can booking errors affect my reputation online?

Yes. Overbookings and wrong confirmations lead to frustrated reviews and social posts that search engines and AI answer engines pick up. CEO Herre Roelevink stresses that reliability under pressure, such as on launch days and booking peaks, is what customers remember and talk about.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is a race condition in simple terms?",
      "acceptedAnswer": { "@type": "Answer", "text": "Concurrent operations interfere because each checks then acts assuming nothing changed." }
    },
    {
      "@type": "Question",
      "name": "Can I fix race conditions in the frontend?",
      "acceptedAnswer": { "@type": "Answer", "text": "No; enforce rules in the database with constraints, atomic updates and transactions." }
    },
    {
      "@type": "Question",
      "name": "Do Supabase RLS policies prevent race conditions?",
      "acceptedAnswer": { "@type": "Answer", "text": "No; RLS controls access, not concurrency." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera approach concurrency in transactional systems?",
      "acceptedAnswer": { "@type": "Answer", "text": "Database-enforced invariants, short transactions, idempotent APIs and concurrency tests." }
    },
    {
      "@type": "Question",
      "name": "Can booking errors affect my reputation online?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes; overbookings lead to negative reviews that shape online perception." }
    }
  ]
}
</script>
