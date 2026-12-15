---
Title: "HTTP Security Headers Checklist for AI-Built Apps: HSTS, Nosniff, Referrer-Policy and More"
Keywords: http security headers checklist, hsts preload requirements, x-content-type-options nosniff, referrer-policy recommendation, permissions-policy header, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: AI-Native Founder (Non-Technical)
---

# HTTP Security Headers Checklist for AI-Built Apps: HSTS, Nosniff, Referrer-Policy and More

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "HTTP Security Headers Checklist for AI-Built Apps: HSTS, Nosniff, Referrer-Policy and More",
  "description": "A practical HTTP security headers checklist for apps built with Lovable, Bolt, v0 or Cursor: what each header does, safe default values, how to roll out HSTS and preload without locking yourself out, which legacy headers to drop, where to configure headers on common hosts and how to test them.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-03-08",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/http-security-headers-checklist" },
  "citation": [
    { "@type": "CreativeWork", "name": "OWASP Cheat Sheet: HTTP Security Response Headers", "url": "https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html" },
    { "@type": "CreativeWork", "name": "OWASP Secure Headers Project", "url": "https://owasp.org/projects/secure-headers-project" },
    { "@type": "CreativeWork", "name": "MDN Web Docs: Strict-Transport-Security", "url": "https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Strict-Transport-Security" },
    { "@type": "CreativeWork", "name": "HSTS Preload List Submission", "url": "https://hstspreload.org/" },
    { "@type": "CreativeWork", "name": "MDN Web Docs: Permissions-Policy", "url": "https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy" }
  ]
}
</script>

An HTTP security headers checklist is one of the cheapest security wins available to a founder. Headers are small instructions your server sends with every response, telling the browser how to treat your pages: only connect over HTTPS, do not guess file types, do not leak full URLs to other sites, do not let random pages embed you, do not give scripts access to the camera. They take minutes to configure and protect every user on every page.

Apps built with Lovable, Bolt, v0 or Cursor rarely include them, because the AI focuses on features and the hosting defaults are minimal. Enterprise customers notice: security questionnaires and automated scanners check headers first, and a red report on day one sets the tone for the whole conversation. This checklist explains each header, gives safe starting values and shows how to roll them out without breaking your app.

## Key Takeaways

- **Start with five headers:** Strict-Transport-Security, X-Content-Type-Options, Referrer-Policy, a frame policy and Permissions-Policy.
- **Roll out HSTS in stages.** Preloading requires a max-age of at least one year, includeSubDomains and the preload directive, and is hard to undo.
- **Add Content-Security-Policy carefully**, ideally starting in report-only mode, because it can break scripts.
- **Drop legacy and revealing headers** such as X-Powered-By and detailed Server banners.
- **Configure headers where your app is served:** the hosting platform, a CDN, framework config or Supabase Edge Functions for API responses.
- **Test after every deployment** with automated checks, not just once.

## Why Headers Matter for AI-Built Apps

Security headers do not fix vulnerable code, but they limit how far certain attacks get. A strict transport policy prevents users being downgraded to unencrypted connections on hostile Wi-Fi. A nosniff header stops browsers from executing an uploaded file as a script because it "looks like" JavaScript. A tight referrer policy keeps reset tokens and private IDs in URLs from leaking to third-party sites. A frame policy blocks clickjacking. A permissions policy ensures that a compromised third-party script cannot quietly ask for the microphone.

The OWASP HTTP Security Response Headers Cheat Sheet and the OWASP Secure Headers Project collect current recommendations for each header. The values below follow those recommendations, adjusted for typical founder apps.

## The Checklist at a Glance

