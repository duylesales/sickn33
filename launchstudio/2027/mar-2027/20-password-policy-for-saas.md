---
Title: "Password Policy for SaaS: What NIST SP 800-63B Now Recommends and How to Apply It in Supabase"
Keywords: password policy for saas, nist 800-63b password guidelines, leaked password protection supabase, password hashing argon2id, minimum password length 15, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: AI-Native Founder (Non-Technical)
---

# Password Policy for SaaS: What NIST SP 800-63B Now Recommends and How to Apply It in Supabase

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Password Policy for SaaS: What NIST SP 800-63B Now Recommends and How to Apply It in Supabase",
  "description": "A modern password policy for SaaS products built with Lovable, Bolt or Cursor: the current NIST SP 800-63B guidance on length, blocklists, composition rules and expiry, leaked password protection in Supabase, password hashing according to OWASP, rate limiting, password managers, reset flows and when to add MFA or passkeys.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-03-10",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/password-policy-for-saas" },
  "citation": [
    { "@type": "CreativeWork", "name": "NIST SP 800-63B: Authentication and Authenticator Management", "url": "https://pages.nist.gov/800-63-4/sp800-63b.html" },
    { "@type": "CreativeWork", "name": "OWASP Cheat Sheet: Password Storage", "url": "https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html" },
    { "@type": "CreativeWork", "name": "OWASP Cheat Sheet: Authentication", "url": "https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Password Security", "url": "https://supabase.com/docs/guides/auth/password-security" },
    { "@type": "CreativeWork", "name": "Have I Been Pwned: API v3", "url": "https://haveibeenpwned.com/API/v3" }
  ]
}
</script>

A password policy for SaaS often gets written by accident. The AI builder adds a sign-up form with a rule like "at least 8 characters, one uppercase letter, one number, one symbol", and that becomes your policy. It looks strict, and enterprise customers sometimes even ask for it. Yet current guidance from the US National Institute of Standards and Technology says almost the opposite: length matters most, blocklists of common and compromised passwords are mandatory, and composition rules and forced periodic changes should not be imposed.

This guide explains what NIST SP 800-63B, in its current revision, recommends for passwords, how to apply those recommendations in a Supabase-based app, how passwords should be stored and what else protects accounts better than any complexity rule.

## Key Takeaways

- **Length beats complexity.** NIST requires a minimum of 15 characters for passwords used as the only factor, and at least 8 when the password is part of multi-factor authentication.
- **Block common and compromised passwords.** Verifiers must compare new passwords against a blocklist and explain why a password is rejected.
- **No composition rules, no forced periodic changes.** NIST says verifiers shall not require mixtures of character types or periodic password changes, but must force a change when there is evidence of compromise.
- **Allow long passwords and paste.** Support at least 64 characters and let password managers work.
- **Store passwords with a slow, salted hash** such as Argon2id or bcrypt, as OWASP recommends. Supabase Auth handles this for you.
- **Rate limit and add MFA.** No password policy compensates for unlimited guessing or a phished password.

## What NIST SP 800-63B Says Now

NIST Special Publication 800-63B covers authentication and authenticator management. It is written for US federal systems, but it is the most widely cited reference for password rules worldwide, and many European security questionnaires refer to it. The current revision, published as part of the 800-63-4 suite, contains clear "shall" and "should" statements on passwords:

| Topic | NIST guidance |
| --- | --- |
| Minimum length | At least 15 characters when the password is used alone; at least 8 when used as part of multi-factor authentication |
| Maximum length | Should permit at least 64 characters |
| Characters | Should accept all printing ASCII characters and spaces; Unicode should be accepted, with normalisation |
| Composition rules | Shall not impose other composition rules, such as mixtures of character types |
| Blocklist | Shall compare new passwords against a blocklist of commonly used, expected or compromised values and give the reason for rejection |
| Periodic changes | Shall not require periodic changes; shall force a change on evidence of compromise |
| Hints | Shall not allow password hints accessible to unauthenticated users |
| Truncation | Shall verify the entire password, not a truncated version |

The reasoning is practical. Composition rules produce predictable patterns such as "Summer2027!", which attackers try first. Forced expiry leads to small, guessable changes. Long passphrases and password managers produce stronger secrets, and blocklists stop the most common choices outright.

## What This Means for Your Sign-Up Form

A NIST-aligned sign-up form for a typical SaaS product looks surprisingly simple:

- One password field with a "show password" toggle.
- A minimum length, ideally 15 characters if you do not require MFA, and never below 8.
- No requirement for uppercase, digits or symbols.
- A check against leaked and common passwords, with a clear message such as "This password has appeared in a data breach. Please choose another."
- A strength meter that rewards length, optional but helpful.
- Paste allowed, so password managers work.
- Correct `autocomplete` attributes, such as `new-password` and `current-password`, so browsers offer to generate and save strong passwords.

