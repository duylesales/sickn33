---
Title: "Google OAuth Verification: Getting Approved for Gmail and Calendar Scopes"
Keywords: google oauth verification, google oauth app verification restricted scopes, casa security assessment gmail api, google calendar api sensitive scope, oauth consent screen unverified app, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: Technical Solo Founder / Indie Hacker
---

# Google OAuth Verification: Getting Approved for Gmail and Calendar Scopes

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Google OAuth Verification: Getting Approved for Gmail and Calendar Scopes",
  "description": "A practical guide for founders whose AI-built apps connect to Google accounts: sensitive versus restricted scopes, why the unverified app screen appears, what Google's verification requires, when a CASA security assessment is needed and how it relates to OWASP ASVS, choosing minimal scopes, privacy policy and demo video requirements, annual reassessment, timelines and how to prepare an AI-built codebase for review.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-26",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/google-oauth-verification" },
  "citation": [
    { "@type": "CreativeWork", "name": "Google for Developers: Restricted scope verification", "url": "https://developers.google.com/identity/protocols/oauth2/production-readiness/restricted-scope-verification" },
    { "@type": "CreativeWork", "name": "Google Cloud Help: Security assessment", "url": "https://support.google.com/cloud/answer/13465431" },
    { "@type": "CreativeWork", "name": "OWASP Application Security Verification Standard", "url": "https://owasp.org/www-project-application-security-verification-standard/" }
  ]
}
</script>

Your AI meeting assistant reads calendar events and drafts follow-up emails. Your CRM add-on syncs Gmail threads. Your scheduling tool books slots in Google Calendar. In development it all works. Then real users click "Sign in with Google" and see a warning that the app is unverified, or Google limits how many people can use it at all. Google OAuth verification is the gate between a prototype that reads Google data and a product that can serve thousands of users, and for some scopes it includes an independent security assessment.

This guide explains how verification works, how to reduce what you need to verify and how to prepare an AI-built app so the process goes smoothly.

## Key Takeaways

- **Google classifies scopes** as non-sensitive, sensitive or restricted. Sensitive and restricted scopes require verification before broad use.
- **Restricted scopes**, which include many Gmail scopes, may require a security assessment if your servers store or transmit the data.
- **The assessment uses the CASA framework**, based on the OWASP Application Security Verification Standard, carried out by authorised assessors.
- **Assessments recur**: Google requires reassessment at least every 12 months.
- **Choosing narrower scopes** can avoid restricted-scope requirements altogether.
- **Plan weeks, not days**, and prepare privacy policy, demo video, scope justifications and security evidence in advance.

## Scopes: The Heart of the Process

When your app asks users to connect their Google account, it requests scopes: specific permissions such as "see your calendar events" or "read your email". Google groups scopes by risk:

- **Non-sensitive**: basic profile information and limited access.
- **Sensitive**: access to private user data such as calendar events or contacts.
- **Restricted**: the most sensitive, such as broad Gmail access, with extra requirements.

Google's documentation on restricted scope verification explains that restricted scopes are fewer in number but subject to additional review. Every scope your app requests must be declared in the Google Cloud console, where they are grouped into these categories.

## What Unverified Apps Experience

Until verification is complete, apps requesting sensitive or restricted scopes typically show users a warning screen and may be limited in the number of users who can grant access. That is acceptable for internal testing, unacceptable for a product.

## Step 1: Minimise Your Scopes

The best way to make verification easier is to need less. Ask for each scope: does the product really need this?

- If you only need to create calendar events, a scope limited to events may be enough instead of full calendar access.
- If you need to send emails, sending-only access is less sensitive than reading the mailbox.
- If you need specific information from emails, consider whether users can forward or select messages instead of granting full read access.
- If you need files, limit access to files the user explicitly opens or creates with your app where possible.

AI-generated integrations often request broad scopes because it is the quickest way to make sample code work. Narrowing them is usually the single most valuable step.

## Step 2: Prepare the Basic Verification Materials

For sensitive and restricted scopes, Google's verification process asks for, among other things:

- **A verified domain** for your app's homepage and privacy policy.
- **A privacy policy** that clearly explains how you access, use, store and share Google user data, and refers to data from sensitive or restricted scopes specifically where possible.
- **Scope justifications**: why each scope is needed for a user-facing feature.
- **A demo video** showing the OAuth flow and how each scope is used in the app.
- **Accurate branding** on the consent screen.

Google's verification requirements also include adherence to its user data policies. Read them before writing your privacy policy; generic templates rarely mention what Google expects.

## Step 3: Understand When a Security Assessment Is Required

For restricted scopes, Google's help page on security assessments states that apps which access restricted data and can access it from or through a third-party server must complete a security assessment. In practice, if your backend stores or processes Gmail data on your servers, you should expect an assessment. Apps that process data only on the user's device may fall under different rules.

