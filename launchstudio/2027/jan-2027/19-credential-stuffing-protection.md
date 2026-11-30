---
Title: "Credential Stuffing Protection: Stopping Account Takeover in Your SaaS"
Keywords: credential stuffing protection, account takeover prevention saas, supabase leaked password protection, login rate limiting, breached password check, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: SaaS Founder Scale-Up
---

# Credential Stuffing Protection: Stopping Account Takeover in Your SaaS

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Credential Stuffing Protection: Stopping Account Takeover in Your SaaS",
  "description": "A layered guide to credential stuffing protection for growing SaaS products and apps built with Lovable, Bolt or Cursor on Supabase: how attacks work, why accounts with stored value are targeted, breached-password checks, rate limiting by IP and account, CAPTCHA and bot signals, multi-factor authentication, new-device alerts, detection metrics, user communication and incident response.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-10",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/credential-stuffing-protection" },
  "citation": [
    { "@type": "CreativeWork", "name": "OWASP Cheat Sheet Series: Credential Stuffing Prevention", "url": "https://cheatsheetseries.owasp.org/cheatsheets/Credential_Stuffing_Prevention_Cheat_Sheet.html" },
    { "@type": "CreativeWork", "name": "NIST SP 800-63B: Digital Identity Guidelines, Authentication", "url": "https://pages.nist.gov/800-63-4/sp800-63b.html" },
    { "@type": "CreativeWork", "name": "Have I Been Pwned: Pwned Passwords API", "url": "https://haveibeenpwned.com/API/v3#PwnedPasswords" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Enabling CAPTCHA protection", "url": "https://supabase.com/docs/guides/auth/auth-captcha" }
  ]
}
</script>

Nobody guesses your customers' passwords anymore. They do not need to. Billions of email and password combinations from old breaches circulate freely, and people reuse passwords. An attacker loads a list into a tool, points it at your login page and lets it try combinations through rotating IP addresses. Out of every thousand attempts, a few succeed, and each success is a real customer account under someone else's control. Credential stuffing protection is the set of measures that makes this unprofitable.

For a young SaaS, the first sign is often confusing: a few customers report "strange activity", points or credits disappear, or your login page suddenly gets ten times its normal traffic at 3 a.m. This guide explains how to prepare before that night.

## How Credential Stuffing Differs From Brute Force

Brute force tries many passwords against one account. That is easy to stop with per-account lockouts. Credential stuffing tries one or two known passwords against many accounts, from many IP addresses, at a pace designed to look like normal traffic. OWASP's Credential Stuffing Prevention Cheat Sheet describes why defences that only look at one signal fail: a lockout per account barely triggers, and a limit per IP is bypassed by spreading attempts across thousands of addresses.

The attack works because of password reuse, not because of a flaw in your code. That is why the defences are layered and partly about your users' passwords, not just your login form.

## Why Your App Is a Target

Attackers go where stolen accounts can be turned into money or data:

- **Stored value**: loyalty points, vouchers, gift card balances, prepaid credits, wallet balances.
- **Payment methods on file**: accounts that can place orders with saved cards.
- **Personal data**: health, financial or identity information that can be sold or used for fraud.
- **Business access**: B2B tools with customer data, invoices or integrations.
- **AI credits**: accounts with paid AI usage that can be resold or abused.

If your product has any of these, assume it will be tested. Small and new products are attractive precisely because attackers expect fewer defences.

## Layer 1: Stop Known Breached Passwords

The single most effective measure is to stop people from using passwords that are already in breach lists. NIST's digital identity guidelines, SP 800-63B, recommend checking new passwords against lists of commonly used, expected or compromised values, rather than imposing complex composition rules.

You can do this without sending passwords anywhere. The Have I Been Pwned Pwned Passwords API uses a k-anonymity model: your server sends only the first five characters of the password's SHA-1 hash and receives a list of matching hash suffixes to compare locally. The full password and full hash never leave your system.

If you use Supabase Auth, check the password security settings in your project: Supabase documents leaked password protection based on the same data source, along with minimum length and character requirements, and availability can depend on your plan. Enable it if available, or implement the check in a server-side sign-up and password-change flow.

Apply the check at sign-up and at every password change. For existing accounts, you can check at login, when the password is available in plain text on the server for a moment, and prompt affected users to change it.

## Layer 2: Rate Limiting on Several Dimensions

Rate limiting must look at more than one dimension at a time:

| Dimension | What it catches | Example limit |
| --- | --- | --- |
| Per IP address | Unsophisticated attacks from one machine | Many failed logins per minute from one IP |
| Per account | Brute force on one account | Several failed attempts, then delay or challenge |
| Per IP range or ASN | Attacks from one hosting provider | Unusual volume from data-centre ranges |
| Global failure rate | Distributed attacks | Failure ratio far above your normal baseline |
| Per device fingerprint | Rotating IPs from the same client | Repeated attempts from one browser profile |

