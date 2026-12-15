---
Title: "Sub-Processor List for SaaS: What B2B Customers Expect and How to Build Yours"
Keywords: sub-processor list for saas, gdpr sub-processors, article 28 gdpr processor, data processing agreement saas, subprocessor notification, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: AI-Native Founder (Non-Technical)
---

# Sub-Processor List for SaaS: What B2B Customers Expect and How to Build Yours

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Sub-Processor List for SaaS: What B2B Customers Expect and How to Build Yours",
  "description": "A practical guide to the sub-processor list for SaaS founders building with Lovable, Bolt, v0 or Cursor: why GDPR Article 28 makes it necessary, how to find every sub-processor in an AI-built stack, what to publish, international transfers, notifying customers of changes and keeping the list accurate.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-03-20",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/sub-processor-list-saas" },
  "citation": [
    { "@type": "CreativeWork", "name": "GDPR Article 28: Processor", "url": "https://gdpr-info.eu/art-28-gdpr/" },
    { "@type": "CreativeWork", "name": "EDPB Guidelines 07/2020 on the concepts of controller and processor in the GDPR", "url": "https://www.edpb.europa.eu/documents/guideline/guidelines-072020-on-the-concepts-of-controller-and-processor-in-the-gdpr_en" },
    { "@type": "CreativeWork", "name": "European Commission: Standard Contractual Clauses", "url": "https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/standard-contractual-clauses-scc_en" },
    { "@type": "CreativeWork", "name": "EU-U.S. Data Privacy Framework", "url": "https://www.dataprivacyframework.gov/" },
    { "@type": "CreativeWork", "name": "Supabase Subprocessor List", "url": "https://supabase.com/legal/customer-resources/subprocessor-list" }
  ]
}
</script>

A sub-processor list for SaaS is one of the first documents a serious B2B customer asks for. Their procurement or privacy team wants to know which companies, apart from you, will handle their personal data: your hosting provider, your database, your email service, your AI provider, your analytics and support tools. If you built your product with Lovable, Bolt, v0 or Cursor, the honest answer may be "I am not sure", because the AI tool wired in services along the way. That uncertainty can stall a deal, and it also means you may not be meeting your obligations under GDPR.

This guide explains why sub-processor lists exist, how to find every sub-processor in an AI-built stack, what to publish and how to keep the list current.

## Key Takeaways

- **When you process customer data on their behalf, you are a processor**, and the companies you use are your sub-processors.
- **GDPR Article 28 requires the customer's authorisation** before you engage sub-processors, usually given as general authorisation with notice of changes.
- **Publish a list** with each sub-processor's name, purpose, data involved and location.
- **AI-built stacks often contain hidden sub-processors**, such as AI APIs, analytics, error tracking and email services.
- **International transfers need a legal mechanism**, such as Standard Contractual Clauses or the EU-U.S. Data Privacy Framework.
- **Notify customers before changes** and give them the chance to object.

## Why Sub-Processor Lists Exist

Under GDPR, the company that decides why and how personal data is processed is the controller. A company that processes data on the controller's behalf is a processor. When your B2B customer uploads their clients' or employees' data into your SaaS, they are usually the controller and you are their processor. The European Data Protection Board's guidelines on controllers and processors explain these roles and how to determine them.

GDPR Article 28 sets the rules for processors. Two parts matter most here:

- A processor must not engage another processor without prior specific or general written authorisation of the controller.
- With general authorisation, the processor must inform the controller of intended changes concerning the addition or replacement of other processors, giving the controller the opportunity to object.

Article 28 also requires that the same data protection obligations you agreed with your customer are imposed on your sub-processors by contract. In practice, this is implemented through your data processing agreement (DPA) with customers, which grants general authorisation and refers to a published sub-processor list, and the DPAs you sign with each of your providers.

## What a Sub-Processor List Contains

A useful list answers the questions a customer's privacy team will ask:

| Column | Example | Why it matters |
| --- | --- | --- |
| Name and legal entity | Supabase Inc. | Identifies who is responsible |
| Purpose | Database, authentication, file storage | Shows why they need the data |
| Data categories | Account data, customer content | Shows what they can access |
| Processing location | EU region (Frankfurt), with support access from other locations | Indicates whether transfers occur |
| Transfer mechanism | Standard Contractual Clauses | Shows how transfers are lawful |
| Link to their privacy or DPA terms | Provider's legal page | Allows verification |

Many SaaS companies publish the list on a web page linked from their DPA, privacy policy or trust page. Large providers do the same; Supabase, for example, publishes its own subprocessor list and lets you subscribe to email notifications when it changes.

## Finding Every Sub-Processor in an AI-Built Stack

This is where AI-built apps often have gaps. Sub-processors are any third parties that process your customers' personal data as part of your service. Go through these categories:

- **Hosting and infrastructure**: Vercel, Netlify, Cloudflare, Lovable's hosting, AWS or other cloud providers.
- **Database and backend**: Supabase, Firebase, Neon and similar services, including file storage.
- **Email**: transactional email providers such as Resend, Postmark or SendGrid, and the SMTP service behind authentication emails.
- **AI providers**: OpenAI, Anthropic, Google, Mistral or others, if customer data is sent in prompts, embeddings or files.
- **Error tracking and logging**: Sentry, Logtail and similar tools, which often capture user IDs, emails and request data.
- **Analytics and session replay**: PostHog, Mixpanel, Hotjar and similar tools, when they process data about your customers' users.
- **Support and communication**: Intercom, Crisp, Zendesk, when customers' users contact you through them.
- **Payments**: Stripe or Mollie, though payment providers often act as independent controllers for parts of their processing; check their terms.
- **Automation tools**: Make, Zapier or n8n cloud, if workflows move customer data.

A practical method is to combine three sources: your package.json and environment variables, the network requests your app makes in the browser and your company's monthly invoices. Every service you pay for or call is a candidate.

Remember that not every provider is a sub-processor for your customers' data. A tool used only for your own marketing website, or your internal accounting, processes your data, not your customers'. Keep those separate.

## International Transfers

If any sub-processor stores or accesses data outside the European Economic Area, GDPR requires a valid transfer mechanism. The two most common are:

- **Standard Contractual Clauses (SCCs)**, model clauses adopted by the European Commission, usually included in providers' DPAs.
- **The EU-U.S. Data Privacy Framework**, for US companies that have certified under it, which you can check on the framework's official website.

Choosing EU regions where providers offer them, such as Supabase projects in Frankfurt or AI providers' European data residency options, reduces transfers but does not always eliminate them, because support access, backups or sub-sub-processors may be elsewhere. Read each provider's DPA and list the actual situation rather than assuming "EU hosted" covers everything.

## Notifying Customers of Changes

Your DPA should state how you will notify customers before adding or replacing a sub-processor and how long they have to object. Common practice includes:

- A notice period, often around 30 days, stated in the DPA.
- A subscription option for update notifications, by email or RSS.
- A changelog on the sub-processor page showing what changed and when.
- A defined objection process, such as discussing alternatives or allowing the customer to terminate the affected service.

For a startup, the key is consistency. If your DPA promises 30 days' notice, you cannot switch email providers overnight without telling anyone. Build sub-processor review into your process for adopting new tools.

## Keeping the List Accurate

Sub-processor lists go stale quickly in fast-moving products, especially when AI tools add integrations on request. Habits that help:

- **Add a checklist item to every feature** that introduces a new external service: is it a sub-processor, is there a DPA, does the list need updating?
- **Review the list quarterly** against invoices and environment variables.
- **Name an owner**, even in a two-person company.
- **Store signed DPAs** with providers in one place, with their dates.
- **Keep your records of processing** consistent with the list.

## Answering Customer Questionnaires Faster

Once your list is accurate, many security and privacy questionnaire questions become easy: where is data stored, who has access, which AI services see customer data, how are transfers handled. Keeping a short internal document with standard answers, linked to the published list, saves hours per enterprise deal and reduces the risk of inconsistent answers.

## AI Providers Deserve Extra Attention

Customers increasingly ask specifically about AI. For each AI provider on your list, be ready to explain:

- Which features send customer data to the provider, and what data exactly.
- Whether the provider uses API data for training. Many providers state that API data is not used for training by default, but confirm this in their current terms and settings.
- How long the provider retains inputs and outputs, and whether zero or reduced retention is available.
- Which region processes the data, and whether European data residency is available for your account.
- Whether customers can switch AI features off for their organisation.

OpenAI, for example, publishes a data processing addendum that sets out its terms as a processor for API customers. Link to such documents from your list, so customers can verify the details themselves.

Being transparent about AI often turns a potential deal blocker into a trust signal. Customers are less worried about AI itself than about not knowing where their data goes.

## A Simple Template to Start With

If you have no list yet, start with a short table on a page such as `/legal/subprocessors`, containing for each provider: name, purpose, data categories, location and transfer mechanism. Add a line stating when the list was last updated and how customers can subscribe to changes, plus a link to your DPA. Ten accurate rows are far more valuable than a long list copied from another company's website.

## When Your Providers Change Their Own Sub-Processors

Your sub-processors have sub-processors too. Supabase, Vercel, OpenAI and similar providers rely on cloud infrastructure, support tools and other services, and they update their own lists from time to time. Under Article 28, the obligations flow down the chain, so changes several levels away can still matter to a careful customer.

You do not need to republish every provider's full list, but you should:

- Subscribe to change notifications where providers offer them, as Supabase does for its subprocessor list.
- Review notifications for changes that affect your customers, such as a new processing location outside the EEA.
- Link to each provider's own list from yours, so customers can see the full chain.
- Update your documentation if a provider change alters where your customers' data is processed.

