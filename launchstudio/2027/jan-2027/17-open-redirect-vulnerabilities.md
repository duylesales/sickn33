---
Title: "Open Redirect Vulnerabilities in Login Flows: The Phishing Helper in Your App"
Keywords: open redirect vulnerabilities, open redirect login, supabase redirect urls wildcard, returnto parameter security, oauth redirect uri, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: Technical Solo Founder / Indie Hacker
---

# Open Redirect Vulnerabilities in Login Flows: The Phishing Helper in Your App

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Open Redirect Vulnerabilities in Login Flows: The Phishing Helper in Your App",
  "description": "How open redirects appear in AI-built login, sign-up, magic link and OAuth flows, why attackers value them for phishing and token theft, the URL tricks that defeat naive checks, how Supabase Auth redirect allow-lists and wildcards should be configured, and a safe pattern for return-to parameters.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-09",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/open-redirect-vulnerabilities" },
  "citation": [
    { "@type": "CreativeWork", "name": "OWASP Cheat Sheet Series: Unvalidated Redirects and Forwards", "url": "https://cheatsheetseries.owasp.org/cheatsheets/Unvalidated_Redirects_and_Forwards_Cheat_Sheet.html" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Redirect URLs", "url": "https://supabase.com/docs/guides/auth/redirect-urls" },
    { "@type": "CreativeWork", "name": "RFC 9700: Best Current Practice for OAuth 2.0 Security", "url": "https://www.rfc-editor.org/rfc/rfc9700" }
  ]
}
</script>

A phishing email arrives in your customer's inbox. It looks like your app's password reset message, and the link really does start with your domain: `https://app.yourcompany.nl/login?next=...`. The customer checks the address, sees your name, clicks and logs in on your genuine login page. Then your app helpfully sends them on to the `next` address, which is the attacker's look-alike page asking them to "confirm their payment details". Your app just lent its reputation to a phishing campaign.

That is an open redirect. Open redirect vulnerabilities rarely look dramatic in a security report, yet attackers like them because they make phishing and token theft far more convincing. AI-generated login flows create them constantly, because "send the user back to where they were" is one of the first things founders ask for.

## What an Open Redirect Is

An open redirect is any place where your app sends the browser to a URL taken from user input without checking that the destination is allowed. OWASP's cheat sheet on unvalidated redirects and forwards describes the risk: users trust the first domain they see, and the redirect carries them somewhere else.

Typical parameters: `next`, `redirect`, `redirectTo`, `returnUrl`, `continue`, `callback`, `goto`. They appear in:

- Login and sign-up pages ("after login, go back to the page you wanted").
- Logout endpoints ("after logout, go to this page").
- Magic link and email confirmation links.
- OAuth sign-in with Google, Microsoft or Apple.
- Language switchers and "back" buttons.
- Click-tracking links in emails.

## Why Attackers Care

**Credible phishing.** Spam filters and careful users check the domain of a link. A link that starts with your real domain passes those checks.

**Token and code theft.** In some authentication flows, tokens or authorisation codes travel in the URL. If an attacker can make your app redirect to their site at the right moment, the browser may carry those values along, or reveal them through the referrer. The OAuth 2.0 Security Best Current Practice, published as RFC 9700, discusses redirect-based attacks and recommends exact matching of redirect URIs for this reason.

**Chaining.** Open redirects can turn a minor issue elsewhere into a serious one, for example bypassing an allow-list that trusts your domain.

**Script execution.** If the redirect target is placed into the page with JavaScript, a `javascript:` URL can turn the redirect into cross-site scripting.

## The URL Tricks That Defeat Naive Checks

AI-generated validation often looks reasonable and fails against well-known tricks. A check such as "the URL starts with `/`" or "the URL contains `yourcompany.nl`" can be bypassed:

| Input | Why naive checks fail |
| --- | --- |
| `//evil.example/login` | Starts with `/`, but browsers treat `//` as a protocol-relative URL to another host |
| `/\evil.example` | Some browsers normalise the backslash into a slash |
| `https://yourcompany.nl.evil.example` | Contains your domain, but the host is the attacker's |
| `https://evil.example/?yourcompany.nl` | Contains your domain in the query string |
| `https://yourcompany.nl@evil.example` | The part before `@` is treated as credentials, the host is the attacker's |
| `%2F%2Fevil.example` | Encoded slashes that become `//` after decoding |
| `javascript:...` | Not a navigation at all, but code execution if used in the page |

String checks are not URL checks. Parse the URL and compare its parts.

## The Safe Pattern for Return-To Parameters

The most robust approach is not to accept full URLs at all.

**Option 1: Relative paths only, validated properly.** Accept a path, parse it against your own origin and verify that the resulting origin equals yours. In JavaScript, constructing `new URL(input, window.location.origin)` and checking that `url.origin === window.location.origin` handles most tricks, including protocol-relative and encoded inputs. Then redirect to `url.pathname + url.search + url.hash`, never to the raw input.

