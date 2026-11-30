---
Title: "PII in Logs: Stopping Error Trackers From Collecting Customer Data"
Keywords: pii in logs, personal data in logs gdpr, sentry data scrubbing, log redaction ai built app, error tracking privacy, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: Technical Solo Founder / Indie Hacker
---

# PII in Logs: Stopping Error Trackers From Collecting Customer Data

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "PII in Logs: Stopping Error Trackers From Collecting Customer Data",
  "description": "How personal data ends up in logs, error trackers, session replays and AI provider logs in apps built with Lovable, Bolt or Cursor, why that matters under GDPR and for security, and the practical controls that fix it: logging policies, structured logs, redaction and scrubbing, error tracker settings, session replay masking, retention, access control and how to clean up existing logs.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-23",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/pii-in-logs" },
  "citation": [
    { "@type": "CreativeWork", "name": "OWASP Cheat Sheet Series: Logging", "url": "https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html" },
    { "@type": "CreativeWork", "name": "Sentry Docs: Scrubbing sensitive data", "url": "https://docs.sentry.io/platforms/javascript/data-management/sensitive-data/" },
    { "@type": "CreativeWork", "name": "GDPR Article 5: Principles relating to processing of personal data", "url": "https://gdpr-info.eu/art-5-gdpr/" }
  ]
}
</script>

Logs are supposed to help you fix problems. In many AI-built apps, they have quietly become one of the largest stores of personal data in the company: email addresses in URLs, full request bodies with names and addresses, access tokens in headers, AI prompts containing customer documents, session replays showing what people typed. The data sits in hosting logs, error trackers and analytics tools, often outside the EU, with retention nobody configured and access for everyone on the team. PII in logs is a privacy problem, a security risk and an awkward finding in any enterprise security review.

This guide explains where personal data leaks into logs and how to stop it without losing the information you need to debug.

## Key Takeaways

- **Logs are personal data processing** under GDPR when they contain information about identifiable people.
- **The main leaks**: request bodies, URLs and query strings, headers with tokens, error context, session replays and AI prompts.
- **Log events, not payloads.** Record what happened and identifiers, not full content.
- **Scrub at the source** and configure error trackers to remove sensitive fields before data leaves your system.
- **Set retention and access** for every log destination.
- **Clean up what is already there**, including rotating any secrets found in logs.

## Why It Matters

GDPR's principles, set out in Article 5, include data minimisation, storage limitation and integrity and confidentiality. Logs that collect more personal data than needed, keep it indefinitely and are accessible to many people conflict with all three. Logs are also included in access requests and breach assessments: if a log store is compromised, every email address and document in it is part of the incident.

From a security perspective, logs containing session tokens, API keys or password reset links give an attacker who reads them direct access to accounts. The OWASP Logging Cheat Sheet lists data that should usually not be recorded directly in logs, including session identifiers, access tokens, passwords, sensitive personal data and payment details.

## Where Personal Data Leaks Into Logs

### Request and Response Bodies

AI-generated server functions often log `console.log(request.body)` or the full response from an API while debugging, and the line stays in production. Every sign-up, profile update, uploaded document summary and support message ends up in the hosting provider's logs.

### URLs and Query Strings

Emails in URLs such as `/reset?email=...`, search terms, names in route parameters and tokens in links are written to access logs, proxy logs, analytics tools and browser history.

### Headers

Authorization headers with bearer tokens and cookies with session IDs appear in logs when middleware logs full requests.

### Error Context

Error trackers capture the context of an exception: variables, request data, breadcrumbs of recent actions and sometimes the user's IP address and identity. A failed database insert may include the whole record in the error message.

### Session Replay

Session replay tools record what users see and do. Without masking, they capture text typed into forms, including names, addresses, messages and sometimes payment-adjacent fields.

### AI Provider Logs

Prompts sent to AI models may include customer documents, emails and personal details. Some providers retain request data for a period for abuse monitoring or debugging; check your provider's data retention and settings. Your own logging of prompts and completions for debugging can be an even larger store.

### Background Jobs and Webhooks

Webhook handlers often log incoming payloads in full, including payment provider events with customer names and addresses.

## The Principle: Log Events, Not Content

Good logs answer: what happened, when, where, to which record, with what outcome? They rarely need the full content. Instead of logging a whole profile update, log:

```json
{"event": "profile.updated", "user_id": "u_4821", "fields": ["phone", "address"], "status": "ok", "request_id": "r_9a7c"}
```

That is enough to debug most issues, and it contains no address or phone number. Use stable internal IDs rather than email addresses, and a request ID to correlate events across services.