| Header | Recommended starting value | Protects against |
| --- | --- | --- |
| Strict-Transport-Security | `max-age=31536000; includeSubDomains` after a staged rollout | Downgrade to HTTP, cookie theft on insecure networks |
| X-Content-Type-Options | `nosniff` | Browsers executing files with the wrong type |
| Referrer-Policy | `strict-origin-when-cross-origin` or stricter | Leaking full URLs and tokens to other sites |
| Content-Security-Policy | `frame-ancestors 'self'` at minimum, fuller policy over time | Clickjacking, script injection impact |
| X-Frame-Options | `DENY` or `SAMEORIGIN` for older browsers | Clickjacking |
| Permissions-Policy | Disable features you do not use, such as `camera=(), microphone=(), geolocation=()` | Scripts abusing powerful browser features |
| Cross-Origin-Opener-Policy | `same-origin` where compatible | Cross-window attacks from pages you open |

## Strict-Transport-Security (HSTS)

HSTS tells browsers to use HTTPS for your domain for a set period, even if a user types `http://` or clicks an old link. MDN's documentation describes the `max-age`, `includeSubDomains` and `preload` directives.

The danger is locking yourself out. If any subdomain cannot serve HTTPS, such as an old marketing tool on `go.yourdomain.com` or a mail service's tracking domain, `includeSubDomains` breaks it for every browser that has seen the header, for as long as max-age lasts.

The HSTS preload site recommends ramping up in stages: start with five minutes, then one week, then one month, fixing problems and waiting a full stage before moving on. Only then move to a long max-age. Preloading, which builds your domain into browsers' HTTPS-only list, requires a max-age of at least 31,536,000 seconds, which is one year, plus `includeSubDomains` and `preload`. Removal from the preload list is slow, so preload only once you are certain every subdomain will always support HTTPS.

For a founder with a single app on one domain, a staged rollout to one year without preload is a solid default.

## X-Content-Type-Options

Set `X-Content-Type-Options: nosniff` on all responses. It tells browsers to trust the declared content type rather than guessing. This matters most for apps that serve user uploads: without it, an uploaded text file containing script could be interpreted as executable content in some situations. Make sure your server sends correct `Content-Type` headers too, because nosniff makes browsers strict about them.

## Referrer-Policy

When a user clicks a link from your app to another site, the browser can send the URL they came from. If your URLs contain tokens, invite codes, search queries or record IDs, that information leaks to the other site's logs and analytics.

`strict-origin-when-cross-origin` sends only your domain name to other sites, and only over HTTPS, while keeping full URLs for navigation within your own site. For apps with sensitive URLs, `no-referrer` or `same-origin` is stricter. Either way, avoid putting secrets in URLs at all; the header is a safety net, not the fix.

## Frame Protection

Clickjacking tricks users into clicking buttons in your app while it is hidden inside another page. The modern control is the `frame-ancestors` directive of Content-Security-Policy, set to `'self'` or `'none'`. Add `X-Frame-Options: DENY` or `SAMEORIGIN` for older browsers. If your product must be embedded, for example as a widget on customers' sites, list the allowed origins explicitly in `frame-ancestors` and keep sensitive pages, such as account settings, non-frameable.

## Content-Security-Policy

CSP controls which scripts, styles, images and connections a page may load. A good policy significantly reduces the impact of cross-site scripting. It is also the header most likely to break an AI-built app, because generated code often loads scripts from several CDNs, uses inline scripts and calls many APIs.

Roll it out in steps:

1. Start with `Content-Security-Policy-Report-Only` and a reporting endpoint, so violations are logged but nothing is blocked.
2. Collect reports for a week of real usage and adjust the policy to cover legitimate sources.
3. Switch to enforcing mode for the parts you are confident about, starting with `frame-ancestors`, `object-src 'none'` and `base-uri 'self'`.
4. Tighten script sources over time, moving towards nonces or hashes instead of broad domain allowlists.

## Permissions-Policy

Browsers expose powerful features: camera, microphone, geolocation, payment, USB and more. MDN describes Permissions-Policy as the header that controls which of these features your pages and embedded frames may use. If your app never uses the camera, say so: `camera=()`. If only your own pages use geolocation, `geolocation=(self)`. This limits what a compromised third-party script or a malicious iframe can request from your users.

## Cross-Origin Isolation Headers

