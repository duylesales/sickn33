---
Title: "Clickjacking Protection for SaaS: frame-ancestors, X-Frame-Options and Safe Embeds"
Keywords: clickjacking protection for saas, frame-ancestors csp, x-frame-options header, clickjacking ai-built app, embeddable widget security, LaunchStudio, Manifera
Buyer Stage: Awareness
Target Persona: AI-Native Founder (Non-Technical)
---

# Clickjacking Protection for SaaS: frame-ancestors, X-Frame-Options and Safe Embeds

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Clickjacking Protection for SaaS: frame-ancestors, X-Frame-Options and Safe Embeds",
  "description": "How to add clickjacking protection to a SaaS built with Lovable, Bolt, v0 or Cursor: what clickjacking is, why AI-built apps are usually unprotected, how the CSP frame-ancestors directive and X-Frame-Options header work, where to set them on common hosts, how to allow legitimate embeds safely and how to test your protection.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-02-08",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/clickjacking-protection-saas" },
  "citation": [
    { "@type": "CreativeWork", "name": "OWASP Cheat Sheet Series: Clickjacking Defense", "url": "https://cheatsheetseries.owasp.org/cheatsheets/Clickjacking_Defense_Cheat_Sheet.html" },
    { "@type": "CreativeWork", "name": "OWASP Community: Clickjacking", "url": "https://community.owasp.org/attacks/Clickjacking" },
    { "@type": "CreativeWork", "name": "MDN Web Docs: CSP frame-ancestors", "url": "https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/frame-ancestors" },
    { "@type": "CreativeWork", "name": "MDN Web Docs: X-Frame-Options", "url": "https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Frame-Options" },
    { "@type": "CreativeWork", "name": "OWASP Cheat Sheet Series: HTTP Headers", "url": "https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html" }
  ]
}
</script>

Clickjacking protection for SaaS is one of those security measures that takes ten minutes to add and is missing from almost every AI-built app we review. Clickjacking means another website loads your app invisibly in a frame and tricks a logged-in user into clicking buttons they cannot see: "Delete account", "Approve payment", "Make this document public". The user thinks they are clicking a harmless button on the attacker's page. Your app receives a legitimate click from an authenticated user.

This guide explains how clickjacking works, how to block it with the `frame-ancestors` directive and the `X-Frame-Options` header, where to configure them on the hosts AI-built apps typically use and how to support legitimate embeds without opening the door.

## Key Takeaways

- **Clickjacking abuses your users' logged-in sessions** by hiding your app inside a frame on another site.
- **The fix is a response header**: CSP `frame-ancestors` and, for older browsers, `X-Frame-Options`.
- **Headers must be set by your server or host.** The `frame-ancestors` directive does not work in a meta tag.
- **Deny framing by default**, and allow specific origins only for pages designed to be embedded.
- **Embeddable widgets need their own design**, separate from your logged-in app.
- **Test with a simple HTML page** that tries to frame your app.

## How Clickjacking Works

The OWASP description of clickjacking explains the technique: an attacker's page loads the target site in an iframe, makes it transparent or hides it under decoy content and positions a sensitive button exactly where the user is likely to click. Because the user is logged into the target site, the click is performed with their session.

Variations include tricking users into typing into hidden fields, dragging content or performing several clicks in a sequence, such as "click here, then here to claim your prize". Modern browsers' cookie defaults, such as `SameSite=Lax`, make some cross-site framing scenarios harder when sessions rely on cookies, but they do not protect apps that store sessions in local storage, which many Supabase single-page apps do. Inside a frame, a single-page app with a token in local storage is fully logged in.

## Why AI-Built Apps Are Usually Unprotected

Clickjacking protection is not a feature anyone asks for in a prompt. Lovable, Bolt and v0 generate the application; security headers are part of hosting configuration that often does not exist in the generated project. Some hosts add protective headers by default, many do not, and few founders check. In our reviews, missing framing protection is one of the most common findings, usually alongside other missing security headers.

## Which Pages Are Most at Risk?

Every page of a logged-in app can be framed if no protection exists, but some pages make far more attractive targets. When prioritising, look for pages where a single click or a short sequence of clicks causes something consequential:

- **Account and security settings**: changing email addresses, disabling two-factor authentication, generating API keys.
- **Billing and payouts**: changing bank details, upgrading plans, confirming purchases.
- **Sharing and permissions**: making a document public, inviting users, granting admin rights.
- **Data operations**: exports, bulk deletes, integrations that send data elsewhere.
- **OAuth consent screens** if your app acts as an identity provider for other apps.

AI-generated apps often make these actions especially easy, because the default design pattern is a single "Save" or "Confirm" button without re-authentication. Pages that accept URL parameters to pre-fill fields increase the risk further, because the attacker can prepare the form and only needs the final click.

## The Two Headers That Stop It

**CSP `frame-ancestors`** is part of Content Security Policy. MDN's documentation explains that it specifies which parents may embed a page in a frame. Common values:

| Value | Meaning |
| --- | --- |
| `frame-ancestors 'none'` | No site may frame the page, including your own |
| `frame-ancestors 'self'` | Only pages on the same origin may frame it |
| `frame-ancestors 'self' https://partner.example` | Your origin and one listed partner may frame it |

**`X-Frame-Options`** is the older header. MDN documents its values `DENY` and `SAMEORIGIN`. The `ALLOW-FROM` value is obsolete and not supported by modern browsers, so it cannot be used to allow specific partners.

The OWASP Clickjacking Defense Cheat Sheet recommends using `frame-ancestors` as the primary defence and adding `X-Frame-Options` for older browsers. Where both are present, modern browsers give `frame-ancestors` precedence.

For most SaaS apps, the right starting point is:

```
Content-Security-Policy: frame-ancestors 'none'
X-Frame-Options: DENY
```

Use `'self'` and `SAMEORIGIN` instead if your own app legitimately frames its own pages.

## Where to Set the Headers

Headers must be sent with the HTTP response of your HTML pages. MDN notes that `frame-ancestors` is not supported in a `<meta>` element, so adding a meta tag through an AI prompt does not help. Where you configure headers depends on hosting:

- **Netlify:** a `_headers` file in the publish directory or header rules in `netlify.toml`.
- **Vercel:** `headers` in `vercel.json`, or in `next.config.js` for Next.js apps.
- **Cloudflare in front of any host:** response header transform rules.
- **Your own server or container:** middleware in your web server or framework.
- **Platform hosting with limited control:** check whether custom response headers are supported; if not, consider putting a CDN with header rules in front, or moving to a host that allows them.

Apply the headers to all HTML routes, including login, settings, billing and admin pages. API responses that return JSON are not framed in the same way, but setting a restrictive policy globally does no harm.

## Allowing Legitimate Embeds

Some products need to be embedded: a booking widget on customers' websites, a dashboard inside a partner's portal or a form on a WordPress site. Blanket denial breaks these features. The solution is to separate embeddable surfaces from your main app.

1. **Create dedicated embed routes**, such as `/embed/booking/:widgetId`, designed for framing. They should show only what the widget needs and avoid sensitive actions that use the user's account session.
2. **Allow framing only on those routes**, with `frame-ancestors` listing the customer's verified domains, which you can store per widget and set dynamically.
3. **Keep the main app denied.** Login, account settings and admin pages should never be framable.
4. **Require explicit confirmation** inside the widget for anything consequential, such as completing a payment in a new window or a provider's hosted checkout.

If a partner needs a logged-in experience inside their portal, consider opening your app in a new window or using a proper integration with a separate authentication flow rather than framing your full app.

## Beyond Headers: Defence in Depth

Headers are the main defence, but sensitive actions deserve extra protection anyway:

- **Re-authentication or confirmation** for destructive or financial actions, such as typing the account name to delete it.
- **Clear confirmation dialogs** that require deliberate input rather than a single click.
- **Cookie attributes** like `SameSite` for cookie-based sessions.
- **A complete Content Security Policy**, which also helps against cross-site scripting.

Older JavaScript "frame busting" scripts that try to break out of frames are unreliable and are not recommended as the main defence by OWASP.

## Testing Your Protection

Create a simple HTML file on your computer:

```
<iframe src="https://app.yourdomain.com/settings" width="800" height="600"></iframe>
```

Open it in a browser. With protection in place, the frame stays empty and the browser console reports that framing was refused. Test several routes, including the login page and an embed route if you have one. Check response headers with your browser's network tab or a command-line tool, and include them in your automated tests so a hosting change does not silently remove them.

Online header scanners can also report missing security headers. They are useful as a quick check, but test your own critical routes directly.

## Other Security Headers Worth Adding at the Same Time

While configuring framing protection, add the other basic headers recommended in the OWASP HTTP Headers Cheat Sheet:

- `Strict-Transport-Security` to force HTTPS.
- `X-Content-Type-Options: nosniff` to stop content type guessing.
- `Referrer-Policy` to limit what URLs leak to other sites.
- `Permissions-Policy` to disable browser features you do not use, such as camera or geolocation.
- A `Content-Security-Policy` that restricts scripts, styles and connections, built carefully and tested.

Together these take an hour or two to configure and test, and they close several common audit findings at once.

## A Worked Example: The One-Click Data Export

A CRM-style SaaS had a "Export all contacts" button on its settings page that immediately emailed a CSV to an address entered in a field next to it. The settings page could be framed by any site. A proof of concept framed the page invisibly, pre-filled the email field through a URL parameter the page supported and placed the export button under a "Play video" button on a decoy page. One click by a logged-in admin sent the whole contact list to the attacker's address.

The fix: `frame-ancestors 'none'` and `X-Frame-Options: DENY` on all app routes, removal of URL parameters that pre-fill sensitive fields and a confirmation step requiring the admin to re-enter their password for exports to an external address.

## A Five-Minute Checklist

