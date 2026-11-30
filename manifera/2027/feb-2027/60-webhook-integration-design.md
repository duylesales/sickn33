---
title: "Webhook Integration Design: Signatures, Retries and Idempotency for Reliable Event Delivery"
keywords: "webhook integration design, webhook security signature verification, webhook retries idempotency, standard webhooks, event notification api design"
buyer_stage: "Consideration"
target_persona: "Software Architect / Lead Developer"
---

# Webhook Integration Design: Signatures, Retries and Idempotency for Reliable Event Delivery

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Webhook Integration Design: Signatures, Retries and Idempotency for Reliable Event Delivery",
  "description": "A practical guide to designing and consuming webhooks: when webhooks fit, payload design, signing and verification with HMAC, the Standard Webhooks specification, delivery, retries and backoff, idempotency and ordering, receiving webhooks safely with queues, reconciliation, sending webhooks from your own platform, the transactional outbox, observability, documentation with AsyncAPI and CloudEvents, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-28",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/webhook-integration-design"},
  "about": [{"@type": "Thing", "name": "Webhooks"}, {"@type": "Thing", "name": "Event-driven integration"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Standard Webhooks", "url": "https://www.standardwebhooks.com/"},
    {"@type": "CreativeWork", "name": "Stripe: Webhooks", "url": "https://docs.stripe.com/webhooks"},
    {"@type": "CreativeWork", "name": "GitHub Docs: Best practices for using webhooks", "url": "https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks"},
    {"@type": "CreativeWork", "name": "GitHub Docs: Validating webhook deliveries", "url": "https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries"},
    {"@type": "CreativeWork", "name": "RFC 2104: HMAC", "url": "https://www.rfc-editor.org/rfc/rfc2104"},
    {"@type": "CreativeWork", "name": "CloudEvents", "url": "https://cloudevents.io/"},
    {"@type": "CreativeWork", "name": "microservices.io: Transactional outbox", "url": "https://microservices.io/patterns/data/transactional-outbox.html"}
  ]
}
</script>

Webhooks look trivial. A provider sends an HTTP POST to your URL when something happens, such as a payment succeeding, an order being created or a document being signed, and your application reacts. A developer can wire one up in an afternoon. Then production happens. The same event arrives twice and a customer receives two confirmation emails. Events arrive out of order and an old status overwrites a newer one. Your endpoint is slow during a deployment, the provider retries aggressively and then disables the subscription. Someone discovers that the endpoint accepts any request, so anyone who knows the URL can mark orders as paid.

Webhooks are the most common way SaaS platforms, payment providers, e-commerce systems and code platforms notify other systems of events. They are also a frequent source of subtle integration bugs and security holes. This guide explains how to consume webhooks reliably and securely, and how to design them well if your own platform sends webhooks to customers and partners.

## Key Takeaways

- **Verify every webhook**, typically with an HMAC signature and timestamp, and reject anything that fails.
- **Acknowledge quickly and process asynchronously** through a queue.
- **Assume at-least-once delivery**: duplicates will happen, so handlers must be idempotent.
- **Do not rely on ordering**; use timestamps, versions or fetch the current state from the provider's API.
- **Reconcile periodically**, because webhooks can be missed.
- **When sending webhooks**, sign them, retry with backoff, provide delivery logs and document events clearly.
- **Standards such as Standard Webhooks and CloudEvents** reduce ambiguity for both senders and receivers.

## When Webhooks Fit

Webhooks are ideal when:

- **A system needs to know about events quickly** without polling.
- **Events are relatively infrequent** compared with the cost of constant polling.
- **The provider owns the event source**, such as payments or third-party SaaS data.

They are less suitable for very high-volume event streams, where message brokers or streaming platforms are better, or for scenarios requiring strict ordering and exactly-once semantics, which webhooks do not guarantee.

## Payload Design: Thin or Fat Events

Two common styles:

| Style | Content | Pros | Cons |
| --- | --- | --- | --- |
| Thin events | Event type and resource identifier | Small, avoids stale data, forces consumers to fetch current state | Extra API call per event |
| Fat events | Full resource snapshot | Consumers can act without calling back | Payload may be stale by the time it is processed, larger, may expose more data |

Some providers, such as Mollie, send only identifiers, so receivers fetch the authoritative state; others, such as Stripe and Shopify, include detailed objects. For security-sensitive state such as payment status, fetching the current state from the API is a robust pattern regardless of payload style.

## Security: Signing and Verification

An unauthenticated webhook endpoint is an open door. Providers protect deliveries in different ways:

