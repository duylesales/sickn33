---
Title: "Bolt.new Preview vs Production: Why WebContainers Hide Real-World Bugs"
Keywords: bolt.new preview vs production, bolt new preview vs production, webcontainers vs production, bolt new production error, LaunchStudio, Manifera
Buyer Stage: Awareness
Target Persona: Technical Solo Founder / Indie Hacker
---

# Bolt.new Preview vs Production: Why WebContainers Hide Real-World Bugs

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Bolt.new Preview vs Production: Why WebContainers Hide Real-World Bugs",
  "description": "An explanation of the differences between the Bolt.new preview, which runs in StackBlitz WebContainers inside your browser, and a real production deployment: networking and CORS, cookies, webhooks that cannot reach a preview, shared databases, development-mode behaviour, time zones, file storage and performance, with a practical plan to create a staging environment that catches these bugs before customers do.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-06",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/bolt-new-preview-vs-production" },
  "citation": [
    { "@type": "CreativeWork", "name": "WebContainers: Introduction", "url": "https://webcontainers.io/guides/introduction" },
    { "@type": "CreativeWork", "name": "Bolt Support: Netlify integration", "url": "https://support.bolt.new/integrations/netlify" },
    { "@type": "CreativeWork", "name": "MDN: Cross-Origin Resource Sharing (CORS)", "url": "https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS" },
    { "@type": "CreativeWork", "name": "React: StrictMode", "url": "https://react.dev/reference/react/StrictMode" }
  ]
}
</script>

"It works in the preview" is the most reassuring and least reliable sentence in AI-assisted development. The Bolt preview is a remarkable piece of engineering: a full Node.js environment running inside your browser tab, starting in seconds. Precisely because it is so different from a real server, it hides a category of bugs that only appear once real users, real networks and real payment providers are involved. Understanding Bolt.new preview vs production is the difference between a calm launch and a week of "but it worked yesterday".

This article explains where the two environments differ, which bugs each difference hides and how to set up a simple staging step that catches them.

## What the Preview Actually Is

Bolt is built on StackBlitz WebContainers. The WebContainers documentation describes them as a browser-based runtime that can execute Node.js applications and operating system commands entirely inside a browser tab. Your project's development server, package installation and build tools run in your own browser, not on a remote machine.

When you publish, your project is built and deployed to hosting. Bolt's documentation explains that new projects are published with Bolt hosting by default and that Netlify can be chosen instead. Either way, production is a set of built files served from a hosting platform, often combined with serverless functions and an external database such as Supabase.

So the preview and production differ in three fundamental ways: where code runs, how the network behaves and which services are actually connected.

## Difference 1: Networking and CORS

In the preview, requests originate from a browser environment with its own origin and proxying. In production, your frontend is served from your domain and calls APIs across origins. Browsers enforce Cross-Origin Resource Sharing rules, which MDN documents in detail: a server must explicitly allow requests from your origin, including preflight requests for non-simple methods and headers.

Bugs this hides:

- An external API that rejects calls from your production domain because it was never added to its allowed origins.
- A server function that works for GET but fails for POST with JSON, because it does not answer the preflight `OPTIONS` request.
- Credentials such as cookies not being sent because the request mode or the server's `Access-Control-Allow-Credentials` header is missing.

Fix pattern: configure allowed origins per environment, handle `OPTIONS` in every function that browsers call, and test from the deployed domain, not only from the preview.

## Difference 2: Cookies and Sessions

The preview typically runs on a development domain, sometimes inside an iframe in the Bolt interface. Browsers treat cookies in embedded and cross-site contexts with increasing strictness. Some authentication flows behave differently in that context than on your own domain, and vice versa.

Bugs this hides:

- Login works in the preview but users are logged out on every page reload in production because the cookie domain or `SameSite` setting is wrong.
- OAuth sign-in redirects to the preview URL because it was the only redirect URL configured.
- Sessions that never expire in testing because you never closed the preview tab.

Fix pattern: configure authentication redirect URLs and cookie settings for each environment explicitly, and test login, logout, refresh and expiry on the production domain.

## Difference 3: Webhooks Cannot Reach a Preview

Stripe, Mollie, Paddle and most other providers notify your app through webhooks: they send an HTTP request to a public URL when a payment succeeds, fails or is refunded. A preview running inside your browser has no stable public URL for them to call.

This leads to one of the most dangerous illusions in AI-built apps. In the preview, the payment "works" because the app unlocks features when the browser returns to the success page. Webhooks are never received, so the code that handles them is never exercised. In production, the success-page logic still unlocks features, which means anyone who visits the success URL gets paid access, while failed renewals and refunds are ignored because the webhook handler was never tested.

