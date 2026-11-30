---
title: "Micro-Frontends: When Splitting the Frontend Pays Off and When It Creates Chaos"
keywords: "micro frontends architecture, micro frontend module federation, frontend architecture for large teams, single-spa micro frontends, splitting a frontend monolith"
buyer_stage: "Consideration"
target_persona: "Frontend Architect / CTO"
---

# Micro-Frontends: When Splitting the Frontend Pays Off and When It Creates Chaos

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Micro-Frontends: When Splitting the Frontend Pays Off and When It Creates Chaos",
  "description": "A balanced guide to micro-frontend architecture: what micro-frontends are, the organisational problems they solve, integration approaches (build-time, server-side composition, client-side with module federation or single-spa, iframes), shared design systems, state and communication, routing, performance, testing, deployment, governance, alternatives such as a modular frontend monolith, a migration path and a decision checklist.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-23",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/micro-frontends"},
  "about": [{"@type": "Thing", "name": "Micro-frontends"}, {"@type": "Thing", "name": "Frontend architecture"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Martin Fowler: Micro Frontends (Cam Jackson)", "url": "https://martinfowler.com/articles/micro-frontends.html"},
    {"@type": "CreativeWork", "name": "webpack: Module Federation", "url": "https://webpack.js.org/concepts/module-federation/"},
    {"@type": "CreativeWork", "name": "Module Federation", "url": "https://module-federation.io/"},
    {"@type": "CreativeWork", "name": "single-spa", "url": "https://single-spa.js.org/"},
    {"@type": "CreativeWork", "name": "Micro Frontends (micro-frontends.org)", "url": "https://micro-frontends.org/"},
    {"@type": "CreativeWork", "name": "web.dev: Web Vitals", "url": "https://web.dev/articles/vitals"}
  ]
}
</script>

Five product teams work on the same customer portal. Each owns a business area: orders, invoices, service requests, account management and a product configurator. They share one frontend repository and one release train. Every two weeks, all changes are merged, tested together and released at once. A bug in the configurator blocks the invoice team's urgent fix. Upgrading the frontend framework requires coordinating all five teams for months. The teams are autonomous on paper and tightly coupled in practice.

Micro-frontends address this situation by applying the ideas behind microservices to the frontend: split the user interface into parts owned by independent teams, developed and deployed separately, and composed into one experience for users. Cam Jackson's widely read article on Martin Fowler's site describes the approach and its trade-offs. Done well, micro-frontends let large organisations move faster. Done for the wrong reasons, they add complexity, duplicate dependencies, slow down pages and fragment the user experience. This guide explains when micro-frontends pay off and how to implement them responsibly.

## Key Takeaways

- **Micro-frontends solve organisational scaling problems**, not technical ones. They make sense when multiple teams need to release parts of a frontend independently.
- **For one or two teams, a well-structured modular frontend** is usually better.
- **Integration approaches** range from build-time packages to server-side composition, client-side runtime composition with module federation or single-spa, and iframes.
- **A shared design system** is essential for a consistent user experience.
- **Communication between micro-frontends should be minimal and explicit.**
- **Performance needs active management**: shared dependencies, loading strategies and budgets.
- **Governance** determines whether independence produces speed or chaos.

## What Micro-Frontends Are

A micro-frontend is a part of a web application, typically aligned with a business domain, that a team owns end to end: code, tests, build, deployment and often the corresponding backend services. A container or shell application composes micro-frontends into pages and handles shared concerns such as navigation, authentication and layout.

Principles often associated with micro-frontends, described on micro-frontends.org and in the Fowler article, include:

- **Team ownership** of a business area from database to user interface.
- **Independent deployment** of each micro-frontend.
- **Technology agnosticism** in principle, though in practice most organisations standardise on one framework.
- **Isolation** of code, styles and state, avoiding hidden coupling.
- **Native browser features** for communication where possible.

## Problems Micro-Frontends Solve

- **Release coupling**: teams can deploy independently.
- **Codebase size**: each team works in a smaller, understandable codebase.
- **Ownership clarity**: each area has a clear owner.
- **Incremental modernisation**: new parts can use newer technology while old parts remain, useful when migrating from legacy frontends.
- **Scaling the organisation**: adding teams without adding coordination overhead proportionally.

If none of these problems exist, micro-frontends add cost without benefit.

## Integration Approaches

