---
Title: "Lovable Calendly Integration: Booking Webhooks You Can Trust in Production"
Keywords: lovable calendly integration, calendly webhook signature, calendly reschedule webhook, calendly api supabase, calendly embed lovable app, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: AI-Native Founder (Non-Technical)
---

# Lovable Calendly Integration: Booking Webhooks You Can Trust in Production

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Lovable Calendly Integration: Booking Webhooks You Can Trust in Production",
  "description": "A practical guide to a production-ready Lovable Calendly integration: embedding the scheduler, receiving invitee webhooks in a Supabase Edge Function, verifying the Calendly-Webhook-Signature header, handling reschedules, duplicates and retries, and protecting the personal data in booking payloads.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-03-02",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/lovable-calendly-integration" },
  "citation": [
    { "@type": "CreativeWork", "name": "Calendly Developer: Webhooks Overview", "url": "https://developer.calendly.com/docs/webhooks/overview" },
    { "@type": "CreativeWork", "name": "Calendly Developer: Handling Reschedules", "url": "https://developer.calendly.com/docs/webhooks/handling-reschedules" },
    { "@type": "CreativeWork", "name": "Calendly Developer: Getting Started", "url": "https://developer.calendly.com/docs/getting-started/overview" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Edge Functions Secrets", "url": "https://supabase.com/docs/guides/functions/secrets" },
    { "@type": "CreativeWork", "name": "Node.js Docs: crypto.timingSafeEqual", "url": "https://nodejs.org/api/crypto.html" }
  ]
}
</script>

A Lovable Calendly integration is one of the fastest ways to add booking to a product. Embed the scheduler, let customers pick a slot, and Calendly takes care of availability, calendar invites and reminders. For many founders the next request to the AI is the one that causes trouble: "when someone books, create a record in my app." Suddenly your database depends on messages from Calendly that arrive in an order you do not control, sometimes twice, sometimes a day late, and from a public URL that anyone on the internet can call.

This guide explains how to connect Calendly to a Lovable and Supabase app so that bookings, cancellations and reschedules land correctly in your own database, how to verify that a webhook really came from Calendly and how to treat the personal data inside booking payloads with care.

## Key Takeaways

- **Do not trust the browser to report bookings.** The embedded scheduler can tell your page a booking happened, but your database should be updated by a verified webhook.
- **Verify the `Calendly-Webhook-Signature` header** with HMAC-SHA256 over the timestamp and raw body, and reject old timestamps.
- **A reschedule is two events.** Calendly sends `invitee.canceled` with `rescheduled: true` and a new `invitee.created`, and they can arrive in either order.
- **Make handlers idempotent.** Calendly retries failed deliveries with backoff for up to 24 hours, so duplicates will happen.
- **Store the signing key when you create the subscription.** It is write-only and cannot be read back.
- **Booking payloads contain personal data.** Use HTTPS, store only what you need and include Calendly in your privacy documentation.

## Two Ways Calendly Talks to Your App

There are two separate channels, and AI-generated code often confuses them.

The **embed** runs in the user's browser. When someone books inside an embedded Calendly widget, the page receives a browser message saying a booking was scheduled. This is useful for the user interface, for example showing a thank-you screen or moving to the next onboarding step. It is not proof of anything: any script on the page, or the user in the developer console, can fake that message.

The **webhook** runs server to server. Calendly sends an HTTP POST to your callback URL whenever an event you subscribed to happens, such as `invitee.created` or `invitee.canceled`. This is the channel your database should rely on, because you can verify its signature.

A common pattern from AI tools is to insert a booking row into Supabase from the browser when the embed reports success. That gives every user the ability to create fake bookings and leaves cancellations and reschedules completely invisible to your app.

## Step 1: Set Up Authentication and Secrets

Calendly's developer documentation describes two ways to authenticate: personal access tokens for your own account and OAuth apps for products where each customer connects their own Calendly. If you only need bookings for your own business, a personal access token is enough. If you are building a platform where many coaches, consultants or clinics connect their own calendars, you need OAuth and per-customer tokens.

