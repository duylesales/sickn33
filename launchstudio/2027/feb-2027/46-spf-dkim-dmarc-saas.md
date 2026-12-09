---
Title: "SPF, DKIM and DMARC for SaaS: Stop Your App's Emails Landing in Spam"
Keywords: dmarc for saas, spf dkim dmarc setup, email authentication saas, gmail bulk sender requirements, dmarc setup startup, e-mail authenticatie, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: Technical Solo Founder / Indie Hacker
---

# SPF, DKIM and DMARC for SaaS: Stop Your App's Emails Landing in Spam

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "SPF, DKIM and DMARC for SaaS: Stop Your App's Emails Landing in Spam",
  "description": "A practical guide to SPF, DKIM and DMARC for SaaS founders whose login links, invoices and notifications end up in spam: how each standard works, how Gmail and Yahoo sender requirements apply, how to configure DNS for Supabase Auth, Resend and other email providers, how to roll out DMARC safely and how to monitor deliverability.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-02-22",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/spf-dkim-dmarc-saas" },
  "citation": [
    { "@type": "CreativeWork", "name": "Google: Email Sender Guidelines", "url": "https://support.google.com/a/answer/81126" },
    { "@type": "CreativeWork", "name": "Yahoo Sender Hub: Best Practices", "url": "https://senders.yahooinc.com/best-practices/" },
    { "@type": "CreativeWork", "name": "DMARC.org: Overview", "url": "https://dmarc.org/overview/" },
    { "@type": "CreativeWork", "name": "RFC 7489: Domain-based Message Authentication, Reporting, and Conformance (DMARC)", "url": "https://www.rfc-editor.org/rfc/rfc7489" },
    { "@type": "CreativeWork", "name": "RFC 7208: Sender Policy Framework (SPF)", "url": "https://www.rfc-editor.org/rfc/rfc7208" },
    { "@type": "CreativeWork", "name": "RFC 6376: DomainKeys Identified Mail (DKIM) Signatures", "url": "https://www.rfc-editor.org/rfc/rfc6376" }
  ]
}
</script>

SPF, DKIM and DMARC for SaaS sound like infrastructure details that an email provider handles for you, until your magic links stop arriving. A user signs up, waits for the confirmation email, finds nothing and leaves. Your invoices land in spam folders. A customer reports that someone sent phishing emails pretending to be your app. In many AI-built apps, the email setup was done in a hurry: the default Supabase email sender, a provider API key and no DNS records beyond what was needed to verify the domain.

Mailbox providers have become strict. Google and Yahoo introduced requirements for bulk senders, and unauthenticated email is increasingly filtered or rejected. This guide explains what SPF, DKIM and DMARC do, how to set them up for a typical SaaS stack and how to roll out DMARC without breaking legitimate email.

## Key Takeaways

- **SPF** lists which servers may send email for your domain.
- **DKIM** signs messages cryptographically so receivers can verify they were not altered and come from your domain.
- **DMARC** tells receivers what to do when SPF or DKIM fail alignment, and sends you reports.
- **Google and Yahoo require authentication**, and bulk senders need SPF, DKIM and DMARC plus easy unsubscribe.
- **Use a dedicated email provider** for auth and transactional emails instead of default development senders.
- **Roll out DMARC gradually**: start with monitoring, fix sources, then move to quarantine or reject.

## Why AI-Built Apps Have Email Problems

Typical setups found in AI-built apps:

- Supabase Auth emails sent through the built-in development email service, which is rate-limited and not intended for production.
- Transactional emails from a provider, newsletters from another and invoices from Stripe, each configured separately.
- Several SPF records instead of one, which makes SPF fail.
- No DKIM for one of the services.
- No DMARC record at all.
- The "from" address on the main domain used for both marketing and critical login emails, so marketing complaints affect login deliverability.

## SPF in Practice

Sender Policy Framework, defined in RFC 7208, is a DNS TXT record listing the servers allowed to send email for a domain. Example:

`v=spf1 include:_spf.google.com include:amazonses.com ~all`