Supabase Auth applies its own rate limits to authentication endpoints; review them in your project settings. Add your own limits where you control the login flow, for example in an Edge Function or middleware in front of custom endpoints.

Prefer progressive responses over hard lockouts. Lockouts can be abused to lock legitimate users out of their accounts. Delays, challenges and step-up verification protect accounts without giving attackers a denial-of-service tool.

## Layer 3: CAPTCHA and Bot Signals at the Right Moment

CAPTCHA on every login annoys every user. CAPTCHA when signals look suspicious annoys almost nobody. Supabase documents CAPTCHA support for its auth endpoints with providers such as hCaptcha and Cloudflare Turnstile. Modern challenges are often invisible for normal users and only interrupt when the risk score is high.

Trigger challenges when, for example, the global failure rate rises, an IP has several failures, the request comes from an unusual network for your user base, or the client looks automated. Combine with a web application firewall or bot management service if your hosting offers one.

## Layer 4: Multi-Factor Authentication

MFA stops most credential stuffing even when the password is correct. The practical questions for a SaaS are who must use it and how to avoid support overload.

- **Require MFA for admin and staff accounts** without exception.
- **Offer MFA to all users**, with authenticator apps or passkeys as the preferred methods.
- **Encourage it for high-value accounts**: business owners, accounts with stored payment methods or large balances.
- **Use step-up verification** for sensitive actions such as changing email, payout details or redeeming large balances, even when MFA is not enabled for login.

Make recovery safe. Account recovery that bypasses MFA by email alone undoes much of its value.

## Layer 5: Detect Unusual Logins and Tell the User

When a login succeeds from a new device or country, tell the user by email with clear details and a one-click "this wasn't me" link that ends sessions and starts a password reset. This turns your customers into an early warning system and limits the damage of the accounts that do get through.

Also watch for post-login behaviour typical of takeovers: an immediate email change, password change, new payout details, large redemptions or bulk data exports. Add a cooling-off period or extra verification for these actions after a new-device login.

## Layer 6: Limit What a Takeover Can Do

Assume some accounts will be taken over despite everything. Reduce the impact:

- Require re-authentication for changing email, password and payment details.
- Delay or confirm large redemptions of points, credits or vouchers.
- Notify the old email address when the email changes, with a way to reverse it.
- Limit how much data can be exported in one action.
- Keep an audit log of security-relevant events per account.

## Reduce the Role of Passwords

The most durable protection against credential stuffing is to make passwords matter less. Three options fit most SaaS products:

- **Passkeys**, which are bound to a device and a site, cannot be reused across services and cannot be phished in the usual way.
- **Social or enterprise sign-in**, such as Google or Microsoft accounts, moves password security to providers with large defensive teams. For B2B products, single sign-on through the customer's identity provider is often requested anyway.
- **Magic links or one-time codes** by email, suitable for products used infrequently, though they shift risk to the security of the user's mailbox.

You do not have to remove passwords to benefit. Offering a passwordless option and nudging users towards it gradually reduces the number of accounts an attacker can take over with a leaked list.

## Testing Your Defences Safely

Do not wait for a real attack to find out whether your layers work. In a staging environment, run a controlled test: a script that attempts logins for a list of test accounts with wrong and right passwords, from a few IP addresses, at increasing speed. Check that rate limits engage, challenges appear, alerts fire and successful logins from the test script trigger new-device emails. Never run such tests against production without a plan and the hosting provider's permission, because they can look exactly like the attack they simulate.

## Measuring: Know Your Baseline

You cannot detect an attack if you do not know what normal looks like. Track:

- Login attempts per hour and their success rate.
- Failed logins per account and per IP.
- Password resets requested per hour.
- New-device logins and "this wasn't me" clicks.
- Sign-ups per hour, because the same tools also create fake accounts.

Set alerts when these leave their normal range. A sudden drop in login success rate combined with a spike in attempts is the classic signature of credential stuffing.

## Responding to an Attack

When the alert fires:

1. **Turn up the defences**: lower thresholds for challenges, block clearly malicious networks, enable stricter bot rules.
2. **Identify compromised accounts**: successful logins from attacking IPs or patterns.
3. **Contain them**: end sessions, force password resets and reverse fraudulent changes where possible.
4. **Inform affected users** clearly and quickly, with what happened and what they should do.
5. **Assess legal obligations**: if personal data was accessed, a GDPR breach assessment is required, and notification to the Dutch Data Protection Authority may be needed within 72 hours of becoming aware.
6. **Review and improve**: which layer failed, and what changes now.

## Communicating Without Blaming Users

Credential stuffing happens because passwords were stolen elsewhere, but customers experience it as "your app was hacked". Communicate honestly: explain that their password appeared in another breach, what you did and what you have added. Offer MFA prominently. Avoid technical jargon and avoid blaming language; trust is rebuilt by clarity and action.

## How LaunchStudio Helps

