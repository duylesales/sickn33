---
title: "The Backend for Frontend Pattern: When Your Web and Mobile Apps Need Their Own API"
keywords: "backend for frontend pattern, bff pattern, backends for frontends, api for mobile and web, bff authentication"
buyer_stage: "Consideration"
target_persona: "CTO / Software Architect of a Company With Web, Mobile and Partner Interfaces"
---

# The Backend for Frontend Pattern: When Your Web and Mobile Apps Need Their Own API

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "The Backend for Frontend Pattern: When Your Web and Mobile Apps Need Their Own API",
  "description": "A practical guide to the backend for frontend (BFF) pattern: the problems of a general-purpose API serving web, mobile and partners, what a BFF is and does, aggregation of downstream calls, team ownership and autonomy, the BFF as a security pattern for browser-based apps in the IETF OAuth guidance, GraphQL as an alternative, cross-cutting concerns, how many BFFs, operations, when not to use it and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-04-09",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/backend-for-frontend-pattern"},
  "about": [{"@type": "Thing", "name": "Backend for Frontend"}, {"@type": "Thing", "name": "API design"}, {"@type": "Thing", "name": "Mobile and web architecture"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Sam Newman: Backends For Frontends", "url": "https://samnewman.io/patterns/architectural/bff/"},
    {"@type": "CreativeWork", "name": "Backends for Frontends pattern - Azure Architecture Center", "url": "https://learn.microsoft.com/en-us/azure/architecture/patterns/backends-for-frontends"},
    {"@type": "CreativeWork", "name": "OAuth 2.0 for Browser-Based Applications (IETF draft)", "url": "https://datatracker.ietf.org/doc/draft-ietf-oauth-browser-based-apps/"}
  ]
}
</script>

A Dutch retailer of home and garden products runs a webshop, a mobile app for loyalty customers and an in-store tablet application for staff. All three talk to the same general-purpose API. The mobile team complains that screens need five or six calls and download far more data than they display. The web team waits weeks for API changes because every change must be checked against the mobile app and the store application. The API team is caught in the middle, with a backlog full of conflicting requests. An architect proposes introducing a backend for frontend for each interface.

The backend for frontend pattern, often shortened to BFF, was popularised by Sam Newman and is described in Microsoft's Azure Architecture Center. It is simple in principle: give each user interface its own small backend, tailored to its needs. Applied well, it speeds up teams and improves user experience. Applied blindly, it multiplies services and duplication. This guide explains when and how to use it.

## Key Takeaways

- **A general-purpose API serving many interfaces becomes a bottleneck**: conflicting requirements, coordination overhead and payloads that suit nobody.
- **A BFF is a backend dedicated to one user experience**, sitting between that frontend and the downstream services.
- **BFFs aggregate and tailor**: they combine downstream calls and return exactly what the interface needs.
- **Ownership matters**: Sam Newman argues the BFF works best when owned by the team building the interface.
- **BFF is also a security pattern**: the IETF OAuth draft for browser-based apps presents the BFF as the most secure of its architecture patterns, keeping tokens out of the browser.
- **It is not always needed**: Microsoft notes it may not suit cases where interfaces make the same requests or only one interface exists.
- **Keep BFFs thin**: client-specific logic only; cross-cutting concerns and business logic belong elsewhere.

## The Problem With a General-Purpose API

Sam Newman describes the typical evolution: an application built for desktop web gets a mobile interface, and the team adds functionality to a single, general-purpose API. That works while the interfaces need similar calls. But mobile experiences differ: less screen space means less data per screen, many connections drain battery and data plans, and the interactions themselves differ. Newman uses a retailer as example: on desktop customers browse and order, while on mobile they might scan barcodes for price comparisons or receive context-based offers in store.

Microsoft's description adds the organisational side: a backend serving multiple frontends faces competing demands, frequent updates and bottlenecks, and when a separate team manages it, changes requested by one frontend team must be validated with others, causing delays.

The symptoms are recognisable:

- Interfaces make many calls to build one screen.
- Responses contain far more data than the interface uses.
- API changes are slow because every consumer must agree.
- The API accumulates interface-specific parameters and endpoints.

## What a BFF Is

Microsoft defines the solution as a layer that handles only interface-specific requirements, sitting between the frontend client and backend services, with one BFF per interface such as web and mobile. Each BFF is smaller and less complex than a shared backend, and the frontend team can manage it independently, with control over language, release cadence and priorities.

A BFF typically:

- Exposes endpoints shaped around screens and user flows of its interface.
- Calls one or more downstream services, often in parallel, and combines the results.
- Removes data the interface does not need and formats data for display.
- Handles interface-specific concerns such as pagination styles or device capabilities.

## Aggregation of Downstream Calls

In a service architecture, one screen often needs data from several services: product details, stock, prices, reviews, customer status. Without a BFF, the client makes all these calls over a mobile network. With a BFF, the client makes one call; the BFF calls downstream services over the fast internal network, in parallel where possible, and returns one tailored response.

