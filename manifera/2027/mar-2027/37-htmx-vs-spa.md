---
title: "HTMX vs SPA: Choosing Between Hypermedia and Single-Page Applications for Business Software"
keywords: "htmx vs spa, hypermedia driven applications, single page application alternative, server-rendered web apps, htmx vs react"
buyer_stage: "Consideration"
target_persona: "CTO / Lead Developer / Product Owner"
---

# HTMX vs SPA: Choosing Between Hypermedia and Single-Page Applications for Business Software

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "HTMX vs SPA: Choosing Between Hypermedia and Single-Page Applications for Business Software",
  "description": "A practical comparison of HTMX and hypermedia-driven applications with single-page applications built with frameworks such as React: how each works, strengths and limits, team and skills, performance, SEO and accessibility, state management, offline and mobile needs, security, testing, hybrid approaches, migration, a decision framework, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-19",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/htmx-vs-spa"},
  "about": [{"@type": "Thing", "name": "HTMX"}, {"@type": "Thing", "name": "Single-page applications"}, {"@type": "Thing", "name": "Web application architecture"}],
  "citation": [
    {"@type": "CreativeWork", "name": "htmx", "url": "https://htmx.org/"},
    {"@type": "CreativeWork", "name": "htmx documentation", "url": "https://htmx.org/docs/"},
    {"@type": "CreativeWork", "name": "htmx essay: Hypermedia-Driven Applications", "url": "https://htmx.org/essays/hypermedia-driven-applications/"},
    {"@type": "CreativeWork", "name": "htmx essay: When should you use hypermedia?", "url": "https://htmx.org/essays/when-to-use-hypermedia/"},
    {"@type": "CreativeWork", "name": "htmx essay: A real world React to htmx port", "url": "https://htmx.org/essays/a-real-world-react-to-htmx-port/"},
    {"@type": "CreativeWork", "name": "Hotwire", "url": "https://hotwired.dev/"},
    {"@type": "CreativeWork", "name": "Turbo handbook", "url": "https://turbo.hotwired.dev/"},
    {"@type": "CreativeWork", "name": "React", "url": "https://react.dev/"},
    {"@type": "CreativeWork", "name": "Alpine.js", "url": "https://alpinejs.dev/"},
    {"@type": "CreativeWork", "name": "web.dev: Web Vitals", "url": "https://web.dev/articles/vitals"},
    {"@type": "CreativeWork", "name": "W3C: Web Content Accessibility Guidelines", "url": "https://www.w3.org/WAI/standards-guidelines/wcag/"}
  ]
}
</script>

A mid-sized Dutch installation company wants a new internal portal for planning jobs, recording hours and managing materials. The previous portal was built as a single-page application with a separate React front end and a REST API. It works, but the company's small development team of three spends much of its time keeping two codebases in sync: every new field means changes to the database, the API, the API client, the front-end state and the form. Build tooling breaks after dependency updates, and the team's backend developers feel uncomfortable in the front-end code. A developer proposes rebuilding the portal with server-rendered pages enhanced by HTMX. The product owner wonders whether that means going back to the clunky web of the early 2000s.

The debate between hypermedia approaches such as HTMX and single-page applications built with frameworks such as React has become lively. Both are legitimate choices with different trade-offs. This guide explains how each works, which kinds of applications suit each approach and how to decide for your next project.

## Key Takeaways

- **Single-page applications render the interface in the browser with JavaScript**, communicating with the server through JSON APIs.
- **HTMX extends HTML so that any element can make requests and swap in HTML returned by the server**, enabling interactive interfaces without a large client-side framework.
- **Hypermedia-driven applications keep most logic and state on the server**, which simplifies many line-of-business applications.
- **SPAs excel at highly interactive, stateful interfaces**, offline use and when the same API serves mobile apps and partners.
- **Team skills and size matter**: a small backend-heavy team often delivers faster with server rendering and HTMX.
- **Hybrid approaches are common**, combining server-rendered pages with interactive islands where needed.
- **Decide per application**, based on interactivity, clients, team and longevity, not on trends.

## How Single-Page Applications Work

In a single-page application, the browser loads a JavaScript application once. From then on, navigation and interaction happen in the browser: the application fetches data as JSON from APIs, manages state in memory and updates the page by rendering components. Frameworks such as React, Angular, Vue and Svelte provide component models, state management and routing. Server-side rendering and static generation, offered by meta-frameworks, improve initial load and search engine visibility.

