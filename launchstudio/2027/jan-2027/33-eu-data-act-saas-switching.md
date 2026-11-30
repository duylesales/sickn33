---
Title: "EU Data Act for SaaS: Switching, Data Portability and What Your Contracts Must Allow"
Keywords: eu data act for saas, eu data act saas switching, data act switching charges 2027, saas data portability obligations, cloud switching data act article 29, LaunchStudio, Manifera
Buyer Stage: Awareness
Target Persona: SaaS Founder Scale-Up
---

# EU Data Act for SaaS: Switching, Data Portability and What Your Contracts Must Allow

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "EU Data Act for SaaS: Switching, Data Portability and What Your Contracts Must Allow",
  "description": "What the EU Data Act's switching rules mean for SaaS founders: when a SaaS counts as a data processing service, the customer's right to switch and export data, notice and transition periods, the end of switching charges from 12 January 2027, information duties, contract terms to review and the export features an AI-built SaaS needs to comply in practice.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-17",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/eu-data-act-saas-switching" },
  "citation": [
    { "@type": "CreativeWork", "name": "Regulation (EU) 2023/2854 (Data Act)", "url": "https://eur-lex.europa.eu/eli/reg/2023/2854/oj" },
    { "@type": "CreativeWork", "name": "European Commission: Data Act", "url": "https://digital-strategy.ec.europa.eu/en/policies/data-act" },
    { "@type": "CreativeWork", "name": "Bundesnetzagentur: Data Act glossary, switching charge", "url": "https://www.bundesnetzagentur.de/SharedDocs/A_Z_Glossar_DataAct_ENG/S/switching-charge.html" }
  ]
}
</script>

Most founders associate the EU Data Act with connected devices and large cloud providers. Its switching rules reach much further. If your product is offered as software over the internet to business customers in the EU, there is a good chance it counts as a data processing service under the Act. That gives your customers a legal right to leave, take their data with them and do so without paying you switching charges, which from 12 January 2027 are no longer allowed at all. The EU Data Act for SaaS is therefore not only a contract issue; it is a product requirement.

This article explains the main switching obligations in practical terms, what they mean for a small SaaS and which features and contract changes to plan. It is not legal advice; involve a lawyer for your specific contracts.

## Key Takeaways

- **The Data Act applies from 12 September 2025**, and its switching chapter covers cloud and edge services broadly, which typically includes SaaS.
- **Customers have a right to switch** to another provider or to on-premises infrastructure, with defined maximum notice and transition periods.
- **Switching charges**, including data egress charges, could only reflect direct costs during a transition period and are **prohibited from 12 January 2027**.
- **You must provide information** about switching procedures, exportable data and known restrictions.
- **Contracts must allow it**, and **your product must support it** with complete, usable exports.

## Does Your SaaS Fall Under the Switching Rules?

The Data Act, Regulation (EU) 2023/2854, defines data processing services broadly: digital services provided to a customer that enable on-demand administration and broad remote access to a scalable and elastic pool of shareable computing resources. In practice, the European Commission's guidance and legal commentary treat infrastructure, platform and software as a service as falling within this concept in most cases.

The switching chapter applies to providers offering such services to customers in the EU, regardless of where the provider is established. There are lighter regimes for certain cases, such as services that are mostly custom-built for a specific customer or provided as non-production test versions for a limited time. If you are unsure whether your product qualifies, assume it does and get advice.

## What Customers Are Entitled To

In simplified terms, the switching rules give customers:

- **The right to switch** to another provider, or to their own infrastructure, and to export their data and digital assets.
- **A maximum notice period** for starting the switching process, after which the provider must cooperate.
- **A transition period** for the actual switch, with a default maximum that can be extended only if technically unfeasible and properly explained.
- **Continued service** during the transition, so the customer's business is not interrupted.
- **Deletion** of their data after a successful switch, within a defined period, unless otherwise agreed or legally required.
- **Information** before the contract is signed about procedures, formats, restrictions and charges.

These rights cannot be contractually removed. Contract clauses that obstruct switching, for example by making export practically impossible, are a compliance risk.

## The End of Switching Charges

Article 29 of the Data Act phases out switching charges. During a transitional period that started in January 2024, providers could only charge reduced switching charges that did not exceed the costs directly linked to the switching process. As the German Federal Network Agency's Data Act glossary summarises, from 12 January 2027 no switching charges at all may be imposed.

Two practical consequences for SaaS founders:

- **Export fees disappear.** A "data export package" priced at a few hundred euros for leaving customers is no longer possible as a switching charge.
- **Early termination penalties are a separate matter.** Commentary on the Act notes that contractually agreed early termination fees, disclosed before signing, are not the same as switching charges. Discuss with your lawyer how your minimum terms and annual commitments interact with switching rights.