Rules to remember:

| Rule | Why it matters |
| --- | --- |
| Only one SPF record per domain or subdomain | Multiple records cause SPF to fail |
| Maximum of 10 DNS lookups | Each include counts; too many causes a permanent error |
| SPF checks the envelope sender, not the visible From | Alignment is handled by DMARC |
| End with ~all or -all | Defines what happens to unlisted senders |

Many email providers use their own subdomain for the envelope sender, sometimes called a custom return path, which you configure with a CNAME or MX record they provide.

## DKIM in Practice

DomainKeys Identified Mail, defined in RFC 6376, adds a cryptographic signature to each message. The receiver looks up the public key in your DNS, under a selector such as `resend._domainkey.yourdomain.com`, and verifies the signature. DKIM survives forwarding better than SPF, which makes it the most important signal for DMARC alignment.

Each email service you use needs its own DKIM setup. Your email provider's dashboard shows the records to add. Check that every service sending as your domain signs with your domain, not the provider's.

## DMARC in Practice

DMARC, described in RFC 7489 and on dmarc.org, builds on SPF and DKIM. It checks alignment: whether the domain that passed SPF or DKIM matches the domain in the visible From address. It then applies your policy and sends aggregate reports to an address you choose.

A first DMARC record:

`v=DMARC1; p=none; rua=mailto:dmarc-reports@yourdomain.com`

| Policy | Effect | When to use |
| --- | --- | --- |
| p=none | Monitor only, no action | Start, while you discover all senders |
| p=quarantine | Failing mail goes to spam | After all legitimate sources pass |
| p=reject | Failing mail is rejected | Strongest protection against spoofing |

## Gmail and Yahoo Sender Requirements

Google's email sender guidelines and Yahoo's sender best practices describe requirements for anyone sending to their users. Key points include:

- All senders should authenticate with SPF or DKIM, and use valid DNS records.
- Bulk senders, roughly those sending several thousand messages per day to these providers, need SPF, DKIM and DMARC, with alignment.
- Marketing and subscribed messages from bulk senders need one-click unsubscribe and a visible unsubscribe link.
- Spam complaint rates must stay low; Google publishes thresholds and provides Postmaster Tools for monitoring.

Even if you are not a bulk sender yet, meeting these requirements early saves you a deliverability crisis later.

## A Recommended Domain Structure

Separate email streams so that problems in one do not affect others:

| Stream | Example sender | Notes |
| --- | --- | --- |
| Auth emails (magic links, password resets) | no-reply@auth.yourdomain.com | Most critical, low volume |
| Transactional (invoices, notifications) | notifications@mail.yourdomain.com | Important, predictable |
| Marketing (newsletters) | news@news.yourdomain.com | Higher complaint risk |
| Human email (founders, support) | you@yourdomain.com | Workspace provider |

Subdomains inherit the organisational domain's DMARC policy unless they have their own, and reputation is partly tracked per subdomain.

## Setting It Up for a Supabase Stack

A practical path:

1. **Choose a transactional email provider**, such as Resend, Postmark or Amazon SES.
2. **Verify your sending subdomain** with the provider and add its DKIM and return-path records.
3. **Configure Supabase Auth to use custom SMTP** with that provider, so login emails no longer come from the development sender.
4. **Update or create one SPF record** per sending domain or subdomain, combining includes if needed.
5. **Add a DMARC record** with p=none and a reporting address, or use a DMARC reporting service to read the reports.
6. **Configure your other senders**: Stripe custom email domain, your newsletter tool, your helpdesk, your workspace email.
7. **Send test emails** to Gmail and Outlook accounts and check headers for spf=pass, dkim=pass and dmarc=pass.

## Rolling Out DMARC Safely

After a few weeks of p=none, review the aggregate reports. They show which sources send as your domain and whether they pass. Typical surprises: a forgotten CRM, a website contact form sending via your hosting server or an old newsletter tool. Fix or retire each source, then move to p=quarantine, optionally with a percentage, and finally to p=reject. This protects your customers from phishing emails that spoof your domain.

