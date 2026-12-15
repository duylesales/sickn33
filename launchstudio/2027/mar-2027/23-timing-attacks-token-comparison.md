---
Title: "Timing Attacks on Token Comparison: Constant-Time Checks for Webhooks, API Keys and Reset Codes"
Keywords: timing attacks on token comparison, constant time comparison, timingsafeequal node, webhook signature verification, cwe-208 timing discrepancy, LaunchStudio, Manifera
Buyer Stage: Awareness
Target Persona: AI-Native Founder (Non-Technical)
---

# Timing Attacks on Token Comparison: Constant-Time Checks for Webhooks, API Keys and Reset Codes

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Timing Attacks on Token Comparison: Constant-Time Checks for Webhooks, API Keys and Reset Codes",
  "description": "A plain-language explanation of timing attacks on token comparison in AI-generated code: why comparing secrets with === can leak information, where it matters in webhook signatures, API keys and reset codes, how to use constant-time comparison in Node and Supabase Edge Functions, and the related mistakes that matter even more.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-03-12",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/timing-attacks-token-comparison" },
  "citation": [
    { "@type": "CreativeWork", "name": "MITRE CWE-208: Observable Timing Discrepancy", "url": "https://cwe.mitre.org/data/definitions/208.html" },
    { "@type": "CreativeWork", "name": "Node.js Docs: Crypto", "url": "https://nodejs.org/api/crypto.html" },
    { "@type": "CreativeWork", "name": "Stripe Docs: Webhooks", "url": "https://docs.stripe.com/webhooks" },
    { "@type": "CreativeWork", "name": "GitHub Docs: Validating Webhook Deliveries", "url": "https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries" },
    { "@type": "CreativeWork", "name": "Mailchimp Marketing API: Webhooks", "url": "https://mailchimp.com/developer/marketing/api-concepts/webhooks" }
  ]
}
</script>

Timing attacks on token comparison sound like something from a cryptography lecture, but the bug behind them is one line of code that appears in many apps built with Lovable, Bolt, v0 or Cursor: `if (signature === expectedSignature)`. It looks correct, it passes every test, and it compares the secret value in a way that can, under the right conditions, leak how many characters of a guess were right.

This article explains what a timing attack is, when it is a realistic risk and when it is mostly theoretical, how to compare secrets correctly in Node.js and Supabase Edge Functions, and which neighbouring mistakes in the same code usually matter even more. The fix itself is simple; knowing where to apply it is the useful part.

## Key Takeaways

- **Normal string comparison stops at the first different character.** That tiny difference in time can reveal information about a secret.
- **Use constant-time comparison for secrets**: webhook signatures, API key hashes, reset codes, one-time tokens and session identifiers compared in your own code.
- **Webhook providers ask for it explicitly.** GitHub, Stripe and Mailchimp all document constant-time comparison in their signature verification guidance.
- **In Node.js, use `crypto.timingSafeEqual`** on buffers of equal length, or verify HMACs with the Web Crypto `verify` function.
- **Prefer looking up hashes over comparing raw secrets**, and add rate limits so guessing is impractical anyway.
- **Do not stop at timing.** Parsing the body before verifying, accepting missing signatures and skipping timestamp checks are more common and more dangerous.

## What a Timing Attack Is

MITRE classifies the underlying weakness as CWE-208, Observable Timing Discrepancy: two different operations take measurably different amounts of time, and the difference reveals security-relevant information.

The classic example is string comparison. Most languages compare strings character by character and return as soon as they find a difference. Comparing `"abcdef"` with `"xbcdef"` stops after the first character; comparing it with `"abcdex"` checks five characters before stopping. If an attacker can submit many guesses and measure response times precisely enough, they can in theory discover a secret one character at a time: try all possibilities for the first character, keep the one that takes slightly longer, move to the next.

Constant-time comparison avoids this by always examining every byte, regardless of where the first difference is, so the time taken does not depend on how close a guess is.

## Is This a Real Risk for My App?

Honestly: over the internet, timing attacks are hard. Network delays, server load and cloud infrastructure add noise far larger than the nanoseconds a string comparison saves. Many practical demonstrations needed many requests from a nearby network. For a typical founder app, a timing attack on a webhook signature is not the most likely way to be breached.

So why bother? Three reasons:

1. **It costs nothing.** The fix is one function call. There is no trade-off.
2. **Attacker capabilities improve.** Measurements from the same cloud region, statistical techniques and endpoints without rate limits make attacks more feasible than intuition suggests.
3. **It signals that the rest of the code was written carefully.** Security reviewers and webhook providers check for it, and it is usually a sign that nearby mistakes are present too.

## Where Constant-Time Comparison Belongs

