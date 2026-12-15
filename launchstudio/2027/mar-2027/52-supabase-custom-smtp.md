---
Title: "Supabase Custom SMTP: Why Your AI-Built App's Signup Emails Stop Arriving and How to Fix It"
Keywords: supabase custom smtp, supabase email rate limit, supabase auth emails not sending, supabase resend smtp, email deliverability spf dkim dmarc, LaunchStudio, Manifera
Buyer Stage: Awareness
Target Persona: AI-Native Founder (Non-Technical)
---

# Supabase Custom SMTP: Why Your AI-Built App's Signup Emails Stop Arriving and How to Fix It

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Supabase Custom SMTP: Why Your AI-Built App's Signup Emails Stop Arriving and How to Fix It",
  "description": "Why the default Supabase email service is not meant for production, what its limits are, how to set up custom SMTP with a provider such as Resend, how to configure SPF, DKIM and DMARC, how to protect sign-up from bot abuse and how to adjust templates and rate limits for an AI-built app.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-03-27",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/supabase-custom-smtp" },
  "citation": [
    { "@type": "CreativeWork", "name": "Supabase Docs: Send emails with custom SMTP", "url": "https://supabase.com/docs/guides/auth/auth-smtp" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Auth rate limits", "url": "https://supabase.com/docs/guides/auth/rate-limits" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Email templates", "url": "https://supabase.com/docs/guides/auth/auth-email-templates" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Auth hooks", "url": "https://supabase.com/docs/guides/auth/auth-hooks" },
    { "@type": "CreativeWork", "name": "Resend: Send emails with Supabase SMTP", "url": "https://resend.com/docs/send-with-supabase-smtp" },
    { "@type": "CreativeWork", "name": "Cloudflare Turnstile documentation", "url": "https://developers.cloudflare.com/turnstile/" }
  ]
}
</script>

Supabase custom SMTP is one of the first things to set up when an AI-built app moves from demo to real users, and one of the most commonly forgotten. Apps generated with Lovable, Bolt, v0 or Cursor often use Supabase Auth for sign-up, magic links and password resets. Everything works while the founder tests with their own email address. Then the app launches, and new users complain that the confirmation email never arrives, or that the password reset link says it has expired. In many of these cases the cause is the same: the project is still sending emails through Supabase's built-in email service, which is designed for testing, not production.

This guide explains the limits of the default service, how to set up custom SMTP, how to make sure emails land in the inbox and how to protect your sending reputation from bots.

## Key Takeaways

- **Supabase's default email service is not meant for production.** It only sends to members of your project's team and is heavily rate limited.
- **The default limit is currently 2 emails per hour**, the same on every plan, so upgrading does not fix it.
- **Custom SMTP works on every plan**, including Free, with providers such as Resend, Postmark, AWS SES, SendGrid or Brevo.
- **After enabling custom SMTP in the Dashboard, the email rate limit becomes 30 per hour**, which you can then adjust.
- **SPF, DKIM and DMARC on your sending domain** are essential for deliverability.
- **CAPTCHA protection on sign-up** prevents bots from burning your sending reputation.

## The Limits of the Default Email Service

Supabase provides an SMTP server for all projects so you can explore Auth and test email templates. Its documentation lists important restrictions:

- **Pre-authorized addresses only.** Unless you configure custom SMTP, Supabase Auth refuses to deliver messages to addresses outside your organisation's team. Real users get the error "Email address not authorized" behind the scenes, and no email.
- **Significant rate limits.** The number of messages is limited and can change without notice. Supabase currently sets it at 2 messages per hour, on every plan.
- **No SLA.** Delivery and uptime are best effort, intended for exploration, template testing and demos.

Supabase states plainly that it urges all customers to set up custom SMTP for all other use cases. If your app is live and still on the default service, users are almost certainly missing emails.

## Which Emails Depend on This

Custom SMTP matters for any Auth flow that sends email:

- Email and password sign-ups with email confirmation.
- Passwordless sign-in with magic links or one-time codes.
- Password reset emails.
- User invitations from the dashboard or admin APIs.
- Email change confirmations.
- Social sign-in with email confirmation.
- Security notifications, if enabled.

Transactional emails your app sends itself, such as invoices or notifications, usually go through a separate email API integration and are not affected by Auth's SMTP settings, but they benefit from the same domain configuration.

## Choosing an Email Provider

Supabase Auth works with any service that supports SMTP. Its documentation mentions Resend, AWS SES, Postmark, Twilio SendGrid, ZeptoMail and Brevo, among others.

| Consideration | Why it matters |
|---|---|
| Deliverability reputation | Transactional email must reach the inbox, not spam |
| EU data processing options | Email addresses are personal data under GDPR |
| SMTP plus API support | SMTP for Supabase Auth, API for app emails |
| Logs and bounce handling | Diagnosing "I never got the email" complaints |
| Pricing at your volume | Free tiers are often enough at launch |
| Separate streams | Keeping transactional and marketing email apart |

Add the provider to your sub-processor list and privacy policy, since it processes your users' email addresses.

