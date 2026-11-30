---
title: "Load Testing Before Peak Season: k6, Realistic Scenarios and Capacity Planning for Business Platforms"
keywords: "load testing k6, performance testing before peak season, capacity planning web application, stress testing ecommerce, k6 load testing services"
buyer_stage: "Consideration"
target_persona: "QA Lead / CTO"
---

# Load Testing Before Peak Season: k6, Realistic Scenarios and Capacity Planning for Business Platforms

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Load Testing Before Peak Season: k6, Realistic Scenarios and Capacity Planning for Business Platforms",
  "description": "A practical guide to load testing business platforms with k6: why peaks break systems, test types (smoke, load, stress, spike, soak), defining goals with service level objectives, modelling realistic user behaviour, test data, writing k6 scripts with thresholds, test environments, observing systems under load, interpreting results, third-party dependencies, CI integration and capacity planning.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-12",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/load-testing-k6"},
  "about": [{"@type": "SoftwareApplication", "name": "Grafana k6"}, {"@type": "Thing", "name": "Load testing"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Grafana k6 documentation", "url": "https://grafana.com/docs/k6/latest/"},
    {"@type": "CreativeWork", "name": "Grafana k6: Load test types", "url": "https://grafana.com/docs/k6/latest/testing-guides/test-types/"},
    {"@type": "CreativeWork", "name": "Grafana k6: Thresholds", "url": "https://grafana.com/docs/k6/latest/using-k6/thresholds/"},
    {"@type": "CreativeWork", "name": "Google SRE Book: Service Level Objectives", "url": "https://sre.google/sre-book/service-level-objectives/"},
    {"@type": "CreativeWork", "name": "Google SRE Book: Handling Overload", "url": "https://sre.google/sre-book/handling-overload/"}
  ]
}
</script>

Every peak tells a story. A webshop runs smoothly for eleven months, then collapses on the evening of Black Friday because the checkout calls a stock service that was never tested with more than a hundred concurrent users. A ticketing platform survives the first minute of a popular sale, then falls over when the payment provider slows down and request queues fill up. A B2B portal handles normal traffic easily, but month-end, when every customer downloads invoices at once, brings the database to its knees.

None of these failures are mysterious in hindsight. They are the result of assumptions about capacity that nobody tested. Load testing replaces those assumptions with evidence: how many users the system handles, where it breaks first and what happens when it does. This guide explains how to load test business platforms with k6, an open-source load testing tool from Grafana Labs, from defining goals and modelling realistic behaviour to interpreting results and turning them into capacity plans.

## Key Takeaways

- **Test before peaks, not during them.** Schedule load tests weeks before seasonal campaigns, launches or migrations.
- **Start from goals**: expected peak traffic, acceptable response times and error rates, defined as service level objectives.
- **Model realistic behaviour**: user journeys, think times, data variety and the mix of actions, not a single endpoint hammered in a loop.
- **Use different test types**: smoke, load, stress, spike and soak tests answer different questions.
- **Observe the whole system**: application, database, caches, queues and third-party dependencies.
- **Turn results into actions**: fixes, capacity changes, autoscaling settings and degradation strategies.

## Why Peaks Break Systems

Systems rarely fail linearly. Performance stays stable until a bottleneck saturates, and then degrades sharply. Typical bottlenecks:

- **Database connections or locks**, where queued requests wait and time out.
- **Slow queries** that are acceptable at low volume but consume all database capacity at peak.
- **Thread pools and worker limits** in application servers.
- **Caches** that are cold after deployments or evict too aggressively.
- **Third-party APIs** with rate limits or slow responses under load.
- **Queues** that grow faster than consumers process them.
- **Autoscaling delays**, where new instances arrive after the spike has already caused errors.

The Google SRE book's chapter on handling overload describes how systems under excessive load can enter cascading failures, where retries and timeouts amplify the problem. Load testing reveals these behaviours in a controlled setting.

## Test Types and What They Answer

The k6 documentation describes several test types, each with a purpose:

| Test type | Purpose | Typical shape |
| --- | --- | --- |
| Smoke test | Verify the script and system work at minimal load | A few virtual users for a short time |
| Average-load test | Confirm performance under normal expected traffic | Ramp to typical load, hold, ramp down |
| Stress test | Find behaviour above normal load, towards peak | Ramp beyond expected peak |
| Spike test | Check reaction to sudden surges | Very fast ramp to high load |
| Soak test | Detect degradation over long periods (leaks, growing queues) | Moderate load for hours |
| Breakpoint test | Find the maximum capacity | Gradually increase until failure |

A peak-season programme usually includes all of them: smoke tests to validate scripts, load tests for normal conditions, stress and spike tests for campaign moments and soak tests to make sure the system survives a long busy day.

