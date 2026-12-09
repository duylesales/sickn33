---
Title: "Secure Random Tokens in AI-Generated Code: Math.random and Guessable Links"
Keywords: secure random tokens, math.random security, crypto.getrandomvalues tokens, guessable reset links, cwe-338 weak prng, LaunchStudio, Manifera
Buyer Stage: Awareness
Target Persona: Technical Solo Founder / Indie Hacker
---

# Secure Random Tokens in AI-Generated Code: Math.random and Guessable Links

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Secure Random Tokens in AI-Generated Code: Math.random and Guessable Links",
  "description": "Why secure random tokens matter in apps built with Lovable, Bolt, v0 or Cursor: how AI-generated code uses Math.random, timestamps and short codes for invite links, reset tokens, share links and API keys, why these can be predicted or brute forced, and how to generate, store, expire and verify tokens safely with the Web Crypto API and Node.js crypto.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-02-13",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/secure-random-tokens" },
  "citation": [
    { "@type": "CreativeWork", "name": "MITRE CWE-338: Use of Cryptographically Weak PRNG", "url": "https://cwe.mitre.org/data/definitions/338.html" },
    { "@type": "CreativeWork", "name": "MDN Web Docs: Crypto.getRandomValues()", "url": "https://developer.mozilla.org/en-US/docs/Web/API/Crypto/getRandomValues" },
    { "@type": "CreativeWork", "name": "MDN Web Docs: Crypto.randomUUID()", "url": "https://developer.mozilla.org/en-US/docs/Web/API/Crypto/randomUUID" },
    { "@type": "CreativeWork", "name": "MDN Web Docs: Math.random()", "url": "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/random" },
    { "@type": "CreativeWork", "name": "Node.js Documentation: Crypto", "url": "https://nodejs.org/api/crypto.html" },
    { "@type": "CreativeWork", "name": "OWASP Cheat Sheet Series: Forgot Password", "url": "https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html" }
  ]
}
</script>

Secure random tokens protect some of the most sensitive moments in your app: the link that resets a password, the invitation that adds someone to a team, the share link that opens a private document, the API key a customer uses to connect their systems. If an attacker can guess or predict these tokens, they do not need a password. AI-generated code frequently creates them with `Math.random()`, timestamps, sequential numbers or short codes, because those are the simplest examples in its training data and they work perfectly in testing.

This guide explains why weak randomness is dangerous, where it appears in AI-built apps and how to generate, store and verify tokens properly.

## Key Takeaways

- **`Math.random()` is not for security.** Use `crypto.getRandomValues()`, `crypto.randomUUID()` or Node's `crypto.randomBytes()`.
- **Length matters.** Tokens need enough random bits that guessing is infeasible, typically 128 bits or more.
- **Never derive tokens from predictable data** like timestamps, user IDs or email addresses.
- **Store hashes of long-lived tokens**, not the tokens themselves.
- **Expire and invalidate tokens**: single use for resets and invites, revocable for share links and API keys.
- **Rate limit token checks** so short codes, such as six-digit verification codes, cannot be brute forced.

## Why Math.random Is Not Enough

MDN's documentation for `Math.random()` states directly that it does not provide cryptographically secure random numbers and should not be used for anything related to security. The values come from a pseudo-random generator designed for speed and statistical spread, not unpredictability. With enough observed outputs, its internal state can in some cases be reconstructed and future values predicted. MITRE lists this weakness as CWE-338, use of a cryptographically weak pseudo-random number generator.

Even without sophisticated prediction, many AI-generated tokens are weak for simpler reasons: they are short, such as `Math.random().toString(36).substring(2, 8)`, which yields only a few characters, or they combine a timestamp with a small random part, so an attacker who knows roughly when the token was created has few possibilities to try.

## Where Weak Tokens Appear in AI-Built Apps

| Feature | Weak pattern we see | Risk |
| --- | --- | --- |
| Team invitations | Short random string or invite ID in URL | Joining other organisations |
| Custom password reset | Timestamp plus `Math.random()` | Account takeover |
| Document or quote share links | Sequential IDs or short codes | Reading other customers' documents |
| Customer API keys | UUID from a weak library, or `Math.random()` | Full API access as the customer |
| Email verification codes | Six digits with unlimited attempts | Verifying addresses you do not own |
| Coupon and gift codes | Short readable codes | Guessing valid discounts |
| Unsubscribe and magic links | User ID in plain text | Changing other users' settings |

Supabase Auth handles password reset and magic link tokens for you when you use its built-in flows. The weak patterns appear when AI tools build custom flows alongside it, such as invitations, share links or API keys.

## How to Generate Tokens Correctly

In the browser and in Deno-based Supabase Edge Functions, use the Web Crypto API. MDN documents `crypto.getRandomValues()`, which fills an array with cryptographically strong random values, and `crypto.randomUUID()`, which generates a version 4 UUID using a secure random source. In Node.js, the `crypto` module, documented in the Node.js API reference, provides `randomBytes()` and `randomUUID()`.

