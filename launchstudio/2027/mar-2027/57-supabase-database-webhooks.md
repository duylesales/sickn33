---
Title: "Supabase Database Webhooks: Automating an AI-Built App Without Losing Events or Leaking Keys"
Keywords: supabase database webhooks, supabase pg_net, supabase trigger edge function, supabase queues, supabase webhook secret, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: AI-Native Founder (Non-Technical)
---

# Supabase Database Webhooks: Automating an AI-Built App Without Losing Events or Leaking Keys

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Supabase Database Webhooks: Automating an AI-Built App Without Losing Events or Leaking Keys",
  "description": "How Supabase Database Webhooks work for AI-built apps: triggers built on pg_net, payloads, calling Edge Functions, keeping secret keys out of migrations with Vault, pg_net limitations, idempotency, monitoring failed calls, when to use Supabase Queues instead and how to test webhooks locally.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-03-29",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/supabase-database-webhooks" },
  "citation": [
    { "@type": "CreativeWork", "name": "Supabase Docs: Database Webhooks", "url": "https://supabase.com/docs/guides/database/webhooks" },
    { "@type": "CreativeWork", "name": "Supabase Docs: pg_net async networking", "url": "https://supabase.com/docs/guides/database/extensions/pg_net" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Queues", "url": "https://supabase.com/docs/guides/queues" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Edge Functions", "url": "https://supabase.com/docs/guides/functions" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Database functions", "url": "https://supabase.com/docs/guides/database/functions" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Local development", "url": "https://supabase.com/docs/guides/local-development" }
  ]
}
</script>

Supabase database webhooks are how many AI-built apps automate work: send a welcome email when a profile is created, create a customer in Stripe when someone signs up, notify Slack when an order is placed or start AI processing when a document is uploaded. Tools like Lovable and Bolt make it easy to set one up in a few clicks. What they rarely explain is what happens when the receiving service is down, when the same event arrives twice or when a secret key ends up in a migration file in Git. This guide explains how Supabase Database Webhooks work, where they can fail and how to make them reliable enough for a business.

## Key Takeaways

- **Database Webhooks send data to another system** whenever a row is inserted, updated or deleted.
- **They are triggers built on the pg_net extension**, which sends HTTP requests asynchronously, so database changes are not blocked.
- **pg_net has documented limitations**, including unlogged request tables, response data kept only 6 hours by default and a recommended maximum of about 200 requests per second.
- **Secret keys can end up in trigger definitions**; Supabase recommends Vault when creating webhooks from migrations.
- **Receivers must be idempotent and monitored**, because failures are easy to miss.
- **For critical background work, Supabase Queues** offers durable messages with guaranteed delivery.

## How Supabase Database Webhooks Work

Supabase's documentation describes Database Webhooks as a way to send real-time data from your database to another system whenever a table event occurs. You can hook into three events, INSERT, UPDATE and DELETE, and all events fire after the row is changed.

Under the hood, webhooks are a convenience wrapper around Postgres triggers that use the pg_net extension. pg_net is asynchronous, so a slow network request does not hold up the database change that caused it. Supabase currently supports HTTP webhooks sent as POST or GET requests with a JSON payload.

You can create a webhook in the Dashboard by choosing a table, the events and a destination, or directly in SQL as a trigger. A webhook can also call a Supabase Edge Function, which receives the payload as its request body.

## What the Payload Contains

The payload is generated automatically from the table record:

| Event | `type` | `record` | `old_record` |
|---|---|---|---|
| Insert | `INSERT` | The new row | null |
| Update | `UPDATE` | The row after the change | The row before the change |
| Delete | `DELETE` | null | The deleted row |

Each payload also includes the table and schema names. This is convenient, but it means the whole row is sent to the receiver, including columns you might not want to leave your database, such as personal data or internal notes. If the destination is an external service, consider a custom trigger function that sends only the fields it needs.

## Keeping Secret Keys Safe

To call an Edge Function securely, the webhook usually sends your project's secret key in a header. Supabase's documentation warns that when you add the secret key through the Dashboard, the webhook saves it in its trigger definition, so the key appears anywhere the trigger's SQL does, such as a database dump.

For webhooks created in migrations, Supabase recommends storing the project URL and secret key in Supabase Vault, outside migrations, and writing a trigger function that reads them from Vault and calls the function with pg_net. The documentation notes two details:

- The trigger function must be `security definer`, because roles such as `authenticated` cannot read Vault, so their inserts would otherwise fail.
- While a request waits in the queue, pg_net stores the decrypted key in its request table, where any role that can log in to the database can read it.

The practical lessons: never commit secret keys in migration files, limit who has database login access and rotate keys if a dump or migration containing them was shared.

## pg_net Limitations You Should Know