## Define Goals With Service Level Objectives

Before writing scripts, define what success looks like. Service level objectives, described in the Google SRE book, express targets in user terms:

- **Latency**: for example, 95 percent of product page requests complete within a defined time.
- **Error rate**: the share of failed requests stays below a threshold.
- **Throughput**: the system handles the expected number of orders or requests per minute.
- **Business transactions**: checkout completion rate stays stable.

Estimate expected peak traffic from analytics, previous peaks and marketing plans. Add a safety margin, because campaigns, media attention or a competitor's outage can exceed forecasts.

## Model Realistic User Behaviour

The most common load testing mistake is testing the wrong thing: hammering the homepage with identical requests, which mostly measures the CDN. Realistic tests model journeys:

- **Browse**: home, category, search, product detail.
- **Engage**: add to cart, update quantities, apply discount codes.
- **Transact**: login, checkout, payment, confirmation.
- **Self-service**: order history, invoice downloads, account updates.
- **Background**: API integrations, partner traffic, scheduled jobs that run during peaks.

Use analytics to determine the mix: perhaps most sessions browse, a smaller share add to cart, and a smaller share still complete checkout. Include think time between steps, because real users pause. Vary data, such as different products, search terms and customer accounts, so caches are exercised realistically.

## Test Data

Load tests need data:

- **Accounts**: many test customer accounts, so the test does not reuse one session.
- **Products and prices** matching production volumes.
- **Orders and history**, so account pages show realistic amounts of data.
- **Payment simulation**, using provider sandboxes or stubbed payment endpoints.

Avoid using real personal data in test environments. Generate synthetic data or use anonymised copies that respect GDPR.

## Writing a k6 Script

k6 scripts are written in JavaScript, describing virtual user behaviour, load profiles and pass or fail criteria. A simplified example of a browse-and-cart journey:

```javascript
import http from 'k6/http';
import { check, sleep, group } from 'k6';

export const options = {
  scenarios: {
    shoppers: {
      executor: 'ramping-vus',
      stages: [
        { duration: '5m', target: 200 },
        { duration: '20m', target: 200 },
        { duration: '5m', target: 600 },
        { duration: '10m', target: 600 },
        { duration: '5m', target: 0 },
      ],
    },
  },
  thresholds: {
    http_req_failed: ['rate<0.01'],
    'http_req_duration{name:product}': ['p(95)<800'],
    'http_req_duration{name:add_to_cart}': ['p(95)<1000'],
  },
};

const BASE = __ENV.BASE_URL;

export default function () {
  group('browse', () => {
    const res = http.get(`${BASE}/category/garden`, { tags: { name: 'category' } });
    check(res, { 'category ok': (r) => r.status === 200 });
    sleep(Math.random() * 3 + 2);

    const product = http.get(`${BASE}/product/lawnmower-42`, { tags: { name: 'product' } });
    check(product, { 'product ok': (r) => r.status === 200 });
    sleep(Math.random() * 4 + 3);
  });

  group('cart', () => {
    const res = http.post(`${BASE}/api/cart`, JSON.stringify({ sku: 'LM-42', qty: 1 }), {
      headers: { 'Content-Type': 'application/json' },
      tags: { name: 'add_to_cart' },
    });
    check(res, { 'added': (r) => r.status === 200 || r.status === 201 });
    sleep(2);
  });
}
```

Thresholds, described in the k6 documentation, turn goals into automatic pass or fail criteria. A test that breaches thresholds fails, which is useful in CI pipelines. Real scripts parameterise products and accounts from data files, handle authentication tokens and cover multiple scenarios with different arrival rates.

### Open Versus Closed Models

k6 offers executors for different load models. Ramping virtual users describes a closed model, where a fixed number of users loop through journeys. Arrival-rate executors describe an open model, where new iterations start at a defined rate regardless of how long previous ones take. Open models better represent public websites during campaigns, because new visitors keep arriving even when the site slows down. Choose the model that matches your traffic.

## Test Environments

Where to run load tests:

- **Production-like staging**, with the same architecture, instance sizes, database size and configuration as production. This is the safest option.
- **Production itself**, during low-traffic windows with careful coordination, sometimes the only way to test the real configuration, CDN and third-party integrations. Requires safeguards and clear abort criteria.
- **Scaled-down environments**, useful for finding obvious bottlenecks, but results do not translate linearly to production capacity.

Inform third-party providers, hosting teams and security teams before running large tests, so traffic is not mistaken for an attack.

## Observe the Whole System

A load test that only reports response times tells you that something is slow, not why. During tests, collect:

- **Application metrics**: request rates, latencies and errors per endpoint.
- **Infrastructure metrics**: CPU, memory, network and disk per component.
- **Database metrics**: active connections, slow queries, locks and replication lag.
- **Cache and queue metrics**: hit rates, queue depths and consumer lag.
- **Traces** of slow requests, showing which component took the time.
- **Autoscaling events**: when new instances were requested and became ready.

