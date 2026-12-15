---
Title: "API Keys for SaaS Customers: Generation, Hashing, Scopes and Rotation Done Right"
Keywords: api keys for saas customers, api key hashing, api key prefix format, scoped api keys, api key rotation, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: AI-Native Founder (Non-Technical)
---

# API Keys for SaaS Customers: Generation, Hashing, Scopes and Rotation Done Right

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "API Keys for SaaS Customers: Generation, Hashing, Scopes and Rotation Done Right",
  "description": "How to design API keys for SaaS customers in an AI-built product: generating keys with enough randomness, recognisable prefixes and checksums, storing only hashes, showing keys once, scoping permissions, rate limiting, rotation without downtime, leak detection through secret scanning and audit logging.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-03-09",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/api-keys-for-saas-customers" },
  "citation": [
    { "@type": "CreativeWork", "name": "OWASP API Security Top 10 2023", "url": "https://api-security.owasp.org/editions/2023/en/0x11-t10/" },
    { "@type": "CreativeWork", "name": "OWASP Cheat Sheet: REST Security", "url": "https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html" },
    { "@type": "CreativeWork", "name": "GitHub Blog: Behind GitHub's New Authentication Token Formats", "url": "https://blog.github.com/engineering/platform-security/behind-githubs-new-authentication-token-formats/" },
    { "@type": "CreativeWork", "name": "GitHub Docs: Secret Scanning Partner Program", "url": "https://docs.github.com/en/code-security/tutorials/secret-scanning-partner-program" },
    { "@type": "CreativeWork", "name": "Stripe Docs: API Keys", "url": "https://docs.stripe.com/keys" }
  ]
}
</script>

API keys for SaaS customers usually arrive on the roadmap when the first serious customer asks, "can we connect this to our own systems?". Suddenly your Lovable or Cursor-built product needs a settings page where customers create keys, and an API that accepts them. The AI happily generates both: a random string saved in a table, a check that compares the incoming header with that column. It works in a test call. It also stores every customer's credential in plain text, gives every key full access, offers no way to rotate without breaking integrations and makes leaked keys impossible to recognise.

API keys are passwords for machines. They often live for years in scripts, CI systems and integration platforms, far from the person who created them. This guide explains how to design them properly from the start, borrowing the patterns that large API providers use.

## Key Takeaways

- **Generate keys from a cryptographically secure random source** with enough entropy, at least 128 bits of randomness, and never from IDs, timestamps or `Math.random`.
- **Store only a hash of the key**, like a password, plus a short visible prefix for identification. Show the full key exactly once.
- **Use a recognisable format**, such as `yourapp_live_` plus random characters and a checksum, so you and secret scanners can detect leaks.
- **Scope keys** to an organisation, an environment and specific permissions. Avoid all-powerful keys.
- **Support multiple active keys per customer** so they can rotate without downtime.
- **Log usage and rate limit per key**, and let customers see when each key was last used.

## Why AI-Generated API Keys Are Risky

A typical generated implementation creates a `api_keys` table with columns for user ID and key, fills the key with a UUID or a random string from a weak source, and looks it up with `where key = $1`. Several problems hide in that simple design.

If the database or a backup leaks, every customer's key leaks with it, and attackers can immediately call your API as those customers. The key is tied to a user rather than an organisation, so when that employee leaves, the integration breaks or, worse, keeps working with a departed person's access. There are no permissions, so a key created for read-only reporting can delete data. And because the key looks like any random string, a customer who accidentally commits it to a public repository will not be warned, and neither will you.

The OWASP API Security Top 10 lists broken authentication and broken object-level and function-level authorisation among the most common API risks. Weak key design contributes to all three.

## Step 1: Generate Keys Properly

Use a cryptographically secure random generator, such as `crypto.getRandomValues` in the browser and Deno, or `crypto.randomBytes` in Node, on the server. Generate at least 32 random bytes and encode them in a URL-safe alphabet such as base62 or base64url.

Then add structure:

| Part | Example | Purpose |
| --- | --- | --- |
| Product prefix | `acme_` | Identifies your product, helps secret scanners and support |
| Environment | `live_` or `test_` | Prevents test keys from working in production |
| Random body | 32+ random characters | The actual secret |
| Checksum | Last 6 characters | Lets tools validate the format without a database lookup |

GitHub's engineering blog on its token formats explains the reasoning behind prefixes and checksums: identifiable prefixes make tokens easy to detect in code and reduce false positives in scanning, and a checksum lets scanners confirm a string is a real token format before reporting it. Stripe's documentation shows a similar pattern with distinct prefixes for publishable, secret and restricted keys, and separate test and live modes.

## Step 2: Store Only a Hash

Treat API keys like passwords. When a key is created:

1. Generate the full key.
2. Store a hash of it, along with a short prefix of the key, for example the first eight characters after the environment part, in clear text for display.
3. Show the full key to the user once, with a clear "copy it now, you will not see it again" message.
4. Never log the full key, never email it and never show it again.

When a request arrives, hash the provided key and look up the hash. Because API keys are long random strings rather than human-chosen passwords, a fast cryptographic hash such as SHA-256, optionally with a server-side secret as an HMAC key, is generally considered sufficient; the slow password hashing algorithms exist to protect weak human passwords. Use a unique index on the hash column so lookups stay fast.

With this design, a database leak does not expose usable keys. Your support team can still identify a key by its visible prefix: "the key starting with `acme_live_9fK2`".

## Step 3: Scope Keys to Organisations and Permissions

Attach each key to an organisation or workspace, not to the individual user who created it. Record who created it for auditing, but let the key belong to the customer account, so it survives staff changes and can be managed by any admin.

Then define scopes. Start simple:

- **Read-only** for reporting and dashboards.
- **Read and write** for integrations that create or update records.
- **Admin** only when truly needed, ideally not available through API keys at all.

For more complex products, allow scopes per resource type, such as `orders:read`, `customers:write`. Enforce scopes in a central place in your API code, so every endpoint checks the same way. The OWASP REST Security cheat sheet emphasises that every endpoint must enforce access control, not only the authentication step at the start.

Also separate environments. Test keys should only access test data; live keys only live data. Stripe's model of separate test and live keys is a good mental model for customers, who already understand it.

## Step 4: Support Rotation Without Downtime

Keys leak, employees leave and security policies require periodic changes. If each customer can have only one key, rotation means downtime: generate a new key, and every system using the old one fails until updated.

Allow several active keys per organisation. Rotation then becomes:

1. Create a new key with the same scopes.
2. Update the integration to use it.
3. Check that the old key's "last used" date stops changing.
4. Revoke the old key.

Offer an optional expiry date when creating a key, and warn admins by email before keys expire. For high-risk scopes, consider a maximum lifetime.

## Step 5: Detect and Respond to Leaks

Customers will leak keys: in public repositories, screenshots, support tickets and shared spreadsheets. Make detection easy.

- **Recognisable format.** With a prefix and checksum, you can scan your own support tickets and logs for exposed keys.
- **Secret scanning partnerships.** GitHub's secret scanning partner program lets service providers register token patterns, so GitHub notifies the provider when a matching token is pushed to a public repository. Once you have a stable format and some scale, joining such programmes means leaks get reported to you automatically.
- **A revocation endpoint and a clear process.** When a leak is reported, revoke the key immediately, notify the customer's admins and check usage logs for suspicious calls.

## Step 6: Rate Limits, Logging and Visibility

Every key should have limits and a trail:

- **Rate limits per key and per organisation**, returning 429 responses with clear retry information when exceeded.
- **Usage logging**: timestamp, endpoint, response status and source IP, kept for a defined period.
- **"Last used" shown in the settings page**, so customers can spot unused keys and remove them.
- **Audit log entries** for key creation, scope changes and revocation, with the user who did it.

Optional extras for business customers include IP allowlists per key and notifications when a key is used from a new location.

## Where Keys Should Never Be Used

API keys are for server-to-server communication. Do not let customers put secret keys in browser code or mobile apps, where anyone can extract them. If customers need to call your API from a browser, offer publishable keys with very limited, safe permissions, like Stripe's publishable keys, or use OAuth and short-lived tokens issued for the logged-in user.

Equally, do not use customer API keys for your own internal services. Internal services should have their own credentials, managed separately.

## A Settings Page Customers Trust

The key management screen is part of your security story. A good one shows:

- A list of keys with name, visible prefix, scopes, environment, creator, creation date, last used date and expiry.
- A "create key" flow that asks for a name and scopes and shows the full key once.
- Clear revoke buttons with confirmation.
- A link to documentation explaining how to store keys safely.

Enterprise customers often screenshot this page for their own audits. Make it easy for them.

## API Keys or OAuth?

API keys are not the only option, and for some integrations they are the wrong one. The choice depends on who is connecting.

When a customer's own developer connects their internal system to your product, an API key is simple and appropriate: one organisation, one integration, managed by their admins. When a third-party product wants to connect to many of your customers, for example an accounting platform offering a "connect to your brewery stock tool" button, OAuth is the better fit. Each customer grants access through a consent screen, the third party receives tokens scoped to that customer, and the customer can revoke access without involving the third party.

Many SaaS products end up offering both. Starting with well-designed API keys does not block OAuth later, as long as your permission model is built around scopes from the beginning. The same scope names can then be requested by OAuth clients.

## Documentation Is Part of Security

Customers make fewer mistakes with keys when your documentation shows them how to handle them. Include a short section that explains where to store keys, such as a secrets manager or the environment variables of their server, never in browser code or a spreadsheet; how to rotate; what each scope allows; and what to do if a key leaks. Add copy-paste examples that read the key from an environment variable rather than hard-coding it. Small details like this measurably reduce the number of keys that end up in public repositories.

