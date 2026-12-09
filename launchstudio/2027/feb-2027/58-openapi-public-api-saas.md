---
Title: "Building a Public API for SaaS With OpenAPI: Design, Documentation and Security"
Keywords: public api for saas, openapi specification saas, api documentation startup, api keys security, publieke api saas, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: SaaS Founder Scale-Up
---

# Building a Public API for SaaS With OpenAPI: Design, Documentation and Security

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Building a Public API for SaaS With OpenAPI: Design, Documentation and Security",
  "description": "How to build a public API for SaaS products that started as AI-built apps: why you should not expose your Supabase tables directly, how to design resources and versions with an OpenAPI specification, how to handle API keys, scopes, rate limits and webhooks, how to generate documentation and SDKs and how to avoid the OWASP API Security Top 10 risks.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-02-27",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/openapi-public-api-saas" },
  "citation": [
    { "@type": "CreativeWork", "name": "OpenAPI Specification (Latest)", "url": "https://spec.openapis.org/oas/latest.html" },
    { "@type": "CreativeWork", "name": "Swagger: OpenAPI Specification", "url": "https://swagger.io/specification/" },
    { "@type": "CreativeWork", "name": "OWASP API Security Top 10 (2023)", "url": "https://owasp.org/API-Security/editions/2023/en/0x11-t10/" },
    { "@type": "CreativeWork", "name": "OWASP REST Security Cheat Sheet", "url": "https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html" },
    { "@type": "CreativeWork", "name": "OWASP Authentication Cheat Sheet", "url": "https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html" }
  ]
}
</script>

A public API for SaaS products is often the next request after the first serious customers arrive. A customer wants to sync your data with their ERP. A partner wants to build an integration. An agency wants to automate account creation for its clients. Your AI-built app runs on Supabase, which already has an auto-generated API, so the tempting shortcut is to hand out the project URL and a key. That exposes your internal database structure, ties customers to every schema change you make and makes security depend entirely on row level security policies written for your own frontend.

A public API is a product with its own contract, documentation and security model. This guide explains how to design one with the OpenAPI Specification, how to secure it, how to document it and how to evolve it without breaking customers' integrations.

## Key Takeaways

- **Do not expose your internal database API as your public API**; design a separate, stable contract.
- **Describe the API with the OpenAPI Specification**, a standard format for HTTP APIs that tools can read.
- **Use API keys or OAuth with scopes**, tied to an organisation, and never reuse user session tokens for integrations.
- **Protect against the OWASP API Security Top 10**, especially broken object-level authorisation.
- **Add rate limits, pagination, idempotency and webhooks** from the start.
- **Version deliberately** and communicate changes before they happen.

## Why Not Expose Supabase Directly?

Supabase's auto-generated API is excellent for your own frontend. As a public API, it has drawbacks:

| Issue | Consequence |
| --- | --- |
| Internal schema becomes the contract | Renaming a column breaks customer integrations |
| Security relies on RLS written for app users | Integration access patterns differ, policies may not fit |
| No natural place for business logic | Validation and side effects end up scattered |
| Hard to add rate limits and usage tracking per customer | Abuse affects all users |
| Documentation reflects tables, not use cases | Integrators struggle to understand the API |

A thin API layer, for example in Edge Functions, a Next.js route handler or a small backend service, translates between the public contract and your internal data.

## Designing the API With OpenAPI

The OpenAPI Specification, published by the OpenAPI Initiative and also documented on Swagger's site, is a machine-readable description of HTTP APIs: paths, operations, parameters, request bodies, responses, authentication and schemas. Writing the specification first, before implementation, helps you design a coherent API and lets tools generate documentation, mock servers, tests and client SDKs.

Design principles that work for most SaaS APIs:

- **Resources named after business concepts**: /projects, /invoices, /contacts, not /tbl_proj_v2.
- **Consistent conventions**: plural nouns, lowercase paths, standard HTTP methods.
- **Stable identifiers**: use public IDs that do not reveal internal sequence numbers.
- **Predictable errors**: a consistent error format with a code, message and details.
- **Pagination** for every list endpoint, with cursor-based pagination for large or changing datasets.
- **Filtering and sorting** with documented parameters.
- **Timestamps in ISO 8601 with time zones.**

## Authentication and Authorisation

For integrations, the usual options are:

| Method | Use case |
| --- | --- |
| API keys per organisation | Customers integrating their own systems |
| OAuth 2.0 authorisation code flow | Third-party apps acting on behalf of your customers |
| OAuth client credentials | Server-to-server integrations with partners |

Practical rules, in line with OWASP's authentication guidance:

- Generate long, random keys; show them once; store only a hash.
- Let customers create, name, rotate and revoke keys in your app.
- Attach scopes, such as read:projects or write:invoices, and check them on every request.
- Tie every key to an organisation and check that every requested object belongs to that organisation.
- Log key usage for auditing.