Correlate k6 results with these metrics in a shared dashboard. k6 can stream results to observability platforms, making correlation easier.

## Interpreting Results

Look for:

- **The knee**: the load level where latency starts rising sharply. Capacity planning should keep peak traffic well below it.
- **The first bottleneck**: which resource saturates first.
- **Error types**: timeouts, connection refusals, server errors and their origin.
- **Recovery behaviour**: after a spike, does the system return to normal quickly, or do queues and errors persist?
- **Degradation over time** in soak tests, such as rising memory or growing response times.

Document findings with evidence and assign actions.

## Third-Party Dependencies

Payment providers, search services, shipping APIs and identity providers are part of the user journey. Under load:

- **Rate limits** may be reached, causing errors your system must handle gracefully.
- **Latency** of external calls increases your own response times and holds resources.
- **Failures** need timeouts, retries with backoff and circuit breakers to prevent cascading problems.

Test with provider sandboxes where they allow load, or with stubs that simulate realistic latency and failure rates. Ask providers about their capacity for your expected peaks.

## APIs, Integrations and Background Load

Many platforms receive as much traffic from machines as from people. Mobile apps call APIs, partners push orders, marketplaces sync stock, and scheduled jobs import prices or send emails. During a peak, these flows continue and compete for the same resources. A realistic load test therefore includes API traffic from apps and partners at expected peak rates, background jobs that normally run during busy hours, webhook bursts from payment providers or marketplaces after a campaign starts, and integrations that may retry aggressively when the system slows down. Forgetting this background load is a common reason why a platform that passed its load test still struggles on the real day.

## Browser-Level Performance

Protocol-level tests measure server performance efficiently, but users experience the whole page, including JavaScript execution, rendering and third-party scripts. k6 includes a browser module that drives real browser sessions and reports page metrics, which can be combined with protocol-level load. A practical approach is to generate most of the load at the protocol level, while a smaller number of browser sessions measure what users actually see during the test. This reveals problems that server metrics miss, such as a tag manager that delays rendering or a client-side search that becomes sluggish when the API responds more slowly.

## Typical Bottlenecks and Fixes

| Bottleneck found | Typical fixes |
| --- | --- |
| Database CPU saturated | Optimise top queries, add indexes, cache read-heavy data, add read replicas |
| Connection pool exhausted | Connection pooling, shorter transactions, tuned pool sizes |
| Application CPU high | Profile hot code paths, reduce serialisation overhead, scale out |
| Slow third-party calls | Timeouts, asynchronous processing, caching, circuit breakers |
| Queue backlog growing | More consumers, batching, prioritisation of critical messages |
| Autoscaling too slow | Higher minimum capacity before peaks, earlier scaling triggers, faster startup |
| Cache misses after deploy | Cache warming, avoiding cache flushes during peaks |

Each fix should be verified by rerunning the same test. Comparing before and after results with identical scenarios shows whether the change helped and by how much.

## Reporting to Stakeholders

Load test results are only useful if decision makers understand them. Summarise results in business terms: the platform handled the expected peak with a defined margin, checkout response times stayed within target, the first bottleneck appeared at a stated multiple of expected traffic, and these actions are planned with these owners and dates. Include a few clear charts of response time and error rate against load, and keep the technical details in an appendix for engineers. A short, honest report builds confidence and gets the budget for the fixes that matter.

## Graceful Degradation

Not every feature is equally important during peaks. Plan what to switch off or simplify when load is extreme:

- **Recommendations and personalisation** can fall back to static content.
- **Non-essential background jobs** can pause.
- **Expensive search features** can be simplified.
- **Waiting rooms** can queue visitors fairly during extreme spikes, such as ticket sales.

Feature flags make these switches quick. Test degradation modes as part of load tests.

## Integrating Load Tests Into Delivery

Peak readiness is not a one-time event. Integrate performance testing into delivery:

- **Smoke and baseline load tests in CI** for critical endpoints, failing builds that breach thresholds.
- **Scheduled larger tests** before major releases and seasonal peaks.
- **Performance budgets** for response times, tracked over time.
- **Regression detection**, comparing results between releases.

Because k6 scripts are code, they live in the same repository as the application and evolve with it.

## Capacity Planning

Translate results into capacity decisions:

- **Instance counts and sizes** for expected peak plus margin.
- **Autoscaling settings**: minimum instances before campaigns, scaling thresholds and cooldowns tuned to scale up before saturation.
- **Database capacity**: instance size, connection pooling, read replicas.
- **Pre-warming**: caches and instances warmed before known peaks.
- **Cost**: the cost of peak capacity compared with the revenue at risk.