Founders sometimes worry that 15 characters will annoy users. In practice, a passphrase of four ordinary words is easy to remember and long enough, and users with password managers do not notice at all. If friction matters for your audience, the better option is to offer MFA or passkeys and then allow the 8-character minimum NIST permits for multi-factor use.

## Applying the Policy in Supabase

Supabase Auth's password security documentation lists the settings available in your project's Auth configuration:

1. **Minimum password length.** Supabase advises that anything under 8 characters is not recommended. Set it to match your policy.
2. **Required characters.** Supabase lets you require certain character types. Following NIST, leave this off.
3. **Leaked password protection.** Supabase Auth can reject passwords found in the Have I Been Pwned Pwned Passwords database. According to the documentation, this feature is available on the Pro plan and above.
4. **Reauthentication for password changes**, so a stolen session cannot silently change the password.

If you are on a plan without leaked password protection, or use a different auth provider, you can implement the check yourself in a sign-up Edge Function using the Pwned Passwords range API, which uses k-anonymity: you send only the first five characters of the password's SHA-1 hash and compare the returned suffixes locally, so the password itself never leaves your server.

Also check your frontend. Lovable often generates client-side rules that contradict the server settings, such as requiring a symbol. Align them, and remember that the server is the authority.

## How Passwords Should Be Stored

If you use Supabase Auth, Auth0, Clerk or a similar provider, password storage is handled for you with a proper algorithm. Problems appear when an AI-generated app implements its own login, for example a custom `users` table with a `password` column.

The OWASP Password Storage Cheat Sheet recommends:

- **A slow, salted, memory-hard hash:** Argon2id first, scrypt or bcrypt as alternatives, with parameters tuned so hashing takes a noticeable fraction of a second on your server.
- **Never plain text, never reversible encryption, never fast hashes** such as MD5 or plain SHA-256 for passwords.
- **Unique salts per password**, which modern algorithms handle automatically.
- **Optional pepper**, a secret stored outside the database, for additional protection if the database leaks.

If you find a custom password table in your codebase, the safest move is usually migrating to your auth provider's built-in system rather than fixing the custom code.

## Rate Limiting and Account Protection

The strongest password policy fails if attackers can try millions of guesses. NIST's guidance assumes rate limiting of failed attempts, and the OWASP Authentication Cheat Sheet describes protections against brute force and credential stuffing.

- Rate limit sign-in attempts per account and per IP address. Supabase Auth has built-in rate limits for authentication endpoints; review them in your project.
- Add bot protection such as a challenge on repeated failures.
- Use generic error messages, such as "Incorrect email or password", that do not reveal whether an account exists.
- Notify users by email about sign-ins from new devices or password changes.

## Password Resets Are Part of the Policy

Attackers often skip the password entirely and go through the reset flow. A good policy covers it:

- Reset links expire quickly and work once.
- Requesting a reset does not reveal whether the email is registered.
- Setting a new password applies the same rules: length, blocklist, no composition requirements.
- Existing sessions are ended after a reset, except the current one.
- The user receives a confirmation email after a password change.

## When Passwords Are Not Enough

For many B2B products, the most effective policy decision is offering, and for admin roles requiring, multi-factor authentication. Supabase Auth supports MFA with authenticator apps. Passkeys, based on WebAuthn, remove passwords for users who adopt them and resist phishing. Single sign-on with Microsoft or Google moves password handling to the customer's identity provider, which business customers often prefer.

A practical tiering:

| Account type | Recommendation |
| --- | --- |
| Consumers and small customers | Password of 15+ characters with leaked password check, optional MFA or passkey |
| Business users | MFA offered and encouraged, SSO available |
| Admins and staff with access to many customers | MFA required, ideally phishing-resistant |

## What to Tell Enterprise Customers

Security questionnaires sometimes ask whether you enforce complexity rules and 90-day expiry. Answer honestly and confidently: "Our password policy follows NIST SP 800-63B: minimum length of 15 characters for single-factor use, blocklist of common and breached passwords, no arbitrary composition rules or periodic expiry, rate limiting, and MFA available for all users and required for administrators." Most security reviewers recognise this as current best practice. If a customer contractually requires something different, discuss it, but do not silently downgrade your policy for everyone.

## Migrating Existing Users to a New Policy

Changing the rules raises an obvious question: what about the users who already have passwords under the old policy? Forcing everyone to reset on the same day creates support chaos and trains users to click password reset emails, which is exactly what phishers want. A gentler approach works better.

Apply the new rules to every new password from today: sign-ups, resets and voluntary changes. For existing passwords, check them against the breached password list at the next successful login, when your server briefly has the plain password in memory. If it appears in a breach, require a change right then, with a clear explanation. Users with acceptable passwords simply continue.

If you are migrating from a custom password table with weak hashing to a proper auth provider, use the same moment: verify the password against the old hash at login, then store it with the new algorithm and delete the old hash. After a few months, contact the remaining users who never logged in and ask them to reset, then remove the legacy hashes entirely.