Aggregation needs care:

- Handle partial failures gracefully: if reviews are unavailable, return the product without reviews instead of failing the whole screen.
- Set timeouts per downstream call so one slow service does not block everything.
- Cache where data allows it.
- Keep track of which downstream calls each endpoint makes, so changes in services can be traced to affected screens.

## Team Ownership and Autonomy

Sam Newman emphasises ownership: when the team building the user interface also owns its BFF, it can evolve the BFF's API together with the frontend and iterate quickly, while the BFF calls downstream services without interrupting UI development. The team can also decide where functionality lives, for example moving logic server-side to simplify a native mobile app or to release changes without waiting for app store approval.

This is the organisational heart of the pattern. A BFF owned by a separate backend team recreates the same coordination problem it was meant to solve.

## How Many BFFs?

The common guideline is one BFF per user experience. Web and mobile usually get separate BFFs. Whether iOS and Android share one BFF depends on whether their experiences are the same; often they are, and one mobile BFF suffices. Microsoft advises evaluating the number of services against their costs, consolidating where interfaces make the same requests, but warns that sharing one BFF between interfaces with different requirements complicates its growth.

| Interface | Typical choice |
|---|---|
| Desktop and mobile web | One web BFF |
| iOS and Android with same features | One mobile BFF |
| In-store or internal tablet app | Its own BFF if needs differ substantially |
| Partner or third-party API | A dedicated partner API with its own contract |

## BFF as a Security Pattern for Browser Apps

The BFF has gained a second meaning in security. The IETF draft "OAuth 2.0 for Browser-Based Applications" describes several architecture patterns for browser-based apps, presented in decreasing order of security, with the BFF first. In this pattern, the BFF has three core responsibilities: it acts as a confidential OAuth client towards the authorisation server, it manages access and refresh tokens within a cookie-based session so that tokens are never exposed to the browser application, and it forwards requests to resource servers with the correct access token.

The benefit is that a cross-site scripting vulnerability in the frontend cannot steal tokens, because the browser never holds them. For applications handling sensitive data, such as financial or health information, this is a strong argument for a BFF even when there is only one interface. Secure cookie settings and protection against cross-site request forgery then become essential parts of the design.

## GraphQL as an Alternative

Microsoft notes that many BFFs use REST APIs, but that GraphQL implementations are emerging as an alternative: clients request exactly the data they need, which can remove the need for a separate BFF layer. GraphQL solves over-fetching and aggregation well. It does not by itself solve team ownership, interface-specific behaviour or token handling in the browser, so some organisations combine both: a GraphQL layer per interface, owned by the frontend team.

## Cross-Cutting Concerns

Microsoft advises that the BFF should only handle client-specific logic and that cross-cutting features such as monitoring and authorisation be abstracted, with patterns such as gatekeeping, rate limiting and routing handled separately. Sam Newman discusses perimeter concerns such as authentication and request logging and notes the trade-off: an extra layer adds latency and deployment complexity, while shared libraries in each BFF create coupling.

A practical split:

| Concern | Where it usually lives |
|---|---|
| Interface-specific aggregation and shaping | BFF |
| Session handling and token management for browser apps | Web BFF |
| Rate limiting, TLS termination, routing | API gateway or edge |
| Business rules and data ownership | Downstream services |
| Authorisation decisions on data | Downstream services, with BFF passing identity |
| Logging, metrics, tracing | Shared platform, instrumented in every service |

## Keep Business Logic Out of the BFF

The most common failure mode is business logic creeping into BFFs: price calculations, eligibility rules or validation implemented in each BFF. The rules then diverge between web and mobile, and customers see different results. Microsoft acknowledges that code duplication is a probable outcome of the pattern and must be weighed against tailored experiences. Duplicating presentation logic is acceptable; duplicating business rules is not. Business rules belong in downstream services that all BFFs call.

## Performance and Latency

Microsoft points out that a BFF adds a network hop and may increase latency. In practice, for mobile clients the reduction in calls over the mobile network usually outweighs the extra internal hop. Measure end-to-end latency per screen before and after, and design BFF endpoints to make downstream calls in parallel.

## Operations

Each BFF is another service with its own life cycle, deployments, monitoring and security needs, as Microsoft notes. Make that sustainable:

- Use the same deployment platform, templates and observability for all BFFs.
- Instrument BFFs with distributed tracing so a slow screen can be traced to a downstream service.
- Define service-level objectives per BFF based on the user experience.
- Include BFFs in security testing, especially the web BFF that handles sessions.

## Testing a BFF

Because a BFF sits between interface and services, it needs its own testing strategy:

- **Contract tests with downstream services**, so changes in a service that would break a BFF endpoint are caught before deployment.
- **Endpoint tests** that verify the shape of responses the interface depends on, including partial-failure behaviour when a downstream service is unavailable.
- **End-to-end tests** for critical user journeys, running the real interface against the BFF.
- **Security tests** for the web BFF: session fixation, cookie flags, cross-site request forgery protection and proper token refresh.
- **Load tests** that reflect the fan-out to downstream services, because one BFF call may generate several internal calls.