SPAs became popular because they deliver fluid, app-like experiences. They also separate front end and back end cleanly: one API can serve a web app, mobile apps and partner integrations. The cost is complexity. There are now two applications to build, test and deploy, with state in both places, a build pipeline with many dependencies and the need for developers skilled in modern front-end engineering.

## How HTMX Works

HTMX is a small JavaScript library that extends HTML with attributes. Its documentation describes the idea: it gives access to AJAX, CSS transitions, WebSockets and server-sent events directly in HTML, using attributes. Instead of writing JavaScript to fetch JSON and render it, you annotate elements with attributes such as hx-get, hx-post, hx-target and hx-swap. When the user clicks a button or submits a form, HTMX sends a request to the server, which returns a fragment of HTML. HTMX swaps that fragment into the page.

For example, a "Load more" button might request the next page of jobs and append the returned rows to a table. A search field might trigger a request after the user pauses typing, replacing the results list. An inline edit might swap a table row for a form and back. All of this happens without writing custom JavaScript and without a client-side state model.

The htmx essays describe this as a return to hypermedia as the engine of application state, a core idea of the web's original architecture. The server decides what the user can do next by sending HTML containing the available links and forms.

## Comparing the Approaches

| Criterion | Hypermedia with HTMX | SPA with React or similar |
| --- | --- | --- |
| Where UI is rendered | Server, as HTML fragments | Browser, from JSON data |
| Application state | Mostly on the server | In browser memory and on the server |
| Codebases | Usually one | Usually two: front end and API |
| JavaScript bundle | Small library plus little custom code | Framework, libraries and application code |
| Interactivity | Good for forms, lists, filters, inline editing | Excellent for complex, highly interactive UIs |
| Offline support | Limited | Possible with service workers and local state |
| Reuse for mobile apps and partners | Needs a separate API | API is reusable |
| Skills required | Backend and HTML/CSS skills | Specialised front-end skills plus backend |
| Tooling complexity | Low | Higher: bundlers, transpilers, state libraries |
| Typical fit | Line-of-business apps, admin tools, portals, content sites | Design tools, rich editors, dashboards with heavy interactivity, offline apps |

## When Hypermedia Shines

The htmx essay on when to use hypermedia argues that the approach fits applications where most interactions are text and data driven, where updates are mostly to discrete parts of the page and where server round trips are acceptable. That describes a large share of business software: CRMs, order entry, planning tools, administration panels, customer portals, approval workflows and reporting screens.

Benefits in these situations include:

- **Less code**: no duplicate validation, models and state between client and server.
- **Faster feature delivery**: a new field touches the database, the server logic and a template, nothing more.
- **Simpler security**: authorisation logic lives in one place on the server.
- **Fewer dependencies**: fewer packages to update and fewer breaking changes in build tooling.
- **Good performance for typical pages**: server-rendered HTML arrives ready to display, with small payloads.

The htmx site describes a real-world port of a production application from React to htmx, in which the team reports reduced code size and simpler development. Such reports are encouraging but should be read as individual experiences, not universal results.

## When SPAs Shine

SPAs remain the better choice when the interface itself is complex and stateful. Examples include:

- **Rich editors and design tools**, where users manipulate objects directly, drag and drop, undo and redo.
- **Highly interactive dashboards** with many linked filters, charts and real-time updates computed client-side.
- **Offline-first applications**, where users must keep working without a connection.
- **Products where one API serves web, mobile and partners**, making the API a first-class product anyway.
- **Large front-end teams** that benefit from component libraries, design systems and independent deployment.

In these cases, trying to build the interface with server round trips for every interaction leads to sluggish experiences and complicated workarounds.

## Team and Skills

The choice is as much about people as about technology. A team of three backend-oriented developers working in Python, .NET, PHP or Java will often deliver faster and with fewer defects using server rendering with HTMX than with a separate SPA. They can use the templating and validation they already know, and they do not need to master a front-end framework, state libraries and build tools.

Conversely, an organisation with experienced front-end engineers, a design system built in React and plans for mobile apps may find that an SPA, with its ecosystem and reusable components, is the more productive path. Hiring is also a factor: React skills are widely available, while HTMX requires little specialised knowledge beyond solid HTML and backend skills.

## Performance

Performance depends more on implementation than on approach. Server-rendered pages with HTMX send ready-to-display HTML, so initial load is usually fast and the JavaScript payload is small. Each interaction requires a server round trip, typically measured in tens to hundreds of milliseconds, which is fine for most forms and lists but noticeable for very fine-grained interactions.

