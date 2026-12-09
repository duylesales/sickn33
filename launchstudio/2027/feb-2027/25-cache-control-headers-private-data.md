---
Title: "Cache-Control Headers for SaaS: Stopping CDNs From Serving One User's Data to Another"
Keywords: cache-control headers for saas, cdn caching private data, cache-control private no-store, web cache deception, next.js caching user data, LaunchStudio, Manifera
Buyer Stage: Awareness
Target Persona: Technical Solo Founder / Indie Hacker
---

# Cache-Control Headers for SaaS: Stopping CDNs From Serving One User's Data to Another

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Cache-Control Headers for SaaS: Stopping CDNs From Serving One User's Data to Another",
  "description": "How caching mistakes leak personal data in apps built with v0, Cursor, Bolt or Lovable: how browsers and CDNs decide what to cache, the Cache-Control directives that matter, how Next.js and hosting platforms cache pages and API responses, what web cache deception is and how to configure caching so public pages stay fast and private data is never shared.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-02-12",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/cache-control-headers-private-data" },
  "citation": [
    { "@type": "CreativeWork", "name": "MDN Web Docs: Cache-Control", "url": "https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cache-Control" },
    { "@type": "CreativeWork", "name": "MDN Web Docs: HTTP Caching", "url": "https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching" },
    { "@type": "CreativeWork", "name": "RFC 9111: HTTP Caching", "url": "https://www.rfc-editor.org/rfc/rfc9111" },
    { "@type": "CreativeWork", "name": "PortSwigger Web Security Academy: Web Cache Deception", "url": "https://portswigger.net/web-security/web-cache-deception" },
    { "@type": "CreativeWork", "name": "Cloudflare Docs: Default Cache Behavior", "url": "https://developers.cloudflare.com/cache/concepts/default-cache-behavior/" },
    { "@type": "CreativeWork", "name": "Vercel Docs: Cache-Control Headers", "url": "https://vercel.com/docs/caching/cache-control-headers" },
    { "@type": "CreativeWork", "name": "Next.js Docs: Caching", "url": "https://nextjs.org/docs/app/getting-started/caching" }
  ]
}
</script>

Cache-Control headers for SaaS apps are rarely discussed until a customer emails a screenshot: "Why am I seeing someone else's dashboard?" Caching is what makes modern web apps fast. CDNs keep copies of pages close to users, browsers reuse responses and frameworks like Next.js cache rendered pages and data. When caching rules are wrong for personalised content, the copy of one user's page or API response can be served to another user. In AI-built apps, where caching is configured by defaults, prompts and copy-pasted snippets, this happens more often than founders think.

This guide explains how caching decisions are made, which headers control them, where frameworks and hosts add their own caching and how to keep private data out of shared caches while keeping public pages fast.

## Key Takeaways

- **Shared caches, such as CDNs, can serve one response to many users.** Personalised responses must never be stored there.
- **`Cache-Control: private` or `no-store`** tells shared caches not to store a response; `no-store` also covers browsers.
- **Frameworks and hosts cache by default in some cases.** Know what Next.js, Vercel, Netlify and Cloudflare do with your routes.
- **Web cache deception** tricks caches into storing private pages under URLs that look static.
- **Separate public and private content clearly**, by route and by headers.
- **Test with two accounts and check response headers** on every important route.

## How Caching Decisions Work

The MDN guide to HTTP caching describes two kinds of caches. A private cache belongs to one user, typically the browser. A shared cache sits between users and your server, such as a CDN or a proxy, and can serve the same stored response to many people. RFC 9111, the HTTP caching standard, defines how caches decide whether they may store and reuse responses, mainly based on the `Cache-Control` header.

Key directives, as documented on MDN:

| Directive | Meaning |
| --- | --- |
| `public` | Any cache, including shared caches, may store the response |
| `private` | Only the user's browser may store it; shared caches must not |
| `no-store` | No cache may store it at all |
| `no-cache` | Caches may store it but must revalidate with the server before reuse |
| `max-age=N` | The response is fresh for N seconds |
| `s-maxage=N` | Freshness for shared caches, overriding `max-age` there |
| `must-revalidate` | Stale responses must not be used without revalidation |

For authenticated pages and API responses that contain user data, `Cache-Control: private, no-store` is the safe default. Use `no-store` for highly sensitive data, such as financial or health information, so it is not kept in the browser either.

## Where Caching Happens in an AI-Built App

Several layers may cache, and each has its own rules:

- **The browser** follows `Cache-Control` and other headers.
- **Your CDN** may cache based on headers, file extensions and its own rules. Cloudflare's documentation on default cache behaviour explains that, by default, it caches certain static file types based on extension and does not cache HTML unless configured, but custom rules like "cache everything" change that.
- **Your hosting platform's edge network**, such as Vercel or Netlify, caches according to headers and framework output. Vercel's documentation on cache-control headers describes how directives like `s-maxage` control its CDN cache.
- **Your framework**: Next.js can render pages statically at build time or cache rendered output and fetched data, depending on how routes and data fetching are written.
- **Service workers** in progressive web apps can cache responses in the browser according to your code.

