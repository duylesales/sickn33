---
Title: "CSRF Protection for AI-Built Apps: Cookies, SameSite and State-Changing Requests"
Keywords: csrf protection for ai-built apps, csrf protection ai built apps, samesite cookie csrf, csrf token react api, fetch metadata headers, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: Technical Solo Founder / Indie Hacker
---

# CSRF Protection for AI-Built Apps: Cookies, SameSite and State-Changing Requests

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "CSRF Protection for AI-Built Apps: Cookies, SameSite and State-Changing Requests",
  "description": "A clear guide to cross-site request forgery for founders building with Lovable, Bolt and Cursor: when CSRF applies and when it does not, how cookie-based sessions change the picture, what SameSite does and does not protect, side effects on GET requests, CORS mistakes that reopen the door, tokens and Fetch Metadata checks, and how to test your own app.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-07",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/csrf-protection-ai-built-apps" },
  "citation": [
    { "@type": "CreativeWork", "name": "OWASP Cheat Sheet Series: Cross-Site Request Forgery Prevention", "url": "https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html" },
    { "@type": "CreativeWork", "name": "MDN: Set-Cookie SameSite attribute", "url": "https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Set-Cookie" },
    { "@type": "CreativeWork", "name": "web.dev: Protect your resources from web attacks with Fetch Metadata", "url": "https://web.dev/articles/fetch-metadata" }
  ]
}
</script>

Cross-site request forgery sounds like an old problem. It is the attack where a malicious website makes a visitor's browser send a request to your app, using the visitor's own logged-in session, to do something they never intended: change their email address, delete a record, transfer credits. Many modern apps are not vulnerable because of how they handle sessions. Many AI-built apps are, because their architecture changed halfway through development without anyone noticing. CSRF protection for AI-built apps is mostly about knowing which situation you are in.

This guide explains when CSRF applies, which common patterns in Lovable, Bolt and Cursor projects create it and how to close the gap without making your app harder to use.

## How CSRF Works in One Paragraph

Browsers automatically attach cookies to requests for the site that set them. If your app identifies users by a session cookie, then any request to your app from the user's browser carries that cookie, even if the request was triggered by another website. An attacker's page can contain a hidden form that submits to `https://yourapp.nl/api/account/email` or a script that sends a request there. If your server accepts the request because the cookie is valid, the attacker has acted as your user. The OWASP Cross-Site Request Forgery Prevention Cheat Sheet describes the attack and its defences in detail.

The key condition is **automatic credentials**. Without a cookie, or other credential that the browser attaches on its own, there is no CSRF.

## When Your App Is Probably Not Vulnerable

Many Lovable and Bolt apps use the Supabase JavaScript client in the browser. In the common setup, the client stores the session in the browser and sends the access token in an `Authorization` header on each request. Browsers never attach that header automatically to requests from another site. An attacker's page cannot read the token, thanks to the same-origin policy, so it cannot forge an authenticated request.

In that architecture, CSRF is not the main threat. Cross-site scripting is: a script running inside your own origin can read the token. That is why XSS prevention matters so much for token-based apps.

## When Your App Probably Is Vulnerable

The picture changes as soon as authentication moves to cookies, which happens more often than founders expect:

- **Server rendering.** Moving to a framework with server-side rendering, such as Next.js or TanStack Start, often means storing the session in cookies so the server knows who is visiting. Supabase's server-side helpers commonly work this way.
- **Custom backends.** A small Express or Fastify API added to handle payments or exports, using a session cookie for convenience.
- **Third-party auth libraries** that set an HTTP-only session cookie, which is good against XSS, and then accept cookie-authenticated requests to every endpoint.
- **Admin tools** built on a separate stack with cookie sessions.

HTTP-only cookies are a sensible choice for protecting sessions from scripts. They simply bring CSRF back into scope, and the defences must come with them.

## What SameSite Does, and What It Does Not

The `SameSite` attribute on cookies tells browsers when to send a cookie with cross-site requests. MDN's documentation on `Set-Cookie` explains the three values:

- **Strict**: the cookie is sent only for requests originating from your own site. Strong against CSRF, but users following a link from an email or another site arrive logged out.
- **Lax**: the cookie is sent for top-level navigations with safe methods such as GET, but not for cross-site POST requests or background requests from other sites. A good default.
- **None**: the cookie is sent with all requests, including cross-site, and must be marked `Secure`. Needed for some embedded or cross-site scenarios, and the riskiest for CSRF.

Modern browsers apply Lax-like behaviour to cookies that have no `SameSite` attribute in many cases, but behaviour has differed between browsers and over time. Set the attribute explicitly.

SameSite is a strong layer, but not a complete defence on its own:

- **"Site" is broader than "origin".** Subdomains of the same registrable domain count as same-site. If `blog.yourapp.nl` or a customer-content subdomain can be compromised, it can send same-site requests to `app.yourapp.nl`.
- **GET requests with side effects** are allowed with Lax cookies on top-level navigation. A link that deletes something when visited is still exploitable.
- **`SameSite=None` cookies**, set to make an embed or a cross-domain flow work, remove the protection entirely for that cookie.

