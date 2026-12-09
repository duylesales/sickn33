---
title: "API Rate Limiting and Abuse Protection: Quotas, Throttling and Bot Defence for Business APIs"
keywords: "api rate limiting, api abuse protection, throttling strategy, owasp api security, 429 too many requests"
buyer_stage: "Consideration"
target_persona: "CTO / Platform Engineer"
---

# API Rate Limiting and Abuse Protection: Quotas, Throttling and Bot Defence for Business APIs

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "API Rate Limiting and Abuse Protection: Quotas, Throttling and Bot Defence for Business APIs",
  "description": "A practical guide to rate limiting and abuse protection for business APIs: why limits matter, threats from the OWASP API Security Top 10, rate limiting algorithms, where to enforce limits, identifying clients, per-tenant and per-endpoint limits, responses with HTTP 429 and rate limit headers, quotas and plans, protecting login and expensive endpoints, bot and scraping defence, distributed rate limiting, monitoring, communicating limits to developers, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-06",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/api-rate-limiting-abuse-protection"},
  "about": [{"@type": "Thing", "name": "Rate limiting"}, {"@type": "Thing", "name": "API security"}],
  "citation": [
    {"@type": "CreativeWork", "name": "OWASP API Security Project", "url": "https://owasp.org/API-Security/"},
    {"@type": "CreativeWork", "name": "OWASP API Security Top 10 2023", "url": "https://owasp.org/API-Security/editions/2023/en/0x11-t10/"},
    {"@type": "CreativeWork", "name": "RFC 6585: Additional HTTP Status Codes (429)", "url": "https://www.rfc-editor.org/rfc/rfc6585"},
    {"@type": "CreativeWork", "name": "IETF draft: RateLimit header fields for HTTP", "url": "https://datatracker.ietf.org/doc/draft-ietf-httpapi-ratelimit-headers/"},
    {"@type": "CreativeWork", "name": "Microsoft Learn: Rate Limiting pattern", "url": "https://learn.microsoft.com/en-us/azure/architecture/patterns/rate-limiting-pattern"},
    {"@type": "CreativeWork", "name": "Google SRE Book: Handling Overload", "url": "https://sre.google/sre-book/handling-overload/"}
  ]
}
</script>

On a Monday morning, the API of a B2B platform slows to a crawl. The cause is not an attack. A single customer's new integration, deployed over the weekend, polls the order endpoint every second for every one of its two thousand locations. Every other customer suffers. Two weeks later, the same platform sees thousands of login attempts per minute from rotating IP addresses, testing leaked passwords. A month after that, a competitor scrapes the entire product catalogue with prices through the public API.

All three incidents have the same missing defence: limits. Rate limiting and abuse protection decide how much any client may do, how quickly and with what consequences when it exceeds its allowance. They protect availability for all customers, defend against credential attacks and scraping, control costs and support commercial plans with different quotas. The OWASP API Security Top 10 lists unrestricted resource consumption among the most important API risks. This guide explains how to design limits that protect your platform without frustrating legitimate users.

## Key Takeaways

- **Every API needs limits**, even internal and partner APIs.
- **Identify clients reliably**: API keys, tokens, tenants and users, not only IP addresses.
- **Use layered limits**: global, per tenant, per user, per endpoint and per operation type.
- **Protect sensitive and expensive endpoints specially**: login, password reset, search, exports, AI features.
- **Respond with HTTP 429** and informative headers, so clients can back off gracefully.
- **Tie quotas to plans and entitlements** for commercial APIs.
- **Monitor and tune**: limits that are too strict break integrations; too loose limits protect nothing.

## Why Limits Matter

- **Availability**: one misbehaving client should not degrade service for everyone, the classic noisy neighbour problem.
- **Security**: brute force, credential stuffing, enumeration and scraping depend on high request volumes.
- **Cost control**: expensive operations, such as AI calls, report generation or third-party lookups, can produce large bills.
- **Fairness**: customers on the same plan receive comparable capacity.
- **Commercial differentiation**: higher tiers can include higher limits.

The Google SRE book's chapter on handling overload explains how systems under excessive load can fail in cascading ways, and why per-client limits and graceful degradation are essential.

## Threats From the OWASP API Security Top 10

Relevant risks include:

- **Unrestricted resource consumption**: requests that consume CPU, memory, storage or paid services without limits.
- **Broken authentication**: credential stuffing and brute force on login endpoints without throttling.
- **Unrestricted access to sensitive business flows**: automated abuse of flows such as purchasing limited stock, creating accounts or posting reviews.
- **Broken object level authorisation**, where enumeration at high speed exposes data.

