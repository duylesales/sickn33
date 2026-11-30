---
title: "OpenTelemetry Observability: Instrumenting Custom Software Before the First Incident"
keywords: "opentelemetry observability, opentelemetry instrumentation, distributed tracing, opentelemetry collector, observability for custom software"
buyer_stage: "Consideration"
target_persona: "CTO / Lead Developer"
---

# OpenTelemetry Observability: Instrumenting Custom Software Before the First Incident

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "OpenTelemetry Observability: Instrumenting Custom Software Before the First Incident",
  "description": "A hands-on guide to OpenTelemetry observability for custom business software: what OpenTelemetry is, traces, metrics and logs, automatic and manual instrumentation, semantic conventions, context propagation across services and queues, the OpenTelemetry Collector, sampling, choosing a backend, service level objectives and alerting, protecting personal data in telemetry, costs, instrumenting legacy systems, contractual requirements for software partners and a rollout plan.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-01-24",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/opentelemetry-observability"},
  "citation": [
    {"@type": "CreativeWork", "name": "OpenTelemetry documentation", "url": "https://opentelemetry.io/docs/"},
    {"@type": "CreativeWork", "name": "OpenTelemetry Collector", "url": "https://opentelemetry.io/docs/collector/"},
    {"@type": "CreativeWork", "name": "OpenTelemetry Semantic Conventions", "url": "https://opentelemetry.io/docs/specs/semconv/"},
    {"@type": "CreativeWork", "name": "Google SRE Book: Service Level Objectives", "url": "https://sre.google/sre-book/service-level-objectives/"}
  ]
}
</script>

The first serious production incident in a new system follows a familiar script. Customers report that orders are slow or failing. The team looks at server dashboards: CPU is fine, memory is fine. Logs are scattered across services, without a common identifier to connect them. Someone suspects the database, someone else the payment provider. Hours pass before the cause is found, often by luck.

Observability is the ability to understand what is happening inside a system from the data it produces. OpenTelemetry has become the open standard for producing that data. Instrumenting custom software with OpenTelemetry before the first incident turns that script into a much shorter one: a trace shows exactly which service and call slowed down, and why. This guide explains how to approach OpenTelemetry observability in business applications built by your team or by a partner.

## Key Takeaways

- **OpenTelemetry is a vendor-neutral standard** for traces, metrics and logs, governed by the Cloud Native Computing Foundation.
- **Instrument from the start**: automatic instrumentation gives quick coverage; manual instrumentation adds business context.
- **Propagate context** across HTTP calls, queues and background jobs so traces connect end to end.
- **Use the OpenTelemetry Collector** to process, filter and route telemetry to one or more backends.
- **Define service level objectives** and alert on symptoms users feel, not only on resource usage.
- **Keep personal data out of telemetry** by design.
- **Make observability a requirement** in contracts with software partners.

## What OpenTelemetry Is

OpenTelemetry, often abbreviated to OTel, is an open-source project under the Cloud Native Computing Foundation that provides APIs, SDKs, tools and a protocol for generating and exporting telemetry data. It emerged in 2019 from the merger of two earlier projects, OpenTracing and OpenCensus. Its key components:

- **APIs and SDKs** for languages such as Java, .NET, Python, JavaScript and Node.js, Go, PHP and Ruby.
- **Automatic instrumentation** for common frameworks and libraries.
- **The OpenTelemetry Protocol, OTLP**, for transmitting telemetry.
- **The Collector**, a service that receives, processes and exports telemetry.
- **Semantic conventions**, standard names for attributes such as HTTP methods, database systems and messaging operations.

Because OpenTelemetry is vendor-neutral, you can send the same data to open-source backends or commercial observability platforms, and switch between them without re-instrumenting your code.

## Traces, Metrics and Logs

OpenTelemetry covers three main signals:

| Signal | What it shows | Example |
| --- | --- | --- |
| Traces | The path of a request through services, with timing for each step | An order request passing through API, pricing service, database and payment provider |
| Metrics | Numerical measurements over time | Request rate, error rate, latency percentiles, queue length |
| Logs | Discrete events with details | A validation error with the order identifier |

A trace consists of spans, each representing an operation such as an HTTP request or database query, with start time, duration, status and attributes. When logs and metrics carry the same trace context, you can jump from an alert on a metric to example traces and the logs within them. This correlation is where much of OpenTelemetry's value lies.

## Automatic Instrumentation

For many languages, OpenTelemetry provides automatic or zero-code instrumentation: agents or packages that hook into frameworks and libraries to create spans and metrics without code changes. For example, the Java agent instruments common web frameworks, HTTP clients and database drivers; .NET, Python and Node.js offer similar capabilities. Automatic instrumentation gives broad coverage quickly:

- Incoming HTTP requests with routes and status codes.
- Outgoing HTTP calls to other services and external APIs.
- Database queries with timing.
- Messaging operations for supported brokers.

Start here, verify the data and then add manual instrumentation where it adds value.