OWASP therefore recommends SameSite as defence in depth, alongside a primary defence.

## The GET Request Trap

AI-generated code frequently uses GET requests for actions because they are simple: `/api/unsubscribe?id=42`, `/api/approve?order=91`, `/admin/delete-user?id=17`. GET requests should be safe: they read data and change nothing. If a GET request changes state, any link, image tag or redirect can trigger it, and Lax cookies are sent with top-level navigations.

Search your codebase for routes that change data on GET. Convert them to POST, PUT, PATCH or DELETE. For email links that need one-click actions, such as unsubscribe, use a link that leads to a confirmation page with a button, or a signed, single-purpose token in the URL that does not rely on the session at all.

## CORS Mistakes That Reopen the Door

Cross-Origin Resource Sharing controls whether scripts on other origins can read responses from your API. A frequent AI-generated "fix" for CORS errors is to reflect the request's `Origin` header back in `Access-Control-Allow-Origin` and set `Access-Control-Allow-Credentials: true`. That configuration allows any website to make credentialed requests to your API and read the results, which is worse than CSRF because the attacker can also read data.

Rules:

- Allow only your own origins, listed explicitly per environment.
- Never combine wildcard or reflected origins with credentials.
- Keep CORS configuration in one place so it is reviewed rather than patched per endpoint.

## Primary Defences

### Synchroniser or Double-Submit Tokens

The classic defence is a CSRF token: a random value tied to the user's session that must be sent with every state-changing request, in a header or form field. Because the attacker's site cannot read it, it cannot include it. Many frameworks have built-in support; OWASP's cheat sheet describes the synchroniser token pattern and the signed double-submit cookie pattern.

For single-page apps, a common approach is: the server sets a CSRF token cookie readable by your own scripts, and your fetch wrapper copies it into a custom header on every POST, PUT, PATCH and DELETE. The server compares header and session value.

### Custom Request Headers

Browsers do not let a cross-site form submission add custom headers, and cross-site scripts can only add them after a CORS preflight that your server can refuse. Requiring a custom header such as `X-Requested-With` on API requests, together with a strict CORS policy, is a lightweight defence for JSON APIs called by your own frontend. It works best combined with other layers.

### Fetch Metadata

Modern browsers send `Sec-Fetch-Site` and related headers that tell the server whether a request is same-origin, same-site or cross-site, as web.dev's guide to Fetch Metadata explains. A small middleware can reject cross-site state-changing requests, while still allowing top-level navigations that users make by clicking links. This is an effective, low-effort layer for APIs that only your own frontend should call.

### Re-Authentication for Sensitive Actions

For actions such as changing email, password, payout details or deleting the account, ask for the current password or a fresh login. Even a successful forgery then fails at the confirmation step.

## Login CSRF

A less familiar variant: the attacker logs the victim into the attacker's own account. The victim then enters personal data, payment details or uploads documents into an account the attacker controls. Protect login and sign-up forms with the same CSRF measures as other forms, and show clearly which account a user is logged into.

## Logout and Other Small Actions

Developers often dismiss small state changes as harmless. A forged logout is annoying rather than dangerous, but a forged "add item to cart", "accept invitation" or "connect integration" request can have real consequences. Invitation acceptance deserves particular attention: if a forged request can make a victim join an attacker's team workspace, data the victim later creates may land in the attacker's workspace. Apply the same protection to every state-changing endpoint rather than deciding case by case which ones matter.

## Webhooks and Machine Endpoints

Endpoints called by other servers, such as payment webhooks, do not use browser cookies and should be protected differently: by verifying signatures. Make sure your CSRF middleware does not block them, and equally, that they do not accept cookie sessions.

## How to Test Your App

1. **Map your authentication.** Does the browser send the session as a cookie, a header or both? Check in developer tools.
2. **List state-changing endpoints.** Include server functions and API routes, not only form handlers.
3. **Check methods.** Any GET that changes data is a finding.
4. **Check cookie attributes.** `HttpOnly`, `Secure` and `SameSite` should be set explicitly.
5. **Check CORS.** Send a request with a fake `Origin` header and see what comes back.
6. **Build a test page** on another domain with a form that posts to a harmless state-changing endpoint, such as updating a display name. Log in to your app, visit the test page and see whether the change happens.
7. **Repeat after architectural changes**, especially when moving to server rendering.

## A Summary Table

| Your setup | CSRF risk | Main defences |
| --- | --- | --- |
| Token in Authorization header, no cookies | Low | Focus on XSS prevention |
| Cookie session, JSON API, own frontend only | Medium | SameSite Lax, Fetch Metadata, custom header, CSRF token |
| Cookie session with HTML form posts | High without tokens | CSRF tokens, SameSite, POST for changes |
| `SameSite=None` cookies for embeds | High | Tokens mandatory, reconsider architecture |
| GET endpoints that change data | High | Convert to non-GET, signed links for email actions |
| Reflected CORS origin with credentials | Critical | Strict origin allow-list |

