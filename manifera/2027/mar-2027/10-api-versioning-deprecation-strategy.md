---
title: "API Versioning and Deprecation Strategy: Evolving Public and Partner APIs Without Breaking Integrations"
keywords: "api versioning strategy, api deprecation policy, breaking changes api, sunset header deprecation header, partner api lifecycle"
buyer_stage: "Consideration"
target_persona: "Software Architect / API Product Manager"
---

# API Versioning and Deprecation Strategy: Evolving Public and Partner APIs Without Breaking Integrations

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "API Versioning and Deprecation Strategy: Evolving Public and Partner APIs Without Breaking Integrations",
  "description": "A practical guide to API versioning and deprecation for public, partner and internal APIs: what counts as a breaking change, compatibility rules, versioning schemes (URL, header, date-based, media type), designing for evolution, deprecation and sunset policies with standard HTTP headers, communication with consumers, tooling and contract checks, versioning events and webhooks, internal APIs, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-08",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/api-versioning-deprecation-strategy"},
  "about": [{"@type": "Thing", "name": "API versioning"}, {"@type": "Thing", "name": "API lifecycle management"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Google AIP-185: API Versioning", "url": "https://google.aip.dev/185"},
    {"@type": "CreativeWork", "name": "RFC 8594: The Sunset HTTP Header Field", "url": "https://www.rfc-editor.org/rfc/rfc8594"},
    {"@type": "CreativeWork", "name": "RFC 9745: The Deprecation HTTP Response Header Field", "url": "https://www.rfc-editor.org/rfc/rfc9745"},
    {"@type": "CreativeWork", "name": "Stripe: APIs as infrastructure, future-proofing Stripe with versioning", "url": "https://stripe.com/blog/api-versioning"},
    {"@type": "CreativeWork", "name": "Microsoft Learn: API design best practices", "url": "https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design"},
    {"@type": "CreativeWork", "name": "RFC 9110: HTTP Semantics", "url": "https://www.rfc-editor.org/rfc/rfc9110"},
    {"@type": "CreativeWork", "name": "AsyncAPI", "url": "https://www.asyncapi.com/"}
  ]
}
</script>

A SaaS company renames a field in its API response from "customer_name" to "name" because it reads better. The change ships on a Tuesday. On Wednesday morning, three partners report that their integrations stopped importing orders, an accounting connector posts invoices without customer names and a large customer's internal dashboard shows empty columns. The team rolls back, apologises and discovers that nobody knew exactly who used which fields. The rename was technically trivial and commercially expensive.

APIs are contracts. Once other systems depend on them, every change has consequences beyond your own codebase. At the same time, APIs must evolve: products change, mistakes need fixing and new capabilities need exposure. API versioning and deprecation policies resolve this tension by defining how changes are made, how consumers are informed and how long old behaviour remains available. This guide explains how to design such policies for public, partner and internal APIs.

## Key Takeaways

- **Know what breaks consumers**: removals, renames, type changes, new required fields and changed semantics.
- **Prefer additive, backward-compatible changes** and design APIs to tolerate evolution.
- **Choose a versioning scheme** that fits your consumers and operations, and apply it consistently.
- **Define a deprecation policy** with timelines, communication channels and standard HTTP signals such as the Deprecation and Sunset headers.
- **Track usage per consumer and version**, so you know who will be affected.
- **Automate contract checks** in CI to catch accidental breaking changes.
- **Version events and webhooks too**, not only request-response APIs.

## What Counts as a Breaking Change?

| Change | Usually breaking? |
| --- | --- |
| Adding an optional field to a response | No, if clients ignore unknown fields |
| Adding an optional request parameter | No |
| Adding a new endpoint | No |
| Removing or renaming a field or endpoint | Yes |
| Changing a field's type or format | Yes |
| Making an optional request field required | Yes |
| Changing default behaviour or semantics | Yes, even if the schema is unchanged |
| Adding a new enum value | Potentially, if clients assume a closed set |
| Tightening validation | Potentially |
| Changing error codes or formats | Yes, for clients that handle errors programmatically |

Semantic changes are the most dangerous because schema checks do not catch them. A field that used to include VAT and now excludes it breaks consumers silently. Performance and limits can be breaking too: lowering a rate limit, reducing the maximum page size or making an endpoint significantly slower can break integrations that were designed around the old behaviour.

## Designing for Evolution

Good API design reduces the need for new versions:

- **Tolerant readers**: document that clients must ignore unknown fields, and design your own clients that way.
- **Avoid exposing internal structures** that will change.
- **Use extensible structures**: objects instead of bare values where future expansion is likely.
- **Treat enums as open** in documentation, so new values do not break clients.
- **Consistent error formats**, for example problem details for HTTP APIs.
- **Pagination, filtering and sorting** designed from the start.
- **Clear semantics** for each field, documented precisely.

Microsoft's API design guidance and Google's API improvement proposals cover many of these principles in detail.

## Versioning Schemes

| Scheme | Example | Pros | Cons |
| --- | --- | --- | --- |
| URL path | /v1/orders, /v2/orders | Visible, simple to route and cache | Encourages big-bang versions, duplicates routes |
| Header | API-Version: 2027-03-01 | Clean URLs, flexible | Less visible, needs tooling |
| Date-based versions | Version pinned per account, changes released as dated versions | Fine-grained evolution, per-consumer pinning | Requires transformation layers internally |
| Media type | Accept: application/vnd.company.v2+json | Standards-aligned content negotiation | Less familiar to many developers |
| Query parameter | ?version=2 | Easy to try | Easy to misuse, caching complications |

Google's AIP-185 recommends major version numbers in the path for its APIs, with backward-compatible changes made within a major version. Stripe has described an approach in which each account is pinned to an API version by date, and the platform transforms responses for older versions, letting the API evolve continuously while consumers upgrade when ready. Choose based on consumer expectations and your capacity to maintain multiple versions.

## Major Versions Sparingly

A new major version means consumers must change their code. Reserve it for changes that cannot be made compatibly, and bundle related breaking changes together. Within a major version, evolve additively. Maintaining several major versions in parallel is costly, so define how many versions are supported at once.

## Deprecation and Sunset Policy

A deprecation policy tells consumers what to expect:

- **Deprecation notice period**: how long between announcing deprecation and removal, often at least several months for partner APIs and longer for public ones.
- **Support during deprecation**: deprecated features keep working and receive security fixes.
- **Signals in responses**: RFC 9745 defines the Deprecation response header, indicating that a resource is or will be deprecated, and RFC 8594 defines the Sunset header, indicating when a resource is expected to become unavailable. Link headers can point to migration documentation.
- **Documentation**: changelogs, migration guides and examples.
- **Final removal**: clear date, with a reminder sequence before it.

Publish the policy, so consumers can plan and so internal teams cannot make ad-hoc removals.

## Know Your Consumers

You cannot communicate with consumers you cannot identify:

- **Require authentication** with keys or tokens per consumer application.
- **Log usage per consumer, endpoint, field and version** where feasible.
- **Maintain contacts** for each integration partner.
- **Dashboards** showing which consumers still use deprecated endpoints.
- **Targeted outreach** to consumers who have not migrated as the sunset date approaches.

Usage data turns deprecation from guesswork into a managed process.

Usage tracking at field level is not always practical, but even endpoint-level data per consumer is far better than nothing. For critical fields that you plan to change, add temporary instrumentation that records whether consumers read or send them, using request parameters, field selection in GraphQL or sampling of responses. Combine this with a registry of integrations: which partner built which integration, which contacts are responsible and which business processes depend on it. Many deprecation projects stall because the technical contact for an integration left the partner company years ago; maintaining contacts as part of partner management avoids this. Unidentified traffic, such as old shared API keys, should be migrated to identifiable credentials well before any deprecation, so every caller can be reached when needed.

## Communication

- **Changelog** with every change, marked as additive, deprecated or breaking.
- **Developer newsletter or portal announcements.**
- **Direct notifications** to affected consumers.
- **Migration guides** with before-and-after examples.
- **Office hours or support channels** for large partners.
- **Status page entries** for planned removals.
- **Reminder sequence** at fixed intervals before the sunset date, escalating to account managers for key partners.

## Tooling and Contract Checks

Prevent accidental breaking changes:

- **API specifications** such as OpenAPI for HTTP APIs and AsyncAPI for event-driven interfaces, kept in version control.
- **Breaking change detection** in CI, comparing specifications between versions and failing builds on breaking changes without an explicit version bump.
- **Contract tests** with important consumers.
- **Example-based tests** for semantic behaviour, such as calculations and defaults.
- **Generated SDKs** versioned alongside the API and published to package registries.

## Versioning Events and Webhooks

Events and webhooks are APIs too:

- **Include a version or schema identifier** in event payloads.
- **Allow subscribers to choose payload versions** where you support several.
- **Evolve additively** and announce new event types and fields.
- **Deprecate old event versions** with the same policy as endpoints.

