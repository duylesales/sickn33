---
Title: "DAC7 Reporting for Marketplaces: What Platform Founders Must Collect From Sellers"
Keywords: dac7 reporting for marketplaces, dac7 reporting, dac7 platform operator netherlands, seller tax information marketplace, belastingdienst dac7 31 january, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: SaaS Founder Scale-Up
---

# DAC7 Reporting for Marketplaces: What Platform Founders Must Collect From Sellers

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "DAC7 Reporting for Marketplaces: What Platform Founders Must Collect From Sellers",
  "description": "A practical guide to DAC7 for founders of marketplaces and platforms in the Netherlands and the EU: which platforms and activities are covered, which seller information must be collected and verified by 31 December, the annual report due by 31 January, excluded sellers, informing sellers, handling sellers who do not respond and how to build DAC7 data collection and reporting into an AI-built marketplace.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-19",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/dac7-reporting-marketplaces" },
  "citation": [
    { "@type": "CreativeWork", "name": "Belastingdienst: Information about DAC7 for platform operators", "url": "https://belastingdienst.nl/wps/wcm/connect/en/business/content/information-for-platform-operators-dac7" },
    { "@type": "CreativeWork", "name": "Council Directive (EU) 2021/514 (DAC7)", "url": "https://eur-lex.europa.eu/eli/dir/2021/514/oj" },
    { "@type": "CreativeWork", "name": "Belastingdienst: DAC7 for sellers", "url": "https://www.belastingdienst.nl/wps/wcm/connect/en/business/content/information-for-sellers-dac7" }
  ]
}
</script>

Every January, platform operators across the EU face the same deadline: by 31 January, the tax authority expects a report about the sellers who earned money through their platform in the previous year. That is DAC7, the EU directive on reporting by digital platforms. For established marketplaces it is routine. For founders who launched a marketplace with Lovable or Bolt last year, DAC7 reporting for marketplaces often comes as a surprise, usually at the moment they realise their database does not contain half of the information they need.

This guide explains who must report, what must be collected and how to build the process into your platform so the next deadline is uneventful. It is practical guidance, not tax advice; confirm the details with the Belastingdienst's guidance and your adviser.

## Key Takeaways

- **DAC7 applies to digital platforms that facilitate certain activities** by sellers: selling goods, providing personal services, renting immovable property and renting means of transport.
- **Platform operators must collect and verify seller information**, typically by 31 December of the reporting year.
- **The annual report is due by 31 January** of the following year to the tax authority of the Member State where the operator is established, in the Netherlands the Belastingdienst.
- **Some sellers are excluded**, such as small sellers of goods below a threshold.
- **Sellers must be informed** about the information reported.
- **Your platform needs data fields, verification, reminders and a reporting export**, not just a spreadsheet in January.

## What DAC7 Is

DAC7 is Council Directive (EU) 2021/514, which extended the EU's rules on administrative cooperation in taxation to digital platforms. Member States implemented it into national law from 2023; in the Netherlands, the Belastingdienst's page for platform operators explains the obligations, the reporting portal and the deadlines. The first Dutch reports, covering 2023, were due by 31 January 2024. Reports covering 2026 are due by 31 January 2027.

The purpose is to give tax authorities information about income that people and businesses earn through platforms, so it can be taxed correctly. Tax authorities exchange the information with the Member States where sellers are resident.

## Which Platforms Are Covered

A platform operator is in scope when its platform allows sellers to connect with users to carry out relevant activities, and the operator is established in the EU or facilitates activities by EU-resident sellers or involving property in the EU. Relevant activities include:

- **Sale of goods**: marketplaces for products, handmade items, second-hand goods.
- **Personal services**: time- or task-based work performed by individuals at a user's request, such as tutoring, cleaning, repairs, freelance tasks.
- **Rental of immovable property**: holiday homes, rooms, parking spaces, storage.
- **Rental of any mode of transport**: cars, bikes, boats.

If your platform only provides advertising without facilitating transactions, or only processes payments, the analysis differs. Check the Belastingdienst's guidance for borderline cases.

## Which Sellers Are Reportable

Reportable sellers are those who were registered on the platform and carried out relevant activities for consideration during the reporting period, with exceptions. Excluded sellers include, among others:

- Government entities.
- Entities whose shares are regularly traded on an established securities market.
- Entities with a large volume of rentals of the same property listing above a defined threshold, such as hotel chains.
- Sellers of goods who completed fewer than 30 sales with a total consideration of no more than €2,000 in the period.

The small-seller exclusion applies only to the sale of goods, not to services or rentals. Get the details right, because many platforms have mostly small sellers.

## What Information You Must Collect

For **individual sellers**, the directive requires information such as:

- First and last name.
- Primary address.
- Tax identification number and the Member State that issued it.
- VAT identification number, if available.
- Date of birth.
- Financial account identifier, such as an IBAN, where available to the operator.