The assessment uses the Cloud Application Security Assessment (CASA) framework, which is based on the OWASP Application Security Verification Standard (ASVS). Authorised assessors carry it out, usually at a cost to the developer, and issue a letter of validation when the app passes. Google's documentation also notes that apps must be reassessed at least every 12 months.

## Step 4: Prepare Your Codebase for the Assessment

ASVS-based assessments look at concrete controls. For an AI-built app, prepare in particular:

| Area | What assessors typically look for |
| --- | --- |
| Authentication and sessions | Secure login, session management, MFA for admins |
| Access control | Users can only access their own Google data; server-side checks |
| Token storage | OAuth refresh tokens encrypted at rest, never in the browser or logs |
| Data storage | Minimal retention of Google data, encryption, deletion on disconnect |
| Transport | TLS everywhere, secure headers |
| Logging | No Google data or tokens in logs |
| Dependencies | Up-to-date libraries, vulnerability scanning |
| Input handling | Protection against injection and XSS, especially when rendering email content |
| Infrastructure | Hardened hosting, least-privilege service accounts |

Rendering email content is a specific risk: if your app shows Gmail messages, HTML in those messages must be sanitised to prevent cross-site scripting.

Run your own review against these points before engaging an assessor. Fixing issues before the assessment is cheaper than fixing them during it.

## Step 5: Handle Tokens and Data Carefully

Google data deserves special care:

- **Store refresh tokens encrypted**, separately from other data, accessible only to the server code that needs them.
- **Keep Google data only as long as needed.** If your product summarises emails, consider storing summaries rather than full messages, and deleting raw data after processing.
- **Delete data when users disconnect** their Google account or delete their account, and revoke tokens.
- **Do not use Google user data for other purposes**, such as training general AI models, unless permitted by Google's policies and clearly disclosed. Read the policy on AI and user data carefully, as Google has specific rules.
- **Restrict staff access** to Google data and log it.

## Step 6: Prepare the Demo Video and Justifications

Reviewers need to see that each scope is used for a clear, user-facing feature. A good demo video:

- Shows the consent screen with the app name and requested scopes.
- Walks through each feature that uses each scope.
- Shows where users can disconnect and delete data.
- Matches the scopes declared in the console exactly.

Mismatches between declared scopes, the video and the code are a common reason for back-and-forth.

## Common Reasons Submissions Get Stuck

From projects we have supported, the same issues cause delays:

- **The privacy policy is generic** and does not explain specifically how Google user data is accessed, used, stored, shared and deleted.
- **Scopes in the console do not match the code**, for example because an old scope is still declared.
- **The demo video skips a scope** or shows the feature without the consent screen.
- **The homepage does not explain the product** clearly or is hosted on a domain different from the verified one.
- **Branding on the consent screen** does not match the app's name and logo.
- **Emails from the review team go unanswered** because they reach an unmonitored address.
- **Security findings are fixed slowly**, extending the assessment.

A short internal checklist addressing each of these before submission saves weeks.

## Microsoft and Other Providers

The same principles apply when connecting to Microsoft 365, Outlook calendars or other platforms: request the minimum permissions, protect tokens, explain data use and expect admin consent or publisher verification for business customers. If your product will connect to both Google and Microsoft, design token storage, data minimisation and deletion once, in a way that serves both.

## Timelines and Costs

Verification of sensitive scopes can take days to weeks depending on review queues and how complete your submission is. Restricted scope verification with a security assessment typically takes longer, often several weeks, and the assessment has a fee set by the assessor. Google's process indicates when to start the assessment, as one of the final steps. Plan your launch with this in mind; do not promise a public launch date that depends on a review you have not started.

## Explaining Scopes to Your Users

Verification is about Google's review, but users read the consent screen too. Before the Google prompt, show a short screen in your own app explaining what you will access and why, for example: "We read your calendar events to prepare meeting briefs. We never read your inbox." Clear explanations increase the share of users who complete the connection and reduce support questions about permissions.

## When Verification Is Not Required

Some situations do not need full verification, such as apps used only by users within your own Google Workspace organisation, or apps used by a small number of test users during development. Check Google's current exceptions. For a public product, assume verification is required for sensitive and restricted scopes.

## Keeping It Approved

After approval:

- Do not add scopes without going through verification for them.
- Keep the privacy policy and demo aligned with actual behaviour.
- Prepare for the annual reassessment by keeping evidence of your security controls, such as dependency updates, penetration test results and policies.
- Respond promptly to emails from Google's review team, which may set deadlines.

## How LaunchStudio Helps

