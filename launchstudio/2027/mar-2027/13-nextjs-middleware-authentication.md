---
Title: "Next.js Middleware Authentication: Why It Should Never Be Your Only Security Check"
Keywords: next.js middleware authentication, cve-2025-29927 middleware bypass, next.js proxy authentication, data access layer next.js, v0 next.js app security, LaunchStudio, Manifera
Buyer Stage: Awareness
Target Persona: AI-Native Founder (Non-Technical)
---

# Next.js Middleware Authentication: Why It Should Never Be Your Only Security Check

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Next.js Middleware Authentication: Why It Should Never Be Your Only Security Check",
  "description": "Why Next.js middleware authentication, now called Proxy, is a convenience rather than a security boundary: lessons from CVE-2025-29927, how AI tools like v0 and Cursor generate middleware-only protection, and how to add authorisation checks in a data access layer, Server Actions, Route Handlers and the database.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-03-07",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/nextjs-middleware-authentication" },
  "citation": [
    { "@type": "CreativeWork", "name": "Vercel: Postmortem on Next.js Middleware Bypass", "url": "https://vercel.com/blog/postmortem-on-next-js-middleware-bypass" },
    { "@type": "CreativeWork", "name": "NVD: CVE-2025-29927", "url": "https://nvd.nist.gov/vuln/detail/cve-2025-29927" },
    { "@type": "CreativeWork", "name": "GitHub Advisory: GHSA-f82v-jwr5-mffw", "url": "https://github.com/advisories/GHSA-f82v-jwr5-mffw" },
    { "@type": "CreativeWork", "name": "Next.js Docs: Authentication Guide", "url": "https://nextjs.org/docs/app/guides/authentication" },
    { "@type": "CreativeWork", "name": "Next.js Docs: proxy.js File Convention", "url": "https://nextjs.org/docs/app/api-reference/file-conventions/proxy" }
  ]
}
</script>

Next.js middleware authentication looks like the cleanest possible way to protect an app. One file at the root of the project checks whether the visitor has a session cookie, and if not, redirects them to the login page. Every route under `/dashboard` or `/admin` is covered at once. AI tools such as v0, Cursor and Bolt generate exactly this pattern when you ask them to "protect the dashboard", and it works in every demo.

In March 2025, a vulnerability showed how fragile that approach can be. CVE-2025-29927 allowed attackers to skip middleware entirely in affected Next.js versions by sending a single internal header. Applications that relied only on middleware for authorisation were exposed: protected pages rendered for anyone who knew the trick. The bug was patched quickly, but the lesson remains: middleware is a convenient first filter, not a security boundary.

This guide explains what happened, how the Next.js team now describes middleware, which they have renamed to Proxy, and how to structure authentication so that one bypass never exposes your customers' data.

## Key Takeaways

- **Middleware, now called Proxy, is not a security boundary on its own.** Vercel's postmortem states that they do not recommend middleware as the sole method of protecting routes.
- **CVE-2025-29927 bypassed middleware** in affected versions via the internal `x-middleware-subrequest` header. Patches shipped in Next.js 15.2.3 and 14.2.25, among others.
- **Check authorisation close to the data:** in a data access layer, Server Actions, Route Handlers and database policies.
- **Server Actions are public endpoints.** Every action must verify the user and their permissions itself.
- **Defence in depth:** if middleware fails, the page should still refuse to return data.
- **Keep Next.js updated** and subscribe to security advisories.

## What Happened With CVE-2025-29927

Next.js uses an internal header, `x-middleware-subrequest`, to detect recursion and prevent middleware from running in a loop. According to Vercel's postmortem, the vulnerability meant that an external request carrying this header could cause middleware to be skipped. The GitHub advisory and the NVD entry describe it as an authorisation bypass affecting applications that perform authorisation checks in middleware.

Vercel's timeline shows patches released on 17 and 18 March 2025, including Next.js 14.2.25 and 15.2.3, with backports for older lines. The postmortem also confirms that self-hosted applications using `next start` and the standalone output were affected, while platforms that filtered the header at the edge were protected. As a workaround for teams unable to upgrade, Vercel recommended stripping the header before requests reach Next.js.

Two aspects matter for founders. First, the bug was in the framework, not in anyone's application code. You could have written perfect middleware and still been exposed. Second, applications that also checked the session in their pages and data functions were not exposed in the same way, because those checks did not depend on middleware running.

## Middleware Is Now Called Proxy

The Next.js documentation now states that the middleware file convention is deprecated and has been renamed to Proxy, with a migration guide. The explanation given is that "middleware" was often confused with Express-style middleware, leading developers to treat it as a place for application logic it was never designed to own. The new name emphasises what it does: sit in front of your routes and rewrite, redirect or modify requests and responses, ideally as a last resort.

For older apps built with v0 or other AI tools, the file is probably still called `middleware.ts`. The rename itself is a small change. The more important change is in mindset: the Proxy layer handles routing concerns, and security decisions are made where data is accessed.