| Situation | What is compared | Why it matters |
| --- | --- | --- |
| Webhook signature verification | Computed HMAC versus header value | Forged webhooks can mark payments as paid or change data |
| API keys checked by direct comparison | Provided key versus stored key | A guessable key gives full API access |
| Password reset and email verification codes | Submitted code versus stored code | Account takeover |
| One-time links and invite tokens | Token from URL versus stored token | Unauthorised access to accounts or workspaces |
| Internal shared secrets | Header from a cron job or automation versus configured secret | Triggering internal actions |
| CSRF tokens validated in your own code | Form token versus session token | Cross-site request forgery |

Not every comparison needs it. Comparing a user ID from a verified session with a record owner, or comparing a status string, does not involve a secret. The rule of thumb: if the value is something an attacker should not be able to guess, compare it in constant time or avoid comparing it directly at all.

## How Webhook Providers Describe It

Webhook documentation from major providers is consistent. GitHub's guide on validating webhook deliveries recommends computing the HMAC of the payload with your secret and using a constant-time comparison rather than a plain equality operator. Mailchimp's webhook signing documentation tells developers to use a constant-time comparison function, naming examples such as `hash_equals` in PHP, `hmac.compare_digest` in Python and `crypto.timingSafeEqual` in Node, because a standard equality check leaks timing information. Stripe's official libraries perform the comparison for you in their webhook verification helpers, together with a timestamp tolerance check.

If you use a provider's official SDK to verify webhooks, you usually get correct comparison for free. AI-generated code often reimplements verification by hand, and that is where `===` slips in.

## Doing It Right in Node.js

Node's crypto module offers `timingSafeEqual(a, b)`, documented in the Node.js crypto reference. It compares two buffers in constant time. Two details trip people up:

- **Both inputs must be buffers or typed arrays of the same length.** If lengths differ, the function throws an error. Check lengths first and return false if they differ; revealing the length of an HMAC is not a problem, because it is fixed and public.
- **Compare like with like.** Convert both values to buffers using the same encoding, such as hex or base64, before comparing. Comparing a hex string buffer with a base64 string buffer always fails.

A clean pattern: compute the expected HMAC as bytes, decode the received signature from its encoding into bytes, check lengths, then call `timingSafeEqual`.

## Doing It Right in Supabase Edge Functions

Supabase Edge Functions run on Deno, which supports many Node APIs through compatibility layers, including the Node crypto module. Another elegant option avoids manual comparison entirely: Web Crypto's `crypto.subtle.verify` with an HMAC key. You import your webhook secret as an HMAC key, then ask Web Crypto to verify that the received signature matches the payload. The verification is designed to be performed safely by the platform, and your code never compares secrets itself.

## Better Still: Do Not Compare Raw Secrets

For values you store, such as API keys and reset tokens, the strongest design avoids direct comparison of the secret:

- **Store a hash of the token**, not the token itself. When a request arrives, hash the submitted value and look up the hash with a database index. The comparison happens inside the database on hashes, and a database leak does not expose usable tokens.
- **Split identifier and secret.** Some systems issue tokens with a public identifier part and a secret part. The identifier finds the record; the secret part is verified with a constant-time comparison of hashes.

Combined with rate limits, this makes guessing impractical regardless of timing.

## The Mistakes That Matter More

When we review hand-written verification code, timing is rarely the only issue. Look for these alongside it:

1. **Missing signature accepted.** Code checks the signature only if the header exists. An attacker simply omits it.
2. **Parsing before verifying.** The body is parsed as JSON and re-serialised before computing the HMAC, which breaks verification, so someone "fixes" it by disabling the check.
3. **No timestamp check.** Without a tolerance window, old valid webhooks can be replayed. Stripe and Mailchimp include timestamps in their signatures for this reason.
4. **Wrong secret.** The code uses an API key instead of the webhook signing secret, or a test secret in production.
5. **Verbose errors.** Responses explain exactly why verification failed, which helps attackers adjust.
6. **No rate limits.** Endpoints that accept unlimited attempts make every guessing attack easier, timing-based or not.

## Other Timing Leaks: Login and Account Enumeration

String comparison is not the only place where response time gives information away. A login endpoint that returns immediately when an email address is unknown, but takes half a second to check the password hash when the address exists, tells an attacker which accounts are registered, even if the error message is identical in both cases. The same pattern appears in password reset and sign-up endpoints that send an email only for existing users.

The difference here is large, often hundreds of milliseconds because password hashing is deliberately slow, so it is much easier to measure than a string comparison. Managed providers such as Supabase Auth take care of much of this. If you have custom login or reset code, make the slow path happen in every case, for example by hashing against a dummy value for unknown accounts, and send reset or verification emails asynchronously so the response time does not depend on whether an email was sent.

## One Shared Verification Helper

The most reliable fix is organisational rather than technical: write one helper for verifying signatures and secrets, test it well and use it everywhere. A function such as `verifyHmacSignature(rawBody, header, secret, toleranceSeconds)` that handles decoding, length checks, constant-time comparison, timestamp windows and missing headers removes the temptation for each new integration to invent its own check.