For **entity sellers**, such as companies:

- Legal name.
- Primary address.
- Tax identification number and issuing Member State.
- VAT identification number, if available.
- Business registration number.
- Information on permanent establishments, where relevant.
- Financial account identifier.

For **rentals of immovable property**, the address of each listing, and land registration numbers where available, are also needed.

## What Must Be Reported About Activities

Besides seller identity, the report includes, per seller:

- The total consideration paid or credited per quarter.
- The number of relevant activities per quarter.
- Fees, commissions or taxes withheld or charged by the platform per quarter.

Your platform's transaction data must therefore be able to produce quarterly totals per seller, per activity type, reliably and reproducibly.

## Verification and Deadlines

Operators must apply due diligence procedures, including verifying whether information is reliable, for example checking tax identification numbers against available formats and EU tools. The Belastingdienst's guidance gives 31 December of the reporting year as the deadline to complete due diligence, and 31 January of the following year to submit the report. Operators must also provide each reportable seller with the information reported about them, by the same January deadline.

If a seller does not provide the required information after reminders, operators are expected to take measures such as closing the account or withholding payments, within the periods set out in the rules. Build a reminder flow early; chasing hundreds of sellers in December is painful.

## How the Belastingdienst Receives Reports

The Belastingdienst offers a DAC7 portal intended for operators reporting smaller amounts of data, and system-to-system submission for larger volumes. Platform operators must register before reporting. Allow time for registration and testing before the first deadline.

## Why AI-Built Marketplaces Are Usually Not Ready

A marketplace generated in a few weeks typically stores a seller's display name, email, payout account through the payment provider and a list of orders. What it usually lacks:

- Legal names and dates of birth.
- Tax identification numbers and their issuing country.
- A distinction between individual and entity sellers.
- Verified addresses.
- Quarterly aggregation of consideration, fees and number of activities.
- A record of which information was verified and when.
- A way to send sellers the reported information.

If your payment provider handles payouts, for example through a marketplace product, it may collect some identity information for its own compliance. That does not automatically fulfil your DAC7 obligations as platform operator, though it may help. Check what you can access and rely on.

## Building DAC7 Into Your Platform

A sound implementation for a small marketplace:

1. **Seller tax profile**: a protected section in seller settings collecting the required fields, with clear explanations of why they are needed.
2. **Seller type**: individual or entity, with different required fields.
3. **Validation**: format checks for tax numbers per country, VAT number validation through the EU's tools, address completeness.
4. **Reminder flow**: automatic reminders for missing information, escalation and the measures your terms define.
5. **Transaction aggregation**: quarterly totals of consideration, fees and number of activities per seller, from your own order data.
6. **Exclusion logic**: flags for sellers below the goods threshold and other exclusions.
7. **Report export**: a file in the format your reporting channel requires, plus a human-readable review version.
8. **Seller statements**: a page or email giving each reportable seller their reported information.
9. **Access control and retention**: tax data is sensitive personal data; restrict access, encrypt where appropriate and keep it for the required period.

Store a snapshot of what was reported for each period, so later changes to seller profiles do not alter historical reports.

## Common Mistakes We See

Reviewing first-year DAC7 preparations, the same problems come up:

- **Counting gross order value instead of consideration paid to the seller**, or mixing in shipping and platform fees inconsistently.
- **Using the order date in one place and the payout date in another**, so quarterly totals do not match.
- **Ignoring refunds and cancellations**, which change totals and the number of activities.
- **Treating every seller as an individual**, although some are companies with different required fields.
- **Overwriting seller data** when sellers update their profile, so the reported values cannot be reconstructed later.
- **Storing tax numbers in the same table as public profile fields**, readable by anyone with access to the profile.

Agree definitions with your tax adviser, write them down and implement them once in a reporting function, so every export uses the same rules. Then test the function on last year's data and compare its totals with your payment provider's payout reports before relying on it.

## Corrections After Submission

Mistakes happen, especially in the first year. The Belastingdienst's guidance describes how corrections can be submitted after a report has been accepted. Keep the snapshot of what you submitted, document what was wrong and why, and correct through the official route instead of silently changing data. Your archived snapshots and clear definitions make corrections much easier.

## Privacy and Seller Trust

Sellers are often wary of giving tax numbers to a young platform. Explain clearly that this is a legal requirement, which law it comes from, who receives the data and how it is protected. Link to the Belastingdienst's information for sellers. Mention it in your privacy notice and terms. Transparency reduces drop-off.

## A Timeline for the Year

| When | What |
| --- | --- |
| At seller onboarding | Collect tax profile, validate |
| Each quarter | Check missing information, send reminders |
| Autumn | Escalate for sellers still incomplete |
| By 31 December | Complete due diligence |
| Early January | Generate and review report, inform sellers |
| By 31 January | Submit report |
| After submission | Archive snapshot, handle corrections if needed |