## Internal APIs

Internal APIs between teams need discipline too, though policies can be lighter:

- **Same breaking change rules** apply.
- **Consumer-driven contract tests** between services.
- **Expand and contract**: add the new field or endpoint, migrate consumers, then remove the old one.
- **Shared visibility** of who calls what, through service catalogues or tracing.

## Semantic Versioning for SDKs and Libraries

Client libraries usually follow semantic versioning: major versions for breaking changes, minor for features, patch for fixes. Align SDK releases with API changes, and document which API versions each SDK supports.

## Running Multiple Versions Internally

Supporting several versions does not have to mean maintaining several codebases. Common implementation patterns include a single internal model with translation layers that convert requests and responses to and from each supported external version, version-specific controllers or handlers that share the same domain services, and feature switches inside the domain layer keyed on the requested version, which should be used sparingly because they spread version logic throughout the code. Translation layers, the approach Stripe has described for its date-based versions, keep the core clean: the domain evolves, and each version module documents exactly how it differs from the current behaviour. Whatever pattern you choose, test every supported version automatically, because older versions break silently when nobody calls them in development.

## Versioning in GraphQL and gRPC

Not every API is REST. GraphQL APIs typically avoid explicit versions and evolve schemas additively, marking fields as deprecated with the built-in deprecation directive and removing them after a notice period; field-level usage tracking is particularly valuable here, because clients select exactly the fields they use. gRPC and Protocol Buffers have clear compatibility rules: never reuse field numbers, add new fields as optional, reserve removed field numbers and names, and introduce new packages or services for breaking changes. Apply the same deprecation policy and communication practices regardless of protocol; the mechanics differ, but consumers need the same predictability.

## Testing Backward Compatibility

Specifications catch structural breaks, but behaviour also needs protection. Maintain a suite of recorded requests and expected responses for each supported version, built from real usage patterns and anonymised where needed, and run it on every change. Include edge cases that consumers depend on: pagination boundaries, empty results, error responses for invalid input and rounding in monetary values. For important partners, consumer-driven contract tests let them encode their own expectations, which you verify in your pipeline. When a test fails, the decision to accept the change becomes explicit and documented rather than accidental.

## Pricing, SLAs and Versions

For commercial APIs, versioning interacts with contracts. Enterprise customers may negotiate guaranteed support periods for versions they depend on, longer than the standard policy. Some providers charge for extended support of old versions, which funds the maintenance burden and encourages migration. Service level agreements should specify which versions they cover. Make these terms visible internally, so engineering knows which versions carry contractual obligations before planning removals.

## Developer Experience During Migrations

Migrations go faster when they are easy. Provide side-by-side documentation of old and new behaviour, code examples in popular languages, updated SDKs released before the deprecation is announced, a sandbox where consumers can test against the new version, and tooling such as linters or scripts that scan client code for deprecated usage. Offer a way for consumers to opt into the new behaviour early, so they can migrate on their own schedule before the deadline. Collect feedback during the migration: questions that recur indicate gaps in the documentation.

## Governance

- **API owners** responsible for each API's lifecycle.
- **Review** of proposed changes, especially breaking ones.
- **Style guide** for consistent design across teams.
- **Lifecycle states**: preview, stable, deprecated, retired, published per endpoint.

Preview or beta endpoints, clearly labelled, let you gather feedback before committing to stability. State explicitly that preview features may change without the usual deprecation period, keep their usage visible and promote them to stable once the design has settled, so early adopters are rewarded rather than burned. A lightweight API review board, meeting briefly each week to look at proposed changes across teams, keeps designs consistent without slowing delivery, especially in organisations where several teams contribute to the same public API surface.

## A Worked Example: Renaming Without Breaking

Return to the renamed field from the introduction, handled properly. The team adds "name" as a new field alongside "customer_name", documents "customer_name" as deprecated in the specification and changelog, and starts returning a Deprecation header on responses that include it, with a link to the migration note. Usage logs show which API keys read the old field, based on field-level tracking for that resource. The team emails those partners, announcing a sunset date six months away, and adds a Sunset header with that date. A CI check now flags any removal of fields from the specification without an explicit version or deprecation record. Two months before the sunset, a dashboard shows that one partner still uses the old field; the account manager contacts them and they migrate in time. The old field is removed on schedule without incidents.

## Common Mistakes