Communicate the change in your changelog or a short email, framed as a benefit: "You can now use longer passphrases and paste from your password manager." Users notice fewer frustrating rules far more than they notice the security improvement underneath.

## Testing Your Policy

- Try "Password123!" and confirm it is rejected as common or breached.
- Try a long passphrase without symbols or capitals and confirm it is accepted.
- Paste a 64-character password from a password manager and confirm it works for sign-up and login.
- Check that client and server rules match.
- Trigger many failed logins and confirm rate limiting.
- Run a reset and confirm old sessions end.

## Common Mistakes in AI-Built Password Handling

- Complexity rules copied from old templates, with short minimum lengths.
- No check against breached passwords.
- Paste blocked on password fields.
- Maximum lengths of 16 or 20 characters.
- Custom password tables with fast or no hashing.
- Client rules that differ from server rules.
- No rate limiting on login and reset endpoints.

## How LaunchStudio Helps

In a Launch Ready project, we align your password policy with current NIST guidance, configure Supabase Auth settings and leaked password protection, remove contradictory client rules, migrate custom password storage to your auth provider, review rate limits and reset flows and add MFA for admin accounts. Your Lovable or Bolt sign-up screens stay familiar.

Unlike freelancers, LaunchStudio is backed by Manifera, trusted by organisations such as Vodafone, TNO and CFLW. Meet the team at Herengracht 420 in Amsterdam, with development at Manifera's centre on Pho Quang Street in Ho Chi Minh City. See [Manifera's custom software development](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call with LaunchStudio](https://launchstudio.eu/en/).

## Example Scenario

### An AI-Native Founder in Action: Strict Rules, Weak Passwords

*Illustrative scenario: a composite of issues LaunchStudio commonly finds in projects like this, not a specific client.*

A founder in Venlo runs an HR tool for small logistics companies, built with Bolt and a custom Node.js backend. The sign-up form requires 8 characters with uppercase, digit and symbol, and the app forces password changes every 90 days. A customer's security officer asks why several employees' passwords follow the pattern of a season and a year.

The review finds a custom users table with SHA-256 password hashes without salt, no breached password check, paste disabled on the password field, a 20-character maximum and no rate limiting on login.

The fix migrates users to Supabase Auth with transparent re-hashing at next login, sets a 15-character minimum without composition rules, enables leaked password protection, removes forced expiry, allows paste and long passwords, adds login rate limits and requires MFA for company administrators.

**Result:** employees choose longer passphrases or use password managers, breached passwords are rejected and the founder can answer security questionnaires with a policy that matches current guidance.

**Cost & Timeline:** within the Launch Ready range (from €800 to €3,500, fixed price), typically one to two weeks including the user migration.

## Frequently Asked Questions

### (Scenario: setting up sign-up rules) What minimum password length does NIST recommend?

NIST SP 800-63B requires at least 15 characters for passwords used as the only authentication factor and at least 8 when the password is part of multi-factor authentication. Maximum lengths should be at least 64 characters.

### (Scenario: an enterprise questionnaire asks about complexity) Should I require uppercase letters, numbers and symbols?

No. NIST says verifiers shall not impose composition rules. Use length requirements and a blocklist of common and compromised passwords instead.

### (Scenario: a 90-day expiry policy) Should users change passwords periodically?

NIST says periodic changes shall not be required. Force a change only when there is evidence the password has been compromised.

### (Scenario: securing a B2B platform) How does Manifera handle authentication for clients?

Manifera's engineers follow NIST and OWASP guidance, use proven identity providers, enforce MFA for privileged accounts and offer SSO for business customers. LaunchStudio applies the same approach to AI-built products.

### (Scenario: a Supabase project) How do I block breached passwords in Supabase?

Enable leaked password protection in the Auth settings, which checks passwords against Have I Been Pwned. Supabase documents it as available on the Pro plan and above; otherwise implement the k-anonymity range check in a sign-up function.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What minimum password length does NIST recommend?",
      "acceptedAnswer": { "@type": "Answer", "text": "15 characters for single-factor passwords and 8 when used with MFA." }
    },
    {
      "@type": "Question",
      "name": "Should I require uppercase letters, numbers and symbols?",
      "acceptedAnswer": { "@type": "Answer", "text": "No, NIST says not to impose composition rules; use length and blocklists." }
    },
    {
      "@type": "Question",
      "name": "Should users change passwords periodically?",
      "acceptedAnswer": { "@type": "Answer", "text": "No, only when there is evidence of compromise." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera handle authentication for clients?",
      "acceptedAnswer": { "@type": "Answer", "text": "NIST and OWASP guidance, proven identity providers, MFA for admins and SSO." }
    },
    {
      "@type": "Question",
      "name": "How do I block breached passwords in Supabase?",
      "acceptedAnswer": { "@type": "Answer", "text": "Enable leaked password protection on Pro or higher, or use the Pwned Passwords range API." }
    }
  ]
}
</script>