Store the token, or the OAuth client secret, as Supabase Edge Function secrets. Never put them in Lovable frontend code. When you create a webhook subscription with a personal access token, you choose a signing key yourself. According to Calendly's webhooks guide, the signing key is write-only: you send it when you create the subscription, no endpoint returns it and you cannot read it back. Generate a long random value, store it as a secret first, then create the subscription.

For OAuth apps, Calendly generates the signing key when you create the app and shows it once. Copy it into your secrets immediately.

## Step 2: Create the Webhook Subscription

Subscribe only to the events you need. For most booking products that means `invitee.created` and `invitee.canceled`, sometimes also no-show events or routing form submissions. Choose the scope deliberately: a user-scoped subscription receives events for one person's bookings, an organisation-scoped one receives events for everyone in the Calendly organisation.

Calendly's documentation notes that webhook subscriptions have requirements tied to the account, so check that your plan supports them before building the feature around them. Point the callback URL to a dedicated Edge Function over HTTPS. The guide stresses that the signature proves a delivery is authentic but does not keep it confidential, and payloads contain names, email addresses and answers to booking questions, so plain HTTP is not acceptable.

## Step 3: Verify Every Delivery

Calendly signs deliveries with a header in the form `Calendly-Webhook-Signature: t=<unix timestamp>,v1=<hex signature>`. The signature is HMAC-SHA256 of the timestamp, a dot and the raw request body, keyed with your signing key.

Your Edge Function should:

1. Read the raw body as text before parsing JSON. Parsing and re-serialising changes the bytes.
2. Split the header into `t` and `v1`.
3. Recompute the HMAC over `t + "." + rawBody` with the signing key.
4. Compare the result to `v1` with a constant-time function such as Node's `crypto.timingSafeEqual`, not with `===`.
5. Reject the delivery if the timestamp is outside a tolerance window, for example five minutes, to block replays.
6. Return a plain 401 or 403 for failures and log them.

Only after these checks should the function touch your database.

## Step 4: Handle Reschedules Correctly

This is where most booking integrations break. Calendly's guide on handling reschedules explains that a reschedule is not its own event type. When an invitee moves a booking, Calendly sends two deliveries: `invitee.canceled` for the original booking and `invitee.created` for the new one.

To tell a reschedule apart from a real cancellation, check the `rescheduled` field on the cancellation payload. If it is true, the person moved the booking and a matching creation event also fires. The two bookings are linked through fields on the invitee: the cancellation carries `new_invitee`, the new booking carries `old_invitee`.

Calendly also warns not to rely on arrival order. The new booking can reach you before the cancellation of the old one. A robust handler therefore:

- On a cancellation with `rescheduled: true`, links the existing record to the new invitee URI instead of marking the customer as cancelled.
- On a creation with `old_invitee` set, updates the existing record rather than creating an unrelated one.
- Makes the linking step idempotent, so it works whichever delivery arrives first.

If you ignore this, a rescheduled appointment shows up in your app as a cancellation plus an unrelated new booking. Cancellation emails go out to customers who did nothing wrong, refunds get triggered and staff reports become unreliable.

## Step 5: Expect Duplicates and Retries

Calendly treats any non-success response as a failure and retries with exponential backoff for up to 24 hours, according to its webhooks guide. Delivery timeouts are short: 10 seconds to connect and 15 seconds to read. Two consequences follow.

First, your handler must respond quickly. Verify, store the raw event in a table and return success. Do heavy work such as sending emails, creating invoices or calling other APIs afterwards, for example from a database trigger or a queue.

Second, the same delivery can arrive more than once. Use the invitee URI as an idempotency key with a unique constraint in Postgres, so a second insert becomes a no-op or an update rather than a duplicate booking.

Also note that returning `410 Gone` tells Calendly to delete the subscription immediately. Do not return it by accident from a generic error handler.