## Presenting the List on Your Website

Make the list easy to find and easy to read. A dedicated page linked from your footer, privacy policy and DPA works well. Keep it in plain language, with a short introduction explaining what a sub-processor is, the table itself, the date of the last update and a simple way to subscribe to changes. Avoid PDFs that are hard to keep current. A clean, dated web page signals that you take data protection seriously, which is exactly the impression a privacy officer is looking for.

## Common Mistakes With a Sub-Processor List for SaaS

- Publishing a list copied from a template that does not match your actual stack.
- Forgetting AI providers, error tracking or session replay tools.
- Listing "EU hosting" without checking support access and backups.
- Changing providers without the notice your DPA promises.
- Mixing tools used for your own business with tools that process customer data.
- Having no signed DPA with providers that are on the list.

## How LaunchStudio Helps

LaunchStudio maps every external service in your AI-built app, identifies which ones process customer data, checks regions and transfer mechanisms, helps you assemble the sub-processor list and the technical facts for your DPA, removes unnecessary data flows, such as personal data sent to error tracking, and sets up a simple review process. Legal wording should be checked by your lawyer; we make sure the technical reality behind it is correct.

LaunchStudio is powered by Manifera, a software development company trusted by Vodafone, TNO and CFLW to handle production systems and sensitive data. Manifera's office on Tras Street in Singapore and its development teams in Ho Chi Minh City work alongside its Amsterdam base. Learn more about [Manifera's custom software development](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call with LaunchStudio](https://launchstudio.eu/en/).

## Example Scenario

### An AI-Native Founder in Action: A Procurement Questionnaire That Stalled a Deal

*Illustrative scenario: a composite of issues LaunchStudio commonly finds in projects like this, not a specific client.*

A founder in Enschede sells an HR onboarding tool built with Lovable and Supabase. A mid-sized manufacturing company wants to sign, but its privacy officer sends a questionnaire asking for the sub-processor list and the locations of all data processing. The founder lists Supabase and Stripe and believes everything is hosted in the EU.

The technical review finds more: an OpenAI integration that sends employee documents for summarisation, Sentry capturing full request bodies including names and email addresses, a session replay tool recording the onboarding forms, Resend for emails and Vercel for hosting. The Supabase project is in a US region, created by default when the prototype was started.

The team migrates the database to an EU region, masks personal data in Sentry, disables session replay on form pages, configures OpenAI usage with documented retention settings, compiles a sub-processor list with locations and transfer mechanisms, collects signed DPAs and adds a changelog page with email notifications. The founder's lawyer updates the customer DPA to reference the list.

**Result:** the questionnaire is answered accurately, the deal proceeds and future customers receive the same documentation within a day.

**Cost & Timeline:** within the Launch & Grow range (from €2,500 to €7,500, fixed price, plus €49 per month for ongoing support), typically two to four weeks.

## Frequently Asked Questions

### (Scenario: a first enterprise customer) What is a sub-processor list?

It lists the third parties that process your customers' personal data on your behalf, with their purpose, data categories, location and transfer mechanism. Customers use it to verify GDPR compliance.

### (Scenario: signing a DPA) Is a sub-processor list required by GDPR?

Article 28 requires controller authorisation before engaging sub-processors and notice of changes under general authorisation. A published list is the standard way to meet this.

### (Scenario: using OpenAI in a SaaS) Are AI providers sub-processors?

Usually yes, if customer personal data is sent to them in prompts, files or embeddings. List them with location, retention and transfer details.

### (Scenario: needing a trustworthy partner) How does Manifera handle data protection in client projects?

Manifera's engineers map data flows, minimise personal data sent to third parties and configure services in appropriate regions. LaunchStudio applies this to AI-built SaaS apps.

### (Scenario: switching email providers) Do I need to tell customers before changing a sub-processor?

Under general authorisation, yes. Inform customers of intended changes and give them the opportunity to object, following the notice period in your DPA.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is a sub-processor list?",
      "acceptedAnswer": { "@type": "Answer", "text": "A list of third parties processing customer personal data, with purpose, data, location and transfer mechanism." }
    },
    {
      "@type": "Question",
      "name": "Is a sub-processor list required by GDPR?",
      "acceptedAnswer": { "@type": "Answer", "text": "Article 28 requires authorisation and notice of changes; a published list is the standard approach." }
    },
    {
      "@type": "Question",
      "name": "Are AI providers sub-processors?",
      "acceptedAnswer": { "@type": "Answer", "text": "Usually yes, when customer personal data is sent to them." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera handle data protection in client projects?",
      "acceptedAnswer": { "@type": "Answer", "text": "By mapping data flows, minimising third-party data and choosing appropriate regions." }
    },
    {
      "@type": "Question",
      "name": "Do I need to tell customers before changing a sub-processor?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes under general authorisation, with the chance to object." }
    }
  ]
}
</script>