Rate limiting is not a substitute for authorisation, but it reduces the speed and scale at which other weaknesses can be exploited.

## Rate Limiting Algorithms

| Algorithm | How it works | Characteristics |
| --- | --- | --- |
| Fixed window | Count requests per fixed interval | Simple; bursts at window boundaries |
| Sliding window | Count over a rolling interval | Smoother, slightly more complex |
| Token bucket | Tokens refill at a rate; each request consumes tokens | Allows controlled bursts, widely used |
| Leaky bucket | Requests processed at a steady rate | Smooths traffic, queues bursts |
| Concurrency limits | Maximum simultaneous requests | Protects against slow, expensive requests |

Token bucket is a common default for APIs because it allows short bursts while enforcing an average rate. Concurrency limits complement rate limits for long-running operations.

## Where to Enforce Limits

- **Edge and CDN**: coarse protection against floods and obvious bots before traffic reaches your infrastructure.
- **API gateway**: per-client and per-endpoint limits, quotas and authentication.
- **Application**: business-specific limits, such as the number of exports per day or orders per minute per account.
- **Downstream services**: protecting databases and third-party APIs from overload, for example with queues.

Microsoft's rate limiting pattern describes throttling access to resources and services to protect them and maintain responsiveness. Layered enforcement combines cheap early rejection with precise business rules.

## Identifying Clients

Limits are only as good as client identification:

- **API keys or OAuth client identifiers** for applications.
- **Tenant identifiers** for multi-tenant platforms.
- **User identifiers** for authenticated user actions.
- **IP addresses** for unauthenticated traffic, with caution, because shared networks and proxies make IPs unreliable and attackers rotate them.
- **Device or session fingerprints** for consumer-facing flows, within privacy rules.

Combine identifiers: a per-tenant limit protects the platform, a per-user limit prevents one user from consuming the tenant's whole allowance, and a per-IP limit protects unauthenticated endpoints.

## Designing Limits

- **Base limits on real usage**: analyse traffic per client and endpoint before setting values.
- **Separate read and write limits**, as writes are usually more expensive.
- **Weight requests by cost**: an export or AI request may consume more of the budget than a simple read.
- **Allow bursts** for legitimate patterns such as batch synchronisation.
- **Offer bulk endpoints** so clients do not need thousands of single requests.
- **Provide webhooks or event streams** so clients do not poll.

Good API design reduces the need for strict limits.

Setting the first limits is often the hardest step, because nobody wants to break existing integrations. A safe approach is to start in observation mode: compute what each client would have been limited to under the proposed rules and log violations without blocking. After a few weeks, the data shows which clients would be affected, so you can contact them, adjust limits or help them redesign integrations before enforcement begins. Then enforce gradually, starting with generous values and tightening as confidence grows. Communicate each step in the developer portal and changelog, and give enterprise customers a direct contact for limit increases, so enforcement feels like a service improvement rather than a sudden restriction.

## Responding to Limited Requests

RFC 6585 defines HTTP status 429 Too Many Requests for rate-limited clients. Good responses include:

- **429 status code** with a clear error body.
- **Retry-After header** indicating when to try again.
- **Rate limit headers** describing the limit, remaining requests and reset time; the IETF HTTP API working group has drafted standard RateLimit header fields for this purpose.
- **Documentation** of limits and recommended backoff strategies.

Clients should implement exponential backoff with jitter, and your SDKs should do so by default. Avoid returning 429 for errors that are not about rate limits, and use 503 Service Unavailable when the whole service is overloaded rather than a specific client exceeding its allowance, so clients can distinguish their own behaviour from a platform problem.

## Quotas, Plans and Entitlements

Commercial APIs often have quotas per period:

- **Monthly request quotas** per plan.
- **Feature-specific quotas**, such as AI tokens or document conversions.
- **Overage handling**: block, charge or allow with notification.
- **Usage dashboards** for customers.

Connect quotas to the entitlement system, so plan upgrades take effect immediately and limits are consistent across the product.

## Protecting Login and Account Flows

Authentication endpoints are prime targets:

- **Throttle by account and by source**: limit attempts per username and per IP or network.
- **Progressive delays** after failed attempts.
- **Bot challenges** when suspicious patterns appear, used sparingly to avoid hurting real users.
- **Breached password checks** and multi-factor authentication.
- **Rate limit password reset and verification code requests**, which can be abused for spam or enumeration.
- **Uniform responses** that do not reveal whether an account exists.

## Protecting Expensive and Sensitive Business Flows

- **Search and reporting endpoints** with concurrency limits and query cost limits.
- **Exports** with daily quotas and asynchronous processing.
- **AI features** with token budgets per user and tenant.
- **Account creation and trials** with limits per source and verification.
- **Limited stock purchases** with fairness mechanisms such as queues.