## Mapping Calendly Data to Your Database

A clean data model makes the rest easier:

| Table | Purpose | Key fields |
| --- | --- | --- |
| `calendly_events_raw` | Every verified delivery, as received | event type, invitee URI, received at, payload |
| `bookings` | Your app's view of each appointment | invitee URI (unique), customer ID, start time, status, previous booking link |
| `booking_answers` | Answers to booking questions you actually use | booking ID, question key, answer |

Match bookings to your own customers by a stable identifier where possible. If customers are logged into your app when they book, pass your user ID into the embed as a tracking or UTM parameter and read it from the webhook, instead of matching on email addresses that people type differently each time.

Convert all times to UTC in the database and format them in the user's time zone only when displaying. Calendly sends ISO timestamps; storing them as `timestamptz` in Postgres avoids the classic one-hour shift around daylight saving changes.

## Personal Data in Booking Payloads

Booking questions are often where sensitive information appears. A therapist's intake question, a mortgage advisor's "what is your situation?" or a recruiter's salary expectations all end up in the webhook payload and, if you are not careful, in logs and analytics.

- Store only the answers your app uses, and drop the rest after processing.
- Keep the raw events table access-restricted with row level security and a retention period.
- Never log full payloads to third-party logging tools.
- Mention Calendly as a processor in your privacy notice and records of processing, and check its data processing terms.

## Platforms Where Each Customer Connects Their Own Calendly

If your product serves many coaches, clinics or advisers who each have their own Calendly account, the integration becomes multi-tenant. Each customer connects through OAuth, and your app stores their access and refresh tokens. That brings extra responsibilities.

- **Store tokens encrypted and per organisation.** Keep them in a table protected by row level security that only server-side functions can read, never in a table the client can query.
- **Handle refresh token rotation.** Calendly's documentation describes refresh token rotation for OAuth apps; when you refresh, store the new refresh token immediately, or the next refresh fails and the customer silently disconnects.
- **Route deliveries to the right tenant.** Every webhook delivery identifies the organisation and user it belongs to. Map those URIs to your own customer IDs and reject deliveries you cannot map, rather than guessing.
- **Show connection status.** A small "Calendly connected" indicator, plus an alert when a token stops working, saves many support tickets.
- **Disconnect cleanly.** When a customer disconnects or leaves, delete their webhook subscription and tokens, and decide what happens to their stored bookings.

Single-account integrations can skip most of this, but if you expect to become a platform, design the bookings table with an organisation ID from the start. Retrofitting multi-tenancy later is far more expensive.

## Testing Before Launch

Test in a separate Calendly account or event type connected to a staging project:

- Book, cancel and reschedule, and confirm the database reflects each change.
- Replay a delivery and confirm no duplicate booking appears.
- Send a request with a wrong signature or an old timestamp and confirm it is rejected.
- Simulate a slow database and check that responses still arrive within Calendly's timeouts.
- Book as a logged-in user and confirm the booking links to the right account.

## Common Mistakes in AI-Built Calendly Integrations

- Creating bookings from the browser embed event instead of a verified webhook.
- No signature verification, or verification against parsed JSON instead of the raw body.
- Treating every cancellation as final, so reschedules trigger cancellation emails and refunds.
- No unique constraint on the invitee URI, producing duplicate bookings on retries.
- Slow handlers that do everything inline and time out, causing more retries.
- Losing the signing key because it was not stored when the subscription was created.

## How LaunchStudio Helps

In a Launch Ready project, we move Calendly credentials to server-side secrets, set up the webhook subscription with a stored signing key, build a verified and idempotent Edge Function, handle reschedules in either order and connect bookings to your users and time zones properly. Your Lovable frontend and embed stay as they are.