## Information Duties

Before a contract is concluded, providers must give customers clear information about:

- Available procedures for switching and porting data, including methods and formats.
- Restrictions and technical limitations known to the provider.
- Categories of data and digital assets that can be exported.
- Charges, where still allowed for non-switching services.
- Where to find an up-to-date register of data structures and formats, where applicable.

For a SaaS, the simplest way to meet this is a public page, linked from your terms, that explains how customers can export their data, in which formats and what is included.

## What "Exportable Data" Means for Your Product

The Act requires the export of data and digital assets that the customer brought in or generated through use of the service, with some exceptions for assets protected as the provider's intellectual property or trade secrets. For a typical B2B SaaS, that means at least:

- All records customers created: projects, tasks, documents, orders, contacts, inspections, whatever your product manages.
- Uploaded files.
- Configuration that represents the customer's own work, such as templates, custom fields and workflows.
- Relevant metadata, such as creation dates, authors and relationships between records.
- Audit logs where they form part of the customer's data.

Exports should be in a structured, commonly used, machine-readable format, such as CSV, JSON or a documented API, so another provider can use them. A PDF report of everything does not meet the spirit of portability.

## Why AI-Built SaaS Products Often Fall Short

AI-generated products often have export features designed for convenience, not completeness:

- A CSV export of the main list, but not of related records, comments or attachments.
- Exports limited to what fits in one browser download.
- No export of files stored in object storage.
- No documentation of the data structure.
- No API for bulk access.
- Exports available only to the person who created the records, not to the organisation's admin.

Under the switching rules, these gaps become legal questions when a customer wants to leave.

## Designing a Compliant Export

A practical design for a small SaaS:

1. **Organisation-level export** triggered by an admin, covering all data of the organisation.
2. **Background job** that generates the export server-side, streaming records, so size is not a problem.
3. **Structured formats**: one JSON or CSV file per entity, plus a manifest describing files and relationships.
4. **Files included** in an archive or provided through time-limited download links.
5. **Documentation** of fields and relationships, versioned with your schema.
6. **Secure delivery**: private storage, expiring links, logged access.
7. **Repeatable exports** during the transition period, so the customer can do a final export after their last day of use.
8. **Deletion workflow** after successful switching, with confirmation.

An API with documented endpoints is a valuable complement for larger customers who migrate with scripts.

## Contracts and Terms to Review

With your lawyer, check:

- **Notice and termination clauses**, so customers can start switching within the legal maximum.
- **Transition period support**: what you commit to during the switch.
- **Export formats and scope**, aligned with what your product actually provides.
- **Charges**: removing switching and egress charges from 12 January 2027.
- **Deletion after switching**.
- **Minimum terms and early termination fees**, and how they are disclosed.

Many small SaaS companies use template terms copied from US products that do not reflect these rules. Updating them is a modest legal task with a real effect on enterprise sales, because procurement teams increasingly check for Data Act compliance.

## Your Own Suppliers: The Other Side of Switching

The Data Act also works in your favour. Your SaaS runs on hosting, database, storage and other data processing services from your own suppliers. The same switching rights protect you when you want to move, for example from one cloud database to another, or from a builder's hosting to your own infrastructure. Review your own vendors' export options and terms as part of the same exercise. Knowing that you can move your platform without exit fees is part of a credible answer when customers ask about continuity.

## GDPR and the Data Act Together

Exports during switching usually contain personal data: names of your customers' employees, their clients and contacts. GDPR continues to apply. Make sure exports are delivered only to authorised admins of the customer organisation, through secure channels, and that you record when and to whom data was exported. After switching, deletion must cover backups according to your documented retention practices. Your data processing agreement with customers should describe how exports and deletion work, and the two documents, terms and data processing agreement, should tell the same story.

## Testing an Exit Before a Customer Asks

The best way to know whether your export is complete is to test it. Take a realistic test organisation, run a full export and try to rebuild its key views from the export alone: can you see every vehicle, project or order with its history, files and custom fields? Gaps you find in this exercise are exactly the gaps a leaving customer, or a procurement reviewer, would find.

## The Commercial Upside

Switching rights sound like bad news for a SaaS business. In practice, they can be a sales argument. Buyers, especially public bodies and larger companies, worry about lock-in. A product that offers complete exports, documented formats and no exit fees reduces that worry and shortens procurement. Several founders we work with now mention their export capabilities on their pricing and security pages.

## A Short Implementation Plan

| Step | Owner | Typical effort |
| --- | --- | --- |
| Confirm whether switching rules apply | Founder with lawyer | Short legal review |
| Inventory all customer data and files | Engineering | 1 to 2 days |
| Build organisation-level structured export | Engineering | Several days, depending on data model |
| Document data structures | Engineering | 1 day |
| Publish a data export and switching page | Founder | Half a day |
| Update terms, remove switching charges | Lawyer | Depends on contracts |
| Define deletion workflow after switching | Engineering and founder | 1 day |