- **HMAC signatures**: the provider computes a hash-based message authentication code, as defined in RFC 2104, over the payload with a shared secret and sends it in a header. The receiver recomputes and compares.
- **Timestamps** included in the signed content, so old messages cannot be replayed.
- **Asymmetric signatures**, where the provider signs with a private key and receivers verify with a public key.
- **Fetching state from the API**, so the webhook itself carries no trusted data.

GitHub's documentation on validating webhook deliveries and Stripe's webhook documentation describe signature verification in detail. Best practices:

- **Verify the signature before parsing or acting** on the payload, using the raw request body exactly as received.
- **Use constant-time comparison** to avoid timing attacks.
- **Check the timestamp** against a tolerance window.
- **Store secrets securely** and support rotation, accepting both old and new secrets during a transition.
- **Use HTTPS** for all endpoints.
- **Optionally restrict source IP ranges** if the provider publishes them, as defence in depth.

## The Standard Webhooks Specification

Standard Webhooks is an open specification, backed by several companies, that defines consistent headers, signature schemes and conventions for webhook deliveries, including message identifiers, timestamps and signature formats. Adopting it, as a sender or by supporting it as a receiver, reduces the number of provider-specific verification implementations and makes integrations more predictable. Libraries for multiple languages implement the specification.

## Delivery, Retries and Backoff

Webhook delivery is at-least-once in practice:

- **Providers retry** when your endpoint returns an error or times out, often with exponential backoff over hours or days.
- **Persistent failures** may lead providers to disable the subscription and notify you.
- **Some providers offer replay** of past events from a dashboard or API.

GitHub's best practices for webhooks recommend responding quickly with a success status and processing asynchronously, among other guidance. Know each provider's retry policy, timeout and replay options.

## Receiving Webhooks Safely

A robust receiver architecture:

1. **Endpoint** receives the request, verifies the signature and timestamp, performs minimal validation.
2. **Persist** the raw event with its identifier in a store or put it on a queue.
3. **Respond** with a success status within a short time.
4. **Worker** processes the event asynchronously: fetches current state if needed, updates business data, triggers follow-up actions.
5. **Retry** failures in the worker with backoff, and move permanently failing events to a dead-letter queue for investigation.

This decouples the provider's delivery from your processing, so slow databases or downstream outages do not cause provider retries or disabled subscriptions.

## Idempotency

Because duplicates happen, every handler must be safe to run more than once:

- **Track processed event identifiers**, ignoring events already handled.
- **Make state transitions idempotent**: setting an order to paid twice has the same effect as once.
- **Guard side effects**, such as emails, shipments or refunds, with idempotency keys or checks.
- **Use database constraints** to prevent duplicate records.

Idempotency is the single most important property of a webhook consumer.

## Ordering

Webhooks may arrive out of order, especially after retries. Approaches:

- **Fetch current state** from the provider's API when processing, so order does not matter.
- **Compare timestamps or version numbers** and ignore events older than the stored state.
- **Model state transitions** that reject invalid moves, such as from refunded back to paid.

Never assume that the last webhook received represents the latest state.

## Reconciliation

Even with retries, events can be missed: an endpoint misconfiguration, a disabled subscription, a bug in processing. Periodic reconciliation compares your data with the provider's:

- **List recent objects** through the provider's API, such as payments or orders updated in the last day, and compare.
- **Process discrepancies** through the same handlers.
- **Alert** when reconciliation finds many differences, which indicates a delivery problem.

Reconciliation turns webhooks from a single point of failure into a fast path with a safety net.

## Secret Management and Rotation

Webhook signing secrets are credentials and deserve the same care as API keys. Store them in a secrets manager, never in code or configuration files in repositories, and give each subscription its own secret, so a leak affects only one integration. Plan rotation: when a provider or your own platform issues a new secret, accept signatures from both the old and the new secret for a transition period, then retire the old one. Rotate immediately if a secret may have been exposed, for example in logs or a shared screen. For your own outgoing webhooks, let customers rotate secrets self-service in the portal and show when each secret was created, which encourages good hygiene without support tickets.

## Choosing Between Webhooks, Polling and Message Brokers

Webhooks are not always the right tool. Polling an API on a schedule is simpler when events are frequent and slight delays are acceptable, or when the provider offers no webhooks. Message brokers and streaming platforms suit high-volume, internal event flows with ordering and replay requirements. Many integrations combine approaches: webhooks for fast notification, polling or reconciliation as a safety net and an internal broker to distribute events to several consumers after receipt. Choose deliberately per integration rather than defaulting to one pattern everywhere.