## Manual Instrumentation for Business Context

Automatic instrumentation shows technical operations, but not business meaning. Add manual spans and attributes for:

- **Key business operations**, such as "calculate price", "reserve stock" or "generate invoice".
- **Business identifiers** that help investigations, such as order type or tenant identifier, avoiding personal data.
- **Outcomes**, such as whether a payment was approved, declined or timed out.
- **Custom metrics** for business health, such as orders per minute or failed invoice exports.

Follow the semantic conventions for standard attributes, and define your own naming conventions for business attributes so they are consistent across services.

## Context Propagation

Traces only connect across services if trace context is propagated. OpenTelemetry uses the W3C Trace Context standard for HTTP headers by default. Check propagation in all communication paths:

- **HTTP and gRPC calls** between services, typically handled by instrumentation.
- **Message queues and event streams**, where context must be added to message headers and extracted by consumers.
- **Background jobs and scheduled tasks**, which may start new traces linked to the originating request.
- **Calls to external partners**, where you may propagate context or at least log correlation identifiers.

Broken propagation is the most common reason traces stop halfway, so test it explicitly.

## The OpenTelemetry Collector

The Collector receives telemetry from applications, processes it and exports it to backends. Typical deployment patterns:

- **Agent mode**: a Collector runs next to applications, for example as a sidecar or on each node.
- **Gateway mode**: a central Collector cluster receives data from agents or applications.

Processing capabilities include batching, filtering, adding attributes such as environment or region, removing sensitive data, tail-based sampling and routing to multiple destinations. The Collector decouples applications from backends: switching or adding a backend becomes a configuration change.

## Sampling

High-traffic systems can generate large volumes of traces. Sampling reduces volume and cost:

- **Head-based sampling** decides at the start of a trace, for example keeping a percentage of traces. It is simple but may miss rare errors.
- **Tail-based sampling** decides after a trace completes, for example keeping all traces with errors or high latency and a sample of normal ones. It requires the Collector to buffer traces.

For many mid-sized business applications, traffic is low enough to keep most traces. Introduce sampling when volume or cost requires it, and keep error traces.

## Choosing a Backend

Telemetry needs storage and analysis. Options include:

- **Open-source stacks**, such as Jaeger for traces, Prometheus for metrics and log systems such as OpenSearch or Loki, often visualised with Grafana.
- **Managed services from cloud providers**, integrated with their platforms.
- **Commercial observability platforms** with advanced analysis, alerting and correlation.

Criteria include data residency, with EU hosting for EU data; cost model, which is often based on data volume; correlation features across signals; alerting; and the team's familiarity. Because OpenTelemetry is the common format, the choice is reversible.

## Service Level Objectives and Alerting

Telemetry is only useful if it drives action. The Google SRE book describes service level indicators, measurements of what users experience, and service level objectives, targets for those measurements. For business applications:

- **Availability**: share of successful requests for key endpoints.
- **Latency**: share of requests faster than a threshold, such as checkout under two seconds.
- **Freshness**: maximum delay of data synchronisation, such as orders exported to ERP within fifteen minutes.
- **Correctness**: share of processed documents or messages without errors.

Alert on SLO burn rates, meaning how quickly the error budget is consumed, rather than on every spike. Pair alerts with runbooks that describe first steps. This reduces alert fatigue and focuses attention on problems users notice.

## Protecting Personal Data in Telemetry

Telemetry can unintentionally contain personal data: email addresses in URLs, names in log messages, full request bodies or database query parameters. Under GDPR, telemetry with personal data must be handled like other personal data. Prevent problems by:

- **Not recording request and response bodies** by default.
- **Avoiding personal data in span names, attributes and log messages.**
- **Using pseudonymous identifiers** where correlation with a user is necessary.
- **Configuring database instrumentation** to sanitise query parameters.
- **Filtering in the Collector** as a safety net.
- **Defining retention** in backends and restricting access.

Review telemetry samples periodically to detect leaks.

## Costs

Observability costs depend on data volume, retention and the backend's pricing model. Control costs by:

- Removing noisy, low-value telemetry, such as health check spans.
- Sampling traces where appropriate.
- Limiting high-cardinality attributes in metrics, such as user IDs as labels.
- Setting retention per signal and environment.
- Monitoring telemetry volume itself.

The cost of good observability is usually small compared with the cost of long incidents and lost revenue.

## Frontend and Mobile Observability

Many problems users experience never reach backend telemetry: slow page loads, JavaScript errors, failing requests in poor mobile networks or app crashes. Real user monitoring collects performance and error data from browsers and apps, and OpenTelemetry offers browser instrumentation that can propagate trace context from the frontend to the backend, so a slow click can be followed from the user's browser through every service involved. Mobile SDKs and crash reporting tools serve the same purpose for apps. Combine them with Core Web Vitals monitoring for public pages, since these metrics also influence search visibility. Be especially careful with personal data in frontend telemetry, which can easily capture form contents or URLs with identifiers.

## Using Telemetry During Incidents