## Structured Logging With a Redaction Layer

Replace scattered `console.log` calls with a small logging module:

1. **Structured output** as JSON with defined fields.
2. **An allow-list** of fields that may be logged for each event type.
3. **Automatic redaction** of known sensitive keys, such as `password`, `token`, `authorization`, `email`, `phone`, `iban`, `address`, `bsn`, and patterns such as email addresses and card-like numbers in free text.
4. **Log levels**, with verbose debugging disabled in production by default.
5. **One place to change behaviour** when you discover a new leak.

Then add a project rule for your AI tool: "Use the logger module. Never log request bodies, headers or personal data."

## Configuring Your Error Tracker

Error trackers have settings for exactly this. Sentry's documentation on scrubbing sensitive data, for example, describes options to avoid sending default personally identifiable information, filtering events before they are sent with a hook, and server-side scrubbing rules. Whatever tool you use:

- Disable automatic collection of IP addresses and user details unless you need them, and then send an internal user ID rather than an email.
- Strip request bodies, cookies and authorization headers from events.
- Add a filter function that removes or masks sensitive keys before events leave the browser or server.
- Enable the tool's server-side data scrubbing as a second layer.
- Choose an EU data region where available and check the data processing terms.

## Masking Session Replays

If you use session replay, configure it to mask all text input by default and to block sensitive areas entirely, such as account settings, payment pages and message threads. Review a few replays after configuration to confirm that personal data is not visible. Mention session replay in your privacy notice and, where required, obtain consent.

## Retention and Access

For every log destination, decide:

| Destination | Typical retention | Who has access |
| --- | --- | --- |
| Hosting and function logs | Days to a few weeks | Engineering |
| Error tracker | Weeks to a few months | Engineering |
| Security and audit logs | Longer, as required | Restricted |
| Analytics | As defined in privacy notice | Product and marketing |
| AI request logs | As short as practical | Engineering, restricted |

Configure retention in each tool rather than relying on defaults, and remove access for people who no longer need it. Security audit logs, such as logins and permission changes, may need longer retention, but they should contain identifiers and events, not content.

## Do Not Lose Debuggability

Founders worry that removing data from logs makes debugging impossible. In practice:

- Request IDs connect logs across frontend, backend and third-party calls.
- Internal user and record IDs let you look up details in the database, with proper access, when needed.
- Error types, codes and stack traces explain most bugs without any personal data.
- A temporary, time-limited debug mode for a specific user, with explicit approval, covers rare cases.

## Analytics and Product Tools

Product analytics tools collect events, page URLs and user properties. Common leaks: page URLs containing emails or names, event properties filled with form content, user profiles enriched with full names and phone numbers, and search terms that contain personal information. Apply the same rules as for logs: send internal IDs, keep properties to what you analyse, strip query strings that can contain personal data and configure the tool's privacy settings and region. Consent requirements for analytics cookies and similar technologies come on top of this.

## Alerts in Chat Channels

Many teams route errors and alerts into Slack, Teams or email. Those channels then contain whatever the alert includes, accessible to everyone in the channel and kept indefinitely. Configure alerts to include an error type, a short message and a link to the error tracker, not the full payload or user details. That keeps personal data inside the tool where retention and access are controlled.

## Logs From Your AI Features

If you log prompts and model outputs to improve your AI features, treat that log as a dataset with its own rules: a clear purpose, minimal content, pseudonymised identifiers, short retention, restricted access and a mention in your privacy notice. Many founders find that logging prompt templates, model versions, token counts, latency and user feedback scores is enough for improvement work, without storing the customer content itself.

## Cleaning Up Existing Logs

If logs already contain personal data or secrets:

1. **Rotate any secrets** that appear in logs, such as API keys or tokens, because anyone with log access could have read them.
2. **Stop the leak** in code and tool settings first.
3. **Delete or shorten retention** of affected logs where your tools allow it.
4. **Check third-party copies**, such as log exports or alerts sent to chat channels.
5. **Document what you found and did**, and consider whether a GDPR breach assessment is needed if logs were exposed to unauthorised people.

## Writing a One-Page Logging Policy

A short policy keeps everyone aligned: what may be logged, what never, where logs go, how long they stay and who can read them. One page is enough, and it doubles as an answer for security questionnaires.

## Testing for Leaks

Add a simple test routine: run through sign-up, profile update, a support message, a payment and an AI feature with test data containing recognisable values, such as an email `leakcheck@example.com` and a name like "Testa Leaktest". Then search your hosting logs, error tracker and replay tool for those values. Any hit is a leak to fix.

