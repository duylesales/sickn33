---
Title: "Records of Processing Activities for a Small SaaS: A Practical GDPR Article 30 Template"
Keywords: records of processing activities for a small saas, gdpr article 30 template, ropa saas startup, register van verwerkingsactiviteiten, controller and processor records, LaunchStudio, Manifera
Buyer Stage: Awareness
Target Persona: SaaS Founder Scale-Up
---

# Records of Processing Activities for a Small SaaS: A Practical GDPR Article 30 Template

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Records of Processing Activities for a Small SaaS: A Practical GDPR Article 30 Template",
  "description": "How founders of AI-built SaaS products can create records of processing activities under GDPR Article 30: why the small-company exemption rarely applies, the difference between controller and processor records, what each entry must contain, how to map processing from your app's tables, sub-processors and features, and how to keep the register current as AI tools add new features.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-02-17",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/records-of-processing-activities" },
  "citation": [
    { "@type": "CreativeWork", "name": "GDPR Article 30: Records of Processing Activities", "url": "https://gdpr-info.eu/art-30-gdpr/" },
    { "@type": "CreativeWork", "name": "GDPR Article 28: Processor", "url": "https://gdpr-info.eu/art-28-gdpr/" },
    { "@type": "CreativeWork", "name": "GDPR Article 6: Lawfulness of Processing", "url": "https://gdpr-info.eu/art-6-gdpr/" },
    { "@type": "CreativeWork", "name": "EDPB: Data Protection Guide for Small Business", "url": "https://www.edpb.europa.eu/sme_en" },
    { "@type": "CreativeWork", "name": "Autoriteit Persoonsgegevens: Basic GDPR", "url": "https://www.autoriteitpersoonsgegevens.nl/en/themes/basic-gdpr" }
  ]
}
</script>

Records of processing activities for a small SaaS sound like paperwork for large corporations, and many founders of AI-built products assume they are exempt. Then an enterprise customer's privacy officer asks for your processing register during procurement, or a data subject request reveals that nobody knows which systems hold a customer's data. GDPR Article 30 requires organisations to keep records describing their processing. For SaaS companies, the register is also one of the most useful documents you can have: it tells you what data you have, why, where it goes and how long you keep it.

This guide explains who needs records, what they must contain, how controller and processor records differ and how to build a practical register from your app's database, integrations and features.

## Key Takeaways

- **Most SaaS companies need records**, because the small-company exemption does not apply to regular processing.
- **You usually need two sets**: controller records for your own processing and processor records for processing on behalf of customers.
- **Article 30 lists the required content**: purposes, categories of data and data subjects, recipients, transfers, retention and security measures.
- **Build the register from reality**: your tables, integrations, AI features, analytics and support tools.
- **Keep it current.** Add a step to your release routine whenever a feature processes new personal data.
- **A good register makes everything else easier**: privacy policy, DPAs, DPIAs and data subject requests.

## Do You Really Need Records?

Article 30 of the GDPR requires controllers and processors to maintain records of processing activities. It includes an exemption for organisations with fewer than 250 employees, but the exemption does not apply when processing is likely to result in a risk to individuals, is not occasional or includes special categories of data or criminal data. A SaaS product processes personal data continuously: user accounts, customer records, logs. That is not occasional. In practice, almost every SaaS company should keep records, regardless of size.

The EDPB's data protection guide for small business and the Autoriteit Persoonsgegevens both provide accessible guidance on GDPR basics, including documentation obligations.

## Controller Records and Processor Records

The GDPR distinguishes controllers, who decide why and how personal data is processed, and processors, who process data on behalf of a controller. Article 28 sets out the processor relationship.

For a typical B2B SaaS:

| Processing | Your role | Records |
| --- | --- | --- |
| Your own customer accounts, billing, marketing, support | Controller | Controller records under Article 30(1) |
| Data your customers put into your app about their clients, staff or patients | Processor | Processor records under Article 30(2) |
| Your use of hosting, email, AI and analytics providers | They are your processors or sub-processors | Listed as recipients in your records |

A consumer app where users manage their own data is usually mostly controller processing. A B2B tool where companies manage data about other people is usually both.

## What Controller Records Must Contain

Article 30(1) lists the content. For each processing activity:

1. Name and contact details of the controller and, where applicable, the data protection officer.
2. Purposes of the processing.
3. Categories of data subjects and categories of personal data.
4. Categories of recipients, including those in third countries.
5. Transfers to third countries and safeguards, where applicable.
6. Envisaged time limits for erasure, where possible.
7. A general description of technical and organisational security measures, where possible.

Many organisations add the legal basis under Article 6, the source of the data and the systems involved. These are not all strictly required in the record, but they make the register far more useful.

## What Processor Records Must Contain