Fix pattern: grant access only from verified webhook events, test webhooks against a deployed staging environment or with the provider's command-line tools that forward events, and test failure events, not only success.

## Difference 4: The Same Database for Everything

Many Bolt projects connect to one Supabase or Bolt database from both the preview and the live site. That means every test you run in the preview writes to the database your customers use.

Bugs and risks this creates:

- Test orders, fake users and half-finished records in production data.
- A prompt that changes the schema or runs a migration in the preview changes production instantly.
- A "reset data" button added for testing that also exists in production.
- Analytics and reports polluted with test activity.

Fix pattern: use a separate database project for development and staging. Run schema changes as migrations that are applied to staging first, then to production. Never point the preview at production data.

## Difference 5: Development Mode Versus Production Build

The preview runs your app in development mode. React's `StrictMode`, as its documentation explains, intentionally runs some functions twice in development to surface bugs, such as effects that are not cleaned up. Development builds also include extra warnings and are not minified.

Bugs this hides, or creates:

- Effects that run twice in development may make a duplicate-request bug look normal, or hide a bug that only appears when they run once.
- Code that relies on development-only globals or warnings.
- Performance that looks acceptable in development but differs in production, either better because of minification or worse because of real network latency to external APIs.

Fix pattern: always test the production build before publishing, not only the development server.

## Difference 6: Time Zones and Locale

The preview runs in your browser, which uses your computer's time zone and language. Serverless functions in production typically run in UTC, and your users may be in different time zones.

Bugs this hides:

- Appointments that shift by one or two hours when created server-side.
- "Today" calculations that flip at 01:00 Amsterdam time in winter and 02:00 in summer.
- Daily reports that cover the wrong 24 hours.
- Date parsing that works for `27-01-2027` on a Dutch-language browser and fails elsewhere.

Fix pattern: store timestamps in UTC, convert explicitly for display using the user's or business's time zone, and test around daylight-saving transitions.

## Difference 7: Files and Local State

In a WebContainer, writing a file to disk appears to work and the file is there next time you look. In production, serverless functions have no persistent local disk, and static hosting is read-only.

Bugs this hides:

- Uploaded files saved to a local folder that vanish after the function finishes.
- A "cache" written to disk that never survives.
- Configuration written at runtime that resets with every deploy.

Fix pattern: store files in object storage such as Supabase Storage, and keep configuration in the database or environment variables.

## Difference 8: Real Users Behave Differently

Finally, the preview has one user: you. You click in the right order, on a fast laptop, with a stable connection, in one tab. Production has many users at once, on phones, on trains, with two tabs open, pressing back, double-clicking and abandoning flows halfway.

Bugs this hides:

- Race conditions when two users book the last slot at the same time.
- Double submissions from double-clicks.
- Broken flows when users return to a half-finished checkout.
- Layout problems on small screens.

Fix pattern: test concurrency for critical actions, disable buttons during submission, enforce uniqueness in the database and test on real phones.

## A Summary Table

| Area | Preview behaviour | Production reality | What to test |
| --- | --- | --- | --- |
| Network | Proxied, forgiving | Strict CORS from your domain | API calls from the live domain |
| Cookies | Development domain or iframe | Your domain, strict policies | Login, refresh, expiry |
| Webhooks | Never received | Source of truth for payments | Success and failure events |
| Database | Often shared with production | Real customer data | Separate staging database |
| Build | Development mode | Minified production build | Production build before publish |
| Time | Your browser's zone | UTC servers, users everywhere | Bookings around DST changes |
| Files | Disk seems persistent | No persistent disk | Uploads to object storage |
| Users | One careful user | Many, concurrent, on phones | Concurrency, double clicks, mobile |

## Setting Up a Simple Staging Environment

You do not need an elaborate pipeline. A practical setup for a Bolt project:

1. **Connect the project to GitHub**, so code has a history outside the editor.
2. **Create a staging site** on your hosting provider, deployed from a staging branch, with its own environment variables.
3. **Create a staging database project** with the same schema, filled with test data.
4. **Configure payment providers in test mode** with webhooks pointing to the staging site.
5. **Run a short test script** on staging before each production release: sign-up, login, the main action, payment success, payment failure, logout.
6. **Promote to production** only after staging passes.

This adds perhaps fifteen minutes per release and removes most of the preview-only surprises.

## Keeping Staging Honest

A staging environment only helps if it resembles production. Three habits keep it useful. First, keep the same configuration shape: every environment variable that exists in production also exists in staging, with staging values. Second, refresh test data regularly with realistic volumes and edge cases, such as long names, accented characters and customers with many records, without copying real personal data. Third, treat a failure on staging as a release blocker, not as "probably a staging problem". The moment staging is ignored, it stops protecting you.

