---
title: "Privacy-Friendly Product Analytics: Measuring Usage Under GDPR Without Losing Insight"
keywords: "privacy friendly analytics, gdpr compliant product analytics, cookieless analytics, self-hosted analytics eu, product analytics without tracking"
buyer_stage: "Consideration"
target_persona: "Product Manager / Data Protection Officer"
---

# Privacy-Friendly Product Analytics: Measuring Usage Under GDPR Without Losing Insight

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Privacy-Friendly Product Analytics: Measuring Usage Under GDPR Without Losing Insight",
  "description": "A guide to product analytics that respects privacy under the GDPR and ePrivacy rules: what product teams need to measure, legal basics around consent and cookies, privacy-friendly tool options such as Matomo, Plausible, Umami and self-hosted PostHog, server-side and first-party event collection, designing an event taxonomy, data minimisation, pseudonymisation and aggregation, consent management, retention, data location, analysis without individual tracking, governance, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-13",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/privacy-friendly-product-analytics"},
  "about": [{"@type": "Thing", "name": "Product analytics"}, {"@type": "Legislation", "name": "General Data Protection Regulation"}],
  "citation": [
    {"@type": "CreativeWork", "name": "GDPR Article 5", "url": "https://gdpr-info.eu/art-5-gdpr/"},
    {"@type": "CreativeWork", "name": "GDPR Article 6: Lawfulness of processing", "url": "https://gdpr-info.eu/art-6-gdpr/"},
    {"@type": "CreativeWork", "name": "EDPB Guidelines 05/2020 on consent", "url": "https://www.edpb.europa.eu/our-work-tools/our-documents/guidelines/guidelines-052020-consent-under-regulation-2016679_en"},
    {"@type": "CreativeWork", "name": "Autoriteit Persoonsgegevens: Cookies", "url": "https://www.autoriteitpersoonsgegevens.nl/themas/internet-slimme-apparaten/cookies"},
    {"@type": "CreativeWork", "name": "Matomo", "url": "https://matomo.org/"},
    {"@type": "CreativeWork", "name": "Plausible Analytics", "url": "https://plausible.io/"},
    {"@type": "CreativeWork", "name": "Umami documentation", "url": "https://umami.is/docs"},
    {"@type": "CreativeWork", "name": "PostHog documentation", "url": "https://posthog.com/docs"},
    {"@type": "CreativeWork", "name": "Google Tag Platform: Consent mode", "url": "https://developers.google.com/tag-platform/security/guides/consent"}
  ]
}
</script>

The product team wants to know which features customers use, where they get stuck in onboarding and whether last month's redesign helped. The data protection officer wants to know what is being collected, where it goes and on what legal basis. Too often, these questions are answered in the wrong order: a tracking script is added to the application, a cookie banner appears, half of the users decline, the remaining data is skewed and nobody can say exactly what the script sends to which third party.

Product analytics and privacy are not opposites. Most product questions can be answered with far less personal data than typical tracking setups collect. By choosing the right tools, collecting events deliberately, minimising and aggregating data and keeping it under your own control, product teams can learn what they need while respecting users and the GDPR. This guide explains how to design privacy-friendly product analytics for web and mobile applications.

## Key Takeaways

- **Start from product questions**, not from a tool, and collect only the events needed to answer them.
- **Understand the legal basics**: storing or reading information on a device generally requires consent unless an exemption applies, and processing personal data needs a legal basis under the GDPR.
- **Prefer privacy-friendly tools** and first-party or self-hosted setups that keep data under your control.
- **Design an event taxonomy** with clear names, properties and owners.
- **Minimise, pseudonymise and aggregate**, and set short retention periods for raw events.
- **Govern analytics** with documentation, access control and periodic review.

## What Product Teams Actually Need

| Question | Data needed | Personal data required? |
| --- | --- | --- |
| How many people use feature X? | Count of feature usage events | Often no; aggregated counts suffice |
| Where do users drop off in onboarding? | Funnel steps per session or account | Pseudonymous identifiers per journey |
| Did the redesign improve conversion? | Conversion rates before and after, or per variant | Aggregated or pseudonymous |
| Which customers are at risk of churning? | Usage per account over time | Account-level data, usually in B2B context |
| Which pages are slow or broken? | Performance and error events | Rarely |
| Where does traffic come from? | Referrers, campaigns | Aggregated |

Many questions need counts and trends, not individual histories. Being explicit about this is the first step to collecting less.

## Legal Basics

This is not legal advice, but product and engineering teams should understand the main rules.