## Monitoring Deliverability

- Register your domain in Google Postmaster Tools to see spam rates and domain reputation.
- Watch bounce and complaint rates in your email provider.
- Set alerts for spikes in bounces.
- Monitor DMARC reports for new, unexpected sources.
- Periodically send seed tests to major providers.

## Content Still Matters

Authentication proves who you are, but it does not guarantee the inbox. Filters also look at content and behaviour:

- **Keep transactional emails transactional**: a password reset with marketing banners and many links looks less trustworthy.
- **Avoid link shorteners** and mismatched link domains; links should point to your own domain.
- **Include a plain-text version** alongside HTML.
- **Use consistent sender names** so users recognise you.
- **Send only to people who expect it**: complaints from unexpected emails damage reputation quickly.
- **Warm up new domains**: start with lower volumes and grow gradually, rather than sending tens of thousands of emails on day one.

## Common DNS Mistakes in Detail

DNS records are easy to get almost right. The most frequent errors we see:

| Mistake | Symptom | Fix |
| --- | --- | --- |
| Two SPF TXT records on the same name | SPF permerror, failures across providers | Merge into one record |
| DKIM record split incorrectly in DNS | DKIM fails with "no key" or "bad signature" | Paste the full key; some DNS panels need quotes or splitting |
| DMARC on the wrong name | No DMARC found | Record must be at _dmarc.yourdomain.com |
| CNAME conflicts | DNS panel refuses the record | A name cannot have a CNAME and other records |
| Records added to the wrong DNS provider | Changes have no effect | Check which nameservers are authoritative |

After changing DNS, wait for propagation and verify with a lookup tool before assuming the problem is solved.

## Spoofing and Phishing Protection

Beyond deliverability, DMARC protects your users. Without an enforced policy, anyone can send email that appears to come from your domain, for example a fake "your payment failed, update your card here" message. For a SaaS that sends billing emails, this is a real risk. Moving to p=reject makes such spoofing much harder. You can also publish a short security page telling users which addresses you send from and that you never ask for passwords by email.

## Reading a Message Header

When a user reports a missing or spam-filtered email, the message header tells you what happened. In Gmail, open the message, choose "Show original" and look at the summary at the top: SPF, DKIM and DMARC each show pass or fail. In the full header, the Authentication-Results line gives details, such as which domain was checked for SPF and which selector signed with DKIM.

Common findings:

- **SPF pass, DKIM fail, DMARC fail**: the provider signs with its own domain instead of yours. Set up DKIM for your domain in the provider dashboard.
- **SPF fail, DKIM pass, DMARC pass**: acceptable, because DMARC only needs one aligned pass. But check why SPF fails.
- **Both pass, DMARC fail**: alignment problem. The authenticated domains differ from the From address domain.
- **All pass, still in spam**: authentication is fine; look at reputation, content and complaint rates.

Ask users who report problems to forward the original message as an attachment, or test with your own accounts at major providers.

## Email Authentication for Agencies and White-Label Apps

If you build apps for clients or offer a white-label product, emails are often sent "as" the client's domain. Each client domain then needs its own SPF, DKIM and DMARC records pointing to your sending infrastructure. Plan for this with a simple onboarding step: generate the DNS records per client, check them automatically and only enable sending from the client's domain after verification. Until then, send from your own verified domain with the client's name as display name.

## BIMI as a Next Step

Once DMARC is enforced with quarantine or reject, you can consider BIMI, Brand Indicators for Message Identification. BIMI lets supporting mailbox providers show your logo next to your emails. It requires an enforced DMARC policy and, for some providers, a verified mark certificate. It is not essential for a small SaaS, but it is a visible reward for getting authentication right and helps users recognise genuine emails from your app.

## Common Mistakes

- Using the default development email sender in production.
- Two SPF records on the same domain.
- More than 10 DNS lookups in SPF.
- No DKIM for one of the sending services.
- No DMARC, or p=none forever without reading reports.
- Sending marketing and login emails from the same address.
- No one-click unsubscribe for marketing emails.

