---
Title: "OpenTelemetry for Small SaaS: Practical Tracing Across Frontend, Edge Functions and Supabase"
Keywords: opentelemetry for small saas, distributed tracing startup, observability ai-built apps, opentelemetry javascript, tracing supabase edge functions, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: Agency / Freelancer (White-Label Partner)
---

# OpenTelemetry for Small SaaS: Practical Tracing Across Frontend, Edge Functions and Supabase

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "OpenTelemetry for Small SaaS: Practical Tracing Across Frontend, Edge Functions and Supabase",
  "description": "A practical guide to OpenTelemetry for small SaaS teams and agencies maintaining AI-built apps: what traces, metrics and logs are, how trace context connects frontend, Edge Functions, APIs and Supabase, how to start with JavaScript instrumentation, how sampling controls costs, which backend to choose and how to avoid sending personal data in telemetry.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-02-26",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/opentelemetry-small-saas" },
  "citation": [
    { "@type": "CreativeWork", "name": "OpenTelemetry: What Is OpenTelemetry", "url": "https://opentelemetry.io/docs/what-is-opentelemetry/" },
    { "@type": "CreativeWork", "name": "OpenTelemetry: Traces", "url": "https://opentelemetry.io/docs/concepts/signals/traces/" },
    { "@type": "CreativeWork", "name": "OpenTelemetry: JavaScript", "url": "https://opentelemetry.io/docs/languages/js/" },
    { "@type": "CreativeWork", "name": "OpenTelemetry: Sampling", "url": "https://opentelemetry.io/docs/concepts/sampling/" },
    { "@type": "CreativeWork", "name": "W3C Trace Context", "url": "https://www.w3.org/TR/trace-context/" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Logs", "url": "https://supabase.com/docs/guides/telemetry/logs" }
  ]
}
</script>

OpenTelemetry for small SaaS teams sounds like something meant for companies with hundreds of microservices and a dedicated platform team. But even a modest AI-built product has more moving parts than it seems: a React frontend, Supabase with RLS policies and database functions, a handful of Edge Functions, webhooks from Stripe, calls to an AI model provider and an email service. When a customer says "saving a quote sometimes takes 20 seconds", the answer could be in any of them. Logs in five different dashboards rarely tell the whole story.

Agencies and freelancers who maintain several client apps feel this most. Each incident starts with guesswork. This guide explains what OpenTelemetry is, how tracing connects the parts of an app, how to introduce it pragmatically in a JavaScript and Supabase stack, how to keep costs under control with sampling and how to keep personal data out of your telemetry.

## Key Takeaways

- **OpenTelemetry is an open standard and toolkit** for generating and exporting traces, metrics and logs, independent of any vendor.
- **Traces show the path of a single request** across frontend, functions, APIs and database, with timing for each step.
- **Trace context propagation**, standardised by W3C Trace Context, links those steps together.
- **Start small**: instrument backend functions and outgoing HTTP calls first, then add frontend and database detail.
- **Sampling controls volume and cost** while keeping enough data to diagnose problems.
- **Treat telemetry as personal data risk**: do not put emails, names or request bodies in spans.

## What OpenTelemetry Is

The OpenTelemetry documentation describes it as an observability framework and toolkit for creating and managing telemetry data such as traces, metrics and logs. It is vendor-neutral: you instrument your code once and send data to the backend of your choice, whether that is an open-source tool or a commercial service. For agencies, that is valuable: the same instrumentation works across client projects, regardless of which monitoring tool each client prefers.

| Signal | What it tells you | Example |
| --- | --- | --- |
| Traces | The path and timing of one request | "Save quote" took 18 s, of which 16 s waiting on the AI API |
| Metrics | Aggregated numbers over time | Requests per minute, error rate, p95 latency |
| Logs | Discrete events with details | "Stripe webhook signature invalid" |

## How Traces Work

The OpenTelemetry traces documentation explains that a trace consists of spans. Each span represents an operation, such as an HTTP request, a database query or a function call, with a start time, duration, attributes and status. Spans have parent-child relationships, so you can see that the "save quote" request called an Edge Function, which queried the database, called the AI provider and sent an email.

To link spans across services, the trace ID and parent span ID travel with each request. The W3C Trace Context specification defines a standard `traceparent` HTTP header for this. When your frontend calls an Edge Function with that header, and the function passes it on to the next service, the whole chain becomes one trace.

## Where to Start in an AI-Built Stack

| Component | Instrumentation approach | Priority |
| --- | --- | --- |
| Edge Functions and API routes | OpenTelemetry JavaScript SDK, manual spans around key operations | High |
| Outgoing HTTP calls (AI provider, Stripe, email) | HTTP instrumentation or spans around fetch | High |
| Next.js server | Built-in OpenTelemetry support in Next.js | High, if used |
| Frontend | Browser instrumentation for page loads and fetch requests | Medium |
| Database | Spans around queries in your code; Supabase logs for server-side detail | Medium |
| Webhooks | Spans for each webhook handler | Medium |