**Option 2: Route names or keys.** Instead of a URL, pass a key: `?next=billing` maps to `/settings/billing` in a fixed table. Anything not in the table goes to the dashboard.

**Option 3: Server-side state.** Store the intended destination in the session or a short-lived signed value before sending the user to log in, and read it back afterwards. The user never controls the destination directly.

Whatever you choose, apply it in one shared function and use that function everywhere. Open redirects often survive in the one place that bypassed the helper, such as the logout route.

## Supabase Auth Redirect URLs and Wildcards

If your app uses Supabase Auth, redirects for email confirmation, magic links, password reset and OAuth are governed by the redirect URLs configured in your project. Supabase's documentation on redirect URLs explains the site URL, the allow-list of additional redirect URLs and the wildcard patterns supported for preview deployments.

Three configuration mistakes we see repeatedly:

1. **Overly broad wildcards on shared hosting domains.** A pattern that matches every subdomain of a hosting provider's shared domain can match sites belonging to other people, not just your previews. Use patterns scoped to your own project or team naming, or a custom preview domain you control.
2. **Development URLs left in production.** `http://localhost` entries and old preview domains remain in the allow-list long after they are needed.
3. **Using the `redirectTo` parameter from user input.** Code that passes a URL from the query string straight into a sign-in or magic link call relies entirely on the allow-list. Validate it in your own code first.

Review the allow-list as part of every release that changes domains, and keep separate Supabase projects, with separate allow-lists, for staging and production.

## OAuth Redirect URIs

For "Sign in with Google" and similar providers, the provider redirects back to a callback URL registered in its console. Register exact URLs only, for each environment, and remove unused ones. The callback then redirects within your app; that second redirect is where your own return-to validation applies.

If you build your own OAuth client, use the authorisation code flow with PKCE and a `state` parameter, as current best practice recommends, and never put tokens in URLs that could be forwarded.

## Logout Redirects

Logout is the forgotten case. `/logout?redirect=` is often implemented quickly and without validation, because "what could go wrong after logout?" An attacker can send users a link that logs them out of your app and lands them on a fake login page that looks exactly like yours, where they type their password again. Validate logout redirects with the same function as login redirects.

## Email Links and Click Tracking

Transactional email services often rewrite links for click tracking, sending users through a tracking domain before your app. That is fine as long as the final destination is your own URL and the tracking service does not allow arbitrary destinations. Check that links in your emails go directly to the intended pages and that any redirect service you operate yourself, such as `/r?url=`, is either removed or restricted to an allow-list.

## Redirects Inside Single-Page Apps and Frameworks

In React single-page apps, many redirects never reach the server. A component reads a query parameter and calls the router or sets `window.location`. This has two consequences. First, server-side protections such as a web application firewall never see the redirect, so validation must happen in the frontend helper itself. Second, code that sets `window.location.href` to user input can execute `javascript:` URLs, while router navigation to a path cannot. Prefer router navigation to validated paths over assigning raw URLs.

In frameworks with server rendering, such as Next.js or TanStack Start, redirects can happen on the server during rendering or in middleware. That is a good place to validate, because it runs before any page is shown. Make sure middleware and client code share the same rules, or you will have one path that is protected and another that is not.

## Talking to Customers About Phishing

Even with every redirect fixed, attackers will try to imitate your emails. A few practical habits reduce the damage:

- **Use a consistent sending domain** with authentication records (SPF, DKIM and DMARC), so forged emails are more likely to be rejected or flagged.
- **Keep email templates predictable.** If your password reset emails always look the same and never ask for payment details, unusual emails stand out.
- **Tell customers what you will never ask.** A line in your help centre such as "we will never ask for your bank details by email" gives them a simple rule.
- **Offer a way to report suspicious emails**, and act on reports quickly.

For B2B products like HR or finance tools, customers' IT teams will often test exactly these points during procurement. Having answers ready shortens the process.

## How to Test Your App

1. **List every parameter** that influences where the browser goes after an action: search for `redirect`, `next`, `returnTo`, `callback`, `window.location`, `router.push` with query values.
2. **Try the inputs from the table above** in each parameter, in a test environment, while logged in and logged out.
3. **Check your Supabase redirect allow-list** and OAuth provider consoles for wildcards, old domains and localhost.
4. **Test magic links and password reset links** with a modified `redirect_to` value.
5. **Add automated tests** for your redirect helper with all the bypass inputs.

## Prompting Your AI Tool Safely

When you ask an AI tool to "redirect users back to the page they came from after login", it will usually do exactly that and nothing more. Add a sentence: "Use the shared safe redirect helper, accept only same-origin paths and fall back to the dashboard." Also add the rule to your project instructions so that new pages, such as a future checkout or invitation flow, use the same helper automatically rather than inventing a new check.