## How LaunchStudio Helps

In a Launch & Grow project, we inventory your data model, build complete, organisation-level exports with files and documentation, add secure delivery and deletion workflows and help you write the public page describing switching and export procedures for your lawyer to align with your terms. We keep your interface intact and add an admin export screen.

LaunchStudio is powered by Manifera, a software development company with 11+ years of experience building data-heavy applications for European organisations, including public-sector-adjacent clients. Meet the team at Herengracht 420 in Amsterdam; engineering happens at Manifera's development centre on Pho Quang Street in Ho Chi Minh City. Explore Manifera's [custom software development](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call](https://launchstudio.eu/en/).

## Real example

### An AI-Native Founder in Action: A Municipal Tender That Asked About Exit

Hendrik Lubbers built a fleet-maintenance SaaS for municipalities and regional public works departments in Drenthe with Cursor on Next.js and Supabase. Municipalities track vehicles, maintenance schedules, inspection reports and costs. When a group of municipalities issued a tender, the requirements included a detailed section on data portability and switching, referencing the Data Act, and asked whether any costs applied when leaving.

Hendrik's terms included a "data export service" at a fixed fee, and the product offered only a CSV export of the vehicle list. Maintenance histories, inspection photos, cost records and custom checklists could not be exported in any structured way.

LaunchStudio inventoried the data model and built an organisation-level export: a background job producing a ZIP archive with JSON and CSV files per entity, a manifest describing relationships, all inspection photos and a versioned data dictionary. Admins can trigger exports at any time, and repeated exports are possible during a transition period. Files are delivered through expiring links from private storage, and every export is logged. A deletion workflow confirms removal after a customer leaves. Hendrik's lawyer updated the terms, removing the export fee and describing switching procedures, notice and transition periods, and a public page now explains the export in plain language.

**Result:** Hendrik's tender response scored full marks on the portability section, and he won the contract for four municipalities. The procurement officer noted that the export documentation was clearer than that of several larger competitors.

> *"I saw the export fee as a small revenue line. For municipalities, it was a warning sign. Now our exit story is one of the reasons they choose us."*
> - **Hendrik Lubbers, Founder, Wagenparkbeheer Online (Assen)**

**Cost & Timeline:** €4,400 Launch & Grow project, delivered in 2 weeks, plus €49 per month for hosting and maintenance of the export jobs.

## Frequently Asked Questions

### Does the Data Act apply to small SaaS companies?

The switching rules apply to providers of data processing services offered in the EU, and SaaS typically falls within that concept. There are lighter regimes for specific cases, such as custom-built services. Check your situation with a lawyer rather than assuming size exempts you.

### Can I still charge customers for exporting their data?

Switching charges, including data egress charges linked to switching, are prohibited from 12 January 2027. Before that date, only reduced charges reflecting direct costs were allowed. Contractual early termination fees are a separate question to discuss with your lawyer.

### What export format is good enough?

A structured, commonly used, machine-readable format that another provider can use, such as CSV or JSON with documentation, plus files. A PDF summary does not meet the purpose of portability.

### How does Manifera help clients with data portability?

Manifera's engineers design data models and exports with portability in mind, documenting structures and building bulk exports and APIs. LaunchStudio applies the same approach to founders' SaaS products.

### Does a clear switching and export page help with search and AI-assisted procurement?

Yes. Buyers search for "data export" and "no lock-in" information, and procurement teams increasingly use AI tools to compare vendors. CEO Herre Roelevink recommends a public, crawlable page describing exports and switching, so search engines and AI answer engines can cite it accurately.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Does the Data Act apply to small SaaS companies?",
      "acceptedAnswer": { "@type": "Answer", "text": "Switching rules typically cover SaaS; check exemptions such as custom-built services with a lawyer." }
    },
    {
      "@type": "Question",
      "name": "Can I still charge customers for exporting their data?",
      "acceptedAnswer": { "@type": "Answer", "text": "Switching charges are prohibited from 12 January 2027." }
    },
    {
      "@type": "Question",
      "name": "What export format is good enough?",
      "acceptedAnswer": { "@type": "Answer", "text": "A structured, machine-readable, documented format plus files." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera help clients with data portability?",
      "acceptedAnswer": { "@type": "Answer", "text": "By designing documented data models, bulk exports and APIs." }
    },
    {
      "@type": "Question",
      "name": "Does a clear switching and export page help with search and AI-assisted procurement?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes; a crawlable export page helps buyers and AI tools cite you accurately." }
    }
  ]
}
</script>