Practical recipes:

- **Opaque tokens for links**: generate 32 random bytes and encode them as base64url or hex. That gives 256 bits of randomness, far beyond what can be guessed.
- **Identifiers that must be unguessable**: `crypto.randomUUID()` provides 122 random bits, sufficient for most share links when combined with expiry.
- **Human-friendly codes**: if users must type a code, use a secure source to pick characters from an alphabet without ambiguous characters, and compensate for short length with expiry and strict attempt limits.

Generate security tokens on the server. A token generated in the browser and sent to the server proves nothing.

## How Long Would Guessing Take?

It helps to make the numbers concrete. A six-character code using lowercase letters and digits has about two billion combinations. That sounds like a lot, but an unthrottled endpoint that answers 1,000 requests per second could be searched systematically in weeks, and if there are thousands of valid codes in the database, an attacker finds the first valid one much sooner, because any valid code is a success.

A six-digit numeric verification code has only one million combinations. Without attempt limits, it can be brute forced in minutes. With a limit of five attempts per code and a short expiry, the chance of guessing correctly becomes negligible.

A 128-bit random token has so many combinations that guessing is not a realistic attack, regardless of rate limits. That is why long random tokens are the default for links and keys, and short codes are reserved for situations where a human must type them, always paired with strict limits.

## Store Tokens Safely

If your database stores tokens in plain text and leaks, through a backup, a SQL injection or an over-permissive RLS policy, every unused reset link, invite and API key leaks with it. For long-lived tokens, especially API keys, store a hash instead:

1. Generate the token and show it to the user once.
2. Store a SHA-256 hash of the token, plus a short prefix for identification in the interface.
3. On each request, hash the presented token and look up the hash.

Because the tokens are long and random, a fast hash like SHA-256 is appropriate here; slow password hashing is for low-entropy passwords. For short-lived tokens, such as invitations valid for a few days, hashing is still good practice and costs little.

## Expire, Limit and Invalidate

The OWASP Forgot Password Cheat Sheet recommends that reset tokens be random, long enough, single use and short-lived, and that their use be protected against enumeration. The same principles apply to most tokens:

- **Expiry**: reset links in minutes to an hour, invitations in days, share links as chosen by the owner, API keys until revoked.
- **Single use**: resets, email verifications and invitations are consumed on use.
- **Binding**: tie tokens to their purpose, such as `invite` versus `reset`, and to the specific account or organisation, so a token for one purpose cannot be used for another.
- **Invalidation**: when a user changes their password, invalidate existing reset tokens and sessions as appropriate; when an invite is revoked, delete its token.
- **Attempt limits**: for short codes, lock after a few wrong attempts and require a new code.

## Comparing Tokens

When checking a token, look it up by its hash in the database, rather than comparing strings in application code. If you must compare secrets directly, use a constant-time comparison function, such as `crypto.timingSafeEqual` in Node.js, to avoid leaking information through response timing.

Return the same generic response for unknown, expired and used tokens, so attackers cannot learn which tokens once existed.

## Tokens in URLs

Many tokens travel in URLs, which end up in browser history, server logs, analytics and referrer headers. Reduce exposure:

- Exchange the URL token for a session or form state on first load, then remove it from the address bar.
- Set a strict `Referrer-Policy` on pages that receive tokens.
- Exclude token parameters from analytics and logs.
- Keep link tokens short-lived and single use where possible.

## Customer API Keys Done Properly

If your product offers an API, the keys you give customers deserve special care, because they often grant broad access without any further login. A solid design:

- Generate keys with at least 256 bits of randomness and a recognisable prefix, such as `ls_live_`, so leaked keys can be detected by secret scanners.
- Show the full key only once at creation. Store its hash and the last four characters for display.
- Let customers create several keys with names, scopes and optional expiry, so each integration has its own key.
- Record when each key was last used, and let customers revoke keys instantly.
- Separate test and live keys, with test keys unable to touch real data or payments.
- Rate limit per key and alert on unusual usage.

These features look like enterprise polish, but they are what customers' developers expect, and they turn a leaked key from a crisis into a quick revocation.

## Reviewing Your Codebase

Search for `Math.random`, `Date.now()` used in identifiers, `toString(36)`, `nanoid` configurations with short lengths, sequential IDs in public URLs and any custom token or code generation. For each, ask: is this value used to grant access or prove identity? If yes, replace it with a secure source and review length, storage, expiry and attempt limits.

Also check third-party packages: older or unmaintained libraries for generating IDs may use weak sources. Prefer the platform's crypto APIs.

## A Worked Example: Guessable Team Invites

A project management SaaS generated invite links as `/invite/` followed by eight characters from `Math.random().toString(36)`. Invites never expired and could be used multiple times. Anyone who obtained one link could forward it, and with modest automation, an attacker could try many codes per minute against the unthrottled endpoint and eventually land on a valid invite to an unknown organisation.