## Bot and Scraping Defence

Scraping often uses legitimate-looking requests. Defences include:

- **Authentication** for valuable data such as prices.
- **Per-client limits** on data volume, not just request counts.
- **Anomaly detection**: unusual access patterns, sequential enumeration, abnormal user agents.
- **Bot management services** at the edge.
- **Legal terms** that prohibit scraping, supporting enforcement.

Balance defence with accessibility for legitimate users and partners.

## Distributed Rate Limiting

In horizontally scaled systems, limits must be shared across instances:

- **Central counters** in a fast store such as Redis, with atomic operations.
- **Approximate local limits** with periodic synchronisation, trading precision for performance.
- **Gateway-managed limits** in managed API gateways.

Design for failure: if the rate limit store is unavailable, decide whether to fail open (allow traffic) or closed (reject), depending on risk. For login endpoints, failing closed may be safer; for ordinary read traffic, failing open with local fallback limits usually protects availability better. Keep the rate limiting path fast, because every request passes through it: atomic increment operations, short key expiry, minimal network round trips and local caching of configuration. Measure the latency added by rate limiting and the load on the counter store under peak traffic, and size the store for growth, since it becomes a critical shared dependency of the whole API.

## Rate Limiting Inside the Platform

Limits are not only for external clients. Internal services can overload each other just as easily: a batch job that floods the order service, a retry storm after a database hiccup or a new feature that calls a third-party API in a loop. Apply the same thinking internally. Give each service a budget for calls to shared dependencies, use queues to smooth bursts so consumers process work at a sustainable rate, implement client-side rate limiting and circuit breakers when calling external providers with their own limits, and design retries with exponential backoff and jitter so failures do not multiply traffic. Third-party APIs, such as payment providers, ERP connectors or AI services, usually enforce limits of their own; respecting them proactively avoids being blocked at the worst moment, such as during a sales peak.

## Limits for AI and Other Costly Features

Features that call language models or other paid services need limits expressed in cost, not only in requests, because a single request can vary enormously in cost depending on input size and output length. Track tokens or credits per user, tenant and feature, set daily and monthly budgets, cap input sizes and conversation lengths and route simple requests to cheaper models. When budgets run out, degrade gracefully with clear messages rather than failing unexpectedly. These controls protect margins and prevent abuse of open AI features as a free proxy for expensive models.

## Fairness and Priority

Not all traffic deserves equal treatment during overload. Classify requests by importance: payments and checkout above recommendations, interactive user requests above background synchronisation, paying customers above trial accounts where contracts allow. Load shedding, rejecting low-priority work first when capacity is exhausted, keeps critical functions available. Document these priorities, because during an incident there is no time to debate which traffic matters most, and make sure priority rules are consistent with commitments in service level agreements.

## Testing Limits

Limits must be tested like other behaviour. Load tests should verify that limits trigger at the configured thresholds, that limited clients receive correct responses and headers, that other clients remain unaffected and that the rate limit store copes with peak traffic. Include tests for failure of the rate limit store itself, and for clock differences between instances in distributed setups. Provide partners with a sandbox where they can test their backoff behaviour against realistic limits before going live, which prevents surprises in production.

## Monitoring and Tuning

- **Track 429 responses** per client and endpoint, with trends over time.
- **Alert** when legitimate clients hit limits frequently, indicating limits are too strict or integrations need redesign.
- **Detect** sudden spikes from new sources.
- **Review limits** periodically against capacity and usage.
- **Correlate** limits with incidents and deployments.

## Communicating Limits

- **Document limits** per plan and endpoint in the developer portal.
- **Explain best practices**: pagination, bulk endpoints, webhooks, caching, backoff.
- **Notify customers** proactively when they approach limits.
- **Offer support** for integrations that need higher limits, possibly through plan upgrades.
- **Publish a limits page** that stays current, so developers and AI coding assistants find accurate values.

## A Worked Example: Taming the Polling Integration

Return to the B2B platform from the introduction. The team analyses traffic and introduces layered limits at the API gateway: per tenant, per API key and per endpoint, using token buckets with burst allowances based on observed legitimate usage. Order endpoints get a lower limit for full list requests and a higher one for single-order lookups. Responses include 429 status codes, Retry-After and rate limit headers. In parallel, the platform launches order webhooks and a changes endpoint that returns only orders modified since a timestamp, and contacts the customer whose integration polled every second, helping them switch to webhooks. Login endpoints get per-account and per-network throttling with progressive delays, plus multi-factor authentication for administrators. Price data in the public catalogue API now requires authentication, with per-client volume limits and anomaly alerts. Monday morning slowdowns disappear, credential stuffing attempts fail quietly and scraping becomes visible and controllable.

