---
Title: "Data Subject Access Requests: Answering GDPR DSARs From an AI-Built App"
Keywords: data subject access requests, gdpr dsar saas, right of access article 15, dsar one month deadline, processor assist controller dsar, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: AI-Native Founder (Non-Technical)
---

# Data Subject Access Requests: Answering GDPR DSARs From an AI-Built App

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Data Subject Access Requests: Answering GDPR DSARs From an AI-Built App",
  "description": "A step-by-step guide for founders who receive GDPR data subject access requests: what Article 15 requires, the one-month deadline and possible extension, verifying identity, finding personal data across your database, files, logs, email and third-party tools, protecting other people's data, controller versus processor roles in SaaS, AI-generated data and how to build a repeatable DSAR process into an app built with Lovable, Bolt or Cursor.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-20",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/data-subject-access-requests" },
  "citation": [
    { "@type": "CreativeWork", "name": "GDPR Article 15: Right of access by the data subject", "url": "https://gdpr-info.eu/art-15-gdpr/" },
    { "@type": "CreativeWork", "name": "GDPR Article 12: Transparent information and modalities", "url": "https://gdpr-info.eu/art-12-gdpr/" },
    { "@type": "CreativeWork", "name": "EDPB Guidelines 01/2022 on data subject rights: Right of access", "url": "https://www.edpb.europa.eu/our-work-tools/our-documents/guidelines/guidelines-012022-data-subject-rights-right-access_en" }
  ]
}
</script>

The email is polite and short: "Under Article 15 of the GDPR, I request a copy of all personal data you hold about me." For a founder who built a product in a few months with an AI tool, it can trigger real anxiety. Where is all that data? In the database, obviously, but also in uploaded files, logs, the email provider, the analytics tool, the CRM, the support inbox and the AI provider's request logs. And the clock is running. Handling data subject access requests well is one of the most concrete GDPR obligations a young company faces, and with a little preparation it becomes routine.

This guide explains what the law requires, how to find the data and how to build a repeatable process. It is practical guidance, not legal advice.

## Key Takeaways

- **People have a right to a copy of their personal data** and to information about how it is processed.
- **Respond without undue delay and at the latest within one month**, extendable by two further months for complex or numerous requests, with notice and reasons.
- **Verify identity proportionately** before disclosing data.
- **Look everywhere**: database, files, logs, email, support tools, analytics, CRM and processors.
- **Protect other people's data** in the copy, for example colleagues' names and comments.
- **In B2B SaaS you are often a processor**: the request belongs with your customer, and you assist.
- **Build an internal export tool**, so a request takes an hour instead of a week.

## What the Law Requires

Article 15 of the GDPR gives individuals the right to obtain confirmation of whether their personal data is being processed, a copy of that data and information including:

- The purposes of processing.
- The categories of personal data.
- The recipients or categories of recipients, especially in other countries.
- How long the data will be stored, or the criteria for deciding.
- The right to request rectification, erasure or restriction, and to object.
- The right to complain to a supervisory authority, in the Netherlands the Autoriteit Persoonsgegevens.
- The source of the data if it was not collected from the person.
- The existence of automated decision-making, including profiling, with meaningful information about the logic involved and its consequences, where applicable.

Article 12 sets the procedure: information must be concise, transparent and easy to understand; the first copy is free; and the deadline is one month from receipt, extendable by two further months where necessary given the complexity and number of requests, in which case you must inform the person within the first month and explain why. The European Data Protection Board's guidelines on the right of access give detailed interpretation and examples.

## Step 1: Recognise the Request

Requests do not have to mention Article 15 or use a specific form. "Can you send me everything you have about me?" in a support chat is a request. Train yourself and your team to recognise them, log them with the date received and route them to one person.

## Step 2: Controller or Processor?

This step is often missed in SaaS.

- If people use your product directly, such as a consumer app or a tool where users sign up individually, you are usually the **controller** for their data. You answer the request.
- If businesses use your product to process data about their own employees, clients or patients, the business is usually the **controller** and you are the **processor**. The request should be handled by your customer, and your data processing agreement normally obliges you to assist.

For a processor, the right response to a request from your customer's employee is typically: inform your customer promptly, as agreed in the processing agreement, and help them retrieve the data, rather than answering the employee directly. Some products have both roles: you are controller for your customers' account data and processor for the content they store.

## Step 3: Verify Identity Proportionately

Disclosing someone's data to the wrong person is itself a data breach. Verify identity with means proportionate to the risk:

- If the request comes from the email address registered on the account, confirming through that address or the logged-in account is usually enough.
- If it comes from another address, ask the person to confirm from the registered address or log in.
- Do not ask for more information than needed. Requesting a copy of a passport for a low-risk account is generally disproportionate.

Record how you verified identity.

## Step 4: Find All the Data

Make a data map of your product. For a typical AI-built SaaS:

| Location | Examples of personal data |
| --- | --- |
| Main database | Profile, records the user created, records about the user |
| Authentication system | Email, login history, linked accounts |
| File storage | Uploaded documents, images, generated files |
| Logs and error tracking | IP addresses, user IDs, request data |
| Email provider | Sent emails, delivery logs |
| Payment provider | Payment history, billing details |
| Support tools | Tickets, chat transcripts |
| CRM and marketing tools | Lead data, campaign interactions |
| Analytics | Events linked to the user or device |
| AI provider | Prompts and outputs, if stored or logged |
| Backups | Copies of all of the above |

For backups, you generally do not need to restore old backups to answer a request if the data is identical to live data, but be transparent about backup retention in your information.

## Step 5: Protect Other People

Article 15(4) states that the right to obtain a copy must not adversely affect the rights and freedoms of others. In many products, data about one person contains data about others:

- Comments and feedback written by colleagues.
- Messages exchanged with other users.
- Shared documents and team records.
- Support tickets mentioning other customers.

Review the copy and redact or summarise where disclosing other people's personal data would harm them, while still giving the requester their own data. The EDPB guidelines discuss how to balance this. Do not use it as an excuse to withhold the requester's own data.

## Step 6: AI-Generated Data

AI features create new categories of personal data: summaries of a person's activity, classifications, scores, recommendations and generated texts about them. These are personal data if they relate to an identifiable person, and they belong in the copy. If AI is used to make decisions with legal or similarly significant effects, the person is entitled to meaningful information about the logic involved. Make sure your data model stores AI-generated outputs in a way you can find per person.

## Step 7: Deliver the Response

Provide:

- A cover letter or email with the information required by Article 15 in plain language.
- The copy of the data in a commonly used electronic format if the request was made electronically, such as a ZIP with JSON or CSV files and the original uploaded files, or a readable PDF summary plus files.
- An explanation of how to read the files.
- A secure delivery method, such as a time-limited download link behind login or an encrypted archive with the password sent separately.

Record what you sent and when.

## Build an Export Tool, Not a Ritual

Answering a request manually means querying tables, downloading files and searching logs every time. For a growing product, build an internal tool:

1. An admin function that takes a user ID or email.
2. A background job that collects data from every table and storage bucket that references the user.
3. Connectors or documented manual steps for external tools such as the email provider, CRM and support system.
4. Automatic redaction suggestions for fields containing other users' identifiers.
5. A generated archive and a draft cover letter.
6. A log entry for the request.

This also helps with data portability requests and with erasure, because the same map tells you what to delete.

## Other Rights That Follow the Same Path

An access request is often followed by another request: correct this, delete that, stop using my data for marketing, give me my data in a format I can take elsewhere. Your data map and export tool are the foundation for all of them:

- **Rectification**: correct inaccurate data in every system where it is copied, not only the main profile.
- **Erasure**: delete or anonymise data across database, storage, external tools and, according to your retention practice, backups, unless you must keep it for legal reasons such as bookkeeping.
- **Objection and restriction**: stop specific processing, such as marketing, while keeping what is needed for the service.
- **Portability**: provide data the person gave you in a structured, machine-readable format.

Handle each through the same log, with the same deadline tracking.

## Requests That Seem Unreasonable

Occasionally a request is very broad, repeated or part of a dispute. The GDPR allows refusing or charging a reasonable fee for requests that are manifestly unfounded or excessive, but the bar is high and you must be able to demonstrate it. In most cases, the better route is to answer completely and on time. A request made during a conflict, such as a dismissal, is still a valid request.

## Training Everyone Who Talks to Customers

Founders, support staff and sales people all receive messages from users. Give them a two-line rule: "If someone asks for their data, or for deletion or correction, log it in the request tracker today and tell the privacy owner." That single habit prevents most missed deadlines.

## Common Mistakes

- **Missing the deadline** because the request was buried in a support inbox.
- **Answering for a customer when you are their processor.**
- **Sending another person's data** because identity was not verified.
- **Exporting only the profile table** and forgetting files, logs and third-party tools.
- **Including colleagues' comments verbatim** without considering their rights.
- **Sending files by unprotected email attachment.**
- **Charging a fee** for a first request.