- Treating renames and removals as small changes.
- No way to identify which consumers use what.
- Major versions for every change, leaving many versions to maintain.
- Deprecation without dates or with too little notice.
- Semantic changes without versioning or communication.
- No automated breaking change detection.
- Forgetting events and webhooks in versioning policies.
- Supporting old versions without automated tests, so they break unnoticed.
- Announcing deprecations before new SDKs and documentation are ready.
- Leaving changelogs vague, so consumers cannot see what changed or why.
- Ignoring contractual commitments to specific versions when planning removals.

APIs that evolve predictably become infrastructure that partners build businesses on. A clear policy, good tooling and genuine attention to consumers make that predictability achievable without freezing the product.

## Security Fixes and Breaking Changes

Sometimes security forces a breaking change: an insecure authentication method must be retired, an endpoint exposes too much data or a parameter enables abuse. Security takes precedence over normal deprecation timelines, but communication still matters. Define in the policy that security-related changes may follow shorter timelines, notify affected consumers directly with the reason and a clear deadline, offer help with migration and, where possible, mitigate the risk immediately through monitoring, rate limits or restricted access while consumers migrate. Being transparent about why a fast change is necessary preserves trust far better than an unexplained sudden removal.

## Measuring API Lifecycle Health

Track the number of supported versions and deprecated endpoints, the share of traffic on deprecated versions, the time consumers take to migrate after announcements, the number of breaking changes caught in CI versus discovered in production and support tickets related to API changes. These indicators show whether the policy works in practice. A growing share of traffic on old versions signals that migrations are too hard or communication too weak; breaking changes found in production signal gaps in automated checks. Review the indicators quarterly with API owners and adjust timelines, tooling or documentation accordingly.

## Choosing a Default for New Consumers

Decide which version new consumers receive by default. Common choices are the latest stable version, pinned at the time of their first request or API key creation, so they never receive breaking changes unexpectedly. Make the current version visible in responses and in the developer portal, show consumers which version they are pinned to and provide a simple way to test and adopt a newer version. A sensible default keeps the number of consumers on old versions small from the start.

## How Manifera Designs APIs for the Long Term

Manifera designs and maintains public, partner and internal APIs with versioning schemes, deprecation policies, OpenAPI and AsyncAPI specifications, breaking change detection in CI, usage tracking per consumer and developer documentation. We help platforms evolve without disrupting the integrations that depend on them. Our engineers in Ho Chi Minh City build and maintain the APIs, while our Amsterdam office at Herengracht 420 works with your product and partner teams. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: API product manager) Should we put the version in the URL?

URL versioning is simple and visible, suitable for many APIs. Header or date-based versioning allows finer-grained evolution but requires more tooling. Choose based on consumers and maintenance capacity, and apply it consistently.

### (Scenario: Architect) How do we avoid needing new versions often?

Design for evolution: additive changes, tolerant readers, extensible structures, open enums and clear semantics. Reserve major versions for unavoidable breaking changes.

### (Scenario: Developer) How do we signal deprecation in the API itself?

Use the Deprecation response header defined in RFC 9745 and the Sunset header defined in RFC 8594, with links to migration documentation, in addition to changelogs and direct communication.

### (Scenario: Partner manager) How long should deprecation periods be?

Long enough for partners to plan and implement changes, commonly several months for partner APIs and longer for widely used public APIs, stated in a published policy.

### (Scenario: Marketing manager of an API product) Does API stability matter for growth?

Yes. Partners choose platforms they can rely on. CEO Herre Roelevink notes that clear changelogs and stable documentation also help developers and AI coding assistants integrate correctly, which increasingly influences which APIs get adopted.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: API product manager) Should we put the version in the URL?", "acceptedAnswer": {"@type": "Answer", "text": "It is simple and visible; header or date-based versioning offers finer evolution with more tooling."}},
    {"@type": "Question", "name": "(Scenario: Architect) How do we avoid needing new versions often?", "acceptedAnswer": {"@type": "Answer", "text": "Design for additive evolution with tolerant readers and open enums."}},
    {"@type": "Question", "name": "(Scenario: Developer) How do we signal deprecation in the API itself?", "acceptedAnswer": {"@type": "Answer", "text": "Use the Deprecation and Sunset headers with migration links."}},
    {"@type": "Question", "name": "(Scenario: Partner manager) How long should deprecation periods be?", "acceptedAnswer": {"@type": "Answer", "text": "Several months for partner APIs, longer for public APIs, in a published policy."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager of an API product) Does API stability matter for growth?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, partners adopt platforms they can rely on."}}
  ]
}
</script>