## Common Mistakes

- No limits on internal or partner APIs.
- IP-only limits that block offices behind shared proxies and miss rotating attackers.
- Identical limits for cheap and expensive operations.
- 429 responses without retry guidance.
- No alternatives to polling, forcing clients into heavy request patterns.
- Rate limit stores without failure handling.
- Never revisiting limits after launch.
- Ignoring internal services and third-party API limits.
- Counting requests instead of cost for AI and other expensive features.
- No priority rules, so overload affects checkout as much as background jobs.

Limits are a quiet but essential part of a reliable API. Designed with real usage data, layered sensibly and communicated clearly, they protect every customer from the mistakes and malice of a few, while leaving legitimate integrations room to grow.

## Abuse Detection Beyond Fixed Limits

Fixed thresholds catch volume, but sophisticated abuse often stays below them: slow credential stuffing spread across thousands of addresses, scraping that mimics human browsing or fake accounts created one per hour. Behavioural detection complements limits by looking at patterns over time: unusual ratios of failed to successful logins across the platform, many accounts sharing devices or payment methods, sequential access to identifiers, traffic from hosting provider networks for consumer flows and sudden changes in a client's request mix. Feed signals into a risk score that can trigger step-up authentication, temporary restrictions or manual review. Keep a feedback loop with security and customer service, so confirmed abuse cases improve the detection rules and false positives are corrected quickly.

## Legal and Contractual Aspects

Terms of service and API agreements should state usage limits, acceptable use, prohibited activities such as scraping or reselling data, and the provider's right to throttle or suspend access. For enterprise customers, agreed limits may be part of the contract and must be configured accordingly. When blocking a client, document the reason and communicate clearly, because automated blocks of paying customers without explanation damage relationships. Keep records of abuse incidents, which may be needed for legal follow-up.

## How Manifera Protects APIs

Manifera designs and implements rate limiting and abuse protection for business APIs: layered limits at edge, gateway and application level, client identification, quotas tied to plans, protection of authentication and expensive flows, distributed counters, informative responses and monitoring. We also redesign API patterns, with bulk endpoints and webhooks, so limits support rather than obstruct integrations. Our engineers in Ho Chi Minh City build and operate these protections, coordinated with your teams from our Amsterdam office at Herengracht 420. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO after an outage) How do we stop one customer from slowing down everyone?

Introduce per-tenant and per-client limits at the API gateway, with burst allowances based on real usage, and offer webhooks or bulk endpoints so integrations do not need heavy polling.

### (Scenario: Platform engineer) Which rate limiting algorithm should we use?

Token bucket is a common default because it allows short bursts while enforcing an average rate. Add concurrency limits for long-running operations.

### (Scenario: Developer) What should an API return when a client exceeds its limit?

HTTP 429 Too Many Requests with a clear error, a Retry-After header and rate limit headers describing the limit and reset time.

### (Scenario: Security officer) Does rate limiting stop credential stuffing?

It slows it significantly when applied per account and per source, especially combined with breached password checks, multi-factor authentication and anomaly detection.

### (Scenario: Marketing manager concerned about scraping) How do we protect our prices from competitors?

Require authentication for price data, apply per-client volume limits, monitor for anomalies and use bot management at the edge. CEO Herre Roelevink notes that a balance is needed, because public product information should remain accessible to search engines and AI assistants that help customers find you.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO after an outage) How do we stop one customer from slowing down everyone?", "acceptedAnswer": {"@type": "Answer", "text": "Per-tenant and per-client limits with bursts, plus webhooks and bulk endpoints."}},
    {"@type": "Question", "name": "(Scenario: Platform engineer) Which rate limiting algorithm should we use?", "acceptedAnswer": {"@type": "Answer", "text": "Token bucket as a default, with concurrency limits for long operations."}},
    {"@type": "Question", "name": "(Scenario: Developer) What should an API return when a client exceeds its limit?", "acceptedAnswer": {"@type": "Answer", "text": "HTTP 429 with Retry-After and rate limit headers."}},
    {"@type": "Question", "name": "(Scenario: Security officer) Does rate limiting stop credential stuffing?", "acceptedAnswer": {"@type": "Answer", "text": "It slows it significantly with per-account and per-source limits plus MFA and detection."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager concerned about scraping) How do we protect our prices from competitors?", "acceptedAnswer": {"@type": "Answer", "text": "Authenticate price data, limit volume per client and monitor anomalies."}}
  ]
}
</script>