| Approach | How it works | Pros | Cons |
| --- | --- | --- | --- |
| Build-time integration | Micro-frontends published as packages, combined in one build | Simple, good performance | Releases coupled again at build time |
| Server-side composition | Server or edge assembles page fragments from different services | Fast first render, good SEO | Requires composition infrastructure |
| Client-side runtime composition | Shell loads micro-frontends in the browser, for example with module federation or single-spa | Independent deployment, flexible | More complex, performance risks |
| iframes | Each micro-frontend in an iframe | Strong isolation | Poor integration of layout, accessibility and navigation |
| Web components | Micro-frontends exposed as custom elements | Framework-neutral contract | Styling and state challenges |

### Module Federation

Module Federation, introduced in webpack and now available as a broader project for several build tools, allows separately built and deployed applications to share code at runtime. A host application loads remote modules exposed by other applications and can share dependencies such as the framework library, avoiding duplicate downloads. This has become a popular foundation for client-side micro-frontends.

### single-spa

single-spa is a framework for orchestrating multiple frontend applications on one page, handling lifecycle events such as mounting and unmounting applications based on routes. It supports different frameworks and can be combined with module federation.

### Server-Side and Edge Composition

For content-heavy and SEO-sensitive sites, assembling pages on the server or at the edge from fragments produced by different teams provides fast first renders. Frameworks and platforms increasingly support composition patterns, but they require careful caching and error handling.

## Shared Design System

Users should not notice team boundaries. A shared design system provides:

- **Components** such as buttons, forms, tables, dialogs and navigation, with accessibility built in.
- **Design tokens** for colours, typography and spacing.
- **Guidelines** for layout, patterns and content.
- **Versioning and distribution**, typically as packages, with clear upgrade policies.

Without a design system, micro-frontends drift visually and behaviourally, and accessibility becomes inconsistent.

## State and Communication

Micro-frontends should be as independent as possible:

- **Avoid shared global state stores** across micro-frontends; they recreate coupling.
- **Communicate through explicit contracts**: URL parameters, custom browser events, a minimal event bus or shared backend APIs.
- **Share identity and session** through the shell or a shared authentication library.
- **Keep shared libraries small and stable.**

If two micro-frontends need constant, detailed coordination, they may belong together.

## Routing and Navigation

The shell typically owns top-level routing, delegating sub-routes to micro-frontends. Consistent navigation, breadcrumbs, deep linking and browser history behaviour must work across boundaries. Define routing contracts early: which micro-frontend owns which URL paths.

## Performance

Micro-frontends can harm performance if unmanaged:

- **Duplicate dependencies**: each micro-frontend bundling its own copy of a framework. Share core libraries through module federation or import maps, with version alignment.
- **Too many requests**: loading many separate bundles. Use loading strategies and prefetching.
- **Layout shifts** when fragments load at different times, affecting Core Web Vitals as described on web.dev.
- **Inconsistent caching.**

Set performance budgets per micro-frontend and for the composed page, and measure real user performance.

## Testing

- **Unit and component tests** within each micro-frontend.
- **Contract tests** for interfaces between micro-frontends and the shell: exposed modules, events and routes.
- **End-to-end tests** for critical cross-domain journeys, such as ordering from the configurator to checkout.
- **Visual regression tests** against the design system.
- **Independent test environments** where each team can test its micro-frontend with the current versions of others.

## Deployment and Versioning

Independent deployment is the core benefit, so make it safe:

- **Each micro-frontend has its own pipeline**, deploying to a CDN or hosting location.
- **The shell resolves versions** through manifests or configuration, enabling controlled rollouts and rollbacks.
- **Backward-compatible contracts**, so a new version of one micro-frontend does not break others.
- **Feature flags** for gradual activation.
- **Monitoring per micro-frontend** for errors and performance.

## Security and Authentication Across Micro-Frontends

Splitting the frontend must not fragment security. Authentication belongs in the shell or a shared library, so every micro-frontend receives the same session and identity information without implementing login itself. Tokens should be handled consistently, ideally with backend-for-frontend patterns that keep access tokens out of browser-accessible storage. Each micro-frontend still calls its own backend services, which must authorise every request independently. Content security policies become more complex when bundles load from several origins, so define allowed sources centrally. Dependency scanning and update policies apply to every micro-frontend, and a vulnerability in a shared library must be patched everywhere, which is easier when versions are aligned and tracked in one place.

## Observability Per Team and Per Page

When something breaks on a composed page, it must be clear which micro-frontend caused it. Tag errors, performance metrics and logs with the micro-frontend name and version, use error boundaries so a failing fragment shows a graceful fallback instead of breaking the whole page, and give each team dashboards for its own area. At the same time, monitor composed pages as users experience them, because a page can be slow even when every fragment meets its own budget. A shared observability setup, owned by the platform team, keeps this consistent.