Article 30(2) requires processors to record, for each controller on whose behalf they act: name and contact details of the processor and each controller, categories of processing carried out, transfers to third countries with safeguards and a general description of security measures. For a SaaS company with hundreds of customers, a practical approach is one processor record describing the standard service, plus a list of customers acting as controllers, referencing your data processing agreement.

## Building the Register From Your App

The best register is built from what your systems actually do, not from a template filled in from memory. A practical method:

**Step 1: List features and flows.** Sign-up, onboarding, the core product features, billing, email notifications, support chat, analytics, AI features, exports and integrations.

**Step 2: Map data to tables.** For each feature, list the Supabase tables and columns with personal data. Note sensitive fields, such as health information, financial data or identification numbers.

**Step 3: List recipients.** Hosting and database provider, email service, payment provider, AI model provider, analytics, error tracking, support tool, accounting software. These are your processors or sub-processors.

**Step 4: Note transfers.** For each provider, where data is stored and processed, and which safeguards apply, such as adequacy decisions or standard contractual clauses.

**Step 5: Define retention.** How long each category is kept, and how deletion happens in practice, such as a scheduled job.

**Step 6: Describe security.** Access control, encryption, logging, backups, staff access policies.

## A Practical Template

A simple spreadsheet with one row per processing activity works well:

| Column | Example |
| --- | --- |
| Activity | Customer account management |
| Role | Controller |
| Purpose | Providing access to the service, account administration |
| Legal basis | Contract |
| Data subjects | Users of customer organisations |
| Personal data | Name, email, role, login history |
| Systems | Supabase auth and profiles table |
| Recipients | Hosting provider, email provider |
| Transfers | None outside EEA, or provider X under standard contractual clauses |
| Retention | Account lifetime plus 90 days |
| Security | RLS, MFA for admins, encrypted backups |
| Owner | Founder |
| Last reviewed | 2027-02-01 |

Typical activities for a SaaS: account management, core service delivery as processor, billing and invoicing, customer support, product analytics, marketing emails, AI feature processing, security logging, recruitment if you hire.

## AI Features Deserve Their Own Entries

AI features often send personal data to external providers: prompts containing customer names, documents with personal details, transcripts. Record each AI feature as a processing activity or a clearly described part of the service, with the provider as recipient, the data sent, any transfer outside the EEA, retention at the provider according to your agreement and what your customers have been told. This entry is often the first thing enterprise privacy officers ask about.

## Keeping the Register Current

AI-built products change quickly. A prompt adds a new integration, and suddenly customer data flows to a new provider. Add a simple question to your release routine: "Does this change process new personal data, use a new provider or change retention?" If yes, update the register and, where needed, your privacy policy and sub-processor list. Review the whole register at least once a year.

## How the Register Helps Elsewhere

- **Privacy policy**: written from the register, so it is accurate.
- **Data processing agreements**: your sub-processor list and security description come straight from it.
- **Data subject requests**: you know which systems to search and where to delete.
- **DPIAs**: high-risk activities identified in the register are candidates for an impact assessment.
- **Breach response**: you know what data was in an affected system and whom to notify.
- **Security questionnaires**: many questions are answered by the register.

## Processing Activities a Typical SaaS Overlooks

When founders write their first register, they usually list the obvious activities, such as accounts and billing, and miss the quieter ones. Each of the following often involves personal data and deserves an entry or at least a mention:

| Activity | Why it is easy to miss | What to record |
| --- | --- | --- |
| Error tracking | Configured once and forgotten | Data captured in error reports, provider, retention |
| Server and access logs | Generated automatically | IP addresses, user IDs, retention period |
| Backups | Seen as infrastructure, not processing | Retention, location, who can restore |
| Support inbox | Lives outside the app | Ticket contents, attachments, helpdesk provider |
| Sales pipeline | Managed in a separate CRM | Prospect contact details, source, legal basis |
| Product emails | Sent by a third-party service | Email addresses, open tracking, provider |
| Internal admin tools | Built quickly with broad access | Who can view customer data and why |
| Testing with production data | A shortcut nobody documents | Whether real data is copied to staging |

Testing with production data is a common surprise. If you copy your production database to a staging environment so an AI coding tool can work with realistic data, that copy is processing too, often with weaker security. Either anonymise the copy or record it and protect it accordingly.

## Who Owns the Register?

In a small company, the founder usually owns the register, with input from whoever builds the product. As the team grows, ownership should sit with a named person, for example an operations lead or a privacy officer, with engineers responsible for flagging changes. Ownership matters because a register without an owner is outdated within months. A simple rule works well: the person who approves a release that adds a new provider or new category of personal data also confirms that the register has been updated.

## Sharing the Register With Customers and Regulators