Behind LaunchStudio is Manifera's team of 120+ engineers who have built scheduling, booking and integration systems for clients across Europe. You can meet us at Herengracht 420 in Amsterdam, and development happens at Manifera's centre on Pho Quang Street in Ho Chi Minh City. See [Manifera's custom software development work](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call with LaunchStudio](https://launchstudio.eu/en/).

## Example Scenario

### An AI-Native Founder in Action: Cancellation Emails for Customers Who Only Moved Their Slot

*Illustrative scenario: a composite of issues LaunchStudio commonly finds in projects like this, not a specific client.*

A founder in Eindhoven runs a platform where independent career coaches sell intake sessions, built in Lovable with Supabase and Calendly. After launch, coaches complain that clients who moved their appointment received a "your session has been cancelled" email and an automatic refund, while the new session appeared as an unpaid booking.

The review shows that the app treats every `invitee.canceled` as a cancellation, creates bookings from the browser embed event and has no unique key on the invitee URI, so Calendly's retries produce duplicates. The webhook endpoint also accepts unsigned requests.

The fix adds signature verification with a timestamp window, a raw events table, a unique constraint on the invitee URI, reschedule linking through `old_invitee` and `new_invitee` that works in either order, and moves emails and refunds to a step that runs after the booking state is final.

**Result:** reschedules keep the original payment and send a "your session was moved" email, duplicates disappear and coaches see one accurate record per session.

**Cost & Timeline:** within the Launch Ready range (from €800 to €3,500, fixed price), typically one to two weeks.

## Frequently Asked Questions

### (Scenario: a booking page with an embedded scheduler) Can I save bookings from the Calendly embed event in the browser?

Use the embed event only for the user interface. Anyone can fake browser messages, and the embed does not tell you about later cancellations or reschedules. Save bookings from verified webhooks processed on the server.

### (Scenario: a public webhook URL) How do I verify a Calendly webhook?

Read the Calendly-Webhook-Signature header, recompute HMAC-SHA256 over the timestamp, a dot and the raw body with your signing key, compare in constant time and reject old timestamps.

### (Scenario: a customer moves an appointment) How do I tell a reschedule from a cancellation?

Check the rescheduled field on the invitee.canceled payload. When it is true, a new invitee.created also fires, and old_invitee and new_invitee link the two bookings. Handle both orders of arrival.

### (Scenario: a platform with many coaches) How does Manifera build integrations that depend on webhooks?

Manifera's engineers verify every delivery, store raw events, make handlers idempotent and move slow work out of the request. LaunchStudio applies the same approach to Lovable apps at a founder-friendly scope.

### (Scenario: an endpoint that was down for an hour) What happens if my webhook endpoint fails?

Calendly retries failed deliveries with exponential backoff for up to 24 hours. Make your handler idempotent so retries do not create duplicates, and avoid returning 410, which deletes the subscription.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Can I save bookings from the Calendly embed event in the browser?",
      "acceptedAnswer": { "@type": "Answer", "text": "Use it only for the interface; save bookings from verified server-side webhooks." }
    },
    {
      "@type": "Question",
      "name": "How do I verify a Calendly webhook?",
      "acceptedAnswer": { "@type": "Answer", "text": "Recompute HMAC-SHA256 over the timestamp and raw body, compare in constant time and reject old timestamps." }
    },
    {
      "@type": "Question",
      "name": "How do I tell a reschedule from a cancellation?",
      "acceptedAnswer": { "@type": "Answer", "text": "Check rescheduled on invitee.canceled and link bookings through old_invitee and new_invitee in either order." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera build integrations that depend on webhooks?",
      "acceptedAnswer": { "@type": "Answer", "text": "Verified deliveries, stored raw events, idempotent handlers and background processing, applied by LaunchStudio to Lovable apps." }
    },
    {
      "@type": "Question",
      "name": "What happens if my webhook endpoint fails?",
      "acceptedAnswer": { "@type": "Answer", "text": "Calendly retries with backoff for up to 24 hours; handle duplicates idempotently and avoid returning 410." }
    }
  ]
}
</script>