## Developer Experience

Independent teams still need to see their work in context. Provide a local development setup in which a team can run its own micro-frontend against deployed versions of the shell and other fragments, preview environments per pull request and shared mocks for cross-domain events. Good documentation of contracts and a template for new micro-frontends reduce onboarding time. When developer experience is poor, teams start copying code between micro-frontends or bypass contracts, which erodes the architecture from within.

## Data Fetching and Caching Between Fragments

Each micro-frontend usually fetches its own data from its own backend services, which keeps ownership clear but can lead to duplicate requests when several fragments need the same information, such as the current customer or cart. Options include a small set of shared, cached client services provided by the shell for truly cross-cutting data, server-side composition that fetches shared data once, or accepting some duplication in exchange for independence. Make the choice explicit and document which data is shared, who owns it and how it is invalidated, so teams do not each build their own slightly different caches of the same information.

## Governance

Independence without alignment creates chaos. Lightweight governance includes:

- **A frontend platform team** owning the shell, shared tooling, design system integration and standards.
- **Agreed technology baseline**: framework, versions, build tooling, testing tools.
- **Contracts and documentation** for routes, events and shared libraries.
- **Performance and accessibility standards** with automated checks.
- **Regular alignment** across teams on upgrades and shared concerns.

## Alternatives: The Modular Frontend Monolith

For many organisations, a modular frontend monolith delivers most benefits with less complexity: one application, structured into domain modules with clear boundaries, owned by teams, with code ownership rules, enforced module boundaries and fast CI. Monorepo tools help manage this at scale. Releases remain shared, but with good automation and feature flags, shared releases can still be frequent and low-risk.

| Situation | Recommended approach |
| --- | --- |
| One or two teams | Modular frontend monolith |
| Several teams, shared release acceptable | Modular monolith in a monorepo with ownership rules |
| Several teams needing independent releases | Micro-frontends with shared design system |
| Migrating a large legacy frontend incrementally | Micro-frontends as a strangler approach |
| Multiple brands or products sharing parts | Shared component libraries, possibly micro-frontends |

## A Migration Path

Moving from a frontend monolith to micro-frontends incrementally:

1. **Define domains and ownership**, aligned with teams and backend services.
2. **Establish the design system** and shared libraries.
3. **Build the shell** with routing, authentication and layout.
4. **Extract one domain** as the first micro-frontend, with its own pipeline.
5. **Measure** performance, team velocity and stability.
6. **Continue extracting** domains where independence adds value.
7. **Retire** the old monolith parts.

This also works as a strangler approach for legacy frontends, such as older AngularJS applications: new micro-frontends replace old screens one by one.

## A Worked Example: The Five-Team Portal

Return to the customer portal from the introduction. The organisation decides that independent releases are worth the investment, because the configurator team ships several times per week while other areas change less often. A frontend platform team builds a shell that handles authentication with the corporate identity provider, top-level navigation, layout and error boundaries. The five domains become micro-frontends loaded through module federation, sharing a single version of the framework and the design system. Each team owns its routes, deploys to a CDN through its own pipeline and registers new versions in a manifest that the shell reads, allowing instant rollback. Cross-domain communication is limited to a handful of documented browser events, such as "configuration added to cart", and to shared backend APIs. A performance budget for the composed portal pages is enforced in CI, and real user monitoring shows Core Web Vitals per micro-frontend. Within a few months, the invoice team can release fixes the same day, the configurator team experiments freely and a framework upgrade is rolled out domain by domain rather than in one risky release.

## Accessibility Across Boundaries

Accessibility problems often appear exactly at the seams between micro-frontends: focus lost when one fragment replaces another, duplicate landmarks or headings, skip links that do not reach the right content, and announcements for dynamic changes that only some teams implement. Define accessibility responsibilities explicitly. The shell owns page structure, landmarks, skip links and focus management on navigation; micro-frontends own the accessibility of their content and use design system components that already meet WCAG requirements. Include cross-boundary journeys in accessibility testing with keyboard and screen readers, because automated checks within a single fragment will not catch problems that only appear when fragments are combined.

## Cost and Team Size Considerations

Micro-frontends carry fixed costs: a platform team, shared tooling, contract tests, additional pipelines and more complex monitoring. These costs are justified when they unlock real speed for several teams. A rough rule of thumb used by many organisations is that the approach starts paying off once several autonomous teams work on the same frontend and coordination becomes a bottleneck. Below that size, the same budget usually delivers more value when invested in a modular monolith, better test automation and faster pipelines. Revisit the decision as the organisation grows; moving from a well-structured modular monolith to micro-frontends later is far easier than untangling a poorly structured one.