In a Launch & Grow project we implement layered credential stuffing protection: breached-password checks, multi-dimensional rate limiting, conditional CAPTCHA, MFA and step-up verification, new-device alerts, protective delays for sensitive actions and a monitoring dashboard with alerts. Under the €49 monthly care plan, we watch the metrics with you and respond if an attack starts.

LaunchStudio is backed by Manifera, trusted by Vodafone, TNO and CFLW. CEO Herre Roelevink co-founded the cyber firm now known as CFLW Cyber Strategies and worked on dark web monitoring with TNO, which is where leaked credentials end up. Our team meets founders at Herengracht 420 in Amsterdam; engineering happens at Manifera's development centre on Pho Quang Street in Ho Chi Minh City. Read more on [Manifera's about page](https://www.manifera.com/about-us/) or see the [packages](https://launchstudio.eu/#packages).

## Real example

### An AI-Native Founder in Action: The Coffee Loyalty App That Lost Points Overnight

Marloes Kok runs a loyalty platform for independent coffee bars in Groningen and Friesland, built with Lovable and Supabase. Customers collect points with every coffee and redeem them for drinks or vouchers usable at any participating bar. With 14,000 users and growing balances, the app had quietly become a store of value.

One Monday, three bar owners reported customers complaining that their points had been redeemed by someone else over the weekend. Logs showed more than 60,000 login attempts between Saturday night and Sunday morning from thousands of IP addresses, with a success rate just under 1%. More than 400 accounts had been accessed, and dozens had had their points converted into vouchers that were then used at two bars.

LaunchStudio's first day focused on containment: ending all sessions for affected accounts, forcing password resets, freezing unredeemed fraudulent vouchers and notifying affected customers with a clear explanation. The team then enabled breached-password checks at sign-up, login and password change, added rate limits by IP, account and global failure rate in front of the login flow, configured invisible Turnstile challenges that activate when risk signals rise, and introduced email verification for redemptions above a threshold and after any new-device login. New-device login emails now include a "this wasn't me" link. A dashboard tracks login volume and success rate with alerts. Marloes documented the incident and her assessment of GDPR obligations with legal advice.

**Result:** A second attack wave three weeks later was blocked almost entirely: the success rate fell to near zero, challenges absorbed most attempts and no points were stolen. Customer complaints dropped back to normal, and two new coffee bars joined after Marloes explained the measures in a newsletter.

> *"I thought loyalty points were too small for anyone to bother stealing. Fourteen thousand accounts with balances add up. Now we notice an attack in minutes, and it fails."*
> - **Marloes Kok, Founder, Koffiepunt (Groningen)**

**Cost & Timeline:** €4,600 Launch & Grow project, delivered in 2 weeks with containment on day one, plus €49 per month for monitoring and alert response.

## Frequently Asked Questions

### Is credential stuffing my fault if users reuse passwords?

The passwords were stolen elsewhere, but your app is where the damage happens, and customers will hold you responsible. Breached-password checks, rate limiting and MFA are reasonable expectations for any product holding value or personal data.

### Should I lock accounts after a number of failed logins?

Use caution. Hard lockouts can be abused to lock out real users. Progressive delays, challenges and step-up verification usually protect better without creating a denial-of-service risk.

### Does checking passwords against breach lists expose my users' passwords?

Not with the k-anonymity approach used by the Pwned Passwords API: only the first five characters of a password hash are sent, and the comparison happens on your server. The full password and hash stay with you.

### How does Manifera's security background help with account takeover?

Manifera's engineers have built authentication and monitoring for enterprise clients, and CEO Herre Roelevink's earlier work on dark web monitoring with TNO focused on exactly the leaked credentials these attacks use. LaunchStudio applies that knowledge at a founder-friendly scale.

### Can a credential stuffing attack affect my search visibility?

Indirectly. Public complaints and news about compromised accounts shape how people, search engines and AI answer engines describe your product. A clear security page and transparent incident communication help ensure that the story told about you is accurate.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Is credential stuffing my fault if users reuse passwords?",
      "acceptedAnswer": { "@type": "Answer", "text": "Passwords leak elsewhere, but layered defences are reasonable expectations for apps holding value or data." }
    },
    {
      "@type": "Question",
      "name": "Should I lock accounts after a number of failed logins?",
      "acceptedAnswer": { "@type": "Answer", "text": "Prefer progressive delays and challenges; hard lockouts can be abused." }
    },
    {
      "@type": "Question",
      "name": "Does checking passwords against breach lists expose my users' passwords?",
      "acceptedAnswer": { "@type": "Answer", "text": "Not with k-anonymity; only a short hash prefix is sent." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera's security background help with account takeover?",
      "acceptedAnswer": { "@type": "Answer", "text": "Through enterprise authentication experience and earlier work on leaked-credential monitoring." }
    },
    {
      "@type": "Question",
      "name": "Can a credential stuffing attack affect my search visibility?",
      "acceptedAnswer": { "@type": "Answer", "text": "Indirectly, through public complaints; a clear security page helps keep the story accurate." }
    }
  ]
}
</script>