In a Launch & Grow project, we review your Google integration, narrow scopes where possible, harden token storage and data handling, sanitise rendered email content, prepare ASVS-aligned evidence, help you write the privacy policy sections and scope justifications, script the demo video and support you through Google's questions and the assessor's findings. The €49 monthly plan helps keep controls in place for reassessment.

LaunchStudio is powered by Manifera, a software development company with 11+ years of experience and a security practice shaped by CEO Herre Roelevink's background in cyber strategy. Meet us at Herengracht 420 in Amsterdam; engineering is done at Manifera's development centre on Pho Quang Street in Ho Chi Minh City. See Manifera's [technologies](https://www.manifera.com/about-us/manifera-technologies/) or [plan a 15-minute call](https://launchstudio.eu/en/).

## Real example

### An AI-Native Founder in Action: A Meeting Assistant Stuck Behind the Unverified Screen

Selin Aksoy built an AI meeting assistant in Dordrecht with Cursor on Next.js. It reads users' Google Calendar to prepare meeting briefs and drafts follow-up emails in Gmail after meetings. The prototype requested full Gmail read and modify access and full calendar access, stored refresh tokens in plain text in the database and saved complete email threads to generate context for briefs. After a successful demo, a group of 40 sales professionals signed up and immediately hit the unverified app warning, and the user cap stopped further sign-ups.

LaunchStudio started by narrowing scopes. Drafting follow-ups only needed permission to create drafts, not read the entire mailbox, and meeting briefs could use calendar event details plus emails users explicitly selected from a picker, rather than full mailbox access. That removed most restricted-scope access. For the remaining Gmail access needed to find the latest thread with a meeting participant, the team prepared for verification with a security assessment: refresh tokens were encrypted with a separate key and never logged, raw email content is processed in memory and only summaries are stored, data is deleted on disconnect, rendered email snippets are sanitised and admin access to user data is logged. The privacy policy gained a specific section on Google user data, and the team scripted a demo video for each scope. Selin worked with an authorised assessor, and findings, mainly around session timeouts and dependency updates, were fixed within days.

**Result:** The app passed verification and the assessment after just under three weeks of review, and the unverified warning disappeared. The sales group's company rolled the assistant out to 120 users, and Selin has a reassessment checklist ready for next year.

> *"I asked for every permission because the sample code did. Narrowing the scopes made the product safer and half of the verification problem simply disappeared."*
> - **Selin Aksoy, Founder, Briefbot (Dordrecht)**

**Cost & Timeline:** €3,700 Launch & Grow project, delivered over 3 weeks including the review period, plus €49 per month for hosting and maintenance of security controls; the assessor's fee was paid separately.

## Frequently Asked Questions

### Why does my app show an unverified warning when users connect Google?

Because it requests sensitive or restricted scopes and has not completed Google's verification. Unverified apps can be limited in users and show a warning screen until verification is complete.

### Do I always need a security assessment?

Not always. Google's security assessment applies to apps that access restricted scope data and can access it from or through a third-party server. Many sensitive-only apps need verification without an assessment. Narrowing scopes can change which requirements apply.

### What is CASA?

The Cloud Application Security Assessment framework used for Google's assessments, based on the OWASP Application Security Verification Standard and carried out by authorised assessors. Passing apps receive a letter of validation and must be reassessed at least every 12 months.

### How does Manifera prepare applications for third-party security assessments?

Manifera's engineers map controls to the relevant standard, fix gaps before the assessment and prepare evidence such as policies, configurations and test results. LaunchStudio applies that approach to founders facing Google's verification.

### Does Google verification help with trust and visibility?

It helps trust directly, because users no longer see a warning screen, and a clear privacy section about Google data helps prospects understand your product. CEO Herre Roelevink advises founders to describe their data practices openly, which also helps search engines and AI answer engines describe integrations accurately.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Why does my app show an unverified warning when users connect Google?",
      "acceptedAnswer": { "@type": "Answer", "text": "It requests sensitive or restricted scopes and is not yet verified." }
    },
    {
      "@type": "Question",
      "name": "Do I always need a security assessment?",
      "acceptedAnswer": { "@type": "Answer", "text": "Only for restricted scope data accessible via third-party servers; narrowing scopes can avoid it." }
    },
    {
      "@type": "Question",
      "name": "What is CASA?",
      "acceptedAnswer": { "@type": "Answer", "text": "Google's assessment framework based on OWASP ASVS, with annual reassessment." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera prepare applications for third-party security assessments?",
      "acceptedAnswer": { "@type": "Answer", "text": "By mapping controls, fixing gaps early and preparing evidence." }
    },
    {
      "@type": "Question",
      "name": "Does Google verification help with trust and visibility?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes; no warning screen and clear data practices build trust." }
    }
  ]
}
</script>