## Upgrading Frameworks Domain by Domain

One practical advantage of micro-frontends is the ability to upgrade frameworks and libraries gradually. With shared dependencies managed through module federation, a major framework upgrade can be prepared by the platform team, then adopted by one micro-frontend at a time, provided the shell and shared libraries support both versions during the transition. Plan these transitions deliberately and keep the period with multiple versions short, because running several framework versions on the same page increases bundle size and complexity. Publish an upgrade calendar with target dates per team, and track progress on a shared dashboard so no micro-frontend is left behind on an unsupported version.

## Decision Checklist

Micro-frontends are likely worth it if:

- Several teams work on the same frontend and are blocked by shared releases.
- Domains are reasonably independent from a user journey perspective.
- You can invest in a platform team, shell and design system.
- You have performance and accessibility discipline.
- You need incremental migration of a large legacy frontend.

If most of these are not true, start with a modular frontend monolith.

## Common Mistakes

- Adopting micro-frontends for a small team.
- Allowing every team to choose a different framework.
- Shared global state across micro-frontends.
- No design system, leading to inconsistent experiences.
- Duplicate framework bundles slowing pages down.
- No contract tests, so deployments break other teams.
- Splitting domains that users experience as one tightly integrated flow.
- Implementing authentication separately in each micro-frontend.
- Monitoring fragments individually but never the composed page users actually see.
- Leaving accessibility of cross-boundary journeys to chance.

Micro-frontends are an organisational tool expressed in architecture. When team structure, release needs and governance justify them, they unlock real autonomy. When they do not, a well-structured single frontend will serve users and teams better, with a fraction of the complexity.

## How Manifera Approaches Frontend Architecture

Manifera helps organisations choose between modular frontend monoliths and micro-frontends based on team structure and release needs, and implements either with design systems, module federation or server-side composition, contract testing, performance budgets and governance. We also use micro-frontends as a strangler approach to modernise legacy frontends screen by screen. Our frontend engineers in Ho Chi Minh City work in domain-aligned teams, coordinated with your product owners from our Amsterdam office at Herengracht 420. Since 2014 we have delivered more than 160 projects for over 120 clients. See our [web app development services](https://www.manifera.com/services/web-app-develop/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO with three frontend teams) Do we need micro-frontends?

Only if shared releases and codebase coupling are slowing teams down significantly. Often a modular monolith with clear ownership, monorepo tooling and frequent automated releases is enough.

### (Scenario: Frontend architect) Should each team be allowed to use a different framework?

Technically possible, but rarely wise. Standardise on one framework and version range to keep performance, hiring and maintenance manageable; reserve exceptions for migrations.

### (Scenario: Product owner worried about consistency) How do we keep the user experience consistent?

With a shared design system, common layout and navigation in the shell, accessibility standards and visual regression testing.

### (Scenario: Developer) How should micro-frontends communicate?

Minimally and explicitly: URLs, documented browser events and backend APIs. Avoid shared global state.

### (Scenario: Marketing manager concerned about SEO) Do micro-frontends hurt search visibility?

They can if pages are composed only in the browser and load slowly. Server-side composition and performance budgets prevent this. CEO Herre Roelevink emphasises that fast, consistently structured pages are what both search engines and AI answer engines reward.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO with three frontend teams) Do we need micro-frontends?", "acceptedAnswer": {"@type": "Answer", "text": "Only if shared releases significantly slow teams; often a modular monolith suffices."}},
    {"@type": "Question", "name": "(Scenario: Frontend architect) Should each team be allowed to use a different framework?", "acceptedAnswer": {"@type": "Answer", "text": "Rarely wise; standardise and allow exceptions for migrations."}},
    {"@type": "Question", "name": "(Scenario: Product owner worried about consistency) How do we keep the user experience consistent?", "acceptedAnswer": {"@type": "Answer", "text": "Shared design system, shell layout, accessibility standards and visual tests."}},
    {"@type": "Question", "name": "(Scenario: Developer) How should micro-frontends communicate?", "acceptedAnswer": {"@type": "Answer", "text": "Minimally via URLs, documented events and backend APIs."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager concerned about SEO) Do micro-frontends hurt search visibility?", "acceptedAnswer": {"@type": "Answer", "text": "They can if client-only and slow; use server-side composition and budgets."}}
  ]
}
</script>
