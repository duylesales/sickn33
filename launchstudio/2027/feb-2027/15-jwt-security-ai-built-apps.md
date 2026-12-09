---
Title: "JWT Security in AI-Built Apps: Expiry, Storage and Verification Mistakes"
Keywords: jwt security in ai-built apps, jwt verification mistakes, supabase jwt security, jwt storage localstorage cookie, jwt best practices rfc 8725, LaunchStudio, Manifera
Buyer Stage: Awareness
Target Persona: Technical Solo Founder / Indie Hacker
---

# JWT Security in AI-Built Apps: Expiry, Storage and Verification Mistakes

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "JWT Security in AI-Built Apps: Expiry, Storage and Verification Mistakes",
  "description": "A guide to JWT security in apps built with Lovable, Bolt, Cursor or v0: what a JWT proves and what it does not, the verification mistakes AI-generated code makes, algorithm and audience checks, expiry and refresh, where to store tokens, what to put in claims, protecting the Supabase JWT secret and signing keys, and testing your token handling.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-02-07",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/jwt-security-ai-built-apps" },
  "citation": [
    { "@type": "CreativeWork", "name": "RFC 8725: JSON Web Token Best Current Practices", "url": "https://www.rfc-editor.org/rfc/rfc8725" },
    { "@type": "CreativeWork", "name": "RFC 7519: JSON Web Token (JWT)", "url": "https://www.rfc-editor.org/rfc/rfc7519" },
    { "@type": "CreativeWork", "name": "OWASP Cheat Sheet Series: JSON Web Token", "url": "https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_for_Java_Cheat_Sheet.html" },
    { "@type": "CreativeWork", "name": "Supabase Docs: JSON Web Tokens", "url": "https://supabase.com/docs/guides/auth/jwts" },
    { "@type": "CreativeWork", "name": "Supabase Docs: JWT Signing Keys", "url": "https://supabase.com/docs/guides/auth/signing-keys" },
    { "@type": "CreativeWork", "name": "PortSwigger Web Security Academy: JWT Attacks", "url": "https://portswigger.net/web-security/jwt" }
  ]
}
</script>

JWT security in AI-built apps is a topic most founders never think about, because the tools handle login for them. Supabase Auth issues JSON Web Tokens, Lovable and Bolt wire them into the client and everything works. The problems appear in the code AI generates around those tokens: Edge Functions that decode a token without verifying it, API routes that trust a user ID from the token's payload without checking the signature, tokens stored where any script can read them and custom claims that grant admin rights to anyone who can edit a token.

This guide explains what a JWT does and does not prove, the verification mistakes we find most often in AI-generated code and how to handle tokens safely in a Supabase-based app.

## Key Takeaways

- **Decoding is not verifying.** Anyone can read and edit a JWT's payload; only signature verification proves it is genuine.
- **Verify algorithm, issuer, audience and expiry**, as recommended in RFC 8725, not just the signature.
- **Never trust claims for authorisation that users can influence**, such as user metadata.
- **Keep access tokens short-lived** and rely on refresh tokens handled by the auth library.
- **Protect the Supabase JWT secret or signing keys** like your most sensitive credential.
- **Test token handling** with expired, tampered and foreign tokens.

## What a JWT Is and What It Proves

RFC 7519 defines a JWT as a compact way to represent claims between two parties. A typical token has three parts: a header naming the algorithm, a payload with claims such as the user ID (`sub`), expiry (`exp`) and role, and a signature. The header and payload are only Base64URL encoded, not encrypted. Anyone holding the token can read them, and anyone can create a token with any payload they like.

What makes a JWT trustworthy is the signature. If your server verifies that the signature was created with the expected key and algorithm, it knows the token was issued by your auth server and has not been modified. Without verification, the payload is just text a client sent you.

## Mistake 1: Decoding Instead of Verifying

The most dangerous pattern we find in AI-generated Edge Functions and API routes looks like this: read the `Authorization` header, decode the JWT with a library's decode function, take `sub` as the user ID and proceed. Decode functions do not check the signature. An attacker can take their own token, change `sub` to another user's ID, re-encode it and act as that user.

The fix depends on your setup:

- In Supabase Edge Functions, create a Supabase client with the user's token and call the auth methods that validate the token with the auth server or verify the signature, rather than reading claims manually.
- If you verify yourself, use a library's verify function with the expected key, and fail closed on any error.
- Supabase's server-side guidance warns against trusting session data read from storage on the server without validation. Follow it.

## Mistake 2: Accepting Any Algorithm

RFC 8725, the JWT best current practices document, recommends that applications only accept the algorithms they expect. Historically, libraries that read the algorithm from the token header could be tricked into accepting unsigned tokens with `alg: none`, or into verifying an asymmetric token with a symmetric algorithm using the public key as a secret. PortSwigger's Web Security Academy documents these and other JWT attacks.

Modern libraries are safer by default, but generated code sometimes passes options that weaken checks. Always specify the allowed algorithms explicitly in your verification call.