Review capacity plans with business stakeholders. Marketing calendars often contain the most important information for capacity planning.

## Load Generation Infrastructure

The load generator itself can become the bottleneck. A single laptop or small virtual machine cannot simulate thousands of users with realistic journeys, and network limits on the generator distort results. For larger tests, run k6 on adequately sized machines close to the target region, distribute load across several generators or use a managed cloud execution service. Monitor the generators' CPU and network during tests; if they saturate, results are invalid. Also consider where traffic originates: tests from a single cloud region may bypass parts of the CDN or behave differently from real visitors spread across a country. For European platforms, generating load from EU regions keeps test data within the EU and better represents customer traffic.

## After the Peak: Learn and Keep the Scripts Alive

When the peak is over, compare reality with the test. Did traffic match the forecast? Which component came closest to its limit? Did autoscaling behave as planned? Were there incidents that the tests did not predict? Feed these observations back into scripts, data and capacity models. Keep the scripts maintained as the application changes, so the next test does not start from scratch. Teams that treat load testing as a recurring practice find each peak easier than the last.

## A Peak Readiness Timeline

| When | Activity |
| --- | --- |
| 8 to 12 weeks before | Define goals, update scripts, prepare test data and environment |
| 6 to 8 weeks before | Run load and stress tests, identify bottlenecks |
| 4 to 6 weeks before | Fix issues, retest, run spike and soak tests |
| 2 to 4 weeks before | Final verification, capacity changes, degradation tests |
| 1 to 2 weeks before | Code freeze for risky changes, on-call roster, runbooks |
| Peak | Monitoring war room, pre-scaled capacity, clear escalation |

## Common Mistakes

- Testing a single endpoint instead of realistic journeys.
- Running tests from one small machine that becomes the bottleneck itself.
- Ignoring third-party dependencies.
- Testing in an environment that differs significantly from production.
- Reporting only average response times instead of percentiles.
- Running tests too late to fix what they reveal.

## How Manifera Prepares Platforms for Peak Traffic

Manifera designs and runs load testing programmes for webshops, portals and SaaS platforms, writing k6 scenarios based on real user behaviour, observing systems end to end and fixing the bottlenecks we find, from database queries to autoscaling and degradation strategies. Our QA and DevOps engineers in Ho Chi Minh City can run large tests overnight European time, coordinated with your team from our Amsterdam office at Herengracht 420. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [web app development services](https://www.manifera.com/services/web-app-develop/).

## Frequently Asked Questions (FAQ)

### (Scenario: E-commerce manager before Black Friday) How early should we start load testing for peak season?

Ideally eight to twelve weeks before, so there is time to find bottlenecks, fix them and retest. Tests run a week before peak rarely leave room for meaningful fixes.

### (Scenario: QA lead choosing tools) Why use k6 for load testing?

k6 is open source, scripts are written in JavaScript and live alongside application code, thresholds give automatic pass or fail results and results integrate with observability platforms.

### (Scenario: CTO deciding where to test) Should we load test in production?

Production-like staging is safest. Testing in production can be valuable for validating real infrastructure and CDNs, but only with coordination, safeguards and clear abort criteria.

### (Scenario: Developer interpreting results) What should we look at besides response times?

Error types, the load level where latency rises sharply, which resource saturates first, recovery after spikes and degradation over long runs.

### (Scenario: Marketing director planning a campaign) Why does engineering need our campaign calendar?

Because campaigns drive peaks. CEO Herre Roelevink advises sharing campaign plans early, so capacity is ready and the site stays fast, protecting conversion and the experience that search engines and AI assistants observe.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: E-commerce manager before Black Friday) How early should we start load testing for peak season?", "acceptedAnswer": {"@type": "Answer", "text": "Eight to twelve weeks before peak."}},
    {"@type": "Question", "name": "(Scenario: QA lead choosing tools) Why use k6 for load testing?", "acceptedAnswer": {"@type": "Answer", "text": "Open source, JavaScript scripts in the repository, thresholds and observability integration."}},
    {"@type": "Question", "name": "(Scenario: CTO deciding where to test) Should we load test in production?", "acceptedAnswer": {"@type": "Answer", "text": "Staging is safest; production only with coordination and safeguards."}},
    {"@type": "Question", "name": "(Scenario: Developer interpreting results) What should we look at besides response times?", "acceptedAnswer": {"@type": "Answer", "text": "Errors, the knee, first bottleneck, recovery and long-run degradation."}},
    {"@type": "Question", "name": "(Scenario: Marketing director planning a campaign) Why does engineering need our campaign calendar?", "acceptedAnswer": {"@type": "Answer", "text": "Campaigns drive peaks, so capacity must be planned."}}
  ]
}
</script>