## How LaunchStudio Helps

In a Launch Ready project, we map where personal data lives in your app and connected services, build an admin export that collects a person's data into a structured archive, add redaction support for data about others, set up secure delivery and logging, and help you write templates for responses and for assisting customers as a processor. The same map supports erasure and retention.

LaunchStudio is powered by Manifera, a software development company with 11+ years of experience building GDPR-conscious applications for European clients. Meet us at Herengracht 420 in Amsterdam; engineering is done at Manifera's development centre on Pho Quang Street in Ho Chi Minh City. Learn more about [Manifera's custom software development](https://www.manifera.com/services/custom-software-development/) or [send us your questions](https://launchstudio.eu/#contact).

## Real example

### An AI-Native Founder in Action: An HR Feedback Tool and a Former Employee's Request

Pim de Ruiter built a continuous feedback and performance-review SaaS for mid-sized companies around Utrecht in Lovable with Supabase and an AI feature that summarises feedback into development themes. A former employee of one customer emailed Pim directly, requesting all personal data the platform held about her, including "every piece of feedback written about me and the AI summaries".

Pim was unsure who should answer and how. His database held her profile, feedback received and given, review documents, AI-generated summaries and comments by colleagues and managers. Logs contained her user ID and IP addresses, and the email provider had delivery records. There was no export function, and the AI summaries were stored in a JSON field that mixed several employees.

LaunchStudio first clarified roles with Pim: for employee data, his customer is controller and Pim processor. Pim forwarded the request to the customer within a day, as his data processing agreement required, and offered help. The team then built an admin export that collects a person's data from all relevant tables, storage and logs into a ZIP with CSV and JSON files and original documents, restructured AI summaries so each is linked to one person and flags feedback entries for review, so the customer can decide how to handle colleagues' names and comments. Delivery goes through a time-limited link. A request log tracks each request's deadline, and templates cover both controller responses and processor assistance.

**Result:** The customer answered the former employee within three weeks with a complete, reviewed copy, and praised Pim's support in a reference call with a prospective client. The export tool now handles requests in under an hour.

> *"My first reaction was to answer her myself and send everything. It turned out the request belonged to my customer, and half the data was about her colleagues. Now I know exactly who answers what, and the export takes minutes."*
> - **Pim de Ruiter, Founder, Feedbackroute (Zeist)**

**Cost & Timeline:** €1,750 Launch Ready project, completed in 5 working days.

## Frequently Asked Questions

### How long do I have to answer a data subject access request?

Without undue delay and at the latest within one month of receipt. Where necessary, because of complexity or the number of requests, the period can be extended by two further months, provided you inform the person within the first month and explain why.

### Can I ask for ID before answering?

You may verify identity with proportionate means. Confirming through the registered email address or a logged-in session is usually enough. Asking for passport copies for ordinary accounts is generally disproportionate.

### What if the data includes information about other people?

The copy must not adversely affect others' rights. Review and redact other people's personal data where needed, while still providing the requester's own data.

### How does Manifera support GDPR obligations in client systems?

Manifera's engineers design data models that make it possible to find, export and delete a person's data reliably, and build admin tools for these tasks. LaunchStudio brings that capability to founders' AI-built apps.

### Does a clear privacy process help with trust and visibility?

Yes. A privacy page that explains how people can request their data, and a fast, respectful process, build trust. CEO Herre Roelevink sees clear privacy information as part of how buyers, search engines and AI answer engines judge whether a young product is trustworthy.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "How long do I have to answer a data subject access request?",
      "acceptedAnswer": { "@type": "Answer", "text": "Within one month, extendable by two months for complex or numerous requests with notice." }
    },
    {
      "@type": "Question",
      "name": "Can I ask for ID before answering?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, proportionately; confirming via the registered email is usually enough." }
    },
    {
      "@type": "Question",
      "name": "What if the data includes information about other people?",
      "acceptedAnswer": { "@type": "Answer", "text": "Redact others' data where needed while still providing the requester's own data." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera support GDPR obligations in client systems?",
      "acceptedAnswer": { "@type": "Answer", "text": "By designing data models and admin tools to find, export and delete personal data." }
    },
    {
      "@type": "Question",
      "name": "Does a clear privacy process help with trust and visibility?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes; clear privacy information builds trust with buyers and AI answer engines." }
    }
  ]
}
</script>