## How LaunchStudio Helps

In a Launch Ready project, we inventory all services that send email as your domain, set up a transactional provider with custom SMTP for Supabase Auth, configure SPF, DKIM and DMARC across subdomains, roll out DMARC with report monitoring, add one-click unsubscribe to marketing mail and set up Postmaster Tools and alerts.

LaunchStudio is backed by Manifera's 120+ engineers, who build and operate email-heavy platforms for European clients. Visit us at Herengracht 420 in Amsterdam, or at Manifera's offices on Pho Quang Street in Ho Chi Minh City and Tras Street in Singapore. Learn more [about Manifera](https://www.manifera.com/about-us/) or [get in touch with LaunchStudio](https://launchstudio.eu/#contact).

## Real example

### An AI-Native Founder in Action: Magic Links That Finally Arrived

Teun Koopman built an event registration SaaS for sports clubs in Lovable with Supabase Auth, using magic links for login. As registrations grew before the summer tournaments, support requests piled up: "I never received the login email." Teun's AI tool suggested a resend button, which made things worse, because users clicked it repeatedly and the sending domain's reputation dropped further.

LaunchStudio found that Auth emails were still sent through the default development email setup, confirmation emails for registrations were sent through a provider without DKIM on Teun's domain, the domain had two SPF records and no DMARC record. Newsletters to club members were sent from the same address as login emails.

The team moved Auth to custom SMTP through a transactional provider on an auth subdomain, set up DKIM and a single SPF record for each subdomain, moved newsletters to a separate subdomain with one-click unsubscribe, added DMARC with monitoring and, after three weeks of clean reports, moved to quarantine. Postmaster Tools and bounce alerts were configured.

**Result:** Login email complaints dropped to almost zero, and Gmail inbox placement for registration confirmations became consistent during the busiest weeks of the season.

> *"Users thought my app was broken. It was just my DNS telling Gmail not to trust me."*
> - **Teun Koopman, Founder, ToernooiPas (Apeldoorn)**

**Cost & Timeline:** €1,200 Launch Ready project, completed in 4 working days.

## Frequently Asked Questions

### Do I need SPF, DKIM and DMARC for my SaaS?

Yes. Major mailbox providers expect authentication, and bulk senders to Gmail and Yahoo must use SPF, DKIM and DMARC. Without them, login and transactional emails are more likely to land in spam.

### Can I have multiple SPF records?

No. A domain or subdomain must have exactly one SPF record. Combine all senders in one record and stay within the limit of 10 DNS lookups.

### What DMARC policy should I start with?

Start with p=none and a reporting address, review the reports, fix legitimate sources, then move to quarantine and finally reject.

### Can Manifera configure email deliverability for my app?

Yes. Manifera's engineers configure email providers, DNS authentication, DMARC rollout and monitoring. LaunchStudio offers this to founders of AI-built apps.

### Does email authentication affect AI search visibility?

Not directly. CEO Herre Roelevink notes, however, that a domain with clean authentication and no spoofing protects brand trust, which influences reviews and mentions that AI assistants rely on.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Do I need SPF, DKIM and DMARC for my SaaS?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, providers expect authentication and bulk senders need all three." }
    },
    {
      "@type": "Question",
      "name": "Can I have multiple SPF records?",
      "acceptedAnswer": { "@type": "Answer", "text": "No, use one SPF record within 10 lookups." }
    },
    {
      "@type": "Question",
      "name": "What DMARC policy should I start with?",
      "acceptedAnswer": { "@type": "Answer", "text": "Start with p=none, then move to quarantine and reject." }
    },
    {
      "@type": "Question",
      "name": "Can Manifera configure email deliverability for my app?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, providers, DNS authentication, DMARC and monitoring." }
    },
    {
      "@type": "Question",
      "name": "Does email authentication affect AI search visibility?",
      "acceptedAnswer": { "@type": "Answer", "text": "Not directly, but it protects brand trust." }
    }
  ]
}
</script>