Supabase's pg_net documentation lists limitations that matter for business-critical automation:

- Requests and responses are stored in **unlogged tables**, which are not preserved during a crash or unclean shutdown.
- Response data is kept for **only 6 hours** by default.
- pg_net is **intended to handle at most about 200 requests per second**; higher rates can introduce instability.
- PATCH and PUT requests are not supported.
- It works with one database at a time, by default the `postgres` database.
- The pg_net API is in beta, and function signatures may change.

The documentation does not describe automatic retries for webhook calls. Design as if a failed call can be lost unless you notice and handle it.

## Updates Deserve Extra Care

Insert and delete events are easy to reason about. Update webhooks are where surprises happen, because many updates are not interesting to the receiver: a `last_seen_at` timestamp changing every few minutes, a background job touching a status column or an AI tool's migration rewriting every row. A webhook on every update can send thousands of calls in minutes and push pg_net toward its recommended limits. Fire update webhooks only when relevant columns change, by using a trigger condition in a custom trigger function, and test bulk updates in staging before running them in production.

## Making Receivers Reliable

Because delivery is not guaranteed in every situation, the receiving side must be robust:

- **Idempotency.** Processing the same event twice should not create two Stripe customers or send two welcome emails. Use the row's ID as an idempotency key and record which events you have processed.
- **Fast responses.** Return a success response quickly and do heavy work afterwards or in a queue. Slow receivers lead to timeouts.
- **Authentication.** Verify that requests come from your database, for example by checking a secret header, and reject everything else.
- **Validation.** Check that the payload has the shape you expect before acting on it.
- **Logging.** Log each event's ID and outcome, so you can answer "did this run?" when a customer asks.

## Monitoring Failed Calls

Supabase notes that the logging history of webhook calls is available in the `net` schema of your database, and offers a webhook debugging guide. Because responses are kept for only 6 hours by default, someone needs to look in time, or you need an automated check. Useful practices:

- A scheduled job that checks recent responses for errors and timeouts and alerts your team.
- A reconciliation job that compares source rows with the receiver's records, for example profiles without a Stripe customer ID, and repairs gaps.
- Error tracking in Edge Functions that receive webhooks.

## Typical Automations in AI-Built Apps

Most founders use database webhooks for a handful of recurring jobs. Each has its own risk:

- **Welcome and onboarding emails.** Low risk, but duplicates look unprofessional. Record that the email was sent and check before sending.
- **Creating customers in Stripe or a CRM.** Duplicates cause billing confusion and messy reports. Use idempotency keys and store the external ID on the row.
- **Notifications to Slack or Teams.** Low risk; a lost message is rarely a problem. A simple webhook is fine.
- **Starting AI processing on uploads.** Costly and slow. Hand the work to a queue so it can be retried, rate limited and tracked.
- **Syncing data to analytics or search.** Missed events lead to stale data. Combine webhooks with a periodic full sync.
- **Sending order confirmations or invoices.** Business-critical. Use a queue, retries and a reconciliation check.

Write down, for each automation, what happens if an event is lost and what happens if it runs twice. The answers tell you how much reliability it needs.

## When You Do Not Need a Webhook at All

Some automations never need to leave the database. Updating a counter, writing an audit log entry, setting an `updated_at` timestamp or copying data into a summary table can be done with an ordinary Postgres trigger function, which runs inside the same transaction as the change. It either succeeds together with the change or rolls back with it, so nothing is lost. Use webhooks only when another system genuinely needs to know about the change.

## Treat Webhooks as Code

Webhooks created by clicking in the Dashboard of a production project are invisible in your repository, just like other dashboard changes. When you move to migrations with the Supabase CLI, define webhooks and their trigger functions in migration files too, with secrets read from Vault. That way, staging and production have the same automations, changes are reviewed in pull requests and a new environment can be created without guessing which triggers exist.

## When to Use Supabase Queues Instead

For work that must not be lost, such as billing actions, sending contracts or processing paid orders, a durable queue is a better fit. Supabase Queues is a Postgres-native message queue built on the pgmq extension, with guaranteed message delivery and exactly-once delivery to a consumer within a visibility window, according to Supabase's documentation.

| Need | Database Webhook | Supabase Queues |
|---|---|---|
| Simple notification, e.g. Slack message | Good fit | More than needed |
| Calling an external API on every insert | Fine with idempotency and monitoring | Better for critical actions |
| Guaranteed processing of paid orders | Risky on its own | Good fit |
| Controlling throughput during spikes | Limited | Good fit |
| Retrying failed work | Manual | Built into the consume pattern |

A common pattern combines both: a trigger writes a message to a queue, and a worker or scheduled Edge Function processes messages, retrying failures and recording results.