## How LaunchStudio Helps

Setting up staging, separating databases, wiring verified webhooks and fixing the environment-specific bugs above is a typical Launch Ready project for Bolt apps. We keep your interface as it is, document how releases work and leave you with a process you can follow on your own, or with your AI tool.

Unlike freelancers, LaunchStudio is backed by Manifera, trusted by Vodafone, TNO and CFLW, with 11+ years of experience running software in production. You meet the team at Herengracht 420 in Amsterdam; engineers at Manifera's development centre on Pho Quang Street in Ho Chi Minh City do the work, supported by the hub on Tras Street in Singapore. See Manifera's [offshore software development](https://www.manifera.com/services/offshore-software-development/) model or [plan a 15-minute intro call](https://launchstudio.eu/en/).

## Real example

### An AI-Native Founder in Action: The Grooming Salon Bookings That Worked Only on His Laptop

Koen Verhagen built an online booking tool for dog grooming salons in Bolt, connected to a Supabase database and Mollie for deposits. Salon owners set their hours and services; dog owners book a slot and pay a €10 deposit. Koen tested every flow in the Bolt preview and it all worked.

After launching with four salons around Den Bosch, the problems arrived in one week. Bookings made in the evening appeared an hour off in the salon calendar. Several dog owners booked the same last Saturday slot at the same moment, and both bookings were accepted. Deposits were marked as paid when customers reached the success page, even if they had cancelled the payment at the bank. And the salons' calendars contained dozens of test bookings for "Testdog" that Koen had made in the preview, because preview and production used the same database.

LaunchStudio created a staging site and a separate staging Supabase project, moved test data out of production and switched schema changes to migrations. The team rewrote deposit handling so bookings are confirmed only from verified Mollie webhooks, stored all times in UTC with explicit conversion to Europe/Amsterdam, and made slot reservation atomic with a database constraint so a slot can be taken only once. Authentication redirect URLs and allowed origins were configured separately for staging and production.

**Result:** In the first busy month after the fix, the four salons, now seven, handled more than 900 bookings without double bookings or time shifts, and unpaid deposits were no longer treated as paid. Koen tests every change on staging first.

> *"Everything I tested worked, because I was the only user, on my laptop, in my time zone, with no real bank in the loop. Staging showed me what production would have shown my customers."*
> - **Koen Verhagen, Founder, Trimafspraak ('s-Hertogenbosch)**

**Cost & Timeline:** €2,100 Launch Ready project, completed in 6 working days.

## Frequently Asked Questions

### Is the Bolt preview good enough for testing?

It is excellent for building and checking the interface quickly. It cannot test webhooks, real cross-origin behaviour, production cookies, server time zones or concurrent users. Use it for development and a staging deployment for release testing.

### Why do payments work in the preview but fail in production?

Usually because the preview never receives webhooks, so the app relies on the success page to unlock access. In production that is both insecure and incomplete. Grant access only from verified webhook events and test failures as well as successes.

### Do I really need a separate database for testing?

Yes, as soon as real customers use the app. Sharing a database means every test and every schema change affects customer data immediately. A free or low-cost second project is cheap insurance.

### How does Manifera structure environments in enterprise projects?

Manifera's teams use separate development, staging and production environments with their own configuration and data, and promote releases through them. LaunchStudio sets up a lightweight version of that model for founders, sized for one or two people.

### Does staging affect SEO?

It can if staging is publicly indexable and duplicates your production content. Protect staging with a password or noindex rules. CEO Herre Roelevink's advice is simple: search engines and AI answer engines should only ever see the version you would show a customer.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Is the Bolt preview good enough for testing?",
      "acceptedAnswer": { "@type": "Answer", "text": "For building yes; webhooks, CORS, cookies, time zones and concurrency need a staging deployment." }
    },
    {
      "@type": "Question",
      "name": "Why do payments work in the preview but fail in production?",
      "acceptedAnswer": { "@type": "Answer", "text": "The preview never receives webhooks; grant access only from verified webhook events." }
    },
    {
      "@type": "Question",
      "name": "Do I really need a separate database for testing?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, once real customers use the app." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera structure environments in enterprise projects?",
      "acceptedAnswer": { "@type": "Answer", "text": "Separate development, staging and production environments with their own configuration and data." }
    },
    {
      "@type": "Question",
      "name": "Does staging affect SEO?",
      "acceptedAnswer": { "@type": "Answer", "text": "Only if indexable; protect it with a password or noindex." }
    }
  ]
}
</script>