A leak happens when any shared layer stores a response that was personalised.

## Common Ways Private Data Ends Up in Shared Caches

**Overly broad CDN rules.** A "cache everything for 1 hour" rule added to speed up a marketing site also applies to `/app/dashboard` and `/api/me`.

**Wrong headers on API routes.** An AI assistant adds `Cache-Control: public, s-maxage=60` to an API route "for performance". The route returns the current user's data. The CDN stores the first user's response and serves it to others for a minute.

**Personalised pages rendered statically.** In Next.js, a page that reads user data in a way the framework does not detect as dynamic can be rendered at build time or cached, then served to everyone. The Next.js caching documentation describes when routes are static or dynamic and how to opt out of caching.

**Missing `Vary` handling.** Some caches key responses only by URL. If the response differs by cookie or authorization header and the cache ignores that, users get each other's responses.

**Web cache deception.** PortSwigger's Web Security Academy explains how attackers trick a cache into storing a private page by requesting a URL like `/account/settings/style.css`. If the app ignores the extra path and returns the private settings page, while the CDN caches it because the URL ends in `.css`, the attacker can then fetch the cached copy.

## Step 1: Classify Your Routes

List your routes and decide their caching policy:

| Route type | Example | Policy |
| --- | --- | --- |
| Public marketing pages | `/`, `/pricing`, `/blog/*` | Public, cached at CDN with revalidation |
| Static assets with hashed names | `/assets/app.3f9a.js` | Public, long max-age, immutable |
| Authenticated app pages | `/app/*` | Private, no-store |
| API routes returning user data | `/api/me`, `/api/invoices` | Private, no-store |
| Public API data | `/api/public/products` | Public with short s-maxage, if identical for everyone |
| Downloads of private files | Signed URLs | No-store, short-lived URLs |

The clearer the separation in URLs, the easier it is to configure caches safely.

## Step 2: Set Explicit Headers

Do not rely on defaults for anything personalised. Set `Cache-Control: private, no-store` on authenticated pages and API responses explicitly, in middleware or route configuration. For Supabase Edge Functions returning user data, set the header in the response. For public pages, set deliberate caching such as a short `s-maxage` with revalidation.

## Step 3: Configure CDN Rules Narrowly

If you use cache rules at your CDN, scope them to public paths: `/blog/*`, `/assets/*`, `/images/*`. Never apply "cache everything" to the whole domain. Configure the CDN to respect origin `Cache-Control` headers. Consider bypassing the cache entirely when requests carry session cookies or authorization headers.

## Step 4: Make Framework Caching Explicit

In Next.js App Router projects, mark routes that use user data as dynamic, read cookies or headers in ways the framework recognises and avoid caching fetches that include user-specific data. Review pages generated by v0 or AI assistants for data fetching that may be cached unexpectedly. Build output often shows which routes are static; check that no authenticated page appears there.

## Step 5: Defend Against Cache Deception

- Return 404 for unexpected path suffixes instead of serving the parent page; strict routing prevents `/account/style.css` from returning account data.
- Cache static assets based on the actual content type and a dedicated path, not only the extension.
- Set `private, no-store` on all private responses, so even a misconfigured cache rule that respects headers will not store them.

## Caching Public Content Well

Getting private caching right should not make you afraid of caching altogether. Public content benefits enormously from it, and good caching on public pages is often what makes an AI-built product feel professional.

For static assets with content hashes in their file names, such as the JavaScript and CSS bundles most build tools produce, use a long `max-age` with `immutable`. When the content changes, the file name changes, so there is no risk of serving stale code.

For marketing pages, blog posts and documentation, use shared caching with a modest `s-maxage` and revalidation, or the incremental regeneration features of your framework. Pages update within minutes of a change while most visitors get a cached copy from a nearby edge location.

For public API data that is the same for everyone, such as a product catalogue or opening hours, a short shared cache lifetime can remove a large share of database load. Make sure the endpoint truly ignores who is asking. If the response ever includes prices per customer, stock per warehouse or language based on the user's account, it is personalised and belongs in the private category.

Finally, purge caches deliberately after important changes, such as a pricing update, rather than shortening cache lifetimes everywhere to compensate.

## Step 6: Watch Service Workers

If your app is a PWA, check the service worker's caching strategy. Caching API responses for offline use can be useful, but cached data must be cleared on logout and should exclude sensitive endpoints. Otherwise, the next person using the same device may see the previous user's data offline.

## Testing Your Caching

1. Log in as user A, load key pages and API routes and record response headers, including `Cache-Control`, `Age` and the CDN's cache status header.
2. Log in as user B in a different browser and load the same URLs. Confirm B never sees A's data and that cache status shows a miss or bypass for private routes.
3. Request private URLs with fake static suffixes and confirm they return 404 or uncached responses.
4. Check public pages show cache hits after the first request.
5. Repeat after changes to hosting, CDN rules or framework versions.