**Device access and cookies.** EU ePrivacy rules, implemented in national law such as the Dutch Telecommunications Act, generally require consent before storing or reading information on a user's device, with exemptions for what is strictly necessary for the service. Dutch rules also contain an exemption for analytics cookies with little or no impact on privacy, under conditions explained by the Autoriteit Persoonsgegevens on its cookies page, such as limiting data collection and sharing. The exact conditions matter, so check the current guidance.

**Processing personal data.** Under the GDPR, personal data includes identifiers such as IP addresses, device identifiers and user IDs. Processing needs a legal basis under Article 6, such as consent or legitimate interest, and must respect the principles in Article 5, including purpose limitation, data minimisation and storage limitation.

**Consent quality.** Where consent is required, it must be freely given, specific, informed and unambiguous, as explained in the EDPB guidelines on consent. Pre-ticked boxes and making refusal harder than acceptance do not meet this standard.

**International transfers.** Sending analytics data to providers outside the EU raises transfer questions, which is one reason many organisations prefer EU-hosted or self-hosted tools.

## Privacy-Friendly Tool Options

| Tool | Model | Characteristics |
| --- | --- | --- |
| Matomo | Self-hosted or cloud | Full-featured web analytics, options for cookieless tracking and IP anonymisation |
| Plausible | Cloud (EU) or self-hosted | Lightweight, cookieless, aggregated web analytics |
| Umami | Self-hosted or cloud | Simple, open source, cookieless web analytics |
| PostHog | Cloud (including EU region) or self-hosted | Product analytics with events, funnels, feature flags and session replay, configurable for privacy |
| In-house pipeline | Own infrastructure | Events to your own warehouse, full control, more engineering effort |

Simple, aggregated web analytics suit marketing sites and high-level product metrics. Product analytics tools with funnels and retention analysis suit applications, but should be configured carefully: disable features you do not need, such as session recording of input fields, and mask sensitive data. If you use Google tools, consent mode, documented on the Google Tag Platform, adjusts tag behaviour according to consent status; this helps implement consent choices but does not by itself make processing compliant.

## First-Party and Server-Side Collection

Instead of loading third-party scripts that send data directly to vendors, many teams collect events first-party:

- **Client events are sent to your own domain**, then forwarded to the analytics backend after filtering.
- **Server-side events** are emitted by your backend for actions such as subscription started or report exported, which are more reliable than client events and need no browser storage.
- **A collection layer** removes or truncates IP addresses, strips sensitive properties and enforces the event schema before data reaches any tool.

First-party collection improves data quality and control, but it does not remove legal obligations. If you still read or store identifiers on the device, consent rules still apply.

## Designing an Event Taxonomy

An event taxonomy is the contract between product, engineering and analytics. Good practice:

- **Consistent naming**, for example object and action: report_exported, invite_sent, plan_upgraded.
- **Defined properties** per event, with types and allowed values, such as report_type or plan_name.
- **No personal data in properties**, especially not names, email addresses or free text.
- **An owner and purpose** documented for each event.
- **A tracking plan** in a shared document or schema registry, reviewed before new events are added.
- **Versioning** when event meaning changes.

Fewer, well-defined events beat hundreds of auto-captured clicks that nobody understands.

## Minimisation, Pseudonymisation and Aggregation

Techniques that reduce privacy impact while preserving insight:

- **Avoid persistent identifiers** where counts suffice, using cookieless approaches that estimate unique visitors per day without tracking across days.
- **Pseudonymise user identifiers**, for example with keyed hashes, so analysts never see real user IDs; remember that pseudonymised data remains personal data.
- **Truncate IP addresses** and derive coarse location, such as country, before storage, then discard the full address.
- **Aggregate early**: store daily counts per feature and keep raw events only for a short period.
- **Use account-level analytics in B2B** where questions are about organisations rather than individuals.
- **Exclude sensitive areas** of the application, such as health or financial details, from tracking entirely.

## Consent Management

Where consent is required, implement it properly:

- **Block non-essential tracking** until consent is given, including third-party scripts loaded by tag managers.
- **Offer equal choices** to accept or refuse, with no dark patterns.
- **Store consent records** and allow users to change their choice at any time.
- **Respect choices across platforms**: web and mobile apps both need consent handling where device storage is used.
- **Design analytics to work without consent** for the essential, exempt or aggregated part, so that refusals do not leave you blind.

## Retention and Data Location