## Setting Up Custom SMTP

The setup is short:

1. Create an account with your email provider and verify your sending domain.
2. Get the SMTP settings: host, port, username and password. For Resend, for example, the documentation lists host `smtp.resend.com`, port 465, username `resend` and your API key as password.
3. In the Supabase Dashboard, go to the Authentication settings, enable custom SMTP and enter the settings plus a sender email and name, such as `no-reply@auth.yourapp.com`.
4. Save and test every email flow with a real external address.

Supabase notes a detail that catches many teams: when you enable custom SMTP in the Dashboard, the email rate limit changes to 30 messages per hour. When you enable it through the Management API, the limit stays at 2 per hour until you set it explicitly. Check the rate limit setting after the switch and raise it to match your expected volume.

## Rate Limits You Should Know

Supabase Auth applies several limits beyond email sending. Its rate limits page lists, among others:

- Sign-ups and sign-ins: by default 30 requests per 5 minutes per IP address, with bursts up to 30.
- Magic links, OTPs, signup confirmations and password resets: by default a 60-second window per user before a new request is allowed.
- Token endpoint: by default 150 requests per 5 minutes per IP address.

These defaults protect your project, but they can surprise you. If your app calls Supabase Auth from a server, all requests may appear to come from one IP address. Supabase supports forwarding end-user IP addresses with a secret API key for this case. When users hit a limit, Supabase returns a 429 status with error codes such as `over_email_send_rate_limit`; make sure your app shows a helpful message rather than a generic failure.

## Deliverability: SPF, DKIM and DMARC

Supabase recommends working with your email service to configure DKIM, DMARC and SPF for your sending domain, which significantly increases deliverability. In short:

- **SPF** lists which servers may send email for your domain.
- **DKIM** signs messages so receivers can verify they were not altered.
- **DMARC** tells receivers what to do with messages that fail these checks and sends you reports.

Your provider gives you the DNS records to add. Further recommendations from Supabase:

- Use a separate sending domain or subdomain for authentication, such as `auth.yourapp.com`, and another for marketing.
- Set up a custom domain for your Supabase project, so links in emails point to your domain rather than a shared one.
- Keep authentication emails short, without marketing content, taglines, many links or many images.
- Change templates infrequently and avoid A/B testing authentication messages.
- Avoid including user-provided data such as names in authentication emails, or sanitize it.

## Protecting Your Sending Reputation From Bots

Supabase describes a common abuse pattern: bots sign up many email addresses to damage your sending reputation, overload your email flows or pressure you into disabling email confirmation. Its recommended mitigations include:

- **CAPTCHA protection** on sign-up and sign-in, ideally with invisible challenges such as Cloudflare Turnstile.
- **Social sign-in or SSO** instead of email-based flows where possible.
- **Passwordless sign-in** with one-time codes.
- **Never disabling email confirmation under pressure.**

For launches with an expected surge, Supabase suggests talking to your email provider in advance, using a waitlist to control volume or temporarily favouring social sign-in.

## Templates and the Link Expiry Problem

Supabase lets you customise templates for confirmation, magic link, invitation, password reset and email change messages, using variables such as the confirmation URL, a 6-digit token and the site URL. One limitation deserves attention: some email providers, such as Microsoft Defender for Office 365 with Safe Links, scan incoming emails and open the links. That scan can use up a one-time confirmation link, and the user then sees a "token has expired" error. Business customers using Microsoft 365 often run into this. Workarounds described in Supabase's templates guide include sending a one-time code instead of a link, or linking to a page in your app where the user clicks a button to confirm.

## When to Use the Send Email Hook Instead

For more control, Supabase offers a Send Email Auth Hook as an alternative to SMTP. It suits advanced scenarios: using React-based email templates, a provider without SMTP, queueing to smooth out spikes, multiple providers for reliability or different providers by region. For most early-stage apps, custom SMTP is simpler and sufficient.

## Testing Email Flows Before Launch

Test each flow with addresses at several providers, such as Gmail, Outlook and a business Microsoft 365 account, and check:

- The email arrives within a minute and lands in the inbox, not spam.
- The sender name and address look trustworthy.
- Links point to your domain and work once, including after a Safe Links scan.
- The redirect URL after confirmation goes to the right page, in production and staging.
- Rate limit errors produce a clear message in your app.

In local development, the Supabase CLI includes a local email inbox, so you can test templates without sending real emails.

## Rolling Out DMARC Without Blocking Your Own Email

DMARC is powerful, but switching it to a strict policy on day one can block legitimate email from tools you forgot about, such as your helpdesk, invoicing software or newsletter platform. A safer path:

| Phase | DMARC policy | What you do |
|---|---|---|
| Start | Monitoring only (`p=none`) with reports enabled | Collect reports and list every service that sends email for your domain |
| Fix | Still monitoring | Add SPF and DKIM for each legitimate sender, or move it to its own subdomain |
| Tighten | Quarantine (`p=quarantine`) | Failing messages go to spam; watch reports for surprises |
| Enforce | Reject (`p=reject`) | Spoofed email using your domain is refused |