## Testing Webhooks Locally

When you use the Supabase CLI for local development, Postgres runs inside a Docker container. Supabase's documentation points out that `localhost` in a webhook URL refers to the container itself, not your machine. To reach an app or Edge Function on your machine, use `host.docker.internal`, for example `http://host.docker.internal:54321/functions/v1/my-function-name`. Testing webhooks locally before deploying them avoids discovering broken automations in production.

## A Checklist for Every Automation

- Is it defined in a migration, without secret keys in the SQL?
- Does the payload contain only the fields the receiver needs?
- Does the receiver authenticate the request and validate the payload?
- Is the receiver idempotent?
- Is a failure visible to someone within hours, not weeks?
- For critical work, is there a queue with retries and a reconciliation job?

## Common Mistakes With Supabase Database Webhooks

- Saving the secret key in a webhook created in a migration or a shared dump.
- Sending entire rows with personal data to external services.
- Receivers that are not idempotent, causing duplicate emails or customers.
- No monitoring of failed calls before response data expires.
- Using webhooks alone for critical billing or order processing.
- Using `localhost` in local webhook URLs and assuming the webhook is broken.

## How LaunchStudio Helps

LaunchStudio reviews the automations in your AI-built Supabase app: moving secret keys to Vault, slimming payloads, making receivers idempotent and authenticated, adding monitoring and reconciliation jobs, moving critical work to Supabase Queues and testing everything locally and in staging.

LaunchStudio is powered by Manifera, whose team of more than 120 engineers builds integrations and backend systems for clients in Europe and Asia. Manifera works from Herengracht 420 in Amsterdam and from Tras Street in Singapore. Learn more about [Manifera's custom software development](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call with LaunchStudio](https://launchstudio.eu/en/).

## Example Scenario

### An AI-Native Founder in Action: Duplicate Customers and a Key in Git

*Illustrative scenario: a composite of issues LaunchStudio commonly finds in projects like this, not a specific client.*

A founder in Delft runs a subscription box business built with Bolt and Supabase. A database webhook calls an Edge Function to create a Stripe customer and send a welcome email for every new profile. Some customers have two Stripe customers and received two emails; others have none. The webhook was created in a migration with the secret key in plain text, and the repository was shared with two freelancers.

LaunchStudio rotates the exposed key, moves the URL and key to Vault, rewrites the trigger function to send only the profile ID, makes the Edge Function idempotent using the profile ID, moves Stripe customer creation to Supabase Queues with retries and adds a nightly reconciliation job that finds profiles without a Stripe customer.

**Result:** every customer gets exactly one Stripe customer and one welcome email, failures are retried and reported and no secret keys remain in the repository.

**Cost & Timeline:** within the Launch Ready range (from €800 to €3,500, fixed price), typically one to two weeks.

## Frequently Asked Questions

### (Scenario: automating actions on new rows) What are Supabase Database Webhooks?

Triggers that send an HTTP request with a JSON payload to another system when a row is inserted, updated or deleted, using the pg_net extension.

### (Scenario: duplicate emails or customers) Why does my webhook action run twice?

Receivers can see the same event more than once, for example after retries or updates. Make them idempotent using the row ID.

### (Scenario: webhook created in a migration) How do I keep the secret key out of Git?

Store the project URL and secret key in Supabase Vault and read them in a security definer trigger function, as Supabase recommends.

### (Scenario: building reliable automations) Can Manifera build integrations for my Supabase app?

Yes. Manifera's engineers build backend integrations and background processing, and LaunchStudio applies this to AI-built Supabase apps.

### (Scenario: critical order processing) Should I use webhooks or Supabase Queues?

Use webhooks for simple notifications. For work that must not be lost, use Supabase Queues with retries and monitoring.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What are Supabase Database Webhooks?",
      "acceptedAnswer": { "@type": "Answer", "text": "pg_net-based triggers that send HTTP requests on row changes." }
    },
    {
      "@type": "Question",
      "name": "Why does my webhook action run twice?",
      "acceptedAnswer": { "@type": "Answer", "text": "Events can repeat; make receivers idempotent using the row ID." }
    },
    {
      "@type": "Question",
      "name": "How do I keep the secret key out of Git?",
      "acceptedAnswer": { "@type": "Answer", "text": "Use Supabase Vault and a security definer trigger function." }
    },
    {
      "@type": "Question",
      "name": "Can Manifera build integrations for my Supabase app?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, through LaunchStudio for AI-built Supabase apps." }
    },
    {
      "@type": "Question",
      "name": "Should I use webhooks or Supabase Queues?",
      "acceptedAnswer": { "@type": "Answer", "text": "Webhooks for notifications; Queues for critical work." }
    }
  ]
}
</script>