## Why AI Tools Default to Middleware-Only Protection

When you prompt "only logged-in users can see the dashboard", the simplest code that satisfies the demo is a middleware check on the session cookie with a matcher for `/dashboard/:path*`. The model does not know your data model or roles, so it protects URLs rather than data.

That creates three blind spots:

1. **Server Actions and Route Handlers.** A mutation like `deleteProject(id)` might be callable without visiting any protected page. If the action does not verify the user, middleware on the page does not help.
2. **Authorisation versus authentication.** Middleware typically checks that someone is logged in, not that they may see this specific record. User A can often load user B's project by changing an ID in the URL.
3. **Matcher gaps.** A new route added later under a different path, or an API route outside the matcher, is simply unprotected.

## The Recommended Structure: Check Close to the Data

The Next.js authentication guide recommends verifying sessions and authorisation where data is read and changed. A practical layered setup:

| Layer | What it does | What it must not do |
| --- | --- | --- |
| Proxy (middleware) | Optimistic redirects for logged-out users, locale handling, cheap checks on cookie presence | Be the only thing standing between attackers and data |
| Data access layer | Functions that read or write data, each verifying the session and permissions | Trust IDs from the client without checking ownership |
| Server Components | Call the data access layer; render only what it returns | Query the database directly without checks |
| Server Actions and Route Handlers | Verify session and permission at the start of every call | Assume they are only called from your own UI |
| Database | Row level security or equivalent constraints | Use a service role key for user requests |

### A Data Access Layer

Create a small module, for example `lib/data/projects.ts`, where every function begins by getting the current user from the session and then checks that the user may access the requested resource. Pages and actions call these functions instead of querying the database directly.

Benefits: authorisation logic lives in one place, it is easy to test, and adding a new page does not mean remembering to add a check. Mark the module server-only so it can never be imported into client code.

### Server Actions Are Public

Server Actions feel like function calls, but each one is exposed as an HTTP endpoint that can be invoked directly. The Next.js documentation describes using them for login and sign-up forms with validation on the server. Treat every action as a public API:

- Verify the session at the start.
- Validate all input, for example with a schema library.
- Check that the user may perform this action on this specific record.
- Return minimal error information.

### Database Policies as a Final Net

If you use Supabase or another Postgres backend, row level security policies make the database itself refuse to return rows that do not belong to the user. Combined with using the user's own token for queries rather than a service role key, this means a bug higher up results in an empty result, not a data leak.

## What to Keep in Proxy

Proxy is still useful. It is a good place for:

- Redirecting obviously logged-out visitors from app pages to the login page, for a smoother experience.
- Refreshing session cookies when using a provider that requires it, as Supabase's server-side auth helpers do.
- Locale detection, A/B routing and simple rewrites.
- Adding security headers.

Keep the logic small and fast, and assume that someday it might not run.

## Keeping Next.js Updated

CVE-2025-29927 was serious, and its fix was a version upgrade. Many AI-built apps pin whatever version the generator used and never update. Set up a dependency update tool such as Dependabot or Renovate, read Next.js security advisories, and test upgrades on a staging deployment. If you self-host, make sure your reverse proxy or CDN can strip internal headers that should never come from the internet.

## A Worked Example: One Project Page, Four Checks

Imagine a page at `/projects/[id]` that shows a client project and a button to archive it. In a middleware-only setup, the only question asked is "does this request have a session cookie?". Here is what a layered version asks instead.

First, Proxy sees no session cookie and redirects to login. That is purely for user experience. Second, the Server Component calls `getProject(id)` from the data access layer, which reads the verified session, loads the project and checks that the user belongs to the project's organisation; if not, it returns nothing and the page shows "not found", not "forbidden", so attackers cannot even confirm the project exists. Third, the archive button calls a Server Action that repeats the session check, validates the ID and checks that the user has an editor role, not just membership. Fourth, the database query runs with the user's own token, so row level security would refuse the row even if a check above were forgotten.

Each layer is a few lines of code. Together they mean that a framework bug, a missing matcher entry or a careless refactor produces an empty page instead of a data breach.

## Notes for Self-Hosted Deployments

Self-hosted apps on a virtual server or container platform were the most exposed to CVE-2025-29927, because no edge platform filtered the internal header. If you self-host, put a reverse proxy such as Nginx, Caddy or a CDN in front of Next.js, strip headers that should only exist internally, and keep the Node.js runtime and Next.js updated together. Add basic security headers there as well. Then document the setup, so whoever maintains the server next year knows why those rules exist and does not remove them during a migration.

## How to Audit Your Own App

You do not need to read every line to find the biggest risks. Ask these questions:

1. Which Next.js version runs in production? Is it patched?
2. Search for `middleware.ts` or `proxy.ts`. What does it protect, and is that the only check?
3. List every Server Action and Route Handler. Does each one verify the user and their permission at the start?
4. Pick one resource, such as a project, and try loading another user's project by changing the ID in the URL or request. Does it fail?
5. Does the app use a service role or admin key for queries made on behalf of users?

If any answer is unclear, assume the risk is real until checked.

## Testing the Layers

- Temporarily disable middleware in a staging build and confirm protected pages still show nothing sensitive to logged-out users.
- Call Server Actions directly, without the UI, with and without a session, and with another user's IDs.
- Add a new test page and check whether your setup protects it automatically or relies on a matcher update.
- Run an automated scan on staging to find unprotected routes.

## Common Mistakes in AI-Built Next.js Apps

- Middleware as the only authentication check.
- Server Actions that never verify the user.
- Checking login but not ownership of records.
- Route Handlers outside the middleware matcher.
- Service role keys used for user requests.
- Outdated Next.js versions with known vulnerabilities.

## How LaunchStudio Helps

In a Launch Ready project, we update Next.js, move authorisation into a data access layer, secure every Server Action and Route Handler, add database policies and test the app with middleware disabled to prove that data stays protected. Your v0 or Cursor-built interface stays as it is.

LaunchStudio is powered by Manifera, a software development company with more than 11 years of experience securing web applications. Meet the team at Herengracht 420 in Amsterdam, while development takes place at Manifera's centre on Pho Quang Street in Ho Chi Minh City. See [Manifera's custom software development](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call with LaunchStudio](https://launchstudio.eu/en/).

## Example Scenario

### An AI-Native Founder in Action: The Admin Panel Behind One File

*Illustrative scenario: a composite of issues LaunchStudio commonly finds in projects like this, not a specific client.*

A founder in Arnhem built a client portal for accountancy firms with v0 and Next.js, self-hosted on a virtual server. An enterprise prospect's security questionnaire asks how admin functions are protected. The founder's answer is "middleware", and they ask for a review before replying.

The review finds a Next.js version without the CVE-2025-29927 fix, middleware as the only protection for `/admin`, Server Actions for changing user roles and exporting client lists that never check the session, and queries made with a service role key.

The fix upgrades Next.js, strips internal headers at the reverse proxy, introduces a data access layer with role checks, adds session and permission checks to every Server Action, switches user queries to row level security and keeps middleware only for redirects.

**Result:** with middleware disabled in a staging test, admin pages and actions still refuse access, and the founder can answer the questionnaire honestly.

**Cost & Timeline:** within the Launch Ready range (from €800 to €3,500, fixed price), typically one to two weeks depending on the number of actions.

## Frequently Asked Questions

### (Scenario: a v0-built dashboard) Is Next.js middleware enough to protect my app?

No. It is a useful first filter for redirects, but Vercel's own postmortem recommends not relying on it as the sole protection. Check sessions and permissions in your data access functions, Server Actions, Route Handlers and database policies too.

### (Scenario: an app built in 2024 or 2025) Am I affected by CVE-2025-29927?

Self-hosted Next.js versions before the March 2025 patches, such as before 15.2.3 or 14.2.25, were affected if they relied on middleware for authorisation. Upgrade to a current version and add checks beyond middleware.

### (Scenario: the docs mention Proxy) What is Next.js Proxy?

It is the new name for middleware. The Next.js documentation says the middleware convention is deprecated and renamed to Proxy, to make clear it is for routing-level work rather than application logic.

### (Scenario: an enterprise security questionnaire) How does Manifera secure Next.js applications?

Manifera's engineers use layered authorisation, server-only data access, validated Server Actions, database policies and regular framework updates. LaunchStudio applies the same approach to AI-built Next.js apps.

### (Scenario: forms that change data) Do Server Actions need their own authentication checks?

Yes. Server Actions are exposed as HTTP endpoints and can be called directly. Each one must verify the user, validate input and check permission for the specific record.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Is Next.js middleware enough to protect my app?",
      "acceptedAnswer": { "@type": "Answer", "text": "No, also check permissions in data access functions, Server Actions, Route Handlers and the database." }
    },
    {
      "@type": "Question",
      "name": "Am I affected by CVE-2025-29927?",
      "acceptedAnswer": { "@type": "Answer", "text": "Unpatched self-hosted versions relying on middleware for authorisation were affected; upgrade and add deeper checks." }
    },
    {
      "@type": "Question",
      "name": "What is Next.js Proxy?",
      "acceptedAnswer": { "@type": "Answer", "text": "The new name for middleware, which is deprecated under its old name." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera secure Next.js applications?",
      "acceptedAnswer": { "@type": "Answer", "text": "Layered authorisation, server-only data access, validated actions, database policies and updates." }
    },
    {
      "@type": "Question",
      "name": "Do Server Actions need their own authentication checks?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, they are callable HTTP endpoints and must verify user, input and permission." }
    }
  ]
}
</script>