1. Open your app's login page and settings page in the browser's network tab and check for `Content-Security-Policy` with `frame-ancestors` and for `X-Frame-Options`.
2. Try the iframe test page against three routes, including one deep inside the app.
3. List every feature that is meant to be embedded, and confirm each has its own route and allowed origins.
4. Check that no sensitive form can be pre-filled through URL parameters.
5. Add a header check to your automated tests or deployment checklist.

## Common Mistakes With Clickjacking Protection

- Adding `frame-ancestors` in a meta tag, where browsers ignore it.
- Using `X-Frame-Options: ALLOW-FROM`, which modern browsers do not support.
- Setting headers on the homepage but not on app routes served by a different service.
- Allowing `*` in `frame-ancestors` to make an embed work.
- Embedding the full logged-in app inside partners' sites instead of a dedicated widget.
- Forgetting staging and preview deployments, which often share production login and data.
- Relying on a JavaScript frame-busting snippet generated by an AI tool instead of headers.

## How LaunchStudio Helps

In a Launch Ready project, we configure clickjacking protection and the other essential security headers on your host, separate embeddable widgets from your main app with per-customer allowed origins, add confirmation for sensitive actions and include header checks in automated tests. It is often one of the quickest security wins in a review.

LaunchStudio is backed by Manifera's 120+ engineers, who implement security controls for business applications in regulated sectors. Meet us at Herengracht 420 in Amsterdam, or at Manifera's offices on Tras Street in Singapore and Pho Quang Street in Ho Chi Minh City. See [Manifera's portfolio](https://www.manifera.com/portfolio/) or [plan a 15-minute call](https://launchstudio.eu/en/).

## Real example

### An AI-Native Founder in Action: A Booking Widget That Exposed the Whole App

Mirjam Stegeman built a booking platform for beauty salons around Leiden and Alphen aan den Rijn in Lovable. Salons embed a booking widget on their own websites, and salon owners manage everything in the main app. To make the widget work, an AI prompt had removed all framing restrictions. A security-minded salon owner's web developer noticed that the entire app, including the owner dashboard with client details and the payout settings page, could be framed by any website.

LaunchStudio confirmed that the app sent no framing headers at all, and that the widget was simply the main booking page loaded in an iframe, sharing the owner's session when an owner tested it on their own site. The payout settings page changed the bank account with one click on "Save" after pre-filling fields from URL parameters.

The team created dedicated embed routes for the widget with minimal data, set `frame-ancestors` per salon based on the salon's verified website domains and denied framing for every other route with both headers. URL pre-filling of sensitive fields was removed, and changing payout details now requires password confirmation and sends an email notification. Header checks were added to the release tests.

**Result:** Widgets work on all salon websites, the main app can no longer be framed and the salon owner's developer signed off on the changes after testing them with his own proof of concept.

> *"I had turned off a protection to make the widget work without knowing what it was. Now the widget works and the rest of the app is locked down."*
> - **Mirjam Stegeman, Founder, SalonAgenda (Leiden)**

**Cost & Timeline:** €1,400 Launch Ready project, completed in 4 working days.

## Frequently Asked Questions

### What is clickjacking?

Clickjacking is an attack where another website loads your app invisibly in a frame and tricks logged-in users into clicking buttons they cannot see, performing actions with their session.

### How do I protect my app from clickjacking?

Send the Content-Security-Policy frame-ancestors directive, usually 'none' or 'self', and X-Frame-Options DENY or SAMEORIGIN for older browsers, on all HTML responses.

### Can I set frame-ancestors in a meta tag?

No. Browsers ignore frame-ancestors in meta elements. It must be sent as an HTTP response header by your server, host or CDN.

### How does Manifera handle security headers in client projects?

Manifera's engineers configure security headers as part of the deployment setup and verify them in automated tests for every release. LaunchStudio applies the same practice to AI-built apps.

### Do security headers affect SEO?

Not as a direct ranking factor, but CEO Herre Roelevink notes that security incidents and browser warnings damage trust and reputation, which search engines and AI assistants reflect when people research your product.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is clickjacking?",
      "acceptedAnswer": { "@type": "Answer", "text": "Tricking logged-in users into clicking hidden buttons of your app inside a frame." }
    },
    {
      "@type": "Question",
      "name": "How do I protect my app from clickjacking?",
      "acceptedAnswer": { "@type": "Answer", "text": "Use CSP frame-ancestors plus X-Frame-Options on all HTML responses." }
    },
    {
      "@type": "Question",
      "name": "Can I set frame-ancestors in a meta tag?",
      "acceptedAnswer": { "@type": "Answer", "text": "No, it must be an HTTP response header." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera handle security headers in client projects?",
      "acceptedAnswer": { "@type": "Answer", "text": "Configured in deployment and verified in automated tests." }
    },
    {
      "@type": "Question",
      "name": "Do security headers affect SEO?",
      "acceptedAnswer": { "@type": "Answer", "text": "Not directly, but they protect the trust and reputation search reflects." }
    }
  ]
}
</script>