Observability pays off when an incident starts. A practical incident flow with OpenTelemetry data looks like this: an SLO alert fires for checkout latency; the on-call engineer opens the dashboard for the affected service and sees that latency increased for one route; they open example slow traces and see that most time is spent in calls to the pricing service; within those traces, a database span shows a query that suddenly takes seconds; correlated logs reveal a new deployment of the pricing service a few minutes before the alert. Rolling back resolves the issue, and the trace data supports the post-incident review. Without traces, the same investigation might take hours across several teams. Practise this flow in game days, where teams investigate simulated incidents, so people know where to look when it matters.

## Post-Incident Reviews

After each significant incident, review what happened, how it was detected, how long diagnosis took and what would have made it faster. Often the answer includes missing spans, unclear attributes or alerts that fired too late. Feed these findings back into instrumentation and alerting, so observability improves with every incident rather than staying static.

## Instrumenting Legacy Systems

Older applications can benefit too. Automatic instrumentation works for many older frameworks on supported runtimes. Where it does not, start at the edges: instrument a reverse proxy or API gateway, add correlation identifiers to logs and instrument new services that call the legacy system. Over time, as legacy components are modernised, add deeper instrumentation.

## Observability as a Contract Requirement

If a partner builds your software, specify observability in the contract and definition of done:

- OpenTelemetry instrumentation for all services, with context propagation.
- Structured logs correlated with traces.
- Key business metrics and SLOs agreed with the product owner.
- Dashboards and alerts delivered with each service.
- Runbooks for common incidents.
- Telemetry exported to your backend in your accounts.

This ensures you can operate the system and investigate incidents, regardless of who wrote the code.

## A Rollout Plan

1. **Choose a backend** and deploy a Collector in each environment.
2. **Enable automatic instrumentation** for one critical service and verify traces.
3. **Extend to connected services**, checking context propagation through HTTP and queues.
4. **Add business spans and metrics** for key flows.
5. **Define SLOs and alerts** for critical user journeys.
6. **Review personal data** in telemetry and configure filters.
7. **Train the team** to use traces in debugging and incident response.
8. **Make instrumentation part of the definition of done** for new features.

## Common Mistakes

- Waiting for the first major incident before instrumenting.
- Collecting telemetry without SLOs or alerts.
- Broken context propagation through queues and background jobs.
- Logging personal data and request bodies by default.
- Vendor-specific instrumentation that makes switching backends costly.
- Too many alerts on resource metrics, too few on user experience.

## How Manifera Builds Observable Software

Manifera instruments the software we build with OpenTelemetry, from automatic instrumentation of web frameworks to business-level spans, metrics and SLO-based alerts. Since 2014 we have delivered more than 160 projects for over 120 clients, and we deploy telemetry pipelines in client-owned environments with EU data residency and privacy filters. Our teams work from Herengracht 420 in Amsterdam and our development centre in Ho Chi Minh City, sharing traces and runbooks across time zones. See our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO planning a new platform) When should we add observability?

From the first production release. Instrumenting early costs little and makes the first incidents far easier to diagnose.

### (Scenario: Lead developer choosing tools) Do we need to choose a vendor before instrumenting?

No. OpenTelemetry is vendor-neutral; instrument once and send data to any backend through the Collector.

### (Scenario: Privacy officer reviewing telemetry) Can telemetry contain personal data?

Yes, if not designed carefully. Avoid personal data in attributes and logs, sanitise queries, filter in the Collector and set retention.

### (Scenario: Operations manager tired of alerts) How do we reduce alert fatigue?

Alert on service level objectives that reflect user experience, with burn-rate alerts and runbooks, instead of alerting on every resource spike.

### (Scenario: Marketing director concerned about AI visibility) Does observability affect our search and AI visibility?

Indirectly. Monitoring page performance and availability helps keep your site fast and reachable for users, search engines and AI crawlers. CEO Herre Roelevink treats site reliability as part of visibility.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO planning a new platform) When should we add observability?", "acceptedAnswer": {"@type": "Answer", "text": "From the first production release."}},
    {"@type": "Question", "name": "(Scenario: Lead developer choosing tools) Do we need to choose a vendor before instrumenting?", "acceptedAnswer": {"@type": "Answer", "text": "No, OpenTelemetry is vendor-neutral."}},
    {"@type": "Question", "name": "(Scenario: Privacy officer reviewing telemetry) Can telemetry contain personal data?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, if not designed carefully; filter and minimise."}},
    {"@type": "Question", "name": "(Scenario: Operations manager tired of alerts) How do we reduce alert fatigue?", "acceptedAnswer": {"@type": "Answer", "text": "Alert on SLOs with burn rates and runbooks."}},
    {"@type": "Question", "name": "(Scenario: Marketing director concerned about AI visibility) Does observability affect our search and AI visibility?", "acceptedAnswer": {"@type": "Answer", "text": "Indirectly, by keeping the site fast and reachable."}}
  ]
}
</script>