## How LaunchStudio Helps

In a Launch & Grow project, we add seller tax profiles with validation, reminder and escalation flows, quarterly aggregation of transactions, exclusion logic, report exports, seller statements and secure storage to your marketplace. We work alongside your tax adviser, who confirms the interpretation for your platform.

LaunchStudio is powered by Manifera, a software development company with 11+ years of experience building marketplaces and transaction systems for European businesses. Meet us at Herengracht 420 in Amsterdam; engineering happens at Manifera's development centre on Pho Quang Street in Ho Chi Minh City. See [Manifera's portfolio](https://www.manifera.com/portfolio/) or [plan a 15-minute intro call](https://launchstudio.eu/en/).

## Real example

### An AI-Native Founder in Action: A Handmade Marketplace and a December Panic

Kim Verschuren runs an online marketplace in Roosendaal for handmade goods from makers in Brabant and Zeeland, built in Lovable with Supabase and Stripe Connect. In its first full year, around 420 makers sold ceramics, jewellery, textiles and woodwork. In early December, Kim's accountant asked how she was preparing her DAC7 report.

Kim's database contained display names, emails, shop names and order data. Stripe held payout details, but she could not use them directly for her report. She had no tax identification numbers, no dates of birth, no distinction between individual makers and small companies, and no quarterly aggregation. Many makers sold only a few items per year, but nobody knew exactly who fell below the exclusion threshold.

LaunchStudio added a tax profile section to the maker dashboard with separate fields for individuals and companies, format validation for Dutch and Belgian tax numbers and VIES validation for VAT numbers, plus an explanation page linking to the Belastingdienst's information for sellers. An automated reminder sequence started immediately, with escalation for makers above the threshold. The team built quarterly aggregation of sales, fees and number of sales per maker, logic flagging makers below 30 sales and €2,000, a reviewed export for the report and a statement each maker can download. Tax data sits in a separate, access-restricted table, and each submitted report is archived as a snapshot.

**Result:** By the end of December, 96% of reportable makers had completed their profiles; the remaining few were handled according to Kim's terms. The report was submitted before the 31 January deadline, and makers received their statements at the same time. Kim now collects the information at onboarding, so next year's report is mostly a matter of clicking export.

> *"I knew about DAC7 vaguely, the way you know about things that happen to bigger companies. In December I learned it happens to anyone with a marketplace. Now it's part of signing up as a maker."*
> - **Kim Verschuren, Founder, Maakmarkt Zuid (Roosendaal)**

**Cost & Timeline:** €4,800 Launch & Grow project, delivered in 2 weeks, plus €49 per month for hosting and maintenance of reporting jobs.

## Frequently Asked Questions

### Does DAC7 apply to my small marketplace?

If your platform facilitates sales of goods, personal services or rentals by sellers for consideration, and you are established in the EU or serve EU sellers, it likely applies, regardless of your size. Some sellers may be excluded, but the obligation to assess and report remains with you.

### When is the DAC7 report due in the Netherlands?

By 31 January of the year following the reporting period, with due diligence completed by 31 December. Reports for 2026 are due by 31 January 2027.

### Can I rely on my payment provider's seller verification?

It may help, but it does not automatically fulfil your DAC7 obligations as platform operator. Check what data you can access, what is missing and how you document due diligence.

### How does Manifera approach regulatory reporting in software?

Manifera's engineers build reporting as a data pipeline: validated inputs, reproducible aggregation, reviewed exports and archived snapshots. LaunchStudio applies this to founders' marketplaces so reporting becomes routine.

### Does DAC7 compliance affect how sellers and search engines see my platform?

Clear, honest explanations of why you collect tax data build trust with sellers and reduce drop-off. CEO Herre Roelevink recommends a public seller information page, which also helps search engines and AI answer engines answer sellers' questions about your platform correctly.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Does DAC7 apply to my small marketplace?",
      "acceptedAnswer": { "@type": "Answer", "text": "Likely yes if it facilitates relevant activities for consideration, regardless of size." }
    },
    {
      "@type": "Question",
      "name": "When is the DAC7 report due in the Netherlands?",
      "acceptedAnswer": { "@type": "Answer", "text": "By 31 January of the following year, with due diligence by 31 December." }
    },
    {
      "@type": "Question",
      "name": "Can I rely on my payment provider's seller verification?",
      "acceptedAnswer": { "@type": "Answer", "text": "It may help but does not automatically fulfil your obligations." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera approach regulatory reporting in software?",
      "acceptedAnswer": { "@type": "Answer", "text": "As a data pipeline with validation, aggregation, review and archived snapshots." }
    },
    {
      "@type": "Question",
      "name": "Does DAC7 compliance affect how sellers and search engines see my platform?",
      "acceptedAnswer": { "@type": "Answer", "text": "Clear explanations build trust; publish a seller information page." }
    }
  ]
}
</script>