Set retention periods for raw events, for example a limited number of months, and keep longer-term aggregated metrics. Configure the same in your analytics tools, many of which keep data indefinitely by default. Choose EU hosting or self-hosting where possible, document data flows and sign data processing agreements with providers. Include analytics in your records of processing and, where risk is high, in a data protection impact assessment.

## Analysis Without Individual Tracking

Many common analyses work on aggregated or pseudonymous data:

- **Feature adoption**: share of active accounts using a feature per week.
- **Funnels**: completion rates between onboarding steps within a session.
- **Experiments**: conversion per variant, with assignment handled by feature flags.
- **Retention**: cohorts of accounts by sign-up month and their activity in later months.
- **Qualitative research**: interviews and usability tests, which often explain why numbers move.

Combine quantitative analytics with qualitative research rather than trying to infer everything from detailed tracking.

## Governance

Analytics needs ongoing ownership:

- **A tracking plan owner**, usually in product or data, who approves new events.
- **Privacy review** for new events and tools, involving the data protection officer.
- **Access control**: analysts access dashboards and pseudonymous data; few people access raw events.
- **Periodic clean-up** of unused events, dashboards and integrations.
- **Transparency**: a clear privacy notice explaining what is measured and why.

## A Worked Example: A SaaS Product Rebuilds Its Analytics

A B2B SaaS company used a third-party analytics script that captured every click, recorded sessions and sent data to a provider outside the EU, behind a cookie banner that most users declined. With the data protection officer, the product team lists the questions they actually need answered: feature adoption per account, onboarding completion, experiment results and performance problems. They define a tracking plan of a few dozen server-side and client events without personal data in properties. Events are collected through a first-party endpoint that truncates IP addresses and pseudonymises user IDs, then sent to a self-hosted product analytics instance in an EU data centre. Raw events are kept for a limited period, while weekly aggregates per account are stored longer. The marketing site moves to cookieless, aggregated web analytics. Data coverage improves because essential server-side events no longer depend on banner choices, the cookie banner becomes simpler and the data protection officer can document every data flow.

## Session Replay and Heatmaps

Session replay tools record what users see and do, so teams can watch sessions like videos. They can be valuable for finding usability problems, but they carry the highest privacy risk in the analytics toolbox. Replays can capture names, addresses, financial information and messages typed into forms, and they often reveal far more than any single question requires.

If you use session replay, apply strict safeguards: mask all text input fields by default and unmask only specific, harmless elements; exclude sensitive pages such as account settings, payment and health information completely; record only a sample of sessions rather than all of them; keep recordings for a short period; restrict access to a small group; and obtain consent where required. Often, targeted usability testing with a handful of participants gives better insight at lower risk. Heatmaps that show aggregated click positions on a page are less intrusive, provided they do not store individual sessions.

## Mobile App Analytics

Mobile apps bring their own considerations. Analytics SDKs embedded in apps may collect device identifiers, advertising identifiers and location data by default, and some SDKs share data with their vendors for other purposes. Review each SDK's data collection, disable advertising identifiers and location unless needed, and route events through the same first-party collection layer as the web application where possible. App store privacy declarations require you to describe the data your app collects, which is another reason to know exactly what your SDKs do. Device storage in apps is subject to the same consent rules as cookies on the web, so consent screens and preferences must work in the app too.

## Error and Performance Monitoring

Error tracking and performance monitoring are often overlooked in privacy reviews, yet they can capture large amounts of personal data: request bodies, URLs with identifiers, user names in stack traces and screenshots. Configure these tools to scrub sensitive fields before sending, avoid capturing request bodies by default, replace user identifiers with pseudonymous ones and set short retention periods. Because monitoring is needed to keep a service secure and working, it can often rely on legitimate interest, but the principles of minimisation and storage limitation still apply.

## Experimentation with Privacy in Mind

A/B tests and feature experiments require assigning users or accounts to variants and measuring outcomes. Assignment can be handled server-side by a feature flag system using pseudonymous identifiers, without third-party scripts. Analyse results with aggregated metrics per variant. Avoid experiments that manipulate users in ways they would not expect, and document experiments that affect pricing or important decisions. Clear rules for when experiments end and data is deleted keep experimentation data from accumulating indefinitely.

## Handling Data Subject Requests

If analytics data is personal data, data subject rights apply: access, erasure and objection. Plan for them by keeping identifiers consistent enough to find a person's events when needed, for example through the pseudonymous key, while restricting who can perform the lookup. Make sure deletion propagates to analytics tools and warehouses, not only to the main application database. Aggregated data that no longer relates to individuals does not need to be changed.

## B2B Customers and Contracts