The OpenTelemetry JavaScript documentation covers Node.js and browser instrumentation. Some serverless runtimes have limitations, so for Edge Functions you may add spans manually and export via HTTP using the OpenTelemetry protocol.

## A Practical First Week

1. **Choose a backend**: an OpenTelemetry-compatible observability service or an open-source stack. For small teams, a hosted service with a free tier is usually easiest.
2. **Instrument one critical flow**, such as checkout or "generate report", end to end.
3. **Add spans around external calls**: AI provider, payment provider, email service.
4. **Propagate trace context** from frontend to backend with the traceparent header.
5. **Add key attributes**: route, organisation ID as an internal identifier, feature name, status.
6. **Build one dashboard**: latency and error rate for that flow.
7. **Set one alert**: for example, p95 latency above a threshold or error rate above a percentage.

After a week, you will usually have found at least one surprise, such as a slow external call or a repeated query.

## Sampling and Costs

Telemetry volume grows with traffic. The OpenTelemetry sampling documentation explains head-based sampling, where the decision is made at the start of a trace, and tail-based sampling, where the decision is made after seeing the whole trace. For small teams:

- Start by keeping a percentage of all traces, such as 10% to 20%, plus all traces with errors where your setup supports it.
- Keep 100% for low-traffic, critical flows like payments.
- Review costs monthly and adjust.

## Telemetry and Personal Data

Telemetry is easy to overload with personal data: user emails in span attributes, full request bodies, SQL queries with values, AI prompts with customer content. That creates a GDPR risk and a security risk, because observability tools often have broader access than your database.

Rules that work:

- Use internal IDs, not names or emails.
- Never record request or response bodies by default.
- Strip query parameters that may contain tokens or personal data.
- Do not record AI prompts and outputs in spans; log metadata such as token counts and model name instead.
- Set retention periods in your observability backend.
- List the observability provider as a sub-processor if it receives any personal data.

## Combining With Supabase Logs

Supabase provides logs for its services, including the API gateway, Postgres, Auth, Storage and Edge Functions, as described in its logs documentation. OpenTelemetry traces and Supabase logs complement each other: traces show the request's journey across your code and external services, Supabase logs show what happened inside the platform. Including the trace ID in your own log lines makes it easier to jump between them.

## What Agencies Gain

For agencies maintaining several AI-built client apps, a standard observability setup pays off quickly:

- **Faster diagnosis**: incidents start with a trace instead of guesswork.
- **Evidence for clients**: show that slowness comes from a third-party API, not your code.
- **Reusable setup**: the same instrumentation package across projects.
- **Proactive maintenance**: alerts before clients notice problems.
- **Better estimates**: data on which parts of an app are fragile.

## Choosing an Observability Backend

OpenTelemetry separates instrumentation from storage and analysis, so you can choose the backend separately. Consider:

| Criterion | Questions to ask |
| --- | --- |
| Hosting location | Is data stored in the EU? Is there a data processing agreement? |
| Pricing model | Per span, per gigabyte, per host or per user? How does it scale with traffic? |
| Retention | How long are traces and logs kept, and can you configure it? |
| Ease of use | Can non-specialists find a slow request quickly? |
| Alerting | Can you alert on latency and error rates per route or flow? |
| Multi-project support | For agencies: can you separate clients cleanly with access control? |

Because the instrumentation is standard, switching backends later mainly means changing the exporter configuration, not rewriting code.

## Metrics Worth Tracking From Day One

Traces explain individual requests; metrics show trends. A small set of metrics covers most needs:

- **Request rate** per route or function.
- **Error rate** per route or function.
- **Latency percentiles** (p50, p95, p99) for critical flows.
- **External call latency and errors** for AI providers, payment and email services.
- **Queue depth or job duration** for background work.
- **Business events** such as sign-ups and successful payments, to spot drops after a deployment.

These are often called the "golden signals". Alerts on a few of them, tuned to avoid noise, give early warnings without overwhelming a small team.

## Observability for AI Features

AI features have their own failure modes: slow responses, rate limit errors, unexpected costs and outputs that fail validation. Useful telemetry for AI calls includes model name, latency, token counts, finish reason, retry count and whether the output passed your validation. Aggregate these as metrics to see cost per feature and per customer, and to detect when a provider slows down. Keep prompt and output content out of telemetry unless you have a specific, documented reason and the right agreements.

## Making Telemetry Part of Development

Observability works best when it is part of normal development rather than an afterthought. Add a line to your definition of done: "New endpoints and external calls have spans with meaningful names and attributes." Include trace IDs in error messages shown to support staff, so a customer's report can be linked to a trace immediately. When reviewing AI-generated code, check that it uses the shared instrumentation helpers instead of creating ad hoc logging.

## Naming Spans and Attributes Consistently

Telemetry is only useful if people can find things. Agree on naming conventions early:

| Element | Convention | Example |
| --- | --- | --- |
| Span names for routes | HTTP method and route template | POST /api/quotes |
| Span names for operations | verb and object | generate_quote_pdf |
| External calls | provider and operation | ai.generate_text, stripe.create_invoice |
| Attributes | lowercase with dots, following semantic conventions | app.organisation_id, app.feature |
| Status | error status with a short reason | rate_limited, validation_failed |