When you ask an AI assistant to add a new webhook later, point it at this helper explicitly. Generated code follows the patterns it sees in your codebase, so a good helper keeps paying off long after the review.

## Testing Your Verification Code

- Send a webhook without the signature header and confirm it is rejected.
- Send a valid payload with a signature for a slightly modified body and confirm rejection.
- Replay an old valid delivery and confirm the timestamp check rejects it.
- Send signatures of different lengths and confirm the code returns false rather than crashing.
- Search the codebase for `===` or `==` near words like signature, token, secret, hash or code, and review each hit.

## Common Mistakes in AI-Generated Comparisons

- `===` used to compare signatures, tokens and codes.
- `timingSafeEqual` called on unequal lengths without a guard, causing crashes.
- Hand-written webhook verification where an official SDK helper exists.
- Raw tokens stored in the database and compared directly.
- Verification that silently passes when headers are missing.

## How LaunchStudio Helps

In a Launch Ready project, we review every place your app verifies secrets, replace hand-written checks with official SDK helpers or constant-time comparisons, add timestamp tolerance and missing-header handling, move stored tokens to hashed lookups and add rate limits. Your Lovable, Bolt or Cursor app keeps working; its trust checks become correct.

LaunchStudio is powered by Manifera, a software development company with more than 11 years of experience in secure web development. Meet the team at Herengracht 420 in Amsterdam, with development at Manifera's centre on Pho Quang Street in Ho Chi Minh City. See [Manifera's custom software development](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call with LaunchStudio](https://launchstudio.eu/en/).

## Example Scenario

### An AI-Native Founder in Action: Five Webhook Endpoints, Five Different Checks

*Illustrative scenario: a composite of issues LaunchStudio commonly finds in projects like this, not a specific client.*

A founder in Zaandam runs a subscription box service built with Cursor and Supabase. Over a year, the AI added webhook handlers for payments, shipping, email, reviews and a CRM. Before an investor's technical due diligence, the founder asks for a review of how these endpoints are protected.

The review finds five different verification approaches: two compare signatures with `===`, one skips verification when the header is missing, one parses JSON before computing the HMAC and has the check commented out, and one has no verification at all. Password reset codes are stored in plain text and compared directly, with no rate limit.

The fix replaces payment and email verification with the providers' official helpers, implements a shared verification function using Web Crypto for the others with timestamp tolerance, rejects missing headers, hashes reset codes and adds rate limits to the reset endpoint.

**Result:** every webhook endpoint uses one tested verification path, and the due diligence report lists no open issues in this area.

**Cost & Timeline:** within the Launch Ready range (from €800 to €3,500, fixed price), typically a few days.

## Frequently Asked Questions

### (Scenario: a webhook handler written by AI) Why is comparing signatures with === a problem?

Normal comparison stops at the first different character, so the response time can reveal how much of a guess was correct. Constant-time comparison always checks every byte. The fix is trivial, and webhook providers explicitly recommend it.

### (Scenario: a Node.js backend) How do I compare secrets in constant time in Node?

Convert both values to buffers with the same encoding, return false if their lengths differ and then call crypto.timingSafeEqual. It throws an error on unequal lengths, so the length check is required.

### (Scenario: Supabase Edge Functions on Deno) What is the simplest safe way to verify an HMAC signature?

Use Web Crypto: import the secret as an HMAC key and call crypto.subtle.verify with the received signature and the raw body. Or use the provider's official SDK helper if it supports Deno.

### (Scenario: due diligence before fundraising) How does Manifera review authentication code for clients?

Manifera's engineers check how every secret is generated, stored, compared and rate limited, replace custom code with proven libraries and add tests for failure cases. LaunchStudio applies the same review to AI-built apps.

### (Scenario: limited development time) Are timing attacks my biggest risk?

Usually not. Missing signature checks, parsing before verification, no replay protection and no rate limits are more common and more serious. Fix those together with constant-time comparison.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Why is comparing signatures with === a problem?",
      "acceptedAnswer": { "@type": "Answer", "text": "It can leak through timing how much of a guess was right; use constant-time comparison." }
    },
    {
      "@type": "Question",
      "name": "How do I compare secrets in constant time in Node?",
      "acceptedAnswer": { "@type": "Answer", "text": "Use crypto.timingSafeEqual on equal-length buffers with a length check first." }
    },
    {
      "@type": "Question",
      "name": "What is the simplest safe way to verify an HMAC signature?",
      "acceptedAnswer": { "@type": "Answer", "text": "Use Web Crypto's crypto.subtle.verify or the provider's official helper." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera review authentication code for clients?",
      "acceptedAnswer": { "@type": "Answer", "text": "Checking generation, storage, comparison and rate limits of secrets, using proven libraries and tests." }
    },
    {
      "@type": "Question",
      "name": "Are timing attacks my biggest risk?",
      "acceptedAnswer": { "@type": "Answer", "text": "Usually not; missing checks, replay and no rate limits matter more, so fix them together." }
    }
  ]
}
</script>