## Testing Before Launch

- Create a key, check that the database contains only a hash and prefix, and that the full key appears nowhere in logs.
- Call an endpoint with a read-only key and try a write: it must fail.
- Use a test key against live data: it must fail.
- Revoke a key and confirm the next request fails immediately.
- Exceed the rate limit and check the response.
- Search your error tracking and logs for any API key prefix.

## Common Mistakes With Customer API Keys

- Keys stored in plain text.
- Keys generated from UUIDs, timestamps or weak random functions.
- One all-powerful key per user, with no scopes.
- No way to have two keys at once, so rotation means downtime.
- Keys tied to employees rather than organisations.
- No usage logs, so leaks are discovered only after damage.

## How LaunchStudio Helps

In a Launch & Grow project, we design and build API key management for your product: secure generation, hashed storage, scopes, environments, rotation, rate limits, audit logs and a settings page your customers can use. We connect it to your existing Lovable or Cursor-built API without rewriting it.

LaunchStudio brings Manifera's enterprise-grade engineering to the founder economy. Manifera has built APIs and integrations for more than 11 years, and you can meet the team at Herengracht 420 in Amsterdam, with development at Manifera's centre on Pho Quang Street in Ho Chi Minh City. See [Manifera's custom software development](https://www.manifera.com/services/custom-software-development/) or [book a 15-minute call with LaunchStudio](https://launchstudio.eu/en/).

## Example Scenario

### An AI-Native Founder in Action: The Integration Key That Could Delete Everything

*Illustrative scenario: a composite of issues LaunchStudio commonly finds in projects like this, not a specific client.*

A founder in Apeldoorn runs a stock management tool for small breweries, built with Cursor and Supabase. Several customers connect their accounting software through a simple API. One customer's developer accidentally commits their key to a public repository, and the founder only finds out because orders start disappearing from that account.

The review shows keys stored in plain text, generated from UUIDs, one key per user with full read and write access, no logs of API calls and no way to create a second key, so the customer cannot rotate without stopping their integration.

The fix introduces prefixed keys with checksums, hashed storage with visible prefixes, organisation-owned keys with read and write scopes, multiple active keys per account, usage logs with last-used dates, rate limits and a revoke button.

**Result:** customers can rotate keys in minutes, reporting integrations use read-only keys and any future leak can be identified and revoked quickly.

**Cost & Timeline:** within the Launch & Grow range (from €2,500 to €7,500, fixed price, plus €49 per month for ongoing support), typically about two weeks.

## Frequently Asked Questions

### (Scenario: a database backup) Should I store API keys in plain text?

No. Store only a hash of each key plus a short visible prefix for identification, and show the full key to the customer once at creation. Then a database leak does not expose usable keys.

### (Scenario: designing the key format) Why do API keys have prefixes like sk_live?

Prefixes identify the product and environment, help support staff and make leaked keys easy to detect. Combined with a checksum, they let secret scanners recognise real keys with few false positives.

### (Scenario: a customer wants to change keys) How do I rotate API keys without downtime?

Allow several active keys per organisation. Customers create a new key, switch their integration, confirm the old key is no longer used and then revoke it.

### (Scenario: an API for enterprise customers) How does Manifera design API authentication for clients?

Manifera's engineers use scoped, hashed and recognisable keys or OAuth tokens, enforce permissions on every endpoint and log usage for audits. LaunchStudio applies the same patterns to AI-built products.

### (Scenario: a browser-based integration) Can customers use API keys in frontend code?

Not secret keys. Anything in browser or mobile code can be extracted. Offer publishable keys with very limited permissions or use OAuth with short-lived tokens for user-facing integrations.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Should I store API keys in plain text?",
      "acceptedAnswer": { "@type": "Answer", "text": "No, store a hash and a visible prefix and show the full key only once." }
    },
    {
      "@type": "Question",
      "name": "Why do API keys have prefixes like sk_live?",
      "acceptedAnswer": { "@type": "Answer", "text": "They identify product and environment and make leaks easy to detect." }
    },
    {
      "@type": "Question",
      "name": "How do I rotate API keys without downtime?",
      "acceptedAnswer": { "@type": "Answer", "text": "Allow multiple active keys, switch integrations, then revoke the old key." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera design API authentication for clients?",
      "acceptedAnswer": { "@type": "Answer", "text": "Scoped, hashed, recognisable keys or OAuth, enforced per endpoint with usage logs." }
    },
    {
      "@type": "Question",
      "name": "Can customers use API keys in frontend code?",
      "acceptedAnswer": { "@type": "Answer", "text": "Not secret keys; use limited publishable keys or OAuth tokens." }
    }
  ]
}
</script>