Because authentication emails come from a dedicated subdomain, you can tighten that subdomain sooner than the main domain, which often has more senders. Large mailbox providers increasingly expect authenticated email from bulk senders, so this work pays off for every email your company sends, not only Supabase Auth.

## Monitoring Email Delivery After Launch

Setting up custom SMTP once is not enough; you also need to notice when delivery breaks. Practical habits:

- Check your provider's dashboard weekly for bounce and complaint rates, and investigate sudden changes.
- Watch Supabase Auth logs for rate limit errors such as `over_email_send_rate_limit`.
- Track the share of new sign-ups that confirm their email; a sudden drop usually means a delivery problem.
- Keep a short support reply ready for "I did not get the email", including how to resend and where to check spam.
- Rotate SMTP credentials when people leave the team, and store them only in the Supabase settings and your password manager.

## Common Mistakes With Supabase Custom SMTP

- Launching on the default email service and losing new sign-ups silently.
- Enabling custom SMTP through the API and leaving the rate limit at 2 per hour.
- Skipping SPF, DKIM and DMARC records.
- Mixing marketing content into authentication emails.
- Disabling email confirmation after a bot attack instead of adding CAPTCHA.
- Ignoring link scanners that consume one-time confirmation links.

## How LaunchStudio Helps

LaunchStudio makes Supabase Auth emails production-ready: choosing an email provider with EU options, configuring custom SMTP and rate limits, setting up SPF, DKIM and DMARC on a dedicated sending subdomain, adding CAPTCHA, fixing templates and redirect URLs and testing every flow with real inboxes.

LaunchStudio is powered by Manifera, which has more than 11 years of experience building and running production software. Manifera works with European clients from Herengracht 420 in Amsterdam and has its development centre on Pho Quang Street in Ho Chi Minh City. Learn more about [Manifera's custom software development](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call with LaunchStudio](https://launchstudio.eu/en/).

## Example Scenario

### An AI-Native Founder in Action: A Launch Week With Missing Confirmation Emails

*Illustrative scenario: a composite of issues LaunchStudio commonly finds in projects like this, not a specific client.*

A founder in Haarlem launches a booking tool for yoga studios, built with Bolt and Supabase. A newsletter mention brings in more than a hundred sign-ups in one afternoon, but most new users never receive their confirmation email and cannot log in. Studio owners using Microsoft 365 who do receive the email report that the link has already expired.

LaunchStudio finds the project still on the default Supabase email service. It sets up custom SMTP with an email provider on a dedicated `auth` subdomain, configures SPF, DKIM and DMARC, raises the email rate limit to match demand, adds Turnstile CAPTCHA to sign-up, switches confirmation to a one-time code to survive link scanners and adds clear error messages for rate limits. Unconfirmed users receive a fresh confirmation email.

**Result:** confirmation emails arrive within seconds and land in the inbox, and studio owners on Microsoft 365 can confirm their accounts.

**Cost & Timeline:** within the Launch Ready range (from €800 to €3,500, fixed price), typically one to two weeks.

## Frequently Asked Questions

### (Scenario: users not receiving sign-up emails) Why do Supabase emails not arrive?

The default email service only sends to your project's team members and is limited to a few emails per hour. Production apps need custom SMTP.

### (Scenario: choosing a provider) Which SMTP provider works with Supabase?

Any SMTP service. Supabase mentions Resend, AWS SES, Postmark, SendGrid, ZeptoMail and Brevo, among others.

### (Scenario: emails landing in spam) How do I improve deliverability?

Configure SPF, DKIM and DMARC, use a dedicated authentication subdomain and keep authentication emails short and free of marketing content.

### (Scenario: getting help with Auth setup) Can Manifera configure email and authentication for my app?

Yes. Manifera's engineers configure authentication, email delivery and security for production apps, and LaunchStudio applies this to AI-built Supabase projects.

### (Scenario: confirmation links expiring) Why do users say the link has expired?

Email scanners such as Safe Links may open the link first. Use a one-time code or a confirmation page with a button.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Why do Supabase emails not arrive?",
      "acceptedAnswer": { "@type": "Answer", "text": "The default service only sends to team members with strict limits; use custom SMTP." }
    },
    {
      "@type": "Question",
      "name": "Which SMTP provider works with Supabase?",
      "acceptedAnswer": { "@type": "Answer", "text": "Any SMTP service, such as Resend, AWS SES, Postmark or Brevo." }
    },
    {
      "@type": "Question",
      "name": "How do I improve deliverability?",
      "acceptedAnswer": { "@type": "Answer", "text": "SPF, DKIM, DMARC, a dedicated subdomain and short transactional content." }
    },
    {
      "@type": "Question",
      "name": "Can Manifera configure email and authentication for my app?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, LaunchStudio applies Manifera's expertise to AI-built Supabase projects." }
    },
    {
      "@type": "Question",
      "name": "Why do users say the link has expired?",
      "acceptedAnswer": { "@type": "Answer", "text": "Email scanners may consume the link; use a code or a confirmation page." }
    }
  ]
}
</script>