## A Note on Severity

Security scanners sometimes rate open redirects as low severity, and in isolation they often are. In a product that sends many emails, has paying customers and uses social login, they become a practical tool for attackers. Fixing them is usually quick, which makes them one of the best effort-to-risk trades in a launch review.

## How LaunchStudio Helps

In a Launch Ready security review, we trace every redirect in your authentication and email flows, replace ad-hoc checks with one validated helper, clean up Supabase and OAuth redirect allow-lists per environment, and add tests for known bypasses. When we set up staging environments, we make sure preview wildcards cannot match domains you do not own.

LaunchStudio is powered by Manifera, a software development company with 11+ years of experience and a security focus that goes back to CEO Herre Roelevink's work in cyber strategy. The team you meet is at Herengracht 420 in Amsterdam; reviews are carried out at Manifera's development centre on Pho Quang Street in Ho Chi Minh City. Learn about [Manifera's portfolio](https://www.manifera.com/portfolio/) or [get a quote with the calculator](https://launchstudio.eu/#calculator).

## Real example

### An AI-Native Founder in Action: The HR Portal That Forwarded Employees to a Fake Payroll Page

Roos van Gils built an onboarding portal for small and mid-sized employers in Brabant with Cursor on Next.js and Supabase. New employees receive an invitation email, set a password, upload documents and fill in payroll details. To make invitations smoother, the login page accepted a `next` parameter and redirected there after login. Cursor had generated a check that the value started with `/`.

During a pilot with a logistics company, the employer's IT department ran a phishing simulation and reported that a link of the form `https://portal.../login?next=//attacker-domain/payroll` worked: after a genuine login, employees landed on an external page. The same weakness existed on the logout route, which had no check at all. The Supabase redirect allow-list also contained a broad wildcard covering every subdomain of the hosting provider's shared preview domain.

LaunchStudio replaced the redirect handling with a single helper that resolves the parameter against the portal's own origin, rejects anything with a different origin and redirects only to the parsed path. Logout, invitation acceptance and password reset all use the same helper. The team removed localhost and old preview entries from the production Supabase project, created a separate staging project with its own allow-list, replaced the broad wildcard with one scoped to Roos's own preview naming, and added a test suite with the common bypass inputs.

**Result:** The phishing simulation failed when repeated, and the logistics company's IT department signed off on the pilot. Roos now includes the redirect tests in her security overview for new employers.

> *"Checking that the link started with a slash seemed perfectly reasonable. Two slashes turned my portal into the most convincing part of someone else's phishing email."*
> - **Roos van Gils, Founder, Startklaar HR (Tilburg)**

**Cost & Timeline:** €1,800 Launch Ready project, completed in 5 working days.

## Frequently Asked Questions

### Is an open redirect really a security problem if no data is leaked?

On its own it may not leak data, but it makes phishing much more convincing and can help attackers steal tokens or bypass other checks. Because fixes are usually quick, it is worth closing before launch.

### Why is checking that a URL starts with my domain not enough?

Because attackers can craft URLs that contain your domain as a subdomain prefix, in credentials or in the query string while pointing elsewhere, or use protocol-relative and encoded forms. Parse the URL and compare its origin with yours.

### Are wildcards in Supabase redirect URLs safe?

They can be, if scoped narrowly to domains and naming patterns you control. Broad wildcards on shared hosting domains can match other people's sites. Keep production allow-lists exact and give staging its own project.

### How does Manifera review authentication flows in client projects?

Manifera's engineers trace every step of sign-up, login, reset, social login and logout, including emails and redirects, and test them with known attack inputs. LaunchStudio uses the same checklist for AI-built apps.

### Can redirects affect SEO?

Yes. Search engines follow redirects, and open redirect endpoints have been abused in spam campaigns to borrow a site's reputation. CEO Herre Roelevink advises founders to keep redirects internal and intentional, which protects users, search rankings and how AI answer engines perceive the domain.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Is an open redirect really a security problem if no data is leaked?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes; it strengthens phishing and can help token theft, and fixes are quick." }
    },
    {
      "@type": "Question",
      "name": "Why is checking that a URL starts with my domain not enough?",
      "acceptedAnswer": { "@type": "Answer", "text": "Crafted URLs can contain your domain while pointing elsewhere; parse and compare origins." }
    },
    {
      "@type": "Question",
      "name": "Are wildcards in Supabase redirect URLs safe?",
      "acceptedAnswer": { "@type": "Answer", "text": "Only when scoped narrowly to domains you control; keep production lists exact." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera review authentication flows in client projects?",
      "acceptedAnswer": { "@type": "Answer", "text": "By tracing every auth step including emails and redirects and testing known attack inputs." }
    },
    {
      "@type": "Question",
      "name": "Can redirects affect SEO?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes; open redirects can be abused by spammers, so keep redirects internal and intentional." }
    }
  ]
}
</script>