## Sending Webhooks From Your Own Platform

If your SaaS or platform offers webhooks to customers and partners, design them as a product:

- **Event catalogue**: clear event types, payload schemas and examples, versioned.
- **Subscription management**: customers register endpoints, choose events and manage secrets through a UI and API.
- **Signing**: HMAC signatures with timestamps, ideally following Standard Webhooks.
- **Retries with exponential backoff** and a defined maximum period.
- **Delivery logs** visible to customers, with request, response and retry history.
- **Replay** of past events on request.
- **Disabling and notification** when endpoints fail persistently.
- **Rate limiting** per endpoint to protect customers' systems.
- **Security against misuse**: validate customer endpoint URLs to prevent server-side request forgery against internal networks.

## Reliable Event Publication: The Transactional Outbox

When your application changes data and needs to send a webhook, doing both directly is risky: the database commit may succeed while the webhook send fails, or the reverse. The transactional outbox pattern, described on microservices.io, solves this:

1. **In the same database transaction** as the business change, write an event record to an outbox table.
2. **A separate dispatcher** reads the outbox and delivers webhooks, marking events as sent.
3. **Retries** happen from the outbox until delivery succeeds or the retry period ends.

This guarantees that every committed change produces an event, without distributed transactions.

## Event Format Standards and Documentation

- **CloudEvents**, a specification from the Cloud Native Computing Foundation, defines a common envelope for event data, with attributes such as id, source, type and time. Using it makes events consistent across systems and transports.
- **AsyncAPI** allows documenting event-driven interfaces in a machine-readable way, similar to OpenAPI for request-response APIs.
- **Schemas** for payloads, such as JSON Schema, enable validation and code generation.

Clear documentation reduces support questions and integration errors for consumers of your webhooks.

## Versioning Webhook Payloads

Event payloads evolve: new fields are added, structures change, events are renamed or retired. Consumers depend on these payloads in their code, so changes must be managed carefully. Add fields in a backward-compatible way and document them; never remove or change the meaning of fields without a new version. Include a version indicator in events or let subscribers choose a payload version, announce deprecations well in advance with timelines and provide a test endpoint or sandbox where consumers can see new versions before they go live. As a receiver, write tolerant parsers that ignore unknown fields, so additions by providers do not break your integration.

## Testing Webhook Integrations

Webhooks are hard to test because they originate outside your system. Practical approaches include provider test modes and sandboxes that send real webhooks to test environments, command-line tools from some providers that forward events to a local development machine, recorded sample payloads used in automated tests for signature verification, parsing and processing, and fault injection tests that deliver duplicates, out-of-order events, invalid signatures and very old timestamps. Include a test that verifies behaviour when the processing worker is down, confirming that events wait safely and are processed later. For your own outgoing webhooks, offer customers a way to trigger test events from the portal.

## Webhooks in Local Development and Staging

Public webhook endpoints are awkward in development, because providers cannot reach a developer's laptop. Tunnelling tools and provider-specific forwarding utilities solve this temporarily, but keep secrets for test environments separate from production and never point production webhooks at temporary URLs. In staging, configure separate subscriptions with separate secrets, and make sure staging cannot trigger real-world side effects such as sending emails to customers or creating shipments.

## Observability

Monitor both directions:

- **Receiving**: volume per provider and event type, verification failures, processing latency, error rates, dead-letter queue size, reconciliation differences.
- **Sending**: delivery success rates per customer endpoint, retry counts, latency, disabled endpoints.
- **Alerts** for spikes in verification failures, which may indicate attacks or secret rotation issues, and for growing backlogs.
- **Tracing** that links incoming events to downstream processing.

## A Worked Example: Payment Webhooks in a Subscription Platform

A subscription platform receives webhooks from its payment provider. The endpoint verifies the provider's signature and timestamp using the raw body, stores the event with its identifier in an inbox table and returns success within milliseconds. A worker processes inbox events: for payment events, it fetches the current payment from the provider's API, updates the invoice only if the transition is valid and the event is newer than the stored state, and records the event identifier as processed. Sending the receipt email is guarded by a unique constraint on the invoice and email type, so duplicates cannot produce two emails. A nightly reconciliation job lists payments updated in the past two days through the API and processes any that were missed. When a deployment causes the worker to fail for twenty minutes, events wait safely in the inbox and are processed after the fix, while the provider sees only successful deliveries. On the sending side, the platform itself offers webhooks to customers' accounting systems, published through a transactional outbox, signed according to Standard Webhooks, retried with backoff and visible in a delivery log in the customer portal.