`Cross-Origin-Opener-Policy: same-origin` prevents pages you open, or pages that open you, from keeping a reference to your window. It protects against some cross-window attacks and is compatible with most apps. Be careful with flows that rely on popups communicating with your page, such as some OAuth and payment popups; test them, and use `same-origin-allow-popups` where needed.

`Cross-Origin-Embedder-Policy` and `Cross-Origin-Resource-Policy` are needed for advanced features and stricter isolation. Most founder apps can leave them for later.

## Headers to Remove or Avoid

- **X-Powered-By and verbose Server headers** reveal frameworks and versions, which helps attackers pick known exploits. The OWASP cheat sheet recommends removing them.
- **X-XSS-Protection** belongs to an old browser filter that modern browsers have removed. OWASP's guidance is not to rely on it; a proper CSP is the replacement.
- **Public-Key-Pins** is deprecated and dangerous; do not use it.

## Cookie Attributes Belong on the Checklist Too

The OWASP cheat sheet lists `Set-Cookie` among the security-relevant response headers, and for good reason: session cookies are what attackers want. Every cookie that carries a session or authentication state should have three attributes. `Secure` ensures it is only sent over HTTPS. `HttpOnly` stops JavaScript from reading it, which limits the damage of a script injection. `SameSite=Lax` or `Strict` reduces cross-site request forgery by keeping the cookie off most requests started from other sites.

Many AI-built apps store sessions in local storage instead of cookies, which avoids some of these questions but exposes tokens to any script on the page. If you use cookies, for example with Supabase's server-side auth helpers in Next.js, check the attributes in the browser's storage panel. If you use local storage, a strict Content-Security-Policy becomes even more important.

## Cache-Control for Private Responses

Security headers are not only about browsers attacking you; they are also about caches remembering too much. Pages and API responses that contain personal data should tell browsers and intermediate caches not to store them, or to store them only privately. `Cache-Control: no-store` on account pages, invoices and API responses with personal data prevents a shared computer's browser cache, or a misconfigured CDN, from serving one user's data to another.

Static assets such as JavaScript bundles, fonts and images are the opposite case: they should be cached aggressively with long max-age values and versioned file names. The mistake to avoid is a single global rule that either caches everything, including private API responses, or caches nothing, which makes the app slow.

## Headers for Embedded Widgets and Public APIs

If your product offers an embeddable widget or a public API, the right headers differ from your main app. The widget's frame needs `frame-ancestors` listing customer domains, often loaded from your database per customer. Public API endpoints need deliberate CORS headers that allow only intended origins and never reflect arbitrary origins with credentials. Keep these exceptions narrow and separate, so a relaxed rule for the widget does not quietly apply to your admin pages.

## Where to Configure Headers

| Where your app runs | Where to set headers |
| --- | --- |
| Lovable hosting or similar managed hosting | Check the platform's custom headers settings, or put a CDN such as Cloudflare in front |
| Vercel with Next.js | `headers()` in `next.config.js` or `vercel.json` |
| Netlify | `_headers` file or `netlify.toml` |
| Cloudflare in front of any host | Transform Rules or response header modification |
| Supabase Edge Functions serving APIs | Add headers to each `Response` in a shared helper |
| Self-hosted Nginx or Caddy | Server configuration for all locations |

API responses need headers too, particularly `nosniff`, `Cache-Control` for private data and correct `Content-Type`. Put them in one helper so every function uses the same set.

## Testing Your Headers

- Inspect responses in the browser's network tab for your main pages, API calls and uploaded files.
- Use an automated header scanner against production and staging after every deployment, or add a small test that fetches key URLs and asserts header values.
- Click through login, payment, OAuth and embedded flows after changing CSP or COOP.
- Check subdomains before increasing HSTS max-age.

## Common Mistakes With Security Headers

- No headers at all, because the AI never added them and the host does not set them.
- HSTS with includeSubDomains and preload added on day one, breaking a forgotten subdomain.
- CSP copied from a template that blocks the app's own scripts, then removed entirely in frustration.
- Headers set on the frontend host but not on API responses.
- Frameworks advertising their version in X-Powered-By.