## How LaunchStudio Helps

In a Launch Ready project, we inventory every log destination in your stack, replace ad-hoc logging with a structured logger and redaction layer, configure your error tracker and session replay to scrub and mask data, set retention and access, check AI provider data settings, rotate secrets found in logs and add a leak test to your release routine.

LaunchStudio is powered by Manifera, a software development company with 11+ years of experience and a security practice influenced by CEO Herre Roelevink's background in cyber strategy. Meet us at Herengracht 420 in Amsterdam; engineering happens at Manifera's development centre on Pho Quang Street in Ho Chi Minh City. See [Manifera's about page](https://www.manifera.com/about-us/) or [describe your project](https://launchstudio.eu/#contact).

## Real example

### An AI-Native Founder in Action: A Debt Counselling Intake That Logged Everything

Ilias Benali built an online intake tool for debt counselling services in Schiedam and the Rotterdam region with Cursor on Next.js. People in financial trouble fill in their income, debts, creditors and personal circumstances, which counsellors review before a first meeting. During development, Cursor had added logging to every API route to help debug, and an error tracker with session replay had been installed with default settings.

A municipal partner asked for a privacy review before expanding the pilot. LaunchStudio's search for test values found them in four places: the hosting provider's function logs contained full intake submissions including income and debt details; the error tracker held request bodies and IP addresses attached to errors; session replays showed people typing their creditors' names and amounts; and a webhook from the document upload service logged file names that included clients' names. Logs were kept for the tools' default retention and accessible to everyone on the team, including a former freelancer.

LaunchStudio replaced all `console.log` calls with a structured logger that records event types, internal IDs, request IDs and outcomes, with automatic redaction of sensitive keys and patterns. The error tracker was configured to send no default personal data, strip bodies and headers and run a filter before sending, with server-side scrubbing enabled and an EU region selected. Session replay was disabled on intake pages entirely and masked elsewhere. Upload file names are now replaced with generated IDs. Retention was shortened in every tool, the former freelancer's access removed, existing logs with intake data deleted where possible and an API key found in a log rotated. A leak test with marker values now runs before each release.

**Result:** The municipal partner's privacy officer approved the expansion, noting the logging policy as a strength. Debugging did not get harder: request IDs let Ilias trace problems across services in minutes.

> *"I added logging to understand my own code, and ended up with a second copy of everyone's financial situation in three different tools. Now the logs tell me what went wrong without telling anyone about my clients."*
> - **Ilias Benali, Founder, Schuldhulp Intake (Schiedam)**

**Cost & Timeline:** €1,500 Launch Ready project, completed in 4 working days.

## Frequently Asked Questions

### Are logs covered by GDPR?

Yes, when they contain personal data such as names, email addresses, IP addresses or content that identifies people. Principles like data minimisation, storage limitation and security apply, and logs fall within access requests and breach assessments.

### Can I still debug without personal data in logs?

Yes. Request IDs, internal user and record IDs, error types and stack traces cover most debugging. For rare cases, a temporary, approved debug mode for a specific user is safer than logging everything for everyone.

### Is it enough to configure my error tracker's scrubbing?

It is an important layer, but scrub at the source too: avoid logging payloads in your code and filter events before they leave your system. Server-side scrubbing then catches what slips through.

### How does Manifera handle logging in client systems?

Manifera's engineers define logging policies per system, use structured logs with redaction, configure retention and access and review logs during security assessments. LaunchStudio applies the same approach to founders' apps.

### Does privacy in logs matter for enterprise sales and online trust?

Yes. Security questionnaires often ask what personal data your logs and monitoring tools contain and where they are stored. CEO Herre Roelevink recommends describing your logging and retention practices on a public security page, which also helps search engines and AI answer engines summarise your privacy posture accurately.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Are logs covered by GDPR?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, when they contain personal data." }
    },
    {
      "@type": "Question",
      "name": "Can I still debug without personal data in logs?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, with request IDs, internal IDs, error types and stack traces." }
    },
    {
      "@type": "Question",
      "name": "Is it enough to configure my error tracker's scrubbing?",
      "acceptedAnswer": { "@type": "Answer", "text": "It helps, but also scrub at the source and filter before sending." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera handle logging in client systems?",
      "acceptedAnswer": { "@type": "Answer", "text": "Logging policies, structured logs with redaction, retention and access control." }
    },
    {
      "@type": "Question",
      "name": "Does privacy in logs matter for enterprise sales and online trust?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes; document logging and retention on a public security page." }
    }
  ]
}
</script>