## Mistake 3: Ignoring Issuer, Audience and Expiry

A token that is correctly signed may still not be meant for your service. RFC 8725 recommends validating the issuer (`iss`) and audience (`aud`) claims, so a token issued for one purpose cannot be reused elsewhere. Expiry (`exp`) must be checked too, with a small allowance for clock differences. Most verify functions check expiry automatically; issuer and audience often need to be passed as options.

If you run several services or environments, make sure a staging token cannot be used against production. Separate projects with separate keys achieve this naturally.

## Mistake 4: Trusting Claims Users Can Change

Supabase tokens can include user metadata. Some metadata can be updated by the user themselves through the client library. AI-generated code sometimes stores a role or plan in user-editable metadata and then checks `user_metadata.role === 'admin'` in policies or functions. A user can set their own metadata to `admin`.

Authorisation data belongs in places users cannot change: a table protected by Row Level Security, app metadata that only the server can set or custom claims added by a server-side hook from trusted tables. The Supabase JWT documentation describes the claims Supabase issues and their meaning; use them deliberately.

| Claim source | Can the user change it? | Use for authorisation? |
| --- | --- | --- |
| `sub` (user ID), verified token | No | Yes |
| `role` set by Supabase (authenticated, anon) | No | Yes, as a coarse check |
| User metadata editable by the client | Yes | No |
| App metadata set by the server | No | Yes, carefully |
| Custom claims from a server-side hook | No | Yes, if kept in sync |
| Values in request body or query string | Yes | Never |

## Mistake 5: Long-Lived Tokens and Missing Revocation

JWTs are valid until they expire, even if the user logs out or is removed from an organisation, unless you add extra checks. Short-lived access tokens, typically valid for an hour or less, limit that window. Refresh tokens, handled by the Supabase client, obtain new access tokens and can be revoked on logout or password change.

Generated code sometimes extends token lifetimes to "fix" users being logged out, or caches tokens in ways that bypass refresh. Keep access tokens short. For sensitive actions, such as changing billing details or deleting an organisation, check current membership and status in the database rather than relying only on claims in the token.

## Mistake 6: Storing Tokens Where Scripts Can Read Them

Browser-based apps must store tokens somewhere. Local storage is readable by any JavaScript on the page, so an XSS vulnerability lets an attacker steal tokens. HttpOnly cookies are not readable by scripts but need CSRF protection for state-changing requests. Each approach has trade-offs, and the OWASP JWT cheat sheet discusses them.

For many Supabase single-page apps, the client library's default storage is acceptable when XSS is taken seriously: a Content Security Policy, escaping of user content and careful use of third-party scripts. For server-rendered apps, cookie-based sessions with Supabase's server-side helpers are often a better fit. What matters most is that you know where tokens live and have defences for the corresponding attack.

Never put tokens in URLs, where they end up in logs, browser history and referrer headers.

## Mistake 7: Leaking the JWT Secret or Signing Keys

With Supabase's legacy setup, a single JWT secret signs all tokens. Anyone who has it can create tokens for any user, including tokens with the service role that bypass Row Level Security entirely. Supabase now supports asymmetric signing keys, described in its signing keys documentation, where the private key stays with Supabase and services verify tokens with a public key. That reduces the damage of exposed verification material and allows key rotation.

Check that the JWT secret never appears in frontend code, repositories, logs or AI tool chats. If it has been exposed, rotate it, which invalidates existing sessions, and review logs for misuse. Consider migrating to asymmetric signing keys.

## A Worked Example: The Function That Trusted the Payload

A marketplace's Edge Function for releasing payouts decoded the caller's JWT, read `sub` and `user_metadata.role` and released a payout if the role was `admin`. A curious seller edited their own metadata through the Supabase client to set the role to admin, then called the function with a token whose payload they had modified, with the signature unchanged. Because the function only decoded the token, both tricks worked in testing.

The fix: the function now creates a Supabase client with the caller's token and validates it with the auth server, checks admin status in an `admin_users` table protected by RLS and requires a recent login for payout actions. A test with a tampered token now fails with 401.

## Testing Your Token Handling

Add these checks to your test plan for every function and API route that requires authentication:

1. No token: must return 401.
2. Expired token: must return 401.
3. Token with modified payload and original signature: must return 401.
4. Token signed with a different key or from another project: must return 401.
5. Valid token for a user without permission: must return 403 or not found.
6. Valid token after the user was removed from the organisation: sensitive actions must fail.

These tests take an afternoon to write and protect every future change.

## Logging Without Leaking

Tokens are credentials. Logging full Authorization headers, or entire request objects that include them, puts working tokens into log storage where more people and tools can read them. Log the user ID after verification, not the token. Configure your logging and error tracking to scrub headers and cookies. If tokens were logged in the past, treat those logs as sensitive and shorten their retention.

## Questions to Ask Your Developer or AI Tool

If you are not technical, you can still check the basics by asking these questions and expecting precise answers:

1. Which functions and routes require a logged-in user, and how does each one verify the token?
2. Where do we check whether the user is allowed to perform this specific action, beyond being logged in?
3. Where are roles stored, and can a user change their own role?
4. How long are access tokens valid, and what happens on logout or password change?
5. Where are the JWT secret or signing keys stored, and who has access?
6. Which tests prove that a tampered or expired token is rejected?

Vague answers such as "Supabase handles that" are a signal to look closer. Supabase handles issuing tokens; your code decides how they are checked.

## Common Mistakes in AI-Generated Token Code

- Decode functions used where verify functions are needed.
- No explicit algorithm, issuer or audience checks in custom verification.
- Roles stored in user-editable metadata.
- Access token lifetimes extended to avoid "annoying" logouts.
- Tokens passed in query strings.
- JWT secrets copied into frontend environment variables.

## How LaunchStudio Helps

In a Launch Ready project, we review every function and route that handles tokens, replace decoding with proper verification, move authorisation data out of user-editable claims, configure token lifetimes, check storage and CSP, rotate exposed secrets and add tests for tampered and expired tokens. We can also help you migrate to asymmetric signing keys.

LaunchStudio is backed by Manifera's 120+ engineers, who design authentication and authorisation for business systems with strict security requirements. Meet us at Herengracht 420 in Amsterdam; development is done at Manifera's centre on Pho Quang Street in Ho Chi Minh City. Read [about Manifera](https://www.manifera.com/about-us/) or [send us your app link](https://launchstudio.eu/#contact).

## Real example

### An AI-Native Founder in Action: Any Tenant Could Approve Their Own Repairs

Floris Haaksma built a maintenance platform for housing cooperatives around Zwolle and Meppel in Cursor with Supabase. Tenants report repairs, the cooperative's caretakers approve them and contractors receive work orders. During a pilot, a technically curious tenant reported to the cooperative that he could approve his own repair requests.

LaunchStudio's review found that the approval Edge Function decoded the JWT with a decode helper instead of verifying it and checked `user_metadata.role === 'caretaker'`. User metadata was editable from the client, so any tenant could set their role. Two other functions used the same pattern. The JWT secret appeared in an old commit in the repository, and the access token lifetime had been raised to a week to stop caretakers being logged out on their tablets.

The team rotated the JWT secret and migrated the project to asymmetric signing keys, replaced all decode calls with verified authentication, moved roles to a memberships table protected by RLS and restored a one-hour access token lifetime with refresh tokens, which kept caretakers logged in without long-lived access tokens. Automated tests now try tampered, expired and foreign tokens against every protected function.

**Result:** Self-approval and similar escalations are no longer possible, and the cooperative's board approved rollout to all its buildings after reviewing the test results.

> *"A tenant found the problem before anyone malicious did. I was lucky, and now I do not have to rely on luck."*
> - **Floris Haaksma, Founder, HuisHerstel (Zwolle)**

**Cost & Timeline:** €2,300 Launch Ready project, completed in 6 working days, with secret rotation on the first day.

## Frequently Asked Questions

### Is decoding a JWT enough to know who the user is?

No. Decoding only reads the payload, which anyone can modify. You must verify the signature, algorithm, issuer, audience and expiry before trusting any claim.

### Should I store user roles in Supabase user metadata?

Not in metadata the user can edit. Store roles in RLS-protected tables, server-set app metadata or claims added by a server-side hook.

### Where should I store JWTs in the browser?

Either works with the right defences: local storage requires strong XSS protection, while HttpOnly cookies require CSRF protection. Never put tokens in URLs.

### How does Manifera approach authentication security?

Manifera's engineers verify tokens strictly, keep authorisation data server-side, rotate keys and test with tampered and expired tokens. LaunchStudio applies this to AI-built apps.

### Does authentication security matter for SEO or AI visibility?

Indirectly. CEO Herre Roelevink notes that security incidents damage reputation quickly, and AI assistants and search results increasingly surface news and reviews about breaches when people research a product.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Is decoding a JWT enough to know who the user is?",
      "acceptedAnswer": { "@type": "Answer", "text": "No, only signature verification with claim checks proves identity." }
    },
    {
      "@type": "Question",
      "name": "Should I store user roles in Supabase user metadata?",
      "acceptedAnswer": { "@type": "Answer", "text": "No, use RLS-protected tables or server-controlled claims." }
    },
    {
      "@type": "Question",
      "name": "Where should I store JWTs in the browser?",
      "acceptedAnswer": { "@type": "Answer", "text": "Local storage with strong XSS defences or HttpOnly cookies with CSRF protection." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera approach authentication security?",
      "acceptedAnswer": { "@type": "Answer", "text": "Strict verification, server-side authorisation, key rotation and negative tests." }
    },
    {
      "@type": "Question",
      "name": "Does authentication security matter for SEO or AI visibility?",
      "acceptedAnswer": { "@type": "Answer", "text": "Indirectly, because breaches damage the reputation that search and AI reflect." }
    }
  ]
}
</script>