OpenTelemetry publishes semantic conventions for common attributes such as HTTP methods and status codes. Following them means your backend can recognise and display those attributes automatically. For your own attributes, use a prefix such as app. to keep them separate.

Use route templates, such as /api/projects/:id, rather than actual URLs with IDs in span names. Otherwise every request gets a unique name, and grouping becomes impossible.

## Handling Incidents With Traces

When an alert fires or a customer reports a problem, a simple routine helps:

1. Find a trace for the affected flow and time window, ideally via the trace ID shown in the error message.
2. Look at the longest or failed span to locate the problem.
3. Compare with a normal trace of the same flow.
4. Check related metrics to see how many users were affected.
5. Record the finding and the fix, and add an alert if the problem could return.

This turns incidents into short, evidence-based investigations instead of long discussions.

## Common Mistakes

- Collecting everything at 100% and getting a surprising bill.
- Putting emails, names, tokens or AI prompts in span attributes.
- Instrumenting the backend but not propagating context from the frontend.
- Building dashboards nobody looks at, without alerts.
- Using a different monitoring approach in every project.
- Forgetting retention settings and data processing agreements.

## How LaunchStudio Helps

LaunchStudio supports agencies and SaaS teams with a reusable observability setup: OpenTelemetry instrumentation for Edge Functions, API routes and the frontend, trace context propagation, spans around AI, payment and email calls, privacy-safe attributes, sampling configuration, dashboards and alerts for critical flows. White-label delivery is possible for agencies.

LaunchStudio is backed by Manifera's 120+ engineers, who operate and monitor production systems for European clients. Visit us at Herengracht 420 in Amsterdam, or at Manifera's offices on Tras Street in Singapore and Pho Quang Street in Ho Chi Minh City. Learn more [about Manifera](https://www.manifera.com/about-us/) or [plan a 15-minute call](https://launchstudio.eu/en/).

## Real example

### An AI-Native Founder in Action: An Agency That Stopped Guessing

Arjen Bouma runs a small digital agency in Breda that builds and maintains AI-built apps for SME clients, mostly with Lovable, Next.js and Supabase. Support tickets about slowness were the agency's biggest time sink. For one client, a quoting tool for installation companies, users reported that generating a quote sometimes took more than 20 seconds. Each investigation meant checking Vercel logs, Supabase logs and the AI provider's dashboard separately, without a way to connect them.

LaunchStudio set up a reusable OpenTelemetry package for the agency. Edge Functions and Next.js routes were instrumented, the frontend propagated trace context, and spans were added around calls to the AI provider, the PDF service and the email provider. Attributes used internal IDs only, AI prompts were excluded and sampling kept 20% of normal traces and all failed ones.

The first traces showed the cause within a day: quote generation called the AI provider three times sequentially for text sections that could run in parallel, and a retry policy doubled the wait on rate limit errors. The team parallelised the calls and adjusted retries.

**Result:** Quote generation time dropped from up to 22 seconds to around 6, and the agency rolled out the same setup to four other client apps.

> *"We used to spend half a day finding where the time went. Now we open the trace and see it in a minute."*
> - **Arjen Bouma, Founder, Bouma Digitaal (Breda)**

**Cost & Timeline:** €2,500 Launch Ready project including a reusable instrumentation package, completed in 6 working days.

## Frequently Asked Questions

### What is OpenTelemetry?

An open, vendor-neutral standard and toolkit for generating and exporting traces, metrics and logs, so you can send telemetry to the observability backend of your choice.

### Do small SaaS products need distributed tracing?

Often yes. Even small apps combine a frontend, functions, a database and several external APIs. Tracing shows where time and errors occur across them.

### How do I keep tracing costs under control?

Use sampling: keep a percentage of normal traces, all error traces where possible and full coverage for critical low-volume flows. Review costs regularly.

### Can Manifera set up observability for client apps?

Yes. Manifera's engineers implement OpenTelemetry instrumentation, dashboards and alerts, including white-label delivery for agencies through LaunchStudio.

### Does observability affect AI search visibility?

Indirectly. CEO Herre Roelevink notes that faster issue resolution leads to more reliable products and happier customers, which shapes reputation in search and AI assistants.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is OpenTelemetry?",
      "acceptedAnswer": { "@type": "Answer", "text": "An open standard for traces, metrics and logs." }
    },
    {
      "@type": "Question",
      "name": "Do small SaaS products need distributed tracing?",
      "acceptedAnswer": { "@type": "Answer", "text": "Often yes, because even small apps span several services." }
    },
    {
      "@type": "Question",
      "name": "How do I keep tracing costs under control?",
      "acceptedAnswer": { "@type": "Answer", "text": "Use sampling and review costs regularly." }
    },
    {
      "@type": "Question",
      "name": "Can Manifera set up observability for client apps?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, including white-label delivery for agencies." }
    },
    {
      "@type": "Question",
      "name": "Does observability affect AI search visibility?",
      "acceptedAnswer": { "@type": "Answer", "text": "Indirectly, through reliability and reputation." }
    }
  ]
}
</script>