The fix: invites now use 32 random bytes from the Web Crypto API, stored as a hash with the target organisation, role and the invited email address. They expire after seven days, are consumed on use and require the accepting user's verified email to match the invite. The endpoint is rate limited, and owners can see and revoke pending invites.

## Prompting AI Tools for Secure Tokens

Add a project rule: "For any token, code, key or identifier that grants access, use crypto.getRandomValues, crypto.randomUUID or Node crypto.randomBytes with at least 128 bits of randomness. Never use Math.random or timestamps. Store hashes of tokens, add expiry and single use, and rate limit verification." Review generated code for these points whenever invites, sharing or API keys are added.

## Common Mistakes With Tokens

- `Math.random()` or timestamps for anything security related.
- Short codes without attempt limits.
- Tokens stored in plain text in readable tables.
- Invites and share links that never expire.
- Tokens not bound to purpose, account or organisation.
- Tokens left in URLs, logs and analytics.

## How LaunchStudio Helps

In a Launch Ready project, we find every token, code and key your app generates, replace weak generation with secure APIs, introduce hashing, expiry, binding and revocation, add rate limits and clean tokens out of logs and URLs. For customer API keys, we implement a proper key management screen.

LaunchStudio is backed by Manifera's 120+ engineers, who build authentication and API access for business platforms. Meet us at Herengracht 420 in Amsterdam, or at Manifera's offices on Tras Street in Singapore and Pho Quang Street in Ho Chi Minh City. Explore [Manifera's technology stack](https://www.manifera.com/about-us/manifera-technologies/) or [book a free 15-minute call](https://launchstudio.eu/en/).

## Real example

### An AI-Native Founder in Action: Share Links That Could Be Counted

Marieke Kroes built a platform for interior designers around Amersfoort and Zeist in Lovable with Supabase. Designers create mood boards and quotes and share them with clients through links, so clients do not need an account. A designer noticed in her analytics that someone had opened dozens of share links she had never sent, all within a few minutes.

LaunchStudio found that share links used a six-character code generated with `Math.random()` and that the lookup endpoint had no rate limit. Codes never expired, and the same mechanism was used for quotes containing client names, addresses and prices. An automated script had been trying codes and found several valid ones. The platform's API keys for a calendar integration were also generated with `Math.random()` and stored in plain text.

The team replaced share codes with 256-bit tokens from the Web Crypto API, stored as hashes with the owning designer, an expiry chosen by the designer and a revoke button. Old links were invalidated after designers were notified and could reissue them with one click. The lookup endpoint is rate limited and logs failed attempts. API keys were regenerated securely, stored as hashes with visible prefixes and rotated for every customer. Affected designers were informed about which boards had been accessed so they could contact their clients.

**Result:** Share links can no longer be guessed, designers control how long each link lives and the platform passed a review by a design agency group's IT partner.

> *"I thought a short code was enough because nobody would type random letters. Scripts do exactly that, thousands of times a minute."*
> - **Marieke Kroes, Founder, MoodDeel (Amersfoort)**

**Cost & Timeline:** €1,800 Launch Ready project, completed in 5 working days.

## Frequently Asked Questions

### Why shouldn't I use Math.random for tokens?

Math.random is not cryptographically secure and its output can be predictable. Use crypto.getRandomValues, crypto.randomUUID or Node's crypto.randomBytes for anything that grants access.

### How long should a secure token be?

For links and keys, use at least 128 bits of randomness, and 256 bits is common. Short human-typed codes need expiry and strict attempt limits to compensate.

### Should I store API keys and tokens in plain text?

No. Store a hash of long-lived tokens such as API keys and show the token to the user only once. Hash short-lived tokens too where practical.

### How does Manifera handle tokens and keys in client systems?

Manifera's engineers use secure generation, hashed storage, expiry, scoping and revocation for tokens and API keys. LaunchStudio applies the same practices to AI-built apps.

### Do weak tokens affect SEO?

They can. CEO Herre Roelevink notes that guessable share links can expose private pages that search engines then find and index, which is both a privacy and a reputational problem.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Why shouldn't I use Math.random for tokens?",
      "acceptedAnswer": { "@type": "Answer", "text": "It is not cryptographically secure; use the crypto APIs instead." }
    },
    {
      "@type": "Question",
      "name": "How long should a secure token be?",
      "acceptedAnswer": { "@type": "Answer", "text": "At least 128 bits; short codes need expiry and attempt limits." }
    },
    {
      "@type": "Question",
      "name": "Should I store API keys and tokens in plain text?",
      "acceptedAnswer": { "@type": "Answer", "text": "No, store hashes and show the token only once." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera handle tokens and keys in client systems?",
      "acceptedAnswer": { "@type": "Answer", "text": "Secure generation, hashing, expiry, scoping and revocation." }
    },
    {
      "@type": "Question",
      "name": "Do weak tokens affect SEO?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, guessable links can lead to private pages being indexed." }
    }
  ]
}
</script>