SPAs can feel instant after loading, because many interactions happen locally. However, large JavaScript bundles slow down the first visit, especially on mobile devices, and poor data fetching patterns can lead to waterfalls of requests. Google's Web Vitals, such as Largest Contentful Paint and Interaction to Next Paint, provide user-centred metrics to measure either approach objectively.

## SEO, Accessibility and Progressive Enhancement

For public-facing pages, server-rendered HTML is naturally visible to search engines and AI crawlers, since content is present in the initial response. SPAs can achieve the same with server-side rendering or static generation, at the cost of more infrastructure.

Accessibility depends on semantic HTML, keyboard support, focus management and appropriate ARIA attributes, as described by the Web Content Accessibility Guidelines. Hypermedia approaches start from standard links and forms, which are accessible by default, but dynamic swaps still require attention to focus and announcements for screen readers. SPAs must reimplement much browser behaviour, such as navigation and focus, and frameworks vary in how well they help. In both approaches, accessibility needs deliberate design and testing, which matters increasingly in the EU with the European Accessibility Act.

HTMX also supports progressive enhancement: pages can be built so that forms and links work without JavaScript, with HTMX adding smoother behaviour when available. This improves resilience and accessibility.

## State Management and Complexity

In SPAs, managing state across components, caches and the server is a major source of complexity and bugs. Libraries help, but the fundamental challenge remains: two copies of state that must stay consistent. Hypermedia applications avoid most of this by treating the server as the single source of truth. The browser shows whatever the server last rendered.

This simplicity has limits. Interactions that require client-side state, such as a multi-step wizard with complex conditional logic or a drag-and-drop planner, can be awkward to express purely through server round trips. Small client-side libraries such as Alpine.js are often combined with HTMX for local behaviour such as toggles, dropdowns and simple client-side validation, without adopting a full framework.

## Security

In hypermedia applications, authorisation, validation and business rules live on the server, alongside the templates that decide which actions to show. This reduces the risk of exposing data or actions through an API that the front end did not intend to use. Standard protections still apply: cross-site request forgery tokens on state-changing requests, output encoding to prevent cross-site scripting when rendering fragments, and careful handling of user-provided content.

SPAs expose a JSON API that can be called directly by anyone with a valid session or token, so every endpoint must enforce authorisation independently of what the user interface shows. Broken access control, which tops the OWASP list of web application risks, often appears in APIs built for SPAs where developers relied on the front end to hide data.

## Testing

Hypermedia applications can be tested largely on the server: request a page or fragment and assert on the HTML. End-to-end browser tests cover key flows. SPAs typically need component tests, API tests and end-to-end tests, with more mocking and more infrastructure. Neither approach removes the need for end-to-end tests of critical user journeys, but the hypermedia approach usually requires fewer layers.

## Backend Framework Support

HTMX works with any server technology that can return HTML, which is one of its strengths. Django, Rails, Laravel, Spring, ASP.NET Core, Go and Node.js frameworks all have template engines and form handling that pair naturally with it. Many ecosystems offer helpers for detecting HTMX requests, returning partial templates and setting response headers that trigger client-side events or redirects. A practical pattern is to design templates as reusable partials, such as a table row, a form or a list, that can be rendered both as part of a full page and on their own as a fragment. This keeps the code organised and avoids duplicating markup between full-page and partial responses.

## Hybrid Approaches

Many successful applications combine approaches. Server-rendered pages with HTMX handle most screens, while a single complex component, such as a planning board or chart editor, is built as an interactive island with a framework like React, mounted on one page. Frameworks such as Hotwire, used in the Ruby on Rails ecosystem with Turbo, follow similar hypermedia principles, and modern meta-frameworks for React increasingly render on the server. The boundaries between approaches are blurring, which makes per-screen decisions practical.

## Migrating Between Approaches

Moving an existing SPA to hypermedia, or the other way around, is a significant decision. A gradual migration is usually safer: new screens are built with the new approach, and existing screens are migrated when they need substantial changes anyway. For a move to HTMX, the existing API can remain for mobile apps or integrations while the web interface switches to server-rendered fragments. For a move to an SPA, a well-designed API is the first step. In both cases, measure development speed, defects and user satisfaction before and after, rather than relying on impressions.

## Longevity and Maintenance