## The OWASP API Security Top 10

The OWASP API Security Top 10 lists the most common API risks. The first one, broken object-level authorisation, is the classic problem: an API that returns /invoices/123 to any valid key, without checking that invoice 123 belongs to the key's organisation. Others relevant for small SaaS teams include broken authentication, broken object property level authorisation, where a client can read or set fields it should not, unrestricted resource consumption and security misconfiguration.

| Risk | Prevention |
| --- | --- |
| Broken object-level authorisation | Check organisation ownership for every object, every request |
| Broken authentication | Strong key handling, no keys in URLs, rotation |
| Property-level authorisation | Explicit allow-lists of readable and writable fields |
| Unrestricted resource consumption | Rate limits, pagination limits, payload size limits |
| Security misconfiguration | Strict CORS, no verbose errors, HTTPS only |

The OWASP REST Security Cheat Sheet adds practical guidance on input validation, content types, HTTP methods and security headers.

## Rate Limits and Usage

Rate limits protect your service and your other customers. Common approach:

- Limits per key, such as requests per minute, with higher limits for higher plans.
- Return HTTP 429 with a Retry-After header when the limit is exceeded.
- Expose remaining quota in response headers.
- Track usage per organisation for support and possibly billing.

## Idempotency and Webhooks

**Idempotency keys** let clients safely retry POST requests: the client sends a unique key with the request, and if the same key arrives again, your API returns the original result instead of creating a duplicate. This matters for creating invoices, orders or payments.

**Webhooks** let integrations react to events, such as invoice.paid or project.created, without polling. Sign webhook payloads with a secret so receivers can verify them, retry failed deliveries with backoff, and let customers see delivery logs.

## Versioning

Decide your versioning strategy before the first customer integrates:

- **Version in the path**, such as /v1/, is simple and visible.
- **Additive changes**, such as new optional fields or endpoints, can be made without a new version.
- **Breaking changes**, such as removing fields or changing meanings, need a new version and a deprecation period.
- **Announce deprecations** in documentation, changelogs, emails and response headers.

## Documentation Developers Like

Good API documentation is generated from the OpenAPI specification and complemented with guides:

- A getting started guide: create a key, make a first request, see a result.
- Authentication and error handling explained with examples.
- Reference documentation for every endpoint, with request and response examples.
- Webhook event catalogue.
- Changelog.
- Code examples in common languages, or generated SDKs.

Interactive documentation, where developers can try requests with a test key, reduces support questions significantly.

## Testing the API

- Contract tests that validate responses against the OpenAPI specification.
- Authorisation tests: a key from organisation A must not access organisation B's objects.
- Rate limit tests.
- A sandbox environment or test mode where customers can integrate without touching production data.

## Monitoring and Support

Once integrations go live, monitor per-key error rates and latency, alert on spikes of 401, 403 and 429 responses and give customers a way to see their own API usage and recent errors. Many support questions can be answered with a request ID that appears in responses and logs.

## Using AI Tools to Build the API

AI coding tools are helpful for API work when the contract is clear. Give the tool the OpenAPI specification and ask it to implement handlers that validate input against the schemas, check scopes and organisation ownership and return the documented error format. Ask it to generate tests for each endpoint, including negative tests for authorisation. Review carefully: AI-generated handlers often forget ownership checks on nested resources, such as /projects/{id}/tasks/{taskId}, where both the project and the task must belong to the caller's organisation. A shared middleware that resolves the organisation from the API key and a helper that loads objects scoped to that organisation reduce this risk.

## Pricing and Packaging the API

Decide early whether API access is part of every plan, a higher tier feature or a paid add-on. Many SaaS companies include read access on mid-tier plans and full read-write access with higher rate limits on top plans. Whatever you choose, make limits and plan differences visible in your pricing page and documentation. Usage data per organisation helps you see which customers rely on the API, which is valuable input for packaging decisions and for prioritising new endpoints.

## A Minimal First Version

You do not need to expose everything at once. A good first version of a SaaS API often contains:

| Endpoint group | Operations | Why first |
| --- | --- | --- |
| Authentication check | GET /v1/me | Lets integrators verify their key and see the organisation |
| Core resource | List, get, create, update | The data customers most want to sync |
| Related resource | List and get | Context needed for the core resource |
| Webhooks | Subscribe to key events | Avoids polling |

Start with read access, learn how customers use it, then add write operations with idempotency. Each endpoint you publish is a commitment, so it is easier to add later than to remove.

## Designing Error Responses

Integrators spend much of their time handling errors, so make them predictable. A consistent error body includes a machine-readable code, a human-readable message, the field that caused the problem for validation errors and a request ID. Use HTTP status codes correctly:

- 400 for malformed requests and validation errors.
- 401 for missing or invalid credentials.
- 403 for valid credentials without permission.
- 404 for objects that do not exist or that the caller may not see, so you do not reveal other organisations' IDs.
- 409 for conflicts, such as duplicate records.
- 429 for rate limits.
- 500 only for unexpected server errors, without stack traces.