Add header checks for key routes to your automated tests.

## A Worked Example: The Account Page at the Edge

A SaaS moved its marketing site and app behind a CDN and added a page rule to cache everything for 30 minutes after a slow launch week. Shortly after, a user reported seeing another customer's company name and invoices on the billing page. The CDN had cached `/app/billing` for the first visitor after each expiry and served it to everyone. Because the app loaded data client-side for most pages, only server-rendered pages were affected, which made the problem intermittent.

The fix scoped the cache rule to `/`, `/pricing`, `/blog/*` and hashed assets, set `private, no-store` on all `/app/*` and `/api/*` responses, purged the cache and added tests that check headers on every route group. Affected customers were informed.

## Common Mistakes With Caching

- Site-wide "cache everything" rules.
- `public` or `s-maxage` on API routes that return user data.
- Personalised Next.js pages accidentally rendered statically.
- CDN configured to ignore origin headers.
- Service workers caching API responses without clearing on logout.
- Loose routing that serves private pages under static-looking URLs.

## How LaunchStudio Helps

In a Launch Ready project, we map your routes, set explicit caching headers for private and public content, scope CDN rules, make framework caching explicit, protect against cache deception and add automated header checks. Public pages stay fast; private data stays private.

LaunchStudio is backed by Manifera's 120+ engineers, who configure hosting, CDNs and caching for high-traffic client platforms. Meet us at Herengracht 420 in Amsterdam, or at Manifera's offices on Tras Street in Singapore and Pho Quang Street in Ho Chi Minh City. Explore [Manifera's web app development services](https://www.manifera.com/services/web-app-develop/) or [send us your app link](https://launchstudio.eu/#contact).

## Real example

### An AI-Native Founder in Action: A Patient Portal Served From the Edge

Lotte Nijboer built an appointment and invoice portal for independent dental practices around Groningen and Delfzijl with v0 and Next.js. To improve load times reported by patients on mobile, she asked an AI assistant to "add caching to make the app faster". It added `s-maxage` headers to several API routes and enabled caching for server-rendered pages. A week later, a patient called the practice because the invoice page showed another patient's name and treatment.

LaunchStudio found that the `/api/invoices` and `/api/appointments` routes returned the logged-in patient's data with `public, s-maxage=120`, and that the invoice page had become statically cached because it read the session in a way the framework treated as static. The CDN was serving the first patient's response to others for two minutes at a time.

The team removed public caching from all authenticated routes and set `private, no-store`, made authenticated pages dynamic, purged the CDN and added caching only where it was safe: public practice information pages and hashed assets with long lifetimes. Automated tests now verify headers on every route group, and a second-account test runs before each release. The practices were helped to assess the incident and inform affected patients.

**Result:** No further cross-patient data exposure, public pages load faster than before thanks to correct asset caching and the practices received a written explanation for their records.

> *"I asked for speed and got a privacy incident. Now I understand which pages can be cached and which never should be."*
> - **Lotte Nijboer, Founder, TandPortaal (Groningen)**

**Cost & Timeline:** €1,800 Launch Ready project, completed in 5 working days, with the CDN purge and header fixes on day one.

## Frequently Asked Questions

### What Cache-Control header should authenticated pages use?

Use Cache-Control: private, no-store for authenticated pages and API responses with user data. This prevents shared caches from storing them, and no-store also prevents browser storage.

### Can a CDN really serve one user's data to another?

Yes. If a personalised response is marked cacheable or a CDN rule caches everything, the CDN can store one user's response and serve it to others requesting the same URL.

### What is web cache deception?

An attack where a private page is requested with a static-looking suffix, such as .css, so a cache stores it and the attacker retrieves the cached private content.

### How does Manifera configure caching in client projects?

Manifera's engineers classify routes, set explicit headers, scope CDN rules and test with multiple accounts before releases. LaunchStudio applies the same approach to AI-built apps.

### Does correct caching help SEO?

Yes. CEO Herre Roelevink points out that caching public pages properly improves speed and Core Web Vitals, while keeping private pages uncached prevents incidents that damage trust in search and AI answers.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What Cache-Control header should authenticated pages use?",
      "acceptedAnswer": { "@type": "Answer", "text": "private, no-store for any response containing user data." }
    },
    {
      "@type": "Question",
      "name": "Can a CDN really serve one user's data to another?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, when personalised responses are cached by shared caches." }
    },
    {
      "@type": "Question",
      "name": "What is web cache deception?",
      "acceptedAnswer": { "@type": "Answer", "text": "Tricking a cache into storing a private page under a static-looking URL." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera configure caching in client projects?",
      "acceptedAnswer": { "@type": "Answer", "text": "Route classification, explicit headers, scoped CDN rules and multi-account tests." }
    },
    {
      "@type": "Question",
      "name": "Does correct caching help SEO?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, fast cached public pages and safe private pages both help." }
    }
  ]
}
</script>