## Common Mistakes

- Accepting webhooks without signature verification.
- Verifying signatures on a re-serialised body instead of the raw payload.
- Processing synchronously and timing out, causing retries and disabled subscriptions.
- Non-idempotent handlers that create duplicates.
- Trusting arrival order.
- No reconciliation, so missed events go unnoticed.
- Sending webhooks directly after database changes without an outbox.
- No delivery logs for customers, making support difficult.
- Breaking consumers with unannounced payload changes.
- Pointing production subscriptions at temporary development URLs.
- Letting staging environments trigger real emails, shipments or payments.

Webhooks are deceptively simple. Treat them as a distributed system, with verification, durable storage, idempotent processing and reconciliation, and they become one of the most reliable integration tools you have.

## Scaling Webhook Processing

As volumes grow, webhook bursts can overwhelm consumers: a marketplace sync, a bulk price update or a promotion can generate thousands of events in minutes. Queues absorb these bursts, and workers can scale horizontally, but downstream systems such as the ERP or database may still be the bottleneck. Apply concurrency limits per downstream system, prioritise critical event types such as payments over less urgent ones such as product updates, and batch updates where the downstream system supports it. Monitor queue age, not just queue length, because the time an event waits before processing is what affects users. For your own outgoing webhooks, rate limit deliveries per customer endpoint and let customers configure limits, so your platform does not overload their systems during peaks.

## Data Protection in Webhook Payloads

Webhook payloads often contain personal data: names, email addresses, order contents or payment details. Minimise what you send in outgoing webhooks, preferring identifiers that the receiver can use to fetch details through an authenticated API. As a receiver, treat stored raw events as personal data, with access controls and retention limits, and avoid logging full payloads in application logs. Include webhook flows in your data inventory and data processing agreements, because each subscription is a data transfer to another system.

## How Manifera Builds Event Integrations

Manifera designs and builds webhook integrations with payment providers, commerce platforms, SaaS tools and partner systems, and webhook platforms for clients' own products: signature verification, inbox and outbox patterns, idempotent processing, reconciliation, delivery logs and observability. Our integration engineers in Ho Chi Minh City build and operate these systems, while our Amsterdam office at Herengracht 420 works with your architects and product owners. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Lead developer integrating a payment provider) How do we make sure a webhook is genuine?

Verify the provider's signature over the raw request body with the shared secret, check the timestamp tolerance and, for critical state such as payments, fetch the current status from the provider's API before acting.

### (Scenario: Architect) Why should webhook processing be asynchronous?

Because providers expect quick responses. Acknowledge after verification and storage, then process in a worker, so slow processing or downstream failures do not trigger retries or disabled subscriptions.

### (Scenario: Developer) How do we handle duplicate webhooks?

Store processed event identifiers, make state changes idempotent and guard side effects such as emails or refunds with unique constraints or idempotency keys.

### (Scenario: Product manager of a SaaS) What should our own webhook offering include?

A documented event catalogue, signed deliveries, retries with backoff, delivery logs, replay, endpoint management and protection against misuse. Following Standard Webhooks helps customers integrate quickly.

### (Scenario: Marketing operations manager) Can webhooks connect our marketing tools?

Yes, for example to trigger campaigns when customers sign up or purchase. CEO Herre Roelevink advises treating marketing integrations with the same reliability standards, because duplicate or missed messages damage customer trust and the reputation that search engines and AI assistants reflect.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Lead developer integrating a payment provider) How do we make sure a webhook is genuine?", "acceptedAnswer": {"@type": "Answer", "text": "Verify the signature over the raw body, check the timestamp and fetch critical state from the API."}},
    {"@type": "Question", "name": "(Scenario: Architect) Why should webhook processing be asynchronous?", "acceptedAnswer": {"@type": "Answer", "text": "Providers expect quick responses; process in a worker after storing the event."}},
    {"@type": "Question", "name": "(Scenario: Developer) How do we handle duplicate webhooks?", "acceptedAnswer": {"@type": "Answer", "text": "Track event IDs, make changes idempotent and guard side effects."}},
    {"@type": "Question", "name": "(Scenario: Product manager of a SaaS) What should our own webhook offering include?", "acceptedAnswer": {"@type": "Answer", "text": "Event catalogue, signatures, retries, delivery logs, replay and endpoint management."}},
    {"@type": "Question", "name": "(Scenario: Marketing operations manager) Can webhooks connect our marketing tools?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, with the same reliability standards as other integrations."}}
  ]
}
</script>