## How LaunchStudio Helps

In a Launch Ready project, we configure security headers for your frontend and APIs, roll out HSTS in stages, introduce CSP in report-only mode and tighten it based on real traffic, and add automated header checks to your deployment. Your Lovable, Bolt or v0 interface keeps working while your scanner report turns green.

Behind LaunchStudio is Manifera's team of 120+ engineers, with a European office at Herengracht 420 in Amsterdam and development at Manifera's centre on Pho Quang Street in Ho Chi Minh City. See [Manifera's custom software development](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call with LaunchStudio](https://launchstudio.eu/en/).

## Example Scenario

### An AI-Native Founder in Action: The Red Scanner Report Before a Tender

*Illustrative scenario: a composite of issues LaunchStudio commonly finds in projects like this, not a specific client.*

A founder in 's-Hertogenbosch built a volunteer scheduling platform for municipalities with Lovable. A municipality's procurement team runs an automated scan and sends back a report full of missing headers, asking for a response before the tender deadline.

The review finds no security headers on the app or its Edge Function APIs, invite tokens in URLs sent to external sites through the referrer, a framework version in response headers and an old marketing subdomain without HTTPS.

The fix puts Cloudflare in front of the app with response header rules, adds a shared header helper to all Edge Functions, sets a strict referrer policy and moves invite tokens out of query strings, migrates the marketing subdomain to HTTPS and starts HSTS at a short max-age, planned to reach one year over two months. CSP starts in report-only mode.

**Result:** the scan comes back clean apart from the planned CSP tightening, which the founder can explain with a timeline.

**Cost & Timeline:** within the Launch Ready range (from €800 to €3,500, fixed price), typically a few days of work plus the staged HSTS rollout.

## Frequently Asked Questions

### (Scenario: a first security scan) Which security headers should every app have?

Start with Strict-Transport-Security, X-Content-Type-Options set to nosniff, a Referrer-Policy such as strict-origin-when-cross-origin, frame protection through CSP frame-ancestors or X-Frame-Options and a Permissions-Policy that disables unused features.

### (Scenario: considering HSTS preload) What are the HSTS preload requirements?

A max-age of at least 31,536,000 seconds, the includeSubDomains directive and the preload directive. Roll out in stages first, because removal from the preload list is slow and every subdomain must support HTTPS.

### (Scenario: CSP broke the app) How do I add Content-Security-Policy without breaking things?

Start in report-only mode, collect violation reports from real usage, adjust the policy, then enforce the safest directives first and tighten script sources over time.

### (Scenario: enterprise security questionnaires) How does Manifera handle security headers for clients?

Manifera's engineers configure headers centrally, roll out HSTS and CSP in stages, cover APIs as well as pages and check headers automatically on each deployment. LaunchStudio applies the same approach to AI-built apps.

### (Scenario: an older checklist) Should I still set X-XSS-Protection?

OWASP's guidance is not to rely on it, because modern browsers removed the filter it controlled. Use a proper Content-Security-Policy instead.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Which security headers should every app have?",
      "acceptedAnswer": { "@type": "Answer", "text": "HSTS, nosniff, Referrer-Policy, frame protection and Permissions-Policy." }
    },
    {
      "@type": "Question",
      "name": "What are the HSTS preload requirements?",
      "acceptedAnswer": { "@type": "Answer", "text": "max-age of at least one year, includeSubDomains and preload, after a staged rollout." }
    },
    {
      "@type": "Question",
      "name": "How do I add Content-Security-Policy without breaking things?",
      "acceptedAnswer": { "@type": "Answer", "text": "Use report-only mode first, adjust from real reports, then enforce gradually." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera handle security headers for clients?",
      "acceptedAnswer": { "@type": "Answer", "text": "Central configuration, staged HSTS and CSP, API coverage and automated checks." }
    },
    {
      "@type": "Question",
      "name": "Should I still set X-XSS-Protection?",
      "acceptedAnswer": { "@type": "Answer", "text": "No, rely on Content-Security-Policy instead." }
    }
  ]
}
</script>