The team that owns the BFF owns these tests, which keeps feedback loops short.

## Documentation and Discoverability

Every BFF endpoint exists for a screen or flow. Document that mapping: which endpoint serves which screen, which downstream services it calls and which fields it returns. Generate API descriptions from code where possible and keep them in the same repository as the interface. When downstream teams plan changes, this documentation shows them which screens could be affected, and when product owners ask why a screen is slow, it shows where to look.

## When Not to Use a BFF

According to Microsoft, the pattern might not be suitable when interfaces make the same or similar requests to the backend, or when only one interface interacts with the backend. Sam Newman suggests that for an application providing only a web UI, a BFF makes sense mainly when significant server-side aggregation is needed, but that he would strongly consider BFFs from the outset once a mobile UI or third party needs specific functionality. The security variant is an exception: a single web application may still benefit from a BFF to keep tokens out of the browser.

## Introducing BFFs Into an Existing Landscape

Most organisations introduce BFFs into an existing architecture with a general-purpose API. An incremental path:

1. Start with the interface that suffers most, often mobile.
2. Create a BFF that initially proxies the existing API, so nothing changes for users.
3. Add tailored endpoints screen by screen, replacing multiple client calls with one BFF call.
4. Move interface-specific endpoints out of the general-purpose API into the BFF.
5. Repeat for the next interface, sharing deployment templates and tooling.

## Versioning and Mobile Releases

Mobile apps complicate change: users do not update immediately, so several app versions call the BFF at the same time. The mobile BFF must support older versions for a defined period. Practical techniques are additive changes, versioned endpoints for breaking changes, a minimum supported app version with a forced update mechanism, and monitoring which app versions are still in use. Because the mobile team owns the BFF, it can plan these transitions together with app releases.

## A Worked Example: Webshop, App and Store Tablets

Return to the home and garden retailer. The mobile team creates a mobile BFF first, which initially proxies the general-purpose API and then gains screen-shaped endpoints: the product screen now needs one call instead of six, combining product, stock in the nearest store, price and loyalty status. The web team creates a web BFF that also handles login and keeps tokens in a server-side session, following the IETF guidance for browser-based apps. The store tablet app, which needs stock across stores and staff functions, gets its own small BFF. Pricing and loyalty rules stay in downstream services. API change requests between teams drop sharply, and the mobile app's product screen loads noticeably faster on mobile networks.

## Common Mistakes

- Creating a BFF owned by a separate backend team.
- Putting business rules in BFFs, causing inconsistent behaviour.
- One BFF per platform when experiences are identical, duplicating work.
- One shared BFF for interfaces with very different needs.
- Failing the whole response when one downstream service is unavailable.
- Ignoring the operational cost of extra services.
- Exposing tokens to the browser when a BFF could keep them server-side.

## How Manifera Builds Web, Mobile and API Architectures

Manifera designs and builds web applications, mobile apps and the APIs behind them, including BFF layers, API gateways, secure session handling for browser applications and service architectures. Our engineers in Ho Chi Minh City build these systems, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [web application development services](https://www.manifera.com/services/web-app-develop/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO) Do we need a BFF if we only have a web application?

Not always. It helps when there is heavy server-side aggregation or when you want to keep OAuth tokens out of the browser.

### (Scenario: Architect) Should iOS and Android each get a BFF?

Only if their experiences differ. With identical features, one mobile BFF is usually enough.

### (Scenario: Mobile lead) Who should own the mobile BFF?

The team building the mobile app, so the API and the app can evolve together.

### (Scenario: Security officer) How does a BFF improve security?

It acts as a confidential OAuth client and keeps tokens in a server-side session, so a browser-side attack cannot steal them.

### (Scenario: Developer) Can GraphQL replace a BFF?

It can solve over-fetching and aggregation, but not team ownership or token handling by itself.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO) Do we need a BFF if we only have a web application?", "acceptedAnswer": {"@type": "Answer", "text": "Not always; useful for heavy aggregation or keeping tokens out of the browser."}},
    {"@type": "Question", "name": "(Scenario: Architect) Should iOS and Android each get a BFF?", "acceptedAnswer": {"@type": "Answer", "text": "Only if their experiences differ."}},
    {"@type": "Question", "name": "(Scenario: Mobile lead) Who should own the mobile BFF?", "acceptedAnswer": {"@type": "Answer", "text": "The team building the mobile app."}},
    {"@type": "Question", "name": "(Scenario: Security officer) How does a BFF improve security?", "acceptedAnswer": {"@type": "Answer", "text": "It keeps OAuth tokens server-side as a confidential client."}},
    {"@type": "Question", "name": "(Scenario: Developer) Can GraphQL replace a BFF?", "acceptedAnswer": {"@type": "Answer", "text": "Partly; not team ownership or token handling."}}
  ]
}
</script>