In business software, analytics touches your customers' data as well as your own. Enterprise customers increasingly ask in security questionnaires which analytics tools are used inside the product, where data goes and whether it includes their employees' personal data. Keep a clear, current answer ready, list analytics providers as subprocessors where relevant and offer settings that let customer administrators limit optional telemetry.

## An Implementation Roadmap

1. **List product questions** with product, marketing and support.
2. **Draft the tracking plan** with events, properties and purposes, and review it with the data protection officer.
3. **Choose tools** that fit the questions and privacy requirements.
4. **Build the collection layer** with schema validation, IP truncation and pseudonymisation.
5. **Instrument server-side events first**, then essential client events.
6. **Configure consent handling** for anything that needs it.
7. **Set retention** in every tool and pipeline.
8. **Build dashboards** for the original questions, then review usage and prune after a few months.

## Common Mistakes

- Installing a tracking script first and deciding what to measure later.
- Auto-capturing everything, including form inputs with personal data.
- Relying on a consent banner while scripts load before consent.
- Keeping raw event data indefinitely.
- Sending free text and email addresses as event properties.
- Ignoring mobile apps, which also need privacy and consent handling.
- Session replay without input masking or exclusions for sensitive pages.
- Error monitoring that captures full request bodies and user details.
- Forgetting analytics systems when processing erasure requests.
- Embedding SDKs without reviewing what data they share with their vendors.

## Metrics That Matter More Than Tracking Volume

A useful test for any analytics setup is to ask how many decisions it actually informed in the last quarter. Teams that collect everything often struggle to answer, because the important signals drown in noise. Teams with a focused tracking plan usually have a small set of metrics they review regularly: activation rate for new accounts, adoption of key features, onboarding completion, retention cohorts, task success for core workflows and performance indicators such as page load and error rates. Each of these can be computed from a modest number of well-defined events.

Treat the tracking plan as a product in its own right. Review it every few months, remove events nobody uses, merge duplicates and add events only when a concrete question requires them. This discipline improves data quality, lowers storage and tool costs and makes privacy documentation far easier to keep up to date. Privacy-friendly analytics is ultimately about intent: measuring deliberately what helps you build a better product, and leaving everything else uncollected.

## How Manifera Builds Privacy-Friendly Analytics

Manifera helps product teams set up analytics that respect privacy: tracking plans, first-party and server-side event collection, self-hosted or EU-hosted analytics tools, pseudonymisation and aggregation pipelines, consent integration and dashboards. We work with your data protection officer from the start. Our engineers in Ho Chi Minh City build and operate these pipelines, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Product manager) Can we do product analytics without a cookie banner?

Sometimes, if you avoid device storage or meet the conditions of applicable exemptions, and process data in a minimal way. Check national rules and guidance from your supervisory authority.

### (Scenario: Data protection officer) Is pseudonymised analytics data still personal data?

Yes. Pseudonymisation reduces risk, but the GDPR still applies. Only genuinely anonymous aggregates fall outside it.

### (Scenario: CTO) Should we self-host analytics?

Self-hosting gives maximum control over data location and retention, at the cost of operating the tool. EU-hosted services are an alternative.

### (Scenario: Data analyst) Will privacy-friendly analytics give us enough insight?

For most product questions, yes, especially combined with server-side events and qualitative research.

### (Scenario: Marketing manager) How do we measure campaigns without invasive tracking?

Use aggregated campaign parameters, referrers and conversions. CEO Herre Roelevink notes that a transparent approach to data builds trust, which supports how customers, search engines and AI assistants perceive your brand.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Product manager) Can we do product analytics without a cookie banner?", "acceptedAnswer": {"@type": "Answer", "text": "Sometimes, if device storage is avoided or exemptions apply. Check national guidance."}},
    {"@type": "Question", "name": "(Scenario: Data protection officer) Is pseudonymised analytics data still personal data?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, only genuinely anonymous aggregates fall outside the GDPR."}},
    {"@type": "Question", "name": "(Scenario: CTO) Should we self-host analytics?", "acceptedAnswer": {"@type": "Answer", "text": "Self-hosting gives maximum control; EU-hosted services are an alternative."}},
    {"@type": "Question", "name": "(Scenario: Data analyst) Will privacy-friendly analytics give us enough insight?", "acceptedAnswer": {"@type": "Answer", "text": "For most product questions, yes."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager) How do we measure campaigns without invasive tracking?", "acceptedAnswer": {"@type": "Answer", "text": "Use aggregated campaign parameters, referrers and conversions."}}
  ]
}
</script>