Business applications often live for ten years or more. Dependency churn in front-end ecosystems means that SPAs require regular upgrades of frameworks, build tools and libraries, and neglected projects can become hard to update. Hypermedia applications with few client-side dependencies tend to age more gracefully, because HTML, HTTP and server-side frameworks change slowly. This is not an argument against SPAs, but maintenance costs over the application's lifetime should be part of the decision, especially for internal tools maintained by small teams.

## A Decision Framework

| Question | Points towards hypermedia | Points towards SPA |
| --- | --- | --- |
| What do users mostly do? | Forms, lists, search, approvals | Direct manipulation, rich editing, complex visualisation |
| Do users need offline access? | No | Yes |
| Will mobile apps or partners use the same API? | Not soon | Yes |
| What skills does the team have? | Strong backend, limited front end | Strong front end |
| How large is the team? | Small | Larger, with front-end specialists |
| How long will the app live and who maintains it? | Long, small team | Long, dedicated front-end team |

## A Worked Example: A Planning Portal Rebuilt

Return to the installation company. The team rebuilds the portal as a server-rendered application in its existing backend framework, with HTMX for search, filtering, inline editing of hours and loading job details into side panels. Validation and authorisation live in one place. The one truly interactive feature, a drag-and-drop weekly planning board, is built as a small React component mounted on the planning page, fed by a dedicated endpoint. Page loads are fast on the technicians' tablets, Web Vitals are monitored, and accessibility is tested with keyboard and screen reader checks. Adding a field now takes an hour instead of a day, and dependency updates no longer break the build every month. The product owner, who feared a step back, finds the new portal faster and more reliable than the old one.

## Common Mistakes

- Choosing an SPA by default for simple form-based business applications.
- Choosing HTMX for highly interactive tools that need rich client-side state.
- Ignoring team skills and long-term maintenance capacity.
- Relying on the front end to hide data instead of enforcing authorisation on every endpoint.
- Forgetting focus management and screen reader announcements after dynamic updates.
- Shipping large JavaScript bundles without measuring their effect on Web Vitals.
- Rewriting an entire application at once instead of migrating screen by screen.
- Mixing approaches without clear guidelines about which to use where.

## How Manifera Builds Web Applications

Manifera builds web applications with the architecture that fits each product: server-rendered applications with HTMX for line-of-business tools and portals, single-page applications for highly interactive products, and hybrids where both make sense. We consider your team's skills, your users' needs and the application's expected lifetime, and we build in accessibility, security and performance from the start. Our engineers in Ho Chi Minh City design, build and maintain these applications, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [web application development services](https://www.manifera.com/services/web-app-develop/).

## Frequently Asked Questions (FAQ)

### (Scenario: Product owner) Will an HTMX application feel old-fashioned?

No. With partial page updates, transitions and good design, hypermedia applications feel modern and responsive for most business tasks.

### (Scenario: CTO) Can we still build a mobile app later if we use HTMX?

Yes, but the mobile app will need an API. You can add one when needed, or build the mobile experience as a responsive web app.

### (Scenario: Lead developer) Can HTMX and React be used together?

Yes. A common pattern is server-rendered pages with HTMX and isolated React components for highly interactive parts.

### (Scenario: Security officer) Is one approach more secure?

Neither is secure by default. Hypermedia keeps logic on the server, which simplifies authorisation, while SPAs must protect every API endpoint independently.

### (Scenario: Marketing manager) Which approach is better for our public website's visibility?

Server-rendered HTML is directly visible to search engines and AI crawlers. CEO Herre Roelevink notes that fast, well-structured server-rendered pages make it easier for search engines and AI assistants to understand and cite your content.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Product owner) Will an HTMX application feel old-fashioned?", "acceptedAnswer": {"@type": "Answer", "text": "No; partial updates and good design make them feel modern and responsive."}},
    {"@type": "Question", "name": "(Scenario: CTO) Can we still build a mobile app later if we use HTMX?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, by adding an API or using a responsive web app."}},
    {"@type": "Question", "name": "(Scenario: Lead developer) Can HTMX and React be used together?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; use HTMX for most pages and React islands for complex components."}},
    {"@type": "Question", "name": "(Scenario: Security officer) Is one approach more secure?", "acceptedAnswer": {"@type": "Answer", "text": "Neither by default; hypermedia centralises logic, SPAs must secure every endpoint."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager) Which approach is better for our public website's visibility?", "acceptedAnswer": {"@type": "Answer", "text": "Server-rendered HTML is directly visible to search engines and AI crawlers."}}
  ]
}
</script>