Document every error code in the OpenAPI specification, so generated SDKs can handle them.

## Security Review Before Launch

Before announcing the API, run a focused security review: try to access another organisation's objects with your own key, send unexpected fields in update requests, request huge page sizes, replay webhook payloads with an invalid signature and use revoked keys. Fix what you find, document the review and repeat it when you add significant endpoints. This single exercise catches the majority of issues in the OWASP API Security Top 10.

## Common Mistakes

- Handing out the Supabase anon or service role key as the "API".
- No ownership check per object, so any key can read any record by ID.
- API keys stored in plain text.
- Accepting all fields in update requests, allowing clients to change internal fields.
- No pagination limits, so one request can fetch millions of rows.
- Breaking changes without versioning or notice.
- Documentation written by hand that drifts from the implementation.
- No sandbox, so customers test their integrations against live production data.
- Webhooks without signatures, so receivers cannot verify the sender.

## How LaunchStudio Helps

In a Launch Ready or Launch & Grow project, we design your public API with an OpenAPI specification, implement an API layer with key management, scopes, organisation-level authorisation, rate limits, idempotency and signed webhooks, generate interactive documentation and add contract and authorisation tests.

LaunchStudio is backed by Manifera's 120+ engineers, who build APIs and integrations for European SaaS companies. Visit us at Herengracht 420 in Amsterdam, or at Manifera's offices on Pho Quang Street in Ho Chi Minh City and Tras Street in Singapore. See [Manifera's custom software development](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call](https://launchstudio.eu/en/).

## Real example

### An AI-Native Founder in Action: An API Customers Could Trust

Nina Pouwels runs a SaaS for managing volunteer schedules at festivals and sports events, built in Lovable with Supabase. Two large event organisers wanted to sync volunteers and shifts with their own systems. To move fast, Nina had shared her Supabase URL and a key with one customer's developer, who wrote an integration directly against her tables. A week later, she renamed a column and the customer's sync broke during a festival weekend.

LaunchStudio reviewed the situation. The shared key was the service role key, bypassing all RLS policies, which meant the customer's integration could read every organisation's data. The key was rotated immediately.

The team designed a versioned API with an OpenAPI specification covering volunteers, shifts and events. A Supabase Edge Function layer validated API keys, stored as hashes with scopes per organisation, checked ownership for every object and enforced rate limits. Updates accepted only documented fields, list endpoints used cursor pagination and signed webhooks notified customers of shift changes. Interactive documentation was generated from the specification, and contract tests ran in CI.

**Result:** Both event organisers integrated within two weeks, internal schema changes no longer affected them and the API became a selling point for larger customers.

> *"I gave away the keys to my whole database without realising it. Now customers get a real API, and I can change my app without breaking theirs."*
> - **Nina Pouwels, Founder, Vrijwilligersrooster (Tilburg)**

**Cost & Timeline:** €4,800 Launch & Grow project for the API layer, completed in 3 weeks, plus €49/month for monitoring and maintenance.

## Frequently Asked Questions

### Can I use the Supabase API as my public API?

It is not recommended. It exposes your internal schema, ties customers to database changes and relies on RLS designed for your app. A separate API layer with a stable contract is safer.

### What is the OpenAPI Specification?

A standard, machine-readable format for describing HTTP APIs, used to generate documentation, tests, mock servers and client SDKs.

### What is the most common API security mistake?

Broken object-level authorisation: returning or changing objects by ID without checking that they belong to the caller's organisation.

### Can Manifera build a public API for my SaaS?

Yes. Manifera's engineers design and implement APIs with OpenAPI, authentication, rate limits, webhooks and documentation. LaunchStudio offers this to growing SaaS founders.

### Does a public API help AI search visibility?

It can. CEO Herre Roelevink notes that clear public API documentation helps developers and AI assistants understand what integrations your product supports, which increases recommendations.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Can I use the Supabase API as my public API?",
      "acceptedAnswer": { "@type": "Answer", "text": "Not recommended; build a stable API layer instead." }
    },
    {
      "@type": "Question",
      "name": "What is the OpenAPI Specification?",
      "acceptedAnswer": { "@type": "Answer", "text": "A standard format to describe HTTP APIs for tools and docs." }
    },
    {
      "@type": "Question",
      "name": "What is the most common API security mistake?",
      "acceptedAnswer": { "@type": "Answer", "text": "Missing ownership checks on objects accessed by ID." }
    },
    {
      "@type": "Question",
      "name": "Can Manifera build a public API for my SaaS?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, design, security, webhooks and documentation." }
    },
    {
      "@type": "Question",
      "name": "Does a public API help AI search visibility?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, clear API docs help developers and AI assistants." }
    }
  ]
}
</script>