## How LaunchStudio Helps

As part of a Launch Ready security review, we map how your app authenticates, list every state-changing endpoint, fix unsafe methods and CORS settings, add CSRF and Fetch Metadata protection where cookies are used and test it with real cross-site requests. When we migrate apps to server rendering, CSRF protection is part of the migration, not an afterthought.

LaunchStudio is powered by Manifera, a software development company with 11+ years of experience and a security culture shaped by CEO Herre Roelevink's background in cyber strategy. The team at Herengracht 420 in Amsterdam is your contact point; engineers at Manifera's development centre on Pho Quang Street in Ho Chi Minh City carry out the review. See the [technologies Manifera works with](https://www.manifera.com/about-us/manifera-technologies/) or [calculate your project](https://launchstudio.eu/#calculator).

## Real example

### An AI-Native Founder in Action: A Bike Shop Inventory App and a Forged Stock Transfer

Gijs Hoogland built an inventory and repair-order app for independent bike shops in Bolt, first as a single-page app with Supabase. When shops asked for a printable repair-ticket page and faster loading, he moved part of the app to a small Node backend with server-rendered pages and cookie-based sessions. The backend exposed endpoints such as `/api/stock/transfer` and `/api/repair/close`, and a convenient `/api/repair/approve?id=` link used in emails.

A shop owner who also did IT work for other businesses noticed that the approve link worked with a simple GET, and that the CORS configuration reflected any origin with credentials. He showed Gijs that a page on his own domain could read a logged-in shop's open repair orders and trigger stock transfers between branches.

LaunchStudio set the session cookie to `HttpOnly`, `Secure` and `SameSite=Lax`, replaced the reflected CORS policy with an explicit allow-list per environment and converted every state-changing GET to POST. Email approval links now point to a confirmation page and carry a signed, single-use token. The team added a CSRF token sent in a custom header by the frontend's fetch wrapper, a Fetch Metadata middleware rejecting cross-site state-changing requests, and re-authentication for changing payout and branch settings. A test page on a separate domain now runs in the test suite to confirm forged requests fail.

**Result:** Cross-site reads and forged transfers were blocked, verified by the same test the shop owner had used. Gijs added a short security page for shops describing the measures, which helped him sign a regional chain of seven stores.

> *"I moved to cookies because it made the app faster and the printable pages easier. Nobody told me that moving to cookies also meant moving into CSRF territory."*
> - **Gijs Hoogland, Founder, Fietsvoorraad (Deventer)**

**Cost & Timeline:** €1,700 Launch Ready project, completed in 5 working days.

## Frequently Asked Questions

### Does my Supabase-based Lovable app need CSRF protection?

If the browser sends the session only as an Authorization header, CSRF risk is low and XSS prevention matters more. If you use cookie-based sessions, for example after moving to server rendering, you need CSRF defences for state-changing requests.

### Is SameSite=Lax enough on its own?

It blocks most cross-site POST attacks, but not GET requests with side effects, attacks from compromised same-site subdomains or cookies set to `SameSite=None`. Use it as one layer together with tokens or Fetch Metadata checks.

### Why did my AI tool set Access-Control-Allow-Origin to the request origin?

Because it makes CORS errors disappear. Combined with credentials, it allows any website to make authenticated requests and read the response. Replace it with an explicit list of allowed origins.

### How does Manifera handle CSRF in enterprise applications?

Manifera's teams use framework-native CSRF protection, explicit cookie attributes and strict CORS policies, and include cross-site tests in security reviews. LaunchStudio applies the same checks to AI-built apps, scaled to their size.

### Could CSRF problems affect how search engines see my app?

Not directly, but search engine crawlers follow links, and GET links that change data can be triggered by crawlers just as easily as by attackers. CEO Herre Roelevink's rule of thumb: nothing a crawler or an AI agent can click should ever change data.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Does my Supabase-based Lovable app need CSRF protection?",
      "acceptedAnswer": { "@type": "Answer", "text": "Low risk with header tokens; needed once sessions use cookies." }
    },
    {
      "@type": "Question",
      "name": "Is SameSite=Lax enough on its own?",
      "acceptedAnswer": { "@type": "Answer", "text": "No; combine it with tokens or Fetch Metadata and avoid state-changing GET requests." }
    },
    {
      "@type": "Question",
      "name": "Why did my AI tool set Access-Control-Allow-Origin to the request origin?",
      "acceptedAnswer": { "@type": "Answer", "text": "To silence CORS errors; with credentials it is dangerous, so use an explicit allow-list." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera handle CSRF in enterprise applications?",
      "acceptedAnswer": { "@type": "Answer", "text": "With framework CSRF protection, explicit cookie attributes, strict CORS and cross-site tests." }
    },
    {
      "@type": "Question",
      "name": "Could CSRF problems affect how search engines see my app?",
      "acceptedAnswer": { "@type": "Answer", "text": "Crawlers follow links, so GET links must never change data." }
    }
  ]
}
</script>