The register is an internal document. A supervisory authority can ask to see it, and you must make it available on request. Enterprise customers often ask for parts of it during procurement, usually the processor description, the sub-processor list and the security measures. You do not need to share the full internal register with customers. Many SaaS companies publish a sub-processor list and a security overview, and share a summary of processing on request under a confidentiality agreement. Keeping the register in a structured format makes it easy to produce these extracts without rewriting them each time.

## Common Mistakes With Records

- Assuming the small-company exemption applies to a SaaS product.
- Only keeping controller records while acting as processor for customers.
- A register copied from a template that does not match the app.
- Missing AI providers, analytics and error tracking as recipients.
- Retention periods written down but not implemented.
- No owner and no review date.
- Forgetting backups, logs and staging copies of production data.
- Writing the register once for a customer request and never opening it again.

## How LaunchStudio Helps

In a Launch Ready project focused on compliance readiness, we map your app's tables, integrations and AI features into a processing register, identify data flows to providers, check that retention and deletion are actually implemented and align your privacy policy and sub-processor list. We work alongside your legal or privacy adviser, who remains responsible for legal interpretation.

LaunchStudio is backed by Manifera's 120+ engineers, who document and implement data protection measures for clients in regulated sectors. Meet us at Herengracht 420 in Amsterdam, or at Manifera's offices on Tras Street in Singapore and Pho Quang Street in Ho Chi Minh City. Explore [Manifera's portfolio](https://www.manifera.com/portfolio/) or [book a free 15-minute call](https://launchstudio.eu/en/).

## Real example

### An AI-Native Founder in Action: The Register a School Board Asked For

Jasmijn Kok built a parent communication app for primary schools around Gouda and Woerden in Lovable with Supabase. Teachers send updates and photos, parents receive notifications and schools manage class lists. A school board covering twelve schools wanted to adopt the app and asked for her processing register, her sub-processor list and a description of how pupils' data was handled. Jasmijn had a privacy policy generated by an AI tool, and nothing else.

LaunchStudio mapped every feature to tables and providers. The review found that pupil names and class information were sent to an AI provider to generate weekly summaries, an error tracking tool captured message contents in error reports, photos of pupils were kept indefinitely and an analytics script recorded page URLs that included pupil names. None of this appeared in the privacy policy.

The team built controller and processor registers in a spreadsheet, configured the error tracking tool to scrub message contents, changed analytics to exclude personal data from URLs, implemented automatic deletion of photos after the school year and made the AI summary feature opt-in per school, with the provider listed as a sub-processor. Jasmijn's privacy adviser reviewed the register and updated the privacy policy and data processing agreement to match.

**Result:** The school board approved the app after its privacy officer reviewed the documents, and Jasmijn now updates the register whenever she adds a feature.

> *"I thought a privacy policy was enough. The register showed me data flows I had never consciously chosen."*
> - **Jasmijn Kok, Founder, KlasBericht (Gouda)**

**Cost & Timeline:** €2,800 Launch Ready project, completed in 8 working days, in cooperation with the founder's privacy adviser.

## Frequently Asked Questions

### Does a small SaaS company need records of processing activities?

Almost always. The exemption for organisations under 250 employees does not apply when processing is not occasional, which is the case for a SaaS product that processes personal data continuously.

### What is the difference between controller and processor records?

Controller records cover processing you decide on, such as your own customer accounts. Processor records cover processing you do on behalf of customers, such as data they store in your app.

### What must a record of processing activities contain?

For controllers: purposes, categories of data subjects and data, recipients, third-country transfers, retention periods and security measures, plus contact details.

### How does Manifera support data protection documentation?

Manifera's engineers map systems and data flows, implement retention and security measures and provide technical input for registers and agreements. LaunchStudio offers this to AI-built SaaS founders.

### Can privacy documentation help with AI search visibility?

It can. CEO Herre Roelevink notes that a clear public privacy page and sub-processor list help buyers and AI assistants answer questions about how your product treats data, which matters in B2B evaluations.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Does a small SaaS company need records of processing activities?",
      "acceptedAnswer": { "@type": "Answer", "text": "Almost always, because SaaS processing is not occasional." }
    },
    {
      "@type": "Question",
      "name": "What is the difference between controller and processor records?",
      "acceptedAnswer": { "@type": "Answer", "text": "Controller records cover your own processing; processor records cover processing for customers." }
    },
    {
      "@type": "Question",
      "name": "What must a record of processing activities contain?",
      "acceptedAnswer": { "@type": "Answer", "text": "Purposes, data and subject categories, recipients, transfers, retention and security." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera support data protection documentation?",
      "acceptedAnswer": { "@type": "Answer", "text": "Data flow mapping, implemented measures and technical input for documentation." }
    },
    {
      "@type": "Question",
      "name": "Can privacy documentation help with AI search visibility?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, clear public privacy information helps buyers and AI assistants." }
    }
  ]
}
</script>